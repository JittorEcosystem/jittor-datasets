"""Candidate/reference ownership and explicit execution boundary."""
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
def gpu_name():
    import subprocess
    try:
        out=subprocess.run(["nvidia-smi","--query-gpu=name","--format=csv,noheader"],capture_output=True,text=True,timeout=15)
        if out.returncode==0 and out.stdout.strip():return out.stdout.strip().splitlines()[0]
    except Exception:pass
    return "NVIDIA GPU (unnamed)"
@contextmanager
def runtime(backend,device='cpu',verify_framework=True):
    if device not in ('cpu','cuda'):raise ValueError('Unsupported runtime device')
    info={'backend':backend,'device':device,'hardware':gpu_name() if device=='cuda' else hardware(),'python':platform.python_version(),'device_acceptance':False}
    if backend=='host':yield None,info;return
    if backend=='torch' and os.environ.get('JITTOR_TORCH_SHIM')=='1':raise ValueError('Reference inherits shim')
    if backend=='jittor':
        os.environ['JITTOR_TORCH_SHIM']='1'
        info['framework_payload_sha256']=framework() if verify_framework else None
    import torch
    candidate=hasattr(torch,'_torch_compat_install_context')
    if backend=='jittor':
        import jittor as jt
        candidate=issubclass(torch.Tensor,jt.Var)
        if not candidate:raise ValueError('Candidate Tensor is not Jittor')
        for name in ['jittor','jittor-compat']:
            if md.version(name)!=config()['core_version']:raise ValueError('Framework version differs')
        info['framework_payload_sha256']=framework() if verify_framework else None
        use_cuda=1 if device=='cuda' else 0
        with jt.runtime.scope(use_cuda=use_cuda,backend_fallback='error'):
            before=int(jt.core.backend_fallback_count());info['fallback_before']=before
            probe=torch.tensor([1,2],device=device);assert probe.device.type==device and probe.sum().item()==3
            info['tensor_owner']='jittor.Var';info['framework_commit']=config()['core_commit']
            # Device acceptance is granted only after a real Jittor tensor was
            # created on the requested device, summed, and the result observed.
            info['device_acceptance']=True
            info['probe']={'device':probe.device.type,'tensor_owner':'jittor.Var','sum':int(probe.sum().item())}
            try:yield torch,info
            finally:
                if verify_framework and framework()!=info['framework_payload_sha256']:raise RuntimeError('Framework changed during execution')
                jt.sync_all();info['fallback_after']=int(jt.core.backend_fallback_count())
                if info['fallback_after']!=before:raise RuntimeError('Backend fallback')
    else:
        if candidate or 'jittor' in sys.modules:raise ValueError('Reference is contaminated')
        if device=='cuda' and not torch.cuda.is_available():raise ValueError('Native reference has no CUDA runtime')
        info['tensor_owner']='native torch';info['torch_version']=str(torch.__version__)
        probe=torch.tensor([1,2],device=device);assert probe.device.type==device and int(probe.sum())==3
        info['device_acceptance']=True
        info['probe']={'device':probe.device.type,'tensor_owner':'native torch','sum':int(probe.sum())}
        if device=='cuda':info['device_name']=gpu_name()
        yield torch,info
