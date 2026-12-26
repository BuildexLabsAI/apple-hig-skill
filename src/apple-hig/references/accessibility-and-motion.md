# Accessibility, motion and inclusion

Snapshot 2026-12-25. Pages: accessibility, voiceover, motion, inclusion, dark-mode. A name in brackets is the page a
rule comes from; "(picture)" marks a detail the page shows only in an image. Color choice: `color-and-materials.md`.

## Sizes
All values: [accessibility]. "Default" is the recommended size, "minimum" the smallest one to aim for.

| Platform | Text default | Text minimum | Control default | Control minimum |
|---|---|---|---|---|
| iOS, iPadOS | 17 pt | 11 pt | 44x44 pt | 28x28 pt |
| macOS | 13 pt | 10 pt | 28x28 pt | 20x20 pt |
| tvOS | 29 pt | 23 pt | 66x66 pt | 56x56 pt |
| visionOS | 17 pt | 12 pt | 60x60 pt | 28x28 pt |
| watchOS | 16 pt | 12 pt | 44x44 pt | 28x28 pt |

- Space around controls, in general: about 12 pt around one with a bezel; about 24 pt around the visible edges of one
  without [accessibility].
- Text can grow by at least 200% (watchOS 140%), through Dynamic Type or your own setting; this is the ideal, not a
  limit [accessibility]. Dynamic Type sizes: `data/hig-values.json`, key `type`.
- A thin custom font needs more than the default size [accessibility].

## Contrast (text and icons)
The values Accessibility Inspector uses, from WCAG Level AA [accessibility]:

| Text size | Weight | Minimum |
|---|---|---|
| Up to 17 pt | all | 4.5:1 |
| 18 pt | all | 3:1 |
| All | bold | 3:1 |

- Check light and dark separately. If the default look stays under the minimum, a stronger color scheme must appear when
  Increase Contrast is on [accessibility].

## More than one way (all platforms)
| If the app has … | It also needs … (all: [accessibility]) |
|---|---|
| color that shows a state | a shape or icon |
| speech in video or games | captions, live with the media; let people adjust how the text looks |
| dialogue in shows and films | subtitles in the person's language |
| long media such as podcasts | a transcript |
| key information only in the picture of a video | audio description |
| a sound cue | a matching haptic (consider) and a visual cue, most of all for things off screen |
| a gesture, such as swipe to dismiss | a visible button with the same result |
| a frequent action | the simplest gesture; no custom multifinger or multihand gesture |
| touch or pointer control | full use by keyboard alone; do not take over system shortcuts |

- Label elements so that Voice Control, Switch Control, Full Keyboard Access, AssistiveTouch and Pointer Control work,
  and test with them. Offer key tasks through Siri and Shortcuts [accessibility].

## Time, media and mental load
- Few things that vanish on a timer; prefer an explicit action to close a view [accessibility].
- No autoplay of sound or video without controls to start and stop it that are easy to find. Consider one setting that
  turns off all autoplay (`isVideoAutoplayEnabled`) [accessibility].
- Video playback respects the Dim Flashing Lights setting [accessibility].
- Games: consider options for difficulty, reaction time and control help [accessibility].
- iOS, iPadOS with Assistive Access on: only the core functions, one interaction per screen, and two confirmations
  before an action that is hard to undo [accessibility].

## VoiceOver (all platforms)
| Element | What to do |
|---|---|
| Key control | a label that names its function; system labels are generic. Custom elements need one too [voiceover] |
| Meaningful image | describe only what the image itself says, not the caption beside it [voiceover] |
| Decoration | hide it: `accessibilityHidden(_:)`, `isAccessibilityElement` [voiceover] |
| Chart | a short description of its message; its interactions work with VoiceOver too [voiceover] |
| Screen | a unique, short title (it is read first) and correct section headings [voiceover] |
| Image and its caption | one group, so they are read together: `shouldGroupAccessibilityChildren` [voiceover] |
| Content or layout that changes | announce it: `AccessibilityNotification` [voiceover] |
| Long content, SwiftUI | headings and links in the rotor: `AccessibilityRotorEntry` [voiceover] |
| The same, UIKit and AppKit | `UIAccessibilityCustomRotor`, `NSAccessibilityCustomRotor` [voiceover] |

- Reading order follows the person's language; in US English top to bottom, left to right. Relations shown only by
  position must be told to VoiceOver. Update labels when the interface changes [voiceover].
- visionOS: with VoiceOver on, custom gestures get no hand input unless the person turns on Direct Gesture mode, so give
  another way [voiceover].

## Motion (all platforms)
- Motion needs a purpose, and it is never the only carrier of important information: add haptics or sound [motion].
- Feedback is short and exact, and follows the gesture: a view pulled down does not close sideways [motion].
- In apps, generally no extra motion on things people do often; standard elements already move a little [motion].
- As far as possible, people can act before an animation ends, most of all one they see repeatedly [motion].
- Animated symbols: SF Symbols 5 or later [motion].
- Games: usually a steady 30 to 60 fps; good default graphics; let people trade looks for battery [motion].
- watchOS: layout and appearance animations always ease in and out; you cannot change or remove it [motion].

**Reduce Motion is on** [accessibility]

| Cut | Do this |
|---|---|
| automatic and repeating animation: zoom, scale, movement at the edge of vision | reduce it |
| bouncy springs | tighten them |
| transitions along x, y or z | fade |
| animated depth changes; animation into or out of a blur | leave out |
| animation that runs on its own | tie it to the person's gesture |

**visionOS comfort**
- Avoid motion at the edge of the field of view. If it is needed, match its brightness to the rest [motion].
- A large moving object: more see-through or lower contrast. Keep windows people move fairly small [motion].
- Moving an object with no message in the movement: consider a fade out and in. Turning a whole virtual world: in
  general avoid it, change direction at once during a quick fade [motion].
- Consider a frame of reference that stays still. Avoid lasting oscillation, above all near 0.2 Hz [motion].
- Keep the interface in the field of view, wide rather than tall; nothing fixed to the head; few large or repeated
  gestures; no camera motion people do not control [accessibility].

## Inclusion (all platforms)
| Topic | Do | Avoid (all: [inclusion]) |
|---|---|---|
| Addressing people | "you" | "the user", "the player" |
| Words | plain words; define a needed term first | idioms, slang; humor needs care |
| Gender | neutral nouns, plurals, glyphs; avatars people can customize | "his or her"; asking gender without a need |
| If gender is needed | nonbinary, self-identify, decline to state; consider pronouns | two options only |
| Pictures | varied background, body, age, ability; people with disabilities | stereotyped jobs, families; luxury |
| Security questions | shared human experience ("your first friend") | college, first car, seeing a rainbow |
| Disability | the person first; ask how a named person or group self-identifies | disability as a negative word |
| Getting started | a stepwise introduction that people can skip | assumed skills |

- Prepare for other languages and regions: formats for date, time and money, translated text, and colors checked in each
  locale (white can mean grief or purity) [inclusion].

## Conflicts and gaps in the pages
- Small bold text fits two rows of the contrast table: 4.5:1 and 3:1 [accessibility]. Dark Mode asks 4.5:1 of everything
  [dark-mode]. Design it for 4.5:1; in an audit 3:1 to 4.5:1 is a remark, under 3:1 a fault, as in `audit_image.py`.
- The table says "18 pts", not "18 and above" [accessibility]; reading it as 18 pt and larger is an interpretation.
- iOS control size: 44x44 pt is the default, not the minimum, which is 28x28 pt [accessibility]. Under 44 is a remark,
  under 28 is a fault.
- No page gives: animation lengths or curves; how long a timed message must stay; a flash rate; contrast for lines and
  control edges; label length; field of view in degrees. Never fill these in. No page names a Flutter API: check Flutter
  code for the same behavior.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Text size (S, C) | platform minimum or more; body text at the default | accessibility |
| Control size (S, C) | platform minimum or more; note those under the default | accessibility |
| Space around controls (S) | about 12 pt with a bezel, 24 pt without; soft | accessibility |
| Contrast, light and dark (S) | the table, or a passing scheme with Increase Contrast | accessibility |
| Text enlarged 200%, watchOS 140% (S, C) | possible; soft | accessibility |
| Icon-only and custom controls without a label (C) | 0 | voiceover |
| Decorative images that VoiceOver reads (C); meaningful ones without a description (C) | 0; 0 | voiceover |
| Screens without a title, or two with the same one (S, C) | 0 | voiceover |
| Core actions by gesture only (S, C) | 0 | accessibility |
| Views that close on a timer (C) | 0, or a stated reason | accessibility |
| Autoplay without start and stop controls (S, C) | 0 | accessibility |
| Custom animation that ignores Reduce Motion (C) | 0 | accessibility |
| Video with speech but no text version (S, C) | 0 | accessibility |
| "the user", "his or her" in interface text (S, C) | 0 | inclusion |

Only a person can judge: do labels make sense when heard; is the reading order logical; does motion help or tire; is a
description right; do words and pictures welcome everyone. Test with VoiceOver on a real device.
