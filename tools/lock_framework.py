"""Bind the complete installed framework payload to the pinned Git objects."""
import argparse
import hashlib
from importlib import metadata
import json
from pathlib import Path
import subprocess

from provenance import ROOT, config, inventory


def candidates(commit, name):
    paths = [commit+':python/'+name]
    if name.startswith('jittor/'):
        paths.append(commit+':'+name[len('jittor/'):])
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-repository', type=Path, required=True)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    specification = config()
    commit = specification['core_commit']
    for name in ('jittor', 'jittor-compat'):
        if metadata.version(name) != specification['core_version']:
            raise ValueError('installed framework version differs: '+name)
    base = Path(metadata.distribution('jittor').locate_file('')).resolve()
    files = {package+'/'+name: digest for package in ('jittor', 'jittor_utils')
             for name, digest in inventory(base/package).items()}
    queries = [query for name in files for query in candidates(commit, name)]
    result = subprocess.run(['git', '-C', str(args.source_repository), 'cat-file', '--batch'],
                            input=('\n'.join(queries)+'\n').encode(),
                            stdout=subprocess.PIPE, check=True)
    data, position, blobs = result.stdout, 0, {}
    for query in queries:
        end = data.index(b'\n', position)
        header = data[position:end].split()
        position = end+1
        if header[-1] == b'missing':
            continue
        if len(header) != 3 or header[1] != b'blob':
            raise ValueError('expected a Git source blob: '+query)
        size = int(header[2])
        blobs[query] = hashlib.sha256(data[position:position+size]).hexdigest()
        position += size+1
    for name, digest in files.items():
        if not any(blobs.get(query) == digest for query in candidates(commit, name)):
            raise ValueError('installed bytes differ from the pinned Git source: '+name)
    path = ROOT/'upstream/framework.json'
    lock = dict(commit=commit, repository='https://github.com/Jittor/jittor', package_files=files)
    if args.write:
        path.write_text(json.dumps(lock, indent=2)+'\n')
    elif json.loads(path.read_text()) != lock:
        raise ValueError('framework lock is stale')
    print('Verified installed framework against pinned Git source:', len(files), 'files')


if __name__ == '__main__':
    main()
