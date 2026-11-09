# Support record maintenance

`scope.json` holds official targets and four-platform states; `tasks.json` supplies bilingual names; `results.json` records actual executions. `upstream/lock.json` binds originals, `wheel.json` binds the published payload, and `framework.json` binds core/compat source.

Support contains the unit-test/task matrix with links to stable validation sections. `python tools/support_matrix.py --update` generates both paired pages. Host executions remain Host records; device support requires a reviewed per-node device and independent-reference protocol.

## Task granularity and priority

Tasks represent independently verifiable data workflows. Loading, transformations, persistence and streaming training link to specific official tutorial sections; file formats, models and devices remain representative configurations within a task. Common loading, preprocessing and tensor integration precede specialized formats and scaling.

## Evidence on earlier framework revisions

[Prior framework evidence](prior-framework-evidence.json) preserves the new or updated curated records relative to the common ancestor, the original configuration, and the original results-file hash from the upstream main commit integrated here. The extra Ascend results bind those earlier core revisions. Current support pages retain the tested CPU/CUDA integration pin; the archived results do not grant acceptance on the current pin. Re-run the affected device workload before importing them as current evidence.
