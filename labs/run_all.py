"""Run every local lab in this folder and report pass or fail.

Each lab runs in its own temporary working directory with the Python
standard library only. Nothing here connects to Databricks.
Usage: python run_all.py
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
LABS = [("ch04_first_agent/check_claims.py", HERE / "ch04_first_agent")]
LABS += [(p.name, None) for p in sorted(HERE.glob("ch*_*.py"))]

failed = 0
for name, cwd in LABS:
    with tempfile.TemporaryDirectory() as tmp:
        result = subprocess.run(
            [sys.executable, str(HERE / name)],
            cwd=cwd or tmp, capture_output=True, text=True, timeout=120,
        )
    ok = result.returncode == 0
    failed += not ok
    last = (result.stdout.strip().splitlines() or [""])[-1]
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {last}")
    if not ok:
        print(result.stderr.strip())

print(f"\n{len(LABS) - failed} of {len(LABS)} labs passed")
sys.exit(1 if failed else 0)
