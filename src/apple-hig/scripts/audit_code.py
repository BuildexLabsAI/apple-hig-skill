"""Scan SwiftUI, UIKit or Flutter code for what the HIG rules out, in two lists: "Broken" and "Differs from the HIG".

Usage: python3 audit_code.py <project-or-folder> --out <dir> [--platform ios|macos|tvos|visionos|watchos]

Comments and strings are blanked before matching (line numbers stay). A scan sees code, not pixels: pair it with
simulator screenshots and audit_image.py. Checks that need a person are listed under "Not measured".
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import hig  # noqa: E402

SKIP = re.compile(r"/(\.build|Pods|Carthage|DerivedData|build|\.dart_tool|node_modules|[^/]*Tests|tests?|integration_test|test_driver)/|_test\.dart$|\.(g|freezed|mocks)\.dart$|/l10n/")
NUM = r"(\d+(?:\.\d+)?)"


def blank(src: str, swift: bool) -> str:
    """Comments and string contents replaced by spaces; quotes and line breaks stay."""
    out, i, n = [], 0, len(src)
    hide = lambda s: re.sub(r"[^\n]", " ", s)
    while i < n:
        if src.startswith("//", i):
            j = src.find("\n", i)
            j = n if j < 0 else j
            out.append(hide(src[i:j]))
        elif src.startswith("/*", i):
            depth, j = 1, i + 2
            while j < n and depth:
                step = 1 if src.startswith("/*", j) else -1 if src.startswith("*/", j) else 0
                depth, j = depth + step, j + (2 if step else 1)
            out.append(hide(src[i:j]))
        elif swift and (raw := re.compile(r'(#+)("""|")').match(src, i)):  # #"raw"#: only the same end closes it
            end, start = raw[2] + raw[1], raw.end()
            j = src.find(end, start)
            while j >= 0 and src.endswith("\\" + raw[1], start, j):  # \#" is a quote inside the string
                j = src.find(end, j + 1)
            line = src.find("\n", i) if raw[2] == '"' else -1
            if closed := j >= 0 and not 0 <= line < j:
                inner, j = src[start:j], j + len(end)
            else:
                j = line if line >= 0 else n
                inner = src[start:j]
            out.append(hide(raw[1]) + raw[2] + ("s" + hide(inner[1:]) if inner.strip() and inner[0] != "\n" else hide(inner))
                       + (raw[2] + hide(raw[1]) if closed else ""))
        elif src[i] == '"' or (src[i] == "'" and not swift):
            quote = src[i]
            end = quote * 3 if src.startswith(quote * 3, i) else quote
            j = i + len(end)
            raw_dart = not swift and re.search(r"(?<!\w)r$", src[max(0, i - 2):i])  # r'\' : a backslash is only a backslash
            while j < n and not src.startswith(end, j):
                if src[j] == "\n" and len(end) == 1:
                    break
                j += 2 if src[j] == "\\" and not raw_dart else 1
            j = min(n, j + len(end)) if src.startswith(end, j) else min(j, n)
            body = src[i:j]
            # A string that holds text keeps one letter, so an empty label can be told from a real one.
            inner = body[len(end):-len(end)] if len(body) >= 2 * len(end) else ""
            out.append(end + ("s" + hide(inner[1:]) if inner.strip() and inner[0] != "\n" else hide(inner)) + (end if len(body) >= 2 * len(end) else ""))
        else:
            j = i + 1
            out.append(src[i])
        i = j
    return "".join(out)


def closing(code: str, start: int) -> int:
    """Index just after the bracket that closes the one at `start`."""
    depth = 0
    for j in range(start, len(code)):
        if code[j] in "([{":
            depth += 1
        elif code[j] in ")]}":
            depth -= 1
            if depth == 0:
                return j + 1
    return len(code)


def swift_view(code: str, start: int) -> tuple[str, str]:
    """(the view call with its closures, the modifier chain after it) for a view whose name ends at `start`."""
    j = start
    while True:
        gap = re.match(r"\s*(?:label\s*:\s*)?", code[j:]).end()
        if j + gap < len(code) and code[j + gap] in "({":
            j = closing(code, j + gap)
        else:
            break
    body_end = j
    while True:
        m = re.match(r"\s*\.\w+", code[j:])
        if not m:
            break
        j += m.end()
        while (g := re.match(r"\s*(?=[({])", code[j:])) and (code[j + g.end()] == "(" or "\n" not in g.group()):
            j = closing(code, j + g.end())
    return code[start:body_end], code[body_end:j]


def named(code: str) -> bool:
    """An accessibility label that is not an empty string."""
    return bool(re.search(r'\baccessibilityLabel\((?!\s*(?:Text\(\s*(?:verbatim:\s*)?)?"\s*")', code))


def scaled(code: str, at: int) -> bool:
    """Whether the UIKit font at `at` goes through UIFontMetrics: inside scaledFont(...), or by the name it is given."""
    if any(s.start() < at < closing(code, s.end() - 1) for s in re.finditer(r"\bscaledFont\(", code)):
        return True
    given = re.search(r"\b(?:let|var)\s+(\w+)[^=]*=[^=]*$", code[code.rfind("\n", 0, at) + 1:at])
    if not given:
        return False
    end, depth = at, 0
    while end < len(code) and depth >= 0:  # the name lives until its block closes
        depth += (code[end] == "{") - (code[end] == "}")
        end += 1
    return bool(re.search(rf"\bscaledFont\(\s*for:\s*{given[1]}\b", code[at:end]))


class Scan:
    def __init__(self, lim):
        self.lim, self.hits, self.files, self.loops = lim, {}, 0, []
        self.folded = False  # Flutter: some file turns iPhone's reduceMotion into disableAnimations for the whole app

    def add(self, rule, rel, code, pos, detail=""):
        self.hits.setdefault(rule, []).append((f"{rel}:{code.count(chr(10), 0, pos) + 1}", detail))

    def each(self, rule, pattern, rel, code):
        for m in re.finditer(pattern, code):
            self.add(rule, rel, code, m.start(), m.group(1) if m.lastindex else "")

    def sizes(self, pattern, rel, code):
        for m in re.finditer(pattern, code):
            if float(m.group(1)) < self.lim["text"]["minimum"]:
                self.add("text-minimum", rel, code, m.start(), f"{m.group(1)} pt")

    def frame(self, rel, code, pos, sides):
        if not sides:
            return
        side, low, good = min(sides), self.lim["control"]["minimum"], self.lim["control"]["default"]
        if side < low:
            self.add("target-minimum", rel, code, pos, f"{side:g} pt")
        elif side < good:
            self.add("target-default", rel, code, pos, f"{side:g} pt")

    def motion(self, pattern, setting, rel, code):
        """A loop in a file that never reads the setting is a fault; in one that does, a person checks each loop."""
        if not re.search(setting, code):
            self.each("motion-ignored", pattern, rel, code)
        else:
            self.loops += [f"{rel}:{code.count(chr(10), 0, m.start()) + 1}" for m in re.finditer(pattern, code)]

    def swift(self, rel, code):
        self.sizes(r"\.system\(\s*size:\s*" + NUM, rel, code)
        self.sizes(r"\bsystemFont\(\s*ofSize:\s*" + NUM, rel, code)
        self.sizes(r"\.custom\([^)]*?(?:size|fixedSize):\s*" + NUM, rel, code)
        if self.lim["platform"] != "macOS":  # macOS has no Dynamic Type
            self.each("fixed-type", r"\.system\(\s*size:\s*(\d[\d.]*)", rel, code)
            self.each("fixed-type", r"\.custom\([^)]*?fixedSize:\s*(\d[\d.]*)", rel, code)
            for m in re.finditer(r"\bsystemFont\(\s*ofSize:\s*(\d[\d.]*)", code):
                if not scaled(code, m.start()):
                    self.add("fixed-type", rel, code, m.start(), m.group(1))
        self.each("light-weight", r"\b(?:[wW]eight\(\s*|weight:\s*)\.(ultraLight|thin|light)\b", rel, code)
        self.each("device-layout", r"\b(userInterfaceIdiom|UIScreen\.main\.bounds|UIDevice\.current\.orientation)\b", rel, code)
        self.each("left-right", r"\b(leftAnchor|rightAnchor)\b", rel, code)
        self.each("left-right", r"\btextAlignment\s*=\s*\.(left|right)\b", rel, code)
        self.each("literal-color", r"\b(?:Color|UIColor|NSColor)\(\s*(?:\.\w+,\s*)?(red|hex|white|hue)\s*:", rel, code)
        self.each("forced-appearance", r"\.preferredColorScheme\(\s*\.(light|dark)", rel, code)
        self.each("forced-appearance", r"\boverrideUserInterfaceStyle\s*=\s*\.(light|dark)", rel, code)
        self.each("bar-background", r"\.toolbarBackground\(\s*(?!\.hidden|\.automatic|Visibility)([\w.]+)", rel, code)
        self.motion(r"\.(repeatForever)\b", r"accessibilityReduceMotion|isReduceMotionEnabled", rel, code)
        for m in re.finditer(r"\bButton(?=\s*[({])", code):
            view, chain = swift_view(code, m.end())
            if "Image(" in view and not re.search(r'\b(Text|Label)\((?!\s*(?:verbatim:\s*)?"\s*")', view) and not re.match(r'\s*\(\s*(?:"s|\w+\s*[,)])', view) \
                    and not named(view + chain) and "accessibilityHidden(true" not in chain:
                self.add("no-label", rel, code, m.start())
            if "contentShape" in view + chain or re.search(r"\.padding\b", view + chain):
                continue  # the hit region may be larger than the frame: measure it on a screenshot
            for f in re.finditer(r"\.frame\(([^)]*)\)", view + chain):
                self.frame(rel, code, m.start(), [float(v) for v in re.findall(r"\b(?:width|height):\s*" + NUM, f.group(1))])

    def dart(self, rel, code):
        self.sizes(r"\bfontSize:\s*" + NUM, rel, code)
        self.each("fixed-type", r"\b(TextScaler\.noScaling|textScaleFactor:\s*1(?:\.0)?\b|TextScaler\.linear\(\s*1(?:\.0)?\s*\))", rel, code)
        self.each("light-weight", r"\bFontWeight\.(w100|w200|w300)\b", rel, code)
        self.each("device-layout", r"\b(MediaQuery\.orientationOf|OrientationBuilder|\.orientation\s*==)", rel, code)
        self.each("orientation-lock", r"\b(setPreferredOrientations)\s*\((?!\s*DeviceOrientation\.values|\s*\[\s*\])", rel, code)
        self.each("left-right", r"\b(EdgeInsets\.(?:only|fromLTRB)|Alignment\.(?:center|top|bottom)(?:Left|Right)|TextAlign\.(?:left|right))\b", rel, code)
        if not re.search(r"(theme|token|color|palette)", rel.rsplit("/", 1)[-1], re.I):
            self.each("literal-color", r"\b(Color\(\s*0x|Color\.fromARGB|Colors\.(?!transparent\b)\w+)", rel, code)
        self.each("forced-appearance", r"\bthemeMode:\s*ThemeMode\.(light|dark)\b", rel, code)
        self.each("not-native", r"\b(Switch|Slider|Checkbox|Radio|CircularProgressIndicator|AlertDialog)\(", rel, code)
        self.each("target-shrunk", r"\b(MaterialTapTargetSize\.shrinkWrap|VisualDensity\.compact)\b", rel, code)
        # A name with a capital before .repeat( is a class, not an animation controller.
        self.motion(r"(?:(?<!\w)_?[a-z]\w*[!?]?|[)\].])\s*\.(repeat)\(", "reduceMotion|disableAnimations" if self.folded else "reduceMotion", rel, code)
        labels = [(m.end(), closing(code, m.end() - 1)) for m in re.finditer(r"\b(?:Semantics|Tooltip)\(", code)]
        real = r"""\s*:(?!\s*(["'])\s*\1\s*[,)])"""  # a text that is not an empty string
        labels = [(a, b) for a, b in labels if re.search(r"\b(?:label|message)" + real, code[a:b])]
        for m in re.finditer(r"\bIconButton(?:\.\w+)?\(", code):
            args = code[m.end():closing(code, m.end() - 1)]
            if not re.search(r"\b(?:tooltip|semanticLabel)" + real, args) and not any(a <= m.start() < b for a, b in labels):
                self.add("no-label", rel, code, m.start())

        merged = [(m.end(), closing(code, m.end() - 1)) for m in re.finditer(r"\bMergeSemantics\(", code)]
        for m in re.finditer(r"\b(?:Cupertino|Range)?Slider(?:\.adaptive)?\((?!\s*\{)", code):
            args = code[m.end():closing(code, m.end() - 1)]
            if not re.search(r"\blabels?" + real, args) and not any(a <= m.start() < b for a, b in labels + merged):
                self.add("slider-name", rel, code, m.start())
        for m in re.finditer(r"\bFittedBox\(", code):
            args = code[m.end():closing(code, m.end() - 1)]
            if re.search(r"\b(?:Text|RichText|Text\.rich)\(", args) and "BoxFit.none" not in args:
                self.add("text-shrunk", rel, code, m.start())

    def plist(self, rel, text):
        for key in re.finditer(r"<key>UISupportedInterfaceOrientations(~ipad)?</key>\s*<array>(.*?)</array>", text, re.S):
            if not ("Portrait" in key.group(2) and "Landscape" in key.group(2)):
                self.add("orientation-lock", rel, text, key.start(), "Info.plist")
        for key in re.finditer(r"<key>UIUserInterfaceStyle</key>\s*<string>(Light|Dark)</string>", text):
            self.add("forced-appearance", rel, text, key.start(), key.group(1))


def rules(lim) -> dict:
    """rule: (list, severity, what, why, fix, page)"""
    low, good, small = lim["control"]["minimum"], lim["control"]["default"], lim["text"]["minimum"]
    return {
        "text-minimum": ("broken", "major", f"Text below {small} pt", f"{lim['platform']} text is at least {small} pt.", "Use a system text style.", "accessibility"),
        "fixed-type": ("broken", "major", "Text that ignores Dynamic Type", "People set their text size system-wide; a fixed size does not follow it.",
                       "Use a text style (.body, .headline), or a custom font scaled relative to one; in Flutter keep the system text scaler.", "typography"),
        "target-minimum": ("broken", "major", f"Control framed below {low} pt", f"{lim['platform']} controls are at least {low}x{low} pt.",
                           f"Give it a {good}x{good} pt hit region.", "accessibility"),
        "target-default": ("differs", "minor", f"Control framed below the default {good} pt", f"{lim['platform']}'s default control size is {good}x{good} pt.",
                           f"Give it a {good}x{good} pt hit region.", "accessibility"),
        "target-shrunk": ("broken", "minor", "Tap targets shrunk", f"shrinkWrap and compact density take away the space that brings a control to {good} pt.",
                          "Keep the padded tap target.", "accessibility"),
        "no-label": ("broken", "major", "Icon-only button without a label", "VoiceOver has no name to read for it.",
                     "Add accessibilityLabel, or use Label with an icon-only style; in Flutter add a tooltip or Semantics label.", "voiceover"),
        "slider-name": ("broken", "major", "Slider without a name", "VoiceOver reads a percentage and does not say of what.",
                        "Wrap it in MergeSemantics with Semantics(label:), and give the value in words with semanticFormatterCallback.", "voiceover"),
        "text-shrunk": ("differs", "minor", "Text shrunk to fit its box", "FittedBox takes back the size a person chose when the text gets longer than the box.",
                        "Let the text wrap or the box grow, and look at the screen at the largest text size.", "typography"),
        "motion-ignored": ("broken", "major", "Endless animation that ignores Reduce Motion", "With Reduce Motion on, automatic and repeating motion must be reduced.",
                           "Read accessibilityReduceMotion; in Flutter read accessibilityFeatures.reduceMotion (iPhone never sets disableAnimations), and stop the loop.", "accessibility"),
        "device-layout": ("broken", "minor", "Layout decided by device or orientation", "Neither says how much space the app has; size classes do.",
                          "Decide by horizontal and vertical size class, or by the space the view gets.", "layout"),
        "orientation-lock": ("differs", "minor", "Orientation locked", "Even a locked app must resize well across windows and devices.",
                             "Support both orientations, or test the locked layout at every window size.", "layout"),
        "left-right": ("differs", "minor", "Left and right instead of leading and trailing", "The layout does not mirror in right-to-left languages.",
                       "Use leading and trailing (EdgeInsetsDirectional and AlignmentDirectional in Flutter).", "right-to-left"),
        "literal-color": ("differs", "minor", "Hard-coded colors", "They do not adapt to dark mode or Increase Contrast.",
                          "Use system colors, or a color set with light, dark and high-contrast variants.", "dark-mode"),
        "forced-appearance": ("differs", "minor", "Light or dark appearance forced", "People choose the appearance once for the whole system.",
                              "Follow the system setting.", "dark-mode"),
        "light-weight": ("differs", "minor", "Light, thin or ultralight text", "Thin strokes are hard to read, small text most of all.", "Use regular, medium, semibold or bold.", "typography"),
        "bar-background": ("differs", "minor", "Custom toolbar background", "It gets in the way of the bar's own material and scroll edge effect.",
                           "Remove it and let the content layer color the bar.", "toolbars"),
        "not-native": ("differs", "minor", "Material control where iOS has its own", "Standard components look and behave as people on the platform expect.",
                       "Use the .adaptive constructor or the Cupertino widget.", "design-principles"),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--platform", default="ios", choices=sorted(hig.PLATFORMS))
    args = ap.parse_args()
    if not args.project.exists():
        raise SystemExit(f"not found: {args.project}")
    root = args.project if args.project.is_dir() else args.project.parent
    paths = sorted(root.rglob("*")) if args.project.is_dir() else [args.project]
    lim = hig.limits(args.platform)
    scan, kinds = Scan(lim), set()
    paths = [p for p in paths if p.is_file() and not SKIP.search("/" + p.relative_to(root).as_posix())]
    for path in (p for p in paths if p.suffix == ".dart"):
        code = blank(path.read_text(errors="replace"), False)
        scan.folded |= bool(re.search(r"\breduceMotion\b", code) and re.search(r"\bcopyWith\([^;]*\bdisableAnimations:", code))
    for path in paths:
        rel = path.relative_to(root).as_posix()
        if path.suffix in (".swift", ".dart"):
            code = blank(path.read_text(errors="replace"), path.suffix == ".swift")
            (scan.swift if path.suffix == ".swift" else scan.dart)(rel, code)
            scan.files += 1
            kinds.add(path.suffix)
        elif path.name == "Info.plist":
            scan.plist(rel, path.read_text(errors="replace"))
    if not scan.files:
        raise SystemExit(f"no Swift or Dart files under {args.project}")
    found = []
    for rule, (lst, severity, what, why, fix, page) in rules(lim).items():
        hits = scan.hits.get(rule, [])
        if hits:
            shown = ", ".join(w + (f" ({d})" if d else "") for w, d in hits[:5]) + (f" and {len(hits) - 5} more" if len(hits) > 5 else "")
            found.append(hig.finding(rule, lst, severity, f"{what} ({len(hits)})", shown, why, fix, page, places=[w for w, _ in hits]))
    missing = ["Contrast, real hit regions and clipped text: take simulator screenshots and run audit_image.py.",
               "Hierarchy, grouping, wording and the choice of component: read the screens against the reference files.",
               "Buttons with padding or a contentShape: their hit region cannot be read from the code.",
               "Test folders are left out: nobody sees them."]
    if scan.loops:
        missing.append("Repeating animations in files that read Reduce Motion: check that each one obeys it: "
                       + ", ".join(scan.loops[:5]) + (f" and {len(scan.loops) - 5} more" if len(scan.loops) > 5 else ""))
    if ".dart" in kinds:
        missing.append("Sizes and colors a Flutter theme sets elsewhere: check the theme file by hand.")
    hig.write(args.out, f"HIG audit of code: {args.project.name}", f"{lim['platform']} · {scan.files} files", hig.number(found), missing,
              {"platform": args.platform, "files": scan.files})
    return 0


if __name__ == "__main__":
    sys.exit(main())
