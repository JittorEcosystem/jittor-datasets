"""Compare identical host workloads from separate environments."""
import argparse,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('reference',type=Path);p.add_argument('candidate',type=Path);a=p.parse_args()
x=json.loads(a.reference.read_text());y=json.loads(a.candidate.read_text())
for key in ['kind','backend','device','hardware','task','size','warmup','iterations','synchronization','threads','input_sha256','upstream_commit','upstream']:
    if x.get(key)!=y.get(key):raise ValueError('Incomparable '+key)
for value in [x,y]:
    if value.get('exit_code')!=0 or value.get('median_seconds',0)<=0:raise ValueError('Incomplete measurement')
print(json.dumps({'reference_over_candidate':x['median_seconds']/y['median_seconds'],'scope':'same host workload; lower latency is faster'},indent=2))
