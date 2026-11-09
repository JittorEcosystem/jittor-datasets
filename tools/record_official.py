"""Record the exact configured official CPU selection after complete execution."""
import argparse
import hashlib
import json
from pathlib import Path

from provenance import ROOT, check_source, config


def validate(record):
    specification = config()
    framework_lock=json.loads((ROOT/'upstream/framework.json').read_text())
    framework_digest=hashlib.sha256(json.dumps(framework_lock['package_files'],sort_keys=True).encode()).hexdigest()
    upstream_lock=json.loads((ROOT/'upstream/wheel.json').read_text())
    upstream=dict(version=specification['version'],wheel_sha256=upstream_lock['sha256'],
                  payload_sha256=hashlib.sha256(json.dumps(upstream_lock['package_payload'],sort_keys=True).encode()).hexdigest())
    expected = list(dict.fromkeys(node for nodes in specification['suites'].values() for node in nodes))
    if (record.get('kind') != 'official-tests' or record.get('backend') != 'jittor'
            or record.get('device') != 'cpu' or record.get('exit_code') != 0
            or record.get('collection_errors') or record.get('selection') != expected):
        raise ValueError('Expected the complete configured candidate CPU selection')
    if (record.get('framework_commit') != specification['core_commit']
            or framework_lock['commit'] != specification['core_commit']
            or record.get('framework_payload_sha256') != framework_digest
            or record.get('upstream_commit') != check_source()['commit']
            or record.get('upstream') != upstream
            or record.get('fallback_before') is None
            or record.get('fallback_before') != record.get('fallback_after')):
        raise ValueError('Missing source identity or zero-fallback evidence')
    nodes = record.get('collected', [])
    reports = record.get('reports', [])
    if not nodes or len(nodes) != len(set(nodes)):
        raise ValueError('Empty or duplicate official collection')
    for selector in expected:
        if not any(node == selector or node.startswith(selector+'::') or node.startswith(selector+'[')
                   for node in nodes):
            raise ValueError('Missing configured selector: '+selector)
    for node in nodes:
        if not any(node == s or node.startswith(s+'::') or node.startswith(s+'[') for s in expected):
            raise ValueError('Unexpected official node: '+node)
        phases = [r for r in reports if r['nodeid'] == node]
        if ({r['when'] for r in phases} != {'setup','call','teardown'}
                or len(phases) != 3 or any(r['outcome'] != 'passed' or r.get('wasxfail') for r in phases)):
            raise ValueError('Incomplete or non-passing official node: '+node)
    return nodes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('evidence', type=Path)
    args = parser.parse_args()
    raw = args.evidence.read_bytes()
    record = json.loads(raw)
    nodes = validate(record)
    record['raw_sha256'] = hashlib.sha256(raw).hexdigest()
    results_path = ROOT/'support/results.json'
    scope_path = ROOT/'support/scope.json'
    results = json.loads(results_path.read_text())
    scope = json.loads(scope_path.read_text())
    key = 'official-configured-cpu'
    results.setdefault('official_runs', {})[key] = record
    for case in scope['upstream_features']:
        if case['group'] != 'tests':
            continue
        selected = [node for node in nodes if node.split('::',1)[0] == case['sources'][0]]
        if selected:
            case['backends']['cpu'] = dict(status='supported',run_id=key,test_nodes=selected)
    results_path.write_text(json.dumps(results,indent=2)+'\n')
    scope_path.write_text(json.dumps(scope,indent=2)+'\n')


if __name__ == '__main__':
    main()
