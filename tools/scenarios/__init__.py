"""Executable form of each official how-to guide's documented workflow.

Every task in ``support/tasks.json`` maps to exactly one scenario. A scenario
performs the public API calls shown in the guide, on the representative input
chosen for this repository, and reports observations through the context so the
runner can assert them during a real execution.

Scenarios never import Jittor or Torch directly. Tensor placement is checked by
``Context.tensor`` against the runtime selected by ``tools/_runtime.py``.
"""
from pathlib import Path

_UNSET = object()


class ScenarioBlocked(RuntimeError):
    """The documented workflow cannot run in this fixed environment."""


class ScenarioFailed(AssertionError):
    """The documented workflow ran but did not produce the documented result."""


class Context:
    def __init__(self, device, workdir, backend="jittor"):
        if backend not in ("jittor", "torch"):
            raise ValueError("Unknown tensor backend: " + backend)
        self.device = device
        self.backend = backend
        self.workdir = Path(workdir)
        self.checks = []
        self.notes = []
        self.optional_dependencies = {}
        self.arrays = {}

    # -- environment helpers -------------------------------------------------
    def note(self, text):
        self.notes.append(str(text))

    def path(self, *parts):
        path = self.workdir.joinpath(*parts)
        path.parent.mkdir(parents=True, exist_ok=True)
        return path

    def require(self, module, purpose):
        """Import an optional dependency or block the task with a precise reason."""
        import importlib
        try:
            imported = importlib.import_module(module)
        except Exception as error:  # pragma: no cover - depends on the machine
            raise ScenarioBlocked(
                f"official workflow needs '{module}' ({purpose}): "
                f"{type(error).__name__}: {error}"
            ) from error
        self.optional_dependencies[module] = str(getattr(imported, "__version__", "unknown"))
        return imported

    # -- observation helpers -------------------------------------------------
    def check(self, name, observed, expected=_UNSET):
        if expected is not _UNSET and observed != expected:
            raise ScenarioFailed(f"{name}: {observed!r} != {expected!r}")
        self.checks.append({"name": name, "observed": _short(observed)})
        return observed

    def equal(self, name, observed, expected):
        return self.check(name, observed, expected)

    def tensor(self, value, name="tensor", shape=None, dtype=None, device=None):
        """Assert tensor ownership and the device of this workflow boundary."""
        import torch
        import sys

        if not isinstance(value, torch.Tensor):
            raise ScenarioFailed(f"{name}: expected torch.Tensor, got {type(value).__name__}")
        if self.backend == "jittor":
            import jittor as jt
            if not isinstance(value, jt.Var):
                raise ScenarioFailed(f"{name}: torch.Tensor is not a Jittor Var")
            owner = "jittor.Var"
        else:
            if "jittor" in sys.modules or hasattr(torch, "_torch_compat_install_context"):
                raise ScenarioFailed(f"{name}: native reference loaded Jittor")
            owner = "native torch"
        expected_device = self.device if device is None else device
        if value.device.type != expected_device:
            raise ScenarioFailed(
                f"{name}: tensor on {value.device.type}, boundary requires {expected_device}"
            )
        if shape is not None and tuple(value.shape) != tuple(shape):
            raise ScenarioFailed(f"{name}: shape {tuple(value.shape)} != {tuple(shape)}")
        if dtype is not None and str(value.dtype) != dtype:
            raise ScenarioFailed(f"{name}: dtype {value.dtype} != {dtype}")
        self.checks.append(
            {
                "name": name,
                "observed": {
                    "owner": owner,
                    "shape": list(value.shape),
                    "dtype": str(value.dtype),
                    "device": value.device.type,
                },
            }
        )
        return value

    def capture(self, name, value):
        """Keep complete observed arrays in external evidence, never in Git."""
        if name in self.arrays:
            raise ScenarioFailed("Duplicate captured array: " + name)
        self.arrays[name] = value.detach().cpu().numpy().copy()


def _short(value, limit=240):
    if isinstance(value, (list, tuple)) and len(value) > 8:
        value = list(value[:8]) + [f"... ({len(value)} items)"]
    if isinstance(value, dict):
        value = {str(k): _short(v, 80) for k, v in list(value.items())[:8]}
    text = repr(value).replace("\n", " ")
    return text[:limit]


REGISTRY = {}


def scenario(task_id):
    """Register the executable workflow for one official task id."""

    def register(function):
        if task_id in REGISTRY:
            raise ValueError(f"Duplicate scenario for {task_id}")
        REGISTRY[task_id] = function
        return function

    return register


def load_all():
    """Import every scenario module so the registry is complete."""
    import importlib
    import pkgutil

    package = Path(__file__).resolve().parent
    for module in sorted(pkgutil.iter_modules([str(package)])):
        if module.name.startswith("_"):
            continue
        importlib.import_module(f"{__name__}.{module.name}")
    return REGISTRY
