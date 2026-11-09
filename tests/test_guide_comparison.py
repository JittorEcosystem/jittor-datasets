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


def payload_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def records(tmp_path):
    wheel = json.loads((ROOT / "upstream/wheel.json").read_text())
    framework = json.loads((ROOT / "upstream/framework.json").read_text())
    common = {"task": TASK, "outcome": "passed", "exit_code": 0,
        "device_acceptance": True, "device": "cuda", "upstream_commit": check_source()["commit"],
        "upstream": {"version": config()["version"], "wheel_sha256": wheel["sha256"],
                     "payload_sha256": payload_hash(wheel["package_payload"])},
        "execution_environment": {"CUDA_VISIBLE_DEVICES": "GPU-host-protocol-fixture", "CUDA_LAUNCH_BLOCKING": "0"}}
    commit = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    common["validation_source"] = {"commit": commit, "files": {
        name: hashlib.sha256(subprocess.check_output(["git", "-C", str(ROOT), "show", commit + ":" + name])).hexdigest()
        for name in ("tools/run_guide_tasks.py", "tools/_runtime.py", "tools/scenarios/__init__.py", "tools/scenarios/media.py")}}
    paths = []
    for backend, owner in (("torch", "native torch"), ("jittor", "jittor.Var")):
        arrays_path = tmp_path / (backend + ".npz")
        np.savez(arrays_path, **{name: np.zeros(() if name == "consumer_loss" else (3, 12, 16), dtype=np.float32)
                                for name in ARRAYS})
        row = dict(deepcopy(common), backend=backend, tensor_owner=owner,
            framework_commit=config()["core_commit"] if backend == "jittor" else None,
            framework_payload_sha256=payload_hash(framework["package_files"]),
            fallback_before=0, fallback_after=0,
            arrays={"path": str(arrays_path), "sha256": hashlib.sha256(arrays_path.read_bytes()).hexdigest()})
        names = ("canonical ToTensor CPU output", "canonical consumer input", "canonical consumer output",
                 "canonical consumer loss", "canonical consumer input gradient")
        row["assertions"] = {"checks": [{"name": name, "observed": {
            "device": "cpu" if index == 0 else "cuda", "owner": owner}} for index, name in enumerate(names)]
            + [{"name": "consumer parameter count", "observed": "0"}]}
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
