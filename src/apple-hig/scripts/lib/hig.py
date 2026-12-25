"""Apple's limits (from data/hig-values.json) and the report both audits write."""
import json
from datetime import date
from pathlib import Path

VALUES = json.loads((Path(__file__).resolve().parents[2] / "data" / "hig-values.json").read_text())
PLATFORMS = {"ios": "iOS, iPadOS", "ipados": "iOS, iPadOS", "macos": "macOS", "tvos": "tvOS", "visionos": "visionOS", "watchos": "watchOS"}
SEVERITY = {"critical": 0, "major": 1, "minor": 2}


def limits(platform: str) -> dict:
    name = PLATFORMS[platform]
    access = VALUES["accessibility"]
    ratio = {(c["size"], c["weight"]): c["ratio"] for c in access["contrast"]}
    return {"platform": name, "text": access["text_size"][name], "control": access["control_size"][name],
            "contrast": ratio[("Up to 17 pts", "All")], "contrast_large": ratio[("18 pts", "All")]}


def finding(rule, lst, severity, what, where, why, fix, page, **extra) -> dict:
    return {"rule": rule, "list": lst, "severity": severity, "what": what, "where": where, "why": why, "fix": fix,
            "page": page, **extra}


def number(found: list[dict]) -> list[dict]:
    found.sort(key=lambda f: (f["list"] != "broken", SEVERITY[f["severity"]], f["rule"]))
    for i, f in enumerate(found, 1):
        f["n"] = i
    return found


def write(out: Path, title: str, line: str, found: list[dict], not_measured: list[str], extra: dict, tail: list[str] = ()):
    out.mkdir(parents=True, exist_ok=True)
    data = {"date": date.today().isoformat(), "hig_snapshot": VALUES["snapshot"], **extra, "findings": found, "not_measured": not_measured}
    (out / "findings.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    text = [f"# {title}", "", f"{data['date']} · HIG snapshot {VALUES['snapshot']} · {line}", ""]
    for key, name, none in (("broken", "Broken", "Nothing broken was found by these checks."),
                            ("differs", "Differs from the HIG", "No differences were found.")):
        rows = [f for f in found if f["list"] == key]
        text += [f"## {name} ({len(rows)})", ""]
        text += [f"{f['n']}. **[{f['severity']}] {f['what']}** at `{f['where']}`\n   Why: {f['why']} [{f['page']}] Fix: {f['fix']}"
                 for f in rows] or [none]
        text.append("")
    text += [f"## Not measured ({len(not_measured)})", "", *[f"- {n}" for n in not_measured], "", *tail]
    (out / "findings.md").write_text("\n".join(text).rstrip() + "\n")
    count = lambda k: sum(f["list"] == k for f in found)
    print(f"{count('broken')} broken, {count('differs')} differ from the HIG, {len(not_measured)} not measured -> {out}/findings.md")
