"""Build the example prototype, run it on an iPhone and an iPad simulator, and take the screenshots to look at.

    python3 scripts/check_prototype.py

Needs Pillow, and Xcode with an iOS 26 or later simulator of both kinds. Each tab is opened in light, in dark, and at the largest
text size. Pictures go to outputs/prototype-shots/. Exit code 1 when the app does not build, does not start, stops, or
shows only the home screen or the same screen on two tabs.
Appearance and text size go back to what they were. The simulators stay on, with the app open.
"""
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
APP_DIR = ROOT / "outputs" / "prototype-test"
SHOTS = ROOT / "outputs" / "prototype-shots"
BUNDLE = "com.example.notes"
TABS = ("notes", "saved", "search")
LARGEST = "accessibility-extra-extra-extra-large"
STATES = (("light", None), ("dark", None), ("light", LARGEST))  # None: the text size the simulator already has
OLDEST = 26


def run(*cmd, timeout=600):
    try:
        got = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"no answer in {timeout} s: {' '.join(str(c) for c in cmd[:4])}") from None
    if got.returncode:
        raise RuntimeError((got.stderr or got.stdout).strip()[-600:])
    return got.stdout.strip()


def simctl(*args):
    return run("xcrun", "simctl", *args, timeout=240)


def pick(kind: str) -> dict:
    """A simulator of this kind that can run the app: one that is already on, else one with the newest system."""
    found = []
    for runtime, devices in json.loads(simctl("list", "devices", "available", "--json"))["devices"].items():
        version = re.search(r"\.iOS-(\d+)-(\d+)", runtime)
        if version and int(version[1]) >= OLDEST:
            for d in devices:
                if d["name"].startswith(kind):
                    found.append((d["state"] == "Booted", int(version[1]), int(version[2]), d["name"], d))
    if not found:
        raise RuntimeError(f"no {kind} simulator with iOS {OLDEST} or later is installed")
    return max(found, key=lambda f: f[:4])[-1]


def differ(a: Image.Image, b: Image.Image) -> bool:
    """Whether two screens show different things: more than a ticking clock or a blinking cursor."""
    a, b = (p.convert("L").resize((60, 120)) for p in (a, b))
    return sum(ImageChops.difference(a, b).histogram()[12:]) > 60 * 120 * 0.02


def photograph(udid: str, path: Path, home=None, wait=60) -> Image.Image:
    """Save the screen once it has drawn itself: not one flat color, the same twice in a row, and not the home screen."""
    last, end = None, time.monotonic() + wait
    while time.monotonic() < end:
        time.sleep(1)
        simctl("io", udid, "screenshot", path)
        with Image.open(path) as shot:
            # without the status bar, the home indicator and the display's edge
            box = (shot.width // 20, shot.height // 12, shot.width * 19 // 20, shot.height * 19 // 20)
            view = shot.convert("RGB").crop(box)
        flat = all(low == high for low, high in view.getextrema())
        if not flat and last == view.tobytes() and (home is None or differ(view, home)):
            return view
        last = view.tobytes()
    raise RuntimeError(f"the screen stayed empty, kept changing or showed only the home screen for {wait} s: {path.name}")


def shoot(kind: str, app: Path) -> str:
    device = pick(kind)
    udid = device["udid"]
    simctl("bootstatus", udid, "-b")
    simctl("install", udid, app)
    look, size = simctl("ui", udid, "appearance"), simctl("ui", udid, "content_size")
    try:
        for appearance, text in STATES:
            simctl("ui", udid, "appearance", appearance)
            simctl("ui", udid, "content_size", text or size)
            # Closing the app in front leads to the home screen, whatever was open before.
            simctl("launch", udid, BUNDLE)
            simctl("terminate", udid, BUNDLE)
            home, seen = photograph(udid, SHOTS / f"{kind.lower()}-home.png"), {}
            for tab in TABS:
                started = simctl("launch", "--terminate-running-process", udid, BUNDLE, "-screen", tab)
                name = f"{kind.lower()}-{tab}-{appearance}{'-largest' if text else ''}.png"
                seen[tab] = photograph(udid, SHOTS / name, home)
                try:
                    os.kill(int(started.rsplit(":", 1)[1]), 0)
                except ProcessLookupError:
                    raise RuntimeError(f"the app stopped by itself: {name}") from None
                for other in seen:
                    if other != tab and not differ(seen[tab], seen[other]):
                        raise RuntimeError(f"{tab} and {other} look the same: {name}")
    finally:
        first = sys.exc_info()[1]
        left = [str(first)] if first else []
        for setting, value in (("appearance", look), ("content_size", size)):
            try:
                simctl("ui", udid, setting, value)
            except RuntimeError as e:
                left.append(f"{setting} was not put back to {value}: {e}")
        if len(left) > bool(first):
            raise RuntimeError("; ".join(left))
    return f"{device['name']} {udid}"


def main() -> int:
    SHOTS.mkdir(parents=True, exist_ok=True)
    try:
        run(sys.executable, ROOT / "src/apple-hig/scripts/prototype.py", ROOT / "tests/fixtures/brand/brand.json",
            "--out", APP_DIR, "--force")
        print("Building, about a minute the first time ...", flush=True)
        run("xcodebuild", "-quiet", "-project", APP_DIR / "Prototype.xcodeproj", "-scheme", "Prototype",
            "-destination", "generic/platform=iOS Simulator", "-derivedDataPath", APP_DIR / "build", "build")
    except RuntimeError as e:
        print(f"FAIL  the prototype did not build\n{e}")
        return 1
    print("OK    built. Opening it on both simulators ...", flush=True)
    app = APP_DIR / "build/Build/Products/Debug-iphonesimulator/Prototype.app"
    failed = 0
    with ThreadPoolExecutor() as pool:
        jobs = {kind: pool.submit(shoot, kind, app) for kind in ("iPhone", "iPad")}
        for kind, job in jobs.items():
            try:
                print(f"OK    {kind}: {job.result()}")
            except (RuntimeError, ValueError) as e:
                failed = 1
                print(f"FAIL  {kind}: {e}")
    print(f"Pictures: {SHOTS}")
    return failed


if __name__ == "__main__":
    sys.exit(main())
