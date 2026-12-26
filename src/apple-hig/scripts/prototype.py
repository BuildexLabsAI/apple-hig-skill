"""Make a SwiftUI prototype for iPhone and iPad from the template, on the brand's own colors.

Usage: python3 prototype.py <brand.json> --out <dir> [--force]

brand.json, every field but the name optional:
  {"name": "Example", "bundle": "com.example.prototype", "font_design": "default|rounded|serif|monospaced",
   "colors": {"AccentColor": {"light": "#0A5BD3", "dark": "#7FB2FF", "light_high": "#083F92", "dark_high": "#B5D2FF"},
              "BrandGround": {"light": "#FFFFFF", "dark": "#101418"}},
   "pairs": [["AccentColor", "BrandGround", 4.5]]}

Each color becomes a color set with light, dark and, when given, high-contrast variants. AccentColor tints the app.
Every pair is measured in all four appearances and written to colors-report.md; a failing pair ends the run with 1 and
the files are still written. Without a pair for AccentColor it is measured as text on the system background.
An existing folder gets its colors and Brand.swift again; the screens stay, unless --force writes the template's files
again. A folder this script did not make, or with links inside, is refused.
"""
import argparse
import json
import math
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import hig  # noqa: E402
from lib.pixels import contrast  # noqa: E402

TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "prototype"
LOOKS = ("light", "dark", "light_high", "dark_high")
SYSTEM = {"light": "#FFFFFF", "dark": "#000000"}
OWN = "Written by the prototype script"  # in Brand.swift: how a folder of ours is known
DESIGNS = ("default", "rounded", "serif", "monospaced")


def look(color: dict, name: str) -> str:
    return color.get(name) or color[name.split("_")[0]]


def colorset(color: dict) -> dict:
    entries = []
    for name in LOOKS:
        if name not in color:
            continue
        traits = [{"appearance": "luminosity", "value": "dark"}] if name.startswith("dark") else []
        traits += [{"appearance": "contrast", "value": "high"}] if name.endswith("high") else []
        r, g, b = (f"0x{color[name][i:i + 2].upper()}" for i in (1, 3, 5))
        entries.append({"idiom": "universal", **({"appearances": traits} if traits else {}),
                        "color": {"color-space": "srgb", "components": {"red": r, "green": g, "blue": b, "alpha": "1.000"}}})
    return {"colors": entries, "info": {"author": "xcode", "version": 1}}


def check(brand: dict) -> dict:
    """The brand's colors, or a clear stop."""
    if not isinstance(brand, dict) or not isinstance(brand.get("name"), str) or not re.fullmatch(r"[\w .&-]{1,30}", brand["name"]):
        raise SystemExit("brand.json needs a name: letters, digits, spaces, . & - (30 at most)")
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9-]*(\.[A-Za-z0-9][A-Za-z0-9-]*)+", str(brand.get("bundle", "com.example.prototype"))):
        raise SystemExit("bundle looks like com.example.prototype: letters, digits, hyphens and periods, no accents")
    if brand.get("font_design", "default") not in DESIGNS:
        raise SystemExit(f"font_design is one of {', '.join(DESIGNS)}")
    colors = brand.get("colors", {})
    if not isinstance(colors, dict) or not all(isinstance(c, dict) for c in colors.values()):
        raise SystemExit("colors looks like {\"AccentColor\": {\"light\": \"#0A5BD3\", \"dark\": \"#7FB2FF\"}}")
    for name, color in colors.items():
        if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", name):
            raise SystemExit(f"color name {name}: letters and digits, starting with a capital")
        if not {"light", "dark"} <= set(color) <= set(LOOKS):
            raise SystemExit(f"{name} needs light and dark; light_high and dark_high are optional")
        for value in color.values():
            if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(value)):
                raise SystemExit(f"{name}: {value} is not a #RRGGBB color")
    pairs = brand.get("pairs", [])
    if not isinstance(pairs, list):
        raise SystemExit("pairs looks like [[\"AccentColor\", \"BrandGround\", 4.5]]")
    for pair in pairs:
        if (not isinstance(pair, list) or len(pair) != 3 or not all(isinstance(p, str) and p in colors for p in pair[:2])
                or type(pair[2]) not in (int, float) or not math.isfinite(pair[2])):
            raise SystemExit(f"pair {pair}: [front color, back color, ratio], both named in colors, the ratio a number")
    return colors


def refuse_foreign(out: Path):
    """Stop before writing into a folder that is not ours, or through a link that leads out of it."""
    if out.is_symlink():
        raise SystemExit(f"{out} is a link: give the folder itself")
    if out.exists() and not out.is_dir():
        raise SystemExit(f"{out} is a file: give a folder")
    if not out.exists() or not any(f.name[0] != "." for f in out.iterdir()):
        return
    made = out / "Prototype" / "Brand.swift"
    if not made.is_file() or OWN not in made.read_text(errors="replace"):
        raise SystemExit(f"{out} holds something else: give a new folder")
    for part in ("Prototype", "Prototype.xcodeproj", "colors-report.md"):
        links = [p for p in (out / part, *(out / part).rglob("*")) if p.is_symlink()]
        if links:
            raise SystemExit(f"{links[0]} is a link: nothing was written, give a new folder")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("brand", type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    try:
        brand = json.loads(args.brand.read_text())
    except (OSError, ValueError) as e:
        raise SystemExit(f"cannot read {args.brand}: {e}")
    colors = check(brand)
    app = args.out / "Prototype"
    refuse_foreign(args.out)
    if not app.exists() or args.force:
        shutil.copytree(TEMPLATE, args.out, dirs_exist_ok=True)
        project = args.out / "Prototype.xcodeproj" / "project.pbxproj"
        fill = {"__NAME__": brand["name"], "__BUNDLE__": brand.get("bundle", "com.example.prototype")}
        project.write_text(re.sub("__NAME__|__BUNDLE__", lambda m: fill[m.group()], project.read_text()))
    for name, color in colors.items():
        folder = app / "Assets.xcassets" / f"{name}.colorset"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "Contents.json").write_text(json.dumps(colorset(color), indent=2) + "\n")
    own = "".join(f"    static let `{n[0].lower() + n[1:]}` = Color(\"{n}\")\n" for n in colors if n != "AccentColor")
    (app / "Brand.swift").write_text(
        f"import SwiftUI\n\n/// {OWN} from brand.json: change that file, not this one.\nenum Brand {{\n"
        f"    static let fontDesign: Font.Design = .{brand.get('font_design', 'default')}\n{own}}}\n")
    pairs = [(a, b, colors[a], colors[b], float(r)) for a, b, r in brand.get("pairs", [])]
    if "AccentColor" in colors and not any(p[0] == "AccentColor" for p in pairs):
        pairs.append(("AccentColor", "system background", colors["AccentColor"], SYSTEM, hig.limits("ios")["contrast"]))
    report, failed = ["# Color report", "", "| Pair | Look | Ratio | Needs | |", "|---|---|---|---|---|"], 0
    for front, back, a, b, need in pairs:
        for name in LOOKS:
            ratio = contrast(look(a, name), look(b, name))
            failed += ratio < need
            report.append(f"| {front} on {back} | {name.replace('_high', ', increased contrast')} | {ratio:.2f}:1 | {need:g}:1 | {'FAIL' if ratio < need else 'ok'} |")
    (args.out / "colors-report.md").write_text("\n".join(report) + "\n")
    print(f"{args.out}: {len(colors)} colors, {len(pairs) * 4} contrast checks, {failed} failed -> colors-report.md")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
