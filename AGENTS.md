# apple-hig-skill

An agent skill that designs and audits app interfaces by Apple's Human Interface Guidelines, brand first.

## Commands

- Install: `python3 -m pip install Pillow` (for the picture audit and `check_prototype.py`)
- Run: `python3 src/apple-hig/scripts/audit_code.py <project> --out outputs/audit`
- Test: `python3 tests/run_all.py`
- One test: `python3 tests/test_audit_code.py`
- Prototype on simulators, with screenshots: `python3 scripts/check_prototype.py` (needs Xcode, outside any sandbox)
- Sanity check: `python3 tests/test_audit_code.py` (seconds, needs no Xcode and no Pillow)

## Project conventions

- The skill is `src/apple-hig/`. It must work alone when only that folder is copied or linked. The top-level `scripts/`
  and `tests/` are for maintaining it.
- **Numbers come by script.** `scripts/extract_values.py` writes `src/apple-hig/data/hig-values.json`. Never edit that
  file by hand and never add a number from memory.
- **Reference files:** at most 150 lines, in our own words, with the page name in brackets after each rule. Keep Apple's
  soft wording soft ("in general", "consider"). A page digest names its snapshot date and its pages at the top.
- **Apple's text never goes into git.** `snapshot/` is ignored on purpose. Run `tests/test_references.py` with a
  snapshot in place before a change to a reference file ships: it compares numbers and names with the pages and finds
  copied text. It does not check meaning: read each changed rule against Apple's page yourself.
- A new audit rule gets a planted fault in `tests/fixtures/*-faults` and a correct twin in `*-clean`.
- The repository's text names no agent tool: write "agent skill" or "coding agent".

## Refresh from Apple's pages

1. `python3 scripts/snapshot.py snapshot/<date>`
2. `python3 scripts/extract_values.py snapshot/<date>-text src/apple-hig/data/hig-values.json --date <date>`
3. Compare the new text with the old one: `diff -rq snapshot/<old>-text snapshot/<date>-text`
4. Update the reference files whose pages changed, and the date in all of them. Then run the tests.

## Traps

- The Swift check needs Xcode with an iOS simulator SDK. It type-checks the prototype. `scripts/check_prototype.py`
  builds and runs it.
- Apple's website hides tabs and platform sections until a click. Read pages with `hig_page.py`, not from the website.

<!-- buildexlabs-standard:start (copy of src/agents-block.md in BuildexLabsAI/.github; edit it there, not here) -->
## BuildexLabsAI repository standard

Every repository in the BuildexLabsAI organization follows these rules. The full version, with
the reasons, is CONTRIBUTING.md in the BuildexLabsAI/.github repository.

- **Layout.** The top level holds README.md, AGENTS.md, CLAUDE.md, DECISIONS.md, .gitignore,
  src/, tests/, docs/, scripts/, tool config files, and folders a tool requires at the root
  (such as public/ or supabase/). All code lives in src/. Inside src/ the framework's own
  convention wins: src/app/ for Next.js, src/<package>/ for Python.
- **Names.** Lowercase kebab-case (`athlete-model.md`) for the repository, the top level and
  everything in docs/. Everywhere: no spaces, no non-ASCII characters, and no two names that
  differ only by letter case. Inside src/, tests/ and scripts/, follow the language's own
  convention (`snake_case.py`, `Button.tsx`).
- **Never commit** secrets (.env files, keys, tokens). Media, documents and large files may go
  into git; GitHub itself refuses any file over 100 MiB. Small assets the app ships (icons,
  fonts, wasm) belong in src/ or public/.
- **Exceptions** go in `.github/standard-exceptions`, one path per line with its reason:
  `prisma  # Prisma reads its schema from a folder at the root`.
- **Branches.** Never commit to main directly. Name branches `feat/…`, `fix/…`, `docs/…`,
  `chore/…`, `refactor/…` or `test/…`. Agent tools' own prefixes (`claude/…`, `codex/…`) are
  accepted.
- **Commits and pull request titles** follow Conventional Commits:
  `feat(api): add athlete height endpoint`. Pull requests are squash-merged, so the title
  becomes the commit on main.
- **Decisions** that the code and git log cannot show go in DECISIONS.md, one dated line each.
- **README.md** is written with the readme-generator skill: its sections for the project type,
  plus the template's Run it locally, Deploy, Media and large files, First-time setup and Owner.
  Then the simple-english skill makes one Simplified Technical English (STE) pass over all prose,
  in its default mode. Run every command before it goes in and keep only the ones that work.
  Codex reviews it at high reasoning effort before it reaches main.
- **Check before you push:** `bash .github/scripts/check-standard.sh`. CI runs the same check
  on every pull request.
<!-- buildexlabs-standard:end -->
