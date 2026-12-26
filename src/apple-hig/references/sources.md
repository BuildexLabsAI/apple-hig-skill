# Sources and refresh

Everything here comes from Apple's Human Interface Guidelines, <https://developer.apple.com/design/human-interface-guidelines>,
read on 2026-12-25: all 173 pages, from the data files behind the website
(`https://developer.apple.com/tutorials/data/design/human-interface-guidelines/<page>.json`). The data files hold the
tabs and platform sections that the website shows only after a click.

- **Our words, Apple's numbers.** Apple's text and pictures are Apple's: the skill holds digests and values, never the
  pages. The page name in brackets after a rule is the last part of its address.
- **`data/hig-values.json`** is written by a script from the tables on typography, color, layout and accessibility.
  Nothing in it is typed by hand.
- **Technologies** (Apple Pay, Siri and so on) are an index only: read those pages live.
- **Not in the HIG:** 3:1 for icons is WCAG 1.4.11. SwiftUI and UIKit names that the pages do not mention come from the
  iOS SDK. Flutter names come from the Flutter SDK.
- Apple's own design files (Apple Design Resources) hold sizes that the pages leave out, such as bars and margins. They
  were not read.

## When to refresh
Apple updates the pages mostly in June, at its developer conference, and again in September. A page ends with its own
change log: `hig_page.py <page> --refresh` shows it.

In the repository, `scripts/snapshot.py` fetches every page, `scripts/extract_values.py` writes the values again and
stops when a table has changed shape, and the tests name every number in these files that no longer stands on its page.
