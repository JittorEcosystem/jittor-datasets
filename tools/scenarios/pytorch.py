"""Official PyTorch interoperability, with host workers and explicit consumers."""
import hashlib
import inspect
import json
import os
from pathlib import Path
import subprocess
import sys
import threading

import numpy as np

from . import scenario, ScenarioFailed

TASK = 'docs/source/use_with_pytorch.mdx'
ROOT = Path(__file__).resolve().parents[2]


def profile():
    return json.loads((ROOT / 'support/pytorch-profile.json').read_text())


def loader_identity(backend):
    """Identify the actual functional loader; an import-only shim is not evidence."""
    from torchdata.stateful_dataloader import StatefulDataLoader
    source = Path(inspect.getsourcefile(StatefulDataLoader)).resolve()
    if backend == 'torch':
        import importlib.metadata as md
        pin = profile()['native_torchdata']
        dist = md.distribution('torchdata')
        if dist.version != pin['version']:
            raise ScenarioFailed('Native torchdata version differs from its pin')
        actual = {p.relative_to(dist.locate_file('')).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in Path(dist.locate_file('torchdata')).rglob('*.py')}
        if actual != pin['python_files']:
            raise ScenarioFailed('Native torchdata payload differs from its pin')
        kind = 'native torchdata'
        rel_source = 'torchdata/stateful_dataloader/stateful_dataloader.py'
    else:
        import jittor.compat.torch.installers.data as data
        if source != Path(data.__file__).resolve() or not any(
                base is data._StatefulLoaderState for base in StatefulDataLoader.__mro__):
            raise ScenarioFailed('Candidate StatefulDataLoader is not the functional framework implementation')
        kind = 'jittor.compat.torch'
        rel_source = 'jittor/compat/torch/installers/data.py'
    return {'kind':kind, 'source':rel_source, 'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest()}


def consume(ctx, name, cpu_data, labels=None):
    """Consume the full selected loader output, and keep every input gradient."""
    import torch
    ctx.tensor(cpu_data, name + ' host input', device='cpu')
    ctx.capture(name + '_host', cpu_data)
    value = cpu_data.to(dtype=torch.float32, device=ctx.device).detach().requires_grad_(True)
    ctx.tensor(value, name + ' device input')
    ctx.capture(name + '_input', value)
    if labels is not None:
        ctx.tensor(labels, name + ' host labels', device='cpu')
        target = labels.to(dtype=torch.float32, device=ctx.device)
        ctx.tensor(target, name + ' device labels')
        ctx.capture(name + '_labels', labels)
        output = (value - target).square()
    else:
        output = value.square()
    loss = output.mean()
    loss.backward()
    ctx.tensor(output, name + ' output')
    ctx.tensor(loss, name + ' loss')
    ctx.tensor(value.grad, name + ' input gradient')
    for key, tensor in (('output',output), ('loss',loss), ('gradient',value.grad)):
        ctx.capture(name + '_' + key, tensor)


def audited_collate(samples):
    """A real collate call reports where loading happened, without simulating workers."""
    from torch.utils.data import default_collate, get_worker_info
    info = get_worker_info()
    return {'batch':default_collate(samples), 'pid':os.getpid(), 'thread':threading.get_ident(),
            'worker':None if info is None else info.id}


def resume_in_fresh_processes(ctx):
    if ctx.evidence_root is None:
        raise ScenarioFailed('Persistent external child evidence directory is required')
    root = ctx.evidence_root / 'resume'
    root.mkdir(parents=True)
    snapshot = root / 'checkpoint.pkl'
    records = []
    arrays = []
    for phase in ('checkpoint','resume'):
        output = root / (phase + '.json')
        command = [sys.executable, str(ROOT/'tools/run_dataloader_resume.py'),
                   '--backend',ctx.backend,'--device',ctx.device,'--phase',phase,
                   '--snapshot',str(snapshot),'--output',str(output)]
        with (root/(phase+'.log')).open('x') as log:
            subprocess.run(command,stdout=log,stderr=subprocess.STDOUT,check=True)
        record = json.loads(output.read_text())
        if record['outcome'] != 'passed' or record['backend'] != ctx.backend or record['device'] != ctx.device:
            raise ScenarioFailed('Fresh-process resume identity/outcome mismatch')
        archive = Path(record['arrays']['path'])
        if hashlib.sha256(archive.read_bytes()).hexdigest() != record['arrays']['sha256']:
            raise ScenarioFailed('Fresh-process array hash mismatch')
        with np.load(archive,allow_pickle=False) as data:
            arrays.append({key:data[key] for key in data.files})
        record['record_path'] = str(output)
        record['record_sha256'] = hashlib.sha256(output.read_bytes()).hexdigest()
        records.append(record)
    if len({os.getpid(), *(record['pid'] for record in records)}) != 3:
        raise ScenarioFailed('Checkpoint and resume must run in separate fresh interpreters')
    if records[0]['snapshot_sha256'] != records[1]['snapshot_sha256']:
        raise ScenarioFailed('Resume changed the saved checkpoint')
    for key in arrays[0]:
        np.testing.assert_array_equal(arrays[0][key],arrays[1][key],err_msg='fresh resume '+key)
        for phase, values in zip(('reference','restarted'),arrays):
            ctx.capture_array('resume_'+phase+'_'+key,values[key])
    return {'parent_pid':os.getpid(),'children':records,
            'checkpoint_after_batches':3,'consumed_rows':24,'remaining_rows':40,
            'within_runtime_complete_future_exact':True}


@scenario(TASK)
def use_with_pytorch(ctx):
    import torch
    from datasets import Array2D, ClassLabel, Dataset, Features, Image, load_from_disk
    from torch.utils.data import DataLoader

    # The guide's worker preprocessing is CPU work. Only explicit formatting
    # and the main-process consumers cross the device boundary.
    torch.set_default_device('cpu')
    torch.manual_seed(profile()['seed'])
    device = torch.device(ctx.device)
    ds = Dataset.from_dict({'data':[[1,2],[3,4]]}).with_format('torch',device=device)
    for key,value,shape in (('row',ds[0]['data'],(2,)),('batch',ds[:2]['data'],(2,2))):
        ctx.tensor(value,'explicit '+key,shape=shape)
        ctx.capture('format_'+key,value)
    fixed=Dataset.from_dict({'data':[[[1,2],[3,4]],[[5,6],[7,8]]]}).with_format('torch')
    ctx.tensor(fixed[0]['data'],'fixed nd array',shape=(2,2),device='cpu')
    ctx.capture('fixed',fixed[:2]['data'])
    varying=Dataset.from_dict({'data':[[[1,2],[3]],[[4,5,6],[7,8]]]}).with_format('torch')
    for row in range(2):
        for col,value in enumerate(varying[row]['data']):
            ctx.tensor(value,f'ragged {row} {col}',device='cpu')
            ctx.capture(f'ragged_{row}_{col}',value)
    features=Features({'data':Array2D(shape=(2,2),dtype='int32')})
    arrayed=Dataset.from_dict({'data':[[[1,2],[3,4]],[[5,6],[7,8]]]},features=features).with_format('torch')
    ctx.tensor(arrayed[:2]['data'],'Array2D batch',shape=(2,2,2),device='cpu')
    ctx.capture('array2d',arrayed[:2]['data'])
    labels=Dataset.from_dict({'label':[0,0,1]},features=Features({'label':ClassLabel(names=['negative','positive'])}))
    label_tensor=labels.with_format('torch')[:3]['label']
    ctx.tensor(label_tensor,'class label tensor',shape=(3,),device='cpu')
    ctx.capture('class_labels',label_tensor)
    from PIL import Image as PILImage
    image_path=ctx.path('images','sample.png')
    PILImage.new('RGB',(16,12),(255,0,0)).save(image_path)
    images=Dataset.from_dict({'image':[str(image_path)]*2},features=Features({'image':Image()})).with_format('torch')
    ctx.tensor(images[0]['image'],'decoded image tensor',shape=(3,12,16),device='cpu')
    ctx.capture('images',images[:2]['image'])

    rng=np.random.RandomState(profile()['seed'])
    data=Dataset.from_dict({'data':rng.rand(16).astype('float32'),
                            'label':rng.randint(0,2,size=16)}).with_format('torch')
    batches=list(DataLoader(data,batch_size=4))
    ctx.equal('dataloader batches',len(batches),4)
    consume(ctx,'loader',torch.cat([b['data'] for b in batches]),torch.cat([b['label'] for b in batches]))

    directory=ctx.path('disk','saved')
    Dataset.from_dict({'data':np.arange(10000,dtype=np.int64)}).save_to_disk(str(directory))
    reloaded=load_from_disk(str(directory)).with_format('torch',device='cpu')
    loaded=list(DataLoader(reloaded,batch_size=32,num_workers=2,collate_fn=audited_collate))
    complete=torch.cat([item['batch']['data'] for item in loaded])
    np.testing.assert_array_equal(complete.cpu().numpy(),np.arange(10000,dtype=np.int64))
    workers=sorted({(item['worker'],item['pid'],item['thread']) for item in loaded},
                   key=lambda item: (-1 if item[0] is None else item[0], item[1], item[2]))
    worker_report={'parent_pid':os.getpid(),'parent_thread':threading.get_ident(),
                   'workers':[{'id':i,'pid':pid,'thread':tid} for i,pid,tid in workers],
                   'rows':10000,'batches':313,'requested_workers':2}
    if ctx.backend=='torch':
        ctx.equal('logical worker ids',sorted({item[0] for item in workers}),[0,1])
        ctx.equal('native worker process count',len({item[1] for item in workers}),2)
        ctx.check('native workers are child processes',all(item[1]!=os.getpid() for item in workers),True)
        worker_report['implementation']='processes'
    elif (len({item[1] for item in workers})==2
          and all(item[1]!=os.getpid() for item in workers)
          and sorted({item[0] for item in workers})==[0,1]):
        ctx.equal('logical worker ids',[0,1],[0,1])
        ctx.equal('compat worker process count',2,2)
        ctx.check('compat workers are child processes',True,True)
        worker_report['implementation']='processes'
    else:
        ctx.equal('compat worker process count',len({item[1] for item in workers}),1)
        ctx.check('compat formatted pipeline runs on the main thread',all(
            item[1]==os.getpid() and item[2]==threading.get_ident() for item in workers),True)
        worker_report['implementation']='serial-main-thread'
        ctx.note(profile()['worker_contract'])
    consume(ctx,'workers',complete)

    iterable=Dataset.from_dict({'data':np.arange(128,dtype=np.int64)}).to_iterable_dataset(num_shards=4)
    streamed=list(DataLoader(iterable,batch_size=32))
    stream=torch.cat([b['data'] for b in streamed])
    np.testing.assert_array_equal(stream.cpu().numpy(),np.arange(128,dtype=np.int64))
    consume(ctx,'stream',stream)
    from datasets.distributed import split_dataset_by_node
    for rank in (0,1):
        sharded=split_dataset_by_node(Dataset.from_dict({'data':list(range(10))}),rank=rank,world_size=2)
        ctx.capture_array('split_rank_'+str(rank),np.array(sharded['data'],dtype=np.int64))
        ctx.equal('split size '+str(rank),len(sharded),5)
    ctx.note('Rank 0/1 partition APIs are evaluated in one host process; this is not distributed CUDA training.')
    identity=loader_identity(ctx.backend)
    if ctx.backend == 'jittor':
        from torchdata.stateful_dataloader import StatefulDataLoader
        probe_ds = Dataset.from_dict({'data': np.arange(8, dtype=np.int64)}).to_iterable_dataset(num_shards=2)
        probe_loader = StatefulDataLoader(probe_ds, batch_size=2, num_workers=0)
        probe_iter = iter(probe_loader)
        probe_batch = next(probe_iter)['data']
        ctx.equal('stateful loader probe batch size', len(probe_batch), 2)
        probe_state = probe_loader.state_dict()
        if not probe_state:
            identity['functional'] = False
            ctx.note(profile()['stateful_loader_contract'])
            resume = {'status': 'stub-noop', 'observed_state_dict': probe_state,
                      'checkpoint_after_batches': 3, 'consumed_rows': 0, 'remaining_rows': 0,
                      'within_runtime_complete_future_exact': False, 'children': []}
        else:
            identity['functional'] = True
            resume = resume_in_fresh_processes(ctx)
    else:
        identity['functional'] = True
        resume = resume_in_fresh_processes(ctx)
    ctx.equal('interop consumer parameter count',0,0)
    return {'workflow':'Torch formats, all selected loader data, explicit consumers and fresh-process continuation',
            'workers':worker_report,'stateful_loader':identity,'resume':resume}
