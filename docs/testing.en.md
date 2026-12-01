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

Recorded CPU configuration (on published `Jittor/jittor` `2.0-refactor` commit `9c418cc73335`): with Polars installed, all 25 configured offline and official Torch formatter nodes pass (0 skipped, zero fallback); on RTX 4090 CUDA, the official Torch formatter nodes and explicit `TorchFormatter(device="cuda")` placement also pass with zero fallback. The local 2×2 int64 formatting example matches the fixed expected values in both environments.

After a framework re-pin, installation dependencies, source locks and execution records must identify the same revision. Historical evidence remains in prior Git revisions; current support pages are generated from records accepted by the current validation rules. Device applicability follows the actual data or storage workflow.

Image preprocessing is checked at its actual boundaries: PIL decoding, ColorJitter and ToTensor run on CPU; the application explicitly transfers tensors before device computation. The `image_process.mdx` scenario checks ownership and placement of host preprocessing, device inputs, complete outputs, loss and input gradients. The consumer has no trainable parameters. Full arrays are written to external NPZ evidence, with fallback forbidden throughout the candidate run. Stochastic augmentation is checked against the host result within each runtime. Cross-framework comparison uses the same deterministic PIL image: CPU ToTensor output must match exactly; device consumer outputs, loss and all input gradients use the predeclared `atol=1e-6, rtol=1e-6`. This does not claim identical RNG streams, model training or performance acceptance.

```bash
# Use independent native PyTorch CUDA and Jittor CUDA interpreters on the same GPU UUID.
python tools/run_guide_tasks.py --backend torch --task docs/source/image_process.mdx --device cuda --evidence "$STATE/image-native.json"
python tools/run_guide_tasks.py --backend jittor --task docs/source/image_process.mdx --device cuda --evidence "$STATE/image-candidate.json"
python tools/compare_guide_arrays.py --reference "$STATE/image-native.json" --candidate "$STATE/image-candidate.json" --output "$STATE/image-comparison.json" --record
python tools/support_matrix.py --update
```

The CUDA comparison requires a single physical GPU UUID in `CUDA_VISIBLE_DEVICES`, with `CUDA_LAUNCH_BLOCKING` unset or `0`. Native guide runs cannot grant candidate support via `--record`; the comparison tool imports the candidate only after the full-array checks pass. Historical failures and blocked evidence retain their original paths and source identities.

The complete format-guide protocol is fixed by `tools/guide_protocols.py` and `support/format-profile.json`. In addition to torch/numpy/pandas/arrow, set_format and reset, it executes the documented BERT tokenizer with_transform and actual pydub AMR set_transform decoding, 8-to-16 kHz resampling, channel splitting and float32 normalization. External `--asset-root` provides the complete official FFmpeg AMR sample and codec manifest. Tool, shared-library and input hashes are checked before and after execution; binaries and audio stay outside Git. Only codec child processes clear incompatible LD_PRELOAD; Python computation retains its loader policy.

The selected inputs are two sentence pairs at a fixed BERT tokenizer revision (2 x 19 int64) and the complete 69,759 x 1 float32 audio. Tokenization stays on CPU before explicit transfer and integer GPU consumption. The audio comparison includes every decoded CPU value, device input, squared output, mean loss and all consumer input gradients. There are zero trainable parameters; integer tokens and host decoding carry no differentiation claim. Across 18 complete arrays, integers/data transfers must match exactly, floating consumer values use the predeclared atol=1e-6, rtol=1e-6, and zero patterns and finite values are checked. Installing or importing pydub alone does not complete this workflow.

```bash
# Run with independent native/Jittor interpreters and the locked ffmpeg/ffprobe on PATH.
python tools/run_guide_tasks.py --backend torch --task 'docs/source/process.mdx#format' --device cuda --asset-root "$ASSETS" --evidence "$STATE/format-native.json"
python tools/run_guide_tasks.py --backend jittor --task 'docs/source/process.mdx#format' --device cuda --asset-root "$ASSETS" --evidence "$STATE/format-candidate.json"
python tools/compare_guide_arrays.py --reference "$STATE/format-native.json" --candidate "$STATE/format-candidate.json" --output "$STATE/format-comparison.json" --record
```

The representative PyTorch interoperability configuration is fixed by `support/pytorch-profile.json`. Default formatting and DataLoader preprocessing retain CPU semantics; explicit `with_format(device=...)` and main-process consumers use the selected device. Comparisons retain all selected format tensors, 16 data/label rows, 10,000 disk rows, 128 iterable rows, and complete consumer outputs, mean loss and input gradients: 38 arrays in total. Consumers have no trainable parameters. Integer values, host inputs and device transfers match exactly; floating consumers retain `atol=1e-6, rtol=1e-6`, finite-value and zero-pattern checks.

Worker evidence includes actual PID, thread ID, logical worker ID, 313 batches and all 10,000 rows. The native reference runs two child processes. For this formatted pipeline, the current compatibility layer disables background fetching when it constructs Jittor Vars and fetches serially on the main thread. Complete data/consumer parity cannot establish process-worker semantics or performance; this gap remains a Partially verified limitation. Rank 0/1 splitting checks partition APIs and does not establish distributed CUDA training.

Continuation uses 64 fixed rows, two shards, batch size eight and `num_workers=0`, saving the real `StatefulDataLoader.state_dict()` after consuming 24 rows. One interpreter retains the uninterrupted reference and a separate fresh interpreter loads the saved state. All remaining 40 rows, consumer outputs, loss and input gradients must match exactly within each runtime. The native reference locks real torchdata 0.11.0 package bytes; the candidate identifies the functional framework-owned implementation and rejects import-only placeholders. On published `Jittor/jittor` `9c418cc73335`, `StatefulDataLoader.state_dict()` still returns `{}` and `load_state_dict()` is a no-op stub; the comparator enforces that this core gap is explicitly declared in limitations and verifies the remaining 28 complete arrays with zero fallback, keeping the task Partially verified until the core fix merges into `2.0-refactor`. This configuration does not establish multi-worker iterable continuation.

```bash
python tools/run_guide_tasks.py --backend torch --task docs/source/use_with_pytorch.mdx --device cuda --evidence "$STATE/interop-native.json"
python tools/run_guide_tasks.py --backend jittor --task docs/source/use_with_pytorch.mdx --device cuda --evidence "$STATE/interop-candidate.json"
python tools/compare_guide_arrays.py --reference "$STATE/interop-native.json" --candidate "$STATE/interop-candidate.json" --output "$STATE/interop-comparison.json" --record
```

The NIfTI and streaming guides now also have native-PyTorch vs Jittor L2 complete-array contracts in `tools/guide_protocols.py` (CPU and RTX 4090 CUDA, zero fallback, `atol=1e-6, rtol=1e-6`): `nifti_dataset.mdx` compares 6 complete 32³ volume/consumer/gradient arrays and completes `matplotlib` slice plotting, upgrading both CPU and CUDA to Verified; `stream.mdx#convert-from-a-dataset` compares 6 complete arrays (64-shard Food101 process-worker streaming remains tracked under the extra profile below), and `stream.mdx#stream-in-a-training-loop` compares 7 complete arrays (`IterableDataset.state_dict()` resume, `set_epoch` and device consumer/gradient, explicitly preserving the `9c418cc73335` `StatefulDataLoader` stub, `num_workers=4` and `distilbert` limitations), both remaining Partially verified. Because the prior local pin `e9f936937565` is unreachable upstream, default dependencies and all six CUDA-applicable tasks are converged onto published `9c418cc73335`.

The [prior-framework evidence archive](../support/prior-framework-evidence.json) retains upstream main's additional Ascend records with their original core pins and results-file hash. They require a new run on the current pin before granting current-device acceptance.

See [streaming and conversion validation](stream-validation.en.md) for complete selected Food101 sharding, real worker processes, remote streaming and the independent installed-artifact profile. This extra profile retains its own core/evidence identity and does not enter the default support matrix.
