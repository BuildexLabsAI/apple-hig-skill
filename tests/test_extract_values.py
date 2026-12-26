"""The value extractor stops on a gap: a missing cell, a repeated row, a row that is gone. With a snapshot in place the
whole run gives exactly the shipped file, and a page with one row less stops it."""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import extract_values as ev  # noqa: E402

VALUES = json.loads(ev.SHIPPED.read_text())
SNAP = ROOT / "snapshot" / f"{VALUES['snapshot']}-text"
bad = []


def stops(what, call):
    try:
        call()
    except SystemExit:
        return
    bad.append(f"did not stop: {what}")


RED = "| Red | red | R-255, G-0, B-0 | R-255, G-0, B-0 | R-255, G-0, B-0 | R-255, G-0, B-0 |"
HEAD = "## System colors\n| Name | API | Light | Dark | Light high | Dark high |\n"
if list(ev.color_table(ev.tables(HEAD + RED)[0])["Red"].values()) != ["red"] + ["#FF0000"] * 4:
    bad.append("a whole color row was misread")
stops("a color cell is gone", lambda: ev.color_table(ev.tables(HEAD + RED.rsplit("| R", 1)[0] + "|")[0]))
stops("an empty cell", lambda: ev.tables("## T\n| Style | Weight | Size |\n| Body |  | 17 |"))
stops("a row twice", lambda: ev.color_table(ev.tables(HEAD + RED + "\n" + RED)[0]))
less = copy.deepcopy(VALUES)
del less["type"]["macos"]["Body"]
if ev.gone(VALUES, less) != ["/type/macos/Body"] or ev.gone(VALUES, VALUES):
    bad.append(f"a missing row was not named: {ev.gone(VALUES, less)}")

note = " (no snapshot: the whole run was NOT checked)"
if SNAP.is_dir():
    note = ""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        run = lambda snap, *more: subprocess.run([sys.executable, str(ROOT / "scripts/extract_values.py"), str(snap), str(tmp / "o.json"),
                                                  "--date", VALUES["snapshot"], *more], capture_output=True, text=True)
        if run(SNAP).returncode or json.loads((tmp / "o.json").read_text()) != VALUES:
            bad.append("the snapshot does not give the shipped values")
        (tmp / "o.json").unlink(missing_ok=True)
        shutil.copytree(SNAP, tmp / "less")
        page = tmp / "less" / "typography.md"
        lines = page.read_text().split("\n")
        at = next(i for i, line in enumerate(lines) if "macOS built-in text styles" in line)
        del lines[next(i for i in range(at, len(lines)) if lines[i].startswith("| Body"))]
        page.write_text("\n".join(lines))
        short = run(tmp / "less")
        if short.returncode == 0 or "/type/macos/Body" not in short.stderr or (tmp / "o.json").exists():
            bad.append(f"a missing row was shipped: {short.stderr[-200:]}")
        if run(tmp / "less", "--removed-ok").returncode:
            bad.append("--removed-ok still stops")
print("\n".join([*bad, ("FAIL" if bad else "ok  ") + " extract values" + note]))
sys.exit(1 if bad else 0)
