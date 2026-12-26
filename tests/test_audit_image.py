"""A drawn picture with known colors and boxes: contrast, target and text limits come out as Apple's numbers say."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "src" / "apple-hig" / "scripts" / "audit_image.py"
SCALE = 3
FONTS = ("/System/Library/Fonts/Helvetica.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")

img = Image.new("RGB", (900, 900), "#FFFFFF")
draw = ImageDraw.Draw(img)
font = ImageFont.truetype(next(f for f in FONTS if Path(f).exists()), 17 * SCALE)
for y, color in ((30, "#767676"), (130, "#8A8A8A"), (230, "#8A8A8A")):  # 4.54:1, 3.45:1, 3.45:1
    draw.text((30, y), "Sample text", font=font, fill=color)
text = lambda label, y, **extra: {"label": label, "kind": "text", "box": [20, y, 330, 70], **extra}
target = lambda label, pt: {"label": label, "kind": "target", "box": [500, 100, pt * SCALE, pt * SCALE]}
items = [text("passes", 25, size=17), text("too faint", 125, size=17), text("bold passes", 225, size=17, bold=True),
         text("too small", 25, size=10), target("t27", 27), target("t28", 28), target("t43", 43), target("t44", 44),
         text("system gray", 125, size=17, system=True), text("small system label", 25, size=10, system=True),
         {**target("small system button", 20), "system": True},
         {"label": "empty", "kind": "text", "box": [600, 600, 100, 50]}]
want = {("contrast", "too faint"), ("contrast-large", "bold passes"), ("text-minimum", "too small"), ("target-minimum", "t27"), ("target-default", "t28"), ("target-default", "t43"),
        ("contrast", "system gray"), ("text-minimum", "small system label"),
        ("target-minimum", "small system button")}
broken = {"too faint", "too small", "t27", "small system label", "small system button"}

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    img.save(tmp / "p.png")
    (tmp / "s.json").write_text(json.dumps({"platform": "ios", "scale": SCALE, "items": items}))
    subprocess.run([sys.executable, str(AUDIT), str(tmp / "p.png"), str(tmp / "s.json"), "--out", str(tmp / "o")], check=True, capture_output=True)
    data = json.loads((tmp / "o" / "findings.json").read_text())
    crashed = []
    for wrong in ("text", {"kind": ["text"], "box": [0, 0, 9, 9]}, {"kind": "text", "box": [0, 0, 0, 9]}, {**items[0], "size": "12"},
                  {**items[0], "box": [0, 0, float("nan"), 9]}, {"kind": "note", "box": [0, 0, 9, 9], "list": "bad"},
                  {"kind": "note", "box": [0, 0, 9, 9], "severity": "huge"}, {**items[0], "system": "yes"}):
        (tmp / "w.json").write_text(json.dumps({"scale": SCALE, "items": [wrong]}))
        run = subprocess.run([sys.executable, str(AUDIT), str(tmp / "p.png"), str(tmp / "w.json"), "--out", str(tmp / "w")],
                             capture_output=True, text=True)
        if run.returncode == 0 or "Traceback" in run.stderr or (tmp / "w").exists():
            crashed.append(wrong)
    drawn = (tmp / "o" / "audit-image.png").exists()
got = {(f["rule"], f["where"].split(" (")[0]) for f in data["findings"]}
in_broken = {f["where"].split(" (")[0] for f in data["findings"] if f["list"] == "broken"}
ok = got == want and in_broken == broken and not crashed and drawn and any("empty" in n for n in data["not_measured"])
print("ok  " if ok else "FAIL", "picture audit", "" if ok else f"missed {want - got} extra {got - want} broken {in_broken} not stopped {crashed}")
sys.exit(0 if ok else 1)
