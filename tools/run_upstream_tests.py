"""Execute original offline tests in an isolated tree; write exclusive external evidence."""
import argparse,json,os,shutil,socket,sys,tempfile,traceback
from pathlib import Path
from provenance import ROOT,check_source,config,installed
from _runtime import runtime

def select(nodes,lock):
    prefix=lock['test_root']
    if not nodes:raise ValueError('Empty selection')
    for node in nodes:
        file=node.split('::',1)[0]
        if not file.startswith('tests/') or '..' in Path(file).parts or prefix+file not in lock['files']:raise ValueError('Unknown official node/path')
    return nodes

def real_pass(reports):return any(r['when']=='call' and r['outcome']=='passed' and not r.get('wasxfail') for r in reports)
class Reports:
    def __init__(self):self.collected=[];self.reports=[];self.collection_errors=[]
    def pytest_collection_finish(self,session):self.collected=[item.nodeid for item in session.items]
    def pytest_collectreport(self,report):
        if report.failed:self.collection_errors.append(str(report.longrepr))
    def pytest_runtest_logreport(self,report):
        self.reports.append(dict(nodeid=report.nodeid,when=report.when,outcome=report.outcome,wasxfail=getattr(report,'wasxfail',None)))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--backend',choices=['host','torch','jittor'],default='host');p.add_argument('--suite',default='offline');p.add_argument('--evidence',type=Path,required=True);p.add_argument('nodes',nargs='*');a=p.parse_args()
    out=a.evidence.resolve()
    if ROOT==out or ROOT in out.parents:raise ValueError('Evidence must be outside checkout')
    out.parent.mkdir(parents=True,exist_ok=True)
    # Reserve before execution; no overwrite race.
    with out.open('x') as stream:
        record={'kind':'official-tests','backend':a.backend,'device':'cpu','device_acceptance':False,'scope':'Host data/tokenizer assertions' if a.backend=='host' else 'Selected official assertions with CPU runtime ownership'}
        plugin=Reports();code=1
        try:
            lock=check_source();c=config();nodes=select(a.nodes or c['suites'][a.suite],lock)
            record.update(upstream_commit=lock['commit'],upstream=installed(),selection=nodes)
            for key in ['PYTEST_ADDOPTS','PYTEST_PLUGINS']:os.environ.pop(key,None)
            os.environ.update(PYTEST_DISABLE_PLUGIN_AUTOLOAD='1',HF_HUB_OFFLINE='1',HF_DATASETS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
            with tempfile.TemporaryDirectory(prefix='official-data-tests-') as tmp:
                tree=Path(tmp);shutil.copytree(ROOT/'upstream/snapshot'/lock['test_root']/'tests',tree/'tests')
                for name in ['pyproject.toml','pytest.ini','setup.cfg']:
                    source=ROOT/'upstream/snapshot'/lock['test_root']/name
                    if source.is_file():shutil.copy2(source,tree/name)
                os.chdir(tree);sys.path.insert(0,str(tree))
                original_connect=socket.socket.connect
                def offline_connect(sock,address):
                    if sock.family in (socket.AF_INET,socket.AF_INET6):raise RuntimeError('Network disabled for offline official tests')
                    return original_connect(sock,address)
                socket.socket.connect=offline_connect
                try:
                    with runtime(a.backend) as (_,identity):
                        record.update(identity)
                        import pytest
                        code=int(pytest.main(['-q','-p','no:cacheprovider',*nodes],plugins=[plugin]))
                    record.update(identity)
                    if code==0 and not real_pass(plugin.reports):code=1
                finally:socket.socket.connect=original_connect
            record['upstream_after']=installed()
        except Exception as error:
            record['error']=type(error).__name__+': '+str(error);traceback.print_exc();code=1
        record.update(exit_code=code,collected=plugin.collected,reports=plugin.reports,collection_errors=plugin.collection_errors)
        json.dump(record,stream,indent=2);stream.write('\n')
    return code
if __name__=='__main__':raise SystemExit(main())
