<div align="center">
  <img src="assets/brave-tv-icon.svg" width="112" height="112" alt="Brave TV provisional browser icon">
  <h1>Brave TV (provisional)</h1>
  <p><strong>A simple browser with ad blocking and private browsing.</strong></p>
  <p>Built for Android TV and Google TV. Powered by Brave and Chromium.</p>
  <p>
    <a href="#features">Features</a> ·
    <a href="#remote-controls">Remote controls</a> ·
    <a href="#current-development-status">Current status</a> ·
    <a href="#development">Development</a> ·
    <a href="#license-and-credits">License</a>
  </p>
</div>

![Brave TV Android TV banner](assets/brave-tv-banner.svg)

Brave TV brings everyday web browsing to the television, with a native interface
designed for a remote and a screen across the room. Search, open your favorite
sites, switch tabs and browse pages using the D-pad. A pointer is a long press away.

## Features

- **A home for your TV.** A calm, opaque dark surface, prominent search bar, favorites,
  open-page shortcuts and clear focus states that follow system text scaling.
- **Browse with the remote.** Jump between links, buttons and fields. Keep moving
  at the visible edge to scroll; hold OK to switch to a pointer when needed.
- **Ad and tracker blocking.** Brave Shields, packaged filter rules and verified,
  signed filter-data updates. See [how filter updates work](docs/filter-updates.md).
- **Private browsing.** Native private tabs, with normal saved and recent pages
  excluded from private Home.
- **Your browser essentials.** Tabs, favorites, history, downloads, page controls,
  Shields and settings in a menu built for TV navigation.
- **APK downloads.** Download APK files from websites and open them in Android's
  package installer, with your approval for installation.
- **A phone remote.** Pair through the Phone icon on Home to enter text and
  control browsing from your phone's browser, with approval on the TV.
- **A few familiar starting points.** YouTube, Netflix, Prime Video and Twitch
  are editable starter favorites with their official logos.

## Remote controls

On a webpage, element navigation is the default:

| Remote input | Action |
| --- | --- |
| D-pad arrows | Move between selectable elements; scroll at the visible edge |
| OK | Activate the selected link or button; open the keyboard for a selected text field |
| Hold OK for about 0.65 seconds | Switch between element navigation and pointer mode, without activating the selection |
| Back | Open browser controls |

Moving onto a text field keeps the keyboard closed until you press OK. Native
keyboards, dialogs and fullscreen players handle their own input and Back first.
The menu also exposes **Jump between elements** and **Browse page**.

## Current development status

Brave TV is an active development fork, not a published browser release. **There
is no installable Brave TV APK yet.** Upstream Rhenium is a separate project; its APKs are not Brave TV builds.

The current source pin is Brave **1.97.59** with Chromium **155.0.8059.85**.
The intended minimum is Android 10 (API 29); Android 9 (API 28) is not a target
because we are keeping the modern Chromium generation. API 29 remains a build
gate until the exact pinned source produces an APK whose GN settings and merged
manifest both confirm that minimum.

ARM32, ARM64 and x86-64 are planned build targets. Device compatibility,
including 4K/HDR and hardware media decoding, must be verified per device and
is not implied by the source configuration. App ID, release signing and
distribution are still to be finalized independently of official Brave.

Follow [development and build status](docs/build.md), the
[TV-native checklist](docs/tv-native-checklist.md) and the
[Android 10 compatibility review](docs/android-10-compatibility.md) ·
[upstream security-update process](docs/upstream-security-updates.md) ·
[Brave 1.101.68 assessment](docs/upstream-v1.101.68-assessment.md).

### Connect your phone

1. Put your phone and TV on the same local network.
2. Open the **Phone** icon on Home and scan the QR code or use the manual pairing option.
3. Approve the connection on the TV. Use **Disconnect** in Phone when finished.

The phone connection is a development feature and currently uses **unencrypted
local HTTP**. It is not suitable for passwords or sensitive text and must be
replaced with an authenticated encrypted transport before public release. Private
browsing does not make your activity anonymous to websites or your network provider.

## Development

Use **x86-64 Linux** and **Nix with flakes enabled**. The Nix shell provides host
tools; Brave and Chromium fetch their pinned browser dependencies separately.
Allow substantial disk space and memory for the Chromium build; follow the
[build guide](docs/build.md) for initialization and resource limits.

```sh
git clone --recurse-submodules https://github.com/ivanovvitaliyv-maker/rhenium.git
cd rhenium
nix develop
python3 tools/checkout.py "$HOME/.cache/brave-tv/workspace"
cd "$HOME/.cache/brave-tv/workspace/src/brave"
```

On a **new build workspace**, initialize dependencies once:

```sh
pnpm run init --target_os=android --target_arch=x64 --no-history
```

Build for an x86-64 Android TV emulator:

```sh
SISO_LIMITS=local=4 pnpm run build Debug \
  --target_os=android --target_arch=x64 --target_android_output_format=apk \
  --gn=android_static_analysis:on \
  --gn=default_min_sdk_version:29 --gn=android_ndk_api_level:29
```

For the tested 32-bit ARM Chromecast, use the optimized, non-debuggable configuration:

```sh
SISO_LIMITS=local=4 pnpm run build Static \
  --target_os=android --target_arch=arm --target_android_output_format=apk \
  --gn=android_static_analysis:on --gn=default_min_sdk_version:29 --gn=android_ndk_api_level:29 --gn=symbol_level:0 --gn=debuggable_apks:false
```

For 64-bit ARM devices, use `--target_arch=arm64` with the same API 29 GN
arguments. ARM64 and x86-64 physical TV acceptance are still separate test gates.
Choose the target for your device's ABI. These commands produce
`src/out/android_Debug/apks/BraveMonox64.apk` and
`src/out/android_Static_arm/apks/BraveMonoarm.apk`, relative to the external workspace.
Keep existing dependencies and build outputs when rebuilding.

### Source and checks

This repository contains the development environment, tooling, artwork and docs.
The browser source is the [`brave/` submodule](https://github.com/ivanovvitaliyv-maker/brave-tv-core).
Edit it directly, commit and push its source changes, then commit the updated
submodule reference here. The [source workflow](docs/source-workflow.md) explains
how to synchronize the external builder safely.

Run project checks from the project root inside `nix develop`:

```sh
python3 -m unittest discover -s tests -v
mypy --strict tools tests
nix flake check "git+file://$PWD?submodules=1"
```

These checks cover project tooling and input policy. Android builds and native
device tests verify the actual browser.

## Contributing

Read the [development privacy notes](docs/privacy-policy.md). They are not a
published privacy policy; release contact details and final data-flow review are pending.

[Report a bug or suggest a feature](https://github.com/ivanovvitaliyv-maker/rhenium/issues).
For bugs, include the TV model, Android version, browser source/build revision,
website and steps to reproduce. Screenshots or a short recording help with
remote-navigation issues; remove personal information before sharing them.

For source changes, follow the [engineering plan](docs/engineering-plan.md) and
[native checklist](docs/tv-native-checklist.md). Include focused checks and native
screenshots for UI changes, including enlarged system text. Original contributions
use MPL 2.0; preserve existing license headers and third-party notices.

Useful references: [build guide](docs/build.md) · [emulator setup](docs/emulator.md) ·
[device testing](docs/device-tests.md) · [Brave TV Material 3 design system](docs/brave-tv-design-system.md) ·
[upstream security-update process](docs/upstream-security-updates.md).

## License and credits

Unless otherwise noted, the project's original code, documentation and artwork are
licensed under the **[Mozilla Public License 2.0](LICENSE)**, matching Brave Core.
Existing upstream and third-party materials retain their own licenses and notices;
see [NOTICE.md](NOTICE.md) for scope and attribution.

Brave TV is an independent project built on [Brave](https://github.com/brave/brave-core)
and [Chromium](https://www.chromium.org/). It is not an official Brave release; the
product name and branding remain provisional pending trademark review. Thanks to
their open-source contributors.
The editable Brave TV icon and banner masters are in [`assets/`](assets/); design tokens and native resource guidance are documented in the [Brave TV visual system](docs/brave-tv-design-system.md).
