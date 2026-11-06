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

本页使用的比较模式：

- **模式 A** —— 固定版本 Jittor 默认配置 vs 原生 PyTorch 默认配置（eager），不含候选补丁；Jittor 使用固定框架，原生关闭 TF32。这些行描述的是已发布框架。
- **模式 B** —— 候选 jittor-compat 修复 vs 原生 PyTorch 默认配置（eager）。候选列**不是已发布的固定版本**，也不属于固定框架身份的证据。

模式 A 的两个 DataLoader 都使用 `num_workers=0`，这是同条件比较设置。jittor-compat 出于计算图安全会串行化 `num_workers>0`（工作线程；批次构建 Var 时串行取数），因此给原生额外工作进程、而 Jittor 保持串行的比较并非同条件；本页不报告这种混合数字。下面的逐行差距因此是 `num_workers=0` 的同条件比较，而不是工作进程并行度的比较。

工作负载：`format_full` 为 `Dataset.with_format("torch", device=...)[:]`；`format_batches` 遍历连续的 256 行切片；`dataloader_host` 迭代 `DataLoader(dataset.with_format("torch"), num_workers=0)` 并在主机侧拼批；`dataloader_device` 再把每个主机批次复制到目标设备；`dataloader_format_device` 直接在目标设备格式化后的张量上迭代 DataLoader；`stream` 遍历 `to_iterable_dataset().with_format("torch").iter(batch_size=256)` 并把每个批次复制到设备。

比值 = Jittor 中位数 / PyTorch 中位数；大于 1 表示 Jittor 更慢。吞吐按源数据行/秒计；MB/s 按每行 1,292 字节计算。

### CPU

| 模式 | 工作负载 | Jittor 行/秒 | PyTorch 行/秒 | Jittor MB/s | PyTorch MB/s | 比值 |
|:---:|---|---:|---:|---:|---:|---:|
| A | `format_full` | 260547 | 421926 | 337 | 545 | 1.62× |
| A | `format_batches` | 282049 | 357813 | 364 | 462 | 1.27× |
| A | `dataloader_host` | 2336 | 44397 | 3.0 | 57.4 | 19.0× |
| A | `dataloader_device` | 2366 | 52786 | 3.1 | 68.2 | 22.3× |
| A | `stream` | 252792 | 298837 | 327 | 386 | 1.18× |

### CUDA（RTX 4090）

| 模式 | 工作负载 | Jittor 行/秒 | PyTorch 行/秒 | Jittor MB/s | PyTorch MB/s | 比值 |
|:---:|---|---:|---:|---:|---:|---:|
| A | `format_full` | 275302 | 377646 | 356 | 488 | 1.37× |
| A | `format_batches` | 215175 | 270584 | 278 | 350 | 1.26× |
| A | `dataloader_host` | 2017 | 47355 | 2.6 | 61.2 | 23.5× |
| A | `dataloader_device` | 2060 | 51391 | 2.7 | 66.4 | 24.9× |
| A | `dataloader_format_device` | 抛出 `JittorError` | 49072 | — | 63.4 | — |
| A | `stream` | 213213 | 241982 | 276 | 313 | 1.13× |

复现（每个后端在独立环境中运行；原生环境不得继承 `JITTOR_TORCH_SHIM`）：

```bash
python tools/benchmark_cuda.py --backend jittor --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/jittor-cuda.json"
python tools/benchmark_cuda.py --backend torch --device cuda --size 32768 --seq-len 256 --batch-size 256 \
  --threads 8 --warmup 2 --iterations 5 --output "$STATE/native-cuda.json"
python tools/compare_benchmarks.py "$STATE/jittor-cuda.json" "$STATE/native-cuda.json"
```

### 候选兼容层修复：CUDA 格式 DataLoader（模式 B；不是已发布固定版）

固定版本的 jittor-compat 对 `DataLoader(dataset.with_format("torch", device="cuda"))` 抛出

```
JittorError: Expected all tensor inputs on the same backend and device for setitem
```

原因是 `default_collate` 在环境默认放置（CPU）下执行 `jt.stack`，`jt.concat` 的目标落在主机，而输入在 CUDA。`uyzhang/jittor` PR #20（已合并到集成分支头 `0125d95`，提交 `b134b95`）改用 `default_placement=False` 拼批，使结果跟随输入设备。本仓库仍固定在 `fead33f`，该提交不含此修复，因此这些行仍属模式 B。测量使用固定包的作业级覆盖层（`--candidate-overlay`，仅替换 `compat/torch/installers/data.py`；SHA-256 `7a261907…ba13997`），不修改 venv，也不对这些行声张固定版本身份。这些行属于模式 B；候选列不是已发布的固定版本。

| 模式 | 工作负载 | 固定版 Jittor | 候选修复 | PyTorch | 候选 vs 固定版 | 候选 vs PyTorch |
|:---:|---|---:|---:|---:|---:|---:|
| B | `format_full` | 275302 | 271806 | 377646 | 0.99× | 0.72× |
| B | `format_batches` | 215175 | 223140 | 270584 | 1.04× | 0.82× |
| B | `dataloader_host` | 2017 | 2017 | 47355 | 1.00× | 0.043× |
| B | `dataloader_device` | 2060 | 2014 | 51391 | 0.98× | 0.039× |
| B | `dataloader_format_device` | 抛出 `JittorError` | 1697 | 49072 | 路径已修复 | 0.035× |
| B | `stream` | 213213 | 199888 | 241982 | 0.94× | 0.83× |

候选列为行/秒；原有工作负载在运行噪声范围内不变。修复后的路径可以运行，但比原生慢约 29×，且比主机侧拼批加一次显式设备复制略慢（1697 vs 2014 行/秒），因为它在堆叠前要逐样本做主机到设备复制。CPU 拼批与放置无关，因此 CPU 表不变。复现方式为原命令加 `--candidate-overlay "$STATE/overlay"`；覆盖层需包含候选的 `jittor/compat/torch/installers/data.py`。

### 结果解读

- **批量 Arrow 转张量路径基本持平。** 全表格式化、连续切片与流式管线多次运行都在 0.8–1.3× 之间；`stream` 会因主机调度噪声在约 0.8× 与 1.1× 之间双向波动。这些路径没有 CUDA 内核或拷贝劣势。
- **模式 A 的 `DataLoader` 逐行路径在两端都使用 `num_workers=0` 时约慢 20–25×。** 一次有界的根因调查（2026-11-06）表明差距是结构性的，而不是单个包装函数慢：
  - 原生 PyTorch DataLoader 会使用 `datasets` 的 `__getitems__`，一次格式化整个批次切片；compat 的 DataLoader 逐行调用 `dataset[i]`。直接移植 `__getitems__` 实测反而慢 9×（4.31 ms/样本 vs 0.47 ms），因为 `datasets` 会用 Jittor 逐行索引把整批张量拆开。
  - compat 的 `torch.tensor(ndarray, dtype=...)` 在这里为 17–33 µs/样本，原生为 2.5–3.5 µs。为宿主 ndarray 增加一条窄快速路径可降到 10–16 µs，但它不到 360–470 µs/样本逐行格式化开销的 10%，因此未采用。
  - Jittor 对 256 行做 `jt.stack` 拼批为 10.2 ms/批（40 µs/样本），原生为 0.35 ms（1.35 µs/样本）。
  因此逐行差距只记录为根因，不声称为已修复；缩小它需要批量 DataLoader 取数加批量堆叠快速路径。
- **固定版本 shim 不能直接迭代 CUDA 格式的 `DataLoader` 是一个正确性缺口，已由上游 `uyzhang/jittor` PR #20 修复（合并到集成分支头 `0125d95`，本仓库的 `fead33f` 固定版本不含该修复）。** `DataLoader(dataset.with_format("torch", device="cuda"))` 会在 jittor-compat 的 `default_collate` → `jt.concat` 中抛出 `JittorError: Expected all tensor inputs on the same backend and device for setitem`，而对同一批 CUDA 张量直接调用 `jt.stack` 可以成功。上表候选列给出修复后的路径；它仍慢于主机侧拼批加显式复制，也远慢于原生。
