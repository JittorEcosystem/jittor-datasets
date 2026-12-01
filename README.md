# jittor-datasets

[English](README.en.md)

为固定版本 **Datasets** 提供 Jittor 集成、官方测试与离线工作负载。沿用上游 API。

| 组件 | 版本 |
|---|---|
| Datasets | 5.0.1 / `921c2a7c0c9494e86fd145e03f68d12fa4ef90a2` |
| Jittor / jittor-compat | 2.0.2 / `9c418cc73335`（`2.0-refactor`） |
| Python | 3.11 |

官方离线数据处理测试结果见[验证记录](docs/validation.md)。CPU/CUDA/ROCm/Ascend 张量支持按[支持表](docs/support.md)维护。

## 开始使用

1. [安装并运行离线示例](docs/quickstart.md)。
2. [选择官方测试与代表配置](docs/testing.md)。
3. [测量常用任务](docs/benchmarks.md)。

| 任务 | 文档 |
|---|---|
| 查询功能与芯片支持 | [支持范围](docs/support.md) |
| 查看选择与执行证据 | [验证记录](docs/validation.md) |
| Food101 额外验证 profile | [流式与转换验证](docs/stream-validation.md) |
| 使用官方教程 | [官方教程](docs/upstream-guide.md) |
| 维护与升级 | [开发维护](docs/development.md) |

```text
jittor_datasets/      包身份
examples/             离线官方 API 用例
tools/                执行、来源校验和测速
tests/                工具与证据契约
upstream/             原始官方文件、许可证及哈希
support/              任务名称、范围与结果
docs/                 双语使用指南
```

通用计算归 Jittor，Torch 公共语义归 compat。本仓维护该下游库的安装配方、测试与工作负载；当前使用上游原始实现。

[License](LICENSE.txt) · [Official Datasets](https://github.com/huggingface/datasets)
