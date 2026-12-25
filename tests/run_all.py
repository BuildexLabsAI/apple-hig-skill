"""Every check of the skill, side by side. Usage: python3 tests/run_all.py   (exit 0 = all passed)"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
runs = {t.name: subprocess.Popen([sys.executable, str(t)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        for t in sorted(HERE.glob("test_*.py"))}
failed = []
for name, run in runs.items():
    print(run.communicate()[0].strip())
    if run.returncode:
        failed.append(name)
print(f"\n{'FAILED: ' + ', '.join(failed) if failed else 'All checks passed.'}")
sys.exit(1 if failed else 0)
