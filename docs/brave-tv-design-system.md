# Brave TV visual system (provisional)

## Direction

Brave TV is an Android TV / Google TV browser, not a phone app stretched onto a television. The interface uses AndroidX TV Material 3 components and a deliberately quiet dark surface system. The native browser engine, D-pad behavior and focus ownership remain authoritative.

**Creative direction:** minimal, precise, calm. The TV screen should feel like a native system surface rather than a web dashboard.

## Color tokens

| Role | Value | Use |
| --- | --- | --- |
| Background | `#0B1016` | Full-screen Home and modal backdrop |
| Surface | `#171F29` | Cards, panels and controls |
| Surface variant | `#202B38` | Search field and secondary containers |
| Primary / focus | `#9FE8C3` | Focused TV control, key actions |
| On primary | `#092018` | Text/icons on the focus fill |
| Primary text | `#F1F5F9` | Titles and action labels |
| Secondary text | `#ADB8C5` | Supporting labels and metadata |
| Outline | `#465363` | Quiet boundaries and dividers |

Use color sparingly. A focused control should be obvious at couch distance without glow, pulsing or scale changes. Keep the focus outline and fill high contrast.

## TV layout rules

- Landscape-first; validate 1920×1080 and 3840×2160 output independently.
- Use native dp/sp and system font scaling. Do not hard-code a 1080p-only coordinate grid.
- Respect overscan-safe insets and leave clear breathing room at the screen edges.
- Main actions should be reachable with D-pad arrows and activated with OK.
- Focus must be visible in every state, including disabled controls and modal panels.
- Use large touch/click targets, simple one-level navigation and predictable Back behavior.
- Keep controls spatially stable when focus changes; do not scale or animate the layout.
- Desktop websites remain the content surface; browser chrome is native TV UI.
- Use pointer mode for websites that cannot be navigated with focus traversal.

## Material 3 component guidance

Use AndroidX TV Material 3 Button, Text, surfaces, progress indicators and typography. Prefer a small number of consistent rounded shapes (12–16dp controls, 24dp panels). Use surface containers rather than borders around every card. Keep Home, tabs, bookmarks, downloads, browser controls and settings visually consistent.

## Launcher artwork

- Adaptive icon: dark background with a simple browser-window glyph in the foreground.
- Monochrome layer: matching silhouette for launcher/themed-icon metadata.
- Legacy icon: square/circular-safe composition with the same mark.
- Android TV banner: 16:9 vector artwork, intrinsic 160×90dp with a 320×180 viewport (rendered at the device density).
- Keep the mark centered within the safe region; avoid small text and thin details.
- Native source resources live in `brave-tv-core/android/java/brave-res/drawable/` and `android/java/res/drawable-television-v26/`.

The editable SVG masters are `assets/brave-tv-icon.svg` and `assets/brave-tv-banner.svg`.

## Identity and release caveats

“Brave TV” is a working product label. The current source inherits Brave/Chromium components and trademarked names. Public distribution requires a trademark review, third-party notices, a distinct application ID, and a project-owned signing key. Never reuse upstream Rhenium or official Brave signing credentials. No signing material belongs in Git.

## Acceptance

The visual work is not considered complete until:

1. Android build and resource linking succeed on the pinned source.
2. Launcher icon and banner are inspected on a real Android TV / Google TV launcher.
3. Home, tabs, browser panels and menus are tested at 1080p and native 4K.
4. D-pad focus, OK, Back, text entry, pointer mode and system font scaling pass.
5. The final package ID and app label are verified from the built APK.
