"""Every planted fault is found on its own line, nothing else is, and the clean twins give no findings."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "src" / "apple-hig" / "scripts" / "audit_code.py"
FIXTURES = ROOT / "tests" / "fixtures"


def run(folder):
    with tempfile.TemporaryDirectory() as out:
        subprocess.run([sys.executable, str(AUDIT), str(FIXTURES / folder), "--out", out], check=True, capture_output=True)
        data = json.loads((Path(out) / "findings.json").read_text())
    return {(f["rule"], place) for f in data["findings"] for place in f["places"]}


def planted(folder):
    want = set()
    for path in (FIXTURES / folder).rglob("*"):
        if path.is_file():
            for n, line in enumerate(path.read_text().split("\n"), 1):
                for rule in (re.search(r"// FAULT (.+)", line) or [None, ""])[1].split():
                    want.add((rule, f"{path.relative_to(FIXTURES / folder).as_posix()}:{n}"))
    return want


failed = 0
for folder in ("swift-faults", "flutter-faults", "swift-clean", "flutter-clean"):
    want, got = planted(folder), run(folder)
    ok = want == got and (bool(want) == folder.endswith("faults"))
    failed += not ok
    print("ok  " if ok else "FAIL", folder, f"{len(want)} planted, {len(got)} found",
          "" if ok else f"missed {sorted(want - got)} extra {sorted(got - want)}")
sys.exit(1 if failed else 0)
