"""Check inert runtime and source artifact contents."""
import argparse,zipfile,tarfile,tomllib
from pathlib import Path
from provenance import ROOT,config
p=argparse.ArgumentParser();p.add_argument('--artifacts',type=Path);a=p.parse_args()
c=tomllib.loads((ROOT/'pyproject.toml').read_text());assert not c['project'].get('entry-points')
if a.artifacts:
    wheels=list(a.artifacts.glob('*.whl'));sdists=list(a.artifacts.glob('*.tar.gz'));assert len(wheels)==len(sdists)==1
    with zipfile.ZipFile(wheels[0]) as z:assert {n for n in z.namelist() if n.endswith('.py')}=={'jittor_'+config()['library']+'/__init__.py'}
    with tarfile.open(sdists[0]) as t:
        names={n.split('/',1)[1] for n in t.getnames() if '/' in n}
        for directory in ['tools','tests','docs','support','upstream','examples']:
            for file in (ROOT/directory).rglob('*'):
                if file.is_file() and '__pycache__' not in file.parts:assert file.relative_to(ROOT).as_posix() in names,file
print('Verified inert package and artifact contents')
