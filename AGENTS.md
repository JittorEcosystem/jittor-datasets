# Repository rules

- Fetch and integrate origin/main before editing; preserve local work and record the baseline.
- General computation belongs in Jittor; public Torch semantics belong in compat. Add library-private patches only after reproducing a private boundary.
- Keep Chinese/English documents paired. Support is a compact matrix linked to generated validation sections; regenerate both with tools/support_matrix.py.
- Preserve original upstream tests, licenses and hash locks. Runtime tests use the installed package, never the snapshot.
- Host data/tokenization checks do not assign tensor-device support. Candidate assertions require real Jittor identity and explicit placement.
- Run host checks and source/generated consistency checks. Build and inspect wheel/sdist for packaging changes.
- Raw logs, environments, caches and benchmark artifacts stay outside the repository. Stage explicit task paths.
