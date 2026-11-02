# 常用任务测速

[中文](benchmarks.md) · [English](benchmarks.en.md)

任务：`map`、`filter`，使用内存 Arrow 数据。

```bash
python tools/benchmark.py --task map --size 10000 --warmup 2 --iterations 5 --output "$STATE/benchmark.json"
python tools/compare_benchmarks.py "$STATE/reference.json" "$STATE/candidate.json"
```

计时覆盖同步完成的 Arrow/Rust host 调用，排除输入创建。记录输入规模、源码/wheel 身份、CPU、线程设置、预热、逐轮时间和进程峰值 RSS。RSS 为进程整体峰值。比较器要求工作负载、硬件和版本一致。
