"""CPU-only candidate/reference ownership and explicit execution boundary."""
from contextlib import contextmanager
import importlib.metadata as md,json,os,platform,sys
from provenance import config,framework
from pathlib import Path
def hardware():
    path=Path("/proc/cpuinfo")
    if path.is_file():
        for line in path.read_text().splitlines():
            if line.startswith("model name"):return line.split(":",1)[1].strip()
    return platform.machine()+" / "+platform.processor()
@contextmanager
def runtime(backend):
    info={'backend':backend,'device':'cpu','hardware':hardware(),'python':platform.python_version(),'device_acceptance':False}
    if backend=='host':yield None,info;return
    if backend=='torch' and os.environ.get('JITTOR_TORCH_SHIM')=='1':raise ValueError('Reference inherits shim')
    if backend=='jittor':
        os.environ['JITTOR_TORCH_SHIM']='1'
        info['framework_payload_sha256']=framework()
    import torch
    candidate=hasattr(torch,'_torch_compat_install_context')
    if backend=='jittor':
        import jittor as jt
        candidate=issubclass(torch.Tensor,jt.Var)
        if not candidate:raise ValueError('Candidate Tensor is not Jittor')
        for name in ['jittor','jittor-compat']:
            if md.version(name)!=config()['core_version']:raise ValueError('Framework version differs')
        info['framework_payload_sha256']=framework()
        with jt.runtime.scope(use_cuda=0,backend_fallback='error'):
            before=int(jt.core.backend_fallback_count());info['fallback_before']=before
            probe=torch.tensor([1,2],device='cpu');assert probe.device.type=='cpu' and probe.sum().item()==3
            info['tensor_owner']='jittor.Var';info['framework_commit']=config()['core_commit']
            try:yield torch,info
            finally:
                if framework()!=info['framework_payload_sha256']:raise RuntimeError('Framework changed during execution')
                jt.sync_all();info['fallback_after']=int(jt.core.backend_fallback_count())
                if info['fallback_after']!=before:raise RuntimeError('Backend fallback')
    else:
        if candidate or 'jittor' in sys.modules:raise ValueError('Reference is contaminated')
        info['tensor_owner']='native torch';info['torch_version']=str(torch.__version__)
        yield torch,info
