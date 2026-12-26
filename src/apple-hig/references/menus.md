# Menus and the menu bar

Snapshot 2026-12-25. Pages: menus, context-menus, edit-menus, dock-menus, the-menu-bar. Two rules are borrowed from
pop-up-buttons and pull-down-buttons (more on those in `controls.md`). A name in brackets is the page a rule comes from.

## Which menu

| Menu | Use it for | Platforms | Page |
|---|---|---|---|
| Pop-up button | one choice from a flat list | not tvOS, watchOS | pop-up-buttons |
| Pull-down button | actions or items that belong to the button | not tvOS, watchOS | pull-down-buttons |
| Context menu | the few commands most likely needed for this item | not watchOS | context-menus |
| Edit menu | editing selected content | not tvOS, watchOS | edit-menus |
| Dock menu | a few useful actions when the app is not in front | macOS | dock-menus |
| Menu bar | every command of the app | macOS, iPadOS | the-menu-bar |
| Menu bar extra | app functions, also when another app is in front | macOS | the-menu-bar |

## Unavailable items: three different rules

| Menu | An item that cannot be used now | Page |
|---|---|---|
| Regular menu, submenu | shown but unavailable, often dimmed; the menu itself still opens | menus |
| Menu bar | always the same items; disable, never hide | the-menu-bar |
| Context menu | hidden, not dimmed; macOS exception: Cut, Copy and Paste may be dimmed | context-menus |
| Edit menu | removed or dimmed | edit-menus |

## Labels, icons, order (all menus, all rules here: [menus])
- An action starts with a verb. Title-style capitalization (games may differ), no articles (View Settings, not View the
  Settings).
- "…" at the end when the action needs more input before it can finish.
- Icons, sparingly: common actions, key features, file locations, devices, visual ideas, people's own content. Use the
  system's standard icon for a standard action. No icon if none fits. In one group all items have an icon or none has.
- Important and frequent items first. Related commands stay in one group, even a rare one; separators between groups.
- A long menu is split or gets a submenu. Exception: lists people build themselves, such as history or bookmarks.
- Submenus: sparingly, in general one level and about 5 items at most. A good reason: the same word starts more than two
  items ("Sort by"); put that word in the submenu's label. Never indent items instead.
- On and off: one item whose label changes (Show Map, Hide Map), with a verb if the label could be read as a state (Turn
  HDR On). Show both if that helps. A checkmark marks what is in effect; consider one item that clears all.
- Games: menus work with the platform's own input and stay readable and easy to hit on every screen size.

## Layouts of a menu

| Layout | Top row | Rest | Platforms | Use when |
|---|---|---|---|---|
| Small | 4 items, symbol only | list | iOS, iPadOS, visionOS | closely related actions, such as Bold and Italic |
| Medium | 3 items, symbol above a short label | list | iOS, iPadOS | three important, frequent actions |
| Large (default) | – | everything in a list | iOS, iPadOS, visionOS | all other cases |

Table from [menus]; API: `preferredElementSize`. visionOS: the menu opens near the content it controls and may reach
outside the window. Over 3D content prefer the subtle breakthrough effect; prominent can disturb, none can hide it
[menus].

## Context menus (all rules here: [context-menus])
- All: only relevant, frequent commands, and few of them: in general about 3 groups at most, submenus only one level
  deep.
- All: every item also exists in the main interface. If some items have a context menu, similar items have one too.
- All: most used items nearest to the finger or pointer; the order may have to reverse when the menu opens upward.
- All: no keyboard shortcuts shown. A title only when it makes the effect clearer. Standard icons for standard actions.
- iOS, iPadOS, visionOS: destructive items last and marked `destructive`; the system can show them in red.
- iOS, iPadOS: a context menu or an edit menu for one item, never both. Prefer a preview that shows the target; its
  clipping path matches the shape (`UIContextMenuInteractionDelegate`).
- iPadOS: consider one in an empty area for creating a new object.
- visionOS: consider one instead of a panel or inspector. In general no taller than the window.

## Edit menus (all rules here: [edit-menus])
- Use the system's menu and the system's gestures; do not build your own with the same commands.
- Custom commands: few, short verbs, placed after the related system commands.
- Let people select and copy content text, but in general not control labels. Support undo and redo where possible.
- In general, no extra controls that repeat the edit commands. Keep Delete and Cut apart: only Cut copies first.
- iOS shows a horizontal bar that can expand to a context menu. iPadOS shows the bar for touch and a vertical menu for
  keyboard or pointer: both must work. visionOS: bar or context menu. macOS: context menu and the Edit menu.
- iOS, iPadOS: the position can be changed, for example to keep important content visible; the shape cannot.

## Dock menus (macOS, all rules here: [dock-menus])
- Good items: open or recent windows, and actions useful without an open window. Each also exists elsewhere.

## Menu bar (macOS, iPadOS; all rules in this section: [the-menu-bar])
Order: app name, File, Edit, Format, View, app-specific menus, Window, Help.

| Menu | Required? | Items in the usual order (short form; * = macOS only) |
|---|---|---|
| App | – | About (alone in its group), Settings…, own settings, Services*, Hide*, Hide Others*, Show All*, Quit |
| File | rename or drop without files | New, Open, Open Recent, Close, Close Tab, Close File, Save, Save All, … |
| File, continued | | Duplicate, Rename…, Move To…, Export As…, Revert To, Page Setup…, Print… |
| Edit | useful in nearly every app | Undo, Redo, Cut, Copy, Paste, Paste and Match Style, Delete, Select All, … |
| Edit, continued | | Find, Spelling and Grammar, Substitutions, Transformations, Speech, + system items |
| Format | drop without formatted text | Font, Text |
| View | yes, even for full screen only | Tab Bar, All Tabs, Toolbar, Customize Toolbar, Sidebar, Full Screen |
| Window | yes, even with one window | Minimize, Zoom, tab items, Merge All Windows, Bring All to Front, open windows |
| Help | – | app help, then a separator and a few extra items |

- One-word menu titles if possible. The same short app name in About, Hide and Quit, preferably 16 characters or fewer;
  no version in About.
- Every command of the app is here, also rare ones. Order app-specific menus by the app's own hierarchy.
- Standard items keep their standard keyboard shortcuts; own shortcuts only when needed.
- Settings… is for app-level settings; document settings go in the File menu.
- Open gets "…" when a separate view is needed. Open Recent shows names, not paths, newest first. Save by itself while
  people work. Prefer Duplicate to Save As or Copy To. Export As only for formats the app does not normally handle.
- Undo and Redo name their target (Undo Typing). Say Delete, not Erase or Clear.
- Show and Hide titles follow the real state. View does not manage windows; Window does not close or customize them.
- Zoom is not full screen. Full Screen sits in Window only when there is no View menu. Open windows: A to Z, no panels.
- Dynamic items (changed by a modifier key): rare, one key, never the only way, mainly in the menu bar (`isAlternate`).

iPadOS compared with macOS:

| | iPadOS | macOS |
|---|---|---|
| Visibility | hidden until revealed | visible by default; typically hides in full screen |
| Alignment | centered | leading side |
| Menu bar extras; Apple menu | not available | available |
| Window controls | in the menu bar in full screen | never there |
| About, Services, hide and show items | not available | available |

- iPadOS: every function is also in the app's own interface. Settings opens the app's page in iPadOS Settings; own
  preferences get an item below it. Consider tabs as View items, and more submenus than on Mac (taller rows).
- Menu bar extra, macOS: a symbol in black and clear, so the system can color it. The menu bar is 24 pt high.
- Menu bar extra: opens a menu; a popover only when the function is too complex for a menu. People decide whether it is
  shown: a setting, perhaps also a choice during setup. The system may hide it, so its functions also exist elsewhere.

## Conflicts and gaps in the pages
- Unavailable items: see the three rules above. The edit menu may either remove or dim [edit-menus], but in macOS its
  commands also sit in a context menu (hides most [context-menus]) and the menu bar (disables [the-menu-bar]).
- Repeating commands: context menu items must also be in the main interface [context-menus]; other controls for edit
  commands are in general to be avoided [edit-menus]. The menu bar holds both.
- Icons: sparingly [menus]; [context-menus] and [the-menu-bar] stress familiar icons for actions. All point to the same
  standard set. The [menus] change log dates its icon advice to June 8, 2026, so follow it for how many.
- App-specific menu order: from most to least general, but the reason given says people expect the more specialized ones
  first [the-menu-bar]. The rule and its reason disagree; follow the rule and the app's hierarchy.
- Format comes before View in the standard order, but the example of Mail lists it after Mailbox and Message, two
  app-specific menus [the-menu-bar]. Do not report that order alone as broken.
- Menu length: 3 items or more is advice for pull-down buttons only [pull-down-buttons]; no page gives a maximum. No
  values for item height, width, padding, corner radius or icon size. Never fill these in. Standard shortcuts and icons:
  pages keyboards, icons.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Labels: title style, no articles (English); "…" when more input is needed (S, C) | all; all | menus |
| Icons inside one group (S, C) | all items or none | menus |
| Submenu levels; length (C) | 1 (soft outside context menus); about 5 or fewer, soft | menus, context-menus |
| Context menu: dimmed items (S); shortcuts shown (S, C) | 0, not macOS Cut, Copy, Paste; 0 | context-menus |
| Destructive item, iOS, iPadOS, visionOS (S, C) | last and marked | context-menus |
| Context menu: command missing elsewhere (C); edit menu on the same item, iOS, iPadOS (C) | 0; 0 | context-menus |
| Menu bar order; hidden instead of disabled items (S, C) | standard order; 0 | the-menu-bar |
| View menu; Window menu with Minimize and Zoom (S, C) | present; present | the-menu-bar |
| App name in the app menu; version number there (S, C) | 16 characters or fewer, soft; none | the-menu-bar |
| Dynamic items: modifier keys; other way to do it (C) | 1; exists | the-menu-bar |
| Menu bar extra (S, C) | opens a menu, unless too complex; people decide | the-menu-bar |

Only a person can judge: are these the commands people need here; are the groups logical; does each icon fit its item.
