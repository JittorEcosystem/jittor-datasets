"""Candidate/reference ownership and explicit execution boundary."""
from contextlib import contextmanager
import importlib.metadata as md,json,os,platform,subprocess,sys
from provenance import config,framework
from pathlib import Path
DEVICES=("cpu","cuda","ascend")
# The Torch API names an Ascend NPU ``npu``; support pages record it as ``ascend``.
TORCH_DEVICES={"ascend":"npu"}
def torch_device(device):
    return TORCH_DEVICES.get(device,device)
def npu_name(index=0):
    try:
        out=subprocess.check_output(["npu-smi","info","-t","board","-i",str(index),"-c","0"],text=True,timeout=60)
    except (OSError,subprocess.SubprocessError) as error:
        raise RuntimeError("Ascend NPU inventory unavailable") from error
    for line in out.splitlines():
        key,_,value=line.partition(":")
        if key.strip()=="Chip Name" and value.strip():return "Ascend "+value.strip()
    raise RuntimeError("Ascend NPU inventory lacks a chip name")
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
    if device not in DEVICES:raise ValueError('Unsupported runtime device')
    physical=torch_device(device)
    if device=='cuda':name=gpu_name()
    elif device=='ascend':name=npu_name()
    else:name=hardware()
    info={'backend':backend,'device':device,'hardware':name,'python':platform.python_version(),'device_acceptance':False}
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
        use_cuda=1 if device in ('cuda','ascend') else 0
        with jt.runtime.scope(use_cuda=use_cuda,backend_fallback='error'):
            before=int(jt.core.backend_fallback_count());info['fallback_before']=before
            probe=torch.tensor([1,2],device=physical);assert probe.device.type==physical and probe.sum().item()==3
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
        if device=='ascend':
            import torch_npu  # noqa: F401  registers the npu device backend
        elif device not in ('cpu','cuda'):raise ValueError('Native reference supports cpu and cuda only')
        if device=='ascend' and not torch.npu.is_available():raise ValueError('Ascend requested but native torch_npu sees no device')
        if candidate or 'jittor' in sys.modules:raise ValueError('Reference is contaminated')
        if device=='cuda' and not torch.cuda.is_available():raise ValueError('Native reference has no CUDA runtime')
        info['tensor_owner']='native torch';info['torch_version']=str(torch.__version__)
        probe=torch.tensor([1,2],device=physical);assert probe.device.type==physical and int(probe.sum())==3
        info['device_acceptance']=True
        info['probe']={'device':probe.device.type,'tensor_owner':'native torch','sum':int(probe.sum())}
        if device=='cuda':info['device_name']=gpu_name()
        if device=='ascend':info['device_name']=npu_name()
        yield torch,info
