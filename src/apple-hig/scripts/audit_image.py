"""Audit a picture (a simulator screenshot or a design export) against Apple's limits: contrast, target sizes and text
sizes inside boxes, plus a numbered picture of every finding.

Whoever looks at the picture writes the boxes, in image pixels, as a JSON spec:
  {"platform": "ios", "scale": 3,                          image pixels per point (iPhone screenshots: usually 3)
   "items": [
     {"label": "Body text", "kind": "text", "box": [x, y, w, h], "size": 17, "bold": false},   size in points, if known
     {"label": "Menu icon", "kind": "icon", "box": [x, y, w, h]},
     {"label": "Close button", "kind": "target", "box": [x, y, w, h]},                          the tappable area as drawn
     {"label": "Two prominent buttons", "kind": "note", "list": "differs", "box": [x, y, w, h], "why": "", "fix": "", "page": "buttons"}]}

Add "system": true to a text or icon in a color the system chose: a system color, or a standard component nobody
restyled. Know it from the code, never from the look. Its contrast then goes to "Differs": system colors have a stronger
version for Increase Contrast. Sizes are judged as always. Leave "size" out when the system picks it and you do not know it.

Contrast limits: 4.5:1 for text up to 17 pt; 3:1 from 18 pt and for bold text [accessibility]. Icons use 3:1, which is
WCAG 1.4.11, not a number the HIG gives. A ratio within 0.3 of the limit is marked borderline: it is a pixel estimate.

Usage: python3 audit_image.py <picture> <spec.json> --out <dir>
"""
import argparse
import json
import math
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import hig  # noqa: E402
from lib.pixels import draw_markers, measure_contrast  # noqa: E402

KINDS = ("text", "icon", "target", "note")


def number(v) -> bool:
    return type(v) in (int, float) and math.isfinite(v)


def valid(item, n: int):
    """A clear stop on an item the audit cannot read."""
    if not isinstance(item, dict):
        raise SystemExit(f"item {n} is not an object with label, kind and box")
    name = f"item {n} ({item.get('label', 'no label')})"
    if item.get("kind") not in KINDS:
        raise SystemExit(f"{name}: unknown kind {item.get('kind')}, one of {', '.join(KINDS)}")
    box = item.get("box")
    if not isinstance(box, list) or len(box) != 4 or not all(number(v) for v in box) or min(box[2:]) <= 0:
        raise SystemExit(f"{name} needs a box: [x, y, width, height] in image pixels, width and height over 0")
    if item.get("size") is not None and not (number(item["size"]) and item["size"] > 0):
        raise SystemExit(f"{name}: size is a number of points")
    for key in ("bold", "system"):
        if not isinstance(item.get(key, False), bool):
            raise SystemExit(f"{name}: {key} is true or false")
    if item.get("list", "differs") not in ("broken", "differs"):
        raise SystemExit(f"{name}: list is broken or differs")
    if item.get("severity", "minor") not in tuple(hig.SEVERITY):
        raise SystemExit(f"{name}: severity is one of {', '.join(hig.SEVERITY)}")
    for key in ("label", "why", "fix", "page"):
        if not isinstance(item.get(key, ""), str):
            raise SystemExit(f"{name}: {key} is text")


def check(img, item, scale, lim):
    """(findings, measurement, note when it could not be measured) for one box."""
    kind, label = item["kind"], item.get("label", item["kind"])
    box = [round(v) for v in item["box"]]
    where = f"{label} ({box[0]},{box[1]} {box[2]}x{box[3]} px)"
    if kind == "note":
        return [hig.finding("note", item.get("list", "differs"), item.get("severity", "minor"), label, where,
                            item.get("why", ""), item.get("fix", ""), item.get("page", "no page given"), box=box)], None, None
    if kind == "target":
        w, h = box[2] / scale, box[3] / scale
        size, low, good = f"{w:.0f}x{h:.0f} pt", lim["control"]["minimum"], lim["control"]["default"]
        seen = {"label": label, "kind": kind, "w": round(w, 1), "h": round(h, 1)}
        fix = f"Give the control a {good}x{good} pt hit region; the drawn shape may stay smaller."
        if round(min(w, h), 1) < low:
            return [hig.finding("target-minimum", "broken", "major", f"Control {size}, below the {low} pt minimum", where,
                                f"{lim['platform']} controls are at least {low}x{low} pt.", fix, "accessibility", box=box)], seen, None
        if round(min(w, h), 1) < good:
            return [hig.finding("target-default", "differs", "minor", f"Control {size}, below the default {good} pt", where,
                                f"{lim['platform']}'s default control size is {good}x{good} pt.", fix, "accessibility", box=box)], seen, None
        return [], seen, None
    found = []
    size = item.get("size")
    if kind == "text" and size is not None and size < lim["text"]["minimum"]:
        found.append(hig.finding("text-minimum", "broken", "major", f"Text {size:g} pt, below the {lim['text']['minimum']} pt minimum",
                                 where, f"{lim['platform']} text is at least {lim['text']['minimum']} pt.",
                                 "Use a system text style.", "accessibility", box=box))
    large = kind == "text" and (item.get("bold") or (size or 0) >= 18)
    need = lim["contrast_large"] if large or kind == "icon" else lim["contrast"]
    got = measure_contrast(img, box)
    if got is None:
        return found, {"label": label, "kind": kind, "ratio": None}, f"{label}: no ink found in the box; it is missing or the box is off."
    near = abs(got["ratio"] - need) < 0.3
    if got["ratio"] < need:
        found.append(hig.finding(
            "contrast", "broken", "critical" if got["ratio"] < need - 1.5 else "major",
            f"{'Icon' if kind == 'icon' else 'Text'} contrast {got['ratio']}:1, needs {need:g}:1 ({got['fg']} on {got['bg']}"
            + ("; borderline, a pixel estimate)" if near else ")"), where,
            "WCAG 1.4.11, for icons." if kind == "icon" else "The minimum contrast the HIG gives for this text size and weight.",
            "Use a system color, or a darker or lighter tone that passes in light, dark and Increase Contrast.",
            "accessibility", box=box))
    elif large and got["ratio"] < lim["contrast"]:
        found.append(hig.finding(
            "contrast-large", "differs", "minor", f"Large or bold text at {got['ratio']}:1, under {lim['contrast']:g}:1", where,
            "The accessibility page accepts 3:1 here; the Dark Mode page asks for 4.5:1 for all text.",
            "Aim for 4.5:1, most of all when bold text is small.", "dark-mode", box=box))
    return found, {"label": label, "kind": kind, "need": need, "borderline": near, **got}, None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("picture")
    ap.add_argument("spec")
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    try:
        img = Image.open(args.picture).convert("RGBA")
        spec = json.loads(Path(args.spec).read_text())
    except (OSError, ValueError) as e:
        raise SystemExit(f"cannot read the picture or the spec: {e}")
    if not isinstance(spec, dict) or not isinstance(spec.get("items"), list):
        raise SystemExit("the spec looks like {\"platform\": \"ios\", \"scale\": 3, \"items\": [...]}")
    clear = img.getextrema()[3][0] < 255
    img = Image.alpha_composite(Image.new("RGBA", img.size, "white"), img).convert("RGB")
    platform, scale = spec.get("platform", "ios"), spec.get("scale")
    if not isinstance(platform, str) or platform not in hig.PLATFORMS:
        raise SystemExit(f"unknown platform {platform}: one of {', '.join(hig.PLATFORMS)}")
    if not number(scale) or scale <= 0:
        raise SystemExit("the spec needs a scale: image pixels per point (3 for most iPhone screenshots)")
    for n, item in enumerate(spec["items"], 1):
        valid(item, n)
    lim = hig.limits(platform)
    found, measured = [], []
    missing = ["Dynamic Type, Reduce Motion, VoiceOver labels and dark mode: one picture cannot show them."]
    if clear:
        missing.append("Transparent parts of the picture were measured on white: use a picture with its real background.")
    for item in spec["items"]:
        new, seen, note = check(img, item, scale, lim)
        if item.get("system"):
            for f in (f for f in new if f["rule"] == "contrast"):
                f.update(list="differs", severity="minor", why=f["why"] + " The system chose this color, not the app.",
                         fix="Look at it with Increase Contrast and larger text; if the content matters, use a stronger system style.")
        found += new
        measured += [seen] if seen else []
        missing += [note] if note else []
    hig.number(found)
    tail = ["## Measured", ""]
    for m in measured:
        if m["kind"] == "target":
            tail.append(f"- {m['label']}: {m['w']:g} x {m['h']:g} pt")
        elif m["ratio"] is not None:
            tail.append(f"- {m['label']}: {m['ratio']}:1 ({m['fg']} on {m['bg']}), needs {m['need']:g}:1" + (", borderline" if m["borderline"] else ""))
    hig.write(args.out, f"HIG audit of a picture: {Path(args.picture).name}",
              f"{lim['platform']} · {img.width}x{img.height} px at {scale:g}x · pixel estimates", found, missing,
              {"platform": platform, "scale": scale, "measured": measured}, tail)
    draw_markers(img, [{"n": f["n"], "list": f["list"], "box": f["box"]} for f in found], scale, args.out / "audit-image.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
