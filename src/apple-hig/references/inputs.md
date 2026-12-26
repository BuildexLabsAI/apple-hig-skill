# Inputs: gestures, keyboard, pointer, focus, eyes, Pencil, controllers, hardware buttons, sensors

Snapshot 2026-12-25. Pages: gestures, keyboards, pointing-devices, focus-and-selection, eyes,
apple-pencil-and-scribble, game-controls, digital-crown, action-button, camera-control, remotes, gyro-and-accelerometer,
nearby-interactions. A name in brackets is the page a rule comes from; "(picture)" marks a detail shown only in an
image. Default input per platform: `platforms.md`. On-screen keyboards: `controls.md`.

## Rules for every input (all platforms)
- Every task has more than one way in: no gesture, body movement or nearby device is the only one [gestures, eyes,
  nearby-interactions]. Touch, pointer, eyes and keys give the same result, modifier keys included [pointing-devices].
- In general a familiar gesture keeps its meaning, and a standard action gets no new gesture. Respond during the
  gesture, and show when it is not available (locked object, unavailable button) [gestures].
- A custom gesture: only for a frequent, special task; easy to find, easy to do, unlike the others, never the only way
  to an important action. A shortcut gesture adds to the visible control: swipe back, and still a Back button
  [gestures].

## Standard gestures you must not redefine
All from [gestures], except the macOS row [pointing-devices].

| Platform | Gesture | Meaning |
|---|---|---|
| All | tap; swipe; drag | activate or select; reveal actions, dismiss, scroll; move |
| All | touch (or pinch) and hold; double tap | more controls; zoom in and out (watchOS: the primary action) |
| All but watchOS | zoom; rotate | magnify; turn the selected item |
| iOS, iPadOS | three-finger swipe left, right; shake | undo, redo; undo or redo |
| iOS, iPadOS | three-finger pinch in, out; four fingers (iPadOS only) | copy, paste; switch apps |
| macOS | systemwide trackpad gestures (Mission Control, Dock) | they keep working, in games too; people can change them |
| watchOS; visionOS | edge swipe; look at the palm and roll the hand over | system; Home and Control Center |

watchOS double tap: scrolls lists and vertical tabs by default, so set a primary action only in views without them
(`handGestureShortcut(_:isEnabled:)`) [gestures].

## macOS: touch and pointer
Touch guidance came on October 28, 2026. Touch is the second input, never the only way to a function [gestures].
- Layout and control size stay the same. Enlarge the tap target, not the control; standard controls do it by themselves.
  Small or crowded controls: consider a larger version while a finger is on them. Touch and hold opens the context
  menu. Aim for a touch way to do what needs a modifier key or hover [gestures].
- Controls that appear on hover: reveal the essential ones with a tap where they sit, hide them after use or a few
  seconds, keep the selection, and put them in the context menu too. Tooltips need no touch version. Sidebars and tab
  close buttons have their own rules: read the page [pointing-devices].
- Standard pointers keep their meaning: `pointingHand` a link, `iBeam` text, `openHand` and `closedHand` moving content,
  `operationNotAllowed` a forbidden drop; resize pointers show only the possible directions [pointing-devices].

## iPadOS pointer
The pointer adds to touch and never replaces it. All rules here: [pointing-devices].

| Effect | Use for |
|---|---|
| Highlight | controls grouped in a Liquid Glass container; default on bar buttons, tab bars, segmented controls, edit menus |
| Lift | a single Liquid Glass control, or a small element with an opaque background |
| Hover (own scale, tint, shadow) | large elements. In general no scale where neighbors are close (table rows): tint only. No shadow without scale |

- Hit region, in general: about 12 pt around an element with a bezel, about 24 pt around the visible edges of one
  without. Own bar buttons: regions touch, so that the highlight does not flicker.
- No decorative effects, no instructions on the pointer; a useful value (size, coordinates) is fine.

## Keyboard (all but watchOS)
In general keep these. A standard shortcut may change only if its action makes no sense in the app [keyboards].

| Group | Command plus |
|---|---|
| File and app | N new, O open, S save, P print, W close window, Q quit, H hide, M minimize, comma settings, ? help |
| Edit and text | Z undo, Shift-Z redo, X cut, C copy, V paste, A select all, F find, G find next; B bold, I italic or Info, U underline |
| System | Space Spotlight, Tab next app, grave accent next window, Shift-3 and Shift-4 screenshots, Option-Esc Force Quit |
| Without Command | Esc cancels, Shift-Tab goes back through controls, Shift with an arrow extends the selection |

- Own shortcuts only for the most used commands. Command first, Shift second, Option rarely, Control avoided (the system
  uses it). Write them in the order Control, Option, Shift, Command. Write Command-?, not Shift-Command-/. No unrelated
  command on an existing shortcut plus a modifier. The system localizes and mirrors shortcuts [keyboards].
- Support Full Keyboard Access where possible (iOS, iPadOS, macOS, visionOS). iPadOS: no own key navigation for buttons,
  segmented controls or switches [keyboards].
- visionOS lists shortcuts without submenu names: each title is clear alone (`discoverabilityTitle`) [keyboards].

## Focus (iPadOS, macOS, tvOS, visionOS)
All rules here: [focus-and-selection].
- Use the system's focus effects. Do not move focus by yourself, except to a neighbor when the focused item disappears
  while people use keys, a remote or a controller; otherwise hide the indicator.
- In general a ring for text and search fields, a highlight for rows in lists and collections.
- iPadOS, macOS: focus is for content (lists, fields), not buttons, sliders or toggles. iPadOS: Tab moves between groups
  in reading order, arrows inside one (`focusGroupIdentifier`, `UIFocusGroupPriority`).
- tvOS: focus reaches every element. Up to five looks: unfocused, focused (larger, raised), highlighted, selected,
  unavailable (names from the picture). Supply art for the larger size and leave room for it. No pointer outside play.
  In full-screen content, gestures act on the content, not on focus.

## Eyes and hands (visionOS)
- Prefer indirect gestures for common controls, direct for close objects and short use; both if possible [gestures].
- Eye targets: 16 pt or more of margin around each, or centers 60 pt or more apart. In general rounded. A control made
  of several parts gets one shape around them all. Long reading: aim for 1 m away or more. No view-filling pattern
  [eyes].
- The app never learns where people look before they tap, so a hover effect cannot run an action. Own hover effects: for
  special moments, one main part unchanged; no delay if subtle, a longer one for extra information [eyes].
- Custom hand gestures: Full Space and permission; not tied to one hand, no long raised arms, care with rolling the
  hand. If possible nothing is fixed to hands or wrists. Immersive apps can ask for a tap before Home appears
  (`persistentSystemOverlays(_:)`) [gestures].

## Apple Pencil and Scribble (iPadOS)
All rules here: [apple-pencil-and-scribble]. Controls answer the Pencil too, and neither hand covers them.

| Input | Use for | Never |
|---|---|---|
| Touching the screen | a mark at once, with no mode or button first | effects elsewhere on screen |
| Hover | a preview of the mark, at a middle value | starting an action |
| Double tap | what people set in Settings; an own behavior is off by default | changing or destroying content |
| Squeeze (Pencil Pro) | one quick action; its menu opens near the tip | holding, repeating, data loss |
| Barrel roll (Pencil Pro) | how the mark looks | navigation, showing controls |

- Scribble, while people write: no autocompletion, placeholder, scrolling, moving or resizing of the field; enlarge it
  before or in a pause. PencilKit: no Dark Mode color change on a PDF or photo; compact layouts lack undo and redo.

## Game controls
All rules here: [game-controls].
- iOS, iPadOS touch: 44x44 pt or more for frequent controls, 28x28 pt for lesser ones. Clear of the Home indicator and
  Dynamic Island. Move left, camera right, menus at the top. The thumbstick appears where the thumb lands. Pressed looks
  show around the finger, with sound and haptics. Icons show the action, never A, X or R1. Hide what is not usable now.
- Controllers: detect them and use the symbols of the one in use. Only tvOS and visionOS may require one; then prompt
  for it. In menus A activates, B cancels or goes back, shoulders change section, Menu pauses or opens settings.
- Keys: single keys first, near W, A, S, D; players can change them.

## Hardware buttons and sensors
| Input | Rules | Page |
|---|---|---|
| Siri Remote (tvOS) | focus moves the way the finger does; press selects, a light tap may be an accident; Back opens the parent screen, in a game the pause menu; Play/Pause controls media; a guide button opens the program guide, page up and down browse it, or change channel while content plays | remotes |
| Digital Crown (watchOS) | main navigation, always with a touch way too; visible response at the speed of the turn; default haptics unless they clash with the animation; presses belong to the system. visionOS: the app gets no data from it | digital-crown |
| Action button (iOS, watchOS) | an App Shortcut for an essential function, not for opening the app; label starts with a verb, present tense, title style, 3 words at most, no articles or prepositions; iOS: act without opening the app; watchOS: a second press continues and does not stop, with the side button it pauses (not in dives) | action-button |
| Camera Control (iPhone 16, 16 Pro) | SF Symbols only, short names, units on slider values, common controls in the middle; keep its overlay area free and do not repeat its controls on screen; let people open the camera from the locked device too | camera-control |
| Motion sensors | only for a real benefit, with a stated reason; outside play they do not steer the interface | gyro-and-accelerometer |
| Nearby devices (iOS, iPadOS, watchOS) | continuous feedback that changes with distance; portrait, hinted visually; Apple Watch gives distance only, in the foreground | nearby-interactions |

## Conflicts and gaps in the pages
- tvOS has no pointing devices [pointing-devices], but games there may use mouse and trackpad [designing-for-games].
- Two actions on one shortcut: Command-I is italic or Info, Shift-Command-S duplicates or saves as [keyboards].
- Eye targets: margin or center distance is enough [eyes]; `layout.md` has both. Meet both to be safe.
- iOS has Full Keyboard Access [keyboards] but no focus system for apps to design [focus-and-selection].
- No value for: Mac touch target, hover delays, overlay area of the Camera Control, hit region of own gestures.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Standard gesture or shortcut with another meaning (C); gesture with no visible alternative (S, C) | 0; 0 | gestures, keyboards |
| Shortcut with Control, or modifiers in another order (S, C) | 0, or a stated reason; 0 | keyboards |
| macOS: function by touch only; essential hover control with no tap or context menu way (C) | 0; 0 | gestures, pointing-devices |
| tvOS: element that focus cannot reach (S, C); focused item cut or overlapping (S) | 0; 0 | focus-and-selection |
| visionOS: eye targets (S, C); parts of one control highlighted apart (S) | 16+ pt or 60+ pt; 0 | eyes |
| Pencil: action on hover; data loss on double tap or squeeze (C) | 0; 0 | apple-pencil-and-scribble |
| Touch game controls (S, C) | 44x44 pt frequent, 28x28 pt others | game-controls |
| Action button label (S, C); Back on tvOS (C) | 3 words at most, verb first; parent screen | action-button, remotes |
| Motion: reason text; interface steered by tilt outside play (C) | present; 0 | gyro-and-accelerometer |

Only a person can judge: is a gesture easy to find and learn, do controls feel right in the hand, do arms or eyes tire.
