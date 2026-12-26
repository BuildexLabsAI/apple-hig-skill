# The SwiftUI prototype

A small app for iPhone and iPad with the real system components, so what people see is what the system does.

## Make it
```bash
python3 <skill>/scripts/prototype.py <brand.json> --out <project>/<folder>
```
It writes an Xcode project with example screens, the brand's color sets, `Brand.swift` and `colors-report.md`. Running
it again refreshes the colors and `Brand.swift` and leaves the screens alone; `--force` replaces everything.

The template needs iOS 26 or later. It has a tab bar that can become a sidebar, a list with a detail (one column on a
phone, two on a wide iPad), a sheet with a form, search, and empty states.

## Write the screens
- New Swift files inside `Prototype/` join the build by themselves. `RootView.swift` holds the tabs.
- Follow `platform-swiftui.md`. Text styles, semantic colors and standard spacing; no fixed sizes for text.
- Give every icon-only button a title: `Button("Add Note", systemImage: "plus")` shows the symbol in a toolbar and
  keeps the name for VoiceOver.
- The brand's `font_design` reaches the content. Navigation titles stay in SF Pro, because the system draws them.
- Sample content is marked as sample. List every placeholder in the hand-over.
- Build the states of the screen plan too: empty, loading, error.
- Add each tab to the `Place` list: a launch argument then opens it, `-screen saved`.

## Run it and look
With the host's simulator tools if there are any, or:

```bash
xcodebuild -project <folder>/Prototype.xcodeproj -scheme Prototype -destination 'platform=iOS Simulator,name=<device>' -derivedDataPath <build> build
xcrun simctl boot "<device>"
xcrun simctl install booted <build>/Build/Products/Debug-iphonesimulator/Prototype.app
xcrun simctl launch booted <bundle id> -screen saved
xcrun simctl io booted screenshot <file>.png
```

`xcrun simctl list devices available` shows the devices. Look at each screen in the states of `pipeline-audit.md`,
section 2, and tap through the main task from start to end.

## Check it before showing it
1. `audit_code.py <folder> --out <dir>`: 0 Broken.
2. `colors-report.md`: no FAIL.
3. Screenshots, light and dark, default and largest text, taken after the app has drawn itself: nothing cut, nothing covered; measure pale text with
   `audit_image.py`.
4. VoiceOver names: the simulator's accessibility tree, or the Accessibility Inspector in Xcode.

If the build tools cannot run where you work, say that the prototype was not run and give the user the command.

## Hand it over
Screenshots for a quick look; the project folder to run in Xcode. On a real iPhone it needs the user's own Apple
account for signing, which is their step.
