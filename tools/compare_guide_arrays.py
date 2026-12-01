"""Compare reviewed complete guide arrays in independent native/Jittor runtimes."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np

from provenance import ROOT, check_source, config
from run_guide_tasks import record_success
from guide_protocols import IMAGE, FORMAT, PYTORCH, protocol, source_files, format_profile, ATOL, RTOL

TASK = "docs/source/image_process.mdx"
ARRAYS = {"cpu_pixels", "device_pixels", "consumer_output", "consumer_loss",
          "consumer_input_gradient"}
PYTORCH_RESUME_ARRAYS = {
    f"resume_{phase}_future_{suffix}"
    for phase in ("reference", "restarted")
    for suffix in ("host", "input", "output", "loss", "gradient")
}


def _is_interop_stub_resume(record):
    return (
        record.get("task") == PYTORCH
        and record.get("backend") == "jittor"
        and record.get("assertions", {}).get("reported", {}).get("resume", {}).get("status") == "stub-noop"
    )


def validate_interop(record, arrays):
    """Continuation and worker scope need their own real, persistent child evidence."""
    reported = record['assertions'].get('reported', {})
    workers = reported.get('workers', {})
    if any(workers.get(key) != value for key,value in
           (('rows',10000),('batches',313),('requested_workers',2))):
        raise ValueError('Missing complete disk worker workflow')
    entries = workers.get('workers', [])
    backend = record['backend']
    if backend == 'torch':
        if (len(entries) != 2 or sorted(item['id'] for item in entries) != [0, 1]
                or workers.get('implementation') != 'processes'
                or len({item['pid'] for item in entries}) != 2
                or any(item['pid'] == workers['parent_pid'] for item in entries)):
            raise ValueError('Native reference did not run two worker processes')
    else:
        impl = workers.get('implementation')
        if impl == 'serial-main-thread':
            valid_ids = (
                (len(entries) == 1 and entries[0]['id'] is None)
                or (len(entries) == 2 and sorted(item['id'] for item in entries) == [0, 1])
            )
            if (not valid_ids or any(item['pid'] != workers['parent_pid']
                    or item['thread'] != workers['parent_thread'] for item in entries)):
                raise ValueError('Compat worker implementation was not reported accurately')
            pin = json.loads((ROOT/'support/pytorch-profile.json').read_text())
            if pin['worker_contract'] not in record['assertions'].get('notes', []):
                raise ValueError('Serial/process worker gap must remain a declared limitation')
        elif impl == 'processes':
            if (len(entries) != 2 or sorted(item['id'] for item in entries) != [0, 1]
                    or len({item['pid'] for item in entries}) != 2
                    or any(item['pid'] == workers['parent_pid'] for item in entries)):
                raise ValueError('Compat worker process claim is not backed by two child processes')
        else:
            raise ValueError('Compat worker implementation was not reported accurately')
    loader = reported.get('stateful_loader', {})
    if backend == 'torch':
        pin = json.loads((ROOT/'support/pytorch-profile.json').read_text())
        digest = pin['native_torchdata']['python_files']['torchdata/stateful_dataloader/stateful_dataloader.py']
        kind = 'native torchdata'
    else:
        digest = json.loads((ROOT/'upstream/framework.json').read_text())['package_files'][
            'jittor/compat/torch/installers/data.py']
        kind = 'jittor.compat.torch'
    if loader.get('kind') != kind or loader.get('source_sha256') != digest:
        raise ValueError('StatefulDataLoader is not the identified functional implementation')
    resume = reported.get('resume', {})
    if backend == 'jittor' and resume.get('status') == 'stub-noop':
        if loader.get('functional') is not False or resume.get('observed_state_dict') != {}:
            raise ValueError('Stub StatefulDataLoader status must match an empty observed state_dict')
        pin = json.loads((ROOT/'support/pytorch-profile.json').read_text())
        if pin['stateful_loader_contract'] not in record['assertions'].get('notes', []):
            raise ValueError('Stub StatefulDataLoader gap must remain a declared limitation')
        for name, size in (('workers_host', 10000), ('stream_host', 128)):
            np.testing.assert_array_equal(arrays[name], np.arange(size, dtype=np.int64))
        return
    if any(resume.get(key) != value for key,value in
           (('checkpoint_after_batches',3),('consumed_rows',24),('remaining_rows',40),
            ('within_runtime_complete_future_exact',True))):
        raise ValueError('Missing mid-epoch complete continuation evidence')
    children = resume.get('children', [])
    if len(children) != 2 or len({resume['parent_pid'],*(c['pid'] for c in children)}) != 3:
        raise ValueError('Resume must use a separate fresh interpreter')
    if children[0]['snapshot_sha256'] != children[1]['snapshot_sha256']:
        raise ValueError('Fresh resume used a different checkpoint')
    child_arrays = []
    for phase, child in zip(('checkpoint','resume'),children):
        if (child['phase'],child['outcome'],child['backend'],child['device']) != (
                phase,'passed',backend,record['device']):
            raise ValueError('Child runtime outcome/identity differs')
        raw_path = Path(child['record_path'])
        if hashlib.sha256(raw_path.read_bytes()).hexdigest() != child['record_sha256']:
            raise ValueError('Persistent child evidence changed')
        if json.loads(raw_path.read_text()) != {key:value for key,value in child.items()
                                               if key not in ('record_path','record_sha256')}:
            raise ValueError('Child evidence summary differs from its source')
        if (child['validation_source']['files'] != record['validation_source']['files']
                or {k: v for k, v in child['stateful_loader'].items() if k != 'functional'}
                != {k: v for k, v in loader.items() if k != 'functional'}
                or child['tensor_owner'] != record['tensor_owner']
                or child.get('framework_commit') != record.get('framework_commit')
                or child.get('framework_payload_sha256') != record.get('framework_payload_sha256')
                or not child.get('device_acceptance')):
            raise ValueError('Fresh child source/runtime differs from the parent')
        if backend == 'jittor' and (child.get('fallback_before') is None
                or child.get('fallback_after') != child['fallback_before']):
            raise ValueError('Fresh child did not prove zero fallback')
        if record['device'] == 'cuda' and (child['execution_environment']['CUDA_VISIBLE_DEVICES'] !=
                record['execution_environment']['CUDA_VISIBLE_DEVICES'] or
                child['execution_environment']['CUDA_LAUNCH_BLOCKING'] not in (None,'0')):
            raise ValueError('Fresh child GPU/asynchronous mode differs')
        placements = [('future host input','cpu')] + [('future '+key,record['device'])
            for key in ('device input','output','loss','input gradient')]
        for name,device in placements:
            observed = [item['observed'] for item in child['checks'] if item['name'] == name]
            if len(observed)!=1 or observed[0]['device']!=device or observed[0]['owner']!=record['tensor_owner']:
                raise ValueError('Fresh child is missing a real consumer placement: '+name)
        path = Path(child['arrays']['path'])
        if hashlib.sha256(path.read_bytes()).hexdigest() != child['arrays']['sha256']:
            raise ValueError('Fresh child arrays changed')
        with np.load(path,allow_pickle=False) as data:
            values = {key:data[key] for key in data.files}
        if set(values) != {'future_'+key for key in ('host','input','output','loss','gradient')}:
            raise ValueError('Fresh child is missing complete data/gradient arrays')
        child_arrays.append(values)
        prefix = 'resume_'+('reference' if phase=='checkpoint' else 'restarted')+'_'
        for key,value in values.items():
            np.testing.assert_array_equal(value,arrays[prefix+key],err_msg='persisted child '+key)
    for key in child_arrays[0]:
        np.testing.assert_array_equal(child_arrays[0][key],child_arrays[1][key],err_msg='complete future '+key)
    for name,size in (('workers_host',10000),('stream_host',128)):
        np.testing.assert_array_equal(arrays[name],np.arange(size,dtype=np.int64))
    np.testing.assert_array_equal(arrays['resume_reference_future_host'],np.arange(24,64,dtype=np.int64))


def load(path, backend):
    record = json.loads(path.read_text())
    spec = protocol(record.get("task"))
    if (record.get("backend"), record.get("outcome"), record.get("exit_code")) != (backend, "passed", 0):
        raise ValueError("Expected a successful reviewed guide run for " + backend)
    if not record.get("device_acceptance"):
        raise ValueError("Missing real device acceptance")
    expected_owner = "jittor.Var" if backend == "jittor" else "native torch"
    if record.get("tensor_owner") != expected_owner:
        raise ValueError("Candidate/reference tensor ownership differs")
    wheel = json.loads((ROOT / "upstream/wheel.json").read_text())
    expected_upstream = {"version": config()["version"], "wheel_sha256": wheel["sha256"],
        "payload_sha256": hashlib.sha256(json.dumps(wheel["package_payload"], sort_keys=True).encode()).hexdigest()}
    if record.get("upstream") != expected_upstream:
        raise ValueError("Upstream wheel payload differs from the pin")
    source = record.get("validation_source", {})
    if source.get("schema_version", 1) == 1:
        if record["task"] != IMAGE:
            raise ValueError("Legacy source schema applies only to the original image protocol")
        paths = {"tools/run_guide_tasks.py", "tools/_runtime.py", "tools/scenarios/__init__.py", "tools/scenarios/media.py"}
    elif source["schema_version"] == 2:
        paths = source_files(spec["scenario_file"], record["task"])
    else:
        raise ValueError("Unknown frozen source schema")
    if not source.get("commit") or set(source.get("files", {})) != paths:
        raise ValueError("Missing frozen validation source identity")
    for name, digest in source["files"].items():
        blob = subprocess.check_output(["git", "-C", str(ROOT), "show", source["commit"] + ":" + name])
        if hashlib.sha256(blob).hexdigest() != digest:
            raise ValueError("Validation tool differs from its frozen commit: " + name)
    if source.get("schema_version") == 2:
        for name in ('tools/compare_guide_arrays.py','tools/guide_protocols.py'):
            if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != source['files'][name]:
                raise ValueError("Comparison rules changed after guide execution: " + name)
    if backend == "jittor":
        if record.get("framework_commit") != config()["core_commit"]:
            raise ValueError("Candidate framework differs from the current pin")
        payload = json.loads((ROOT / "upstream/framework.json").read_text())["package_files"]
        if record.get("framework_payload_sha256") != hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest():
            raise ValueError("Candidate framework payload differs from the pin")
        if record.get("fallback_before") is None or record.get("fallback_after") != record["fallback_before"]:
            raise ValueError("Candidate did not prove zero fallback")
    arrays_path = Path(record["arrays"]["path"])
    if hashlib.sha256(arrays_path.read_bytes()).hexdigest() != record["arrays"]["sha256"]:
        raise ValueError("Array evidence changed after execution")
    with np.load(arrays_path, allow_pickle=False) as archive:
        expected_arrays = set(spec["arrays"]) - (PYTORCH_RESUME_ARRAYS if _is_interop_stub_resume(record) else set())
        if set(archive.files) != expected_arrays:
            raise ValueError("Missing or extra guide boundary arrays")
        arrays = {key: archive[key] for key in archive.files}
    for name, array in arrays.items():
        entry = spec["arrays"][name]
        if array.shape != tuple(entry["shape"]) or str(array.dtype) != entry["dtype"]:
            raise ValueError("Array differs from the declared guide configuration: " + name)
    checks = record["assertions"]["checks"]
    for name, device in spec["placements"]:
        device = record["device"] if device == "target" else device
        observed = [check["observed"] for check in checks if check["name"] == name]
        if len(observed) != 1 or observed[0].get("device") != device or observed[0].get("owner") != record["tensor_owner"]:
            raise ValueError("Missing or incorrect placement: " + name)
    if not any(check == {"name": spec["parameter_check"], "observed": "0"} for check in checks):
        raise ValueError("The consumer's full parameter scope is not declared")
    if record['task'] == FORMAT:
        profile = format_profile()
        reported = record['assertions'].get('reported', {})
        expected_tokenizer = {key:profile['tokenizer'][key] for key in ('checkpoint','revision')}
        if (reported.get('amr') != profile['amr'] or reported.get('codec_versions') != profile['codec']['versions']
                or reported.get('tokenizer') != expected_tokenizer):
            raise ValueError('Missing actual codec/tokenizer workflow identity')
        if not any(check == {'name':'complete decoded audio','observed':repr(profile['amr']['decoded_sha256'])}
                   for check in checks):
            raise ValueError('Missing complete AMR decode assertion')
    if record['task'] == PYTORCH:
        validate_interop(record, arrays)
    return record, arrays


def compare(reference_path, candidate_path):
    reference, left = load(reference_path, "torch")
    candidate, right = load(candidate_path, "jittor")
    for key in ("task", "device", "upstream_commit", "upstream"):
        if reference[key] != candidate[key]:
            raise ValueError("Candidate/reference identity mismatch: " + key)
    if reference["validation_source"]["files"] != candidate["validation_source"]["files"]:
        raise ValueError("Candidate and reference used different validation tool bytes")
    if reference["upstream_commit"] != check_source()["commit"]:
        raise ValueError("Upstream source differs from the pin")
    if candidate["device"] == "cuda":
        selected = candidate["execution_environment"]["CUDA_VISIBLE_DEVICES"]
        if not selected or not selected.startswith("GPU-") or "," in selected:
            raise ValueError("CUDA comparison must identify one physical GPU UUID")
        if reference["execution_environment"]["CUDA_VISIBLE_DEVICES"] != selected:
            raise ValueError("CUDA comparison used different physical GPUs")
        if any(record["execution_environment"].get("CUDA_LAUNCH_BLOCKING") not in (None, "0")
               for record in (reference, candidate)):
            raise ValueError("This acceptance protocol requires normal asynchronous CUDA")
    spec = protocol(candidate["task"])
    stub_resume = _is_interop_stub_resume(candidate)
    compared_names = sorted(set(spec["arrays"]) - (PYTORCH_RESUME_ARRAYS if stub_resume else set()))
    comparisons = {}
    for name in compared_names:
        a, b = left[name], right[name]
        if a.shape != b.shape or a.dtype != b.dtype or not np.isfinite(a).all() or not np.isfinite(b).all():
            raise ValueError("Shape/dtype/nonfinite mismatch: " + name)
        if spec["arrays"][name]["exact"]:
            np.testing.assert_array_equal(a, b, err_msg=name)
        else:
            np.testing.assert_array_equal(a == 0, b == 0, err_msg=name + " zero pattern")
            np.testing.assert_allclose(a, b, atol=ATOL, rtol=RTOL, err_msg=name)
        comparisons[name] = {"shape": list(a.shape), "dtype": str(a.dtype),
                             "max_absolute_difference": float(np.max(np.abs(a - b)))}
    scope = spec["scope"]
    if stub_resume:
        scope += " Published Jittor StatefulDataLoader is a no-op stub; fresh-process resume arrays are excluded and declared as a limitation."
    return candidate, {"kind": "guide-boundary-comparison", "outcome": "passed", "task": candidate["task"],
        "device": candidate["device"], "atol": ATOL, "rtol": RTOL,
        "reference": str(reference_path), "candidate": str(candidate_path),
        "reference_sha256": hashlib.sha256(reference_path.read_bytes()).hexdigest(),
        "candidate_sha256": hashlib.sha256(candidate_path.read_bytes()).hexdigest(),
        "arrays": comparisons, "parameter_count": 0,
        "scope": scope}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", required=True, type=Path)
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    output = args.output.resolve()
    if output == ROOT or ROOT in output.parents:
        parser.error("Comparison evidence must live outside the repository")
    candidate, result = compare(args.reference.resolve(), args.candidate.resolve())
    with output.open("x") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
    if args.record:
        candidate = dict(candidate, comparison={"path": output.name,
            "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
            "scope": result["scope"], "atol": ATOL, "rtol": RTOL})
        record_success(candidate)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
