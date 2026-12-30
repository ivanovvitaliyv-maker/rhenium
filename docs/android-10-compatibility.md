# Android 10 compatibility review

## Decision

The product target is Android 10 / API 29 or newer. Android 9 / API 28 is
intentionally excluded so the project can retain its modern Brave/Chromium
engine. This is a target decision, **not yet a verified compatibility claim**.

## Exact source under review

- Brave: `v1.97.59`
- Brave source commit: `c7357bfd2a76c2467ba1ae62593a81ae92c05205`
- Chromium: `155.0.8059.85`
- TV source fork commit currently pinned by the parent: `b17d60a942e62ec17a6199cf511e0f93a0b999b1`
- Lock file: [`upstream.json`](../upstream.json)

The parent Android workflow explicitly supplies both
`default_min_sdk_version=29` and `android_ndk_api_level=29` for ARM32,
ARM64 and x86-64. It also checks the generated `args.gn` values and the
merged APK manifest. These are useful guardrails, but they do not prove that
the pinned source compiles or that every runtime path works on API 29.

## Risk review

| Area | Current evidence | Remaining risk |
| --- | --- | --- |
| Chromium baseline | Pinned Chromium 155 source; API 29 is the intended floor for this modern generation | Exact source build and manifest not yet verified |
| Java / manifest minimum | Build workflow sets the GN minimum to 29 and checks merged APK badging | No current-pin APK exists |
| Native API floor | Build workflow sets NDK API level 29 | Native libraries and transitive prebuilts still need ELF/API inspection |
| TV UI | Material 3 TV Compose source and Android vector resources pass hosted source validation | Runtime rendering, focus and Back behavior on Android 10 remain untested |
| Android framework calls | TV code uses Android framework, Compose and Chromium integrations | Static source review cannot prove all newer APIs are guarded at runtime |
| Media / DRM / HDR | Browser engine and device media stack are retained | Codec, DRM, HDR, audio passthrough and 4K capability are device-specific and unverified |
| ABIs | Workflow has ARM32, ARM64 and x86-64 build variants | No current-pin artifact for any ABI |

## Required API 29 build gate

For each ABI, a full build must:

1. Generate `args.gn` with both API values exactly 29.
2. Pass blocking Android static analysis.
3. Produce an APK whose merged manifest reports `minSdkVersion=29`.
4. Inspect packaged native libraries for the expected ABI and Android API
   compatibility; do not rely on the manifest alone.
5. Install and launch on an API 29 emulator, then exercise startup, Home,
   D-pad/OK/Back navigation, keyboard, tabs, downloads, media and Shields.
6. Repeat on physical hardware running Android 10, recording the model, OS
   build, ABI, artifact SHA-256 and test results.

A build failure caused by API 29 must be investigated at the exact source call
or dependency. Do not paper over it by changing only the manifest or silently
raising the floor to API 30. If a genuine incompatibility requires API 30, stop
and review the product decision before changing the declared target.

## Device-specific expectations

A device can meet API 29 and still lack a particular codec, DRM level, HDR
format, audio passthrough mode or hardware decoder. Treat these as separate
capability checks. Do not advertise Dolby Vision, HDR10+, 5.1/7.1 or Atmos
support based solely on Chromium compilation. Verify the complete
browser/content/device/display/audio pipeline on each target family.

The first-generation Xiaomi Mi Box S (MDZ-22-AB) must report Android TV 10 or
newer to be in scope. A unit still on Android TV 9 is unsupported by this
modern-engine target; no unofficial firmware assumption is part of the plan.
