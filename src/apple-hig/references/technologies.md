# Apple technologies: which page to read

Snapshot 2026-12-25. An index, not the rules: these 29 pages matter only when an app uses the technology, and some
carry branding and legal rules that must be read word for word. When a screen touches one, read the whole page first:

```bash
python3 <skill>/scripts/hig_page.py <page>
```

| The app uses | Page | Read it before you design |
|---|---|---|
| Card payments for goods and services | `apple-pay` | the payment button, the payment sheet, where the mark may stand |
| Digital goods, subscriptions | `apple-in-app-purchase` | the store screen, prices, subscription terms, offers, refund help |
| Taking contactless payments as a merchant | `tap-to-pay-on-iphone` | the checkout flow, education screens, results |
| Passes, tickets, keys, order tracking | `wallet` | pass layouts and image sizes, the Add to Wallet button |
| Checking a person's ID on an iPhone | `id-verifier` | the two kinds of request, the button that starts one |
| Sign-in with an Apple account | `sign-in-with-apple` | button sizes, colors, corner, the order of sign-in options |
| Siri, Shortcuts, app intents | `siri` | terms for actions, spoken and shown answers, errors, what is reserved for Siri |
| Generated text or pictures | `generative-ai` | disclosure, privacy, inputs, wrong or harmful results |
| On-device or server models behind a feature | `machine-learning` | confidence, corrections, feedback, limits |
| Health data | `healthkit` | permission, the Health icon, activity rings |
| Research studies | `researchkit` | consent, onboarding, surveys |
| Care plans | `carekit` | tasks, charts, contacts |
| Home accessories | `homekit` | names for rooms and scenes, setup, the Home icon |
| Maps inside the app | `maps` | custom information, place cards, indoor maps |
| Cameras with virtual objects | `augmented-reality` | coaching, placement, the AR badge |
| Shared sessions in FaceTime | `shareplay` | starting, joining and leaving; seats and views in visionOS |
| A small part of the app without install | `app-clips` | the App Clip card, the codes and how to print them |
| Messages apps and stickers | `imessage-apps-and-stickers` | icon and sticker sizes |
| Games with friends, achievements, leaderboards | `game-center` | the access point, artwork sizes |
| Streaming to a TV or speaker | `airplay` | the AirPlay icon and its wording |
| Driving | `carplay` | what may show on the car's display |
| Tags read by the phone | `nfc` | the scan sheet's wording |
| Music recognition | `shazamkit` | when the microphone may listen |
| Live Photos | `live-photos` | the badge, editing, sharing |
| Extensions inside Photos | `photo-editing` | no second toolbar, preview, asking before edits are lost |
| Documents and state across devices | `icloud` | what syncs, conflicts, deleting, no connection |
| An iPad app on the Mac | `mac-catalyst` | what must change: navigation, sizes, menus |
| A screen that stays lit | `always-on` | see `widgets-and-live-activities.md` first |
| Screen reader support | `voiceover` | see `accessibility-and-motion.md` first |

- A technology's button, badge or icon is Apple's: use the official asset and size from the page, never a drawn copy.
- Not in the table: search all pages with `python3 <skill>/scripts/hig_page.py --search "<words>"`.
- An audit of a screen with one of these: list the page's own rules as checks and say the page was read, with the date.
