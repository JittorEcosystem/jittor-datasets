"""Verify immutable upstream inputs and exact installed published-wheel payload."""
from pathlib import Path
import hashlib,json,importlib.util,importlib.metadata as md,sys
ROOT=Path(__file__).resolve().parents[1]
def config():return json.loads((ROOT/'compatibility.json').read_text())
def inventory(root):
    result={}
    for p in root.rglob('*'):
        if p.is_symlink():raise ValueError('Symlink in payload')
        if p.is_file() and '__pycache__' not in p.parts and '.pytest_cache' not in p.parts:
            result[p.relative_to(root).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
    return result

def check_source():
    lock=json.loads((ROOT/'upstream/lock.json').read_text())
    if inventory(ROOT/'upstream/snapshot')!=lock['files']:raise ValueError('Changed, missing or extra official source')
    if lock['version']!=config()['version']:raise ValueError('Upstream version differs')
    return lock

def installed():
    c=config();spec=importlib.util.find_spec(c['module'])
    if spec is None or not spec.origin:raise ValueError('Installed module missing')
    if md.version(c['library'])!=c['version']:raise ValueError('Installed version differs from recipe')
    base=Path(spec.origin).resolve().parent
    if c['module'] in sys.modules and Path(sys.modules[c['module']].__file__).resolve().parent!=base:raise ValueError('Imported package owner differs')
    expected=json.loads((ROOT/'upstream/wheel.json').read_text())
    actual={c['module']+'/'+key:value for key,value in inventory(base).items()}
    if actual!=expected['package_payload']:raise ValueError('Installed payload differs from pinned published wheel')
    return {'version':c['version'],'wheel_sha256':expected['sha256'],'payload_sha256':hashlib.sha256(json.dumps(actual,sort_keys=True).encode()).hexdigest()}
if __name__=='__main__':print('Verified official files:',len(check_source()['files']))


def framework():
    expected=json.loads((ROOT/'upstream/framework.json').read_text())
    if expected['commit']!=config()['core_commit']:raise ValueError('Framework lock commit mismatch')
    base=Path(md.distribution('jittor').locate_file('')).resolve()
    actual={}
    for root in {Path(p).parts[0] for p in expected['package_files']}:
        actual.update({root+'/'+p:h for p,h in inventory(base/root).items()})
    if actual!=expected['package_files']:raise ValueError('Installed core/compat payload differs from fixed source')
    return hashlib.sha256(json.dumps(actual,sort_keys=True).encode()).hexdigest()
