# Widgets, Live Activities and Always On

Snapshot 2026-12-25. Pages: widgets, live-activities, always-on. A name in brackets is the page a rule comes from.
None of the three exists in tvOS, and visionOS has only widgets [widgets, live-activities, always-on].

## Which one to use
| Use | When | Do not use when |
|---|---|---|
| Widget | one simple idea from the app, changing through the day, read at a glance [widgets] | people need real-time data: offer a Live Activity [widgets] |
| Live Activity | a task or event with a clear start and end and frequent updates; works best up to 8 hours [live-activities] | the content is an ad or promotion [live-activities] |

## Where each widget size appears
All from [widgets]. HomeView = Apple HomeView: small widgets only, with the look of iPhone widgets. Two more sizes exist
in one place each: extra large portrait on Vision Pro, and corner as an Apple Watch complication.

| Size | iPhone | iPad | Mac | Vision Pro | Apple Watch |
|---|---|---|---|---|---|
| Small | Home Screen, Today View, StandBy, CarPlay, HomeView | Home Screen, Today View, Lock Screen | desktop, Notification Center | surfaces | – |
| Medium, large | Home Screen, Today View | Home Screen, Today View | desktop, Notification Center | surfaces | – |
| Extra large | no | Home Screen, Today View | desktop, Notification Center | surfaces | – |
| Circular, rectangular | Lock Screen | Lock Screen | – | – | complications, Smart Stack |
| Inline | Lock Screen | Lock Screen | – | – | complications |

## Rendering modes (`WidgetRenderingMode`)
| Mode | What the system does [widgets] | Where [widgets] |
|---|---|---|
| `fullColor` | leaves your colors alone | Home Screen, Today View, StandBy and CarPlay (no background), Mac, Watch, Vision Pro, HomeView |
| `accented` | removes the background (tint, or Liquid Glass when clear); one flat color for each of two groups | iPhone and iPad Home Screen and Today View, Watch, Vision Pro, HomeView |
| `vibrant` | removes color; brightness decides how strongly content shows | iPhone and iPad Lock Screen, Mac desktop; StandBy and HomeView's Modular face at night, tinted red |

- Full color: support light and dark, with a light and a dark background; semantic system colors adapt alone [widgets].
- Accented: sort views into an accent and a primary group with `widgetAccentable(_:)`. Watch shows primary in white and
  accent in the watch face's color; iPhone and iPad show both in white [widgets].
- Vibrant: draw at full opacity, white or light gray for main content, darker opaque grays for the rest, never
  half-transparent white; check contrast in grayscale [widgets].
- Color alone never carries meaning: add text or a symbol. In tinted or clear looks, consider full-color images only for
  media such as album art, smaller than the widget [widgets].

## Widget content and layout (all platforms with widgets)
- Offer more sizes only when each adds something; never stretch a small layout to fill a large one. Too dense: go up a
  size or swap text for graphics. Not a copy of the app icon; a small logo at top right only if it helps [widgets].
- Do not draw look-alike widgets inside the app. Say what signing in adds when people are signed out [widgets].
- Margins: 16 pt for most widgets; 11 pt can work for groups of graphics, buttons or shapes; smaller on the Mac desktop,
  Lock Screen and StandBy (no value given). Corners inside follow `ContainerRelativeShape` [widgets].
- Text: system font, text styles and SF Symbols first; a custom font sparingly. In general 11 pt or larger, never as a
  picture. iOS, iPadOS, visionOS: Dynamic Type from Large to AX5 [widgets].
- Tapping opens the app at the matching place. Buttons and toggles work without opening it; keep them few and easy to
  hit. An inline widget has one tap target [widgets].
- Updates are limited, never continuous. Let the system refresh dates and times, do not hide old data behind a
  placeholder, and consider a "last updated" text. Animations last 2 seconds at most [widgets].
- Gallery: a realistic preview and one description for all sizes, starting with a verb, in sentence case. Placeholder:
  fixed parts plus half-opaque shapes in place of text and images [widgets].

## Widgets by platform
- iOS, iPadOS Lock Screen: inline sits above the clock, circular and rectangular below. Show information, do not just
  launch the app. Pick grays that stay readable when Always On dims the iPhone [widgets].
- StandBy, CarPlay (iPhone): small widget, scaled up; mark its background as removable. Large text, little reliance on
  rich images or color. StandBy shows two side by side; HomeView's shared Modular face holds up to 4 [widgets].
- watchOS Smart Stack: consider a background color with a meaning, not default black; use `RelevanceKit` [widgets].
- visionOS: two layouts by distance. Far: less detail, larger type, no buttons or toggles. Near: more detail, smaller
  type. Shared elements stay in both. People scale widgets from 75 to 125 percent [widgets].
- visionOS mounting (`supportedMountingStyles(_:)`): **elevated** is the default, for any surface, content that stands
  out; **recessed** is for vertical surfaces only, ambient content. Test elevated in every frame width [widgets].
- visionOS treatment: **paper** for a print-like object that dims with the room; **glass** for dense information, with a
  foreground that stays bright. Test every system tint palette and different light [widgets].

## Live Activities: presentations
The first four are required. It starts on iPhone or iPad. This section and the next: all from [live-activities].

| Presentation | When the system shows it | Rules |
|---|---|---|
| Compact | Dynamic Island, one activity | two parts read as one: same color and type, similar width, no padding at the camera, same link target |
| Minimal | Dynamic Island, several activities (3 at most); StandBy | live value rather than only a logo, still recognizable |
| Expanded | touch and hold; an alert | same relative placement as compact; content close around the camera |
| Lock Screen | Lock Screen; banner on an alert without Dynamic Island | not a notification look-alike; 14 pt margins; height follows content |
| StandBy, after a tap | Lock Screen layout at 2x | standard margins, nothing to the screen edge; consider the default background; check red Night Mode |
| Limited width | such as iPhone in landscape | compact and minimal fit a 28 pt circle; short text or symbol; may leave trailing empty (`isDynamicIslandLimitedInWidth`) |
| Watch Smart Stack, CarPlay | by default both compact parts in one view | one custom layout serves both (`ActivityFamily.small`); CarPlay turns buttons off, so none if used while driving |
| Mac menu bar | paired Mac: compact, minimal, expanded | a click opens iPhone Mirroring |

## Live Activities: design rules (iOS, iPadOS, watchOS, CarPlay)
- Text medium weight or heavier, and large; little small text. A logo mark has no container; never the whole app icon.
- Background: yours to set only on the Lock Screen; the Dynamic Island is always opaque black. Match the key line color
  to the content. Check light, dark, Always On and the dismiss button (`activitySystemActionForegroundColor(_:)`).
- Even margins, concentric corners (`ContainerRelativeShape`). Separate blocks with an inset shape or a thick line,
  never with a fill that runs to the Dynamic Island's edge.
- Buttons only for essential actions, preferably one. A tap opens the related detail in the app. Alert only for updates
  people must not miss, with no push notification for the same thing. Prefer one activity that rotates through events.
- Consider an off switch in the app; offer an App Shortcut that starts the activity. Nothing in the app points at the
  Dynamic Island. Sensitive data: a harmless summary, or hidden until people choose to show it.
- Animations 2 seconds at most, none on a dimmed Always On display. Move existing elements rather than replace them.
- End at once when the event ends. It leaves the Dynamic Island and CarPlay immediately but can stay up to 4 hours on
  the Lock Screen, Mac and Watch; consider a dismissal time, in most cases 15 to 30 minutes.

## Always On (iPhone, Apple Watch)
- Hide private data such as balances and health values, also in notifications. Keep key content readable; dim secondary
  text, images and fills; consider removing large pictures [always-on].
- Same layout before, during and after: a control turns to its unavailable look, not away. Few, small updates.
  Running motion ends smoothly, not at once [always-on].

## Sizes
In points, width × height, screens in portrait; "guidance" values. Widgets, all from [widgets]:

| iPhone screen | Small | Medium | Large | Circular | Rectangular | Inline |
|---|---|---|---|---|---|---|
| 430×932, 428×926 | 170×170 | 364×170 | 364×382 | 76×76 | 172×76 | 257×26 |
| 414×896 | 169×169 | 360×169 | 360×379 | 76×76 | 160×72 | 248×26 |
| 393×852, 390×844 | 158×158 | 338×158 | 338×354 | 72×72 | 160×72 | 234×26 |
| 375×812, 360×780 | 155×155 | 329×155 | 329×345 | 72×72 | 157×72 | 225×26 |
| 375×667 | 148×148 | 321×148 | 321×324 | 68×68 | 153×68 | 225×26 |

iPad: the system scales canvas size to device size. Large is a square as wide as medium. * = Display Zoom at More Space.

| iPad screen [widgets] | Canvas: small, medium, extra large | Device: small, medium, extra large |
|---|---|---|
| 768×1024, 744×1133 | 141×141, 305.5×141, 634.5×305.5 | 120×120, 260×120, 540×260 |
| 810×1080 | 146×146, 320.5×146, 669×320.5 | 124×124, 272×124, 568×272 |
| 820×1180, 834×1194 | 155×155, 342×155, 715.5×342 | 136×136, 300×136, 628×300 |
| 834×1112 | 150×150, 327.5×150, 682×327.5 | 132×132, 288×132, 600×288 |
| 954×1373 *, 970×1389 * | 162×162, 350×162, 726×350 | the same |
| 1024×1366 | 170×170, 378.5×170, 795×378.5 | 160×160, 356×160, 748×356 |
| 1192×1590 * | 188×188, 412×188, 860×412 | the same |

- visionOS, pt (mm at 100%): small 158×158 (268×268), medium 338×158 (574×268), large 338×354 (574×600), extra large
  450×338 (763×574), extra large portrait 338×450 (574×763) [widgets].
- watchOS Smart Stack, widgets and Live Activities: 40mm 152×69.5, 41mm 165×72.5, 42mm 176×72.5, 44mm 173×76.5, 45mm
  184×80.5, 46mm 194×80.5, 49mm Ultra 1–2 191×81.5, 49mm Ultra 3–4 198×81.5 [widgets, live-activities].
- Live Activity, 430×932 screen: compact 62.33×36.67 a side, expanded and Lock Screen 408×84–160. 393×852 screen:
  52.33×36.67 and 371×84–160. Both: minimal 36.67–45×36.67, limited width 28×28. Mac: the same [live-activities].
- Live Activity, iPad Lock Screen: 500×84–160 on 1366×1024, 425×84–160 on smaller ones (the page writes
  long side first). CarPlay: 240×78, 240×100, 170×78 on 1920×720, 900×1200, 800×480 displays [live-activities].

## Conflicts and gaps in the pages
- Accented on Mac: the mode table says not supported, the text says Mac tints both groups white [widgets].
- Always On names only iPhone 14 Pro and Pro Max [always-on]; the other two pages say any device that has it.
- Left out here, on the page: iPhone screens 414×736 and 320×568 [widgets]. No value for: Mac widget sizes, corner
  radius, touch targets, contrast ratio, StandBy text size, visionOS distances, Live Activities on other iPhone screens.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Widget text size (S, C); text drawn as an image (C); margins (S, C) | 11 pt or more, in general; 0; 16 pt, or 11 pt for groups | widgets |
| Light, dark, tinted, clear, Lock Screen (S); StandBy background (C) | readable, no meaning lost without color; removable | widgets |
| Tap on widget or activity (C) | deep link to the matching content | widgets, live-activities |
| Live Activity presentations (C); limited width (S) | all 4 present; fits 28×28 pt | live-activities |
| Live Activity margins on the Lock Screen; text weight (S, C) | 14 pt; medium or heavier | live-activities |
| Animation length (C); end of activity (C) | 2 seconds or less; ends with the event, 15 to 30 minutes to dismissal in most cases | widgets (animation), live-activities |
| Always On against the active screen (S) | same layout, secondary parts dimmed, 0 private values | always-on |

Only a person can judge: is it worth its place; right density; does the look fit the app; is an alert essential.
