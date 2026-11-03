# Development

[中文](development.md) · [English](development.en.md)

For upgrades, pin the official commit and wheel, update originals and hashes, then regenerate task discovery. New tasks start unverified; removal and accepted-source changes require review. Tool regressions cover provenance tampering, backend identity, skip-only execution, path escape and generated-page consistency.

```bash
python tools/catalog.py --update
python tools/support_matrix.py --update
python tools/run_host_tests.py
python -m build --no-isolation --outdir "$STATE/dist"
python tools/check_package.py --artifacts "$STATE/dist"
```

The framework lock maps installed core/compat files to the fixed source and verifies the full set before and after execution. Dependency updates include licenses, versions, wheel and framework source locks.

`support/tasks.json` key order is the single maintained task priority: unit tests first, then core/common workflows, followed by specialized integrations and performance work. Both languages of the support and validation pages follow this order. Place new tasks explicitly during review; do not sort by path, translated title or verification status.
