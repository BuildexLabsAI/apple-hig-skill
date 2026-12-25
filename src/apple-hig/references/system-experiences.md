# System experiences: notifications, controls, shortcuts, complications, Top Shelf

Snapshot 2026-12-25. Pages: notifications, managing-notifications, controls, app-shortcuts, snippets,
home-screen-quick-actions, complications, watch-faces, top-shelf. A name in brackets is the page a rule comes from.
Widgets and Live Activities: `widgets-and-live-activities.md`.

## Which one to use
| Use | When | Platforms and limit |
|---|---|---|
| Notification | short, valuable news while the app is not in front; an error is an alert instead [notifications] | all platforms; 4 action buttons at most [notifications] |
| Badge | the number of unread notifications, nothing else [notifications] | app icons [notifications] |
| Control | one button or toggle that helps most without opening the app [controls] | iOS, iPadOS, macOS [controls] |
| App Shortcut | a common, important task for Siri, Spotlight, Shortcuts, the Action button or Apple Pencil squeeze [app-shortcuts] | not tvOS or macOS; 10 per app [app-shortcuts] |
| App schema | a common type of feature that a schema already covers: consider it before an App Shortcut [app-shortcuts] | devices with Apple Intelligence [app-shortcuts] |
| Snippet | the result of a Siri or App Shortcut action, or a question to confirm it [snippets] | iOS, iPadOS, macOS; 400 pt high [snippets] |
| Quick action | a high-value task from the app icon's menu [home-screen-quick-actions] | iOS, iPadOS; 1 expected, 4 at most [home-screen-quick-actions] |
| Complication | live, useful data on the watch face, not only a launch button [complications] | watchOS [complications] |
| Top Shelf | new or personal content when the app is selected in the Dock [top-shelf] | tvOS [top-shelf] |

## Notifications: permission and urgency (all platforms)
- Ask before the first notification. Marketing needs its own explicit yes, with a clear way in and out, and a settings
  screen in the app where people can change their mind [managing-notifications].
- Every noncommunication notification gets one level, chosen honestly. A communication notification follows its sender
  instead (`INSendMessageIntent`). Table from [managing-notifications], `UNNotificationInterruptionLevel`:

| Level | For | Skips the schedule | Breaks through Focus | Overrides Ring/Silent |
|---|---|---|---|---|
| Passive | read whenever, such as a restaurant tip | no | no | no |
| Active (default) | good to know on arrival, such as a score | no | no | no |
| Time Sensitive | happening now or within an hour; never marketing | yes | yes | no |
| Critical | health and safety, very rare; needs an entitlement | yes | yes | yes |

## Notifications: content (all platforms)
- Title: short, title case, no end punctuation, something specific. If it would be generic, leave it out and the system
  shows the app name. Body: full sentences, sentence case, not cut by you [notifications].
- Leave out the app name and icon, private data, and orders to do things in the app. One notification per matter, also
  when nobody reacts [notifications].
- Hidden previews: give a neutral text such as "New comment" (`hiddenPreviewsBodyPlaceholder`) [notifications].
- App in front: nothing appears, so update a badge or insert the item quietly [notifications].
- Sound: short and distinctive, never the only carrier; vibration cannot be set from code [notifications].
- Actions: short title-case label and an icon, preferably not destructive, none that only opens the app [notifications].
- Badge: update it at once when the notification is opened; 0 also clears Notification Center. No home-made look-alike,
  and never the only place for important information [notifications].

## Notifications on Apple Watch
- Short look: seen only while the wrist is up. Basic facts, nothing private in the title, never the only channel for
  critical information [notifications].
- Long look: a static interface is the minimum, a dynamic one is better. You design the content, up to 4 buttons and the
  sash color or blur; the sash on top and Dismiss at the bottom stay. White at 18% opacity matches the system's own
  background. Double tap picks the first action that destroys nothing: consider the most used one first [notifications].

## Controls (iOS, iPadOS, macOS)
| Place | What shows [controls] |
|---|---|
| Control Center | symbol; title and value too at larger sizes |
| Lock Screen | symbol only |
| Action button on iPhone | symbol and value in the Dynamic Island, after a hint text |

- The symbol must work alone. A toggle has one symbol for on and one for off; the tint shows in the on state [controls].
- Animate a toggle's change; a button with a longer task animates until it is done. Keep the state true, also after a
  push from outside [controls].
- Ask for needed choices when the control is added (`promptsForUserConfiguration()`). Give a placeholder if title or
  value varies, and a hint text with a verb (`controlWidgetActionHint(_:)`) [controls].
- Locked device: consider hiding title, value and symbol state if private. Doors and cars need an unlock
  (`IntentAuthenticationPolicy`) [controls].
- iOS 18 and later: a control can open the camera on a locked device (`LockedCameraCapture`). Same camera interface as
  in the app, unlock for anything but capture, and instructions for adding the control [controls].

## App Shortcuts and snippets
- Phrase: short, easy to say, includes the app name, with natural variants (`AppShortcutPhrase`). One optional parameter
  with familiar values; if it is missing, ask, with a likely default [app-shortcuts].
- Works right after installation. Most useful first, because your order is the first one shown. Each has an SF Symbol or
  a preview image. Consider tips in the app (`SiriTipUIView`) [app-shortcuts].
- Spoken answers carry every critical fact, for AirPods and HomePod [app-shortcuts]. Answer with a snippet for static
  information or a choice, a Live Activity for something that keeps changing [app-shortcuts].
- Wording: "App Shortcuts" and "Shortcuts" in title case and plural; a single "shortcut" in lowercase [app-shortcuts].
- Confirmation snippet: Cancel plus a main button named after the action, such as Order (default: Continue;
  `ConfirmationActionName`). Result snippet: Done only. A result always comes, a confirmation is optional [snippets].
- Custom view: 400 pt high at most, also with larger text; more detail goes behind a deep link. Check contrast in light
  and dark. The view explains itself, so prefer to leave the spoken text out of it [snippets].

## Home Screen quick actions (iOS, iPadOS)
- Title says the result, short, without the app name; subtitle only for needed context. A familiar icon, SF Symbols
  first, never an emoji. Actions may change, but only in ways people can predict [home-screen-quick-actions].

## Complications and watch faces (watchOS)
- Support every family if possible; if there is no useful data, show an image such as the app icon. Consider several per
  family, each with its own deep link. No private data on the face. Use `WidgetKit` from watchOS 9 [complications].
- Closed gauge = part of a whole; open gauge = own minimum and maximum; segmented = the same, for fast changes. Lines in
  general 2 pt or thicker. Each complication has static placeholder images [complications].
- Tinted mode leaves one color: never rely on color; supply another image if gray looks bad [complications].
- Shared faces: show a preview, label the supported watches, consider a version for Series 3 and earlier, and offer a
  compatible face instead of an error [watch-faces].

Guidance sizes in pt, all from [complications]; pixels are double (@2x). The system cuts circular and corner images to a
circle; large rectangular images get a 4 pt corner radius.

| Family and image | 40mm | 41mm | 44mm | 45 and 49mm |
|---|---|---|---|---|
| Circular: image / closed gauge / open gauge | 42 / 27 / 11 | 44.5 / 28.5 / 11.5 | 47 / 31 / 12 | 50 / 32 / 13 |
| Circular: stack, not text | 28×14 | 29.5×15 | 31×16 | 33.5×16.5 |
| Extra large: image / closed gauge / open gauge | 120 / 77 / 31 | 127 / 81.5 / 33 | 132 / 87 / 33 | 143 / 91.5 / 37 |
| Extra large: stack | 80×40 | 85×42 | 87×44 | 95×48 |
| Corner: circular / gauge and text | 32 / 20 | 34 / 21 | 36 / 22 | 38 / 24 |
| Rectangular: large image with title | 150×47 | 159×50 | 171×54 | 178.5×56 |
| Rectangular: large image, no title | 162×69 | 171.5×73 | 184×78 | 193×82 |
| Rectangular: standard body, text gauge | 12 | 12.5 | 13.5 | 14.5 |
| Text, Rounded: circular / extra large, Medium | 12 / 34.5 | 12.5 / 36.5 | 13 / 36.5 | 14.5 / 41 |
| Text, Rounded: corner, Semibold / rectangular, Medium | 10 / 16.5 | 10.5 / 17.5 | 11 / 18 | 12 / 19.5 |

## Top Shelf (tvOS)
| Layout [top-shelf] | Use for | Needs |
|---|---|---|
| Carousel actions | full-screen video or images people already know something about | short title, two buttons (play, More Info) |
| Carousel details | the same, when facts such as plot or cast help people choose | title near the top, extra information |
| Sectioned content row | recent, new or favorite items | images across the full width, at least one label |
| Scrolling inset banner | rich, large images | 3 to 8 images; text is part of the image and of its accessibility label |

- New or personal content, not things already bought or watched. Avoid ads; prices only on interest [top-shelf].
- Without full-screen content: at least one static image, 2320×720 pt, that does not look like a button [top-shelf].

| Image, pt [top-shelf] | Actual | Focused, safe zone | Unfocused |
|---|---|---|---|
| Poster 2:3 | 404×608 | 380×570 | 333×570 |
| Square 1:1 | 608×608 | 570×570 | 500×500 |
| 16:9 | 908×512 | 852×479 | 782×440 |
| Scrolling inset banner | 1940×692 | 1740×620 | 1740×560 |

## Conflicts and gaps in the pages
- macOS: App Shortcuts are not supported, only custom shortcuts built from App Intents actions [app-shortcuts], yet
  snippets are [snippets]. watchOS and visionOS: App Shortcuts work [app-shortcuts], snippets do not [snippets].
- Poster, unfocused: 333×570 in the table, but the text says a 16:9 image grows to 500 high beside a poster [top-shelf].
- 42mm shares the 40mm column in some tables [complications] but has its own, larger size in [widgets]. No 46mm values.
- Left out here, on the page: sizes for inline (utilitarian) and legacy templates and for 38mm [complications]. No value
  for: title or label length, sound length, contrast, control sizes, snippet margins.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Permission: first notification; marketing (S, C) | asked before; separate yes and a settings screen | managing-notifications |
| Marketing sent as Time Sensitive (C) | 0 | managing-notifications |
| Notification action buttons; ones that only open the app (S, C) | 4 or fewer; 0 | notifications |
| Badge number (C) | unread notifications only | notifications |
| Control (C) | symbols for on and off; hint text; unlock for security actions | controls |
| App Shortcuts; quick actions (C) | 10 or fewer; 4 or fewer, no emoji | app-shortcuts, home-screen-quick-actions |
| Snippet view height (S, C); main button (S) | 400 pt or less; names the action | snippets |
| Complication in tinted mode (S); deep links (C) | same information; one each | complications |
| Top Shelf images; banner count (C) | sizes as in the table; 3 to 8 | top-shelf |

Only a person can judge: is the news worth an interruption; is the urgency honest; is the symbol clear alone.
