# Android 10 / API 29 compatibility review

**Review date:** 30 December 2026  
**Scope:** Static review of the current Brave TV source pin and build configuration.  
**Current source:** `668aee89a25084f703cfa54df302686fc933b463` (`tv-development`).  
**Brave / Chromium:** `v1.97.59` / `155.0.8059.85`.

## Decision

Keep Android 10 (API 29) as the minimum supported OS and keep the modern Chromium line. Android 9 (API 28) is intentionally excluded. Chromium 139 was the first Android release requiring API 29; Chromium 138 was the last supporting Android 8/9. The current Chromium 155 pin is well beyond that transition.

This establishes that API 29 is the correct intended floor for this Chromium generation. It does **not** prove that this downstream Brave TV source builds or runs correctly on API 29. The full APK build and runtime test remain release gates.

References:
- [Chromium announcement: Android 8/9 support ended after Chrome 138](https://groups.google.com/a/chromium.org/g/chromium-dev/c/vEZz0721rUY/m/pUIgqXxNBQAJ)
- [Chrome support announcement](https://support.google.com/chrome/blog/352616098/sunsetting-chrome-support-for-android-8-0-oreo-and-android-9-0-pie)
- [Chromium Android build instructions](https://chromium.googlesource.com/chromium/src/+/main/docs/android_build_instructions.md) (current public APK target documents minSdkVersion 29).

## Static findings

| Area | Finding | Status |
|---|---|---|
| Chromium OS floor | Chromium 139+ requires Android 10/API 29; pinned Chromium 155 is on the supported side of that boundary. | Supported upstream baseline |
| GN configuration | The Android workflow sets both `default_min_sdk_version=29` and `android_ndk_api_level=29` for ARM32, ARM64 and x86-64, then checks generated GN args and APK badging. | Configured; output unverified |
| TV launcher | The TV activity alias declares MAIN + LEANBACK_LAUNCHER, an explicit exported value, app label and TV banner. | Static source contract passes |
| Adaptive icon | TV-qualified adaptive icon resources use the API 26 resource qualifier; API 29 supports adaptive icons. The optional monochrome layer is newer-platform enhancement and must not be required for API 29 launcher rendering. | Resource compile passes; API 29 runtime unverified |
| Foreground services | The TV manifest fragment declares `dataSync` and `mediaPlayback` foreground service types. These attributes are available from API 29; Android 10 service-start/background restrictions still need runtime validation. | Static review only |
| AndroidX TV / Compose | TV presentation code uses AndroidX TV Material 3 and Compose. Their compiled bytecode, transitive AndroidX minimums and runtime API guards are not proven by XML/aapt2 validation. | Build/runtime verification required |
| Android manifest merge | The source manifest is a Chromium/Brave manifest fragment. Only the merged APK can prove the final minSdk, exported component state and permission/service merge. | Not verified |
| Native ABI/API | NDK API level is configured at 29, but the produced ELF/native libraries have not been inspected. | Not verified |
| Package identity | The independent application ID and release signing identity are not finalized. | Release blocker |

## Required full-build checks

For each ABI (ARM32, ARM64 and x86-64):

1. Build the exact pinned source with blocking Android analysis.
2. Preserve the generated `args.gn`; verify both API values are 29.
3. Inspect the merged APK manifest and verify `minSdkVersion=29`.
4. Inspect APK native library ABI directories and native API metadata.
5. Verify package ID, exported components, launcher alias/banner and signing certificate.
6. Install on an API 29 emulator and test first launch, Home, browser controls, D-pad/OK/Back, text input, downloads, media foreground/background behavior and process recreation.
7. Run the same focused acceptance on real Android TV hardware. Record each device's actual Android version and system ABI.

The source-only TV workflow is useful but is not a substitute: it runs the production remote-input policy tests, validates selected XML/branding contracts and compiles TV vectors with aapt2. It does not compile Kotlin/Java against the full Chromium graph or execute the app.

## Device implications

- Pixel 8 is an ARM64 test target, but its newer Android version does not prove API 29 compatibility.
- The Xiaomi Mi Box S (1st generation, MDZ-22-AB) needs Android TV 10/API 29 or newer for this modern browser line. If it remains on Android 9, this project will not support it; do not freeze the browser on Chromium 138 to accommodate it.
- A 64-bit-capable chipset may still run a 32-bit Android system image. Select the APK based on the device's reported Android ABI, not CPU marketing.

## Current conclusion

API 29 is a defensible target for the pinned Chromium generation. Downstream API 29 compatibility remains **unverified** until the exact Brave TV source produces APKs and passes merged-manifest and runtime tests. Do not describe Android 10 as tested or supported yet.
