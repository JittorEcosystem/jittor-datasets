# 安装与快速开始

当前工作分支固定到本地集成提交。请先使用文末的本地 wheel 交付步骤；随附源码归档、Git 增量 bundle 和清单保留完整源码身份。

[中文](quickstart.md) · [English](quickstart.en.md)

Python 3.11.

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test]'
export STATE="${STATE:-$(mktemp -d)}"
python examples/offline.py
python tools/run_upstream_tests.py --backend host --evidence "$STATE/official-host.json"
```

Jittor 张量用例在独立环境安装 compat 配方；准备 C++ 编译器和完整 Python 开发头文件。

```bash
python -m pip install -e '.[compat,test]'
export JT_BACKEND=cpu JITTOR_TORCH_SHIM=1
python tools/run_example.py --backend jittor --evidence "$STATE/example-jittor.json"
```

默认使用本地固定小数据。Tensor 执行器当前接入 CPU；其他芯片见支持表。首次 JIT 串行运行，日志和缓存存放仓外。

## 本地 wheel 交付

尚未发布的框架集成提交可以通过源码与 wheel 交付。使用此类交付时，应先准备固定上游依赖的独立环境，再运行交付目录的 `install.py` 安装随附 core/compat 与集成 wheel，并加载其 `activate.sh`。安装器校验产物哈希，避免解析尚未发布的 GitHub 源码 URL。源码身份以本仓兼容性配置中的完整提交及 Git 派生的运行时锁为准。
