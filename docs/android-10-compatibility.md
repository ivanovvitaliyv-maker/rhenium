# Android 10 compatibility review

**Status: static review only. API 29 is the intended floor, not yet build- or device-verified.**

## Decision

Keep the modern Brave/Chromium source line and target Android 10 (API 29). Android 9 (API 28) is not supported. Do not downgrade Chromium to regain Android 9 compatibility.

Chromium 139 was the first Android release requiring API 29; Chromium 138 was the last supporting Android 8/9. The pinned Chromium 155 is well beyond that transition. This supports the API 29 product decision, but it does not prove that this downstream Brave TV source builds or runs correctly on API 29.

References:
- [Chromium announcement: Android 8/9 support ended after Chrome 138](https://groups.google.com/a/chromium.org/g/chromium-dev/c/vEZz0721rUY/m/pUIgqXxNBQAJ)
- [Chrome support announcement](https://support.google.com/chrome/blog/352616098/sunsetting-chrome-support-for-android-8-0-oreo-and-android-9-0-pie)
- [Chromium Android build instructions](https://chromium.googlesource.com/chromium/src/+/main/docs/android_build_instructions.md) (current public APK target documents minSdkVersion 29).

## Exact source under review — 30 December 2026

- Brave: `v1.97.59`
- Brave Core ancestry anchor: `c7357bfd2a76c2467ba1ae62593a81ae92c05205`
- Chromium: `155.0.8059.85`
- TV source commit: `c8a6c0d0377610148bc27230a1b8032c58cac1b7` (`tv-development`)
- Lock file: [`upstream.json`](../upstream.json)
- Parent source pointer: `brave/` submodule gitlink must match the source commit above.

## Static findings

| Area | Finding | Status |
|---|---|---|
| Chromium OS floor | Chromium 139+ requires Android 10/API 29; pinned Chromium 155 is on the supported side of that boundary. | Supported upstream baseline |
| GN configuration | Android workflow sets `default_min_sdk_version=29` and `android_ndk_api_level=29` for ARM32, ARM64 and x86-64, then checks generated GN args and APK badging. | Configured; output unverified |
| TV launcher | TV activity alias declares MAIN + LEANBACK_LAUNCHER, explicit exported value, app label and TV banner. | Static source contract passes |
| Adaptive icon | Base background/foreground adaptive icon is in `drawable-television-v26`; optional monochrome layer is separately qualified for API 33. API 29 uses the two-layer icon and must not require monochrome. | Resource compile passes; API 29 runtime unverified |
| Foreground services | Manifest fragment declares `dataSync` and `mediaPlayback` foreground service types, available from API 29. Android 10 service-start/background restrictions still need runtime validation. | Static review only |
| AndroidX TV / Compose | TV presentation uses AndroidX TV Material 3 and Compose. Compiled bytecode, transitive AndroidX minimums and runtime API guards are not proven by XML/aapt2 validation. | Build/runtime verification required |
| Android manifest merge | Source manifest is a Chromium/Brave fragment. Only merged APK can prove final minSdk, exported component state and permission/service merge. | Not verified |
| Native API floor | NDK API level is configured at 29, but generated native libraries have not been inspected. | Not verified |
| Package identity | Independent application ID and release signing identity are not finalized. | Release blocker |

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
4. **Foreground-service behavior.** The manifest's service-type attributes
   are compatible with API 29, but service start timing, background restrictions,
   notification channels and lifecycle behavior need API 29 runtime checks.
5. **Media and codecs.** Hardware decode, HDR, audio passthrough and DRM depend
   on Android, vendor codecs and connected display/receiver. API 29 alone
   guarantees none of these.
6. **Architecture and vendor firmware.** ARM32, ARM64 and x86-64 builds must be
   checked independently. Some Android TV boxes report 32-bit userspace even
   on 64-bit-capable hardware.
7. **TV input and focus.** API compatibility does not guarantee OEM remote
   behavior. Verify D-pad, OK, Back, keyboard/IME, pointer mode, focus recovery
   and HDMI-CEC interactions on real devices.

## Required proof before calling API 29 supported

For each ABI (ARM32, ARM64 and x86-64):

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

The source-only TV workflow is useful but is not a substitute: it runs the
production remote-input policy tests, validates selected XML/branding contracts
and compiles TV vectors with aapt2. It does not compile Kotlin/Java against the
full Chromium graph or execute the app.

A build failure caused by API 29 must be investigated at the exact source call
or dependency. Do not paper over it by changing only the manifest or silently
raising the floor to API 30. If a genuine incompatibility requires API 30,
stop and review the product decision before changing the declared target.

The Pixel 8 is an ARM64 test target, but its newer Android version does not prove
API 29 compatibility. The Xiaomi Mi Box S (1st generation, MDZ-22-AB) must report
Android TV 10 or newer to be in scope. A unit still on Android TV 9 is
unsupported by this modern-engine target; no unofficial firmware assumption is
part of the plan. Select the APK based on the device's reported Android ABI,
not CPU marketing.
