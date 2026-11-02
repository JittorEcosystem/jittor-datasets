"""Run the local CPU example with explicit tensor ownership."""
import argparse,json
from pathlib import Path
from provenance import ROOT,check_source,installed
from _runtime import runtime
from workloads import smoke
p=argparse.ArgumentParser();p.add_argument('--backend',choices=['host','torch','jittor'],default='host');p.add_argument('--evidence',type=Path,required=True);a=p.parse_args()
path=a.evidence.resolve()
if ROOT in path.parents:raise ValueError('Use external output')
path.parent.mkdir(parents=True,exist_ok=True)
with path.open('x') as stream:
    record={'kind':'integration-example','backend':a.backend,'device_acceptance':False}
    try:
        record['upstream_commit']=check_source()['commit'];record['upstream']=installed()
        with runtime(a.backend) as (torch,identity):record['assertions']=smoke(torch)
        record.update(identity);record['exit_code']=0
    except Exception as error:
        record.update(exit_code=1,error=type(error).__name__+': '+str(error));raise
    finally:json.dump(record,stream,indent=2);stream.write('\n')
