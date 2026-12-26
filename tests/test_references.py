"""The reference files against Apple's pages.

Always: each file's length, its snapshot line, real file and page names. With a local snapshot (snapshot/<date>-text,
not in git, see scripts/snapshot.py): every number stands on a page the line names, every API name exists on Apple's
pages, and no run of 12 words is Apple's own text. It cannot tell "at least" from "at most": whoever changes a rule
reads it against Apple's page.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT / "src" / "apple-hig" / "references"
VALUES = json.loads((ROOT / "src" / "apple-hig" / "data" / "hig-values.json").read_text())
OWN = {"scope", "sources", "pipeline-build", "pipeline-audit", "prototype", "brand-first", "platform-swiftui",
       "platform-flutter", "technologies"}  # our own method, not a digest of pages
MADE = {"colors-report.md", "findings.md"}  # written by the scripts
WORDS = {w: str(i) for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve".split())}
WORDS |= {"once": "1", "single": "1", "twice": "2", "pair": "2", "both": "2", "half": "2", "third": "3", "quarter": "4",
          "thirds": "3", "first": "1", "second": "2", "double": "2", "a": "1", "an": "1"}
SNAP = ROOT / "snapshot" / f"{VALUES['snapshot']}-text"


def thousands(text: str) -> str:
    """1,280 becomes 1280; a color such as 166,255,246 stays three numbers."""
    return re.sub(r"(?<![\d,])(\d{1,3}),(\d{3})(?![\d,])", r"\1\2", text)


def numbers(text: str) -> set[str]:
    text = thousands(text)
    found = {f"{float(n):g}" for n in re.findall(r"(?<![\w.])\d+(?:\.\d+)?", re.sub(r"[x×](?=\d)", " ", text))}
    return found | {WORDS[w] for w in re.findall(r"[a-z]+", text.lower()) if w in WORDS}


def sections(text: str):
    """(heading, lines) of a file; a page named under a heading covers its tables."""
    part, head = [], ""
    for n, line in enumerate(text.split("\n"), 1):
        if line.startswith("## "):
            yield head, part
            part, head = [], line
        part.append((n, line))
    yield head, part


def main() -> int:
    bad, checked = [], 0
    pages = {p.stem: p.read_text() for p in SNAP.glob("*.md")} if SNAP.is_dir() else {}
    all_text = "\n".join(pages.values())
    values = numbers(json.dumps(VALUES))
    plain = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace("’", "'"))
    grams = set()
    for text in pages.values():
        w = plain(text)
        grams |= {tuple(w[i:i + 12]) for i in range(len(w) - 11)}
    for file in sorted(REFS.glob("*.md")):
        text, name = file.read_text(), file.stem
        if len(text.split("\n")) > 151:
            bad.append(f"{name}: {len(text.splitlines())} lines, the limit is 150")
        for other in re.findall(r"`([a-z-]+\.md)`", text):
            if other not in MADE and not (REFS / other).exists():
                bad.append(f"{name}: names {other}, which does not exist")
        w = plain(text)
        copied = {i for i in range(len(w) - 11) if tuple(w[i:i + 12]) in grams}
        bad += [f"{name}: Apple's own words: {' '.join(w[i:i + 12])}" for i in sorted(copied) if i - 1 not in copied]
        if name in OWN:
            continue
        head = re.search(r"Snapshot (\S+?)\. Pages: (.+?)\.\s", text, re.S)
        if not head or head.group(1) != VALUES["snapshot"]:
            bad.append(f"{name}: no line 'Snapshot {VALUES['snapshot']}. Pages: ...'")
            continue
        listed = [p.strip(" `") for p in head.group(2).replace("\n", " ").split(",")]
        if not pages:
            continue
        bad += [f"{name}: no page {p}" for p in listed if p not in pages]
        for title, part in sections(text):
            block = "\n".join(line for _, line in part)
            named = {p for group in re.findall(r"\[([a-z0-9, -]+)\]", block) for p in group.split(", ") if p in pages}
            for n, line in part:
                own = {p for group in re.findall(r"\[([a-z0-9, -]+)\]", line) for p in group.split(", ")}
                bad += [f"{name}:{n}: no page {p}" for p in own if re.fullmatch(r"[a-z][a-z0-9-]{2,}", p) and p not in pages]
                if line.startswith(("Snapshot", "# ")) or "audit can check" in title or "gaps" in title:
                    continue
                digits = re.sub(r"`[^`]*`|\b(iOS|iPadOS|macOS|tvOS|visionOS|watchOS|WCAG|Snapshot)\s+[\d.-]+", " ", line)
                want = {f"{float(d):g}" for d in re.findall(r"(?<![\w.#-])\d+(?:\.\d+)?", thousands(re.sub(r"[x×](?=\d)", " ", digits)))}
                have = set().union(*(numbers(pages[p]) for p in (own & set(pages) or named or set(listed) & set(pages))), values)
                checked += len(want)
                bad += [f"{name}:{n}: {d} is not on {sorted(own & set(pages) or named or listed)}" for d in sorted(want - have)]
        for code in set(re.findall(r"`([^`\n]+)`", text)):
            if not re.search(r"[/<]|\.md$|\.json$|\.py", code) and re.split(r"[(:]", code)[0] not in all_text:
                bad.append(f"{name}: `{code}` is on no Apple page")
    print("\n".join(bad))
    print(("FAIL" if bad else "ok  "), f"references: {len(list(REFS.glob('*.md')))} files, {checked} numbers compared"
          + ("" if pages else " (no local snapshot: numbers, names and copied text NOT checked)"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
