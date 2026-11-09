# Common-task benchmarks

[中文](benchmarks.md) · [English](benchmarks.en.md)

Tasks: `map`, `filter` over in-memory Arrow data.

```bash
python tools/benchmark.py --task map --size 10000 --warmup 2 --iterations 5 --output "$STATE/benchmark.json"
python tools/compare_benchmarks.py "$STATE/reference.json" "$STATE/candidate.json"
```

Timing covers completed eager Arrow/Rust host calls, excluding input creation. Records include size, source/wheel identity, CPU, thread settings, warmup, iteration times and process peak RSS. RSS covers the whole process. Comparison requires matching workload, hardware and versions.

## CUDA tensor interop: Jittor versus native PyTorch

Both backends format the same in-memory Arrow dataset with the same row order, dtypes and device. The dataset has 32,768 rows with `input_ids` (int32, 256), `attention_mask` (int8, 256), `labels` (int64) and `score` (float32), 1,292 bytes per row (42.3 MB). Jittor is 2.0.2 with both the core and jittor-compat pinned at `0fa1e0a`; the native reference is PyTorch 2.11.0+cu126 with datasets 5.0.1. Measured 2026-11-09 on an NVIDIA RTX 4090 (CUDA) and an AMD EPYC 7763 (CPU), 8 host threads, warmup 2 and 5 measured iterations, with a synchronize after every iteration; the median is reported and the cold start is kept separately in the JSON. Every workload checks tensor owner, device, dtype, shape and the first-row values against the source arrays.

Comparison modes used on this page:

- **Mode A** - released-pin Jittor default vs native PyTorch default, eager, no candidate patch. Jittor uses its pinned framework; native disables TF32. These rows describe the released framework.
- **Mode B** - candidate jittor-compat fix vs native PyTorch default, eager. There are no Mode B rows this time: the former candidate fix is part of the released pin and appears as Mode A results.

Both DataLoaders in Mode A use `num_workers=0`; that is the like-for-like parity setting. jittor-compat serializes `num_workers>0` (worker threads, and serial fetching when a batch builds Vars) for graph-safety reasons, so a comparison that gave native extra worker processes while Jittor stayed serial would not be like-for-like; no such mixed number is reported. The per-row gap below is therefore the `num_workers=0` parity comparison, not a worker-parallelism comparison.

Workloads: `format_full` is `Dataset.with_format("torch", device=...)[:]`; `format_batches` walks contiguous 256-row slices; `dataloader_host` iterates `DataLoader(dataset.with_format("torch"), num_workers=0)` and collates on the host; `dataloader_device` copies each host batch to the requested device; `dataloader_format_device` iterates a DataLoader over tensors already formatted on the device; `stream` walks `to_iterable_dataset().with_format("torch").iter(batch_size=256)` and copies each batch to the device.

Ratio = Jittor median / PyTorch median; greater than 1 means Jittor is slower. Throughput counts source rows per second; MB/s uses the 1,292 bytes per row.

### CPU

| Mode | Workload | Jittor samples/s | PyTorch samples/s | Jittor MB/s | PyTorch MB/s | Ratio |
|:---:|---|---:|---:|---:|---:|---:|
| A | `format_full` | 245530 | 403318 | 317 | 521 | 1.64× |
| A | `format_batches` | 268201 | 309683 | 347 | 400 | 1.15× |
| A | `dataloader_host` | 67978 | 45231 | 88 | 58 | 0.67× |
| A | `dataloader_device` | 67862 | 50242 | 88 | 65 | 0.74× |
| A | `dataloader_format_device` | 68481 | 49620 | 88 | 64 | 0.72× |
| A | `stream` | 242569 | 215680 | 313 | 279 | 0.89× |

### CUDA (RTX 4090)

| Mode | Workload | Jittor samples/s | PyTorch samples/s | Jittor MB/s | PyTorch MB/s | Ratio |
|:---:|---|---:|---:|---:|---:|---:|
| A | `format_full` | 304767 | 358183 | 394 | 463 | 1.18× |
| A | `format_batches` | 251043 | 242898 | 324 | 314 | 0.97× |
| A | `dataloader_host` | 67746 | 42880 | 88 | 55 | 0.63× |
| A | `dataloader_device` | 66150 | 46691 | 85 | 60 | 0.71× |
| A | `dataloader_format_device` | 65906 | 45556 | 85 | 59 | 0.69× |
| A | `stream` | 225855 | 215862 | 292 | 279 | 0.96× |

Reproduce (each backend in its own environment; the native environment must not inherit `JITTOR_TORCH_SHIM`):

```bash
python tools/benchmark_cuda.py --backend jittor --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/jittor-cuda.json"
python tools/benchmark_cuda.py --backend torch --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/native-cuda.json"
python tools/compare_benchmarks.py "$STATE/jittor-cuda.json" "$STATE/native-cuda.json"
```

### Released candidate compat fix

`uyzhang/jittor` PR #25 (formatted datasets fetched as one column batch) and PR #20 (CUDA collation placement) are part of the pinned integration head `0fa1e0a`, so the former Mode B candidate rows are the Mode A results above: `dataloader_host` 67.9k rows/s, `dataloader_device` 67.9k and `dataloader_format_device` 68.5k on CPU. The harness keeps `--candidate-overlay` for future candidates; no candidate row is presented as released evidence here.

### Reading the numbers

- **The DataLoader fix is released and now ahead of native.** With the `0fa1e0a` pin, fetching one column batch and collating on the inputs' device moves `dataloader_host`, `dataloader_device` and `dataloader_format_device` from 19.0-24.9x slower to 1.35-1.58x faster (ratios 0.63-0.74); the CUDA `dataloader_format_device` path also turns from an error into a working 1.45x-faster path.
- **Batch and streaming paths are near parity or slightly ahead.** `format_batches` is 0.97x on CUDA and 1.15x on CPU; `stream` is 0.96x on CUDA and 0.89x on CPU. Host scheduling noise moves repeated runs by roughly ±10%.
- **`format_full` remains slower.** 1.18x on CUDA and 1.64x on CPU; the gap is table-wide tensor construction and the host data path, not a CUDA kernel or copy disadvantage.
- **The earlier root-cause survey stands as history.** The old pin's gap was not one slow wrapper: it was per-row `dataset[i]`, per-row `torch.tensor` and per-row `jt.stack` together. The current pin bypasses per-row formatting through the batch fetch rather than making those single calls fast.
