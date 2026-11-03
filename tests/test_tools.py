"""Offline contracts for immutable inputs, selection and generated evidence."""
import copy,hashlib,json,subprocess,sys
from pathlib import Path
from types import SimpleNamespace
import pytest
import provenance,catalog,validation_report
from run_upstream_tests import select,real_pass
from benchmark import positive
ROOT=Path(__file__).resolve().parents[1]

def test_official_scope_is_complete_and_current():
    lock=provenance.check_source();scope=catalog.check()
    assert scope['upstream_features']
    names=json.loads((ROOT/'support/tasks.json').read_text())
    tasks=validation_report.make_tasks(scope,lock,names)
    assert tasks[0]['id']=='unit-tests'
    records=validation_report.runs(json.loads((ROOT/'support/results.json').read_text()))
    for row in scope['upstream_features']:
        for device,claim in row['backends'].items():
            assert claim['status'] in validation_report.STATES
            if claim['status']=='unverified':
                assert not claim.get('run_id')
                continue
            if claim['status']=='blocked':
                assert claim.get('scope')
                continue
            if claim['status'] in {'unsupported','not_applicable'}:
                assert claim.get('scope') or row.get('limitations')
                continue
            run=records[claim['run_id']]
            assert run['backend']=='jittor' and run['device']==device
            assert run['upstream_commit'] and (run.get('framework_payload_sha256') or run.get('framework_source'))
            if run.get('kind')=='official-tests':
                assert run['exit_code']==0
                assert run['collected']
                assert any(r.get('when')=='call' and r.get('outcome')=='passed' and not r.get('wasxfail')
                           for r in run.get('reports',[]))
            else:
                assert run['exit_code']==0 and run['outcome']=='passed'
                assert run['device_acceptance'] is True
                assert run['assertions']['checks']


def test_accepted_device_claim_requires_complete_execution_evidence():
    backends={device:{'status':'unverified'} for device in ('cpu','cuda','rocm','ascend')}
    backends['cuda']={'status':'supported','run_id':'run-1'}
    case={'id':'task','limitations':'local representative input','backends':backends}
    tasks=[{'id':'task','cases':[case]}]
    run={'backend':'jittor','device':'cuda','exit_code':0,'outcome':'passed',
         'device_acceptance':True,'upstream_commit':'fixed','upstream':{'version':'1'},
         'framework_payload_sha256':'fixed','scenario':'module.function',
         'assertions':{'checks':[{'name':'workflow'}]}}
    validation_report.validate(tasks,{'official_runs':{'run-1':run}})
    for field in ('device_acceptance','framework_payload_sha256','upstream_commit','scenario'):
        broken=copy.deepcopy(run);broken.pop(field)
        with pytest.raises(ValueError):
            validation_report.validate(tasks,{'official_runs':{'run-1':broken}})
    with pytest.raises(ValueError):
        validation_report.validate(tasks,{'official_runs':{}})


def test_not_applicable_device_renders_bilingual_reason():
    reason=('主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data '
            'and I/O workflow; the official guide documents no tensor device placement')
    backends={device:{'status':'not_applicable','scope':reason}
              for device in ('cuda','rocm','ascend')}
    backends['cpu']={'status':'unverified'}
    case={'id':'task','limitations':'host data workflow','backends':backends}
    tasks=[{'id':'task','title':{'zh':'任务','en':'Task'},'url':None,'cases':[case]}]
    results={'official_runs':{}}
    assert validation_report.label('not_applicable',False)=='不适用'
    assert validation_report.label('not_applicable',True)=='Not applicable'
    matrix=validation_report.support(tasks,results,False)
    ledger=validation_report.validation(tasks,results,True)
    assert matrix.count('不适用')==3
    assert ledger.count('Not applicable')==3
    assert reason in ledger
    with pytest.raises(ValueError,match='requires a reason'):
        broken=copy.deepcopy(tasks)
        broken[0]['cases'][0]['limitations']=''
        broken[0]['cases'][0]['backends']['cuda']={'status':'not_applicable'}
        validation_report.validate(broken,results)


def test_fully_covered_task_renders_verified():
    backends={device:{'status':'not_applicable','scope':'host-side workflow'}
              for device in ('cuda','rocm','ascend')}
    backends['cpu']={'status':'supported','run_id':'run-1'}
    case={'id':'task','backends':backends,
          'declared_scope':'representative host data workflow',
          'scope_exclusions':'Hub uploads; other provider backends'}
    tasks=[{'id':'task','title':{'zh':'任务','en':'Task'},'url':None,'cases':[case]}]
    run={'backend':'jittor','device':'cpu','exit_code':0,'outcome':'passed',
         'device_acceptance':True,'upstream_commit':'fixed','upstream':{'version':'1'},
         'framework_payload_sha256':'fixed','scenario':'module.function',
         'assertions':{'checks':[{'name':'workflow'}]}}
    results={'official_runs':{'run-1':run}}
    matrix=validation_report.support(tasks,results,False)
    ledger=validation_report.validation(tasks,results,True)
    assert matrix.count('[验证](')==1 and '[部分验证](' not in matrix
    assert '| Verified |' in ledger and '| Partially verified |' not in ledger
    assert 'Hub uploads; other provider backends' in ledger
    assert '[Verified](' in validation_report.support(tasks,results,True)
    case['limitations']='uncovered section'
    matrix=validation_report.support(tasks,results,False)
    assert '[部分验证](' in matrix and '[验证](' not in matrix


def test_verified_is_per_device_when_hardware_is_absent():
    backends={'cpu':{'status':'supported','run_id':'run-cpu'},
              'cuda':{'status':'supported','run_id':'run-cuda'},
              'rocm':{'status':'unverified','scope':'hardware unavailable'},
              'ascend':{'status':'unverified','scope':'hardware unavailable'}}
    case={'id':'task','backends':backends,'declared_scope':'representative device workflow'}
    tasks=[{'id':'task','title':{'zh':'任务','en':'Task'},'url':None,'cases':[case]}]
    run={'backend':'jittor','device':'cpu','exit_code':0,'outcome':'passed',
         'device_acceptance':True,'upstream_commit':'fixed','upstream':{'version':'1'},
         'framework_payload_sha256':'fixed','scenario':'module.function',
         'assertions':{'checks':[{'name':'workflow'}]}}
    runs={'run-cpu':run,'run-cuda':dict(run,device='cuda')}
    results={'official_runs':runs}
    matrix=validation_report.support(tasks,results,True)
    ledger=validation_report.validation(tasks,results,True)
    assert matrix.count('[Verified](')==2
    assert matrix.count('[Unverified](')==2
    assert ledger.count('| Verified |')==2 and ledger.count('| Unverified |')==2
    assert 'hardware unavailable' in ledger
    case['limitations']='in-scope gap'
    matrix=validation_report.support(tasks,results,True)
    assert matrix.count('[Verified](')==0 and matrix.count('[Partially verified](')==2

@pytest.mark.parametrize('mutation',['change','extra','missing','symlink'])
def test_snapshot_changes_are_rejected(tmp_path,monkeypatch,mutation):
    root=tmp_path/'upstream/snapshot';root.mkdir(parents=True);p=root/'source.py';p.write_text('original')
    lock={'version':'1','files':provenance.inventory(root)};(tmp_path/'upstream/lock.json').write_text(json.dumps(lock));(tmp_path/'compatibility.json').write_text(json.dumps({'version':'1'}));monkeypatch.setattr(provenance,'ROOT',tmp_path)
    if mutation=='change':p.write_text('changed')
    elif mutation=='extra':(root/'extra').write_text('extra')
    elif mutation=='missing':p.unlink()
    else:(root/'link').symlink_to(p)
    with pytest.raises(ValueError):provenance.check_source()

@pytest.mark.parametrize('mutation',['change','extra','missing'])
def test_installed_wheel_full_payload_is_bound(tmp_path,monkeypatch,mutation):
    package=tmp_path/'installed/lib';package.mkdir(parents=True);p=package/'__init__.py';p.write_text('original');(package/'native.so').write_bytes(b'fixed binary')
    root=tmp_path/'repo';(root/'upstream').mkdir(parents=True)
    expected={'lib/'+k:v for k,v in provenance.inventory(package).items()}
    (root/'upstream/wheel.json').write_text(json.dumps({'sha256':'wheel','package_payload':expected}));(root/'compatibility.json').write_text(json.dumps({'library':'lib','module':'lib','version':'1'}));monkeypatch.setattr(provenance,'ROOT',root)
    monkeypatch.setattr(provenance.importlib.util,'find_spec',lambda _:SimpleNamespace(origin=str(p)));monkeypatch.setattr(provenance.md,'version',lambda _:'1')
    assert provenance.installed()['wheel_sha256']=='wheel'
    if mutation=='change':(package/'native.so').write_bytes(b'changed binary')
    elif mutation=='extra':(package/'extra.py').write_text('extra')
    else:p.unlink()
    with pytest.raises(ValueError):provenance.installed()

@pytest.mark.parametrize('mutation',['change','extra','missing'])
def test_framework_proof_checks_bytes_not_directory_names(tmp_path,monkeypatch,mutation):
    root=tmp_path/'repo';(root/'upstream').mkdir(parents=True);base=tmp_path/'same-commit-in-name';(base/'jittor').mkdir(parents=True);p=base/'jittor/__init__.py';p.write_text('fixed source')
    (root/'upstream/framework.json').write_text(json.dumps({'commit':'fixed','package_files':{'jittor/__init__.py':hashlib.sha256(p.read_bytes()).hexdigest()}}));(root/'compatibility.json').write_text(json.dumps({'core_commit':'fixed'}));monkeypatch.setattr(provenance,'ROOT',root)
    monkeypatch.setattr(provenance.md,'distribution',lambda _:SimpleNamespace(locate_file=lambda _:base))
    provenance.framework()
    if mutation=='change':p.write_text('arbitrary source')
    elif mutation=='extra':(base/'jittor/extra.py').write_text('extra')
    else:p.unlink()
    with pytest.raises(ValueError):provenance.framework()

@pytest.mark.parametrize('node',['../tests/test_x.py','/tests/test_x.py','tests/../x.py','tests/unknown.py'])
def test_official_paths_cannot_escape_or_invent_targets(node):
    with pytest.raises(ValueError):select([node],{'test_root':'','files':{'tests/test_x.py':'hash'}})

@pytest.mark.parametrize('outcome,xfail',[('skipped',None),('failed',None),('passed','expected')])
def test_skips_and_xfails_are_not_real_passes(outcome,xfail):
    assert not real_pass([{'when':'call','outcome':outcome,'wasxfail':xfail}])

def test_new_targets_stay_unverified_and_removals_require_review():
    scope={'cases':[],'upstream_features':[]};entry={'id':'new','group':'tests','sources':['tests/test_new.py']}
    fresh=catalog.refresh(scope,[entry]);assert all(c['status']=='unverified' for c in fresh['upstream_features'][0]['backends'].values())
    with pytest.raises(ValueError):catalog.refresh(fresh,[])

@pytest.mark.parametrize('number',['0','-1'])
def test_benchmark_requires_actual_work(number):
    with pytest.raises(Exception):positive(number)

def test_support_and_validation_are_current_and_all_anchors_exist():
    subprocess.run([sys.executable,str(ROOT/'tools/support_matrix.py')],check=True)
    scope=catalog.check();lock=provenance.check_source();tasks=validation_report.make_tasks(scope,lock,json.loads((ROOT/'support/tasks.json').read_text()))
    for suffix in ('','.en'):
        matrix=(ROOT/'docs'/('support'+suffix+'.md')).read_text();ledger=(ROOT/'docs'/('validation'+suffix+'.md')).read_text()
        for task in tasks:
            anchor=validation_report.anchor(task['id'])
            assert matrix.count('(validation'+suffix+'.md#'+anchor+')')==4
            assert '<a id="'+anchor+'"></a>' in ledger

def test_inert_package_has_no_patch_registration():
    import tomllib
    config=tomllib.loads((ROOT/'pyproject.toml').read_text())
    assert not config['project'].get('entry-points')
    assert config['project']['optional-dependencies']['compat']


def test_native_reference_rejects_shim_environment(monkeypatch):
    from _runtime import runtime
    monkeypatch.setenv('JITTOR_TORCH_SHIM','1')
    with pytest.raises(ValueError,match='Reference inherits shim'):
        with runtime('torch'):pass


def test_native_reference_rejects_loaded_jittor(monkeypatch):
    from _runtime import runtime
    monkeypatch.delenv('JITTOR_TORCH_SHIM',raising=False)
    monkeypatch.setitem(sys.modules,'torch',SimpleNamespace())
    monkeypatch.setitem(sys.modules,'jittor',SimpleNamespace())
    with pytest.raises(ValueError,match='Reference is contaminated'):
        with runtime('torch'):pass


def test_candidate_rejects_native_tensor_owner(monkeypatch):
    import _runtime
    monkeypatch.setenv('JITTOR_TORCH_SHIM','0')
    monkeypatch.setattr(_runtime,'framework',lambda:'fixed-hash')
    monkeypatch.setitem(sys.modules,'torch',SimpleNamespace(Tensor=type('NativeTensor',(),{})))
    monkeypatch.setitem(sys.modules,'jittor',SimpleNamespace(Var=type('JittorVar',(),{})))
    with pytest.raises(ValueError,match='Candidate Tensor is not Jittor'):
        with _runtime.runtime('jittor'):pass


def test_guide_tasks_require_executable_data_examples():
    assert catalog.executable_guide('```python\nx = Dataset.from_dict({"id": [1]})\n```')
    assert not catalog.executable_guide('Only prose and a schema table.')
    tasks={row['sources'][0] for row in catalog.discover(provenance.check_source()) if row['group']=='examples'}
    assert 'docs/source/process.mdx' in tasks
    assert 'docs/source/use_with_pytorch.mdx' in tasks
    for excluded in ('dataset_card','cli','use_with_jax','use_with_tensorflow','use_with_spark'):
        assert 'docs/source/'+excluded+'.mdx' not in tasks


def test_vllm_template_is_task_first_and_preserves_execution_details():
    lock=provenance.check_source();scope=catalog.check()
    names=json.loads((ROOT/'support/tasks.json').read_text())
    results=json.loads((ROOT/'support/results.json').read_text())
    tasks=validation_report.make_tasks(scope,lock,names)
    for english in (False,True):
        support=validation_report.support(tasks,results,english)
        ledger=validation_report.validation(tasks,results,english)
        assert 'NVIDIA / CUDA' in support and 'AMD / ROCm' in support
        assert '## ' not in support
        host_label='Host tooling checks:' if english else 'Host 工具检查：'
        assert ledger.index('<a id="unit-tests">') < ledger.index('<a id="execution-results">') < ledger.index(host_label)
        for key,run in results['official_runs'].items():
            assert ledger.index('<a id="execution-'+validation_report.anchor(key)+'">') < ledger.index(host_label)
            assert all(node in ledger for node in run.get('collected',[]))
            for field in ('scope','selection','assertions'):
                if run.get(field):assert validation_report.inline(run[field]) in ledger
