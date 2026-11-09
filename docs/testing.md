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

已记录的 CPU 配置：离线套件18项通过、3项可选 Polars 跳过；官方 Torch 格式化节点在原生 PyTorch 与 Jittor 各4项通过。本地2×2 int64格式化示例在两端均匹配固定期望值。

框架重新固定后，安装依赖、源码锁和运行记录必须对应同一提交。历史证据保留在本仓先前 Git 提交中；当前支持页仅由当前验收规则接受的记录生成。纯数据或存储任务继续按实际工作流判断设备适用性。

[旧框架证据归档](../support/prior-framework-evidence.json)保留上游 main 新增的昇腾记录、原始核心版本与原始结果文件哈希；这些记录需要在当前 pin 上重新执行后，才能授予当前设备验收。
