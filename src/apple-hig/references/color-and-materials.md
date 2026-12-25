# Color and materials

Snapshot 2026-12-25. Pages: color, dark-mode, materials, accessibility. A name in brackets is the page a rule comes
from; "(picture)" marks a detail shown only in an image. Contrast by text size: `accessibility-and-motion.md`.

## Color rules (all platforms)
- One color, one meaning. If the brand color marks what can be tapped, static text gets no similar color [color].
- Color is never the only sign of a state, a control or key information: add text, a shape or an icon [color,
  accessibility]. Red with green and blue with orange are the hard pairs [accessibility].
- Prefer system colors: they already have light, dark and increased contrast versions [color]. Apply them through the
  API (`Color`), never as copied numbers: Apple can change the values in any release [color].
- A custom color needs 4 versions: light, dark, and a clearly stronger increased contrast one for each. An app with only
  one appearance still supplies light and dark, because Liquid Glass adapts [color].
- Semantic colors keep their role: no separator color on text, no secondary label color as a background [color].
- The meaning of a color changes by culture: a rising stock is green in English, red in Chinese (picture) [color].
- If people pick colors, prefer the system picker (`ColorPicker`) [color].
- Test in sunlight and dim light, with True Tone, in P3 and sRGB; tvOS on several TV brands [color].

RGB values of the 12 system colors and 6 grays, each in 4 versions: `data/hig-values.json`, key `color`. Use them to
recognize or mock up a color, not in shipped code. visionOS uses the default dark values [color].

## Semantic colors
iOS, iPadOS backgrounds: the grouped set is for grouped table views, the system set for the rest, in general [color].

| Level | System set | Grouped set | Use [color] |
|---|---|---|---|
| Primary | `systemBackground` | `systemGroupedBackground` | the whole view |
| Secondary | `secondarySystemBackground` | `secondarySystemGroupedBackground` | a group inside the view |
| Tertiary | `tertiarySystemBackground` | `tertiarySystemGroupedBackground` | a group inside a secondary element |

- iOS, iPadOS text: `label`, `secondaryLabel`, `tertiaryLabel`, `quaternaryLabel` by importance; `placeholderText`;
  `link`. Lines: `separator` lets content show through, `opaqueSeparator` does not [color].

macOS has 35 dynamic colors; the ones that decide most cases [color]:
- Text by importance: `labelColor`, `secondaryLabelColor`, `tertiaryLabelColor`, `quaternaryLabelColor`. In documents:
  `textColor` on `textBackgroundColor`, with `underPageBackgroundColor` behind the page [color].
- Surfaces: `windowBackgroundColor`; `controlBackgroundColor` for a large element such as a table;
  `alternatingContentBackgroundColors` for row stripes. Lines: `separatorColor`, `gridColor` [color].
- Controls: `controlColor` with `controlTextColor`, or `disabledControlTextColor` when unavailable; focus ring
  `keyboardFocusIndicatorColor`; `controlAccentColor` is the accent the person chose [color].
- Selection: `selectedContentBackgroundColor`; in a non-key window `unemphasizedSelectedContentBackgroundColor`.
- macOS accent: your accent color shows only while the person's setting is multicolor. Any other choice replaces it on
  buttons, selections and sidebar icons, except icons with a fixed color that has a meaning [color].

## Dark Mode (iOS, iPadOS, macOS, tvOS)
- visionOS and watchOS have no Dark Mode [dark-mode].
- Follow the system setting; avoid a switch of your own. It can change while the app runs [dark-mode].
- Dark only is for rare cases, such as immersive media viewing [dark-mode].
- Dark colors are not simple inversions. Put custom colors in the asset catalog as a Color Set [dark-mode].
- Contrast is at least 4.5:1; aim for 7:1 with custom colors, most of all in small text [dark-mode].
- Test dark with Increase Contrast and Reduce Transparency, each alone and both together: dark text on a dark background
  can get worse, not better [dark-mode].
- iOS, iPadOS: the system has dim **base** and brighter **elevated** backgrounds and changes to elevated for popovers,
  sheets and side by side windows. A custom background can hide that difference [dark-mode].
- Images: slightly darken one with a white background. Use one asset if it works in both appearances, otherwise two
  under one name. An icon may need an outline in one appearance only. Prefer SF Symbols [dark-mode].
- Text: system label colors and system text views, not text you draw yourself [dark-mode].
- macOS: with the graphite accent, windows take a tint from the desktop picture. A custom part with a visible background
  may be partly transparent, but only in a neutral state without color [dark-mode].

## Liquid Glass
A layer for controls and navigation that floats above the content [materials].

| Where | Liquid Glass? |
|---|---|
| Bars, sidebars, other navigation and controls | yes; standard components get it by themselves [materials, color] |
| Your own control | sparingly: only the most important functions (`glassEffect(_:in:)`) [materials] |
| Content layer, app background | no: use a standard material [materials] |
| Slider or toggle in the content | only while a person operates it [materials] |
| tvOS | navigation, Top Shelf, Control Center; image views and buttons when they get focus [materials] |
| visionOS windows | generally a system material called glass, which you cannot modify [materials] |

**Regular or clear** (all rules here: [materials])

| | Regular | Clear |
|---|---|---|
| Effect | blurs the background and adjusts its brightness | very see-through |
| Use when | background may hurt legibility; much text: alerts, sidebars, popovers | over photos, video, rich media |
| Avoid when | rich media below should stay prominent | the background is not visually rich |
| Dimming, bright content | none named | consider a dark layer at 35% opacity |
| Dimming, dark content or AVKit controls | none named | not needed |

- Both change with system settings (glass look, less transparency, more contrast): test with them on [materials].

**Color on it** (all rules here: [color])
- Glass has no color of its own. Bars turn light or dark with the content below, and their symbols and text are
  one-color by default. Larger parts such as sidebars are more opaque.
- Use color for a primary action or a status only. For the primary action, color the background, not the symbol or text
  (the Done button does this). Do not color the background of several controls.
- Colorful content: one-color bars, or an accent that stands out. Plain content: the brand color works as accent.
- Content that scrolls below may clash for a moment; the resting state, such as the top of the list, must be legible.

## Standard materials (content layer)
Choose by purpose, never by the tint it seems to give: settings change the look. Thicker gives text better contrast;
thinner keeps the background in mind. Put vibrant system colors on top, not plain grays such as `systemGray3` (picture).
All rules and the table: [materials].

| Platform | Materials and use |
|---|---|
| iOS, iPadOS | ultra-thin, thin, regular (default), thick |
| macOS | materials with named purposes: `NSVisualEffectView.Material`; test when vibrancy helps |
| macOS blending | behind the window or within it: `NSVisualEffectView.BlendingMode` |
| tvOS, full screen (consider) | `ultraThin` for a light scheme |
| tvOS, overlays (consider) | `thin` for a light scheme, `thick` for a dark one, `regular`: no scheme named |
| visionOS | thin: buttons, selected items. Regular: sections such as a sidebar. Thick: dark element on regular |
| watchOS | keep the default material behind modal sheets; it helps people see where they are |

- iOS, iPadOS vibrancy: 4 label levels, 3 fill levels, 1 separator. In general avoid
  `UIVibrancyEffectStyle.quaternaryLabel` on thin and ultra-thin: contrast is too low [materials].
- visionOS vibrancy: `UIVibrancyEffectStyle.label` for normal text, `UIVibrancyEffectStyle.secondaryLabel` for footnotes
  and subtitles, `UIVibrancyEffectStyle.tertiaryLabel` for inactive items that need little legibility [materials].

## Platform notes and images
- tvOS: consider a small palette that fits the logo. Show focus with scale and motion, not color alone [color].
- visionOS: little color on glass; put it in bold text and large areas. Prefer see-through windows to opaque ones
  [color, materials]. In full immersion avoid a bright object on a very dark background, above all if it moves [color].
- watchOS: a background color must tell something; avoid it full screen in views that stay on for long, such as a
  workout. Complications must also work in one tint [color].
- Images: embed a color profile; sRGB is accurate on most displays. For wide color, where it fits: Display P3, 16 bits
  per channel, PNG. Give separate P3 and sRGB versions if close colors merge or gradients clip on sRGB [color].

## Conflicts and gaps in the pages
- Contrast: 4.5:1 at minimum for all text [dark-mode]; 3:1 is enough for 18 pt or bold [accessibility]. 4.5:1
  satisfies both. Between 3:1 and 4.5:1, large or bold text is a remark, not a fault.
- Color on glass: emphasis goes on the background, not on symbols [color], yet the system's selected tab has a blue
  symbol and label (picture) [color]. Treat the selected tab as a normal exception.
- No page gives: RGB of semantic colors (labels, backgrounds, separators, fills) or of base and elevated; blur, opacity
  or corner radius of a material; how to measure contrast on glass; OS versions for Liquid Glass; whether watchOS
  controls use it. Never fill these in. No page names a Flutter API: check Flutter code for the same behavior.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Hard-coded copies of system color values (C) | 0 | color, dark-mode |
| Custom colors (C) | light, dark and increased contrast of each: 4 versions | color |
| Text contrast in light and in dark (S) | 4.5:1; 3:1 for 18 pt or bold is a remark | dark-mode, accessibility |
| Own appearance setting in the app (S, C) | none, or a stated reason | dark-mode |
| State, link or error shown by color only (S) | 0 | color, accessibility |
| Semantic color in another role, such as a separator color on text (C) | 0 | color |
| Liquid Glass in the content layer (S, C) | 0, except an active slider or toggle, or tvOS focus | materials |
| Controls with a colored glass background in one view (S) | 1 at most, the primary action | color |
| Clear glass (S, C) | only over rich media; over bright media a dimming layer or a stated reason | materials |
| Quaternary label on thin or ultra-thin material, iOS, iPadOS (C) | 0, or a stated reason | materials |
| Opaque window background, visionOS (S, C) | 0, or a stated reason | materials |
| Default sheet material removed, watchOS (C) | 0 | materials |
| Images without a color profile (C) | 0 | color |

Only a person can judge: does the color carry the right meaning and mood, also in other cultures; does glass draw the
eye to the content; does the app hold up in sunlight; is a dark-only look justified.
