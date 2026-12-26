# Navigation and search

Snapshot 2026-12-25. Pages: tab-bars, toolbars, search-fields, searching, tab-views, path-controls, column-views,
outline-views, page-controls. A name in brackets is the page a rule comes from; in a heading it covers the whole
section. "(picture)" marks a detail the page shows only in an image.
Sidebars, split views, scroll edge effects and iPhone Duo's side bars are in `layout.md`. From designing-for-iphone-duo
only the rule on spacing is used here.

## Which component
| Use | When | Not when | Page |
|---|---|---|---|
| Tab bar | moving between top-level sections; each keeps its state | for actions: use a toolbar | tab-bars |
| Toolbar | title, back and forward, search, actions on the view | to switch app areas: use a tab bar | toolbars |
| Tab view (macOS, watchOS) | closely related panes in one area, one shown at a time | see Tab views | tab-views |
| Segmented control | iOS, iPadOS: what a tab view does on a Mac | | tab-views |
| Page control (not macOS) | a flat, ordered list of pages | levels, or pages in no fixed order | page-controls |
| Column view (macOS) | deep data, much moving between levels | people must sort: use a table | column-views |
| Split view | iPadOS, visionOS: instead of a column view | | column-views |
| Outline view (macOS) | levels plus attribute columns, mostly text | flat data: use a table | outline-views |
| Path control (macOS) | the path of a selected file or folder | in a toolbar or status bar | path-controls |

## Tab bars (not watchOS) [tab-bars]
- Keep the bar visible in every section. Only a modal view may cover it.
- Never disable or hide a tab. If a section is empty, say why inside the section.
- As few tabs as the app needs. Avoid layouts where a More tab appears (iOS, iPadOS): it hides content.
- Every tab has a label, one word where possible. Prefer filled icons; SF Symbols adapt to the bar's size.
- Compact views put the icon above the label, regular views put them side by side.
- Badge: a red oval with a white number or exclamation point, only for critical information.
- Labels never have a color close to the content behind them. Over bright content, prefer a monochrome bar.

| Platform | Rules |
|---|---|
| iOS | floats at the bottom on Liquid Glass; a search tab goes at the trailing end |
| iOS, bar with an accessory | may shrink on scroll: `TabBarMinimizeBehavior`, `UITabBarController.MinimizeBehavior` |
| iPadOS | near the top; fixed (`tabBarOnly`) or convertible to a sidebar (`sidebarAdaptable`) |
| iPadOS, many sections | let people choose their tabs; aim for 5 or fewer by default (`TabViewCustomization`) |
| tvOS | 68 pt high, top edge 46 pt from the top of the screen; neither can change |
| tvOS, scrolling | the bar may scroll away over a single main view; it stays pinned over a split view |
| tvOS, live viewing | order: live content, then cloud DVR or recordings, then the rest |
| visionOS | vertical, at the window's leading side; opens when looked at; each tab has a symbol and a short label |

## Toolbars [toolbars]
- Title: tells people where they are; under 15 characters; never the app's name. It may be empty when it repeats the
  content, but separate windows need titles that tell them apart.
- Back and Close: the standard symbols, without the words. A custom version looks and behaves the same everywhere.
- Prefer symbols to text, except for actions a symbol shows badly (Edit). No borders or circles on symbols.
- One primary action at most (Done, Submit), on the trailing side, in the `.prominent` style.
- Few custom backgrounds and tints; let content color the bar, with `ScrollEdgeEffectStyle` where it needs separation.
  The corners of a custom component are concentric with the bar's corners.
- If toolbars can be hidden, there is a reliable way to bring them back.

| Place | Holds | When space runs out |
|---|---|---|
| Leading edge | back, sidebar button, then title and document menu | stays; people cannot customize it |
| Center | common controls; the title, if it is not leading | moves to the overflow menu (iPadOS, macOS) |
| Trailing edge | inspector buttons, search, More menu, primary action | stays visible at every size |

- Group by function and frequency: in general at most 3 groups, the same on every platform. Navigation controls and key
  actions (Done, Close, Save) sit in their own sections, not mixed with tools.
- A text button never shares a group with a symbol button. Two text buttons need space between them
  (`UIBarButtonItem.SystemItem.fixedSpace`).
- More menu (yours): only for less important actions that do not fit. Overflow menu (the system's, iPadOS and macOS):
  never build it by hand, and nothing should overflow in the default layout.
- iOS: only the essential actions, the rest in a More menu. A large title shrinks on scroll (`prefersLargeTitles`).
- iPadOS: a toolbar and a tab bar can share one row at the top. iPadOS, macOS: consider letting people customize.
- macOS: every toolbar item is also a menu bar command, because people can hide or change the toolbar.
- visionOS: along the window's bottom edge, slightly in front. Prefer the system's. Avoid a vertical toolbar and
  pull-down menus in it. Try to stop the window from getting narrower than the toolbar.
- watchOS: buttons in the top corners or at the bottom (`topBarLeading`, `topBarTrailing`, `bottomBar`). An important
  action that is not the main function can sit in the scroll view, hidden until people scroll up (`primaryAction`).

## Search: rules for every platform
- Important search gets a primary position. Aim for one place that searches everything; clearly separate sections may
  add a local search. Always show what is searched: placeholder text, a scope bar or a title [searching].
- Search while people type, if possible. Best results first; consider grouping and filtering them [search-fields].
- Offer recent searches before typing and suggestions during it (`searchSuggestions(_:)`). If history is shown, let
  people clear it [searching].
- Scope bar: for clear categories; start with the wide scope. Token: one search term as a selectable, editable item.
  Consider showing tokens among the suggestions, or people may not find them [search-fields].
- Spotlight (iOS, iPadOS, macOS): index the app's content. Custom file types need metadata (`CSImportExtension`) and
  a Quick Look generator. Prefer the system's open and save views [searching].

## Search: where it goes [search-fields]
| Platform | Place | Use when |
|---|---|---|
| iOS | standard search tab | a landing page with suggestions helps people explore |
| iOS | search tab as a separate button | people want quick answers; it opens the keyboard at once |
| iOS | bottom toolbar | search is a priority and there is room (the first choice of the two toolbars) |
| iOS | top toolbar | the bottom belongs to content, or there is no bottom toolbar |
| iOS | inline, above the list it searches | search covers one view only; consider pinning it on scroll |
| iPadOS, macOS | trailing side of the toolbar | the common case, above all with split views |
| iPadOS, macOS | top of the sidebar | it filters the sidebar's own content |
| iPadOS, macOS | an item in the sidebar or tab bar | search comes with rich suggestions and browsing |

- iPadOS, macOS: consider focusing the field when a search area opens. Not on an iPad with only the virtual keyboard: it
  would cover the view. Keep search alike on both, and useful in a compact iPad window.
- tvOS: a keyboard screen with results below; give popular, contextual and recent suggestions (`UISearchController`).
- watchOS: a tap opens a full-screen text input; Cancel or Search returns.

## Tab views (macOS; in watchOS shown with page controls) [tab-views]
- Controls in a pane change only that pane. Labels name the content: in general nouns, in title-style capitals.
- At most 6 tabs. Do not switch tabs with a pop-up button, unless there are too many panes for tabs.
- In general leave a margin on all sides. The tab control may be hidden when code switches the panes.

## Column, outline and path controls (macOS)
- Column view: the root level comes first. Consider details of the item in the last column [column-views].
- Column and outline views: people can resize the columns [column-views, outline-views].
- Outline view: levels in the first column only. Several columns always have headings: nouns, title-style capitals, no
  colon or other punctuation. Remember which levels people opened. Consider sorting by a click on a heading, alternating
  row colors, an ellipsis in the middle of long text, and a search field for long lists [outline-views].
- Path control: standard (the whole path in a row) or pop-up (one item with a menu), in the window body [path-controls].

## Page controls (not macOS) [page-controls]
- Centered, near the bottom. More than about 10 pages: consider another form, such as a grid.
- At most 2 different indicator images, simple ones, and no custom colors.
- iOS, iPadOS: animate the page change on a tap, not while people scrub. Background: automatic (shown in use) when it
  is not the main navigation, prominent (always shown) only when it is, minimal (never shown) without scrubbing.
- tvOS: only for full-screen pages, without extra controls. visionOS: shows the position, does not react to people.
- watchOS: vertical pages beside the Digital Crown work better than horizontal ones. Consider one screen height each.

## Conflicts and gaps in the pages
- Space between toolbar buttons: add fixed space between text buttons [toolbars]; on iPhone Duo avoid fixed spacing and
  use groups [designing-for-iphone-duo]. Groups are the safe choice for iOS.
- Tab views: "no more than six", but the next sentence offers other forms from six up [tab-views]. Only 7 or more fails.
- Tab views are "not supported" in iOS [tab-views], but `TabView` is also SwiftUI's tab bar [tab-bars]: not an error.
- The pages give no value for: tab bar height or icon size outside tvOS (tab-bars points to Apple Design Resources); a
  maximum number of iOS tabs; toolbar height or button size; search field size; page dot size; column widths.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Actions in the tab bar (S, C); disabled or hidden tabs (C) | 0; 0 | tab-bars |
| Tab bar in every section, modal views aside (S); More tab, iOS, iPadOS (S) | visible; none by default | tab-bars |
| Tabs without a label (S, C); visionOS tabs without a symbol (C) | 0; 0 | tab-bars |
| tvOS live app: tab order (S) | live, recordings, other | tab-bars |
| Toolbar title (S, C) | under 15 characters; not the app name | toolbars |
| Primary actions in one toolbar; place (S, C) | 1 at most; trailing | toolbars |
| Back or Close as text; bordered symbols; text and symbol in one group (S) | 0; 0; 0 | toolbars |
| Hand-built overflow menu, iPadOS, macOS (C); macOS items not in the menu bar (C) | 0; 0 | toolbars |
| Search scope visible (S); history can be cleared (S, C) | yes; yes, if history is shown | searching |
| Tabs in a tab view, macOS (S, C) | 6 or fewer | tab-views |
| Path control in a toolbar or status bar, macOS (S) | 0 | path-controls |
| Outline view, macOS: headings; columns that show levels (S) | on all, if several; first only | outline-views |
| Page control: place; indicator images; custom color (S, C) | bottom center; 2 or fewer; none | page-controls |
| Minimal page control background with scrubbing, iOS, iPadOS (C) | 0 | page-controls |
| Advice only: toolbar groups; default iPad tabs; page dots (S) | 3; 5; 10 | toolbars, tab-bars, page-controls |

Only a person can judge: are these the right sections; is each symbol understood; is the right action the primary one;
is search where people look for it; do the results put the best match first.
