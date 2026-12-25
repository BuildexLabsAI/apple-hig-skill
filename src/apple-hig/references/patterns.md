# Patterns

Snapshot 2026-12-25. Pages: launching, onboarding, offering-help, settings, undo-and-redo, file-management,
drag-and-drop, managing-accounts, ratings-and-reviews, printing, collaboration-and-sharing. A name in brackets is the
page a rule comes from; "(picture)" marks a detail the page shows only in an image.

## Order of the first minutes
| Step | What belongs there | What does not |
|---|---|---|
| Launch screen (iOS, iPadOS, tvOS) | near copy of the first screen [launching] | text, logo, ads [launching] |
| Splash screen | start of onboarding, or right after launch if there is none [launching] | long display [onboarding] |
| Onboarding | short, best optional, learn by doing [onboarding] | license text, system lessons [onboarding] |
| First use | good defaults, tips in place [onboarding] | rating or purchase request [onboarding] |
| Sign-in | as late as possible, with the reason [managing-accounts] | a wall before any value [managing-accounts] |

## Launching
- Launch screen: same solid color as the start if there is one; matches orientation and light or dark appearance. A logo
  only if it is a fixed part of the first screen. macOS, visionOS and watchOS need no launch screen [launching].
- After a restart, return people to where they were: scroll position, windows, their size and place [launching].
- iOS, iPadOS: start in the current orientation if you support both; landscape-only works turned either way [launching].
- tvOS: the launch screen is static. A live TV app may start playing after a few idle seconds [launching].
- visionOS: consider a window in the Shared Space first, with a control for the immersive part [launching].

## Onboarding and permissions
- Consider tips in context instead of one long flow. A tutorial that was skipped does not come back on later launches,
  but stays easy to find in help, account or settings [onboarding].
- Setup that is not essential waits. Consider shipping enough content that nobody waits for a download [onboarding].
- Permission: ask during onboarding only if the app cannot work without it, and say why; otherwise ask when the
  function is first used [onboarding].

## Help
| Kind | Use when | Page |
|---|---|---|
| Inline text | the task has one or two steps | offering-help |
| Tip, popover | the content's flow must stay as it is; it covers what is below (picture) | offering-help |
| Tip, inline | what surrounds it must stay visible; annotation style points at an element, hint not | offering-help |
| Tutorial | the task is complex or has many steps | offering-help |
| Tooltip (macOS, visionOS) | one control needs a short explanation | offering-help |

All rules below: [offering-help].
- Tips (`TipKit`): one or two sentences, action first, no promotion. A feature with over three actions is probably
  too much for a tip. Show it only to people it can help; with several tips, set a pace, for example one per 24 hours.
- A symbol in a tip: prefer the filled variant, and leave it out if the tip points at that same symbol. A button may
  lead to settings or more information.
- Words fit the device: no "click" on iPhone, no "tap" on a Mac menu. Do not explain standard components.
- Tooltip (`help(_:)`): that control only, often starting with a verb, in general without the control's name. Sentence
  case, normally no end punctuation. As far as possible at most 60 to 75 characters; translations change the length.

## Settings
- Few settings, good defaults, nothing the app can detect itself, no copies of system-wide settings [settings].
- General, rarely changed options go in the settings area. Options for one task stay in that task's screen. Only the
  rarest go in the system Settings app, and then consider a button that opens it [settings].
- With a keyboard, Command-Comma opens settings; in games often Esc [settings].
- macOS: open it from the App menu, not from a toolbar button; document options go in the File menu. Minimize and
  maximize are dimmed. The toolbar is fixed, always visible and shows the active pane. The title is the pane's name,
  or "App Name Settings" when there are no panes. Reopen on the last pane [settings].
- watchOS: none in the system app; consider a few at the bottom of the main view or in a More menu [settings].

## Undo and redo (iOS, iPadOS, macOS, visionOS)
- Say what will be undone ("Undo Typing"), and show the result, scrolling to it if it is off screen [undo-and-redo].
- No needless limit on the number of steps. Consider undoing a batch of related changes at once [undo-and-redo].
- Own buttons only when needed: standard symbols, in a toolbar [undo-and-redo].
- iOS, iPadOS: do not reuse the three-finger swipe or the shake. The alert title already starts with "Undo " or
  "Redo "; add a word or two [undo-and-redo].
- macOS: top of the Edit menu, Command-Z and Shift-Command-Z [undo-and-redo].

## Files
All rules here: [file-management].
- Save by itself: at intervals, on closing and on switching apps. Hide file extensions by default, but let people show
  them, the same way in every open and save view.
- New and Open as commands with shortcuts (iPadOS, macOS). Also an Add (+) button; in macOS that action is in the File
  menu. A home-made file browser must still reach the rest of the file system.
- Quick Look for attached files the app cannot open; consider a Quick Look generator for your own file types.
- iOS 18, iPadOS 18 and later: the document launcher (`DocumentGroupLaunchScene`) has a title card, a background with
  accessories, and a file browser sheet. Primary button creates; both buttons and the name stay visible; calm motion.
- iOS, iPadOS file provider extension: only files that fit the task, a free choice of destination, no own top toolbar.
- macOS: default file browser unless there is an important reason. A save view sets name, format and place.
- macOS with autosave off: a dot on the close button and in the Window menu marks unsaved changes, and a save dialog
  appears on close, quit, log out or restart. With autosave on, no dot. "Edited" in the title goes away after a save.

## Drag and drop (not in tvOS or watchOS)
| Drop | Result by default | Page |
|---|---|---|
| Same container | move; copy if Option is still held at the drop | drag-and-drop |
| Another container | copy | drag-and-drop |
| Another app | always copy | drag-and-drop |

All rules below: [drag-and-drop].
- Always offer another way, such as menu commands. iOS, iPadOS: accessibility drag and drop points too
  (`accessibilityDragSourceDescriptors`, `accessibilityDropPointDescriptors`).
- Show a drag image after about three points of movement, see-through works well, until the drop.
- Mark a destination only while the item is over it and it can accept. A failed drop shows: the item returns or fades.
- Prefer undo; consider asking first when a drop cannot be undone. Slow transfers show progress.
- Take the richest version you can use. Dropped text keeps its style if both sides support it, else takes the local one.
- After the drop the content stays selected in its new place.
- iPadOS: people can add items during a drag. macOS: drag from an inactive window without activating it; consider a
  number badge for several items. visionOS: when possible, open the app for content dropped into empty space.

## Accounts
All rules here: [managing-accounts].
- Require an account only if the core function needs it. Say why in the sign-in view.
- iOS, iPadOS, macOS, visionOS: consider Sign in with Apple; without it prefer a passkey. Passwords need two-factor
  authentication beside them.
- Name the method on the button ("Sign In with Face ID"), only methods this device has (`LABiometryType`). Do not say
  "passcode". In general no in-app switch for biometrics.
- Accounts made in the app can be deleted, not only deactivated: in the app, or by a direct link that is easy to find
  and not hidden in legal pages. Say when it finishes and notify. If deletion can be scheduled, also offer it at once.
- With in-app purchases, explain that a subscription goes on until it is cancelled.
- tvOS: least possible typing; prefer another device for sign-up and sign-in; the email keyboard for addresses.
- TV provider apps: no sign-out option when people are signed in at system level; if it is needed, it sends them to
  Settings > TV Provider.

## Ratings, printing, sharing
- Rating: ask after real use and at a natural break, never at first launch or in onboarding. Consider at least a week or
  two between requests [ratings-and-reviews].
- Prefer the system prompt (`RequestReviewAction`; iOS, iPadOS, macOS): the system shows it at most three times per app
  in 365 days [ratings-and-reviews].
- Print: File menu (macOS), a toolbar button that opens an action sheet (iOS, iPadOS). When nothing can be printed, dim
  it in the macOS menu and remove it from the sheet [printing].
- Print options come in the system view. macOS: own options in a category with its own name; "Advanced Options" may be
  folded away; keep the choices at least until the document closes [printing].
- Share button in an easy place such as the toolbar; `ShareLink` opens the system sheet, also in watchOS. Permissions
  in a short phrase, few choices [collaboration-and-sharing].
- The Collaboration button appears as soon as collaboration starts, best beside Share; few own actions in its popover.
  visionOS: the shared view pauses for others while the app is in a Full Space [collaboration-and-sharing].

## Conflicts and gaps in the pages
- Page setup (macOS) is said to hold page orientation, yet you need not add orientation because the system has it
  [printing]. Add only what the system lacks.
- Rating prompt: the system prompt is named for iOS, iPadOS and macOS only; nothing is said for tvOS, visionOS, watchOS
  [ratings-and-reviews].
- No values for: launch time ("a couple of seconds" describes people's patience), onboarding length, number of settings
  or splash time. Never fill these in.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Launch screen, iOS, iPadOS, tvOS (S, C) | no text; no logo unless on the first screen; same colors | launching |
| Rating request at launch or in onboarding (C) | 0 | ratings-and-reviews |
| Sign-in before any content (S) | 0 unless the core function needs it | managing-accounts |
| Account can be created in the app (S, C) | deletion, or a direct link to it, is present | managing-accounts |
| Sign-in button (S) | names the method; the device has it | managing-accounts |
| macOS settings (S, C) | in the App menu; minimize and maximize dimmed | settings |
| macOS undo and redo (S, C) | in the Edit menu; both standard shortcuts | undo-and-redo |
| Undo gestures reused for something else, iOS, iPadOS (C) | 0 | undo-and-redo |
| Drag and drop as the only way (S, C) | 0 | drag-and-drop |
| Tip length (S) | one or two sentences, no promotion | offering-help |
| Print action when printing is impossible (S) | dimmed or absent | printing |

Only a person can judge: is onboarding needed at all, do the defaults suit most people, is it a good moment to ask.
