# The audit path: measure a design against the HIG

Three lists, always:
- **Broken**: a fault whatever the brand. Under a minimum size or contrast, text that ignores the person's text size, a
  button without a name, motion that ignores Reduce Motion, content cut or covered, a component that misleads.
- **Differs from the HIG**: under a default, or against advice Apple words softly ("in general", "consider"). Short,
  never a fault by itself. A departure the project has decided is marked as decided.
- **Not measured**: what nobody checked. Never dropped in silence.

## 1. What is being audited

| Input | Do |
|---|---|
| SwiftUI, UIKit or Flutter code | `audit_code.py <project> --out <dir> --platform <platform>` |
| A screenshot or a design export | read it, write a spec, run `audit_image.py` (section 3) |
| An app that runs in the simulator | both, with screenshots in the states of section 2 |
| An app from the store | screenshots only: ask the user for them |

## 2. The states to look at
Light and dark; the default text size and the largest accessibility size; Increase Contrast; Reduce Motion; portrait and
landscape; the smallest phone and an iPad window made narrow; one right-to-left run when the app is sold in such a
language. Name the ones you skipped.

```bash
xcrun simctl ui booted appearance dark
xcrun simctl ui booted content_size accessibility-extra-extra-extra-large
xcrun simctl ui booted increase_contrast enabled
xcrun simctl io booted screenshot <file>.png
```

## 3. Measuring a picture
1. Find the scale: image pixels per point. Most iPhone screenshots are 3, iPad 2.
2. Write the spec (format in the script's header): small and pale text first, every icon, every control's visible
   area, then your own findings as notes with their page.
3. Run the script. Ratios are pixel estimates; one within 0.3 of the limit is marked borderline: confirm it from the
   color values in the code before calling it a fault.
4. Mark text and icons with `"system": true` when the code shows a system color or an untouched standard component.
   Apple's own secondary text and placeholders can measure under the contrast limit: that goes to Differs. Sizes stay
   judged, so leave `size` out when the system picks it. From a picture alone you cannot know where the color comes from:
   leave the mark out and say so.
5. A target box shows the drawn control. Its hit region can be larger: with code at hand, check before reporting.

Colors over Liquid Glass or a picture change with what scrolls behind: take the screenshot at the worst place.

## 4. The design reading
The scripts measure; they do not judge. Read the screens against the topic files, each of which ends with "What an
audit can check". In this order, because the first ones matter most:
1. **Structure:** the tab bar holds sections, not actions; sheets and alerts used for what they are for.
2. **Main action:** visible, one, named with a verb.
3. **Components:** each used for its purpose; a standard one where a custom one was drawn.
4. **Layout:** safe areas, wide windows, large text.
5. **Materials:** Liquid Glass on the control layer only.
6. **Words:** short, plain, title and message of alerts that say what happened.
7. **Technologies:** Apple's own buttons and marks used as their page says.

Broken needs a number, or a rule that Apple words as a must. Everything else goes to Differs.

## 5. Showing the result
- The numbered picture first, then Broken, then Differs, then Not measured.
- Each finding: what, where, why (the page), the fix. In the user's language.
- Fix nothing before the user says yes; then Broken first, and audit again.
- A report for a client is copy: it goes through the project's copy process.

## 6. What the code scan can miss
It reads one file at a time with patterns: a size kept in a constant, a label added by a wrapper, a check for Reduce
Motion in another file. A finding is a place to look at; open the line before you report it. Nothing found does not
prove the app is fine.
