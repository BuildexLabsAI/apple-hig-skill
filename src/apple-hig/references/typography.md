# Typography

Snapshot 2026-12-25. Pages: typography. Every rule, number and table below comes from it; [typography] is repeated so
that a line can be quoted alone. "(picture)" marks a detail the page shows only in an image.

## Smallest and default sizes
For system and custom fonts alike. A thin custom font needs more than these sizes [typography].

| Platform [typography] | Default | Minimum | System font | New York (NY) |
|---|---|---|---|---|
| iOS, iPadOS | 17 pt | 11 pt | SF Pro | available |
| macOS | 13 pt | 10 pt | SF Pro | Mac Catalyst apps |
| tvOS | 29 pt | 23 pt | SF Pro | available |
| visionOS | 17 pt | 12 pt | SF Pro | available, but you set the type styles yourself |
| watchOS | 16 pt | 12 pt | SF Compact; SF Compact Rounded in complications | available |

- Text hard to read in a test: make it larger, raise the contrast, or take a typeface made for legibility. Game text is
  tested on every platform the game runs on; labels over a scene get a filled shape behind them (picture) [typography].
- In general use Regular, Medium, Semibold or Bold. Ultralight, Thin and Light are hard to see, most of all when small
  [typography].

## Hierarchy (all platforms)
- Build levels with weight, size and color. The levels must stay distinct when people change the text size [typography].
- Few typefaces, also in a heavily styled interface. The page gives no maximum number [typography].
- Larger text is for the content people came to read. Tab titles, or short-lived numbers in a game, need not grow with
  it [typography].

## Text styles
A text style sets weight, size and leading together, and scales with the system's text size [typography]. Values:
`src/apple-hig/data/hig-values.json`, under `type`.

| Key under `type` | What it holds [typography] |
|---|---|
| ios | iOS and iPadOS, seven sizes from xSmall to xxxLarge; Large is the default |
| ios_accessibility | iOS and iPadOS, AX1 to AX5; Body goes from 17 pt at Large to 53 pt at AX5 |
| macos, tvos | one fixed set each |
| watchos | six sizes; the default depends on the case: Small, Large or xLarge |
| watchos_accessibility | AX1 to AX3 |

- Consider the built-in styles first: with the system fonts they bring Dynamic Type and the larger accessibility sizes,
  where the platform has them [typography].
- One more level of hierarchy: the bold trait, `bold()` in SwiftUI or `traitBold` in UIKit (`UIFontDescriptor`). The
  emphasized weight is not always Bold: it can be medium, semibold, bold or heavy, listed per style [typography].
- Names differ by platform: Subhead on iOS, Subheadline on macOS, Subtitle 1 on tvOS, Footnote 1 and 2 on watchOS
  [typography].

| Leading [typography] | Use when |
|---|---|
| Loose | wide columns or long passages |
| Tight | a few lines where height is limited, such as a list row |
| Never tight | three lines or more, even where height is limited |

API for leading: `leading(_:)` [typography].

## System fonts
- Reach them through `Font.Design`: `Font.Design.default` is the system font, `Font.Design.serif` is New York. Never
  bundle system font files in the app [typography].
- Rounded versions, to go with soft or round shapes: SF Pro and SF Compact, and the Arabic, Hebrew, Georgian and
  Armenian families. SF Mono has no rounded form in the list. SF has Condensed and Expanded widths [typography].
- Optical size is automatic. Pick a Text or Display cut only when a design tool lacks full variable font support
  [typography].
- Tracking: a running app adjusts it by itself. Set it by hand only in a mockup, from `tracking` in `hig-values.json`.
  iOS, iPadOS and visionOS share the SF Pro, SF Pro Rounded and New York tables; macOS, tvOS and watchOS have their own
  [typography].
- SF Symbols come in the same weights as SF, so a symbol can match the text beside it [typography]. See
  `icons-and-images.md`.

## Custom fonts (all platforms)
- They keep to the minimum sizes above and must do two things system fonts do alone: follow Dynamic Type where the
  platform has it, and react to Bold Text [typography].
- Unity games: Apple's Unity plug-ins bring Dynamic Type; if they do not fit, let players change text size another way
  [typography].
- Which text may use a brand font: see Branding in `icons-and-images.md`.

## Dynamic Type (iOS, iPadOS, tvOS, visionOS, watchOS)
macOS does not support it [typography].

| When text grows | Do this [typography] |
|---|---|
| Any layout | check all sizes; text and glyphs stay legible |
| Icons that carry meaning | grow too; SF Symbols do so by themselves |
| Long labels | as many lines as needed (`numberOfLines`) |
| Amount of text shown | in general, as much at the largest accessibility size as at the largest standard size |
| Text in a scrolling area | do not cut it, unless people can open the full text in another view |
| Text beside a glyph or timestamp | consider stacking: text above, the rest below (`isAccessibilityCategory`) |
| Several text columns | use fewer |
| Order of the view | the main elements stay near the top at every size |

Test on iPhone and iPad with Settings > Accessibility > Display & Text Size > Larger Text, with Larger Accessibility
Text Sizes on [typography].

## macOS
To match text in standard controls, use the system's font variants when needed [typography]:

| Text | API | Text | API |
|---|---|---|---|
| Control content | `controlContentFont(ofSize:)` | Title | `titleBarFont(ofSize:)` |
| Label | `labelFont(ofSize:)` | Tool tips | `toolTipsFont(ofSize:)` |
| Menu | `menuFont(ofSize:)` | Document text | `userFont(ofSize:)` |
| Menu bar | `menuBarFont(ofSize:)` | Monospaced document text | `userFixedPitchFont(ofSize:)` |
| Message | `messageFont(ofSize:)` | Bold system font | `boldSystemFont(ofSize:)` |
| Palette | `paletteFont(ofSize:)` | System font | `systemFont(ofSize:)` |

## visionOS
- In general keep text people must read flat; a little 3D text is decoration [typography].
- Body and title styles are bolder than elsewhere. Extra Large Title 1 and Extra Large Title 2 are for wide, editorial
  layouts [typography].
- Text is white by default, for contrast with the system material. Test any other color in many contexts [typography].
- Text with no background: consider bold, and generally no shadow [typography].
- A label tied to a point in space generally turns to face the wearer (billboarding) [typography].
- Test legibility at several scales, not only at full scale [typography].

## Conflicts and gaps in the pages
- watchOS: the minimum is 12 pt, but the page's own styles go lower: Footnote 1 is 11 pt at xSmall; Footnote 2 is 10 pt
  at xSmall and 11 pt at Small, the default on 38 mm. Do not report a system style at these sizes [typography].
- watchOS: the default is 16 pt, but Body is 15, 16 or 17 pt depending on the case [typography].
- tvOS is listed as having Dynamic Type, but the page gives one fixed set of sizes. visionOS has it too, and the page
  gives no size table and no values for Extra Large Title 1 and 2 [typography].
- New York on macOS is said to be for Mac Catalyst, yet `Font.Design` is said to reach all system fonts [typography].
- Odd values, copied as they are: watchOS AX1 Title 2 has 41 pt leading for 34 pt text, far more than its neighbors; SF
  Pro tracking at 52 and 53 pt is swapped between the iOS table and the macOS and tvOS tables [typography].
- Not on the page: line length, paragraph spacing, letter case, number of typefaces, which style goes on which element,
  and contrast ratios (those are in `hig-values.json` under `accessibility`, from the accessibility page).

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Text below the platform's minimum size (C; S only at a known scale) | 0; watchOS system styles excepted | typography |
| System font files bundled in the app (C) | 0 | typography |
| Custom font without Dynamic Type, where the platform has it, or without Bold Text (C) | 0 | typography |
| Largest accessibility text size (S): overlaps; scrolling text cut with no full view | 0; 0 | typography |
| Meaningful icons at the largest text size (S) | larger than at the default size | typography |
| Tight leading on three or more lines (C) | 0 | typography |
| Emphasized form of a system style, in a mockup | weight as listed for that style in `hig-values.json` | typography |
| Mockup tracking for system fonts | equals the table for that font, platform and size | typography |

Soft, report as advice only: Ultralight, Thin or Light weights; fixed sizes instead of text styles; 3D reading text,
shadowed text without a background, or labels that do not turn, in visionOS [typography].

Only a person can judge: is the hierarchy clear at a glance; do the typefaces belong together; is the text comfortable
at its real distance; did the content people care about grow.
