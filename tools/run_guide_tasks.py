"""Run one official guide workflow under the Jittor runtime and record evidence.

The runner owns execution identity: it imports Jittor and the pinned ``datasets``
wheel, enters ``_runtime.runtime`` (real Jittor tensor ownership, no backend
fallback), executes the scenario registered for the task, and writes an
exclusive evidence file outside the checkout. With ``--record`` a successful run
is linked from ``support/scope.json`` and its execution summary is stored in
``support/results.json``; blocked workflows are recorded with an explicit
reason instead of being counted as passing.
"""
import argparse
from copy import deepcopy
import hashlib
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from provenance import ROOT, check_source, config, installed, inventory  # noqa: E402
from _runtime import runtime, torch_device  # noqa: E402
import scenarios  # noqa: E402
from scenarios import ScenarioBlocked  # noqa: E402
from guide_protocols import source_files  # noqa: E402

RESULTS = ROOT / "support/results.json"
SCOPE = ROOT / "support/scope.json"
HF_MIRROR = "https://hf-mirror.com"


def task_row(scope, task):
    wanted = "task:" + task
    for row in scope["upstream_features"]:
        if row["id"] == wanted:
            return row
    raise ValueError("Unknown official task: " + task)


def run_name(task, device):
    import validation_report

    return "guide-" + validation_report.anchor(task) + "-" + device


def configure_environment():
    # The Hub is not reachable from this machine; the mirror serves the same
    # repository ids and file contents, so official examples keep their identity.
    os.environ.setdefault("HF_ENDPOINT", HF_MIRROR)
    os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "32")
    os.environ.setdefault("OMP_NUM_THREADS", "32")


def write_evidence(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x") as stream:
        json.dump(record, stream, indent=2)
        stream.write("\n")


def _cleanup(path):
    # Worker threads of the compatibility DataLoader may still flush; a partial
    # scratch tree must never turn a passing workflow into a failure.
    shutil.rmtree(path, ignore_errors=True)


def verify_patched_framework(manifest_path):
    """Verify a declared, minimal framework patch on top of the pinned payload."""
    import hashlib
    import importlib.metadata as md

    manifest = json.loads(Path(manifest_path).read_text())
    if manifest.get("base_commit") != config()["core_commit"]:
        raise ValueError("Framework patch was made on a different pinned commit")
    expected = json.loads((ROOT / "upstream/framework.json").read_text())["package_files"]
    base = Path(md.distribution("jittor").locate_file("")).resolve()
    actual = {}
    for root in {Path(path).parts[0] for path in expected}:
        actual.update({root + "/" + key: value for key, value in inventory(base / root).items()})
    patched = manifest["files"]
    if not set(patched) <= set(expected):
        raise ValueError("Framework patch declares files outside the locked payload")
    for path, digest in patched.items():
        if actual.get(path) != digest:
            raise ValueError("Installed patched file differs from its declaration: " + path)
    declared = dict(expected)
    declared.update(patched)
    if actual != declared:
        raise ValueError("Installed framework differs outside the declared patch")
    return {
        "base_commit": manifest["base_commit"],
        "patched_files": patched,
        "pull_request": manifest.get("pull_request"),
        "patch_sha256": hashlib.sha256(
            json.dumps(patched, sort_keys=True).encode()).hexdigest(),
    }


def _sanitize_path(value):
    if not isinstance(value, str) or not value.startswith("/"):
        return value
    candidate = Path(value)
    try:
        return candidate.relative_to(ROOT).as_posix()
    except ValueError:
        return candidate.name


def _sanitize_command(command):
    if not isinstance(command, str):
        return command
    cleaned = []
    for token in shlex.split(command):
        if "=" in token and token.startswith("--"):
            flag, val = token.split("=", 1)
            cleaned.append(f"{flag}={_sanitize_path(val)}")
        else:
            cleaned.append(_sanitize_path(token))
    return " ".join(shlex.quote(part) for part in cleaned)


def _sanitize_for_ledger(record):
    clean = deepcopy(record)
    if "evidence" in clean:
        clean["evidence"] = _sanitize_path(clean["evidence"])
    if "command" in clean:
        clean["command"] = _sanitize_command(clean["command"])
    if isinstance(clean.get("arrays"), dict) and "path" in clean["arrays"]:
        clean["arrays"]["path"] = _sanitize_path(clean["arrays"]["path"])
    if isinstance(clean.get("comparison"), dict) and "path" in clean["comparison"]:
        clean["comparison"]["path"] = _sanitize_path(clean["comparison"]["path"])
    if isinstance(clean.get("execution_environment"), dict):
        nvcc = clean["execution_environment"].get("nvcc_path")
        if nvcc:
            clean["execution_environment"]["nvcc_path"] = _sanitize_path(nvcc)
    reported = clean.get("assertions", {}).get("reported")
    if isinstance(reported, dict):
        loader = reported.get("stateful_loader")
        if isinstance(loader, dict) and "source" in loader:
            loader["source"] = _sanitize_path(loader["source"])
        resume = reported.get("resume")
        if isinstance(resume, dict):
            for child in resume.get("children", []):
                if isinstance(child, dict):
                    if "record_path" in child:
                        child["record_path"] = _sanitize_path(child["record_path"])
                    if isinstance(child.get("arrays"), dict) and "path" in child["arrays"]:
                        child["arrays"]["path"] = _sanitize_path(child["arrays"]["path"])
                    child_loader = child.get("stateful_loader")
                    if isinstance(child_loader, dict) and "source" in child_loader:
                        child_loader["source"] = _sanitize_path(child_loader["source"])
    return clean


def record_success(record):
    ledger_record = _sanitize_for_ledger(record)
    name = ledger_record["run_name"]
    results = json.loads(RESULTS.read_text())
    results.setdefault("official_runs", {})[name] = ledger_record
    RESULTS.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")

    scope = json.loads(SCOPE.read_text())
    row = task_row(scope, record["task"])
    source = record.get("framework_source")
    # A note that only restates an already declared scope exclusion is not an
    # uncovered limitation; keeping it would downgrade every device of the row.
    excluded = row.get("scope_exclusions") or ""
    limitations = [note for note in record.get("assertions", {}).get("notes", [])
                   if note and note not in excluded]
    if source:
        reference = source.get("pull_request") or "Jittor/jittor#18065"
        limitations.insert(0, "Jittor core fix required: verified against declared patch "
                              f"{source['patch_sha256'][:16]} on pinned "
                              f"{source['base_commit'][:12]} "
                              f"({reference}, assumed to merge)")
    if limitations:
        row["limitations"] = "; ".join(dict.fromkeys(limitations))
    else:
        # A later run with no uncovered notes must clear earlier limitation
        # text; otherwise a patched record's text outlives the patch.
        row.pop("limitations", None)
    row["backends"][record["device"]] = {
        "status": "bounded_pass" if source else "supported",
        "run_id": name,
        "selection": {
            "workflow": record["task"],
            "input": record["selection"]["input"],
            "device": record["device"],
        },
    }
    SCOPE.write_text(json.dumps(scope, indent=2, ensure_ascii=False) + "\n")
    return name


def record_blocked(task, device, reason):
    scope = json.loads(SCOPE.read_text())
    row = task_row(scope, task)
    row["backends"][device] = {"status": "blocked", "scope": reason}
    SCOPE.write_text(json.dumps(scope, indent=2, ensure_ascii=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=("jittor", "torch"), default="jittor")
    parser.add_argument("--task", required=True, help="official task id, e.g. docs/source/process.mdx#map")
    parser.add_argument("--device", choices=("cpu", "cuda", "ascend"), default="cpu")
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--record", action="store_true", help="link a real outcome into support records")
    parser.add_argument("--optional-path", action="append", default=[], help="dependency overlay directory")
    parser.add_argument("--asset-root", type=Path, help="external directory with the selected hash-locked inputs")
    parser.add_argument("--patched-framework", type=Path,
                        help="JSON manifest of the declared Jittor core patch installed in the venv")
    args = parser.parse_args()
    if args.backend != "jittor" and (args.record or args.patched_framework):
        parser.error("--record and --patched-framework apply only to the Jittor candidate")

    out = args.evidence.resolve()
    if ROOT == out or ROOT in out.parents:
        raise ValueError("Evidence must be outside the checkout")
    configure_environment()
    patched = verify_patched_framework(args.patched_framework) if args.patched_framework else None
    for entry in reversed(args.optional_path):
        sys.path.insert(0, str(Path(entry).resolve()))

    lock = check_source()
    task = args.task
    registry = scenarios.load_all()
    if task not in registry:
        raise ValueError("No executable scenario registered for " + task)
    import inspect
    scenario_file = Path(inspect.getsourcefile(registry[task])).resolve().relative_to(ROOT).as_posix()

    record = {
        "kind": "guide-task",
        "task": task,
        "run_name": run_name(task, args.device) + ("-native" if args.backend == "torch" else ""),
        "backend": args.backend,
        "device": args.device,
        "upstream_commit": lock["commit"],
        "upstream": installed(),
        "framework_commit": config()["core_commit"] if args.backend == "jittor" else None,
        "command": " ".join(shlex.quote(part) for part in sys.argv),
        "evidence": str(out),
        "endpoint": os.environ.get("HF_ENDPOINT"),
        "selection": {"input": "documented representative configuration"},
        "execution_environment": {key: os.environ.get(key) for key in (
            "CUDA_VISIBLE_DEVICES", "CUDA_LAUNCH_BLOCKING", "JT_BACKEND", "nvcc_path")},
        "validation_source": {
            "schema_version": 2,
            "commit": subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip(),
            "files": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                      for name in sorted(source_files(scenario_file, task))}},
    }
    code = 1
    work = tempfile.mkdtemp(prefix="guide-task-", dir=os.environ.get("TMPDIR"))
    try:
        with runtime(args.backend, args.device, verify_framework=patched is None) as (torch, identity):
            record.update(identity)
            # This runner is the reviewed acceptance protocol for guide tasks:
            # every tensor value is checked for Jittor ownership and the declared
            # device, and the runtime forbids backend fallback for the whole run.
            record["device_acceptance"] = True
            record["placement_scope"] = (
                "Tensor ownership and explicit per-boundary placement asserted; host "
                "preprocessing stays on CPU and consumer tensors use the declared device")
            if patched:
                record["framework_source"] = patched
                record["framework_payload_sha256"] = patched["patch_sha256"]
            context = scenarios.Context(torch_device(args.device), work, backend=args.backend,
                                        asset_root=args.asset_root,
                                        evidence_root=out.parent / (out.stem + '-children'))
            scenario = registry[task]
            record["scenario"] = f"{scenario.__module__}.{scenario.__name__}"
            result = scenario(context) or {}
            if args.device in ("cuda", "ascend") and not any(
                    check["name"] and isinstance(check["observed"], dict)
                    and check["observed"].get("owner") == record["tensor_owner"]
                    and check["observed"].get("device") == torch_device(args.device)
                    for check in context.checks):
                raise scenarios.ScenarioFailed(
                    "CUDA run asserted no tensor placement; run this data workflow on CPU")
            record["assertions"] = {
                "checks": context.checks,
                "notes": context.notes,
                "optional_dependencies": context.optional_dependencies,
                "reported": result,
            }
            if context.arrays:
                import numpy as np
                arrays_path = out.with_suffix(".npz")
                with arrays_path.open("xb") as stream:
                    np.savez(stream, **context.arrays)
                record["arrays"] = {"path": str(arrays_path),
                    "sha256": hashlib.sha256(arrays_path.read_bytes()).hexdigest(),
                    "entries": {name: {"shape": list(array.shape), "dtype": str(array.dtype)}
                                for name, array in context.arrays.items()}}
            code = 0
        record.update(identity)
    except ScenarioBlocked as error:
        _cleanup(work)
        record.update(exit_code=2, outcome="blocked", error="ScenarioBlocked: " + str(error))
        write_evidence(out, record)
        if args.record:
            record_blocked(task, args.device, str(error))
        print("BLOCKED: " + str(error))
        return 0
    except Exception as error:
        record.update(exit_code=1, outcome="failed", error=type(error).__name__ + ": " + str(error))
        traceback.print_exc()
    finally:
        _cleanup(work)
    if code == 0:
        record["outcome"] = "passed"
        record["exit_code"] = 0
    write_evidence(out, record)
    if code != 0:
        print("FAILED: " + record["error"])
        return code
    if args.record:
        record_success(record)
        print("Recorded " + record["run_name"] + " -> " + str(out))
    else:
        print("Passed " + task + " (" + args.device + ") -> " + str(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
