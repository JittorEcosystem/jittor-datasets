"""Host-only protocol fixtures: damaged evidence must never grant device support."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import subprocess

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from compare_guide_arrays import ARRAYS, TASK, compare
from provenance import check_source, config
from guide_protocols import (
    FORMAT,
    NIFTI,
    PYTORCH,
    STREAM_CONVERT,
    STREAM_TRAIN,
    format_profile,
    protocol,
    source_files,
)
from run_guide_tasks import _sanitize_for_ledger


def payload_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def records(tmp_path, task=TASK):
    spec = protocol(task)
    wheel = json.loads((ROOT / "upstream/wheel.json").read_text())
    framework = json.loads((ROOT / "upstream/framework.json").read_text())
    common = {"task": task, "outcome": "passed", "exit_code": 0,
        "device_acceptance": True, "device": "cuda", "upstream_commit": check_source()["commit"],
        "upstream": {"version": config()["version"], "wheel_sha256": wheel["sha256"],
                     "payload_sha256": payload_hash(wheel["package_payload"])},
        "execution_environment": {"CUDA_VISIBLE_DEVICES": "GPU-host-protocol-fixture", "CUDA_LAUNCH_BLOCKING": "0"}}
    commit = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    names = ({"tools/run_guide_tasks.py", "tools/_runtime.py", "tools/scenarios/__init__.py", "tools/scenarios/media.py"}
             if task == TASK else source_files(spec['scenario_file'], task))
    common["validation_source"] = {"commit": commit, "schema_version":1 if task == TASK else 2, "files": {
        name: hashlib.sha256(subprocess.check_output(["git", "-C", str(ROOT), "show", commit + ":" + name])).hexdigest()
        for name in names}}
    paths = []
    for backend, owner in (("torch", "native torch"), ("jittor", "jittor.Var")):
        arrays_path = tmp_path / (backend + ".npz")
        np.savez(arrays_path, **{name: np.zeros(tuple(entry['shape']), dtype=entry['dtype'])
                                for name, entry in spec['arrays'].items()})
        row = dict(deepcopy(common), backend=backend, tensor_owner=owner,
            framework_commit=config()["core_commit"] if backend == "jittor" else None,
            framework_payload_sha256=payload_hash(framework["package_files"]),
            fallback_before=0, fallback_after=0,
            arrays={"path": str(arrays_path), "sha256": hashlib.sha256(arrays_path.read_bytes()).hexdigest()})
        row["assertions"] = {"checks": [{"name": name, "observed": {
            "device": "cuda" if device == 'target' else device, "owner": owner}} for name, device in spec['placements']]
            + [{"name": spec['parameter_check'], "observed": "0"}]}
        if task == FORMAT:
            profile = format_profile()
            row['assertions']['reported'] = {'amr':profile['amr'], 'codec_versions':profile['codec']['versions'],
                'tokenizer':{key:profile['tokenizer'][key] for key in ('checkpoint','revision')}}
            row['assertions']['checks'].append({'name':'complete decoded audio','observed':repr(profile['amr']['decoded_sha256'])})
        if task == PYTORCH:
            add_host_only_interop_fixture(tmp_path, row)
        path = tmp_path / (backend + ".json")
        path.write_text(json.dumps(row))
        paths.append(path)
    return paths


def add_host_only_interop_fixture(tmp_path, row):
    """Schema fixtures exercise rejection rules; these are never device evidence."""
    path = Path(row['arrays']['path'])
    with np.load(path) as data:
        arrays = {key:data[key] for key in data.files}
    for key,size in (('workers_host',10000),('stream_host',128)):
        arrays[key] = np.arange(size,dtype=np.int64)
    for phase in ('reference','restarted'):
        arrays['resume_'+phase+'_future_host'] = np.arange(24,64,dtype=np.int64)
    np.savez(path,**arrays)
    row['arrays']['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    native = row['backend']=='torch'
    pin = json.loads((ROOT/'support/pytorch-profile.json').read_text())
    digest = (pin['native_torchdata']['python_files']['torchdata/stateful_dataloader/stateful_dataloader.py']
        if native else json.loads((ROOT/'upstream/framework.json').read_text())['package_files'][
            'jittor/compat/torch/installers/data.py'])
    identity = {'kind':'native torchdata' if native else 'jittor.compat.torch',
                'source':'host-only protocol fixture','source_sha256':digest}
    workers = {'parent_pid':100,'parent_thread':10,'requested_workers':2,'rows':10000,'batches':313,
        'implementation':'processes' if native else 'serial-main-thread',
        'workers':[{'id':i,'pid':200+i if native else 100,'thread':11+i if native else 10} for i in range(2)]}
    if not native:
        row['assertions']['notes'] = [pin['worker_contract']]
    children = []
    directory = tmp_path/row['backend']
    directory.mkdir()
    for index,phase in enumerate(('checkpoint','resume')):
        archive = directory/(phase+'.npz')
        np.savez(archive,**{key:arrays['resume_reference_'+key] for key in (
            'future_host','future_input','future_output','future_loss','future_gradient')})
        child = {key:deepcopy(row.get(key)) for key in ('backend','device','tensor_owner','framework_commit',
            'framework_payload_sha256','validation_source','fallback_before','fallback_after','device_acceptance')}
        child.update(phase=phase,outcome='passed',pid=300+index,
            snapshot_sha256='a'*64,stateful_loader=identity,
            arrays={'path':str(archive),'sha256':hashlib.sha256(archive.read_bytes()).hexdigest()},
            execution_environment=row['execution_environment'],
            checks=[{'name':'future '+name,'observed':{'device':device,'owner':row['tensor_owner']}}
                for name,device in [('host input','cpu')]+[(name,'cuda') for name in (
                    'device input','output','loss','input gradient')]])
        raw = directory/(phase+'.json')
        raw.write_text(json.dumps(child))
        child.update(record_path=str(raw),record_sha256=hashlib.sha256(raw.read_bytes()).hexdigest())
        children.append(child)
    row['assertions']['reported'] = {'workers':workers,'stateful_loader':identity,
        'resume':{'parent_pid':100,'children':children,'checkpoint_after_batches':3,
                  'consumed_rows':24,'remaining_rows':40,'within_runtime_complete_future_exact':True}}


def test_complete_protocol_fixture_is_compared(tmp_path):
    reference, candidate = records(tmp_path)
    _, result = compare(reference, candidate)
    assert set(result["arrays"]) == ARRAYS
    assert result["outcome"] == "passed"


@pytest.mark.parametrize("damage", ("fallback", "no_fallback_end", "pin", "payload", "wheel", "owner",
                                   "gpu", "synchronous", "failed", "placement", "missing_gradient", "array_hash", "tool_source"))
def test_damaged_evidence_is_rejected(tmp_path, damage):
    reference, candidate = records(tmp_path)
    row = json.loads(candidate.read_text())
    if damage == "fallback":
        row["fallback_after"] = 1
    elif damage == "no_fallback_end":
        row.pop("fallback_after")
    elif damage == "pin":
        row["framework_commit"] = "0" * 40
    elif damage == "payload":
        row["framework_payload_sha256"] = "0" * 64
    elif damage == "wheel":
        row["upstream"]["wheel_sha256"] = "0" * 64
    elif damage == "owner":
        row["tensor_owner"] = "native torch"
    elif damage == "gpu":
        row["execution_environment"]["CUDA_VISIBLE_DEVICES"] = "GPU-other-protocol-fixture"
    elif damage == "synchronous":
        row["execution_environment"]["CUDA_LAUNCH_BLOCKING"] = "1"
    elif damage == "failed":
        row["exit_code"] = 1
    elif damage == "placement":
        row["assertions"]["checks"][1]["observed"]["device"] = "cpu"
    elif damage == "missing_gradient":
        row["assertions"]["checks"].pop(4)
    elif damage == "array_hash":
        row["arrays"]["sha256"] = "0" * 64
    else:
        row["validation_source"]["files"]["tools/scenarios/media.py"] = "0" * 64
    candidate.write_text(json.dumps(row))
    with pytest.raises(ValueError):
        compare(reference, candidate)


def test_complete_gradient_mismatch_is_rejected(tmp_path):
    reference, candidate = records(tmp_path)
    row = json.loads(candidate.read_text())
    path = Path(row["arrays"]["path"])
    with np.load(path) as archive:
        arrays = {key: archive[key] for key in archive.files}
    arrays["consumer_input_gradient"][2, 11, 15] = 1
    np.savez(path, **arrays)
    row["arrays"]["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    candidate.write_text(json.dumps(row))
    with pytest.raises(AssertionError):
        compare(reference, candidate)


def test_complete_format_protocol_fixture_is_compared(tmp_path):
    reference, candidate = records(tmp_path, task=FORMAT)
    _, result = compare(reference, candidate)
    assert len(result['arrays']) == 18
    assert result['task'] == FORMAT


@pytest.mark.parametrize('damage', ('codec', 'decode', 'source_schema', 'profile_source',
                                   'missing_audio_gradient', 'integer_value', 'gradient_zero_pattern'))
def test_format_contract_rejects_incomplete_workflow_and_tiny_nonzero_gradient(tmp_path, damage):
    reference, candidate = records(tmp_path, task=FORMAT)
    row = json.loads(candidate.read_text())
    if damage == 'codec':
        row['assertions']['reported'].pop('codec_versions')
    elif damage == 'decode':
        row['assertions']['checks'] = [check for check in row['assertions']['checks'] if check['name'] != 'complete decoded audio']
    elif damage == 'source_schema':
        row['validation_source']['schema_version'] = 1
    elif damage == 'profile_source':
        row['validation_source']['files']['support/format-profile.json'] = '0' * 64
    else:
        path = Path(row['arrays']['path'])
        with np.load(path) as archive:
            arrays = {key:archive[key] for key in archive.files}
        if damage == 'missing_audio_gradient':
            arrays.pop('audio_consumer_input_gradient')
        elif damage == 'integer_value':
            arrays['tokenizer_device_input_ids'][1,18] = 2
        else:
            arrays['audio_consumer_input_gradient'][0,0] = 1e-10
        np.savez(path, **arrays)
        row['arrays']['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    candidate.write_text(json.dumps(row))
    with pytest.raises((ValueError, AssertionError)):
        compare(reference, candidate)


def test_complete_interop_schema_fixture_keeps_serial_worker_limitation(tmp_path):
    reference,candidate=records(tmp_path,task=PYTORCH)
    _,result=compare(reference,candidate)
    assert len(result['arrays'])==38
    assert 'process-worker' in result['scope']


@pytest.mark.parametrize('damage',('hidden_worker_gap','worker_process_claim','background_thread_claim','same_resume_process',
    'initial_checkpoint','import_only_loader','changed_child','child_fallback','missing_gradient','incomplete_rows'))
def test_interop_rejects_false_worker_or_resume_acceptance(tmp_path,damage):
    reference,candidate=records(tmp_path,task=PYTORCH)
    row=json.loads(candidate.read_text())
    reported=row['assertions']['reported']
    if damage=='hidden_worker_gap':
        row['assertions']['notes']=[]
    elif damage=='worker_process_claim':
        reported['workers']['implementation']='processes'
    elif damage=='background_thread_claim':
        reported['workers']['implementation']='threads'
    elif damage=='same_resume_process':
        reported['resume']['children'][1]['pid']=reported['resume']['children'][0]['pid']
    elif damage=='initial_checkpoint':
        reported['resume']['consumed_rows']=0
    elif damage=='import_only_loader':
        reported['stateful_loader']['source_sha256']='0'*64
    elif damage=='changed_child':
        reported['resume']['children'][1]['record_sha256']='0'*64
    elif damage=='child_fallback':
        reported['resume']['children'][1]['fallback_after']=1
    else:
        path=Path(row['arrays']['path'])
        with np.load(path) as data:
            arrays={key:data[key] for key in data.files}
        if damage=='missing_gradient':
            arrays.pop('resume_restarted_future_gradient')
        else:
            arrays['workers_host'][-1]=0
        np.savez(path,**arrays)
        row['arrays']['sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
    candidate.write_text(json.dumps(row))
    with pytest.raises((ValueError,AssertionError)):
        compare(reference,candidate)


def test_interop_accepts_serial_worker_without_simulated_ids(tmp_path):
    reference, candidate = records(tmp_path, task=PYTORCH)
    row = json.loads(candidate.read_text())
    row['assertions']['reported']['workers']['workers'] = [
        {'id': None, 'pid': 100, 'thread': 10}
    ]
    candidate.write_text(json.dumps(row))
    _, result = compare(reference, candidate)
    assert len(result['arrays']) == 38


def test_interop_stub_stateful_loader_requires_declared_limitation(tmp_path):
    from compare_guide_arrays import PYTORCH_RESUME_ARRAYS
    reference, candidate = records(tmp_path, task=PYTORCH)
    row = json.loads(candidate.read_text())
    pin = json.loads((ROOT / 'support/pytorch-profile.json').read_text())
    path = Path(row['arrays']['path'])
    with np.load(path) as data:
        arrays = {k: data[k] for k in data.files if k not in PYTORCH_RESUME_ARRAYS}
    np.savez(path, **arrays)
    row['arrays']['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    row['assertions']['reported']['stateful_loader']['functional'] = False
    row['assertions']['reported']['resume'] = {
        'status': 'stub-noop', 'observed_state_dict': {},
        'checkpoint_after_batches': 3, 'consumed_rows': 0, 'remaining_rows': 0,
        'within_runtime_complete_future_exact': False, 'children': [],
    }
    # Without declaring the stub limitation, comparison must reject.
    candidate.write_text(json.dumps(row))
    with pytest.raises(ValueError, match='Stub StatefulDataLoader gap'):
        compare(reference, candidate)
    # With the declared limitation note, the 28 non-resume arrays are strictly compared.
    row['assertions']['notes'].append(pin['stateful_loader_contract'])
    candidate.write_text(json.dumps(row))
    _, result = compare(reference, candidate)
    assert len(result['arrays']) == 28
    assert 'no-op stub' in result['scope']


@pytest.mark.parametrize('task,expected_count', (
    (NIFTI, 6),
    (STREAM_CONVERT, 6),
    (STREAM_TRAIN, 7),
))
def test_nifti_and_stream_protocol_fixtures_are_compared(tmp_path, task, expected_count):
    reference, candidate = records(tmp_path, task=task)
    _, result = compare(reference, candidate)
    assert len(result['arrays']) == expected_count
    assert result['task'] == task
    assert result['outcome'] == 'passed'


@pytest.mark.parametrize('task', (NIFTI, STREAM_CONVERT, STREAM_TRAIN))
@pytest.mark.parametrize('damage', ('fallback', 'placement', 'gradient'))
def test_nifti_and_stream_protocols_reject_damage(tmp_path, task, damage):
    reference, candidate = records(tmp_path, task=task)
    row = json.loads(candidate.read_text())
    if damage == 'fallback':
        row['fallback_after'] = 1
    elif damage == 'placement':
        row['assertions']['checks'][-2]['observed']['device'] = 'cpu'
    else:
        path = Path(row['arrays']['path'])
        with np.load(path) as data:
            arrays = {key: data[key] for key in data.files}
        arrays['consumer_input_gradient'] = arrays['consumer_input_gradient'] + 1.0
        np.savez(path, **arrays)
        row['arrays']['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    candidate.write_text(json.dumps(row))
    with pytest.raises((ValueError, AssertionError)):
        compare(reference, candidate)


def test_sanitize_for_ledger_strips_host_paths():
    raw = {
        'run_name': 'sample',
        'evidence': '/var/external/state/evidence/sample.json',
        'command': 'tools/run_guide_tasks.py --evidence /opt/host/out/sample.json --asset-root=/var/external/assets',
        'arrays': {'path': '/var/external/state/evidence/sample.npz', 'sha256': 'a' * 64},
        'comparison': {'path': '/var/external/state/evidence/compare.json', 'sha256': 'b' * 64},
        'execution_environment': {'nvcc_path': '/opt/host/cuda/bin/nvcc'},
        'assertions': {
            'reported': {
                'stateful_loader': {'source': '/opt/host/venv/lib/data.py', 'source_sha256': 'c' * 64},
                'resume': {
                    'children': [{
                        'record_path': '/var/external/state/children/checkpoint.json',
                        'record_sha256': 'd' * 64,
                        'arrays': {'path': '/var/external/state/children/checkpoint.npz', 'sha256': 'e' * 64},
                        'stateful_loader': {'source': '/opt/host/venv/lib/data.py'},
                    }],
                },
            },
        },
    }
    clean = _sanitize_for_ledger(raw)
    serialized = json.dumps(clean)
    for forbidden in ('/var/external', '/opt/host'):
        assert forbidden not in serialized
    assert clean['evidence'] == 'sample.json'
    assert clean['arrays'] == {'path': 'sample.npz', 'sha256': 'a' * 64}
    assert clean['comparison'] == {'path': 'compare.json', 'sha256': 'b' * 64}
    assert clean['assertions']['reported']['resume']['children'][0]['record_path'] == 'checkpoint.json'
