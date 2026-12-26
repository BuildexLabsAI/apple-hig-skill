---
name: verify
description: Checks for this repository, by kind of change. Use before a pull request, a merge or showing the result.
---

# Verify

Run every command from the repository folder. Pass = exit code 0, unless the row says something else.

| Change | Run | Pass |
|---|---|---|
| Any change, fast part | `python3 tests/run_all.py` | "All checks passed." and no "NOT type-checked" note |
| A reference file | `python3 tests/test_references.py` with `snapshot/` in place | "numbers compared" is not 0 |
| An audit rule | a planted fault and a clean twin in `tests/fixtures/`, then `python3 tests/test_audit_code.py` | all planted found, clean twins 0 |
| `hig_page.py` | `python3 src/apple-hig/scripts/hig_page.py layout --refresh` | text from Apple's site |
| The prototype or its template | build and run it as `src/apple-hig/references/prototype.md` says, on an iPhone and an iPad | it starts; every tab, the sheet and search work; light, dark and the largest text cut nothing |
| Files or names | `bash .github/scripts/check-standard.sh` | OK, 0 errors |

What the owner sees: the simulator screenshots and the numbered audit picture. Look at both before showing them.

Log one line per run in `outputs/verify-log.md`: date, commit, what ran, result. When a check fails, fix the cause and run
that check again. After three failed rounds, stop and report.
