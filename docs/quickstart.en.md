# Installation and quickstart

This working branch uses a local integration commit. Install the local wheel delivery described below; its source archive, Git bundle and manifest preserve the full source identity.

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

## Local wheel delivery

An unpublished framework integration commit can be delivered as source and wheels. For that delivery, use its `install.py` to install the supplied core/compat and integration wheels into an independent environment with the pinned upstream dependencies, then source its `activate.sh`. The installer verifies artifact hashes and avoids resolving unpublished GitHub archive URLs. Treat the full commit in this repository's compatibility configuration and the Git-derived runtime locks as the source identity.
