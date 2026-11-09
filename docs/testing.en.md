# Testing and acceptance

[中文](testing.md) · [English](testing.en.md)

```bash
python tools/run_host_tests.py
python tools/provenance.py
python tools/catalog.py
python tools/support_matrix.py
python tools/run_upstream_tests.py --backend host --suite offline --evidence "$STATE/official-host.json"
```

Official tests execute from an external temporary tree with original conftest, pytest configuration and fixtures. Suites are offline and reject network connections. Positional official paths or nodes replace the default selection. Complete installed wheel payload is checked before and after execution.

Data and Rust tokenization assertions are recorded as Host results. Tensor acceptance requires Jittor Tensor ownership, fixed core/compat source files, explicit device placement, zero fallback and an independent native PyTorch reference.

Guide tasks are accepted by `tools/run_guide_tasks.py`: the real Jittor runtime creates and sums a probe tensor on the requested device, requires zero fallback during execution, locks upstream, wheel and core/compat identity, and writes evidence outside the checkout. A declared patch manifest may carry a `pull_request` field, which bounded-pass limitation text cites. Tasks may declare `declared_scope` and `scope_exclusions`; only in-scope limitations affect the verification state, and exclusions are listed explicitly on the validation page. Device cells are judged from their own evidence: absent hardware leaves only that chip Unverified and does not downgrade a verified CPU/CUDA configuration to Partially verified. `support_matrix.py` emits a non-default status only when the claim has a matching execution record, device acceptance, scenario assertions and a declared patch when applicable; `blocked` claims must carry a reason and unexecuted configurations stay `unverified`. The pages render Verified only when a task has no uncovered-scope note and that device passes; other devices of the same task may stay Unverified.

```bash
# Independent native reference environment:
python -m pip install torch==2.11.0 --index-url https://download.pytorch.org/whl/cpu
python tools/run_example.py --backend torch --evidence "$STATE/example-torch.json"
```

Declare the representative script, input, dtype, device, tolerances and target level before execution. L1 checks execution; L2 compares outputs/state and relevant gradients under identical configurations; L3 checks multi-step state and save/reload; L4 uses realistic sizes, synchronized warmup and speed/peak-memory thresholds. Backward is not applicable to pure data/tokenization and its reason belongs in the configuration record.

```bash
JT_BACKEND=cpu JITTOR_TORCH_SHIM=1 python tools/run_upstream_tests.py \
  --backend jittor --suite torch-formatting --evidence "$STATE/formatting-jittor.json"
```

The test extra pins NumPy 2.2.6, PyArrow 26.0.0, pandas 3.1.0 and huggingface-hub 0.35.3 for the offline recipe. The three optional Polars extractor cases are skipped when Polars is absent.

Recorded CPU configuration: the offline suite has 18 passes and 3 optional Polars skips; the official Torch formatter has 4 passes on each of native PyTorch and Jittor. The local 2×2 int64 formatting example matches the fixed expected values in both environments.

After a framework re-pin, installation dependencies, source locks and execution records must identify the same revision. Historical evidence remains in prior Git revisions; current support pages are generated from records accepted by the current validation rules. Device applicability follows the actual data or storage workflow.

The [prior-framework evidence archive](../support/prior-framework-evidence.json) retains upstream main's additional Ascend records with their original core pins and results-file hash. They require a new run on the current pin before granting current-device acceptance.
