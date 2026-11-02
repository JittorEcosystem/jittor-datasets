"""Run a deterministic local dataset/tokenization example."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from workloads import smoke
print(smoke())
