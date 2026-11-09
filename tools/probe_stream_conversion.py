"""Source-development Food101 probe. It cannot import support-table acceptance."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import traceback

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))  # Explicit source-development integration package.
os.environ.setdefault('HF_HUB_DISABLE_XET','1')
from provenance import check_source,installed
from scenarios import Context
from stream_conversion import execute,TASK,array_contract


def frozen(root,names):
    commit=subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()
    files={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in names}
    for name,digest in files.items():
        blob=subprocess.check_output(['git','-C',str(root),'show',commit+':'+name])
        if hashlib.sha256(blob).hexdigest()!=digest:
            raise ValueError('Source differs from frozen Git: '+name)
    return {'commit':commit,'files':files}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--backend',choices=('torch','jittor'),required=True)
    parser.add_argument('--device',choices=('cpu','cuda'),required=True)
    parser.add_argument('--asset-root',type=Path,required=True)
    parser.add_argument('--core-source',type=Path)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    if ROOT in args.output.resolve().parents:
        parser.error('Raw evidence must stay outside the checkout')
    files=('tools/probe_stream_conversion.py','tools/stream_conversion.py','tools/scenarios/__init__.py',
           'tools/provenance.py','tools/compare_stream_probe.py','support/stream-profile.json',
           'jittor_datasets/__init__.py','jittor_datasets/parquet_cleanup.py')
    source=frozen(ROOT,files)
    pin=check_source()
    upstream=installed()
    record={'kind':'development-source-guide-probe','task':TASK,'backend':args.backend,'device':args.device,
        'upstream_commit':pin['commit'],'upstream':upstream,'validation_source':source,
        'execution_environment':{key:os.environ.get(key) for key in ('CUDA_VISIBLE_DEVICES','CUDA_LAUNCH_BLOCKING','PYTHONPATH')},
        'acceptance_import_allowed':False,'execution_mode':'source development, installed-wheel acceptance still required'}
    context=Context(args.device,args.output.parent/'unused-scratch',backend=args.backend,asset_root=args.asset_root)
    if args.backend=='jittor':
        if args.core_source is None:
            parser.error('Candidate source probe requires --core-source')
        import jittor as jt
        import torch
        import jittor.compat.torch.installers.data as data
        assert issubclass(torch.Tensor,jt.Var)
        assert Path(data.__file__).resolve()==args.core_source/'compat/torch/installers/data.py'
        assert not subprocess.check_output(['git','-C',str(args.core_source),'status','--porcelain'],text=True).strip()
        record['tensor_owner']='jittor.Var'
        record['core_source']=frozen(args.core_source,('compat/torch/installers/data.py',))
        record['jittor_file']=jt.__file__
        record['fallback_before']=int(jt.core.backend_fallback_count())
        assert record['fallback_before']==0
        try:
            with jt.runtime.scope(use_cuda=1 if args.device=='cuda' else 0,backend_fallback='error'):
                record['reported']=execute(context)
                jt.sync_all()
        finally:
            record['fallback_after']=int(jt.core.backend_fallback_count())
        assert record['fallback_after']==0
        assert record['core_source']==frozen(args.core_source,('compat/torch/installers/data.py',))
        assert not subprocess.check_output(['git','-C',str(args.core_source),'status','--porcelain'],text=True).strip()
    else:
        import torch
        assert 'jittor' not in sys.modules and not hasattr(torch,'_torch_compat_install_context')
        record.update(tensor_owner='native torch',torch_file=torch.__file__,torch_version=str(torch.__version__))
        if args.device=='cuda':
            assert torch.cuda.is_available()
        record['reported']=execute(context)
    assert source==frozen(ROOT,files) and upstream==installed()
    assert set(context.arrays)==set(array_contract())
    archive=args.output.with_suffix('.npz')
    with archive.open('xb') as stream:
        import numpy as np
        np.savez(stream,**context.arrays)
    record.update(outcome='passed',exit_code=0,assertions={'checks':context.checks,'notes':context.notes},
        arrays={'path':str(archive),'sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),
            'count':len(context.arrays)})
    with args.output.open('x') as stream:
        json.dump(record,stream,indent=2)
        stream.write('\n')
    print(json.dumps({'outcome':'passed','backend':args.backend,'device':args.device,'arrays':len(context.arrays),
        'raw':str(args.output),'installed_acceptance':False}),flush=True)


if __name__=='__main__':
    main()
