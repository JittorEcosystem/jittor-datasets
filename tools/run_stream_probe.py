"""Supervise a source or installed Food101 probe through real process exit."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--python',type=Path,required=True)
    parser.add_argument('--mode',choices=('source','artifact'),default='artifact')
    parser.add_argument('--backend',choices=('torch','jittor'),default='jittor')
    parser.add_argument('--device',choices=('cpu','cuda'),required=True)
    parser.add_argument('--asset-root',type=Path,required=True)
    parser.add_argument('--integration-lock',type=Path)
    parser.add_argument('--core-source',type=Path)
    parser.add_argument('--evidence',type=Path,required=True)
    args = parser.parse_args()
    raw = args.evidence.resolve()
    if raw == ROOT or ROOT in raw.parents:
        parser.error('Evidence must stay outside the checkout')
    if args.mode == 'artifact' and (args.backend != 'jittor' or args.integration_lock is None or args.core_source is not None):
        parser.error('Artifact mode requires Jittor and --integration-lock, without --core-source')
    if args.mode == 'source' and args.backend == 'jittor' and args.core_source is None:
        parser.error('Source candidate requires --core-source')
    if args.mode == 'source' and args.integration_lock is not None:
        parser.error('Use --mode artifact for an integration artifact lock')
    raw.parent.mkdir(parents=True,exist_ok=True)
    log = raw.with_suffix('.log')
    process = raw.with_suffix('.process.json')
    if any(path.exists() for path in (raw,raw.with_suffix('.npz'),log,process)):
        parser.error('Refuse to overwrite earlier evidence')
    probe = 'probe_stream_artifacts.py' if args.mode == 'artifact' else 'probe_stream_conversion.py'
    command = [str(args.python),str(ROOT/'tools'/probe),'--device',args.device,
               '--asset-root',str(args.asset_root),'--output',str(raw)]
    if args.mode == 'artifact':
        command += ['--integration-lock',str(args.integration_lock)]
    else:
        command += ['--backend',args.backend]
        if args.core_source is not None:
            command += ['--core-source',str(args.core_source)]
    started = datetime.now(timezone.utc).isoformat()
    with log.open('x') as out:
        result = subprocess.run(command,stdout=out,stderr=subprocess.STDOUT)
    receipt = {'kind':'supervised-process-exit','actual_exit_code':result.returncode,'command':command,
        'started_utc':started,'ended_utc':datetime.now(timezone.utc).isoformat(),
        'raw_sha256':hashlib.sha256(raw.read_bytes()).hexdigest() if raw.exists() else None,
        'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest()}
    with process.open('x') as out:
        json.dump(receipt,out,indent=2)
        out.write('\n')
    print(json.dumps({'actual_exit_code':result.returncode,'receipt':str(process)}),flush=True)
    return result.returncode


if __name__ == '__main__':
    sys.exit(main())
