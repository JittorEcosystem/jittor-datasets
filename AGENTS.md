# Repository rules

- Fetch and integrate origin/main before editing; preserve local work and record the baseline.
- General computation belongs in Jittor; public Torch semantics belong in compat. Add library-private patches only after reproducing a private boundary.
- Keep Chinese/English documents paired. Support is a compact matrix linked to generated validation sections; regenerate both with tools/support_matrix.py.
- Preserve original upstream tests, licenses and hash locks. Runtime tests use the installed package, never the snapshot.
- Host data/tokenization checks do not assign tensor-device support. Candidate assertions require real Jittor identity and explicit placement.
- Run host checks and source/generated consistency checks. Build and inspect wheel/sdist for packaging changes.
- Raw logs, environments, caches and benchmark artifacts stay outside the repository. Stage explicit task paths.

- Follow the vLLM reader template: unit tests first, stable per-task validation anchors, and CPU / NVIDIA-CUDA / AMD-ROCm / Ascend labels. Keep the support page concise. Validation starts with task records; host tooling summaries go after execution summaries. Preserve all official nodes, example results and source evidence when changing presentation.

- `support/tasks.json` key order is the sole maintained implementation-priority order. Keep unit tests first, then core everyday workflows before specialized integrations and performance tasks. Both support and validation pages use that order in both languages. Do not sort by path, label or verification status; explicitly place every new task in the reviewed order.

- Review broad how-to guides at scenario boundaries: loading sources, in-memory creation, persistence, transformations and streaming training are independently selectable tasks. Use real source heading links, keep format/model variants together, and do not transfer whole-guide evidence to split scenarios. New guides/sections require names and priority review.

## Git identity and integration

- Before each task, fetch origin/main and integrate it in a clean task worktree; preserve existing changes. Recheck main before merging.
- New commits use user.name=changgaoqin and user.email=120615472+changgaoqin@users.noreply.github.com. Preserve existing authors and commit identities.
- Use codex/ task branches. After the applicable tests and required checks pass, merge into main through a PR and push as changgaoqin; follow branch protections and do not force-push. The user has authorized this normal integration flow.
- Do not push any branch or tag to Jittor/jittor. Keep unpublished core work local unless the user explicitly authorizes a separate publication target.
