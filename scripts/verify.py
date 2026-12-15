"""Run from any directory after installing requirements-check.txt. No network or data access."""
from pathlib import Path
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
for command in [
    ["analysis/self_consistency.py"],
    ["analysis/benchmarks.py"],
    ["analysis/torus_projection.py"],
    ["-m", "pytest", "-W", "error", "-q"],
]:
    subprocess.run([sys.executable, *command], cwd=ROOT, check=True,
                   env=dict(os.environ, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1"))
