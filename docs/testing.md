# 测试与验收

[中文](testing.md) · [English](testing.en.md)

```bash
python tools/run_host_tests.py
python tools/provenance.py
python tools/catalog.py
python tools/support_matrix.py
python tools/run_upstream_tests.py --backend host --suite offline --evidence "$STATE/official-host.json"
```

官方测试原件在仓外临时树执行，保留原始 conftest、pytest 配置和 fixtures。套件默认离线，拦截网络连接；用位置参数传入原始测试路径或节点可替换默认选择。执行前后校验安装包完整 wheel payload。

Host 数据与 Rust 分词结果按 Host 记录。张量验收需要真实 Jittor Tensor 所有权、固定 core/compat 源码文件、明确设备、零 fallback 和独立原生 PyTorch 对照。

教程任务由 `tools/run_guide_tasks.py` 单独验收：真实 Jittor 运行时在指定设备上创建并求和探测张量，执行期间零 fallback，锁定 upstream、wheel 与 core/compat 身份，证据写入仓外文件。补丁清单可包含 `pull_request` 字段，bounded_pass 的限制文本会引用该 PR。任务可声明 `declared_scope` 与 `scope_exclusions`；只有声明范围内的 `limitations` 影响验证状态，排除项在验证页中显式列出。设备单元格按各自证据判定：缺失硬件只会让该芯片保持“未验证”，不会把已验证的 CPU/CUDA 配置降为“部分验证”。`support_matrix.py` 只为具备对应运行记录、设备验收、场景断言和声明补丁（如适用）的声明生成状态；`blocked` 必须记录具体原因，未执行的配置保持 `unverified`。仅当任务没有未覆盖说明且该设备通过时页面才显示“验证”，同一任务的其他设备可以保持“未验证”。

```bash
# Independent native reference environment:
python -m pip install torch==2.11.0 --index-url https://download.pytorch.org/whl/cpu
python tools/run_example.py --backend torch --evidence "$STATE/example-torch.json"
```

代表配置在运行前声明脚本、输入、dtype、设备、容差和目标等级。L1 验证执行；L2 对比相同配置的输出/状态及相关梯度；L3 验证多步状态和保存恢复；L4 用真实规模、同步预热、速度与峰值内存阈值验收。纯数据或分词的反向不适用，理由随配置记录。

```bash
JT_BACKEND=cpu JITTOR_TORCH_SHIM=1 python tools/run_upstream_tests.py \
  --backend jittor --suite torch-formatting --evidence "$STATE/formatting-jittor.json"
```

test 安装项固定离线配方的 NumPy 2.2.6、PyArrow 26.0.0、pandas 3.1.0 与 huggingface-hub 0.35.3。未安装 Polars 时，三个可选 Polars 提取器用例跳过。

已记录的 CPU 配置（基于已发布 `Jittor/jittor` `2.0-refactor` 提交 `9c418cc73335`）：安装 Polars 后，配置离线套件与官方 Torch 格式化节点合计 25 项全部通过（0 跳过、零 fallback）；RTX 4090 CUDA 上官方 Torch 格式化及 `TorchFormatter(device="cuda")` 检查同样全部通过（零 fallback）。本地 2×2 int64 格式化示例在两端均匹配固定期望值。

框架重新固定后，安装依赖、源码锁和运行记录必须对应同一提交。历史证据保留在本仓先前 Git 提交中；当前支持页仅由当前验收规则接受的记录生成。纯数据或存储任务继续按实际工作流判断设备适用性。

图像预处理按真实边界验收：PIL 解码、ColorJitter 与 ToTensor 在 CPU 执行，应用显式将张量传到目标设备后执行计算。`image_process.mdx` 场景分别断言 CPU 预处理、设备输入、完整输出、loss 和输入梯度的归属与放置；消费者没有可训练参数。完整数组写入仓外 NPZ，候选全程禁止 fallback。随机增强在各运行时内核对 CPU 与设备消费者结果；跨框架使用同一确定性 PIL 图像，CPU ToTensor 输出要求精确一致，设备消费者输出、loss 和全部输入梯度使用预设 `atol=1e-6, rtol=1e-6`。该对照不声明两个框架的随机流一致，也不授予模型训练或性能验收。

```bash
# 分别在独立的原生 PyTorch CUDA 与 Jittor CUDA 解释器中执行；两端选择同一 GPU UUID。
python tools/run_guide_tasks.py --backend torch --task docs/source/image_process.mdx --device cuda --evidence "$STATE/image-native.json"
python tools/run_guide_tasks.py --backend jittor --task docs/source/image_process.mdx --device cuda --evidence "$STATE/image-candidate.json"
python tools/compare_guide_arrays.py --reference "$STATE/image-native.json" --candidate "$STATE/image-candidate.json" --output "$STATE/image-comparison.json" --record
python tools/support_matrix.py --update
```

上述 CUDA 对照要求 `CUDA_VISIBLE_DEVICES` 为单个真实 GPU UUID，且 `CUDA_LAUNCH_BLOCKING` 未设置或为 `0`。原生指南执行不允许直接使用 `--record` 授予候选支持；只有通过完整数组对照后，比较工具才导入对应的候选记录。历史失败和阻塞证据保留其原路径与原始源码身份。

格式转换指南的完整数组协议由 `tools/guide_protocols.py` 和 `support/format-profile.json` 固定。除 torch/numpy/pandas/arrow 与 set_format/reset 外，实际执行教程中的 BERT tokenizer `with_transform`，以及 pydub 的 AMR `set_transform` 解码、8→16 kHz 重采样、声道拆分和 float32 归一化。外部 `--asset-root` 提供 FFmpeg 官方完整 AMR 样本及解码工具清单，执行前后核对工具、共享库和输入哈希；源码不包含二进制或音频。Codec 子进程单独清除不兼容的 `LD_PRELOAD`，Python 计算进程继续使用其原加载策略。

代表配置为固定 BERT tokenizer 修订的两组句对（`2×19` int64），以及完整 69,759×1 float32 音频。分词保持 CPU 预处理，随后显式传输并执行整数 GPU 消费者；音频比较完整 CPU 解码值、设备输入、平方输出、mean loss 和全部消费者输入梯度。消费者没有可训练参数，整数 token 和主机解码不声明可微。18 组数组中整数和数据交接要求精确一致，浮点消费者使用运行前固定的 `atol=1e-6, rtol=1e-6`，同时核对零值模式和有限值。仅安装或导入 pydub 不能完成该任务。

```bash
# 在独立原生/Jittor 解释器中分别执行；两端均需 PATH 中的已锁定 ffmpeg/ffprobe。
python tools/run_guide_tasks.py --backend torch --task 'docs/source/process.mdx#format' --device cuda --asset-root "$ASSETS" --evidence "$STATE/format-native.json"
python tools/run_guide_tasks.py --backend jittor --task 'docs/source/process.mdx#format' --device cuda --asset-root "$ASSETS" --evidence "$STATE/format-candidate.json"
python tools/compare_guide_arrays.py --reference "$STATE/format-native.json" --candidate "$STATE/format-candidate.json" --output "$STATE/format-comparison.json" --record
```

PyTorch 互操作的代表配置由 `support/pytorch-profile.json` 固定。默认格式与 DataLoader 预处理保留 CPU 语义，显式 `with_format(device=...)` 和主进程消费者使用所选设备。对照保存全部格式张量、16 行数据/标签、10,000 行磁盘数据与 128 行 iterable 数据，以及完整消费者输出、mean loss 和输入梯度，共 38 组数组；消费者没有可训练参数。整数、主机输入和设备交接精确对齐，浮点消费者沿用 `atol=1e-6, rtol=1e-6`，并检查有限值与零值模式。

多 worker 的验收同时记录真实 PID、线程 ID、逻辑 worker ID、313 个 batch 和全部 10,000 行。原生端运行两个子进程；当前兼容层在这条格式化管线创建 Jittor Var 时关闭后台取数，改在主线程串行执行。完整数据与消费者对照通过不能授予子进程 worker 语义或性能验收，这一缺口保留为“部分验证”的限制。rank 0/1 切分检查只验证分区 API，不授予分布式 CUDA 训练。

恢复验证使用固定 64 行、2 个 shard、batch size 8、`num_workers=0`，在消费 24 行后保存真实 `StatefulDataLoader.state_dict()`。一个解释器保留连续参考，另起全新解释器加载保存状态；比较其余 40 行及全部消费者输出、loss 和输入梯度，同一后端要求精确一致。原生端固定真实 torchdata 0.11.0 的包字节，候选端识别框架所有的功能实现，拒绝仅导入占位模块。在当前已发布的 `Jittor/jittor` `9c418cc73335` 中，`StatefulDataLoader.state_dict()` 仍返回空字典 `{}` 且 `load_state_dict()` 为空操作占位；此时比较工具强制要求在限制项中显式声明该核心缺口，仅对齐其余 28 组完整数组（零 fallback），保留“部分验证”状态，直至核心功能合并进 `2.0-refactor`。本配置没有验收多 worker iterable 恢复，不能外推该能力。

```bash
python tools/run_guide_tasks.py --backend torch --task docs/source/use_with_pytorch.mdx --device cuda --evidence "$STATE/interop-native.json"
python tools/run_guide_tasks.py --backend jittor --task docs/source/use_with_pytorch.mdx --device cuda --evidence "$STATE/interop-candidate.json"
python tools/compare_guide_arrays.py --reference "$STATE/interop-native.json" --candidate "$STATE/interop-candidate.json" --output "$STATE/interop-comparison.json" --record
```

NIfTI 与流式教程同样纳入 `tools/guide_protocols.py` 的原生 PyTorch / Jittor L2 完整数组对照（CPU 与 RTX 4090 CUDA，零 fallback，`atol=1e-6, rtol=1e-6`）：`nifti_dataset.mdx` 对齐 6 组完整 32³ 体素、设备消费者输出/loss 与输入梯度，并完成 `matplotlib` 切片绘制，CPU/CUDA 均升级为“验证”；`stream.mdx#convert-from-a-dataset` 对齐 6 组完整数组（真实 64 分片 Food101 进程 worker 另见下方额外 profile），`stream.mdx#stream-in-a-training-loop` 对齐 7 组完整数组（覆盖 `IterableDataset.state_dict()` 恢复、`set_epoch` 与设备消费者/梯度，显式保留 `9c418cc73335` `StatefulDataLoader` 占位、`num_workers=4` 与 `distilbert` 未覆盖限制），两项均保持“部分验证”。此前绑定的本地提交 `e9f936937565` 已无法从上游下载，默认依赖与 6 项 CUDA 任务现统一收口到已发布的 `9c418cc73335`。

[旧框架证据归档](../support/prior-framework-evidence.json)保留上游 main 新增的昇腾记录、原始核心版本与原始结果文件哈希；这些记录需要在当前 pin 上重新执行后，才能授予当前设备验收。

Food101 的完整选定分片、真实工作进程、远程流及独立安装包 profile 见[流式与转换验证](stream-validation.md)。该额外 profile 保留自己的核心与证据身份，不导入默认支持表。
