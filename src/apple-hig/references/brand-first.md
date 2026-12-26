# Brand first, inside Apple's system

The brand shows in color, content, voice, pictures and the app icon. Structure, controls and materials stay the
system's. Page rules: Branding in `icons-and-images.md`, color in `color-and-materials.md`, fonts in `typography.md`.

## Where a brand value goes

| Brand value | Where | Watch |
|---|---|---|
| Main or action color | the accent color (`AccentColor`): buttons, links, selection | readable on both backgrounds; not also on things people cannot tap |
| Background color | the content layer only | bars and controls keep their material; test dark mode |
| Other colors | content: categories, charts, pictures | never the only sign of a meaning; do not reuse system meanings such as red for delete |
| Text color | headings at most; reading text uses the system label colors | contrast in all four looks |
| Typeface | headings, or all text if it stays legible at small sizes | must follow Dynamic Type and Bold Text |
| Corner shape, shadow, borders | content cards | system controls keep their own shape |
| Logo | app icon and, rarely, where it helps | not repeated on every screen or in place of a title |
| Voice | every label and message | clear first |

A brand rule that breaks a minimum (contrast, text size, target) is shown to the owner with the nearest passing value.
Any other conflict: both versions in one picture, one question, and the answer goes to the project's decisions.

## The brand file
`scripts/prototype.py` reads one JSON file; its header lists every field.

```json
{
  "name": "Example",
  "bundle": "com.example.prototype",
  "font_design": "default",
  "colors": {
    "AccentColor": { "light": "#0A5BD3", "dark": "#7FB2FF", "light_high": "#083F92", "dark_high": "#B5D2FF" },
    "BrandGround": { "light": "#FFFFFF", "dark": "#101418" }
  },
  "pairs": [["AccentColor", "BrandGround", 4.5]]
}
```

- Each color needs a light and a dark value; the two for Increase Contrast are optional but wise for text and icons.
- List as a pair every front and back color that meet on a screen: 4.5 for text, 3 for text of 18 pt or more and icons.
  Use 4.5 for small bold text too: Apple's pages disagree about it (`accessibility-and-motion.md`).
  The script measures each pair in all four looks and fails the run when one is too low.
- One brand color rarely works in both modes. Keep the hue and change the lightness; show the owner both.
- White text on the accent color (a prominent button) is a pair too: add a color for it.
- Custom font files: add them to the project yourself, with the license checked.
