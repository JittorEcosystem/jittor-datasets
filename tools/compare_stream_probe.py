"""Compare complete Food101 source probes without granting installed acceptance."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

import numpy as np
from provenance import ROOT,check_source,installed
from stream_conversion import TASK,array_contract,profile

SHARED_EXECUTION_FILES = ('tools/stream_conversion.py','tools/scenarios/__init__.py',
    'tools/provenance.py','support/stream-profile.json','jittor_datasets/__init__.py',
    'jittor_datasets/parquet_cleanup.py')


def load(path,backend):
    process_path=path.with_suffix('.process.json')
    process=json.loads(process_path.read_text())
    if (process.get('kind')!='supervised-process-exit' or process.get('actual_exit_code')!=0
            or process.get('raw_sha256')!=hashlib.sha256(path.read_bytes()).hexdigest()):
        raise ValueError('The numerical record requires a clean authoritative process exit')
    row=json.loads(path.read_text())
    if row['kind'] not in ('development-source-guide-probe','development-artifact-guide-probe') or (
            row['task'],row['backend'],row['outcome'],row['acceptance_import_allowed'])!=(TASK,backend,'passed',False):
        raise ValueError('Wrong source probe identity')
    source=row['validation_source']
    if not set(SHARED_EXECUTION_FILES).issubset(source['files']):
        raise ValueError('Missing executed workload source identity')
    for name,digest in source['files'].items():
        blob=subprocess.check_output(['git','-C',str(ROOT),'show',source['commit']+':'+name])
        if hashlib.sha256(blob).hexdigest()!=digest or (name in SHARED_EXECUTION_FILES and
                hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest):
            raise ValueError('Validation source changed: '+name)
    if row['kind']=='development-artifact-guide-probe':
        identity=row['artifact_identity']
        framework=json.loads((ROOT/'upstream/stream-framework.json').read_text())
        if (identity['framework']['profile_sha256']!=hashlib.sha256((ROOT/'upstream/stream-framework.json').read_bytes()).hexdigest()
                or identity['framework']['commit']!=framework['commit']
                or row['core_source']['commit']!=framework['commit']
                or identity['framework']['verified_files']!=len(framework['package_files'])):
            raise ValueError('Installed experimental framework profile differs')
        integration=identity['integration']
        if hashlib.sha256(Path(integration['lock_path']).read_bytes()).hexdigest()!=integration['lock_sha256']:
            raise ValueError('Installed integration artifact lock changed')
    if row['upstream_commit']!=check_source()['commit'] or row['upstream']!=installed():
        raise ValueError('Upstream differs from the pinned package')
    owner='jittor.Var' if backend=='jittor' else 'native torch'
    if row['tensor_owner']!=owner:
        raise ValueError('Tensor owner differs')
    if backend=='jittor' and (row['fallback_before']!=0 or row['fallback_after']!=0):
        raise ValueError('Source candidate fallback occurred')
    expected={'train_rows':75750,'requested_source_shards':64,'shuffle_buffer':10000,'shuffle_seed':42,'num_workers':4,
        'batch_size':1,'selected_converted_images':128,'selected_streamed_images':4,
        'consumer_parameters':0,'original_resolution':True,'worker_pool_closed':True}
    if any(row['reported'].get(key)!=value for key,value in expected.items()):
        raise ValueError('Incomplete real Food101 workflow')
    from jittor_datasets.parquet_cleanup import ORIGINAL_SOURCE_SHA256,PATCHED_AST_SHA256
    adapter=row['reported'].get('parquet_cleanup',{})
    if (adapter.get('original_source_sha256')!=ORIGINAL_SOURCE_SHA256
            or adapter.get('patched_ast_sha256')!=PATCHED_AST_SHA256
            or adapter.get('versions')!={'datasets':'5.0.1','pyarrow':'26.0.0'}):
        raise ValueError('Native/candidate must use the same guarded resource ownership fix')
    for name,pin in profile()['variants'].items():
        conversion=row['reported']['conversions'][name]
        if any(conversion[key]!=pin[key] for key in ('iterable_shards','max_buffer_input_shards')):
            raise ValueError('Actual shuffle sharding configuration differs')
        workers=conversion['workers']
        if len(workers)!=64 or len({item['pid'] for item in workers})!=4:
            raise ValueError('Missing four actual worker processes')
        if any(item['owner']!=owner for item in workers):
            raise ValueError('Worker tensor owner differs')
        if backend=='jittor' and any(item['fallback_before']!=0 or item['fallback_after']!=0 for item in workers):
            raise ValueError('Worker fallback occurred')
    archive=Path(row['arrays']['path'])
    if hashlib.sha256(archive.read_bytes()).hexdigest()!=row['arrays']['sha256']:
        raise ValueError('Array bytes changed')
    with np.load(archive,allow_pickle=False) as data:
        if set(data.files)!=set(array_contract()):
            raise ValueError('Missing complete source/consumer arrays')
        arrays={key:data[key] for key in data.files}
    return row,arrays


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference',type=Path,required=True)
    parser.add_argument('--candidate',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    reference,left=load(args.reference,'torch')
    candidate,right=load(args.candidate,'jittor')
    shared=lambda row:{name:row['validation_source']['files'][name] for name in SHARED_EXECUTION_FILES}
    if reference['device']!=candidate['device'] or shared(reference)!=shared(candidate):
        raise ValueError('Independent runtimes used different sources/configurations')
    if candidate['device']=='cuda':
        selected=candidate['execution_environment']['CUDA_VISIBLE_DEVICES']
        if not selected or not selected.startswith('GPU-') or ',' in selected:
            raise ValueError('One actual physical GPU UUID is required')
        if reference['execution_environment']['CUDA_VISIBLE_DEVICES']!=selected:
            raise ValueError('Independent GPU identity differs')
        if any(row['execution_environment']['CUDA_LAUNCH_BLOCKING'] not in (None,'0') for row in (reference,candidate)):
            raise ValueError('Normal asynchronous CUDA is required')
    results={}
    for name,spec in array_contract().items():
        a,b=left[name],right[name]
        assert a.shape==b.shape==tuple(spec['shape']) and str(a.dtype)==str(b.dtype)==spec['dtype'],name
        assert np.isfinite(a).all() and np.isfinite(b).all(),name
        if spec['exact']:
            np.testing.assert_array_equal(a,b,err_msg=name)
        else:
            np.testing.assert_array_equal(a==0,b==0,err_msg=name+' zero pattern')
            np.testing.assert_allclose(a,b,atol=spec['atol'],rtol=spec['rtol'],err_msg=name)
        results[name]={'shape':list(a.shape),'dtype':str(a.dtype),
            'max_absolute_difference':float(np.max(np.abs(a.astype(np.float64)-b.astype(np.float64))))}
    artifact=candidate['kind']=='development-artifact-guide-probe'
    result={'kind':'artifact-development-comparison' if artifact else 'source-development-comparison',
        'outcome':'passed','device':candidate['device'],
        'task':TASK,'acceptance_import_allowed':False,'array_count':len(results),'arrays':results,
        'reference':str(args.reference),'reference_sha256':hashlib.sha256(args.reference.read_bytes()).hexdigest(),
        'candidate':str(args.candidate),'candidate_sha256':hashlib.sha256(args.candidate.read_bytes()).hexdigest(),
        'core_source':candidate['core_source'],'atol':profile()['atol'],'rtol':profile()['rtol'],
        'gradient_atol':profile()['gradient_atol'],
        'candidate_artifact_identity':candidate.get('artifact_identity'),
        'scope':'Installed extra profile; default pin unchanged, no support-table promotion' if artifact else
                'Source-development proof; no installed-wheel or support-table acceptance'}
    with args.output.open('x') as stream:
        json.dump(result,stream,indent=2)
        stream.write('\n')
    print(json.dumps({'outcome':'passed','device':candidate['device'],'complete_arrays':len(results),
        'nonzero_differences':{key:value['max_absolute_difference'] for key,value in results.items()
            if value['max_absolute_difference']},'installed_extra_profile':artifact,'default_pin_acceptance':False}),flush=True)


if __name__=='__main__':
    main()
