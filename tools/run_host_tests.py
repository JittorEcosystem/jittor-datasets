import os,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
env=os.environ.copy()
for key in ['PYTEST_ADDOPTS','PYTEST_PLUGINS','JITTOR_TORCH_SHIM']:env.pop(key,None)
env['PYTEST_DISABLE_PLUGIN_AUTOLOAD']='1'
raise SystemExit(subprocess.call([sys.executable,'-m','pytest','-q','tests'],cwd=root,env=env))
