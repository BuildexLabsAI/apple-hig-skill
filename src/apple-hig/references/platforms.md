# Platforms, games and immersive experiences

Snapshot 2026-12-25. Pages: designing-for-ios, designing-for-macos, designing-for-tvos, designing-for-visionos,
designing-for-watchos, designing-for-games, immersive-experiences. A name in brackets is the page a rule comes from;
"(picture)" marks a detail the page shows only in an image. iPadOS and iPhone Duo: `layout.md`. Gestures, keys,
controllers and other input: `inputs.md`.

## The platforms side by side
Each row comes from that platform's own page: [designing-for-ios], [designing-for-macos], [designing-for-tvos],
[designing-for-visionos], [designing-for-watchos].

| Platform | Distance | Main inputs | A visit lasts | System features to plan for |
|---|---|---|---|---|
| iOS | 1–2 feet at most | touch, virtual keyboard, voice | 1–2 minutes, or an hour and more | widgets, Home Screen quick actions, Spotlight, Shortcuts, activity views |
| macOS | not given; at a desk | keyboard and pointing device; touch is brief | minutes to several hours | menu bar, file management, full screen, Dock menus |
| tvOS | often 8 feet or more | remote, game controller, voice, apps on other devices | often hours | TV app, SharePlay, Top Shelf, TV provider accounts |
| visionOS | content comes to the person | eyes plus an indirect gesture; direct touch | not given | Shared Space, Full Space, passthrough, Spatial Audio |
| watchOS | 1 foot at most | Digital Crown, touch, Action button, Siri | under a minute | complications, notifications, Always On, watch faces |

## What each platform asks of a design

**iOS** — all: [designing-for-ios]
- Few controls on screen; secondary details and actions stay easy to find with little interaction.
- Adapts to orientation, Dark Mode and Dynamic Type.
- The middle and bottom of the display are easiest to reach. So a swipe goes back, and a swipe on a list row starts
  its actions.
- With permission, use what the device knows (payment, biometrics, location) instead of asking people to type.

**macOS** — all: [designing-for-macos]
- Use the large display: more content, fewer nested levels, fewer modal views, at a density that is still easy to read.
- People resize, hide, show and move windows. Support full screen.
- The menu bar gives access to every command (`menus.md`). Shortcuts make keyboard-only work possible (`inputs.md`).
- Allow exact selection and editing with the pointer.
- Touch display (guidance added October 28, 2026): larger tap targets and controls that expand on touch, with the
  control size and density unchanged (`inputs.md`).
- Let people customize toolbars, the views in a window, and colors and fonts.

**tvOS** — all: [designing-for-tvos]
- Everything works through focus: the system lifts and enlarges the item people are on (`inputs.md`).
- Artwork runs edge to edge; motion is subtle and fluid; everything is legible from across the room.
- Several people share the TV: sign-in is easy and rare, shared sign-in works, the profile follows the current viewer.

**visionOS** — all: [designing-for-visionos]
- Standard tasks go in a standard window with familiar controls. For each key moment, pick the lowest level of immersion
  that suits it.
- Content sits in the field of view, placed relative to the head. Nobody has to turn or move to reach it.
- Gestures work with the hands in the lap or at the sides. Direct touch: only for near content and short use.
- No motion that is overwhelming, jarring, too fast or without a still frame of reference.
- Safety: not for use while driving or near stairs, streets or balconies; for people aged 13 or older.

**watchOS** — all: [designing-for-watchos]
- One glanceable screen, a gesture or two per task. Shallow hierarchy; the Digital Crown moves vertically.
- People often use complications, notifications and Siri more than the app itself. The app still works on its own and
  adds detail and functions to them.
- Show what matters now or very soon, from on-device data. A background color can carry supporting information;
  materials show hierarchy.

## Games

### First minutes (all platforms)
- Playable as soon as the install ends: as much content as possible in the first download, which takes 30 minutes or
  less. The rest loads in the background [designing-for-games].
- Good defaults from the device: resolution, paired controllers, accessibility settings [designing-for-games].
- Teach inside play. A written tutorial is a reference, never a gate [designing-for-games].
- Ask for a permission in the scene that needs it; ask for a rating only after real play time [designing-for-games].

### Display
- Text and button sizes: the table in `accessibility-and-motion.md`; [designing-for-games] prints the same values.
- Graphics independent of resolution, or matched to the device's resolution. visionOS: prefer vector art
  [designing-for-games].
- In-game menus stay legible and cover nothing at ratios such as 16:10, 19.5:9 and 4:3, and in both orientations on
  iPhone and iPad if you support them. Relative constraints; a fixed layout for one device only when it is needed
  [designing-for-games].
- Stay inside the safe areas: rounded corners, camera housing. Design for full screen; in visionOS, for a Full Space
  [designing-for-games].

### Input
All from [designing-for-games]. Every platform but watchOS supports physical controllers, and a controller is never the
only way to play, except where `inputs.md` says that it can be required.

| Platform | Default | Also |
|---|---|---|
| iOS | touch | game controller |
| iPadOS | touch | Apple Pencil, game controller, keyboard, mouse, trackpad |
| macOS | mouse, trackpad, keyboard | touch, game controller |
| tvOS | remote | game controller, keyboard, mouse, trackpad |
| visionOS | "touch": eyes and hands, indirect and direct | game controller, keyboard, mouse, trackpad, spatial controller |
| watchOS | touch | – |

### Everyone can play (all platforms)
- No key detail through color alone; cutscenes have descriptive subtitles or another way to read them
  [designing-for-games].
- Players can change text size, control mapping, motion intensity and sound balance [designing-for-games].
- Avatars, names and descriptions cover many kinds of people. Check stories and enemies for stereotypes
  [designing-for-games].
- Worth adopting: Game Center (all platforms), GameSave for going on on another device, Core Haptics (iOS, iPadOS, tvOS,
  visionOS), Spatial Audio [designing-for-games].

## Immersive experiences (visionOS only)
All rules in this part: [immersive-experiences].

| Choice | What people see | Use when | Boundary |
|---|---|---|---|
| Shared Space | your windows and volumes beside other apps | the normal start | – |
| Dimmed passthrough (`SurroundingsEffect`) | surroundings dimmed or tinted, black by default | attention on your content without hiding the rest | – |
| Full Space, `mixed` | your 3D content in the real room; other apps hidden | content joins the room, or people may move about | none; content turns half see-through near a real object |
| Full Space, `progressive` | your environment replaces part of the room; the Digital Crown sets how much, 120 to 360 degrees unless you give a range; portrait or landscape | people want to stay partly in the room | about 1.5 m from the head's first position |
| Full Space, `full` | a 360-degree environment, no passthrough | a meaningful moment that gains from another place | about 1.5 m, same |

- Near the 1.5 m boundary everything fades to passthrough; past it only the app's icon is left. If people may walk that
  far, stay in `mixed` or go back to it.
- Start in the Shared Space or in `mixed`. People choose when to go deeper.
- Entering and leaving: a clear button for each, never only the system's controls. The exit button says whether it goes
  back to the earlier view or quits. If it quits, consider offering pause or save first.
- Transitions are gentle, and the eye can follow them. Guide attention with subtle cues first.
- Tinted passthrough (visionOS 2 and later): subtle, not bright or dramatic.
- Nobody has to move: bring the object to the person. In `mixed`, do not block much of the room; if you must, use
  `progressive` or `full`.
- Room data and hand positions need permission (ARKit, `SceneReconstructionProvider`).
- Virtual hands (with permission): familiar shape and gestures, not much larger than real hands. When tracking drops,
  fade them out and show the real hands; never let them freeze.

**Your own environment** — a ground plane mesh, always. A wide space, not a small one. Little movement and contrast, and
never much movement at the edge of view. In general no flat 360-degree image: use meshes with lighting. Few repeated
assets, sound without obvious loops; lower or stop the soundscape when people play other audio.

## Conflicts and gaps in the pages
- iOS button size: "at least 44x44 pt" in the text, 28x28 pt as the minimum in the table below it [designing-for-games].
  Under 44 is a remark, under 28 a fault.
- visionOS default input is "touch" in the table, eyes and hands in the text [designing-for-games].
- tvOS lists mouse and trackpad for games [designing-for-games]; [pointing-devices] says tvOS has no pointing devices.
- These pages give no value for: viewing distance on Mac and Vision Pro, information density, number of controls on
  screen, how strong a tint may be, how fast a transition runs. Never fill these in. No page names a Flutter API.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| iOS: swipe to go back (C); Dark Mode, both orientations, large text (S) | works; nothing broken | designing-for-ios |
| macOS: commands missing from the menu bar (S, C); full screen (C) | 0; supported | designing-for-macos |
| tvOS: sign-in at every start (S, C) | no | designing-for-tvos |
| visionOS: first view (C) | Shared Space or `mixed` preferred, else a stated reason | immersive-experiences |
| visionOS: immersion with its own enter and exit controls (S, C) | both, exit names its result | immersive-experiences |
| visionOS: own environment without a ground plane mesh (C) | 0 | immersive-experiences |
| watchOS: main task on one screen (S); the app has its own functions beyond notifications and complications (S) | yes; yes | designing-for-watchos |
| Game: first download (C); in-game menus at 16:10, 19.5:9, 4:3 (S) | 30 minutes or less; 0 cut or covering | designing-for-games |
| Game: playable with the platform's default input (C); settings for text, mapping, motion, sound (S) | yes; all four | designing-for-games |

Only a person can judge: does the app feel at home on the device; does a moment earn its immersion; is an environment
comfortable to be in; does a tutorial teach; is a character a stereotype.
