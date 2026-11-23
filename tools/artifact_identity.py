"""Verify an opt-in installed artifact profile without replacing default pins."""
import hashlib
from importlib import metadata
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def frozen(names):
    commit = subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True).strip()
    files = {}
    for name in names:
        data = (ROOT/name).read_bytes()
        assert subprocess.check_output(['git','-C',str(ROOT),'show',commit+':'+name]) == data, name
        files[name] = hashlib.sha256(data).hexdigest()
    return {'commit':commit,'files':files}


def _payload(base, roots):
    found = {}
    for root in roots:
        for path in (base/root).rglob('*'):
            if path.is_symlink():
                raise ValueError('Symlink in installed artifact payload: '+str(path))
            if path.is_file() and '__pycache__' not in path.parts:
                found[path.relative_to(base).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return found


def integration(path):
    pin = json.loads(path.read_text())
    if pin.get('kind') != 'datasets-artifact-lock':
        raise ValueError('Wrong integration artifact lock')
    base = Path(metadata.distribution('jittor-datasets').locate_file('')).resolve()
    expected = pin['package_files']
    if _payload(base, ('jittor_datasets',)) != expected:
        raise ValueError('Installed integration differs from the artifact lock')
    for name, digest in expected.items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
            raise ValueError('Installed integration differs from the reviewed source')
    import jittor_datasets
    if Path(jittor_datasets.__file__).resolve().parent != base/'jittor_datasets' or base.is_relative_to(ROOT):
        raise ValueError('Integration import is not from its installed artifact')
    return {'lock_path':str(path),'lock_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'source_commit':pin['commit'],'installed_root':str(base),'package_files':expected}


def framework():
    path = ROOT/'upstream/stream-framework.json'
    pin = json.loads(path.read_text())
    if pin.get('kind') != 'experimental-installed-framework-profile' or pin.get('default_pin') is not False:
        raise ValueError('Expected the explicit experimental framework profile')
    base = Path(metadata.distribution('jittor').locate_file('')).resolve()
    if Path(metadata.distribution('jittor-compat').locate_file('')).resolve() != base:
        raise ValueError('Core and compat have different installed owners')
    expected = {name:item['sha256'] for name,item in pin['package_files'].items()}
    if _payload(base, ('jittor','jittor_utils','torch')) != expected:
        raise ValueError('Installed core/compat differs from the experimental artifact profile')
    if base.is_relative_to(ROOT) or 'worktrees' in base.parts:
        raise ValueError('Framework profile requires non-editable installed wheels')
    return {'profile_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'commit':pin['commit'],'installed_root':str(base),'verified_files':len(expected),
            'package_payload_sha256':hashlib.sha256(json.dumps(expected,sort_keys=True).encode()).hexdigest()}
