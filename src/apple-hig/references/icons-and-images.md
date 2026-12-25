# Icons, symbols, app icons, images and branding

Snapshot 2026-12-25. Pages: icons, sf-symbols, app-icons, images, image-views, branding. A name in brackets is the page
a rule comes from.

## Which one to use
| Need | Use | Page |
|---|---|---|
| A common action or object in a bar, a menu or text | an SF Symbol | sf-symbols |
| Something SF Symbols lacks | a custom symbol from a similar one's template, or a custom icon | sf-symbols, icons |
| Only show a picture | an image view | image-views |
| A picture people click or tap | a system button that shows it; macOS: an image button | image-views |
| A picture people replace, macOS | an image well (copy, paste, drag, Delete key) | image-views |
| The app's own identity | the app icon; no SF Symbol or look-alike in app icons or logos | sf-symbols |

## Interface icons (all platforms)
- One simple, familiar idea per icon. The whole set, custom and system together, shares size, detail, stroke weight and
  perspective; a visually light icon may be drawn a little larger to balance [icons].
- In general the icon has the weight of the text beside it. A shape that looks off center gets the correction as padding
  in the asset [icons].
- Standard toolbars, tab bars and buttons draw the selected state themselves: supply no second version [icons].
- Letters only when they carry the meaning, and localized. An icon that suggests lines of text gets a flipped version
  for right to left. Prefer gender-neutral figures [icons].
- Custom icons are PDF or SVG with a text label for VoiceOver [icons]. Custom symbols need the label too [sf-symbols].
- Apple hardware: only Apple Design Resources images or the matching SF Symbols [icons]; never redraw or customize them
  [sf-symbols].

Standard symbols; actions with a slash between them share one [icons]:
- Edit: Cut `scissors`, Copy `document.on.document`, Paste `document.on.clipboard`, Done/Save `checkmark`, Cancel/Close
  `xmark`, Delete `trash`, Undo `arrow.uturn.backward`, Redo `arrow.uturn.forward`, Compose `square.and.pencil`,
  Duplicate `plus.square.on.square`, Rename `pencil`, Move to/Folder `folder`, Attach `paperclip`, Add `plus`, More
  `ellipsis`. Select `checkmark.circle`, Deselect `xmark` [icons].
- Other: Search `magnifyingglass`, Find/Replace/Next/Previous `text.page.badge.magnifyingglass`, Filter
  `line.3.horizontal.decrease`, Share/Export `square.and.arrow.up`, Print `printer`, Account/User/Profile
  `person.crop.circle`, Like `hand.thumbsup`, Dislike `hand.thumbsdown`, `alarm`, `archivebox`, `calendar` [icons].
- Text: `bold`, `italic`, `underline`, `textformat.superscript`, `textformat.subscript`, `text.alignleft`,
  `text.aligncenter`, `text.justify`, `text.alignright` [icons].
- Layers: Bring to Front `square.3.layers.3d.top.filled`, Send to Back `square.3.layers.3d.bottom.filled`, Bring Forward
  `square.2.layers.3d.top.filled`, Send Backward `square.2.layers.3d.bottom.filled` [icons].

macOS document icons [icons]: any mix of background fill, center image and short text; without one, macOS combines the
app icon and the file extension. Fill sizes 512, 256, 128, 32 and 16 px, center image 256, 128, 32 and 16 px, each @1x
and @2x. The center image is half the canvas, with a margin of about 10%. Nothing important in the top right corner
(the fold). Consider fewer details in small sizes.

## SF Symbols (all platforms)
Check that symbol and feature exist in the oldest system version you support [sf-symbols]. Table: [sf-symbols].

| Rendering mode | Use when | Variant | Use when |
|---|---|---|---|
| Monochrome | one color is enough | Outline | toolbars, lists, beside text |
| Hierarchical | opacities of one color show depth | Fill | iOS tab bars, swipe actions, accent-color selection |
| Palette | 2+ colors, one per layer, fit a scheme | Slash | something is unavailable |
| Multicolor | the symbol's own colors add meaning | Enclosed | a small symbol must stay legible |

- Often the view picks the variant itself: an iOS tab bar prefers fill, a toolbar takes outline. The automatic setting
  picks the rendering mode; still check that details show at that size and on that background [sf-symbols].
- Nine weights match San Francisco's. Scale (small, medium by default, large) changes emphasis without breaking that
  match. System colors adapt to Dark Mode, vibrancy and accessibility settings [sf-symbols].
- Variable color shows a value that changes, such as volume, never depth. Gradients and Draw On / Draw Off need SF
  Symbols 7 or later; gradients look best large [sf-symbols].
- Animations: Bounce = it happened or is needed; Scale = selected; Pulse, Breathe, Variable color, Rotate = work goes
  on; Replace, Magic Replace (default) = the state changed; Wiggle = look here; Draw = progress or direction. Each
  needs a purpose, and few run at once [sf-symbols].
- Custom symbols: badges and enclosures come from the SF Symbols app's component library; annotate layers, draw whole
  shapes, test every animation preset; negative side margins line up a symbol that a badge made wider [sf-symbols].

## App icons
Supply square or rectangular layers with no mask of your own; the system cuts the shape. Clear and tinted each
have a light and a dark form. Table: [app-icons].

| Platform | Canvas | Shape after mask | Layers | Appearances |
|---|---|---|---|---|
| iOS, iPadOS, macOS | 1024x1024 px | rounded square | background + 1 or more | default, dark, clear, tinted |
| tvOS | 800x480 px | rounded rectangle | 2 to 5 | none |
| visionOS | 1024x1024 px | circle | background + 1 or 2 | none |
| watchOS | 1088x1088 px | circle | background + 1 or more | none |

- iOS, iPadOS, macOS, watchOS: an Icon Composer file controls Liquid Glass and appearances. A flat bitmap is allowed;
  the system then tries to split it in two layers, with no glass on small text and thin lines [app-icons].
- tvOS, visionOS: layers go into an image stack in Xcode [app-icons]. tvOS icons must be layered [images].
- Foreground: vector (SVG, PDF), text as outlines, clear edges, varied opacity; PNG for mesh gradients and raster art.
  Background: solid color or gradient; an imported one is full-bleed and opaque [app-icons].
- The system adds highlights, shadows, bevels, blurs and glows: draw your own only on purpose, and test [app-icons].
- One idea, few shapes, content centered. Avoid photos, screenshots, standard controls, very thin lines, sharp corners;
  no Apple hardware. Text only if essential, not words like "Play" or "New" [app-icons].
- Same design on every platform and in every appearance; the system makes missing appearances. The dark icon builds on
  the light one. Color: sRGB, Gray Gamma 2.2, Display P3 (not visionOS) [app-icons].
- Alternate icons: iOS, iPadOS, tvOS, compatible apps in visionOS; iOS and iPadOS need dark, clear and tinted variants
  of each [app-icons].
- tvOS: safe zone, text on the top layer. visionOS: no fake hole in the background. watchOS: not black [app-icons].

## Images
| Platform | Scale factors [images] | Kind of image | Format [images] |
|---|---|---|---|
| iPadOS, watchOS | @2x | bitmap | PNG, de-interlaced; 8-bit palette if it is enough |
| iOS | @2x and @3x | photo; stereo or spatial photo | JPEG or HEIC; stereo HEIC |
| visionOS; macOS, tvOS | @2x or higher; @1x and @2x | flat art and icons | PDF or SVG |

- Every image has a color profile and is tested on real devices [images]. Text on an image needs contrast; consider a
  text shadow or a background layer. Aim for one frame size in an animated sequence [image-views].
- tvOS layered images: 2 to 5 layers, background opaque or there is an error, text generally in front, essentials in a
  safe zone. Optional but encouraged for focusable images other than the app icon. Runtime `.lcr` files are downloaded,
  never embedded [images].
- visionOS: prefer vector; above @2x add high-quality filtering, above @6x speed may suffer. Spatial photos and scenes
  get their own sheet or window; if one must be inline, leave generous space around it. For text over a spatial photo
  prefer the feathered glass effect (`GlassBackgroundEffect`). A scene can take several seconds to make: show few at
  once [images].
- watchOS: autoscaling PDF drawn at 2x for 40mm and 42mm (100%); 38mm 90%, 41mm 106%, 44mm 110%, 45mm and 49mm 119%. In
  general no transparency, except in complications, menu icons and template images [images].

## Branding (all platforms)
- Brand color on few controls: the primary action, a status badge, the selected tab. For more of it, consider the
  content layer under the Liquid Glass controls [branding].
- Brand font: works well for headlines and subheadings, with system fonts for body and captions [branding].
- Content first: no logo across the app unless it gives context, no branding on the launch screen (consider a welcome
  screen), no Apple trademarks in the app's name or images. Restyled components keep familiar size, place and behavior
  [branding].

## Conflicts and gaps in the pages
- Interface icon format: vector [icons, images], but [image-views] says an icon is typically a bitmap. Use vector.
- App icon format: PNG [icons], but layers, vector where possible, in Icon Composer [app-icons]. Follow app-icons.
- Selected state: standard components draw it [icons]; the fill variant can show it [sf-symbols]. Our reading: choose
  fill yourself only in custom views.
- Text shadow on images [image-views]; feathered glass on spatial photos [images]; generally no shadow for visionOS text
  without a background [typography]. In visionOS, choose the background.
- Document icons: a center image is half the canvas, but a 128 px fill has no 64 px center size listed at @1x [icons].
- [images] sends readers to App icons for the tvOS safe zone and to Layout for more scale factors; neither gives values.
- No values for: icon sizes in bars, the app icon grid (picture only), tvOS app icon scale factors, icon contrast, logo
  size, number of animations. The watchOS scales cover only the sizes listed above. Never fill these in.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Custom icons and symbols without a VoiceOver label (C) | 0 | icons, sf-symbols |
| Custom interface icons in PNG only (C) | 0 | icons |
| SF Symbol in the app icon or logo; redrawn or customized Apple product symbol (S, C) | 0; 0 | sf-symbols |
| Symbol or feature newer than the oldest supported system (C) | 0 | sf-symbols |
| App icon canvas, layer count, own mask (C) | as in the table; no own mask | app-icons |
| Imported app icon background (C); black background, watchOS (S) | opaque, full-bleed; none | app-icons |
| Bitmaps per platform (C); without a color profile (C) | scale factors as in the table; 0 | images |
| tvOS app icon layered; background layer of layered images (C) | yes; opaque | images |
| Clickable image views with own button behavior (C) | 0 | image-views |
| Apple trademarks in the app name or images (S, C) | 0 | branding |

Soft, report as advice only: a common action with another symbol than the standard one, or a selected version supplied
for a standard bar [icons]; more than a few brand-colored controls, or a logo on many screens [branding].

Only a person can judge: is each icon understood; does the set look like one family; is the app icon recognizable small
and in every appearance; does an animation help; is the brand present without crowding the content.
