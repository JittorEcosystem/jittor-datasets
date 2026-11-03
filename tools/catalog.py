"""Regenerate official test targets and task entries from hash-locked inputs."""
import argparse,ast,json,re
from pathlib import Path
from provenance import ROOT,check_source,config
DEVICES=('cpu','cuda','rocm','ascend')
# Navigation, publication, and other-framework integrations are tutorial links.
GUIDE_NAVIGATION={'how_to','troubleshoot','repository_structure','dataset_card','cli','share','use_with_jax','use_with_tensorflow','use_with_spark'}
GUIDE_SCENARIOS = {'docs/source/loading.mdx': ['hugging-face-hub', 'local-and-remote-files', 'in-memory-data', 'offline', 'slice-splits', 'multiprocessing'], 'docs/source/process.mdx': ['sort-shuffle-select-split-and-shard', 'rename-remove-cast-and-flatten', 'map', 'concatenate', 'format', 'save'], 'docs/source/stream.mdx': ['convert-from-a-dataset', 'shuffle', 'concatenate', 'map', 'stream-in-a-training-loop', 'save']}
# Additional sections belonging to the same workflow, not separate API tasks.
SCENARIO_SECTIONS = {
    'loading.mdx#local-and-remote-files': ['remote-files', 'troubleshooting'],
    'process.mdx#map': ['batch'],
    'process.mdx#save': ['export'],
    'stream.mdx#convert-from-a-dataset': ['column-indexing'],
    'stream.mdx#shuffle': ['reshuffle', 'split-dataset'],
    'stream.mdx#concatenate': ['interleave'],
    'stream.mdx#map': ['rename-remove-and-cast', 'batch'],
    'stream.mdx#save': ['export'],
}
def section_slug(heading):
    return re.sub(r'[^a-z0-9 -]', '', heading.lower()).replace(' ', '-')
def scenario_sections(source, text):
    groups = {fragment: [fragment, *SCENARIO_SECTIONS.get(Path(source).name+'#'+fragment, [])]
              for fragment in GUIDE_SCENARIOS[source]}
    sections = [section for owned in groups.values() for section in owned]
    actual = [section_slug(heading) for heading in re.findall(r'^## (.+)$', text, re.M)]
    if len(sections) != len(set(sections)) or set(sections) != set(actual):
        raise ValueError('Tutorial sections require explicit scenario ownership: ' + source)
    return groups
def executable_guide(text):
    for block in re.findall(r'```(?:py|python)\s*\n(.*?)```',text,re.S):
        lines=[line[4:] if line.startswith(('>>> ','... ')) else line for line in block.splitlines()]
        try:tree=ast.parse('\n'.join(lines))
        except SyntaxError:continue
        if any(isinstance(node,ast.Call) for node in ast.walk(tree)):return True
    return False
def discover(lock):
    entries=[]
    for source in lock['files']:
        if '/tests/' in '/'+source and Path(source).name.startswith('test_') and source.endswith('.py'):
            entries.append(dict(id='test:'+source,group='tests',sources=[source]))
    if config()['library']=='datasets':
        import yaml
        tree=yaml.safe_load((ROOT/'upstream/snapshot/docs/source/_toctree.yml').read_text())
        def leaves(items):
            for item in items:
                if 'sections' in item:yield from leaves(item['sections'])
                elif 'local' in item:yield item
        group=next(item for item in tree if item['title']=='How-to guides')
        for item in leaves(group['sections']):
            if item['local'] in GUIDE_NAVIGATION:continue
            candidates=['docs/source/'+item['local']+ext for ext in ('.mdx','.md')]
            source=next(p for p in candidates if p in lock['files'])
            if not executable_guide((ROOT/'upstream/snapshot'/source).read_text()):continue
            for fragment in GUIDE_SCENARIOS.get(source, ['']):
                target = source + ('#' + fragment if fragment else '')
                entry = dict(id='task:'+target,group='examples',sources=[source],official_title=item['title'],entry_kind='official-guide')
                if fragment:
                    text = (ROOT/'upstream/snapshot'/source).read_text()
                    entry['sections'] = scenario_sections(source, text)[fragment]
                    entry['task_path'] = target
                entries.append(entry)
    else:
        for source in lock['files']:
            if not source.startswith('bindings/python/examples/') or not source.endswith('.py'):continue
            tree=ast.parse((ROOT/'upstream/snapshot'/source).read_text())
            calls={node.func.attr if isinstance(node.func,ast.Attribute) else node.func.id if isinstance(node.func,ast.Name) else '' for node in ast.walk(tree) if isinstance(node,ast.Call)}
            if not calls & {'parse_args','print','train','train_from_iterator'}:continue
            entries.append(dict(id='example:'+source,group='examples',sources=[source],entry_kind='official-script'))
    return sorted(entries,key=lambda x:(x['group']!='tests',x['sources'][0]))
def refresh(scope,entries):
    old={row['id']:row for row in scope['upstream_features']};wanted={row['id'] for row in entries}
    if set(old)-wanted:raise ValueError('Removed target needs explicit review')
    rows=[]
    for entry in entries:
        row=dict(old.get(entry['id'],{'backends':{d:{'status':'unverified'} for d in DEVICES}}))
        if any(c['status']!='unverified' for c in row['backends'].values()) and any(row.get(k)!=v for k,v in entry.items()):raise ValueError('Accepted target source change requires review')
        row.update(entry);rows.append(row)
    return dict(cases=scope.get('cases',[]),upstream_features=rows)
def check(update=False):
    lock=check_source();scope=json.loads((ROOT/'support/scope.json').read_text());expected=refresh(scope,discover(lock))
    if update:(ROOT/'support/scope.json').write_text(json.dumps(expected,indent=2,ensure_ascii=False)+'\n')
    elif scope!=expected:raise ValueError('Task discovery is stale; regenerate and review')
    return expected
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--update',action='store_true');a=p.parse_args();check(a.update)
