# 常用任务测速

[中文](benchmarks.md) · [English](benchmarks.en.md)

任务：`map`、`filter`，使用内存 Arrow 数据。

```bash
python tools/benchmark.py --task map --size 10000 --warmup 2 --iterations 5 --output "$STATE/benchmark.json"
python tools/compare_benchmarks.py "$STATE/reference.json" "$STATE/candidate.json"
```

计时覆盖同步完成的 Arrow/Rust host 调用，排除输入创建。记录输入规模、源码/wheel 身份、CPU、线程设置、预热、逐轮时间和进程峰值 RSS。RSS 为进程整体峰值。比较器要求工作负载、硬件和版本一致。

## CUDA 张量互操作：Jittor 与原生 PyTorch

两个后端格式化同一份内存 Arrow 数据集，行顺序、dtype 与设备一致。数据集 32,768 行，包含 `input_ids`（int32，256）、`attention_mask`（int8，256）、`labels`（int64）与 `score`（float32），每行 1,292 字节（共 42.3 MB）。Jittor 为 2.0.2（核心与 jittor-compat 均固定为 `0fa1e0a`）；原生参考为 PyTorch 2.11.0+cu126 与 datasets 5.0.1。测量日期 2026-11-09，设备为 NVIDIA RTX 4090（CUDA）与 AMD EPYC 7763（CPU），8 个主机线程，预热 2 轮、测量 5 轮，每轮后同步；表中为中位数，冷启动单独保留在 JSON 中。每个工作负载都校验张量所有者、设备、dtype、shape 以及首行数值与源数组一致。

本页使用的比较模式：

- **模式 A** —— 固定版本 Jittor 默认配置 vs 原生 PyTorch 默认配置（eager），不含候选补丁；Jittor 使用固定框架，原生关闭 TF32。这些行描述的是已发布框架。
- **模式 B** —— 候选 jittor-compat 修复 vs 原生 PyTorch 默认配置（eager）。本次没有模式 B 行：原先的候选修复已进入固定版本，成为模式 A 结果。

模式 A 的两个 DataLoader 都使用 `num_workers=0`，这是同条件比较设置。jittor-compat 出于计算图安全会串行化 `num_workers>0`（工作线程；批次构建 Var 时串行取数），因此给原生额外工作进程、而 Jittor 保持串行的比较并非同条件；本页不报告这种混合数字。下面的逐行差距因此是 `num_workers=0` 的同条件比较，而不是工作进程并行度的比较。

工作负载：`format_full` 为 `Dataset.with_format("torch", device=...)[:]`；`format_batches` 遍历连续的 256 行切片；`dataloader_host` 迭代 `DataLoader(dataset.with_format("torch"), num_workers=0)` 并在主机侧拼批；`dataloader_device` 再把每个主机批次复制到目标设备；`dataloader_format_device` 直接在目标设备格式化后的张量上迭代 DataLoader；`stream` 遍历 `to_iterable_dataset().with_format("torch").iter(batch_size=256)` 并把每个批次复制到设备。

比值 = Jittor 中位数 / PyTorch 中位数；大于 1 表示 Jittor 更慢。吞吐按源数据行/秒计；MB/s 按每行 1,292 字节计算。

### CPU

| 模式 | 工作负载 | Jittor 行/秒 | PyTorch 行/秒 | Jittor MB/s | PyTorch MB/s | 比值 |
|:---:|---|---:|---:|---:|---:|---:|
| A | `format_full` | 245530 | 403318 | 317 | 521 | 1.64× |
| A | `format_batches` | 268201 | 309683 | 347 | 400 | 1.15× |
| A | `dataloader_host` | 67978 | 45231 | 88 | 58 | 0.67× |
| A | `dataloader_device` | 67862 | 50242 | 88 | 65 | 0.74× |
| A | `dataloader_format_device` | 68481 | 49620 | 88 | 64 | 0.72× |
| A | `stream` | 242569 | 215680 | 313 | 279 | 0.89× |

### CUDA（RTX 4090）

| 模式 | 工作负载 | Jittor 行/秒 | PyTorch 行/秒 | Jittor MB/s | PyTorch MB/s | 比值 |
|:---:|---|---:|---:|---:|---:|---:|
| A | `format_full` | 304767 | 358183 | 394 | 463 | 1.18× |
| A | `format_batches` | 251043 | 242898 | 324 | 314 | 0.97× |
| A | `dataloader_host` | 67746 | 42880 | 88 | 55 | 0.63× |
| A | `dataloader_device` | 66150 | 46691 | 85 | 60 | 0.71× |
| A | `dataloader_format_device` | 65906 | 45556 | 85 | 59 | 0.69× |
| A | `stream` | 225855 | 215862 | 292 | 279 | 0.96× |

复现（每个后端在独立环境中运行；原生环境不得继承 `JITTOR_TORCH_SHIM`）：

```bash
python tools/benchmark_cuda.py --backend jittor --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/jittor-cuda.json"
python tools/benchmark_cuda.py --backend torch --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/native-cuda.json"
python tools/compare_benchmarks.py "$STATE/jittor-cuda.json" "$STATE/native-cuda.json"
```

### 已发布的候选兼容修复

`uyzhang/jittor` PR #25（格式化数据集按列取批）与 PR #20（CUDA 拼批放置）已进入固定集成头 `0fa1e0a`，因此原先的模式 B 候选行已经成为上表的模式 A 结果：`dataloader_host` 67.9k 行/秒、`dataloader_device` 67.9k、`dataloader_format_device` 68.5k（CPU）。工具仍保留 `--candidate-overlay` 供未来候选测量，本页不再把候选行作为已发布证据。

### 结果解读

- **DataLoader 修复已发布并反超原生。** 固定 pin `0fa1e0a` 的按列取批与拼批放置让 `dataloader_host`/`dataloader_device`/`dataloader_format_device` 从慢 19.0–24.9× 变为快 1.35–1.58×（比值 0.63–0.74）；CUDA 的 `dataloader_format_device` 也从异常变为可执行且快 1.45×。
- **批量与流式路径基本持平或略快。** `format_batches` CUDA 0.97×、CPU 1.15×；`stream` CUDA 0.96×、CPU 0.89×。多次运行有约 ±10% 的主机调度噪声。
- **`format_full` 仍偏慢。** CUDA 1.18×、CPU 1.64×，差距来自整表格式化时的张量构造与主机数据路径，而不是 CUDA 内核或拷贝。
- **历史根因调查保留。** 旧 pin 的差距不是单个包装函数慢，而是逐行 `dataset[i]`、逐行 `torch.tensor` 与逐行 `jt.stack` 的叠加；本 pin 通过批量取数路径绕开了逐行格式化，而不是把这些单点做快。
