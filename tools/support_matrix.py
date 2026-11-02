"""Generate paired support and validation pages from locked official scope."""
import argparse,json
from provenance import ROOT,check_source
from validation_report import make_tasks,support,validation

def main():
    p=argparse.ArgumentParser();p.add_argument('--update',action='store_true');a=p.parse_args()
    from catalog import check as check_catalog
    lock=check_source();scope=check_catalog();results=json.loads((ROOT/'support/results.json').read_text());names=json.loads((ROOT/'support/tasks.json').read_text())
    expected={path for path in lock['files'] if '/tests/' in '/'+path and path.rsplit('/',1)[-1].startswith('test_') and path.endswith('.py')}
    actual={row['sources'][0] for row in scope['upstream_features'] if row['group']=='tests'}
    if expected!=actual:raise ValueError('Official test inventory is missing or stale')
    if any(c['status']!='unverified' for row in scope['upstream_features'] for c in row['backends'].values()):raise ValueError('This host runner cannot grant tensor-device support; add a reviewed device evidence protocol first')
    tasks=make_tasks(scope,lock,names)
    for english in (False,True):
        suffix='.en' if english else ''
        host=results.get('host',{})
        intro=('Host tooling checks: ' if english else 'Host 工具检查：')+str(host.get('passed','—'))+(' passed.' if english else ' 项通过。')
        for name,content in [('support',support(tasks,results,english)),('validation',validation(tasks,results,english,intro))]:
            path=ROOT/'docs'/(name+suffix+'.md')
            if a.update:path.write_text(content)
            elif not path.exists() or path.read_text()!=content:raise ValueError('Generated page is stale: '+str(path))
    print('Verified source, scope and paired generated pages')
if __name__=='__main__':main()
