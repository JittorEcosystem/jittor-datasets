# Common-task benchmarks

[中文](benchmarks.md) · [English](benchmarks.en.md)

Tasks: `map`, `filter` over in-memory Arrow data.

```bash
python tools/benchmark.py --task map --size 10000 --warmup 2 --iterations 5 --output "$STATE/benchmark.json"
python tools/compare_benchmarks.py "$STATE/reference.json" "$STATE/candidate.json"
```

Timing covers completed eager Arrow/Rust host calls, excluding input creation. Records include size, source/wheel identity, CPU, thread settings, warmup, iteration times and process peak RSS. RSS covers the whole process. Comparison requires matching workload, hardware and versions.

## CUDA tensor interop: Jittor versus native PyTorch

Both backends format the same in-memory Arrow dataset with the same row order, dtypes and device. The dataset has 32,768 rows with `input_ids` (int32, 256), `attention_mask` (int8, 256), `labels` (int64) and `score` (float32), 1,292 bytes per row (42.3 MB). Jittor is 2.0.2 at `fead33fb`; the native reference is PyTorch 2.11.0+cu126 with datasets 5.0.1. Measured 2026-11-06 on an NVIDIA RTX 4090 (CUDA) and an AMD EPYC 7763 (CPU), 8 host threads, warmup 2 and 5 measured iterations, with a synchronize after every iteration; the median is reported and the cold start is kept separately in the JSON. Every workload checks tensor owner, device, dtype, shape and the first-row values against the source arrays.

Comparison modes used on this page:

- **Mode A** - released-pin Jittor default vs native PyTorch default, eager, no candidate patch. Jittor uses its pinned framework; native disables TF32. These rows describe the released framework.
- **Mode B** - candidate jittor-compat fix vs native PyTorch default, eager. The candidate column is **not the released pin** and is not covered by the pinned framework identity.

Both DataLoaders in Mode A use `num_workers=0`; that is the like-for-like parity setting. jittor-compat serializes `num_workers>0` (worker threads, and serial fetching when a batch builds Vars) for graph-safety reasons, so a comparison that gave native extra worker processes while Jittor stayed serial would not be like-for-like; no such mixed number is reported. The per-row gap below is therefore the `num_workers=0` parity comparison, not a worker-parallelism comparison.

Workloads: `format_full` is `Dataset.with_format("torch", device=...)[:]`; `format_batches` walks contiguous 256-row slices; `dataloader_host` iterates `DataLoader(dataset.with_format("torch"), num_workers=0)` and collates on the host; `dataloader_device` copies each host batch to the requested device; `dataloader_format_device` iterates a DataLoader over tensors already formatted on the device; `stream` walks `to_iterable_dataset().with_format("torch").iter(batch_size=256)` and copies each batch to the device.

Ratio = Jittor median / PyTorch median; greater than 1 means Jittor is slower. Throughput counts source rows per second; MB/s uses the 1,292 bytes per row.

### CPU

| Mode | Workload | Jittor samples/s | PyTorch samples/s | Jittor MB/s | PyTorch MB/s | Ratio |
|:---:|---|---:|---:|---:|---:|---:|
| A | `format_full` | 260547 | 421926 | 337 | 545 | 1.62× |
| A | `format_batches` | 282049 | 357813 | 364 | 462 | 1.27× |
| A | `dataloader_host` | 2336 | 44397 | 3.0 | 57.4 | 19.0× |
| A | `dataloader_device` | 2366 | 52786 | 3.1 | 68.2 | 22.3× |
| A | `stream` | 252792 | 298837 | 327 | 386 | 1.18× |

### CUDA (RTX 4090)

| Mode | Workload | Jittor samples/s | PyTorch samples/s | Jittor MB/s | PyTorch MB/s | Ratio |
|:---:|---|---:|---:|---:|---:|---:|
| A | `format_full` | 275302 | 377646 | 356 | 488 | 1.37× |
| A | `format_batches` | 215175 | 270584 | 278 | 350 | 1.26× |
| A | `dataloader_host` | 2017 | 47355 | 2.6 | 61.2 | 23.5× |
| A | `dataloader_device` | 2060 | 51391 | 2.7 | 66.4 | 24.9× |
| A | `dataloader_format_device` | raises `JittorError` | 49072 | — | 63.4 | — |
| A | `stream` | 213213 | 241982 | 276 | 313 | 1.13× |

Reproduce (each backend in its own environment; the native environment must not inherit `JITTOR_TORCH_SHIM`):

```bash
python tools/benchmark_cuda.py --backend jittor --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/jittor-cuda.json"
python tools/benchmark_cuda.py --backend torch --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/native-cuda.json"
python tools/compare_benchmarks.py "$STATE/jittor-cuda.json" "$STATE/native-cuda.json"
```

### Candidate compat fix: CUDA-formatted DataLoader (Mode B; not the released pin)

Pinned jittor-compat raises

```
JittorError: Expected all tensor inputs on the same backend and device for setitem
```

for `DataLoader(dataset.with_format("torch", device="cuda"))`: `default_collate` ran `jt.stack` under an ambient CPU placement, so `jt.concat`'s destination was on the host while the inputs were CUDA. `uyzhang/jittor` PR #20 (merged into the integration head `0125d95`, commit `b134b95`) collates with `default_placement=False`, so the result follows the inputs. This repository remains pinned at `fead33f`, which does not contain the fix, so these rows stay Mode B. Measured with a job-scoped overlay of the pinned package (`--candidate-overlay`, only `compat/torch/installers/data.py` replaced; SHA-256 `7a261907…ba13997`); no venv was mutated and no pinned identity is claimed for these rows. These rows are Mode B; the candidate column is not the released pin.

| Mode | Workload | Pinned Jittor | Candidate fix | PyTorch | Candidate vs pinned | Candidate vs PyTorch |
|:---:|---|---:|---:|---:|---:|---:|
| B | `format_full` | 275302 | 271806 | 377646 | 0.99× | 0.72× |
| B | `format_batches` | 215175 | 223140 | 270584 | 1.04× | 0.82× |
| B | `dataloader_host` | 2017 | 2017 | 47355 | 1.00× | 0.043× |
| B | `dataloader_device` | 2060 | 2014 | 51391 | 0.98× | 0.039× |
| B | `dataloader_format_device` | raises `JittorError` | 1697 | 49072 | path fixed | 0.035× |
| B | `stream` | 213213 | 199888 | 241982 | 0.94× | 0.83× |

The candidate numbers are samples/s; existing workloads stay within run-to-run noise. The fixed path now works but is about 29× slower than native and slightly slower than host collation plus one explicit device copy (1697 vs 2014 samples/s), because it pays a per-sample host-to-device copy before the stack. Collation on CPU is placement-neutral, so the CPU table is unchanged. Reproduce with the same command plus `--candidate-overlay "$STATE/overlay"`; the overlay must contain the candidate `jittor/compat/torch/installers/data.py`.

### Reading the numbers

- **Bulk Arrow-to-tensor paths are at parity.** Full-table formatting, contiguous batch slicing and the streaming pipeline stay within 0.8–1.3× across runs; run-to-run scheduling noise moves `stream` between roughly 0.8× and 1.1× in either direction. There is no CUDA kernel or copy disadvantage on these paths.
- **The Mode A `DataLoader` per-row path is about 20-25× slower with `num_workers=0` on both sides.** A bounded root-cause investigation (2026-11-06) shows the gap is structural rather than one slow wrapper:
  - Native PyTorch's DataLoader finds `datasets`' `__getitems__` and formats the whole batch slice once; compat's DataLoader calls `dataset[i]` row by row. A literal `__getitems__` port was measured and is 9× *worse* under Jittor (4.31 ms/sample vs 0.47 ms), because `datasets` splits the formatted batch with per-row Jittor indexing.
  - Compat `torch.tensor(ndarray, dtype=...)` costs 17-33 µs/sample here versus 2.5-3.5 µs native. A narrow fast path for host ndarrays cut that to 10-16 µs, but it is under 10% of the 360-470 µs/sample row-formatting cost, so it was not adopted.
  - Jittor `jt.stack` collation of 256 rows costs 10.2 ms/batch (40 µs/sample) versus 0.35 ms (1.35 µs/sample) native.
  The per-row gap is therefore documented, not claimed fixed; closing it needs a batched DataLoader fetch plus a batch-stack fast path.
- **Direct CUDA-formatted `DataLoader` is a correctness gap in the pinned shim, fixed upstream by `uyzhang/jittor` PR #20 (merged into integration head `0125d95`, not in this repository's `fead33f` pin).** `DataLoader(dataset.with_format("torch", device="cuda"))` raised `JittorError: Expected all tensor inputs on the same backend and device for setitem` inside jittor-compat's `default_collate` → `jt.concat`, although `jt.stack` over the same CUDA tensors succeeded when called directly. The candidate table above shows the fixed path; it remains slower than host collation plus an explicit copy and far behind native.
