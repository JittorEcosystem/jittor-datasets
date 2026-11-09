"""Fresh interpreter checkpoint/continue probe for the interoperability guide."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import pickle
import subprocess
import sys

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parent))
from _runtime import runtime
from scenarios import Context
from scenarios.pytorch import ROOT, consume, loader_identity, profile
from guide_protocols import source_files, PYTORCH


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--backend',choices=('torch','jittor'),required=True)
    parser.add_argument('--device',choices=('cpu','cuda'),required=True)
    parser.add_argument('--phase',choices=('checkpoint','resume'),required=True)
    parser.add_argument('--snapshot',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    if ROOT in args.output.resolve().parents or ROOT in args.snapshot.resolve().parents:
        parser.error('Evidence belongs outside the repository')
    ctx=Context(args.device,args.output.parent,backend=args.backend)
    with runtime(args.backend,args.device) as (torch,info):
        from datasets import Dataset
        from torchdata.stateful_dataloader import StatefulDataLoader
        torch.set_default_device('cpu')
        torch.manual_seed(profile()['seed'])
        identity=loader_identity(args.backend)
        dataset=Dataset.from_dict({'data':np.arange(64,dtype=np.int64)}).to_iterable_dataset(num_shards=2)
        loader=StatefulDataLoader(dataset,batch_size=8,num_workers=0)
        if args.phase=='checkpoint':
            iterator=iter(loader)
            consumed=torch.cat([next(iterator)['data'] for _ in range(3)])
            np.testing.assert_array_equal(consumed.numpy(),np.arange(24,dtype=np.int64))
            with args.snapshot.open('xb') as stream:
                pickle.dump(loader.state_dict(),stream,protocol=5)
        else:
            # The checkpoint is produced locally in the preceding child. No
            # input from a user, network service or third party is unpickled.
            with args.snapshot.open('rb') as stream:
                loader.load_state_dict(pickle.load(stream))
            iterator=iter(loader)
        future=torch.cat([batch['data'] for batch in iterator])
        np.testing.assert_array_equal(future.numpy(),np.arange(24,64,dtype=np.int64))
        consume(ctx,'future',future)
    archive=args.output.with_suffix('.npz')
    with archive.open('xb') as stream:
        np.savez(stream,**ctx.arrays)
    files=source_files('tools/scenarios/pytorch.py',PYTORCH)
    record=dict(info,kind='fresh-process-dataloader-resume',outcome='passed',phase=args.phase,pid=os.getpid(),
        snapshot_sha256=hashlib.sha256(args.snapshot.read_bytes()).hexdigest(),stateful_loader=identity,
        validation_source={'commit':subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True).strip(),
            'files':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(files)}},
        arrays={'path':str(archive),'sha256':hashlib.sha256(archive.read_bytes()).hexdigest()},
        checks=ctx.checks, consumed_rows=24, remaining_rows=40,
        execution_environment={key:os.environ.get(key) for key in ('CUDA_VISIBLE_DEVICES','CUDA_LAUNCH_BLOCKING')})
    with args.output.open('x') as stream:
        json.dump(record,stream,indent=2)
        stream.write('\n')


if __name__=='__main__':
    main()
