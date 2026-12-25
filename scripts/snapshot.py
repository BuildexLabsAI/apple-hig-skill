"""Fetch every HIG page for a refresh: raw data files and readable text, side by side. Never commit the result:
the text is Apple's.

Usage: python3 scripts/snapshot.py snapshot/<date>     writes snapshot/<date>/*.json and snapshot/<date>-text/*.md
Then:  python3 scripts/extract_values.py snapshot/<date>-text src/apple-hig/data/hig-values.json --date <date>
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src" / "apple-hig" / "scripts"))
import hig_page  # noqa: E402

raw = Path(sys.argv[1])
text = raw.with_name(raw.name + "-text")
raw.mkdir(parents=True, exist_ok=True)
text.mkdir(exist_ok=True)
queue, seen, failed = [""], set(), []
while queue:
    page = queue.pop(0)
    if page in seen:
        continue
    seen.add(page)
    file = raw / f"{(page or 'root').replace('/', '__')}.json"
    if not file.exists():
        try:
            file.write_bytes(hig_page.fetch(page))
        except LookupError as e:
            failed.append(str(e))
            continue
        time.sleep(0.3)
    data = json.loads(file.read_text())
    (text / f"{file.stem}.md").write_text(hig_page.render(data))
    queue += [p for p in hig_page.links(data) if p not in seen]
print(f"{len(seen) - len(failed)} pages, {len(failed)} failed")
print("\n".join(failed))
unknown = [f.name for f in text.glob("*.md") if "<BLOCK " in f.read_text()]
if unknown:
    print("new kinds of content, teach hig_page.py to render them:", ", ".join(unknown))
sys.exit(1 if failed or unknown else 0)
