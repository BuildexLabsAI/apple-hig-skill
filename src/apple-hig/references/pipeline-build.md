# The build path: from a request to a running prototype

The user judges screens, not rules. Rules come in as reasons for choices.

## 1. Read first
The project's instructions, brand book, decisions and approved pictures. Note locked brand values and answers already
given. A project with its own design process: work inside it and say which step this is.

## 2. Interview, one question per message
Only what the reading did not answer, in this order:
1. What is it, and who uses it where: a phone in one hand, a desk, a couch, a run?
2. The key tasks and the 3 to 5 screens that carry them.
3. Which platforms: iPhone alone, iPad too, Mac, Watch? SwiftUI or Flutter?
4. The brand: accent color, font, voice, icon; or none yet.
5. The oldest system version to support (it decides which components exist).

"Just decide" means: decide, and say each choice in one line.

## 3. The screen plan
Write it before any picture. For each screen:

| Part | Decide | Read |
|---|---|---|
| Goal | one main task | `principles-writing-privacy.md` |
| Structure | tab, pushed level, sheet or full screen; what a wide window adds | `navigation-and-search.md`, `layout.md`, `presentation.md` |
| Components | each task's component and why, with the page behind it | `controls.md`, `content-and-status.md`, `menus.md` |
| Main action | one prominent button at most; where it sits | `controls.md` |
| Text | the text style of each text; the words' source | `typography.md` |
| Color | where the accent goes, and what stays neutral | `color-and-materials.md`, `brand-first.md` |
| States | empty, loading, error, no permission, offline, largest text size | `patterns.md`, `content-and-status.md` |
| Beyond the app | widget, notification, shortcut: only if the task gains | `widgets-and-live-activities.md`, `system-experiences.md` |

Then check the plan against "What an audit can check" in each file used. A technology in the plan (Apple Pay, Maps,
Health): read its page now (`technologies.md`).

## 4. Directions
Show 2 to 4 whole screens that differ in something real: the structure (a list against a map first), the density, how
much brand color, photos or symbols. Never a different set of rule breaks.

- Draw each with the user's image route when there is one, from the plan's exact text, components and hex values.
  Without one, build the key screen in the prototype and take a screenshot.
- Generated pictures get small text, symbols and counts wrong: take no value from them.
- One picture and one sentence per direction, then one question.

## 5. The prototype
The chosen direction becomes SwiftUI from the template (`prototype.md`), 3 to 5 screens with their states. It uses
system components, so size, material, dark mode and VoiceOver behave as they will in the app. For a Flutter project the
prototype is still the design's reference; the hand-over names the Flutter widgets (`platform-flutter.md`).

## 6. Hand-over
- The prototype folder, the brand file and the color report.
- The screen plan with its reasons and pages.
- Every departure from the HIG and from the brand book, each as a question for the owner.
- Placeholders, what Apple gives no value for, and what was not checked.

## 7. Closing check
Audit code and screenshots (`pipeline-audit.md`). Done means: 0 Broken, in light and dark, at the default and the
largest accessibility text size, on the smallest phone and an iPad. Report the numbers, not an impression.
