"""Task priority is maintained once and shared by both generated pages."""
import json
from pathlib import Path
import sys
import pytest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import validation_report as report

@pytest.mark.parametrize('reverse',[False,True])
def test_manual_priority_controls_both_languages_and_pages(reverse):
    scope=json.loads((ROOT/'support/scope.json').read_text())
    lock=json.loads((ROOT/'upstream/lock.json').read_text())
    results=json.loads((ROOT/'support/results.json').read_text())
    names=json.loads((ROOT/'support/tasks.json').read_text())
    original=report.make_tasks(scope,lock,names)
    if reverse:names=dict(reversed(list(names.items())))
    tasks=report.make_tasks(scope,lock,names)
    assert [task['id'] for task in tasks]==['unit-tests',*names]
    assert {task['id']:task['cases'] for task in tasks}=={task['id']:task['cases'] for task in original}
    for english in (False,True):
        suffix='.en' if english else ''
        matrix=report.support(tasks,results,english)
        ledger=report.validation(tasks,results,english)
        positions=[matrix.index('](validation'+suffix+'.md#'+report.anchor(task['id'])+')') for task in tasks]
        assert positions==sorted(positions)
        positions=[ledger.index('<a id="'+report.anchor(task['id'])+'"></a>') for task in tasks]
        assert positions==sorted(positions)
        wording='recommended implementation priority' if english else '建议实施优先级'
        assert wording in matrix and wording in ledger


def test_independent_guide_scenarios_have_real_heading_links_and_core_priority():
    import catalog, provenance
    lock = provenance.check_source()
    rows = [row for row in catalog.discover(lock) if row['group'] == 'examples']
    names = json.loads((ROOT / 'support/tasks.json').read_text())
    targets = [row.get('task_path', row['sources'][0]) for row in rows]
    assert len(targets) == len(set(targets))
    assert set(targets) == set(names)
    for source, fragments in catalog.GUIDE_SCENARIOS.items():
        assert source not in names
        assert {source + '#' + fragment for fragment in fragments} <= set(names)
    order = list(names)
    assert order.index('docs/source/loading.mdx#hugging-face-hub') < order.index('docs/source/process.mdx#map') < order.index('docs/source/mesh_dataset.mdx')
    assert order.index('docs/source/process.mdx#save') < order.index('docs/source/loading.mdx#multiprocessing')
    for row in rows:
        assert row['sources'][0] in lock['files']


def test_every_broad_guide_section_has_one_reviewed_workflow():
    import catalog
    for source in catalog.GUIDE_SCENARIOS:
        text = (ROOT / 'upstream/snapshot' / source).read_text()
        groups = catalog.scenario_sections(source, text)
        flattened = [section for sections in groups.values() for section in sections]
        assert len(flattened) == len(set(flattened))
        with pytest.raises(ValueError, match='scenario ownership'):
            catalog.scenario_sections(source, text + '\n## New unrelated workflow\n')
    assert catalog.SCENARIO_SECTIONS['process.mdx#save'] == ['export']
    assert catalog.SCENARIO_SECTIONS['stream.mdx#concatenate'] == ['interleave']
