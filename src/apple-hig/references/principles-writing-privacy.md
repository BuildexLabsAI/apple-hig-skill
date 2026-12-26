# Principles, writing and privacy

Snapshot 2026-12-25. Pages: design-principles, writing, privacy, inclusion. A name in brackets is the page a rule comes
from; "(picture)" marks a detail the page shows only in an image. Inclusive wording: `accessibility-and-motion.md`.

## The eight design principles (all platforms)
Tools for weighing choices, not a checklist: there is no single right way to apply them. All: [design-principles].

| Principle | In a design decision | Question for a review |
|---|---|---|
| Purpose | the few key features first; do not rebuild what exists | does this screen serve the purpose? |
| Agency | short way to the task; flows can be skipped; actions undone | can people go back without lost work? |
| Responsibility | say what and why; collect only what is needed; plan for misuse | is each request explained? |
| Familiarity | known concepts; one look and behavior per element; feedback | is the same thing alike everywhere? |
| Flexibility | many devices, inputs, people; accessible from the start | does it work by touch, keyboard and voice? |
| Simplicity | only what is needed, important things close; clear hierarchy and short words | which element could go? |
| Craft | exact visuals, motion, words, sound; prototype early, test, stay current | does every state look finished? |
| Delight | choose the feeling, shape key moments; never in the way | does the charm help, or is it decoration? |

When two principles pull apart, name both and say which one won and why. The page gives no order of importance
[design-principles].

## Writing (all platforms)
**Voice and tone** [writing]
- One voice for the whole app, with a list of agreed terms. Tone follows the moment: plain for a payment error or a fall
  alert, light for a reached goal.
- Most important information first. One idea per screen is easier: consider splitting. Remove every word that is not
  needed, and read the text aloud when unsure.
- Plain words, no jargon and no gendered terms.

**By element** (all rules: [writing])

| Element | Write | Avoid |
|---|---|---|
| Button | a verb, almost always: "Send" | cute or clever labels |
| Link | what it leads to | "Click here" |
| Flow: start and end | "Get Started"; "Done" | an unclear end |
| Flow: moving on | "Next", "Continue" or a hint at the next step, always in one style | mixing styles in one flow |
| Error | beside the problem; how to fix it (own example: "Enter a date after today") | blame, "oops!", bare "invalid" |
| Empty screen | what to do next, with a button or link if possible | important information that will disappear |
| Setting | a practical name; if needed, what it does when on | explaining the off state too |
| Pointer to a setting | a direct link or button | a description of where it is |
| Text field | a clear label and a hint: an example or a description | rules told as scolding |
| Message | alert, notification or action sheet, by urgency and importance | one tone for everything |

- Capital letters: title case is more formal, sentence case more casual. Pick one per element type and keep it
  everywhere. Some components have their own rule, such as button text [writing].
- "My" and "your" rarely add anything: a list name works without them. If you use them, do not change perspective. No
  "we", above all in errors: name what failed instead (own example: "Unable to save the photo") [writing].
- Gesture words match the device: "tap" on iPhone and iPad, not "click" [writing].
- iPhone and Apple Watch: short, and can be personal. TV: short and large, and several people may be reading [writing].

## Privacy: asking for access (all platforms)
- Ask only for what a feature needs, as narrowly as possible, and when the person starts to use that feature. At launch
  only if the app cannot work without it, such as location in a navigation app [privacy].
- Permission is needed for: personal data (location, health, money, contacts); people's own content (mail, messages,
  calendar, photos, audio, video); Bluetooth, home devices, Wi-Fi and local networks; camera and microphone; the
  advertising identifier; ARKit data in a visionOS Full Space [privacy].
- Respect Hide My Email and Mail Privacy Protection. Process on the device where possible. Privacy details in App Store
  Connect are required with every new or updated app [privacy].

**The purpose string** (your text in the system alert) [privacy]: one short, complete, active sentence in sentence case,
with a period, that says how and why the data is used.

| Own example | Verdict by the rules in [privacy] |
|---|---|
| "The app uses the camera to scan the barcode on your ticket." | good: how and why |
| "Camera access is required to improve the service." | bad: passive and vague |
| "Allow the camera." | bad: an order without a reason |

**A screen of your own before the system alert** [privacy]
- Only if the context does not explain enough. One button, and it opens the alert. Call it "Continue" or "Next", never
  "Allow".
- No Close, no Cancel, no other action, unless a legal consent needs it.

**Tracking** (App Tracking Transparency) [privacy]
- The system alert comes before any tracking data is collected, also when tracking starts at launch.
- App Review rejects: a reward for allowing; a screen that looks like the request; a picture of the alert; arrows or
  notes around the alert. A consent screen that local privacy law requires is allowed before or after the alert.

## Privacy: location button (iOS, iPadOS, watchOS)
All rules here: [privacy].
- Consider `LocationButton` or `CLLocationButton` for a feature that needs the location now and then. One tap gives
  access until the person stops using the app; the explaining alert comes only the first time.
- You may change: the title (from the system's list), a filled or outlined glyph, background color, title and glyph
  color, corner radius. Nothing else.
- The title fits without being cut at every accessibility text size and in every language. With repeated legibility
  problems the system stops giving the location.

## Privacy: protecting data
| Need | Use | Avoid (all: [privacy]) |
|---|---|---|
| Sign-in | passkeys, Sign in with Apple, Password AutoFill | a scheme of your own; passwords alone |
| Passwords must stay | two-factor authentication | |
| An app that stays signed in | Face ID, Optic ID or Touch ID | |
| Passwords and other secrets on the device | keychain | plain-text files, even with file permissions |
| Data in CloudKit | its encryption and key management (more data types from iOS 15) | |

- macOS: a Developer ID signature outside the store; sandboxing is required in the Mac App Store; do not assume who is
  signed in, because several people can be active at once [privacy].
- visionOS: ARKit data reaches an app only in a Full Space, and plane estimation, scene reconstruction, image anchoring
  and hand tracking need permission. The app never learns where people look before they tap [privacy].
- visionOS camera: the back camera gives blank input; the front one only with permission. In an app brought from iOS or
  iPadOS, remove camera features or offer import [privacy].

## Conflicts and gaps in the pages
- "We": avoid it altogether [writing]; keep it for your company or software [inclusion]. Safest: none in the interface.
- "Your": use it to address people [inclusion]; use it sparingly [writing]. Both fit if it stays only where the text
  would be unclear without it. The writing page's own hint example is "Your name" [writing].
- Purpose strings: an order without a reason is wrong, but two pictured alerts use an order with a reason and one says
  "us" (picture) [privacy]. Judge the reason, not the verb form alone.
- A screen before the alert has one button and no way out [privacy], but guided flows are easy to leave
  [design-principles]: the privacy rule is the specific one, so it wins there.
- No page gives: maximum lengths for titles, buttons, purpose strings or errors; which case to use where; the order of
  several permission requests; how long data may be kept. Never fill these in. No page names a Flutter API: check
  Flutter code for the same behavior.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Purpose string for each protected resource (C) | present; one active sentence, a real reason, a period | privacy |
| Permission requests at launch (S, C) | 0, unless the app cannot work without it | privacy |
| Screen before a system alert (S) | 1 button, not "Allow"; no Close or Cancel unless for legal consent | privacy |
| Tracking: data collected before the alert (C); reward, imitation, alert picture, arrows (S) | 0; 0 | privacy |
| Secrets in plain-text files (C) | 0 | privacy |
| Password sign-in (S, C) | passkeys offered, or a second factor | privacy |
| Location button title at the largest text size (S) | not cut | privacy |
| "Click here"; "click" on a touch device; "oops", "uh-oh" (S, C) | 0 | writing |
| "We" in errors and interface text (S, C) | 0, or a stated reason | writing |
| Button labels (S, C) | start with a verb; soft | writing |
| Case per element type (S, C) | one style | writing |
| Error messages (S, C) | next to the problem, with a way to fix it | writing |
| Empty screens (S) | say what to do next | writing |
| Labels for moving on in one flow (S, C) | one consistent style | writing |

Only a person can judge: does the voice fit the audience; is a reason honest and understood; is the hierarchy right;
does delight help the task; which principle should win in a conflict.
