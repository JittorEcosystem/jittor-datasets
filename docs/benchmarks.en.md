# Common-task benchmarks

[中文](benchmarks.md) · [English](benchmarks.en.md)

Tasks: `map`, `filter` over in-memory Arrow data.

```bash
python tools/benchmark.py --task map --size 10000 --warmup 2 --iterations 5 --output "$STATE/benchmark.json"
python tools/compare_benchmarks.py "$STATE/reference.json" "$STATE/candidate.json"
```

Timing covers completed eager Arrow/Rust host calls, excluding input creation. Records include size, source/wheel identity, CPU, thread settings, warmup, iteration times and process peak RSS. RSS covers the whole process. Comparison requires matching workload, hardware and versions.
