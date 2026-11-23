"""Check inert imports and complete runtime/source artifact contents."""
import argparse
import tarfile
import tomllib
import zipfile
from pathlib import Path
from provenance import ROOT, config

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--artifacts',type=Path)
args = parser.parse_args()
project = tomllib.loads((ROOT/'pyproject.toml').read_text())
assert not project['project'].get('entry-points')
if args.artifacts:
    wheels = list(args.artifacts.glob('*.whl'))
    sdists = list(args.artifacts.glob('*.tar.gz'))
    assert len(wheels) == len(sdists) == 1
    module = 'jittor_'+config()['library']
    expected = {path.relative_to(ROOT).as_posix() for path in (ROOT/module).rglob('*.py')}
    with zipfile.ZipFile(wheels[0]) as package:
        assert {name for name in package.namelist() if name.endswith('.py')} == expected
        for name in expected:
            assert package.read(name) == (ROOT/name).read_bytes(), name
    with tarfile.open(sdists[0]) as package:
        names = {name.split('/',1)[1] for name in package.getnames() if '/' in name}
        for directory in ['tools','tests','docs','support','upstream','examples']:
            for file in (ROOT/directory).rglob('*'):
                if file.is_file() and '__pycache__' not in file.parts:
                    assert file.relative_to(ROOT).as_posix() in names,file
print('Verified inert imports and complete package/source contents')
