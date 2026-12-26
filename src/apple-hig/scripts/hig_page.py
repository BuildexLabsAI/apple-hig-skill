"""Read a page of Apple's Human Interface Guidelines as plain text, straight from Apple's own data files.

The website hides tab contents and platform sections until they are clicked; the data files hold all of it.

Usage:
  python3 hig_page.py <page> [<page> ...]     print pages, e.g. "wallet" or "sheets" (the last part of the page's address)
  python3 hig_page.py --search <words>        pages whose title or summary has the words
Options: --refresh fetches again instead of using the local copy (kept 7 days in ~/.cache/apple-hig).

In the text, `Title {page}` is a link to another page and `[IMG: ...]` is a picture's description.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

DATA = "https://developer.apple.com/tutorials/data"
ROOT = "/design/human-interface-guidelines"
CACHE = Path.home() / ".cache" / "apple-hig"
KEEP_DAYS = 7


def fetch(page: str) -> bytes:
    """The raw data file of one page; '' is the front page."""
    if not re.fullmatch(r"[a-z0-9-]*", page):
        raise LookupError(f"{page}: a page is the last part of its address, such as tab-bars")
    url = DATA + ROOT + (f"/{page}" if page else "") + ".json"
    # curl uses the system's certificates; Python builds from python.org often have none.
    got = subprocess.run(["curl", "-sS", "-m", "30", "-w", "\n%{http_code}", url], capture_output=True)
    body, _, code = got.stdout.rpartition(b"\n")
    if got.returncode or code != b"200":
        raise LookupError(f"{page or 'front page'}: {got.stderr.decode().strip() or 'HTTP ' + code.decode()}")
    json.loads(body)
    return body


def load(page: str, refresh=False) -> dict:
    file = CACHE / f"{page or 'root'}.json"
    if refresh or not file.exists() or time.time() - file.stat().st_mtime > KEEP_DAYS * 86400:
        try:
            body = fetch(page)
        except LookupError:
            if refresh or not file.exists():
                raise
            print(f"(offline: {page} from the copy of {time.strftime('%Y-%m-%d', time.localtime(file.stat().st_mtime))})", file=sys.stderr)
        else:
            try:
                CACHE.mkdir(parents=True, exist_ok=True)
                part = file.with_suffix(f".{os.getpid()}")
                part.write_bytes(body)
                part.replace(file)  # never a half-written copy
            except OSError:  # a sandbox may refuse the folder: work without the copy
                pass
            return json.loads(body)
    return json.loads(file.read_text())


def inline(items, refs) -> str:
    out = ""
    for i in items or []:
        kind, ref = i.get("type"), refs.get(i.get("identifier"), {})
        if kind == "text":
            out += i.get("text", "")
        elif kind == "codeVoice":
            out += f"`{i.get('code', '')}`"
        elif kind == "strong":
            out += f"**{inline(i.get('inlineContent'), refs)}**"
        elif kind == "reference":
            url = ref.get("url", "")
            out += (ref.get("title") or "?") + (f" {{{url.split('/')[-1]}}}" if url.startswith(ROOT) else "")
        elif kind == "image":
            out += f"[IMG: {ref.get('alt') or ''}]"
        elif "inlineContent" in i:
            out += inline(i["inlineContent"], refs)
        else:
            out += f"<{kind}>"  # a new kind of content: visible, never dropped
    return out


def blocks(items, refs, depth=0) -> list[str]:
    out = []
    for b in items or []:
        kind = b.get("type")
        inner = lambda x: " ".join(blocks(x, refs, depth + 1)).strip()
        if kind == "heading":
            out.append(f"\n{'#' * b.get('level', 2)} {b.get('text', '')}")
        elif kind in ("paragraph", "small"):
            out.append(inline(b.get("inlineContent"), refs))
        elif kind in ("unorderedList", "orderedList"):
            out += ["  " * depth + "- " + inner(i.get("content")) for i in b.get("items", [])]
        elif kind == "table":
            out += ["| " + " | ".join(inner(c) for c in row) + " |" for row in b.get("rows", [])]
        elif kind == "tabNavigator":
            for tab in b.get("tabs", []):
                out += [f"\n[TAB: {tab.get('title', '')}]", *blocks(tab.get("content"), refs, depth)]
        elif kind == "aside":
            out.append(f"> {b.get('name') or b.get('style', '')}: {inner(b.get('content'))}")
        elif kind == "row":
            for column in b.get("columns", []):
                out += blocks(column.get("content"), refs, depth)
        elif kind == "links":
            out += [f"- LINK {refs.get(i, {}).get('title') or ''} {refs.get(i, {}).get('url', '')}" for i in b.get("items", [])]
        elif kind == "video":
            out.append(f"[VIDEO: {refs.get(b.get('identifier'), {}).get('alt') or ''}]")
        elif kind == "codeListing":
            out.append("```\n" + "\n".join(b.get("code", [])) + "\n```")
        elif kind == "termList":
            out += [f"- {inline(i.get('term', {}).get('inlineContent'), refs)}: {inner(i.get('definition', {}).get('content'))}"
                    for i in b.get("items", [])]
        elif kind != "thematicBreak":
            out.append(f"<BLOCK {kind}>")
    return out


def render(data: dict) -> str:
    refs = data.get("references", {})
    out = ["# " + data.get("metadata", {}).get("title", ""), inline(data.get("abstract"), refs)]
    for section in data.get("primaryContentSections", []):
        if section.get("kind") == "content":
            out += blocks(section.get("content"), refs)
    for section in data.get("topicSections", []):
        out.append(f"\n## TOPICS: {section.get('title')}")
        out += [f"- {refs.get(i, {}).get('title', '?')} {refs.get(i, {}).get('url', '')}" for i in section.get("identifiers", [])]
    return "\n".join(out)


def links(data: dict) -> dict[str, tuple[str, str]]:
    """page: (title, summary) of every HIG page this one names."""
    out = {}
    for ref in data.get("references", {}).values():
        url = ref.get("url", "").split("#")[0]
        if ref.get("type") == "topic" and url.startswith(ROOT + "/"):
            out[url[len(ROOT) + 1:]] = (ref.get("title", ""), inline(ref.get("abstract"), {}))
    return out


def search(words: str, refresh: bool):
    found, sections = {}, links(load("", refresh))
    for section in list(sections):
        found.update(links(load(section, refresh)))
    for group in [p for p in found if p not in sections]:  # groups such as "menus-and-actions" list more pages
        if group in GROUPS:
            found.update(links(load(group, refresh)))
    want = words.lower().split()
    for page, (title, text) in sorted(found.items()):
        if all(w in f"{page} {title} {text}".lower() for w in want):
            print(f"{page}: {text or title}")


GROUPS = {"content", "layout-and-organization", "menus-and-actions", "navigation-and-search", "presentation",
          "selection-and-input", "status", "system-experiences"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pages", nargs="*")
    ap.add_argument("--search")
    ap.add_argument("--refresh", action="store_true")
    args = ap.parse_args()
    if not args.pages and not args.search:
        ap.error("give a page or --search")
    try:
        if args.search:
            search(args.search, args.refresh)
        for page in args.pages:
            name = page.split("#")[0].rstrip("/").split("/")[-1]
            if not re.fullmatch(r"[a-z0-9-]+", name):
                raise LookupError(f"not a page name: {page}")
            print(render(load(name, args.refresh)))
    except LookupError as e:
        print(f"could not read {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
