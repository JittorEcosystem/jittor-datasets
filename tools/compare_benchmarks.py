"""Compare identical host or CUDA tensor workloads from separate environments."""
import argparse,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('reference',type=Path);p.add_argument('candidate',type=Path);a=p.parse_args()
x=json.loads(a.reference.read_text());y=json.loads(a.candidate.read_text())
if x.get('kind')=='cuda-tensor-benchmark' or y.get('kind')=='cuda-tensor-benchmark':
    for key in ['kind','device','size','seq_len','batch_size','warmup','iterations','dataset_sha256','bytes_per_sample']:
        if x.get(key)!=y.get(key):raise ValueError('Incomparable '+key)
    for value in [x,y]:
        if value.get('exit_code')!=0 or not value.get('results'):raise ValueError('Incomplete measurement: '+str(value.get('error')))
    jittor={row['workload']:row for row in x['results']}
    torch={row['workload']:row for row in y['results']}
    if set(jittor)!=set(torch):raise ValueError('Workload sets differ')
    table={}
    for task in jittor:
        left,right=jittor[task],torch[task]
        table[task]={'jittor_median_seconds':left['median_seconds'],'torch_median_seconds':right['median_seconds'],
                     'jittor_cold_seconds':left['cold_seconds'],'torch_cold_seconds':right['cold_seconds'],
                     'jittor_samples_per_second':left['samples_per_second'],
                     'torch_samples_per_second':right['samples_per_second'],
                     'jittor_over_torch':left['median_seconds']/right['median_seconds'],
                     'jittor_cold_over_torch':left['cold_seconds']/right['cold_seconds']}
    print(json.dumps({'device':x['device'],'size':x['size'],'seq_len':x['seq_len'],
                      'ratio_definition':'jittor_over_torch = jittor median / torch median; greater than 1 means Jittor is slower',
                      'workloads':table},indent=2))
else:
    for key in ['kind','backend','device','hardware','task','size','warmup','iterations','synchronization','threads','input_sha256','upstream_commit','upstream']:
        if x.get(key)!=y.get(key):raise ValueError('Incomparable '+key)
    for value in [x,y]:
        if value.get('exit_code')!=0 or value.get('median_seconds',0)<=0:raise ValueError('Incomplete measurement')
    print(json.dumps({'reference_over_candidate':x['median_seconds']/y['median_seconds'],'scope':'same host workload; lower latency is faster'},indent=2))
