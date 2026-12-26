# Layout

Snapshot 2026-12-25. Pages: layout, right-to-left, spatial-layout, windows, multitasking, split-views, sidebars,
scroll-views, designing-for-iphone-duo, designing-for-ipados, going-full-screen, ornaments. A name in brackets is the
page a rule comes from; "(picture)" marks a detail the page shows only in an image.

## Size classes (iOS, iPadOS)
Each axis is compact or regular. The class follows the space the app has; every combination can occur [layout].

| Space | What to do |
|---|---|
| Compact width (iPhone in portrait, iPhone Duo's outer display) | one pane at a time [split-views]; tab bar [sidebars] |
| Regular width (iPhone Duo's inner display, a wide iPad window) | split view [split-views]; the tab bar may become a sidebar, hidden actions may leave the overflow menu [layout] |
| Regular width, compact height (landscape iPhone layout) | do not reuse as is on iPad: a taller window leaves its height unused [layout] |

- Branch on size class, never on device type or orientation. Functions stay the same in every class; only how much is
  visible at once changes. An orientation-locked app must still resize well [layout].
- Larger text: side-by-side views may have to stack, rows and containers grow in height. Artwork scales to fill and
  keeps its aspect ratio. Test the smallest and the largest layout first [layout].

## Safe areas and margins (all platforms)
- Content and controls stay inside the safe area: what hardware (Dynamic Island) and bars leave free. Take margins and
  readable text width from the system's layout guides (`UILayoutGuide`, `NSLayoutGuide`) [layout].
- Backgrounds run under sidebars, toolbars and tab bars to the window edge. If a sidebar would hide the subject, use
  `backgroundExtensionEffect()` or `UIBackgroundExtensionView`: a flipped, blurred copy fills the space [layout].
- Most important content near the top and the leading side. Controls sit on Liquid Glass where the platform has it, with
  no solid or half-opaque fill of your own below them [layout].

## Tab bar or sidebar
- iOS, iPadOS: start with a tab bar; add the sidebar form when there are more areas than the bar holds.
  `sidebarAdaptable` gives both: you pick which opens first, a button switches, and the system adapts it to rotation and
  width. Sidebar only: `NavigationSplitView` or `UISplitViewController` [sidebars].
- In general at most 2 levels, each group with a short title; deeper data gets a content list between sidebar and detail.
  Shown by default, but let people hide it (iPadOS edge swipe; macOS button or View menu) [sidebars].
- macOS: people can change the row size (small, medium, large) and the accent color its icons follow. Consider
  collapsing the sidebar in a small window [sidebars].
- visionOS: a deep app can hold a sidebar inside one tab; choosing in it never switches the tab [sidebars].

## Split views
Every pane that leads to the detail keeps its selected item highlighted. All rules here: [split-views].

| Platform | Panes and rules |
|---|---|
| iOS | use in regular width, avoid in compact |
| iPadOS | 2 or 3 side by side; design narrow, compact and in-between widths, with every pane reachable |
| macOS | vertical, horizontal or both; thin divider, 1 pt; minimum and maximum pane sizes that keep the divider visible; several ways to bring back a hidden pane |
| tvOS | 1/3 + 2/3 by default, or half and half; one title above the whole view, centered over a collection |
| visionOS | extra information goes in a split view before a new window |
| watchOS | list or detail, full screen; open on the most relevant detail; several detail pages go in a vertical tab view |

## Windows that resize
- iPadOS: people choose full screen or freely resizable windows [windows]; the app is not told which [multitasking].
  Window controls appear at the leading edge of the toolbar, so move your leading buttons inward then [windows].
- New windows only for a reason, or as a menu command (`OpenWindowAction`); no home-made frames or controls [windows].
- Save and restore state; pause what needs attention on a switch, but not video in visionOS [multitasking].
- Full screen (iPhone, iPad, Mac): never resize the window from code; essential controls stay present or easy to reveal;
  people decide when it ends; the Dock stays reachable except in games [going-full-screen].
- iPad: few modal views and full-screen transitions; people sit within about 3 feet [designing-for-ipados].

## iPhone Duo (iOS)
Two layouts cover every pose: compact width outside, regular width inside. All rules here: [designing-for-iphone-duo].

| State | What the system does | What the layout must do |
|---|---|---|
| Closed, outer display | bars move to the side (trailing edge, picture); the camera region is always there and can grow into the Dynamic Island | one pane; allow for lopsided content space |
| Open, landscape | bars stay on the side; a split view expands | same functions; may show one more level (list and detail) |
| Open, portrait | bars return to top and bottom | keep the controls' relative order |
| Partly folded | the fold divides the inner display; alerts, menus and sheets move clear; panes become equally wide (Notes, picture) | important elements off the center; even number of grid columns; small shifts only |
| Two apps, Split View | each app's controls sit on its outer edge | respect safe areas on both sides |
| Inner camera on | a region appears and the interface moves aside | custom views avoid it too |

- Custom views avoid these regions with `ReservedRegion` (SwiftUI) or `UIView.ReservedRegion` (UIKit).
- `ArrangementView` / `UIArrangementViewController` hold two views: **split** (like an HStack or VStack; side by side when
  wide, stacked when tall) or **overlay** (like a ZStack; one view per side when folded). Navigation goes around them.
- Do not override bar placement. Side order from the top: Back or Close, then actions such as Done, then other groups.
- Items overflow from the bottom up; `ToolbarItemVisibilityPriority` keeps frequent and badged ones longest. Own overflow
  menus move into `ToolbarOverflowMenu`. Every item has a title and a symbol unless text only; keep text buttons few.
- Short of space: navigation views keep the tab bar (default), task views keep the toolbar
  (`ToolbarVerticalCompressionBehavior`). Group with `ToolbarItemGroup`, without fixed spacing. Games fill every pose.

## Scrolling and scroll edge effects
- iOS, iPadOS, macOS: the effect keeps floating bars distinct from content scrolling behind them. Use it only there, with
  the automatic style; test legibility if you choose soft (`ScrollEdgeEffectStyle`, `UIScrollEdgeEffect.Style`,
  `NSScrollEdgeEffectStyle`). One per view; split view panes may each have one, all the same height [scroll-views].
- No scroll view inside another on the same axis. Let content show partly at the edge as a hint [scroll-views].
- iOS, iPadOS: with a page control, hide the scroll indicator on that axis [scroll-views].

## Right to left (all platforms)
System components mirror by themselves; custom ones need this [right-to-left]:

| Flips | Does not flip |
|---|---|
| interface text alignment, blocks of 1–2 lines, every item of a list | a paragraph (3 or more lines): follows its own language |
| sliders, progress, ratings, with their end icons and numeral order | digits inside one number, and the numerals themselves |
| back, next, previous (back points right) | a control that means a real direction or a place on screen |
| order of images when the order has meaning | photos, illustrations, artwork |
| icons of text, reading direction or motion (speaker waves) | logos, checkmarks, clocks, right-handed tools |

- Arabic or Hebrew beside all-capital Latin looks small: about 2 pt larger often balances it [right-to-left].
- Exception: iPhone Duo's side controls stay on the same side in RTL [designing-for-iphone-duo].

## tvOS, visionOS, watchOS, macOS
tvOS: keep primary content 60 pt from top and bottom, 80 pt from the sides. Grids have 40 pt between columns and at least
100 pt between rows, more for titled rows; focused items grow and must not hide key content. Widths [layout]:

| Columns | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| Unfocused width, pt | 860 | 560 | 410 | 320 | 260 | 217 | 184 | 160 |

- visionOS windows: 1280×720 pt by default, about 2 m away. Fit size and shape to the content, set a minimum and a
  maximum [windows], but not to block resizing [layout]. Keep the glass background [windows].
- visionOS controls: centers at least 60 pt apart [layout], 16 pt or more between regular-size buttons, no overlaps, no
  depth on text, nothing pinned to the wearer's head [spatial-layout].
- visionOS volumes: for large or mostly 3D content [layout]. Fixed scale is the default; ask for dynamic unless it shows
  a real object. One extra ornament at most, not on the toolbar's or tab bar's edge [windows].
- visionOS ornaments: no wider than the window, normally visible; toolbars and tab bars already are ornaments [ornaments].
- watchOS: at most 3 icon buttons or 2 text buttons in a row [layout]. Prefer vertical scrolling; keep a page to one
  screen height, longer pages last [scroll-views].
- macOS: nothing critical at the bottom of a window [layout, windows] or sidebar [sidebars], nothing behind the camera
  housing [layout]. Use the system's full screen (`toggleFullScreen(_:)`) [going-full-screen].

## Conflicts and gaps in the pages
- visionOS extra information: a new window beside the current one, not an ornament [layout]; or a split view before a new
  window [split-views]. State which you chose.
- "Slide Over" is an example in [layout]; [multitasking] and [windows] describe only full screen and windowed on iPad.
- These pages give no value for: device sizes; the width where compact becomes regular; iPhone, iPad, Mac or Watch
  margins; readable text width; sidebar, pane and minimum window sizes; iPhone Duo's display, fold and margins; a
  spacing scale. Never fill these in. No page names a Flutter API: check Flutter code for the same behavior.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Layout branches on device type or orientation, iOS and iPadOS (C) | 0 | layout |
| Content or controls outside the safe area (S, C); background under bars (S) | 0; reaches the window edge | layout |
| Largest text size (S); functions in compact and regular (S, C) | 0 cut or overlapping; same set | layout |
| Same-axis nested scroll views (C); page control plus scroll indicator on one axis, iOS and iPadOS (S) | 0; never both | scroll-views |
| Scroll edge effects, iOS, iPadOS, macOS (S, C) | 1 per view at most; same height across panes | scroll-views |
| Sidebar levels (S, C); first launch (S) | 2 or fewer; shown, unless the app opens on its tab bar | sidebars |
| Split view selection (S); macOS divider (S, C) | highlighted; 1 pt unless a reason is stated | split-views |
| Toolbar buttons under window controls, windowed iPad (S) | 0 | windows |
| Right-to-left run (S) | matches the table; back points right; digits in order | right-to-left |
| iPhone Duo (C): fixed widths; navigation inside `ArrangementView`; items without title and symbol | 0; 0; 0 except text-only | designing-for-iphone-duo |
| iPhone Duo folded (S) | even grid columns; nothing important on the fold | designing-for-iphone-duo |
| tvOS insets; grid gaps; item width (S, C) | 60 and 80 pt; 40 and 100+ pt; as in the table | layout |
| visionOS button centers; gap (S, C) | 60+ pt; 16+ pt | spatial-layout |
| visionOS window limits (C); ornament width (S) | minimum and maximum set; no wider than the window | windows, ornaments |
| watchOS buttons in a row (S) | 3 with icons or 2 with text at most | layout |

Only a person can judge: does the order match importance; do groups read as groups; does the app feel the same after a
resize or fold; does a new window or depth earn its place; is a window too empty; is a flipped custom icon balanced.
