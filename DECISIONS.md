# Decisions

Choices that neither the code nor the git log shows, newest first. One line each:
`YYYY-MM-DD: the decision, and why.`

- 2026-12-26: A Flutter loop that reads only `disableAnimations` is broken unless some file passes iPhone's `reduceMotion` on to it: the engine never sets the first on iPhone, and the first real audit (FORG) showed both cases matter.
- 2026-12-25: Two audit lists, "Broken" and "Differs from the HIG", plus "Not measured": same as the Material 3 skill, so a reader learns one report.
- 2026-12-25: A control under Apple's default size but over the minimum differs, and only one under the minimum is broken: the pages give both numbers and the buttons page repeats only the larger one.
- 2026-12-25: Large or bold text between 3:1 and 4.5:1 differs, not broken: the accessibility page accepts 3:1, the Dark Mode page asks for 4.5:1.
- 2026-12-25: The contrast of a color the system chose goes to "Differs", not to "Broken"; sizes stay judged, because an app can shrink a system control: measured on the prototype, Apple's own secondary text gave 3.8:1 and a placeholder 3.0:1 on iPad, while the accessibility page tells apps to prefer system colors.
- 2026-12-25: The prototype is SwiftUI, not HTML: real system components show Liquid Glass, Dynamic Type and VoiceOver as they are; an HTML copy would only imitate them.
- 2026-12-25: Technology pages (Apple Pay, Siri, Wallet and so on) are an index, not digests: they carry legal and branding rules that must be read live and word for word.
- 2026-12-25: The reference files are digests in our own words with the page after each rule; Apple's text stays out of git because it is Apple's.
- 2026-12-25: The whole HIG in one skill, not only its layout page (the owner's choice): layout rules lean on type, materials, navigation and accessibility.
