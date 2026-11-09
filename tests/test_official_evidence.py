"""Official imports reject skipped, incomplete and mismatched source records."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

import pytest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from provenance import check_source,config
from record_official import validate


def example():
    spec=config()
    selected=list(dict.fromkeys(n for nodes in spec['suites'].values() for n in nodes))
    framework=json.loads((ROOT/'upstream/framework.json').read_text())
    upstream=json.loads((ROOT/'upstream/wheel.json').read_text())
    nodes=[n+'::fixture' if n.endswith('.py') or n.split('::')[-1][0].isupper() else n+'[fixture]'
           for n in selected]
    return dict(kind='official-tests',backend='jittor',device='cpu',exit_code=0,
        collection_errors=[],selection=selected,collected=nodes,
        reports=[dict(nodeid=n,when=p,outcome='passed',wasxfail=None)
                 for n in nodes for p in ('setup','call','teardown')],
        framework_commit=spec['core_commit'],
        framework_payload_sha256=hashlib.sha256(json.dumps(framework['package_files'],sort_keys=True).encode()).hexdigest(),
        upstream_commit=check_source()['commit'],upstream=dict(version=spec['version'],
        wheel_sha256=upstream['sha256'],payload_sha256=hashlib.sha256(
            json.dumps(upstream['package_payload'],sort_keys=True).encode()).hexdigest()),
        fallback_before=0,fallback_after=0)


@pytest.mark.parametrize('damage',('skip','phase','selector','fallback','payload','pin','oracle','duplicate'))
def test_non_accepting_record_never_grants_support(damage):
    record=example()
    validate(record)
    record=deepcopy(record)
    if damage=='skip':record['reports'][1]['outcome']='skipped'
    elif damage=='phase':record['reports'].pop()
    elif damage=='selector':record['selection'].pop()
    elif damage=='fallback':record['fallback_after']=1
    elif damage=='payload':record['framework_payload_sha256']='0'*64
    elif damage=='pin':record['framework_commit']='0'*40
    elif damage=='oracle':record['backend']='torch'
    else:record['collected'].append(record['collected'][0])
    with pytest.raises(ValueError):validate(record)
