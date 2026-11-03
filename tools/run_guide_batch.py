"""Execute every official guide task in one Slurm allocation and record evidence.

The driver runs ``tools/run_guide_tasks.py`` for each task in ``support/tasks.json``
order.  Every task is first executed on CPU with ``--record``; a task is then
executed again on CUDA only when its recorded checks prove a real
``jittor.Var`` tensor placement, because the runner rejects CUDA runs that
assert no tensor placement.  Evidence files live outside the checkout and a
failure is logged without stopping the remaining tasks.

Example (inside an allocation, after exporting the GPU environment)::

    python tools/run_guide_batch.py --evidence "$STATE/evidence" \
        --optional-path "$STATE/extras/apps" --optional-path "$STATE/extras/io" \
        --optional-path "$STATE/extras/media"
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from validation_report import anchor  # noqa: E402


def _outcome(path):
    try:
        record = json.loads(path.read_text())
    except Exception:
        return None
    return record.get("outcome")


def _tensor_placement(path):
    try:
        record = json.loads(path.read_text())
    except Exception:
        return False
    for check in record.get("assertions", {}).get("checks", []):
        observed = check.get("observed")
        if isinstance(observed, dict) and observed.get("owner") == "jittor.Var":
            return True
    return False


def run(task, device, evidence, optional, timeout, record=True):
    evidence.parent.mkdir(parents=True, exist_ok=True)
    evidence.unlink(missing_ok=True)
    command = [sys.executable, str(ROOT / "tools/run_guide_tasks.py"),
               "--task", task, "--device", device, "--evidence", str(evidence)]
    if record:
        command.append("--record")
    for path in optional:
        command += ["--optional-path", path]
    environment = dict(os.environ)
    environment["JT_BACKEND"] = "cuda" if device == "cuda" else "cpu"
    try:
        completed = subprocess.run(command, cwd=ROOT, env=environment, timeout=timeout)
        return completed.returncode, _outcome(evidence)
    except subprocess.TimeoutExpired:
        return 124, None
    except Exception as error:  # pragma: no cover - orchestration guard
        print(f"DRIVER ERROR {task} {device}: {type(error).__name__}: {error}", flush=True)
        return 1, None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--optional-path", action="append", default=[])
    parser.add_argument("--timeout", type=int, default=900)
    parser.add_argument("--only", action="append", default=[], help="task id to run")
    parser.add_argument("--skip-existing", action="store_true")
    parser.add_argument("--no-cuda", action="store_true")
    parser.add_argument("--no-record", action="store_true",
                        help="probe runs: write evidence without linking support records")
    args = parser.parse_args()
    record = not args.no_record

    root = args.evidence.resolve()
    if ROOT == root or ROOT in root.parents:
        raise ValueError("Evidence must be outside the checkout")
    tasks = json.loads((ROOT / "support/tasks.json").read_text())
    selected = [task for task in tasks if not args.only or task in set(args.only)]
    summary = []
    for index, task in enumerate(selected, 1):
        slug = anchor(task)
        prefix = f"[{index}/{len(selected)}] {task}"
        cpu_path = root / f"guide-{slug}-cpu.json"
        if args.skip_existing and _outcome(cpu_path) == "passed":
            cpu_rc, cpu_outcome = 0, "passed"
            print(prefix + " cpu=passed (existing)", flush=True)
        else:
            cpu_rc, cpu_outcome = run(task, "cpu", cpu_path, args.optional_path,
                                      args.timeout, record)
            print(prefix + f" cpu={cpu_outcome} rc={cpu_rc}", flush=True)
        cuda_outcome = "skipped"
        if cpu_outcome == "passed" and not args.no_cuda and _tensor_placement(cpu_path):
            cuda_path = root / f"guide-{slug}-cuda.json"
            cuda_rc, cuda_outcome = run(task, "cuda", cuda_path, args.optional_path,
                                        args.timeout, record)
            print(prefix + f" cuda={cuda_outcome} rc={cuda_rc}", flush=True)
        summary.append({"task": task, "cpu": cpu_outcome, "cuda": cuda_outcome})
        (root / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    passed = sum(row["cpu"] == "passed" for row in summary)
    cuda_passed = sum(row["cuda"] == "passed" for row in summary)
    blocked = sum(row["cpu"] == "blocked" for row in summary)
    print(f"SUMMARY cpu_passed={passed} cuda_passed={cuda_passed} "
          f"blocked={blocked} total={len(summary)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
