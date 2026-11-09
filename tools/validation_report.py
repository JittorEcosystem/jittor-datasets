"""Generate the reader-facing matrix and validation ledger from existing records."""
import json
import re
from collections import defaultdict, Counter
from provenance import config
DEVICES=('cpu','cuda','rocm','ascend')
PASS={'supported','partial','bounded_pass'}
STATES=PASS|{'unverified','blocked','unsupported','not_applicable','failed'}
def anchor(value):return re.sub('[^a-z0-9]+','-',value.lower()).strip('-')
def inline(value):
    if value is None or value=='' or value==[]:return '—'
    if isinstance(value,dict):value='; '.join(str(k)+': '+inline(v) for k,v in value.items())
    elif isinstance(value,(list,tuple)):value=', '.join(inline(v) for v in value)
    return str(value).replace('|','/').replace('\n',' ').replace('<','&lt;')
def claim(case,device):
    value=case['backends'][device]
    if isinstance(value,str):
        value={'status':value,'run_id':case.get('runtime_evidence',{}).get(device),'test_nodes':case.get('test_nodes',[]),'selection':case.get('selection',{}).get(device)}
    if value['status'] not in STATES:raise ValueError('Unknown validation status')
    return value

def task_key(source):
    parts=source.split('/')
    if not source.startswith('examples/'):return source,'blob'
    depth=3 if parts[:2]==['examples','pytorch'] else 2
    return ('/'.join(parts[:depth]),'tree') if len(parts)>depth else (source,'blob')
def official_selection_sources():
    return {node.split('::',1)[0] for nodes in config()['suites'].values() for node in nodes}
def make_tasks(scope,lock,names):
    groups=defaultdict(list);tests=list(scope.get('cases',[]));selected=official_selection_sources()
    for row in scope['upstream_features']:
        if row['group']=='tests':
            # The unit-tests row represents the repository's configured official
            # selection (compatibility.suites), not the entire upstream suite;
            # the full test inventory is still checked by support_matrix.
            if row['sources'][0] in selected:tests.append(row)
        elif row['group']=='examples':groups[task_key(row.get('task_path', row['sources'][0]))].append(row)
    if set(names)!={key for key,_ in groups}:raise ValueError('Task names must match discovered tasks')
    tasks=[dict(id='unit-tests',title={'zh':'单测','en':'Unit tests'},url=None,cases=tests)]
    grouped={key:(kind,cases) for (key,kind),cases in groups.items()}
    for key,title in names.items():
        kind,cases=grouped[key]
        if set(title)!={'zh','en'} or any(not isinstance(x,str) or not x.strip() or len(x)>80 or re.search(r'[\n|\[\]<>]',x) for x in title.values()):raise ValueError('Invalid bilingual task name')
        tasks.append(dict(id=key,title=title,url=lock['repository']+'/'+kind+'/'+lock['commit']+'/'+key,cases=cases))
    ids=[anchor(t['id']) for t in tasks]
    if len(set(ids))!=len(ids) or not all(ids):raise ValueError('Task anchors collide')
    return tasks

def runs(results):return results.get('official_runs',results.get('runtime_runs',{}))
def registered(cases,device):
    return [case for case in cases if claim(case,device)['status']!='unverified' or claim(case,device).get('selection') or claim(case,device).get('run_id') or claim(case,device).get('scope') or case.get('limitations')]
def task_complete(cases):
    # The declared representative scope is fully covered when no in-scope
    # limitation is recorded.  Device availability is judged per cell: an
    # absent accelerator must not block a CPU/CUDA configuration whose own
    # evidence passes, so other devices are deliberately not consulted here.
    return not any(case.get('limitations') for case in cases)
def status(cases,device):
    states={claim(c,device)['status'] for c in cases}
    if states and states=={'not_applicable'}:return 'not_applicable'
    if states&PASS:return 'verified' if states<=PASS and task_complete(cases) else 'partial'
    # A failure or incompatibility in one selected configuration is not a task-wide conclusion.
    if states and len(states)==1 and next(iter(states)) in {'not_applicable','blocked'}:return next(iter(states))
    return 'unverified'
def label(state,english):
    labels={'verified':('验证','Verified'),'partial':('部分验证','Partially verified'),'unverified':('未验证','Unverified'),'blocked':('阻塞','Blocked'),'unsupported':('未支持','Unsupported'),'not_applicable':('不适用','Not applicable'),'failed':('失败','Failed')}
    return labels[state][int(english)]
def validate(tasks,results):
    records=runs(results)
    ids=[anchor(key) for key in records]
    if len(set(ids))!=len(ids):raise ValueError('Execution anchors collide')
    for task in tasks:
        for device in DEVICES:
            for case in registered(task['cases'],device):
                c=claim(case,device)
                if c['status']=='unverified':
                    if c.get('run_id'):raise ValueError('Unverified claim references an execution')
                    continue
                if c['status']=='blocked':
                    if not c.get('scope'):raise ValueError('Blocked status requires a reason')
                    continue
                if c['status'] in {'unsupported','not_applicable'}:
                    if not (case.get('limitations') or c.get('scope')):raise ValueError('Non-supporting status requires a reason')
                    continue
                run=records.get(c.get('run_id'))
                if not c.get('run_id') or not run:raise ValueError('Missing execution record')
                if c['status'] in PASS:
                    if run.get('kind')=='official-tests':
                        # Official offline assertions run in an isolated tree under
                        # the Jittor runtime; host-side checks report
                        # device_acceptance=False by design, so acceptance is bound
                        # to the collected nodes and at least one real call pass.
                        if run.get('backend')!='jittor' or run.get('device')!=device or run.get('exit_code')!=0:raise ValueError('Accepted official record is not a matching candidate execution')
                        if not run.get('upstream_commit') or not run.get('upstream'):raise ValueError('Accepted official record lacks locked upstream identity')
                        if not (run.get('framework_payload_sha256') or run.get('framework_source')):raise ValueError('Accepted official record lacks locked framework identity')
                        if not run.get('collected'):raise ValueError('Accepted official record collected no node')
                        if not any(r.get('when')=='call' and r.get('outcome')=='passed' and not r.get('wasxfail') for r in run.get('reports',[])):raise ValueError('Skipped or xfail-only official run is not a pass')
                    else:
                        if run.get('backend')!='jittor' or run.get('device')!=device or run.get('exit_code')!=0:raise ValueError('Accepted record is not matching candidate execution')
                        if run.get('outcome')!='passed' or run.get('error'):raise ValueError('Accepted record did not pass')
                        if run.get('device_acceptance') is not True:raise ValueError('Accepted record lacks device acceptance evidence')
                        if not run.get('upstream_commit') or not run.get('upstream'):raise ValueError('Accepted record lacks locked upstream identity')
                        if not (run.get('framework_payload_sha256') or run.get('framework_source')):raise ValueError('Accepted record lacks locked framework identity')
                        if not run.get('scenario') or not run.get('assertions',{}).get('checks'):raise ValueError('Accepted record lacks scenario assertions')
                    if c['status']=='bounded_pass' and not run.get('framework_source'):raise ValueError('Bounded pass requires a declared framework patch')
                elif run.get('exit_code')==0:raise ValueError('Non-passing claim references a passing execution')

def support(tasks,results,english):
    validate(tasks,results);suffix='.en' if english else ''
    lines=['# '+('Feature and hardware support' if english else '功能与芯片支持'),'','[中文](support.md) · [English](support.en.md)','',
           ('Tasks are ordered by recommended implementation priority; start from the top. Click a device status for tested configurations and results.' if english else '按建议实施优先级排序，先从上面的任务开始。点击芯片状态查看已测配置与结果。'),'',
           '['+('Validation records' if english else '验证记录')+'](validation'+suffix+'.md) · ['+('Testing and acceptance rules' if english else '测试与验收规则')+'](testing'+suffix+'.md)','',
           '| '+('Task' if english else '任务')+' | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |','|---|---|---|---|---|']
    for task in tasks:
        title=task['title']['en' if english else 'zh'];url=task['url'] or 'testing'+suffix+'.md'
        cells=['['+label(status(task['cases'],device),english)+'](validation'+suffix+'.md#'+anchor(task['id'])+')' for device in DEVICES]
        lines.append('| ['+title+']('+url+') | '+' | '.join(cells)+' |')
    return '\n'.join(lines).rstrip()+'\n'

def validation(tasks,results,english,preface=''):
    validate(tasks,results)
    suffix='.en' if english else ''
    lines=['# '+('Validation records' if english else '验证记录'),'','[中文](validation.md) · [English](validation.en.md)','',
           ('Tasks are ordered by recommended implementation priority; start from the top. Representative configurations and results by task and device.' if english else '按建议实施优先级排序，先从上面的任务开始。按任务和芯片查看代表配置与验证结果。'),'',
           '['+('Support matrix' if english else '支持范围')+'](support'+suffix+'.md) · ['+('Testing' if english else '测试说明')+'](testing'+suffix+'.md)','']
    # Show task and execution records before host tooling summaries.
    for task in tasks:
        lines+=['<a id="'+anchor(task['id'])+'"></a>','','## '+task['title']['en' if english else 'zh'],'']
        if task['url']:lines+=['['+('Official task' if english else '官方任务')+']('+task['url']+')','']
        lines+=['| '+('Device | Selected scope | Result | Evidence | Not covered' if english else '设备 | 选定范围 | 结果 | 证据 | 未覆盖范围')+' |','|---|---|---|---|---|']
        for device in DEVICES:
            cases=registered(task['cases'],device)
            if not cases:
                lines.append('| '+{'cpu':'CPU','cuda':'NVIDIA / CUDA','rocm':'AMD / ROCm','ascend':'Ascend'}[device]+' | '+('No configuration recorded' if english else '尚未登记配置')+' | '+label('unverified',english)+' | — | '+('Unverified' if english else '未验证')+' |');continue
            for case in cases:
                c=claim(case,device);run=runs(results).get(c.get('run_id'),{});state=('verified' if task_complete(task['cases']) else 'partial') if c['status'] in PASS else c['status']
                if run and run.get('exit_code') not in (None,0):state='failed'
                selected={k:c[k] for k in ('selection','scope','test_nodes','hardware') if c.get(k)}
                selected.update({k:case[k] for k in ('declared_scope','scope_exclusions','models','parameters','oracle','tolerances') if case.get(k)})
                evidence='['+('Execution summary' if english else '执行摘要')+'](#execution-'+anchor(c['run_id'])+')' if c.get('run_id') else '—'
                lines.append('| '+{'cpu':'CPU','cuda':'NVIDIA / CUDA','rocm':'AMD / ROCm','ascend':'Ascend'}[device]+' | '+inline(case.get('id'))+'; '+(inline(selected) if selected else ('Selection not recorded' if english else '未记录选择细节'))+' | '+label(state,english)+' | '+evidence+' | '+inline(case.get('limitations') or '—')+' |')
        lines.append('')
    lines+=['<a id="execution-results"></a>','','## '+('Execution summaries' if english else '执行摘要'),'']
    records=runs(results)
    if not records:lines += [('No official candidate execution is registered.' if english else '尚未登记官方候选端执行。'),'']
    for key,run in records.items():
        lines+=['<a id="execution-'+anchor(key)+'"></a>','','### '+inline(key),'',
                '| '+('Field | Recorded value' if english else '字段 | 记录值')+' |','|---|---|']
        counts=Counter(r.get('outcome') for r in run.get('reports',[]) if r.get('when')=='call')
        summary={'backend':run.get('backend'),'device':run.get('device'),'hardware':run.get('hardware'),'exit_code':run.get('exit_code'),'collected_nodes':len(set(run.get('collected',[]))),'call_results':dict(counts),'versions':run.get('versions') or {k:v for k,v in run.items() if k.endswith('_version')},'upstream_commit':run.get('upstream_commit'),'framework_source_commit':run.get('framework_source_commit',run.get('framework_commit')),'fallback_before':run.get('fallback_before'),'fallback_after':run.get('fallback_after'),'placement_scope':run.get('placement_scope'),'scope':run.get('scope'),'selection':run.get('selection'),'assertions':run.get('assertions'),'upstream':run.get('upstream'),'setup_results':dict(Counter(r.get('outcome') for r in run.get('reports',[]) if r.get('when')=='setup')),'command':run.get('command'),'error':run.get('error')}
        summary.update({key:run[key] for key in ('validation_source','execution_environment','arrays','comparison') if key in run})
        for field,value in summary.items():lines.append('| '+field+' | '+inline(value)+' |')
        lines+=['',('Original selected nodes:' if english else '原始选定节点：'),'']+['- `'+inline(node)+'`' for node in run.get('collected',[])]+['']
    host=results.get('host',{})
    if host:
        lines += [('Host tooling checks: ' if english else 'Host 工具检查：')+str(host.get('passed','—'))+(' passed.' if english else ' 项通过。'), '']
    return '\n'.join(lines).rstrip()+'\n'
