# Media and haptics

Snapshot 2026-12-25. Pages: playing-audio, playing-haptics, playing-video, live-viewing-apps, workouts. A name in
brackets is the page a rule comes from; in a heading it covers the whole section. "(picture)" marks a detail the page
shows only in an image.

## Audio [playing-audio]
- Silent mode: only sound people started themselves plays (media, alarms, calls). Effects, key clicks and game music
  stay silent.
- Mix your own levels, never the system volume. Use the system volume view (`MPVolumeView`); it also changes the output
  device. Allow rerouting to other devices unless there is a strong reason not to.
- Headphones in: sound moves over without a break. Headphones out: playback pauses at once.
- Never put important information in sound alone.
- React to outside controls (Control Center, headphones) only when your app plays audio, is clearly about audio, or is
  connected over Bluetooth or AirPlay. Never give a control a new meaning. Consider custom player controls only for
  commands the system lacks.
- After temporary audio, tell other apps they can go on (`notifyOthersOnDeactivation`).

Pick the category (`AVAudioSession.Category`) that disturbs people's own audio least:

| Category | Use when | Obeys silence switch | Mixes with other audio | In background |
|---|---|---|---|---|
| Solo ambient | sound is not essential, other audio stops | yes | no | no |
| Ambient | sound is not essential, other audio goes on | yes | yes | no |
| Playback | sound is the point (audiobook, language course) | no | maybe | can play |
| Record | the app records | no | no | can record |
| Play and record | calls, audio messages | no | maybe | can do both |

- After an interruption, a media app resumes only if it was playing and the interruption is resumable, such as a call
  (`shouldResume`). A game may resume without that check.
- iPadOS: a calling app ends the call when the Smart Folio closes during use of the built-in microphone. Never turn the
  microphone back on without the person knowing.
- iOS, iPadOS: short sounds and vibrations go through the system's sound services.
- tvOS: the system plays audio only when people start it; alerts and notifications make no sound.
- visionOS: prefer having sound. Custom elements get their own feedback sounds. Use Spatial Audio: in general sound
  tracked to an object, fixed sound only for a reason. Consider small changes in pitch and volume for repeated sounds.
- watchOS: 64 kbps HE-AAC. Consider the system's Now Playing view.

## Haptics [playing-haptics]
- A system pattern keeps its documented meaning. If none fits, use a generic pattern or your own where supported.
- One pattern means one thing in the whole app: never the same for failure and success.
- Prefer haptics that support what people see and hear, in general as strong and sharp as the animation.
- Few and short, tied to single events. Long ones fit games, not most apps, and not Apple Pencil Pro.
- People can turn haptics off, and everything still works. They must not disturb the camera, gyroscope or microphone.
- Custom patterns are built from transient events (a tap) and continuous events (a steady vibration), each with a
  sharpness and an intensity (Core Haptics).

| Platform | Pattern | Meaning |
|---|---|---|
| iOS (`UIFeedbackGenerator`) | notification: success, warning, error | how a task ended |
| iOS | impact: light, medium, heavy, rigid, soft | something snaps into place or collides |
| iOS | selection | a value is changing |
| macOS (`NSHapticFeedbackPerformer`) | alignment | a dragged item lines up, or reaches its place or an end |
| macOS | level change; generic | pressure moves between distinct levels; nothing else fits |
| watchOS (`WKHapticType`) | notification | something important needs attention |
| watchOS | up, down | an important value passed a threshold |
| watchOS | success, failure, retry | it worked; it failed; it failed but people can retry |
| watchOS | start, stop | an activity people control, such as a timer, began or ended |
| watchOS | click | progress at set steps; confusing when overused |

- iOS: standard toggles, sliders and pickers already play haptics. macOS: haptics answer a drag or a force click.
- iPadOS, macOS, tvOS, visionOS: a game controller can play haptics; some iPads also with Apple Pencil or a trackpad.

## Video [playing-video]
- Use the system player. If a custom one is truly needed, copy the system's behavior and layout: small differences
  confuse people.
- Keep the original aspect ratio, with no black bars inside the file: they break scaling and Picture in Picture.
- Space on a connected keyboard plays and pauses, on iPhone, iPad, Mac, Apple TV and Apple Vision Pro.
- Sound from two sources never mixes when people switch between full screen and Picture in Picture
  (`silenceSecondaryAudioHintNotification`).
- Not macOS: extra information (title, image, text) should in general not cover the video (`externalMetadata`).

| Video | Default mode | Result |
|---|---|---|
| 4:3, 16:9, anything up to 2:1; above 2.40:1 | fit to screen (`resizeAspect`) | all visible, bars where needed |
| 2:1 through 2.40:1 | full screen (`resizeAspectFill`) | fills the display, edges may be cut |

- tvOS: extra transport controls for playback actions, content tabs for information; one or two steps each. Logos and
  overlays small, short and translucent (SDR). Interactive overlay: a pause of at least 0.5 seconds first, and a clear
  way to close it and go on.
- visionOS: people start the video themselves, in a small window they can resize, with their surroundings visible. Never
  start a fully immersive video by itself. Nothing virtual covers the player or its controls.
- visionOS: an inline player is 2D and does not fill its window. Scrubbing thumbnails are 160 px wide. For a splash or a
  transition, use a RealityKit player without controls.
- watchOS: prefer clips of 30 seconds or less, never scaled. A poster image never looks like a system control.
  Recommended: H.264 High Profile, 160 kbps at up to 30 fps; 208×260 px full screen (portrait) or 320×180 px for 16:9
  (landscape); audio 64 kbps HE-AAC.

## Opened from the TV app [playing-video]
- Start on your own black screen, then the content: no splash, intro or detail screens in between.
- Resume without asking, at the point where people stopped. Switch to the profile the request names; if it names none,
  ask before playback starts.
- Loading takes more than 2 seconds: consider a black screen with a centered spinner and nothing around it. Start
  playing as soon as enough is loaded.
- On exit, show the detail view of that content with a way to resume, or else a menu that lists it.

## Live-viewing apps (all platforms) [live-viewing-apps]
- Live content is easy to reach, for example in the first tab, and starts with one tap or none, in full screen.
- Live and on-demand differ at a glance, for example by a badge, symbol or sash. Consider showing progress.
- Actions keep one order everywhere (example: Watch, Start Over, Record, Favorite). Playback is the primary one.
- A channel change gets instant visual feedback. Sound stops when people leave the live tab.
- Consider a content footer for browsing during playback: slightly dark, the current channel marked, closed by the
  opposite of the gesture that opened it.
- Program guide: the current program, channel and time are easy to spot; playback goes on while people browse. The guide
  and the footer use the same categories.
- Cloud recording: start and stop from the info panel; record one or all future episodes; play and delete in the
  recordings area. Consider automatic cleanup when space runs low.

## Workouts (iOS, iPadOS, watchOS) [workouts]
- During a workout, show only what matters now: time, calories, distance, lap or segment controls. No workout lists.
- An active session looks different from the other screens. Pause, resume and stop are easy to find and tap, and start
  and stop give clear feedback.
- Common watchOS order (picture): controls on the left, metrics in the middle, now playing on the right.
- Large text, high contrast, the most important value easiest to read. If a sensor cannot measure (water, for example),
  say what is still recorded.
- End with a summary; consider Activity rings in it, used only for their documented purpose. A session of a few
  seconds is discarded, or the app asks.

## Conflicts and gaps in the pages
- A 2:1 video falls in both the fit and the full-screen group [playing-video]. Accept either mode.
- Autoplay: live apps may start with no tap [live-viewing-apps], but in visionOS people choose when a video starts
  [playing-video]. In visionOS follow the stricter rule.
- Live sound stops when people leave the live tab, but playback may go on while they browse the guide
  [live-viewing-apps]. The page does not say what applies when the guide is its own tab.
- macOS haptics: a Force Touch trackpad in the introduction, a Magic Trackpad in the macOS section [playing-haptics].
- The pages give no value for: loudness; haptic intensity, sharpness or length; player control sizes; bit rates outside
  watchOS; workout text sizes or contrast ("large", "high"); how short a "few seconds" session is.

## What an audit can check
| Check (S = screenshot, C = code) | Pass | Page |
|---|---|---|
| Audio category (C); code that sets the system volume (C) | fits the table; 0 | playing-audio |
| Temporary audio that does not tell other apps it ended (C) | 0 | playing-audio |
| Setting to turn haptics off (S, C) | present, if the app plays its own | playing-haptics |
| One pattern for opposite results; system pattern with another meaning (C) | 0; 0 | playing-haptics |
| Custom video player (C); black bars inside the file (S, C) | none without a stated reason; 0 | playing-video |
| Space plays and pauses (C); "Resume?" question after the TV app (S, C) | yes; 0 | playing-video |
| visionOS immersive video that starts by itself; thumbnail width (C) | 0; 160 px | playing-video |
| tvOS pause before an interactive overlay (C) | 0.5 s or more | playing-video |
| Advice only: watchOS clip length; size, codec, audio (C) | 30 s; as listed above | playing-video |
| Live app: taps to play; live items marked (S) | 1 or 0; yes | live-viewing-apps |
| Workout: summary at the end; unrelated screens in a session (S) | present; 0 | workouts |

Only a person can judge: does a haptic feel right and not tiring; does the mix sound good; does live content feel live;
can the metrics be read in motion; does Spatial Audio seem to come from the right place.
