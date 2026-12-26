"""Extract every number table the skill uses from a rendered HIG snapshot into one JSON file.

    python3 scripts/extract_values.py <snapshot-text-dir> <out.json> --date YYYY-MM-DD [--removed-ok]

Values come only from the snapshot. Each group names its page. A table that is missing or has a new
shape stops the run: a silent gap would let an old value live on. So does a value that the shipped file has and the
new pages do not. When Apple really removed it, run again with --removed-ok.
"""
import argparse
import json
import re
from pathlib import Path

SHIPPED = Path(__file__).resolve().parent.parent / "src" / "apple-hig" / "data" / "hig-values.json"
RGB = re.compile(r"R-(\d+),\s*G-(\d+),\s*B-(\d+)")


def tables(text):
    """[(heading path, header row, rows)] for every table in a page."""
    found, path, block = [], {}, []

    def flush():
        if len(block) > 1:
            head = " > ".join(path[k] for k in sorted(path))
            found.append((head, block[0], whole(head, block[0], block[1:])))
        block.clear()

    for line in text.split("\n"):
        heading = re.match(r"(#{1,6}) (.*)", line)
        if line.startswith("| "):
            block.append([c.strip() for c in line.strip().strip("|").split(" | ")])
            continue
        flush()
        if heading:
            level = len(heading[1])
            path = {k: v for k, v in path.items() if k < level}
            path[level] = heading[2].strip()
    flush()
    return found


def whole(head, header, rows):
    """The rows, or a stop when one has a missing or empty cell, or too many."""
    for row in rows:
        if len(row) != len(header):
            raise SystemExit(f"{len(row)} cells in a row of {len(header)} under {head!r}: {row}")
        if not all(row):
            raise SystemExit(f"an empty cell under {head!r}: {row}")
    return rows


def keyed(rows):
    """[(name, row)], or a stop when a name is empty or used twice."""
    names = [r[0] for r in rows]
    if len(set(names)) != len(names) or not all(names):
        raise SystemExit(f"empty or repeated row names: {names}")
    return list(zip(names, rows))


def gone(old, new, path=""):
    """The path of every value the shipped file has and the new one lacks."""
    if not isinstance(old, dict):
        return []
    return [g for k, v in old.items() for g in (gone(v, new[k], f"{path}/{k}") if k in new else [f"{path}/{k}"])]


def number(cell):
    value = float(re.sub(r"[^\d.+-]", "", cell.replace("\u2212", "-")))
    return int(value) if value.is_integer() else value


def pick(page_tables, needle, count):
    hits = [t for t in page_tables if needle in t[0]]
    if len(hits) != count:
        raise SystemExit(f"expected {count} tables under {needle!r}, found {len(hits)}")
    return hits


def type_table(table):
    _, header, rows = table
    if len(header) != 5 or "Size" not in header[2]:
        raise SystemExit(f"unexpected type table header: {header}")
    return {n: {"weight": r[1], "size": number(r[2]), "leading": number(r[3]), "emphasized": r[4]} for n, r in keyed(rows)}


def last(table):
    return table[0].split(" > ")[-1]


def color_table(table):
    _, header, rows = table
    if len(header) != 6:
        raise SystemExit(f"unexpected color table header: {header}")
    out = {}
    for name, row in keyed(rows):
        cells = []
        for cell in row[2:6]:
            match = RGB.search(cell)
            if not match:
                raise SystemExit(f"no RGB value in {row[0]}: {cell!r}")
            cells.append("#%02X%02X%02X" % tuple(int(x) for x in match.groups()))
        out[name] = {"api": row[1], **dict(zip(("light", "dark", "light_contrast", "dark_contrast"), cells))}
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--date", required=True)
    parser.add_argument("--removed-ok", action="store_true")
    args = parser.parse_args()
    page = {n: tables((args.snapshot / f"{n}.md").read_text()) for n in ("typography", "color", "layout", "accessibility")}
    typo = page["typography"]
    values = {
        "source": "Apple Human Interface Guidelines, developer.apple.com/design/human-interface-guidelines",
        "snapshot": args.date,
        "type": {
            "page": "typography",
            "ios": {last(t): type_table(t) for t in pick(typo, "iOS, iPadOS Dynamic Type sizes", 7)},
            "ios_accessibility": {last(t): type_table(t) for t in pick(typo, "iOS, iPadOS larger accessibility", 5)},
            "macos": type_table(pick(typo, "macOS built-in text styles", 1)[0]),
            "tvos": type_table(pick(typo, "tvOS built-in text styles", 1)[0]),
            "watchos": {last(t): type_table(t) for t in pick(typo, "watchOS Dynamic Type sizes", 6)},
            "watchos_accessibility": {last(t): type_table(t) for t in pick(typo, "watchOS larger accessibility", 3)},
        },
        "tracking": {"page": "typography"},
        "color": {
            "page": "color",
            "system": color_table(pick(page["color"], "System colors", 1)[0]),
            "gray": color_table(pick(page["color"], "system gray colors", 1)[0]),
        },
        "tvos_grid": {"page": "layout"},
    }
    access = {"page": "accessibility", "text_size": {}, "control_size": {}, "contrast": []}
    side = lambda cell: number(cell.split("x")[0])
    for _, header, rows in page["accessibility"]:
        if header == ["Platform", "Default size", "Minimum size"]:
            access["text_size"] = {n: {"default": number(r[1]), "minimum": number(r[2])} for n, r in keyed(rows)}
        elif header == ["Platform", "Default control size", "Minimum control size"]:
            access["control_size"] = {n: {"default": side(r[1]), "minimum": side(r[2])} for n, r in keyed(rows)}
        elif header == ["Text size", "Text weight", "Minimum contrast ratio"]:
            access["contrast"] = [{"size": r[0], "weight": r[1], "ratio": float(r[2].split(":")[0])} for r in rows]
    if not (len(access["text_size"]) == len(access["control_size"]) == 5 and len(access["contrast"]) == 3):
        raise SystemExit("the accessibility tables changed shape")
    values["accessibility"] = access
    for table in (t for t in typo if "Tracking values" in t[0]):
        group = " / ".join(table[0].split(" > ")[-2:])
        values["tracking"][group] = {n: {"em_1000": number(r[1]), "pt": number(r[2])} for n, r in keyed(table[2])}
    if len(values["tracking"]) < 2:
        raise SystemExit("no tracking tables found")
    grids = [t for t in page["layout"] if "column grid" in last(t)]
    if len(grids) != 8:
        raise SystemExit(f"expected 8 tvOS grids, found {len(grids)}")
    for table in grids:
        values["tvos_grid"][last(table)] = {n: number(r[1]) for n, r in keyed(table[2])}
    lost = gone(json.loads(SHIPPED.read_text()), values) if SHIPPED.exists() else []
    if lost and not args.removed_ok:
        raise SystemExit("in the shipped values but not on these pages (--removed-ok when Apple removed them):\n" + "\n".join(lost))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(values, indent=1, ensure_ascii=False) + "\n")
    print("type tables", sum(len(v) if k.startswith(("ios", "watchos")) else 1
                             for k, v in values["type"].items() if k != "page"),
          "| tracking", {k: len(v) for k, v in values["tracking"].items() if k != "page"},
          "| colors", len(values["color"]["system"]), "+", len(values["color"]["gray"]),
          "| tvOS grids", len(values["tvos_grid"]) - 1)


if __name__ == "__main__":
    main()
