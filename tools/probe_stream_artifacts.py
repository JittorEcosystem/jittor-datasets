"""Run full Food101 using non-editable artifacts in the explicit extra profile."""
import argparse
import hashlib
import json
import os
from pathlib import Path

from artifact_identity import ROOT, frozen, framework, integration
from provenance import check_source, installed
from scenarios import Context


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--device',choices=('cpu','cuda'),required=True)
    parser.add_argument('--asset-root',type=Path,required=True)
    parser.add_argument('--integration-lock',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    if ROOT in args.output.resolve().parents or os.environ.get('PYTHONPATH'):
        parser.error('Run outside the checkout without source path injection')
    source = frozen(('tools/probe_stream_artifacts.py','tools/artifact_identity.py',
        'tools/stream_conversion.py','tools/scenarios/__init__.py','tools/provenance.py',
        'support/stream-profile.json','jittor_datasets/__init__.py','jittor_datasets/parquet_cleanup.py',
        'upstream/stream-framework.json'))
    artifact_identity = {'integration':integration(args.integration_lock),'framework':framework()}
    # Import only after verifying the installed integration, with no source-root
    # injection. The workload and official upstream package remain unchanged.
    from stream_conversion import execute, TASK, array_contract
    import jittor as jt
    import torch
    import jittor.compat.torch.installers.data as loader
    import jittor_datasets.parquet_cleanup as adapter
    assert issubclass(torch.Tensor,jt.Var)
    assert Path(jt.__file__).resolve().is_relative_to(Path(artifact_identity['framework']['installed_root']))
    assert Path(loader.__file__).resolve().is_relative_to(Path(artifact_identity['framework']['installed_root']))
    assert Path(adapter.__file__).resolve().is_relative_to(Path(artifact_identity['integration']['installed_root']))
    upstream = installed()
    record = {'kind':'development-artifact-guide-probe','task':TASK,'backend':'jittor','device':args.device,
        'upstream_commit':check_source()['commit'],'upstream':upstream,'validation_source':source,
        'acceptance_import_allowed':False,'execution_mode':'non-editable installed extra profile; default pin unchanged',
        'tensor_owner':'jittor.Var','jittor_file':jt.__file__,'adapter_file':adapter.__file__,
        'artifact_identity':artifact_identity,
        'core_source':{'commit':artifact_identity['framework']['commit'],
                       'files':{'compat/torch/installers/data.py':hashlib.sha256(Path(loader.__file__).read_bytes()).hexdigest()}},
        'execution_environment':{key:os.environ.get(key) for key in ('CUDA_VISIBLE_DEVICES','CUDA_LAUNCH_BLOCKING','PYTHONPATH')}}
    context = Context(args.device,args.output.parent/'unused-scratch',backend='jittor',asset_root=args.asset_root)
    record['fallback_before'] = int(jt.core.backend_fallback_count())
    assert record['fallback_before'] == 0
    with jt.runtime.scope(use_cuda=int(args.device=='cuda'),backend_fallback='error'):
        record['reported'] = execute(context)
        jt.sync_all()
    record['fallback_after'] = int(jt.core.backend_fallback_count())
    assert record['fallback_after'] == 0
    assert artifact_identity == {'integration':integration(args.integration_lock),'framework':framework()}
    assert source == frozen(source['files']) and upstream == installed()
    assert set(context.arrays) == set(array_contract())
    archive = args.output.with_suffix('.npz')
    with archive.open('xb') as out:
        import numpy as np
        np.savez(out,**context.arrays)
    record.update(outcome='passed',exit_code=0,assertions={'checks':context.checks,'notes':context.notes},
        arrays={'path':str(archive),'sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'count':len(context.arrays)})
    with args.output.open('x') as out:
        json.dump(record,out,indent=2)
        out.write('\n')
    print(json.dumps({'outcome':'passed','device':args.device,'complete_arrays':len(context.arrays),
                      'installed_extra_profile':True,'default_pin_acceptance':False}),flush=True)


if __name__ == '__main__':
    main()
