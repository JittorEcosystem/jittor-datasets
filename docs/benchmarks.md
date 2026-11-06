# 常用任务测速

[中文](benchmarks.md) · [English](benchmarks.en.md)

任务：`map`、`filter`，使用内存 Arrow 数据。

```bash
python tools/benchmark.py --task map --size 10000 --warmup 2 --iterations 5 --output "$STATE/benchmark.json"
python tools/compare_benchmarks.py "$STATE/reference.json" "$STATE/candidate.json"
```

计时覆盖同步完成的 Arrow/Rust host 调用，排除输入创建。记录输入规模、源码/wheel 身份、CPU、线程设置、预热、逐轮时间和进程峰值 RSS。RSS 为进程整体峰值。比较器要求工作负载、硬件和版本一致。

## CUDA 张量互操作：Jittor 与原生 PyTorch

两个后端格式化同一份内存 Arrow 数据集，行顺序、dtype 与设备一致。数据集 32,768 行，包含 `input_ids`（int32，256）、`attention_mask`（int8，256）、`labels`（int64）与 `score`（float32），每行 1,292 字节（共 42.3 MB）。Jittor 为 2.0.2（`fead33fb`）；原生参考为 PyTorch 2.11.0+cu126 与 datasets 5.0.1。测量日期 2026-11-06，设备为 NVIDIA RTX 4090（CUDA）与 AMD EPYC 7763（CPU），8 个主机线程，预热 2 轮、测量 5 轮，每轮后同步；表中为中位数，冷启动单独保留在 JSON 中。每个工作负载都校验张量所有者、设备、dtype、shape 以及首行数值与源数组一致。

工作负载：`format_full` 为 `Dataset.with_format("torch", device=...)[:]`；`format_batches` 遍历连续的 256 行切片；`dataloader_host` 迭代 `DataLoader(dataset.with_format("torch"))` 并在主机侧拼批；`dataloader_device` 再把每个主机批次复制到目标设备；`stream` 遍历 `to_iterable_dataset().with_format("torch").iter(batch_size=256)` 并把每个批次复制到设备。

比值 = Jittor 中位数 / PyTorch 中位数；大于 1 表示 Jittor 更慢。吞吐按源数据行/秒计；MB/s 按每行 1,292 字节计算。

### CPU

| 工作负载 | Jittor 行/秒 | PyTorch 行/秒 | Jittor MB/s | PyTorch MB/s | 比值 |
|---|---:|---:|---:|---:|---:|
| `format_full` | 260547 | 421926 | 337 | 545 | 1.62× |
| `format_batches` | 282049 | 357813 | 364 | 462 | 1.27× |
| `dataloader_host` | 2336 | 44397 | 3.0 | 57.4 | 19.0× |
| `dataloader_device` | 2366 | 52786 | 3.1 | 68.2 | 22.3× |
| `stream` | 252792 | 298837 | 327 | 386 | 1.18× |

### CUDA（RTX 4090）

| 工作负载 | Jittor 行/秒 | PyTorch 行/秒 | Jittor MB/s | PyTorch MB/s | 比值 |
|---|---:|---:|---:|---:|---:|
| `format_full` | 312787 | 383703 | 404 | 496 | 1.23× |
| `format_batches` | 269101 | 271684 | 348 | 351 | 1.01× |
| `dataloader_host` | 2347 | 46630 | 3.0 | 60.2 | 19.9× |
| `dataloader_device` | 2337 | 49866 | 3.0 | 64.4 | 21.3× |
| `stream` | 237645 | 192449 | 307 | 249 | 0.81× |

复现（每个后端在独立环境中运行；原生环境不得继承 `JITTOR_TORCH_SHIM`）：

```bash
python tools/benchmark_cuda.py --backend jittor --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/jittor-cuda.json"
python tools/benchmark_cuda.py --backend torch --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/native-cuda.json"
python tools/compare_benchmarks.py "$STATE/jittor-cuda.json" "$STATE/native-cuda.json"
```

### 结果解读

- **批量 Arrow 转张量路径基本持平。** 全表格式化、连续切片与流式管线多次运行都在 0.8–1.3× 之间；`stream` 会因主机调度噪声在约 0.8× 与 1.1× 之间双向波动。这些路径没有 CUDA 内核或拷贝劣势。
- **`DataLoader` 逐行路径约慢 20×。** `datasets` 的 torch formatter 对每一行单独调用 `torch.tensor(...)`，在 shim 下每次调用的开销约为原生的十倍，随后默认拼批再堆叠各行。两行 dataloader 数据隔离的是这部分主机侧开销，`dataloader_device` 另外包含显式的主机到设备复制。
- **固定版本的 shim 目前不能直接迭代 CUDA 格式的 `DataLoader`。** `DataLoader(dataset.with_format("torch", device="cuda"))` 会在 jittor-compat 的 `default_collate` → `jt.concat` 中抛出 `JittorError: Expected all tensor inputs on the same backend and device for setitem`，而对同一批 CUDA 张量直接调用 `jt.stack` 可以成功。因此测得的 dataloader 工作负载在主机侧拼批后显式复制，这也是常见的训练循环写法。
