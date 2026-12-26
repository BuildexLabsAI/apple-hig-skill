# Content and status

Snapshot 2026-12-25. Pages: lists-and-tables, collections, labels, boxes, lockups, web-views, charts, charting-data,
gauges, progress-indicators, rating-indicators, activity-rings, status-bars, loading, feedback. A name in brackets is
the page a rule comes from; "(picture)" marks a detail the page shows only in an image.

## Which component
| Content | Use | Page |
|---|---|---|
| Mostly text, or a hierarchy to move through | list or table | lists-and-tables |
| Many images, or items of varied sizes | collection; for text consider a list | collections, lists-and-tables |
| Nested data on macOS | outline view, not a table | lists-and-tables |
| A little text nobody edits | label; editable: text field; long: text view | labels |
| A message or trend inside data | chart; to only provide data: list or table | charting-data |
| One value inside a range | gauge; on macOS also a level indicator | gauges |
| Progress of a task | progress indicator | progress-indicators |
| A rank shown in stars, macOS only | rating indicator | rating-indicators |
| Move, Exercise and Stand progress | Activity rings, for nothing else | activity-rings |
| A few related controls or facts | box | boxes |
| Several views that take focus as one, tvOS only | lockup | lockups |
| A short visit to web content | web view; do not rebuild a browser | web-views |

Not supported: collections in watchOS [collections]; boxes and web views in tvOS and watchOS [boxes, web-views]; gauges
in tvOS [gauges]; Activity rings in macOS, tvOS, visionOS [activity-rings]. Status bars: iOS, iPadOS only [status-bars].

## Lists and tables
All rules here: [lists-and-tables].
- Short row text. If items hold long text, list the titles and open the rest in a detail view. In a narrow table, an
  ellipsis in the middle can keep both the start and the end readable.
- Selection: a list that navigates generally keeps the chosen row highlighted. A list of options often flashes the
  row, then shows a mark such as a checkmark.
- Let people reorder where it makes sense, even if they cannot add or delete. iOS, iPadOS: selecting rows of a table
  needs an edit mode first.
- Column headings: nouns or short noun phrases, title-style capitals, no end punctuation. A single column without a
  heading needs a label or header for context.
- Styles (`ListStyle`): for example grouped (iOS, iPadOS), elliptical (watchOS), bordered with alternating row
  backgrounds (macOS).
- iOS, iPadOS, visionOS: an info button only tells more about its row. To open the next level use a disclosure
  indicator, a chevron (picture): `UITableViewCell.AccessoryType.disclosureIndicator`.
- iOS, iPadOS, visionOS: avoid a letter index when rows have controls at the trailing end; both want the same space.
- macOS: columns can be resized. Where sorting helps, a click on a heading sorts and a second click reverses. Consider
  alternating row colors when there are several columns.
- tvOS: a focused row grows and its corners may round. Check images beside it; add no corner masks of your own.
- watchOS: keep lists short where you can: most relevant items first, with a way to see more. Swiping between detail
  pages (vertical page-based navigation) works only when the detail views do not scroll.

## Collections and web views
- Standard row or grid whenever possible. Enough padding that focus and hover effects show and nothing overlaps
  [collections].
- Consider animating insert, delete and reorder. iOS, iPadOS: try not to change the layout while people use it, unless
  they asked for it [collections].
- Web view: if people will visit several pages, turn on back and forward and add the controls; both are off by default
  [web-views].

## Labels, boxes, lockups
- Label colors carry rank: `label` = primary; `secondaryLabel` = subheading or extra text; `tertiaryLabel` = unavailable
  item; `quaternaryLabel` = watermark. macOS: `labelColor`, `secondaryLabelColor` and so on [labels].
- Prefer system fonts; custom fonts must stay legible. Consider making useful text (error, address) selectable [labels].
- watchOS: the system's date and timer text fits the space and updates itself [labels].
- Boxes: keep them small against their container. Consider padding and alignment for subgroups, not more boxes [boxes].
- Box title only if it helps: short phrase, sentence-style capitals, no end punctuation, but a colon in a settings
  pane. By default macOS puts it above the box [boxes].
- tvOS lockup: header, content and footer grow together on focus. Leave room for the growth; one size per row or group.
  Types: card (ratings, reviews), caption button (tilts with the swipe), monogram (a person; photo before initials),
  poster (image; title and subtitle hidden until focus) [lockups].

## Charts
- Sum up the main message in words; keep the chart simple, with details on request [charts, charting-data].
- In general use a common type. A new kind of chart must teach people how to read it [charting-data].

| Choice | Use when | Page |
|---|---|---|
| Bar | compare categories, parts of a whole, or sums over time | charts |
| Line | change and trend over time; points on top can mark single values | charts |
| Point | relation of two properties, outliers, clusters | charts |
| Fixed axis range | minimum and maximum mean something (battery, 0% to 100%) | charts |
| Dynamic axis range | values vary widely and marks should fill the plot | charts |
| Lower bound zero | often for bars; not when it hides real differences (heart rate) | charts |

- Data usually stands out most, axes and text less. Tick labels in familiar steps: 0, 5, 10, not 1, 6, 11.
  If people can inspect points, fewer grid lines may do [charts].
- Compact space: widest possible plot, short vertical labels; consider units in the title [charts].
- Never color alone: add shapes or patterns, for example. Separate touching color areas, such as with a gap [charts].
- Key facts show without interaction. Marks too small to hit: consider the whole plot area as the target. Support
  keyboard and Switch Control. watchOS: in general no complex interactions [charts].
- Changes in marks or axes: animation can help, but also announce them to assistive technology [charts].
- Charts of one dataset share type, colors, notes and layout, small and expanded alike [charting-data].
- Accessibility labels: per mark or per group, by the chart's purpose; one label can do for a small preview. Give value
  plus context, no judging words, no short forms ("June 6", "60 minutes"), and what a series is, not its color [charts].
- Swift Charts brings Audio Graphs by default; consider adding a title and summary. Without Audio Graphs, describe chart
  type, axes and bounds yourself. Hide visible axis and tick text from assistive technology [charts].

## Gauges, level indicators, ratings
- Gauge: short labels for the value and both ends; consider a gradient that explains the scale. The accessory variant
  suits iOS Lock Screen widgets [gauges].
- macOS level indicator: consider continuous for large ranges; discrete segments fill whole, never partly. The fill is
  green by default; consider another color at important levels [gauges].
- Rating indicator, macOS: whole symbols only, fixed spacing, rank changed inline. A symbol other than a star must be
  clear [rating-indicators].

## Activity rings (iOS, iPadOS, watchOS)
All rules here: [activity-rings]. API for iOS: `HKActivityRingView`.
- watchOS always shows three rings; iOS shows only Move when no Apple Watch is paired.
- One person per element, and show whose it is. No decoration, branding, app icon, marketing or notification use.
- Never recolor, filter or fade. Always a black background that stays visible around the outer ring; prefer a circular
  enclosure made with corner radius, not a mask.
- Outer margin at least the distance between rings; nothing may enter it. Keep other ring shapes visibly apart.
- Text tied to a ring uses its RGB color: Move 250,17,79; Exercise 166,255,0; Stand 0,255,246 (picture).

## Status bar, loading, feedback
- Status bar: transparent by default, so keep it readable, preferably with a scroll edge effect behind it. Consider
  hiding it during full-screen media, never for good; a simple gesture such as a tap returns it [status-bars].
- Show something at once, such as placeholders that content replaces. Load in the background so people can go on.
  Large files: consider Background Assets, right after install or during updates [loading].
- Long waits: give tips or something to look at. Games: consider a loading view in the game's own style [loading].
- Determinate indicator (bar or circle) whenever the length is known; a spinner when it is not. Switch to determinate
  once the length is known, but never from circle to bar [progress-indicators].
- Honest, even pace; always moving; same place each time. If the work stalls, say why and what to do. Text beside it
  is precise, not "loading" or "authenticating" [progress-indicators].
- Offer Cancel when stopping is harmless; Pause as well can help when work would be lost, with an alert to confirm
  [progress-indicators].
- macOS: spinner for background work or little space, without a label. iOS, iPadOS: pulling down to refresh
  (`UIRefreshControl`) comes on top of automatic updates [progress-indicators].
- Feedback strength follows importance: status sits quietly near its item, alerts are for critical news. Use more than
  one channel: color, text, sound, haptics [feedback].
- Warn before data loss that is unexpected and cannot be undone, not when the loss is what people asked for. Confirm
  success only for significant actions. When a command fails, say so and why [feedback].

## Conflicts and gaps in the pages
- watchOS waits: a loading indicator beats a blank screen for a second or two [loading]; avoid indeterminate indicators
  and promise a notification instead [feedback]. State which you chose.
- A description beside an indicator can help, but the macOS part says to avoid one on a spinner [progress-indicators].
- No values for: row height, padding, box size, lockup gaps, chart size, hit target of a mark, list length, or the wait
  before an indicator must show ("a moment or two" [loading]). Never fill these in. tvOS grid gaps: `layout.md`.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Info button that navigates, iOS, iPadOS, visionOS (C) | 0 | lists-and-tables |
| Index plus trailing row controls, same platforms (S) | 0 unless a reason is stated | lists-and-tables |
| Column headings (S) | title-style capitals, no end punctuation | lists-and-tables |
| Lockup sizes in one row, tvOS (S) | equal; no overlap on focus | lockups |
| Chart series told apart by color only (S); no accessibility labels (C) | 0; 0 | charts |
| Activity rings: background; margin; label colors (S, C) | black; ring gap or more; RGB above | activity-rings |
| Status bar over content (S); hidden in code (C) | readable; not permanent | status-bars |
| Refresh control as the only way to update, iOS, iPadOS (C) | 0 | progress-indicators |
| Screen while content loads (S) | not blank | loading |

Only a person can judge: does the chart's message match the data, and is a warning worth its interruption.
