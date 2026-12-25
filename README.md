# apple-hig-skill

An agent skill that designs and audits app interfaces with the rules of Apple's Human Interface Guidelines (HIG). The
brand keeps its own color, voice and content.

## Install

Clone the repository. Then link the skill folder into the skills folder of your coding agent:

```bash
git clone https://github.com/BuildexLabsAI/apple-hig-skill
ln -s "$PWD/apple-hig-skill/src/apple-hig" <skills folder of your agent>/apple-hig
```

If your agent has no skills folder, tell it to read `src/apple-hig/SKILL.md`.

## Usage

The skill starts when a request names the HIG, Apple design, Liquid Glass, SF Symbols or Dynamic Type. First, the skill
asks one question: audit something, or build something?

```
Design a habit tracker for iPhone and iPad in Apple's style. Brand color: #0A5BD3.
HIG audit for this screenshot.
Audit the SwiftUI code in this project against the HIG.
How large must a button be on Apple Watch?
```

You can also run the scripts without an agent, from the repository folder:

```bash
python3 src/apple-hig/scripts/hig_page.py --search "tab bar"
python3 src/apple-hig/scripts/audit_code.py path/to/app --out outputs/audit --platform ios
python3 src/apple-hig/scripts/audit_image.py screen.png boxes.json --out outputs/audit
python3 src/apple-hig/scripts/prototype.py brand.json --out outputs/prototype
```

To see the format of `boxes.json` or `brand.json`, run the script with `--help`.

## What it does

```mermaid
flowchart TD
    Q{Audit or build?} -- build --> I[Interview, one question at a time]
    I -- answers --> P[Screen plan: each choice names its HIG page]
    P -- plan --> D[Screen directions]
    D -- chosen direction and brand colors --> X[SwiftUI prototype]
    X -- code and screenshots --> A[Audit]
    Q -- audit --> A
    A -- Broken, Differs from the HIG, Not measured --> R[Report and numbered picture]
```

- **Answers.** The skill has 26 reference files on iOS, iPadOS, macOS, tvOS, visionOS and watchOS. In the digests of
  Apple's pages, each rule gives the page that it comes from.
- **Numbers.** A script takes the sizes, tracking values, system colors and limits from Apple's tables. If Apple gives
  no value, the skill says so.
- **Prototype.** A script makes an Xcode project with system components and the exact brand colors. It measures the
  contrast of the brand colors in light and dark mode, and in the high-contrast variants.
- **Audit.** The skill audits a picture, or SwiftUI, UIKit or Flutter code. It puts the findings into two lists:
  - **Broken:** faults for any brand, for example low contrast, small targets, or text that does not scale.
  - **Differs from the HIG:** choices that the owner can keep.

  A third part, **Not measured**, names each item that a script cannot judge.

## What it does not do

- It does not design for Android or for the web.
- It does not change an audited project until the user says yes.
- It does not write product copy. Text that is not from the project is a marked placeholder.
- It does not include the text of the HIG. It gives the rules in its own words and reads Apple's pages live.
- It does not replace a test on a real device. The code audit reads the code and does not run the app. The picture audit
  estimates contrast from pixels.
- For technologies such as Apple Pay, Siri and Wallet, it only names the page to read.

## Requirements

- Python 3.11 or later.
- Pillow, for the picture audit.
- Xcode with an iOS simulator, for the prototype.

## Run it locally

```bash
python3 -m pip install Pillow
python3 tests/run_all.py
```

The tests plant faults in sample code and pictures, and make sure that the audits find them. They also make a prototype
and type-check its Swift code. If Xcode is not installed, the test says that it did not check the Swift code.

The tests do not build or run the prototype.

## Deploy

Not deployed.

## Media and large files

None. `scripts/snapshot.py` writes a local copy of Apple's pages to `snapshot/`. Git ignores this folder, because the
text belongs to Apple.

## First-time setup

Once per clone, switch on the check that runs before every commit:

```bash
git config core.hooksPath .github/hooks
```

## Owner

@eskokoivula

## License

MIT. The HIG belongs to Apple. This project is not affiliated with Apple. Read `docs/third-party-notices.md`.
