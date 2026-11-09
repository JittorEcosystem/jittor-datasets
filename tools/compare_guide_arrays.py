"""Compare reviewed complete guide arrays in independent native/Jittor runtimes."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np

from provenance import ROOT, check_source, config
from run_guide_tasks import record_success
from guide_protocols import IMAGE, FORMAT, protocol, source_files, format_profile, ATOL, RTOL

TASK = "docs/source/image_process.mdx"
ARRAYS = {"cpu_pixels", "device_pixels", "consumer_output", "consumer_loss",
          "consumer_input_gradient"}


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
        if set(archive.files) != set(spec["arrays"]):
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
    comparisons = {}
    for name in sorted(spec["arrays"]):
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
    return candidate, {"kind": "guide-boundary-comparison", "outcome": "passed", "task": candidate["task"],
        "device": candidate["device"], "atol": ATOL, "rtol": RTOL,
        "reference": str(reference_path), "candidate": str(candidate_path),
        "reference_sha256": hashlib.sha256(reference_path.read_bytes()).hexdigest(),
        "candidate_sha256": hashlib.sha256(candidate_path.read_bytes()).hexdigest(),
        "arrays": comparisons, "parameter_count": 0,
        "scope": spec["scope"]}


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
        candidate = dict(candidate, comparison={"path": str(output),
            "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
            "scope": result["scope"], "atol": ATOL, "rtol": RTOL})
        record_success(candidate)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
