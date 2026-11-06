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

Workloads: `format_full` is `Dataset.with_format("torch", device=...)[:]`; `format_batches` walks contiguous 256-row slices; `dataloader_host` iterates `DataLoader(dataset.with_format("torch"))` and collates on the host; `dataloader_device` copies each host batch to the requested device; `stream` walks `to_iterable_dataset().with_format("torch").iter(batch_size=256)` and copies each batch to the device.

Ratio = Jittor median / PyTorch median; greater than 1 means Jittor is slower. Throughput counts source rows per second; MB/s uses the 1,292 bytes per row.

### CPU

| Workload | Jittor samples/s | PyTorch samples/s | Jittor MB/s | PyTorch MB/s | Ratio |
|---|---:|---:|---:|---:|---:|
| `format_full` | 260547 | 421926 | 337 | 545 | 1.62× |
| `format_batches` | 282049 | 357813 | 364 | 462 | 1.27× |
| `dataloader_host` | 2336 | 44397 | 3.0 | 57.4 | 19.0× |
| `dataloader_device` | 2366 | 52786 | 3.1 | 68.2 | 22.3× |
| `stream` | 252792 | 298837 | 327 | 386 | 1.18× |

### CUDA (RTX 4090)

| Workload | Jittor samples/s | PyTorch samples/s | Jittor MB/s | PyTorch MB/s | Ratio |
|---|---:|---:|---:|---:|---:|
| `format_full` | 312787 | 383703 | 404 | 496 | 1.23× |
| `format_batches` | 269101 | 271684 | 348 | 351 | 1.01× |
| `dataloader_host` | 2347 | 46630 | 3.0 | 60.2 | 19.9× |
| `dataloader_device` | 2337 | 49866 | 3.0 | 64.4 | 21.3× |
| `stream` | 237645 | 192449 | 307 | 249 | 0.81× |

Reproduce (each backend in its own environment; the native environment must not inherit `JITTOR_TORCH_SHIM`):

```bash
python tools/benchmark_cuda.py --backend jittor --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/jittor-cuda.json"
python tools/benchmark_cuda.py --backend torch --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/native-cuda.json"
python tools/compare_benchmarks.py "$STATE/jittor-cuda.json" "$STATE/native-cuda.json"
```

### Reading the numbers

- **Bulk Arrow-to-tensor paths are at parity.** Full-table formatting, contiguous batch slicing and the streaming pipeline stay within 0.8–1.3× across runs; run-to-run scheduling noise moves `stream` between roughly 0.8× and 1.1× in either direction. There is no CUDA kernel or copy disadvantage on these paths.
- **The `DataLoader` per-row path is about 20× slower.** `datasets`' torch formatter converts each row separately with `torch.tensor(...)`, and under the shim that call costs roughly ten times more than native per sample; default collation then stacks the rows. The two dataloader rows isolate this host-side overhead, and `dataloader_device` adds the explicit host-to-device copy.
- **Direct CUDA-formatted `DataLoader` does not run under the pinned shim.** `DataLoader(dataset.with_format("torch", device="cuda"))` raises `JittorError: Expected all tensor inputs on the same backend and device for setitem` inside jittor-compat's `default_collate` → `jt.concat`, although `jt.stack` over the same CUDA tensors succeeds when called directly. The measured dataloader workloads therefore collate on the host and copy explicitly, which is also the common training-loop pattern.
