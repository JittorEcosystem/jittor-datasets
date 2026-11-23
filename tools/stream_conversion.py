"""Complete selected Food101 conversion/streaming boundaries, without resizing."""
import gc
import hashlib
import itertools
import json
import os
from pathlib import Path

import numpy as np
from jittor_datasets.parquet_cleanup import parquet_stream_cleanup

ROOT = Path(__file__).resolve().parents[1]
TASK = 'docs/source/stream.mdx#convert-from-a-dataset'


def profile():
    return json.loads((ROOT/'support/stream-profile.json').read_text())


def audited_collate(rows):
    import torch
    from torch.utils.data import default_collate, get_worker_info
    candidate = hasattr(torch, '_torch_compat_install_context')
    if candidate:
        import jittor as jt
        before = int(jt.core.backend_fallback_count())
    batch = default_collate(rows)
    # Materialize this CPU boundary before reporting the worker's fallback
    # counters. The main process still receives and checks real tensors.
    if candidate:
        assert all(isinstance(value, jt.Var) and value.device.type == 'cpu' for value in batch.values())
        for value in batch.values():
            value.numpy()
        after = int(jt.core.backend_fallback_count())
        assert before == after == 0
    info = get_worker_info()
    return {'batch':batch,'worker':info.id if info is not None else -1,'pid':os.getpid(),
            'owner':'jittor.Var' if candidate else 'native torch',
            'fallback_before':before if candidate else None,'fallback_after':after if candidate else None}


def consume(ctx, prefix, raw, expected):
    import torch
    ctx.tensor(raw,prefix+' host image',shape=expected['shape'],dtype='torch.uint8',device='cpu')
    pixels = raw.numpy()
    ctx.equal(prefix+' complete source pixels',hashlib.sha256(pixels.tobytes()).hexdigest(),expected['pixels_sha256'])
    ctx.capture(prefix+'_raw',raw)
    normalized = pixels.astype(np.float32) / np.float32(255)
    value = torch.from_numpy(normalized).to(ctx.device).detach().requires_grad_(True)
    ctx.tensor(value,prefix+' input',shape=expected['shape'],dtype='torch.float32')
    ctx.capture(prefix+'_input',value)
    output = value.square()
    loss = output.mean()
    loss.backward()
    for suffix,tensor in (('output',output),('loss',loss),('gradient',value.grad)):
        ctx.tensor(tensor,prefix+' '+suffix,dtype='torch.float32')
        ctx.capture(prefix+'_'+suffix,tensor)


def integer_consumer(ctx,prefix,labels,indices):
    import torch
    labels = torch.cat(labels).to(ctx.device)
    indices = torch.cat(indices).to(ctx.device)
    result = labels * 2 + indices
    for suffix,value in (('labels',labels),('ids',indices),('label_consumer',result)):
        ctx.tensor(value,prefix+' '+suffix,dtype='torch.int64')
        ctx.capture(prefix+'_'+suffix,value)


def convert_variant(ctx,dataset,name,variant):
    import torch
    from torch.utils.data import DataLoader
    prefix='converted_'+name
    source = dataset.to_iterable_dataset(num_shards=64)
    ctx.equal(prefix+' source shards',source.num_shards,64)
    kwargs={'seed':42,'buffer_size':10000}
    if name!='default':
        kwargs['max_buffer_input_shards']=variant['max_buffer_input_shards']
    stream = source.shuffle(**kwargs)
    ctx.equal(prefix+' iterable shards',stream.num_shards,variant['iterable_shards'])
    stream = stream.with_format('torch')
    loader = DataLoader(stream,num_workers=4,collate_fn=audited_collate)
    iterator = iter(loader)
    workers,labels,indices = [],[],[]
    try:
        for index,item in enumerate(itertools.islice(iterator,64)):
            batch = item['batch']
            expected = variant['selected_images'][index]
            ctx.equal(prefix+' source row '+str(index),int(batch['_source_row'].item()),expected['source_row'])
            ctx.equal(prefix+' source label '+str(index),int(batch['label'].item()),expected['label'])
            ctx.equal(prefix+' worker '+str(index),item['worker'],expected['worker'])
            ctx.equal(prefix+' tensor owner '+str(index),item['owner'],
                      'jittor.Var' if ctx.backend=='jittor' else 'native torch')
            if ctx.backend=='jittor':
                ctx.equal(prefix+' worker fallback '+str(index),
                          [item['fallback_before'],item['fallback_after']],[0,0])
            workers.append({key:value for key,value in item.items() if key!='batch'})
            labels.append(batch['label'])
            indices.append(batch['_source_row'])
            consume(ctx,prefix+'_'+str(index).zfill(3),batch['image'],expected)
    finally:
        # A selected prefix leaves prefetched batches. Close the actual worker
        # pool explicitly in both implementations, then verify it has exited.
        if hasattr(iterator,'_shutdown_workers'):
            iterator._shutdown_workers()
        elif hasattr(iterator,'_shutdown'):
            iterator._shutdown(force=True,wait=True)
        del iterator,loader
        gc.collect()
    ctx.equal(prefix+' selected image count',len(workers),64)
    pids = {item['pid'] for item in workers}
    ctx.equal(prefix+' actual worker process count',len(pids),4)
    ctx.check(prefix+' workers are child processes',all(pid!=os.getpid() for pid in pids),True)
    for pid in pids:
        try:
            os.kill(pid,0)
        except ProcessLookupError:
            continue
        raise AssertionError('Selected-prefix worker pool did not exit: '+str(pid))
    integer_consumer(ctx,prefix,labels,indices)
    ctx.capture_array(prefix+'_worker_ids',np.array([item['worker'] for item in workers],dtype=np.int64))
    return {'iterable_shards':variant['iterable_shards'],'max_buffer_input_shards':variant['max_buffer_input_shards'],
            'workers':workers,'selected_images':64,'worker_pool_closed':True}


def execute(ctx):
    import torch
    from datasets import load_dataset,load_from_disk
    pin = profile()
    torch.set_default_device('cpu')
    torch.manual_seed(20261109)
    for name,digest in pin['arrow_files'].items():
        ctx.asset(name,digest)
    dataset = load_from_disk(str(ctx.asset_root/'food101-train-arrow'))
    ctx.equal('complete train rows',len(dataset),75750)
    conversions={name:convert_variant(ctx,dataset,name,variant) for name,variant in pin['variants'].items()}

    labels,indices = [],[]
    with parquet_stream_cleanup() as adapter:
        remote = load_dataset(pin['repository'],split='train',revision=pin['revision'],streaming=True).with_format('torch')
        iterator = iter(remote)
        try:
            for index,item in enumerate(itertools.islice(iterator,4)):
                expected = pin['streamed_images'][index]
                ctx.equal('streamed source label '+str(index),int(item['label'].item()),expected['label'])
                labels.append(item['label'].reshape(1))
                indices.append(torch.tensor([index],dtype=torch.int64,device='cpu'))
                consume(ctx,'streamed_'+str(index).zfill(3),item['image'].unsqueeze(0),expected)
        finally:
            iterator.close()
            del iterator,remote
            gc.collect()
    ctx.equal('remote streamed image count',len(labels),4)
    integer_consumer(ctx,'streamed',labels,indices)
    ctx.equal('stream consumer parameter count',0,0)
    return {'repository':pin['repository'],'revision':pin['revision'],'train_rows':75750,
        'requested_source_shards':64,'shuffle_buffer':10000,'shuffle_seed':42,'num_workers':4,'batch_size':1,
        'selected_converted_images':128,'selected_streamed_images':4,'conversions':conversions,
        'consumer_parameters':0,'original_resolution':True,'worker_pool_closed':True,
        'parquet_cleanup':adapter}


def array_contract():
    pin = profile()
    entries = {}
    groups=[('converted_'+name,variant['selected_images']) for name,variant in pin['variants'].items()]
    groups.append(('streamed',pin['streamed_images']))
    for kind,images in groups:
        for index,image in enumerate(images):
            prefix = kind+'_'+str(index).zfill(3)
            for suffix in ('raw','input','output','loss','gradient'):
                entries[prefix+'_'+suffix] = {'shape':[] if suffix=='loss' else image['shape'],
                    'dtype':'uint8' if suffix=='raw' else 'float32','exact':suffix in ('raw','input'),
                    'atol':pin['gradient_atol'] if suffix=='gradient' else pin['atol'],'rtol':pin['rtol']}
        for suffix in ('labels','ids','label_consumer'):
            entries[kind+'_'+suffix] = {'shape':[len(images)],'dtype':'int64','exact':True}
    for name in pin['variants']:
        entries['converted_'+name+'_worker_ids'] = {'shape':[64],'dtype':'int64','exact':True}
    return entries
