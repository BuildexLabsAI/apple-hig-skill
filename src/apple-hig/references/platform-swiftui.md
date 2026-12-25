# The rules in SwiftUI and UIKit

The left column is the rule, with the file that holds it. Every name in the table was
type-checked against the iOS 27.3 SDK for an app that starts at iOS 26.

| Rule | SwiftUI | UIKit |
|---|---|---|
| Text follows the person's size (`typography.md`) | `.font(.body)` | `UIFont.preferredFont(forTextStyle:)`, `adjustsFontForContentSizeCategory` |
| Custom font that scales | `.custom("Name", size: 17, relativeTo: .body)` | `UIFontMetrics` |
| Colors that adapt (`color-and-materials.md`) | `.primary`, `.secondary`, a color set | `UIColor.label`, `.systemBackground` |
| Accent color | `AccentColor` in the asset catalog | `tintColor` |
| Layout by space (`layout.md`) | `horizontalSizeClass` | `traitCollection.horizontalSizeClass` |
| Top level (`navigation-and-search.md`) | `TabView` with `Tab` | `UITabBarController` |
| Tab bar that becomes a sidebar | `.tabViewStyle(.sidebarAdaptable)` | `UITabBarController.mode` |
| List and detail | `NavigationSplitView` | `UISplitViewController` |
| Search | `.searchable(text:)`, `Tab(role: .search)` | `UISearchController` |
| Sheet with heights (`presentation.md`) | `.presentationDetents([.medium, .large])` | `UISheetPresentationController` |
| Confirm a destructive choice | `.confirmationDialog` | `UIAlertController` |
| Cancel and Done in a sheet | `.cancellationAction`, `.confirmationAction` | `UIBarButtonItem` system items |
| Icon-only button with a name (`accessibility-and-motion.md`) | `Button("Add", systemImage: "plus")` | `accessibilityLabel` |
| Reduce Motion | `accessibilityReduceMotion` | `UIAccessibility.isReduceMotionEnabled` |
| Empty state | `ContentUnavailableView` | `UIContentUnavailableConfiguration` |
| Pull to refresh | `.refreshable` | `UIRefreshControl` |
| Leading and trailing | `.leading`, `.trailing` | `leadingAnchor`, `trailingAnchor` |

## Habits that break rules
- `.font(.system(size: 15))` never scales. Use a text style, and `.fontWeight` or `.bold()` for emphasis.
- `UIScreen.main.bounds` and `userInterfaceIdiom` do not tell how much space the app has: a window can be any size.
- A background color on a toolbar or tab bar works against Liquid Glass. Color the content behind it instead.
- `.onTapGesture` on a text or picture is not a button: VoiceOver and keyboards miss it. Use `Button`.
- `.frame(width: 24, height: 24)` on a button also shrinks where people can tap. Size the symbol with a font and give
  the label room, up to the control size in `accessibility-and-motion.md`.
- `.lineLimit(1)` on text people need cuts it at large sizes.
- Glass on content cards: glass is for controls and navigation; use a plain or standard material background.

## Older systems
A component newer than the app's oldest system needs `if #available` and a plain fallback. Check the version in Apple's
developer documentation, not from memory.
