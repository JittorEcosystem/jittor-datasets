# Food101 流式与转换验证

[English](stream-validation.en.md)

本页说明 `docs/source/stream.mdx#convert-from-a-dataset` 的完整选定配置，以及显式启用的 Parquet 资源修复。该历史额外验证 profile 记录于默认配置绑定本地提交 `e9f936937565ecf5608eabaa86b82f91385fcd60` 时期（默认配置现已升级至已发布提交 `9c418cc7333512a197df6c07e0d0a01c6951a1bf`）；本页的额外验证 profile 绑定本地核心 `f287acdd77200d9cc1c721342409bfa1915ef1dd`，由 `upstream/stream-framework.json` 锁定实际非 editable wheel 的全部包文件。该核心尚未发布，安装须使用交付的本地 wheel。不得假定 GitHub 可下载这一提交。

额外 profile 的结果不会导入默认支持表。`probe_stream_conversion.py` 仅提供源码开发证据；`probe_stream_artifacts.py` 核对实际安装包后运行相同工作流。两者都写入 `acceptance_import_allowed=false`，未实现 `--record`。当前默认核心下的历史结果保持原始身份。将额外 profile 升为默认配置前，需要整合并发布相应核心、更新源码锁，重新验证受影响的声明。

## 数据、分片与计算边界

固定数据为 `ethz/food101`，revision `83488de741c1bd1ce27aa6a2b33e19c7bdf92ca9`。完整 train 分区包含 75,750 行，8 个源 Parquet 文件合计 3,798,520,995 字节；准备阶段按上游 LFS SHA256 和大小核对。保存完整 Arrow 数据后只增加 `_source_row` 整数索引。`support/stream-profile.json` 锁定 Arrow 文件和原生参考选出的图片，不改变图片分辨率。

每种转换路径先调用 `to_iterable_dataset(num_shards=64)`，再执行 `shuffle(seed=42, buffer_size=10000)`。Datasets 5.0.1 的默认 `max_buffer_input_shards=10` 会得到 6 个逻辑分片；另一种配置显式设置 `max_buffer_input_shards=1`，保留 64 个逻辑分片。两种配置各由 4 个真实 CPU 工作进程加载 64 张原分辨率图片，`batch_size=1`，核对每张图片的源行、label、完整像素哈希与 worker ID，并确认进程退出。另通过真实 Hub streaming 入口读取 4 张原分辨率图片。

共 132 张图片产生 671 个完整数组：原始 uint8 像素、统一 NumPy 预处理的 float32 输入、设备平方输出、mean loss、全部输入梯度，以及整数 label/行索引/worker ID 与设备整数消费者。预处理遵循 CPU 语义，随后显式转移到所声明的 CPU/CUDA 设备。消费者没有可训练参数。像素、输入和整数精确比较；浮点预算预先固定为 `atol=rtol=1e-6`，梯度使用更严格的 `atol=1e-9`，另检查零值模式及非有限值。候选要求真实 Jittor Tensor、父进程与工作进程零 fallback；CUDA 使用正常异步执行。

## 显式 Parquet reader 生命周期修复

在 Datasets 5.0.1 / PyArrow 26.0.0 上，提前退出远程 Parquet 迭代可在已写出数值结果后触发解释器 abort。显式关闭生成器、GC、关闭 prebuffer、仅扩展旧版本 cleanup guard 均未解决本次复现。上游问题背景见 [Datasets #8793](https://github.com/huggingface/datasets/issues/8793) 和 [Arrow #45214](https://github.com/apache/arrow/issues/45214)。本地复现和实际进程退出构成此处修复的验证依据。

`jittor_datasets.parquet_cleanup.parquet_stream_cleanup()` 在明确作用域内将原来的 `fragment.to_batches(...)` 替换为具有 context owner 的 `fragment.scanner(...).to_reader()`，使 reader 在底层 Python 文件关闭之前释放。列、过滤、扫描参数、线程、预取和数据转换保持原样。原生 Torch 与 Jittor 对照均应用同一个资源修复。包导入不会自动激活补丁，也不会导入 Jittor。

修复仅接受精确的两个依赖版本、原始方法 source SHA256 和唯一转换后的 AST SHA256；拒绝嵌套激活、源码漂移及重复所有权。在异常路径恢复原方法；遇到外部所有权冲突保留外部修改并报错。迭代器必须在 scope 内关闭：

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

## 执行与证据

先在独立环境安装交付的 core、compat 与本仓 wheel，保留真正 PyTorch 的独立原生环境；清除源码路径注入。安装包锁由交付脚本生成，包含构建提交与实际包文件哈希。模型和数据仍放在仓外。`ASSETS` 指向包含已锁定 `food101-train-arrow` 的资产目录：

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

生产者须由外层进程监督，在解释器实际终止后生成同名 `.process.json`，其 `kind=supervised-process-exit`、`actual_exit_code=0`、`raw_sha256` 须匹配原始 JSON。交付保留监督脚本。内部 `outcome=passed` 或自行记录的 `exit_code=0` 不能替代正常进程退出。比较器核对两侧实际执行的共同工作流字节、上游版本、固定输入、全部数组、GPU UUID、fallback 与 reader 修复身份；各自入口和来源提交独立保留，不重写旧记录。CPU 同样执行配对比较。

Host 契约覆盖版本、源码、嵌套 scope、异常回滚、外部所有权冲突、非零进程退出、缺失收据和被改写的原始记录。核心公共 DataLoader 的进程行为修复位于本地核心，未复制进本仓。普通 DataLoader 的新实现限定 fork 与 CPU 工作进程输出；StatefulDataLoader 仍保留其明确的线程路径，iterable checkpoint 仍限 `num_workers=0`。此配置不声明其他启动方式、多卡训练、性能或完整流式 masked-LM 训练通过。

## 冻结执行记录

[额外 profile 证据索引](../support/stream-evidence.json)保留 6 次生产者运行、4 次完整数组比较以及每个原始文件、数组归档和外层退出收据的 SHA256。源码与实际安装包均在 CPU/CUDA 通过 671 数组对照；平方输出及全部输入梯度精确一致，mean loss 最大差异为 `5.960464477539063e-8`，处于原定预算内。安装包来源提交为 `c118e69f9af4ffe276d2e4e795d58262077b754d`，使用真正 PyTorch 的独立原生参考。

Host 契约 88 项通过。实际安装核心的进程契约在 CPU/CUDA 各 11 项通过，零 fallback；源码 CUDA core 层回归为 380 通过、10 跳过、2 预期失败，索引保留日志身份；此计数不代表全树完整通过。上述执行使用 NVIDIA A800 80GB PCIe。原始 abort 和未成功的修复尝试继续保留，未纳入通过证据。默认官方任务状态保持其原核心身份。
