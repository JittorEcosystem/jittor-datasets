# Installation and quickstart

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

Install the compat recipe in a separate environment for Jittor tensor examples. Provide a C++ compiler and complete Python development headers.

```bash
python -m pip install -e '.[compat,test]'
export JT_BACKEND=cpu JITTOR_TORCH_SHIM=1
python tools/run_example.py --backend jittor --evidence "$STATE/example-jittor.json"
```

Defaults use fixed local inputs. The tensor executor currently admits CPU; other platforms are listed in support. Serialize initial JIT and keep logs/caches outside the checkout.
