"""Benchmark eager host data processing or Rust tokenization, excluding setup."""
import argparse,hashlib,json,os,platform,resource,statistics,time
from pathlib import Path
from provenance import ROOT,check_source,config,installed
from workloads import make_workload
from _runtime import hardware

def positive(value):
    result=int(value)
    if result<=0:raise argparse.ArgumentTypeError('Must be positive')
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--task',required=True);p.add_argument('--size',type=positive,default=10000);p.add_argument('--warmup',type=positive,default=2);p.add_argument('--iterations',type=positive,default=5);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    os.environ.setdefault('RAYON_NUM_THREADS','1')
    path=a.output.resolve()
    if ROOT in path.parents:raise ValueError('Use external output')
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x') as stream:
        result={'kind':'host-benchmark','backend':'host','device':'cpu-host','hardware':hardware(),'python':platform.python_version(),'task':a.task,'size':a.size,'warmup':a.warmup,'iterations':a.iterations,'synchronization':'eager Arrow/Rust call completion','threads':os.environ.get('RAYON_NUM_THREADS','runtime default'),'input_sha256':hashlib.sha256(('range/hello world:'+str(a.size)).encode()).hexdigest()}
        try:
            result['upstream_commit']=check_source()['commit'];result['upstream']=installed();step=make_workload(a.task,a.size)
            for _ in range(a.warmup):output=step();assert len(output)>0;del output
            samples=[]
            for _ in range(a.iterations):
                start=time.perf_counter();output=step();elapsed=time.perf_counter()-start
                if not len(output) or elapsed<=0:raise RuntimeError('No executed workload')
                samples.append(elapsed);del output
            result['upstream_after']=installed()
            result.update(exit_code=0,seconds=samples,median_seconds=statistics.median(samples),items_per_second=a.size/statistics.median(samples),process_peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        except Exception as error:result.update(exit_code=1,error=type(error).__name__+': '+str(error));raise
        finally:json.dump(result,stream,indent=2);stream.write('\n')
if __name__=='__main__':main()
