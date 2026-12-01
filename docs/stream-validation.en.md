# Food101 streaming and conversion validation

[中文](stream-validation.md)

This page describes the complete selected configuration for `docs/source/stream.mdx#convert-from-a-dataset` and its opt-in Parquet resource repair. This historical extra validation profile was recorded while the default configuration used local commit `e9f936937565ecf5608eabaa86b82f91385fcd60` (the default pin has since moved to published commit `9c418cc7333512a197df6c07e0d0a01c6951a1bf`). This extra validation profile uses local core `f287acdd77200d9cc1c721342409bfa1915ef1dd`; `upstream/stream-framework.json` locks every package file from its non-editable wheels. That core is unpublished and requires the delivered local wheels. Do not assume GitHub can download this commit.

Extra-profile results do not enter the default support matrix. `probe_stream_conversion.py` produces source-development evidence; `probe_stream_artifacts.py` verifies the actual installed artifacts before running the same workload. Both emit `acceptance_import_allowed=false` and provide no `--record` option. Historical default-core results retain their original identities. Promoting this profile requires integrating and publishing the core, updating source locks, and revalidating affected claims.

## Data, sharding and computation boundaries

The fixed dataset is `ethz/food101`, revision `83488de741c1bd1ce27aa6a2b33e19c7bdf92ca9`. The complete train split has 75,750 rows in 8 source Parquet files totalling 3,798,520,995 bytes; preparation checks upstream LFS SHA256 and sizes. A complete saved Arrow dataset adds only an integer `_source_row` index. `support/stream-profile.json` locks Arrow files and the native reference's selected images, preserving their original resolutions.

Each conversion starts with `to_iterable_dataset(num_shards=64)` followed by `shuffle(seed=42, buffer_size=10000)`. Datasets 5.0.1 defaults to `max_buffer_input_shards=10`, producing 6 logical shards. A second explicit configuration uses `max_buffer_input_shards=1`, preserving 64 logical shards. Four real CPU worker processes load 64 original-resolution images per configuration with `batch_size=1`; every source row, label, complete pixel hash and worker ID is checked, followed by worker shutdown. A real Hub streaming call reads four additional original-resolution images.

The 132 images produce 671 complete arrays: raw uint8 pixels, common NumPy-preprocessed float32 inputs, device square outputs, mean losses, all input gradients, integer labels/row indices/worker IDs and a device integer consumer. Preprocessing keeps CPU semantics, followed by explicit transfer to the declared CPU/CUDA device. The consumer has no trainable parameters. Pixels, inputs and integers compare exactly. Floating budgets are predeclared as `atol=rtol=1e-6`, with stricter gradient `atol=1e-9`, plus zero-pattern and non-finite checks. The candidate requires actual Jittor tensors and zero fallback in parent and worker processes; CUDA runs asynchronously.

## Explicit Parquet reader ownership

With Datasets 5.0.1 / PyArrow 26.0.0, early remote Parquet exit can abort the interpreter after numerical results have already been written. Explicit generator close, GC, disabled prebuffer and merely widening the old version guard did not fix this reproduction. Upstream context is available in [Datasets #8793](https://github.com/huggingface/datasets/issues/8793) and [Arrow #45214](https://github.com/apache/arrow/issues/45214). The local reproduction and actual process teardown establish the repair's evidence here.

`jittor_datasets.parquet_cleanup.parquet_stream_cleanup()` scopes a replacement of `fragment.to_batches(...)` with a context-owned `fragment.scanner(...).to_reader()`, closing the reader before its underlying Python file. Columns, filters, scan options, threads, prefetch and conversions remain unchanged. Native Torch and Jittor use the identical repair. Importing the package activates no patch and imports no Jittor.

The repair requires the exact dependency versions, original method source SHA256 and a single transformed AST SHA256. It rejects nested activation, changed sources and duplicate ownership. Exceptions restore the original method; an external ownership conflict preserves the external modification and raises. Close the iterator inside the scope:

```python
from datasets import load_dataset
from jittor_datasets.parquet_cleanup import parquet_stream_cleanup

with parquet_stream_cleanup():
    dataset = load_dataset("ethz/food101", split="train", streaming=True,
        revision="83488de741c1bd1ce27aa6a2b33e19c7bdf92ca9")
    iterator = iter(dataset)
    try:
        sample = next(iterator)
    finally:
        iterator.close()
        del iterator, dataset
```

## Execution and evidence

Install delivered core, compat and integration wheels into an independent environment, retain a separate genuine PyTorch environment, and remove source-path injection. Delivery scripts generate the integration artifact lock with build commit and installed package hashes. Keep data and runtime assets outside the checkout. `ASSETS` refers to the directory containing the locked `food101-train-arrow` dataset:

```bash
PYTHONPATH= python tools/run_stream_probe.py --python "$CANDIDATE" \
  --device cuda --asset-root "$ASSETS" \
  --integration-lock "$STATE/datasets-artifact-lock.json" \
  --evidence "$STATE/food101-installed-cuda.json"

python tools/compare_stream_probe.py \
  --reference "$STATE/food101-source-native-cuda-r3.json" \
  --candidate "$STATE/food101-installed-cuda.json" \
  --output "$STATE/food101-installed-cuda-comparison.json"
```

An outer supervisor must write the matching `.process.json` after the interpreter terminates, with `kind=supervised-process-exit`, `actual_exit_code=0` and `raw_sha256` matching the raw JSON. Delivery retains that supervisor. An internal `outcome=passed` or self-reported `exit_code=0` cannot establish clean teardown. The comparator verifies identical shared executed workload bytes, upstream version, fixed inputs, complete arrays, GPU UUID, fallback and reader-repair identity. Each entry point and source commit retains its own identity. CPU receives the same paired comparison.

Host contracts cover version/source guards, nested scopes, exception rollback, external ownership conflicts, nonzero process exits, missing receipts and modified records. The public DataLoader process repair belongs to the local core and is not copied into this repository. Its ordinary DataLoader path supports fork and CPU worker outputs. StatefulDataLoader retains its explicit thread path, and iterable checkpoints remain limited to `num_workers=0`. This configuration does not grant other start methods, multi-GPU training, performance or complete streaming masked-LM training acceptance.

## Frozen execution records

The [extra-profile evidence index](../support/stream-evidence.json) retains six producer runs, four complete-array comparisons, and SHA256 for each raw record, array archive and outer process-exit receipt. Source and installed-artifact runs both pass the 671-array comparison on CPU/CUDA. Square outputs and all input gradients match exactly; maximum mean-loss difference is `5.960464477539063e-8`, within the original budget. The integration artifact was built from `c118e69f9af4ffe276d2e4e795d58262077b754d`, with a separate genuine PyTorch reference.

All 88 host contracts pass. Installed core process contracts pass 11 tests per CPU/CUDA device with zero fallback. The source CUDA core tier reports 380 passed, 10 skipped and 2 expected failures; its log identity is retained. This is not whole-tree acceptance. Execution uses NVIDIA A800 80GB PCIe. The original abort and unsuccessful repair attempts remain preserved and do not enter passing evidence. Default official task states retain their original core identities.
