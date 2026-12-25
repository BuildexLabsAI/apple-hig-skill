---
name: apple-hig
description: Design and audit app interfaces by Apple's Human Interface Guidelines (HIG), brand first. Runs a design path from a short interview to a screen plan, whole-screen directions and a clickable SwiftUI prototype for iPhone and iPad; audits a screenshot, SwiftUI, UIKit or Flutter code into two lists, "Broken" and "Differs from the HIG", with a numbered picture; answers HIG questions for iOS, iPadOS, macOS, tvOS, visionOS and watchOS with the page behind each rule. Use it whenever the user mentions the HIG, Human Interface Guidelines, Apple design, Liquid Glass, SF Symbols, Dynamic Type, "in Apple's style", "like Apple's apps", "native iOS look", an "Apple audit" or "HIG audit", wants an iPhone, iPad, Mac, Apple Watch, Apple TV or Vision Pro screen designed or checked, or a project's own instructions point to this skill. Not for Android or web interfaces, and not for UI work that names no Apple platform.
---

# Apple HIG, brand first

The HIG is Apple's rulebook for how apps look and behave on its platforms. This skill gives a project those rules, the
exact numbers and working system components, while the project's brand keeps its color, voice and content. It does two
jobs: **build** (design screens and hand over a prototype that runs in the simulator) and **audit** (measure an
existing design against the HIG).

The system gives structure and behavior: navigation, controls, materials, text sizes, accessibility. The brand gives
accent color, content, tone, icon and pictures. An app that fights the system feels foreign; one with no brand of its own is forgettable.

## Start here: one question

Unless the request already answers it, ask one thing first:

> Audit something that exists, or build something? And for which Apple platform?

| The user wants | Read now | Read when you reach it |
|---|---|---|
| A design, screens, a prototype | `references/pipeline-build.md` | `brand-first.md`, `prototype.md`, the topic files |
| An audit of a picture, an app or code | `references/pipeline-audit.md` | the topic file behind each finding |
| An answer about the HIG | the topic file below | the live page, when the file does not hold it |

A question gets a short, direct answer with the page it comes from. No interview and no audit offer unless asked.

## Hard rules

1. **Numbers come from the files, never from memory.** Sizes, tracking, colors and limits are in
   `data/hig-values.json`, taken by script from Apple's pages. Apple changes them every year.
2. **A gap stays a gap.** Where Apple gives no value (iPhone margins, a spacing scale, device sizes), say so and use
   the system's own layout guides or component. Never present an invented number as Apple's.
3. **System components first.** Use the standard component before a custom one; it brings the material, text sizes,
   right-to-left, focus and accessibility. A custom one needs a stated reason and must bring all of that itself.
4. **Brand first within the system.** Where a brand rule meets a HIG rule, show both and let the owner decide. Contrast,
   text size, target size and labels are not brand choices.
5. **Read before asking.** The project's instructions, brand book, decisions and approved pictures come first. One
   interview question per message.
6. **Interface text is copy.** It comes from the project's copy or its copy process. Anything you write is a
   placeholder, listed in the hand-over.
7. **Evidence before showing.** Run the prototype and look at it; show nothing with a "Broken" finding left, unless it
   is a decision for the owner, listed as such. Say what was not checked.
8. **An audit reports.** It changes nothing until the user says yes.
9. **Old advice loses.** The pages change; when a rule matters and the snapshot is over three months old, read the live
   page. Say which system version a rule belongs to when it depends on one (Liquid Glass, iPhone Duo).

## The scripts

`<skill>` is the folder this file lives in. Python 3.11 or later; the picture audit also needs Pillow and the prototype
needs Xcode.

| Job | Command |
|---|---|
| Read a HIG page live; search the pages | `python3 <skill>/scripts/hig_page.py <page>`; `--search "<words>"` |
| Audit SwiftUI, UIKit or Flutter code | `python3 <skill>/scripts/audit_code.py <project> --out <dir> [--platform ios]` |
| Audit a picture | `python3 <skill>/scripts/audit_image.py <picture> <spec.json> --out <dir>` |
| Make a SwiftUI prototype | `python3 <skill>/scripts/prototype.py <brand.json> --out <dir>` |

## Reference files

| File | What it holds |
|---|---|
| `scope.md` | what the HIG covers, where it stops |
| `pipeline-build.md` | the build path: read, interview, screen plan, directions, prototype, hand-over |
| `pipeline-audit.md` | the audit path: inputs, measurements, the lists, the design reading |
| `brand-first.md` | brand colors, type, icon and voice on Apple's system; the brand file |
| `prototype.md` | building, running and checking the SwiftUI prototype |
| `principles-writing-privacy.md` | design principles, interface text, permissions and privacy |
| `layout.md` | size classes, safe areas, split views, sidebars, windows, iPhone Duo, right to left |
| `typography.md` | text styles, Dynamic Type, system and custom fonts |
| `color-and-materials.md` | system colors, dark mode, Liquid Glass and the standard materials |
| `icons-and-images.md` | SF Symbols, app icons, image sizes, branding |
| `accessibility-and-motion.md` | sizes, contrast, VoiceOver, motion, inclusion |
| `navigation-and-search.md` | tab bars, toolbars, search |
| `presentation.md` | sheets, alerts, action sheets, popovers, when to be modal |
| `controls.md` | buttons, toggles, pickers, fields, keyboards: which one and how |
| `menus.md` | menus, context menus, the Mac menu bar |
| `content-and-status.md` | lists, collections, charts, progress, loading, feedback |
| `patterns.md` | launching, onboarding, settings, undo, files, accounts, ratings |
| `media-and-haptics.md` | audio, video, haptics, workouts |
| `widgets-and-live-activities.md` | widgets, Live Activities, Always On |
| `system-experiences.md` | notifications, controls, App Shortcuts, complications, Top Shelf |
| `platforms.md` | what each platform is for, games, immersive experiences |
| `inputs.md` | gestures, keyboards, pointers, Pencil, remotes, eyes |
| `technologies.md` | which page to read for Apple Pay, Siri, HealthKit, Maps and 25 more |
| `platform-swiftui.md`, `platform-flutter.md` | the rules in code |
| `sources.md` | where everything comes from, the date, how to refresh |

## Showing the work

- A decision goes to the user as one picture, one sentence and one question.
- An audit is shown as the numbered picture and the lists, most severe first, in the user's language, then what was not
  measured.
- A prototype is shown running: screenshots from the simulator in light and dark, on a phone and an iPad.
