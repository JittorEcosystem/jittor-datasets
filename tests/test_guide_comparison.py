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
from guide_protocols import FORMAT, format_profile, protocol, source_files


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
        path = tmp_path / (backend + ".json")
        path.write_text(json.dumps(row))
        paths.append(path)
    return paths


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
