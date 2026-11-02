# 安装与快速开始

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
