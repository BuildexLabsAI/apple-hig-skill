# Controls and data entry

Snapshot 2026-12-25. Pages: buttons, toggles, sliders, steppers, pickers, segmented-controls, pop-up-buttons,
pull-down-buttons, color-wells, image-wells, disclosure-controls, text-fields, text-views, combo-boxes, token-fields,
digit-entry-views, virtual-keyboards, entering-data, accessibility. The last one gives only control sizes.

## Which control for which choice
| People need to … | Use | Page |
|---|---|---|
| turn one thing on or off, iOS, iPadOS | switch in a list row; elsewhere a button that acts as a toggle | toggles |
| turn one thing on or off, macOS | checkbox; a switch for a setting to emphasize, such as a group | toggles |
| pick one of 2 to about 5, all visible, macOS | radio buttons | toggles |
| pick several from a set, macOS | checkboxes; or a segmented control, as for bold | toggles, segmented-controls |
| pick from a few related choices, state visible | segmented control | segmented-controls |
| pick one from a flat list in little space | pop-up button | pop-up-buttons |
| pick an action or several items, or open a submenu | pull-down button | pop-up-buttons |
| pick from a medium or long list; a very large set | picker; list or table | pickers |
| choose a value in a range | slider; wide range: consider adding a text field and stepper | sliders |
| change a value in small steps | stepper; big jumps likely: consider adding a text field | steppers |
| type something short; long or styled | text field; text view | text-fields, text-views |
| type a value or take one from a list, macOS | combo box | combo-boxes |
| enter names or terms that become objects, macOS | token field | token-fields |
| switch related subviews, iOS, iPadOS | segmented control; tab bar for separate app sections | segmented-controls |
| switch views, macOS | tab view in the main area; segmented control in a toolbar or inspector | segmented-controls |
| show or hide advanced options | disclosure control | disclosure-controls |

Not available (from each control's own page): slider: tvOS. Stepper, pop-up button, pull-down button, color well,
disclosure control: tvOS and watchOS. Segmented control: watchOS. Virtual keyboard: macOS. Image well, combo box, token
field: only in macOS. Digit entry view: only in tvOS.

## Buttons (all rules here: [buttons], unless another page is named)
- All: hit region 44x44 pt or more as a general rule, visionOS 60x60 pt. Default and minimum sizes per platform
  [accessibility] are in `data/hig-values.json` under `accessibility`; see also the conflicts below.
- All: in general one or two prominent buttons per view. Mark the preferred option with style, not with size. Over
  colorful content prefer the default single-color labels. A custom button always has a pressed state.
- All: a text label is a few words in title style, verb first if possible. Use text when it is clearer than an icon, and
  the familiar symbol for a familiar action (`square.and.arrow.up` for sharing).
- All: roles are normal, primary (accent color, can answer Return), cancel and destructive (system red). A destructive
  button is never primary, even when it is the likeliest choice.
- iOS, iPadOS: a slow action can show an activity indicator inside its button, with a new label ("Checking out…").
- macOS push button: the default type; flexible height only for tall content such as two lines. The title ends with "…"
  when it opens another window, view or app. Square button: symbol, no introducing label, in or just below its view.
  Image button: about 10 pixels (not points) between image and edge, in general no system border, any label below it.
- macOS help button: the system one, at most one per window, no introducing text. In a dialog with OK and Cancel it sits
  in the opposite lower corner, level with them; elsewhere in the lower left or lower right corner.
- macOS toolbars and status bars: no square, image or help buttons; no switches, checkboxes, radio buttons [toggles].
- watchOS: inline buttons are capsules; prefer full width for primary ones. Two in a row: same height. Corners: toolbar.

visionOS shapes: icon only = circle; text only = rounded rectangle or capsule; icon and text = capsule. Sizes:

| Shape | 28 pt, mini | 32 pt, small | 44 pt, regular | 52 pt, large | 64 pt, extra large |
|---|---|---|---|---|---|
| Circular | yes | yes | yes | yes | yes |
| Capsule, text only; rounded rectangle | – | yes | yes | yes | – |
| Capsule, text and icon | – | – | yes | yes | – |

- visionOS: centers at least 60 pt apart; buttons of 60 pt or more also get 4 pt of padding. Usually no rows or stacks
  of mini or small buttons. Rounded rectangles in a vertical stack, capsules in a row or alone.
- visionOS: prefer a visible background, thin material on a glass window; not needed in a toolbar, context menu, alert
  or ornament. White fill with black content is reserved for "toggled on". Custom hover effects are not supported.

## Toggles, sliders, steppers, segmented controls
- Toggle, all: the state shows in more than color: a fill, a shape, a checkmark or a dot [toggles].
- Toggle, iOS, iPadOS: a switch needs no extra label in its row; change the green only if necessary, and keep on and off
  easy to tell apart. A toggle button outside a list: icon plus changed background, no explaining label [toggles].
- Toggle, macOS: a checkbox is on, off or mixed (dash): mixed when its child checkboxes differ. In general do not
  replace existing checkboxes with switches. In a grouped form consider mini switches in rows. More than about 5 radio
  buttons: consider a pop-up button. Radio buttons in a row get equal spacing, set by the longest label [toggles].
- Slider, all: minimum at the leading side or bottom, maximum at the trailing side or top. iOS, iPadOS: never for audio
  volume, use a volume view. visionOS: prefer horizontal. watchOS: side buttons change the value in set steps [sliders].
- Slider, macOS: horizontal between fixed ends, circular when values repeat. Consider live feedback, tick marks with
  labels (both ends are often enough) and an introducing label in sentence style with a colon [sliders].
- Stepper: shows no value itself, so make clear which value it changes. macOS: for large ranges consider Shift-click for
  bigger steps, such as 10 times the default [steppers].
- Segmented control, all: aim for 5 to 7 segments at most in a wide interface, about 5 on iPhone. In general equal
  widths; prefer text or images, not both; labels are nouns in title style. One control either selects or acts, never
  both. Several selections at once only in macOS [segmented-controls].
- Segmented control, macOS: with icons, consider a label below each segment; tooltips if the app has them. visionOS:
  supply tooltip text for icons. tvOS: focus alone selects, so nothing focusable close by; for filters consider a split
  view [segmented-controls].

## Pop-up and pull-down buttons, pickers, wells, disclosure
- Pop-up: a useful default, and a label that lets people predict the options; rare choices can go behind "Custom".
  iPadOS: in a popover or modal, consider it instead of a disclosure indicator [pop-up-buttons].
- Pull-down: 3 items or more work best; for 1 or 2 consider buttons or toggles. Never all of a view's actions in one. A
  title only if it adds meaning. A destructive item is red and gets confirmed: action sheet on iOS, popover on iPadOS. A
  More button (iOS, iPadOS) saves space but makes its items harder to find [pull-down-buttons].
- Picker: predictable order, shown near its field, not on another screen. Minute steps divide 60 evenly. watchOS: wheels
  and the Digital Crown; `navigationLink` turns a longer list into a button [pickers].
- Date picker, iOS, iPadOS: compact (little space), inline, wheels or automatic. Countdown: 23 hours 59 minutes at most,
  not in compact or inline. macOS: textual for exact entry, graphical for browsing days or ranges [pickers].
- Color well: consider the system color picker, where people's saved colors work in any app [color-wells]. Image well: a
  required image falls back to the default; if copy and paste work, the standard menu items exist too [image-wells].
- Disclosure: common controls visible, advanced ones hidden. Triangle: for a view or list, with a label; points inward
  when closed, down when open. Button: for one control, near its content, at most one per view; points down when closed,
  up when open. iOS, iPadOS, visionOS: `DisclosureGroup` [disclosure-controls].

## Text entry and virtual keyboards
- Ask less: take data from the system (with permission), prefill sensible defaults, offer choices before typing, accept
  paste and drag [entering-data]. tvOS, watchOS: as little typing as possible [text-fields].
- A placeholder disappears on typing: add a label [text-fields]. Next waits for required data [entering-data].
- Sensitive data: `SecureField` always [text-fields]; tvOS `isSecureDigitEntry`; no prefilled password [entering-data].
- Field width fits the expected text; fields stack vertically when possible, with consistent widths; Tab moves in a
  logical order. Numbers get a number formatter, and the format follows the locale [text-fields].
- iOS, iPadOS: Clear button at the trailing end; in general purpose at the leading end, extra functions trailing. All:
  choose clip, wrap or truncate on purpose; consider an expansion tooltip for cut text [text-fields].
- Text view: Dynamic Type is a good idea; consider making useful text selectable. tvOS: display only [text-views].
- Combo box: default value from the list, a label in title style with a colon, no item wider than the field
  [combo-boxes]. Token field: a comma makes a token, consider Return too; add a context menu; consider a delay before
  suggestions [token-fields]. Digit entry view: a title and prompt say why the digits are needed [digit-entry-views].
- Keyboard type fits the content: iOS, iPadOS, tvOS, visionOS [text-fields]. Types shown: ASCII capable, ASCII capable
  number pad, decimal pad, default, email address, name phone pad, number pad, numbers and punctuation, phone pad,
  Twitter, URL, web search. Give the meaning too: `textContentType(_:)`, `UITextContentType`; watchOS allows only this.
  Consider a Return key that names the action: `submitLabel(_:)`, `UIReturnKeyType` [virtual-keyboards].
- iOS, iPadOS: the keyboard covers nothing important; use `UIKeyboardLayoutGuide`. Controls above it fit the task and
  use Liquid Glass if other views do. visionOS: a separate window, so no room needed [virtual-keyboards].
- Custom input view: a clear benefit and the standard key sound, `playInputClick()`. Custom keyboard extension (iOS,
  iPadOS, tvOS): easy switching, no copy of the Emoji/Globe or Dictation key, help in the app only [virtual-keyboards].

## Conflicts and gaps in the pages
- Button size: 44x44 pt everywhere but visionOS [buttons]; [accessibility] has other defaults and lower minimums (macOS
  28 and 20 pt, tvOS 66 and 56 pt). Suggested reading: below the minimum is broken, below the default a warning.
  visionOS buttons come in 28 to 64 pt but need a 60x60 pt hit region: spacing gives the rest [buttons].
- Setting hierarchies, macOS: checkboxes, not switches; yet grouped forms may use regular plus mini switches [toggles].
- Short list: pull-down button [pickers]; but choices that exclude each other go in a pop-up button [pull-down-buttons].
- Validation: as soon as a value is entered [entering-data]; an email address on leaving the field, a user name or
  password before leaving it [text-fields]. Use the field's own rule where there is one.
- Hidden characters: asterisks [digit-entry-views], typically small filled circles [entering-data].
- No value here for: corner radius, button height outside visionOS, field height, gaps between fields, the disabled
  look, slider length, picker rows. Never fill these in.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Control size (S, C) | minimum or more; default is the goal | accessibility, buttons |
| Prominent buttons per view (S, C) | 1 or 2, soft | buttons |
| Destructive and primary at once; custom button with no pressed state (C) | 0; 0 | buttons |
| macOS help buttons per window (S); body-only controls in a toolbar (S, C) | 0 or 1; 0 | buttons, toggles |
| visionOS button centers (S, C); white fill, black content, not toggled (S) | 60+ pt; 0 | buttons |
| Switch outside a list row, iOS, iPadOS (S, C); color-only state (S) | 0; 0 | toggles |
| Slider for volume, iOS, iPadOS (S, C); stepper with no visible value (S) | 0; 0 | sliders, steppers |
| Segments (S, C): count; text and images mixed | about 5 (iPhone), 5–7 (wide); no; soft | segmented-controls |
| Submenu, action or multiple choice in a pop-up button (C) | 0 | pop-up-buttons |
| Destructive pull-down item (S, C) | red and confirmed | pull-down-buttons |
| Minute interval (C); disclosure buttons per view (S, C) | divides 60; 0 or 1 | pickers, disclosure-controls |
| Password in a plain field; password prefilled (C) | 0; 0 | text-fields, entering-data |
| Keyboard type (S, C; not macOS, watchOS); field or button covered (S) | fits; 0 | text-fields, virtual-keyboards |
| Control used where its platform lacks it (C) | 0 | the control's page |

Only a person can judge: is the prominent button the likeliest action; is a label clear; is a default useful.
