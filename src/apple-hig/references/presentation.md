# Presentation

Snapshot 2026-12-25. Pages: sheets, popovers, alerts, action-sheets, modality, panels, activity-views. A name in
brackets is the page a rule comes from; in a heading it covers the whole section. "(picture)" marks a detail the page
shows only in an image. From buttons only the rule on capitals is used here.

## Which component
| Use | When | Page |
|---|---|---|
| Alert | critical news, often unexpected, that people can act on now | alerts, action-sheets |
| Action sheet | choices about an action the person just started | action-sheets |
| Menu, not an action sheet | iOS, iPadOS: people open the choices themselves | action-sheets |
| Sheet | one short task close to the current view | sheets |
| Popover | a little information or a few related tasks, in a wide view | popovers |
| Panel (macOS) | controls or details that follow the selection while people work | panels |
| Activity view (share sheet) | sharing, and actions such as Copy and Print | activity-views |
| Full-screen modal | video, photos, camera, or a task with several steps | modality, sheets |
| Separate window (macOS, iPadOS, visionOS) | a distinct, self-contained task | modality, sheets |
| Split view (visionOS), nonmodal sheet (iOS, iPadOS) | extra items that act on the main view | sheets |

Supported platforms, from each component's own page:

| Platform | Alert | Action sheet | Sheet | Popover | Panel | Activity view |
|---|---|---|---|---|---|---|
| iOS, iPadOS | yes | yes | modal or nonmodal | yes, wide views | no | yes |
| macOS | yes | yes | always modal | yes | yes | no, extensions only |
| tvOS | yes | yes | always modal | no | no | no |
| visionOS | yes | no | always modal | yes | no | yes |
| watchOS | yes | yes | always modal | no | no | no |

## Modality (all platforms) [modality]
- Go modal only for a clear benefit: focus, a needed choice, critical information. Keep the task short, and name it with
  a title or a text.
- Not an app inside the app. If a modal view has subviews, there is one path through them, and no button that could be
  mistaken for the one that closes the view.
- There is always an obvious way out. In general iOS, iPadOS and watchOS: a button in the top toolbar, or a swipe down.
  macOS and tvOS: a button in the main content.
- If closing would lose what people made, explain it and offer a way to save, for a button and a gesture alike.
- One modal view at a time: close it before the next. Only an alert may lie on top, and never two alerts.

## Sheets [sheets]
- One sheet at a time from the main interface. If a sheet leads to another, close the first; it may come back after.
- Cancel or Close leaves without saving. Done finishes or saves. Back goes one step back and never closes.
- Done is never alone: pair it with Cancel, or with Back in a later step. Avoid showing all three together.

| iOS, iPadOS | Leading edge | Trailing edge |
|---|---|---|
| Single view | Cancel | Done, if there is one |
| First step of several | Cancel (picture) | Done, inactive (picture) |
| Later steps | Back (picture) | Done, active only in the last step (picture) |

- iPhone detents: large is full height, medium is about half, custom ones are possible. Large is on by default. Only
  medium means the sheet cannot grow. Consider adding medium when the first items are enough; stay with large for
  writing.
- iOS, iPadOS: a resizable sheet has a grabber (`prefersGrabberVisible`), which VoiceOver also uses. A vertical swipe
  closes a sheet; with unsaved changes, an action sheet asks first.
- iPadOS: prefer the page or form sheet style (`UIModalPresentationStyle`).
- macOS: a card over a dimmed parent window. Good default size, resizing is a plus. Other windows of the app stay
  usable. If people type and check results again and again (find and replace), use a panel.
- visionOS: prefer centered in view, not rising from the bottom edge, and not covering most of the window.
- watchOS: full screen. Only for a modal task that needs its own title or content; otherwise an alert or action sheet.
  Not for navigation: nothing in the top leading corner may look like a Back button or a page title.

## Popovers (not tvOS, watchOS) [popovers]
- iOS, iPadOS: only in wide views. In compact views show the content in a sheet.
- The arrow points at the control that opened it; ideally the popover covers neither that control nor key content.
- Only as big as its content. Animate a change of size.
- One at a time, never one out of another, nothing on top except an alert. If possible, one tap closes one and opens the
  next.
- It closes on a tap outside or on a choice; with multiple selection it stays open. Cancel or Done only when it makes
  clear what happens to changes. A tap outside a nonmodal popover saves the work; only an explicit Cancel discards it.
- No warnings in a popover: use an alert. The word "popover" stays out of help texts.
- macOS: consider letting people drag it off into a panel that looks almost the same.

## Alerts [alerts]
- Use few. Not for information people cannot act on, not for common actions they can undo (deleting an email), not when
  the app starts: show a label or cached data instead. An uncommon destructive action without undo does need one.
- Title: what happened and why, at most 2 lines. "Error" says nothing. Full sentence: sentence-style capitals and
  punctuation. Fragment: title-style capitals, no end punctuation. Extra text only if it adds something.
- A text field only when the answer solves the problem (iOS, iPadOS, macOS, visionOS).

| Buttons | Rule |
|---|---|
| Number | up to 3 |
| Title | aim for 1 or 2 words, a verb that names the result; no end punctuation; never "Yes" or "No" |
| "OK" | only when the alert purely informs |
| "Cancel" | always this word; always there beside a destructive action; not the default button |
| Default | trailing in a row, top in a stack; or no default, so that people read first |
| Cancel's place | typically leading in a row, bottom in a stack |
| Only one button, also the default | Done, not Cancel |
| Destructive style | when people did not choose that action themselves; not when they did (Empty Trash) |

- Other ways to cancel, where they make sense: Escape or Command-Period with a keyboard (iOS, iPadOS, macOS, visionOS),
  Menu on the remote (tvOS), leaving to the Home Screen (iOS, iPadOS).
- iOS, iPadOS: keep the text short enough not to scroll when possible.
- macOS: a repeating alert can have a checkbox that stops it; a Help button is possible. Use `exclamationmark.triangle`
  seldom: for unexpected data loss, not for a save or an empty trash.
- visionOS: an accessory view is at most 154 pt high with a 16 pt corner radius.

## Action sheets (not visionOS) [action-sheets]
- Use few. Aim for a title on one line; add a message only if it is needed.
- Destructive choices use the destructive style and sit at the top. Cancel sits at the bottom, on watchOS in the upper
  left corner. SwiftUI's confirmation dialog adds Cancel by itself.
- iOS, iPadOS: avoid so many buttons that it scrolls. watchOS: at most 4 buttons with Cancel, which is required.

## Panels (macOS) [panels]
- An inspector follows the selection: a panel or a split view pane. An Info window that keeps its content is a regular
  window. Prefer sliders and steppers to typing.
- Title bar with a short noun ("Fonts"). In general no minimize button. Menus say "Show Fonts", without "panel".
- All open panels come forward when the app becomes active and hide when it is not; none in the Window menu's list.
- Prefer the standard look. A dark, translucent HUD (`hudWindow`): in general only for media apps, when a standard panel
  would cover key content, or when it needs no controls. Small, little color, the same style in every mode.

## Activity views (iOS, iPadOS, visionOS) [activity-views]
- Open it with the Share button only. Leave out actions that do not fit.
- No copy of a system action; a similar one gets its own name ("Print Transaction"). Custom action: a verb or short verb
  phrase, no company or product name. Consider a symbol; a custom icon is centered in about 70×70 px.
- Extensions (also on macOS): few steps; no modal view on top except an alert. Prefer the system's composition view for
  sharing; an action extension shows the app's name. Long work goes on in the background, its status in the app.

## Conflicts and gaps in the pages
- Alert button capitals: sentence-style "as with all button titles", but the examples are "View All" and "Empty Trash"
  [alerts], and the buttons page asks for title-style [buttons]. Never fail on this.
- Extra content outside macOS: a modal view [panels], or a nonmodal sheet or split view [sheets]. Follow the sheets page
  when people keep working in the main view.
- Action sheets: not supported in visionOS, yet SwiftUI's confirmation dialog is offered everywhere [action-sheets].
  Do not report `confirmationDialog(_:isPresented:titleVisibility:actions:)` there as an error.
- The button that opens a share sheet is called both Action and Share [activity-views]. Use Share.
- The pages give no value for: sheet, popover, alert or panel sizes; corner radii (except visionOS accessory views); dim
  strength; animation times; a maximum number of action sheet buttons outside watchOS.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Modal views at once; alerts at once (S, C); modal view without a way out (S) | 1, plus an alert; 1; 0 | modality |
| Sheet with Done alone, or with Cancel, Done and Back (S) | 0 | sheets |
| Cancel leading, Done trailing; resizable sheet has a grabber, iOS, iPadOS (S, C) | yes; yes | sheets |
| Swipe to close; question on unsaved changes, iOS, iPadOS (C) | works; asked | sheets |
| Popover in compact width, iOS, iPadOS; popover from a popover; warning in one (S, C) | 0; 0; 0 | popovers |
| Alert at launch; alert that only informs (S, C) | 0 unless a reason is stated | alerts |
| Alert buttons; title length (S, C) | 3 or fewer; 2 lines or fewer | alerts |
| Destructive alert without "Cancel"; Cancel as default (S, C) | 0; 0 | alerts |
| "Yes" or "No" as an alert button; "OK" in a choice (S, C) | 0; 0 | alerts |
| visionOS alert accessory view (C) | 154 pt high or less; 16 pt radius | alerts |
| Action sheet: destructive choice (S, C); watchOS buttons (S, C) | top, styled; 4 or fewer | action-sheets |
| macOS panel without a title; shown when the app is inactive (S, C) | 0; 0 | panels |
| Custom activity: copies a system one; company name in an action title (C) | 0; 0 | activity-views |

Only a person can judge: is the interruption worth it; is the task short enough for a sheet; does the title explain the
problem in a fair tone; would people know what each button does; did they mean to do the destructive thing.
