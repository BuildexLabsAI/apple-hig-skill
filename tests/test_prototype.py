"""The prototype generator: a complete project, exact brand colors, a clear stop on bad input, clean Swift.

With Xcode the Swift files are type-checked against the simulator SDK. Building and running the app is not part of it.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "src" / "apple-hig" / "scripts"
BRAND = ROOT / "tests" / "fixtures" / "brand" / "brand.json"


def run(*cmd):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True)


def make(brand: Path, out: Path, *more):
    return run(sys.executable, SCRIPTS / "prototype.py", brand, "--out", out, *more)


def main() -> int:
    bad, note = [], ""

    def want(ok, what):
        if not ok:
            bad.append(what)

    with tempfile.TemporaryDirectory() as tmp:
        tmp, brand = Path(tmp), json.loads(BRAND.read_text())
        app = tmp / "app"
        first = make(BRAND, app)
        want(first.returncode == 0, f"the sample brand stops: {first.stdout}{first.stderr}")
        text = "".join(p.read_text() for p in app.rglob("*") if p.is_file())
        want("__NAME__" not in text and "__BUNDLE__" not in text, "a placeholder is left")
        for name, color in brand["colors"].items():
            sets = list(app.rglob(f"{name}.colorset/Contents.json"))
            got = json.loads(sets[0].read_text())["colors"] if sets else []
            hexes = {"#" + "".join(c["color"]["components"][k][2:] for k in ("red", "green", "blue")) for c in got}
            want(hexes == {v.upper() for v in color.values()}, f"{name}: {hexes} is not the brand's {color}")

        screen = next(app.rglob("NotesScreen.swift"))
        screen.write_text(screen.read_text() + "// mine\n")
        make(BRAND, app)
        want(screen.read_text().endswith("// mine\n"), "a second run overwrote a screen")
        make(BRAND, app, "--force")
        want(not screen.read_text().endswith("// mine\n"), "--force kept an old screen")

        (tmp / "pale.json").write_text(json.dumps({"name": "Pale", "colors": {"AccentColor": {"light": "#CCCCCC", "dark": "#333333"}}}))
        want(make(tmp / "pale.json", tmp / "pale").returncode == 1, "a pale accent color passed")
        (tmp / "wrong.json").write_text(json.dumps({"name": "X", "colors": {"Accent": {"light": "blue"}}}))
        wrong = make(tmp / "wrong.json", tmp / "wrong")
        want(wrong.returncode != 0 and "Traceback" not in wrong.stderr, f"a wrong color crashed or passed: {wrong.stderr[-300:]}")
        (tmp / "mine").mkdir()
        (tmp / "mine" / "notes.txt").write_text("keep")
        want(make(BRAND, tmp / "mine", "--force").returncode != 0 and len(list((tmp / "mine").iterdir())) == 1, "wrote into someone's folder")

        foreign = tmp / "foreign" / "Prototype"
        foreign.mkdir(parents=True)
        (foreign / "Brand.swift").write_text("enum Brand {}\n")
        want(make(BRAND, foreign.parent, "--force").returncode != 0 and len(list(foreign.parent.rglob("*"))) == 2, "wrote into another project")
        linked, other = tmp / "linked", tmp / "elsewhere"
        make(BRAND, linked)
        shutil.move(linked / "Prototype" / "Screens", other)
        (linked / "Prototype" / "Screens").symlink_to(other)
        (other / "NotesScreen.swift").write_text("keep")
        want(make(BRAND, linked, "--force").returncode != 0 and (other / "NotesScreen.swift").read_text() == "keep", "wrote through a link")
        (tmp / "door").symlink_to(app)
        want(make(BRAND, tmp / "door", "--force").returncode != 0, "wrote through a linked output folder")
        for change in ({"pairs": None}, {"pairs": [[["AccentColor"], "AccentColor", 3]]}, {"bundle": "com.ex\u00e4mple.app"}, {"bundle": "com.a_b.app"}):
            (tmp / "odd.json").write_text(json.dumps({**brand, **change}))
            odd = make(tmp / "odd.json", tmp / "odd")
            want(odd.returncode != 0 and "Traceback" not in odd.stderr and not (tmp / "odd").exists(), f"{change} crashed or passed")
        (tmp / "name.json").write_text(json.dumps({**brand, "name": "__BUNDLE__"}))
        make(tmp / "name.json", tmp / "name")
        want('"__BUNDLE__"' in (tmp / "name/Prototype.xcodeproj/project.pbxproj").read_text(), "the name was replaced by the bundle id")

        run(sys.executable, SCRIPTS / "audit_code.py", app, "--out", tmp / "audit", "--platform", "ios")
        found = json.loads((tmp / "audit" / "findings.json").read_text())["findings"]
        want(not found, f"the template has findings: {[f['rule'] for f in found]}")

        sdk = run("xcrun", "--sdk", "iphonesimulator", "--show-sdk-path") if shutil.which("xcrun") else None
        if sdk and sdk.returncode == 0:
            # -disable-sandbox: the compiler's own sandbox for macros cannot start inside another sandbox
            swift = run("xcrun", "swiftc", "-typecheck", "-swift-version", "6", "-disable-sandbox", "-warnings-as-errors",
                        "-module-cache-path", tmp / "modules",
                        "-sdk", sdk.stdout.strip(), "-target", "arm64-apple-ios26.0-simulator", *sorted(app.rglob("*.swift")))
            want(swift.returncode == 0, f"Swift: {swift.stderr[-600:]}")
        else:
            note = " (no Xcode: the Swift code was NOT type-checked)"
    print("\n".join([*bad, ("FAIL" if bad else "ok  ") + " prototype" + note]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
