# Android 10 compatibility review

**Status: static review only. API 29 is the intended floor, not yet build- or device-verified.**

## Decision

Keep the modern Brave/Chromium source line and target Android 10 (API 29). Android 9 (API 28) is not supported. Do not downgrade Chromium to regain Android 9 compatibility.

## Exact source under review — 30 December 2026

- Brave: `v1.97.59`
- Brave Core ancestry anchor: `c7357bfd2a76c2467ba1ae62593a81ae92c05205`
- Chromium: `155.0.8059.85`
- TV source fork commit pinned by the parent: `3f6aed405d88b0813499e47e01000daaa60753d2`
- Lock file: [`upstream.json`](../upstream.json)

The parent Android workflow passes `default_min_sdk_version=29` and
`android_ndk_api_level=29` for ARM32, ARM64 and x86-64. It checks generated
GN arguments and the merged APK manifest. These are guardrails, not proof that
the pinned source compiles or that every runtime path works on API 29.

## Risk review

| Area | Current evidence | Remaining risk |
| --- | --- | --- |
| Chromium baseline | Pinned Chromium 155 source; API 29 is the chosen floor | Exact source build and manifest not yet verified |
| Java / manifest minimum | Build workflow sets GN minimum to 29 and checks merged APK badging | No current-pin APK exists |
| Native API floor | Build workflow sets NDK API level 29 | Native libraries and transitive prebuilts still need ELF/API inspection |
| TV UI / launcher | Material 3 TV Compose and version-qualified adaptive icons pass hosted resource validation | Runtime rendering, focus and Back behavior on Android 10 remain untested |
| Android framework calls | TV code uses Android framework, Compose and Chromium integrations | Static review cannot prove all newer APIs are guarded at runtime |
| Media / DRM / HDR | Browser engine and device media stack are retained | Codec, DRM, HDR, audio passthrough and 4K capability are device-specific and unverified |
| ABIs | Workflow has ARM32, ARM64 and x86-64 variants | No current-pin artifact for any ABI |

The adaptive launcher icon is versioned deliberately: `drawable-television-v26`
contains only background and foreground layers, while the optional monochrome
layer is supplied separately in `drawable-television-v33`. Android documents
monochrome adaptive-icon support from API 33; the base two-layer adaptive icon
is available from API 26. The source workflow checks and compiles both resource
variants independently. See the [Android API reference](https://developer.android.com/reference/android/graphics/drawable/AdaptiveIconDrawable).

## Main compatibility risks

1. **Chromium and Android dependency floor.** The selected Chromium revision
   and AndroidX/Compose dependencies may contain API calls or manifest
   requirements above 29. Blocking Android lint/Error Prone and the full build
   must run against the exact pin.
2. **Manifest merge.** The TV launcher alias is a source manifest fragment.
   The final merged manifest may inherit permissions, exported components,
   hardware features or minimum SDK requirements from Chromium and Brave.
   Inspect the merged manifest, not just this fragment.
3. **Runtime API guards.** Audit TV-specific Java/Kotlin and shared Android
   paths for APIs introduced after 29. Confirm runtime guards are correct and
   no class initialization or verifier path references newer APIs
   unconditionally.
4. **Media and codecs.** Hardware decode, HDR, audio passthrough and DRM depend
   on Android, vendor codecs and connected display/receiver. API 29 alone
   guarantees none of these.
5. **Architecture and vendor firmware.** ARM32, ARM64 and x86-64 builds must be
   checked independently. Some Android TV boxes report 32-bit userspace even
   on 64-bit-capable hardware.
6. **TV input and focus.** API compatibility does not guarantee OEM remote
   behavior. Verify D-pad, OK, Back, keyboard/IME, pointer mode, focus recovery
   and HDMI-CEC interactions on real devices.

## Required proof before calling API 29 supported

- Full build succeeds from the exact pinned source with blocking Android
  analysis enabled.
- Generated GN arguments contain both API 29 values.
- The merged APK manifest reports minSdk 29 and has no contradictory feature
  requirement.
- Packaged native libraries match the expected ABI and Android API floor.
- APK installs and launches on an API 29 emulator, then exercises startup,
  Home, D-pad/OK/Back, keyboard, tabs, downloads, media and Shields.
- Repeat on physical Android 10 hardware, recording model, OS build, ABI,
  artifact SHA-256 and test results.
- No unguarded post-29 API usage is reported by blocking analysis or runtime
  smoke tests.

A build failure caused by API 29 must be investigated at the exact source call
or dependency. Do not paper over it by changing only the manifest or silently
raising the floor to API 30. If a genuine incompatibility requires API 30,
stop and review the product decision before changing the declared target.

The first-generation Xiaomi Mi Box S (MDZ-22-AB) must report Android TV 10 or
newer to be in scope. A unit still on Android TV 9 is unsupported by this
modern-engine target; no unofficial firmware assumption is part of the plan.
