# The rules in a Flutter app on iPhone and iPad

Checked 2026-12-25 against the Flutter 3.44.1 SDK source. The HIG names no Flutter API: every mapping here is ours. The
rules are the same as in SwiftUI; the difference is that Flutter draws its own controls, so nothing comes for free.

## What to use

| Need | Widget | Note |
|---|---|---|
| Switch, checkbox, radio, slider, spinner, refresh, alert | the `.adaptive` constructors, such as `Switch.adaptive`, `AlertDialog.adaptive` | the iPhone look on iPhone |
| Tab bar | `CupertinoTabScaffold`, `CupertinoTabBar` | |
| Navigation bar, page change | `CupertinoSliverNavigationBar`, `CupertinoPageRoute` | brings the swipe back from the edge |
| Sheet | `showCupertinoSheet` | |
| Action sheet, context menu | `CupertinoActionSheet`, `CupertinoContextMenu` | |
| Lists in groups | `CupertinoListSection`, `CupertinoListTile` | |
| Search field, segmented control, date picker | `CupertinoSearchTextField`, `CupertinoSlidingSegmentedControl`, `CupertinoDatePicker` | |
| Colors that adapt | `CupertinoColors.label`, `CupertinoDynamicColor` | light, dark and high contrast |

- **Liquid Glass:** the 3.44.1 Cupertino library has none; a text search of its source finds no mention. A blur
  that imitates it is a picture of glass, not the system's. Say so, and let the owner choose: plain Cupertino bars, or
  native bars through a platform view.
- **Two looks from one code:** switch on `Theme.of(context).platform`, for navigation and controls, not for content.

## What to check by hand

| Rule | In Flutter |
|---|---|
| Text follows the person's size | keep `MediaQuery.textScalerOf`; never `TextScaler.noScaling`; no fixed heights around text; no `FittedBox` around text |
| Bold Text | `MediaQuery.boldTextOf` |
| Reduce Motion | iPhone sets `accessibilityFeatures.reduceMotion`, not `disableAnimations`: read both, or pass the first on as the second once at the app's root |
| Increase Contrast | `MediaQuery.highContrastOf` |
| Names for VoiceOver | `tooltip` on `IconButton`; `Semantics(label:)` on anything drawn; a slider needs `MergeSemantics` around the label and the slider, and `semanticFormatterCallback` for its value |
| Control size | padded tap targets; the HIG's default is in `accessibility-and-motion.md` |
| Right to left | `EdgeInsetsDirectional`, `AlignmentDirectional`, `TextAlign.start` |
| Wide windows | `LayoutBuilder` or the window's width, not the device or orientation |
| Safe areas | `SafeArea` for content; backgrounds run to the edge |

Flutter's own test checks the rendered widgets: `meetsGuideline(iOSTapTargetGuideline)`,
`meetsGuideline(labeledTapTargetGuideline)` and `meetsGuideline(textContrastGuideline)`.

`audit_code.py` reads Dart files too. It lists a plain Material `Switch` or `AlertDialog` under Differs: fine in an app
that keeps one look everywhere on purpose, when that is a written decision.
