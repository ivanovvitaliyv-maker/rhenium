# Brave and Chromium security-update process

## Purpose

Brave TV is a downstream Android TV fork. Security fixes arrive through the
Brave source and its pinned Chromium revision; changing the version label alone
does not update the browser. The TV fork must be reconciled with a reviewed
upstream source revision, then validated before its project pin moves.

The current source baseline is Brave **1.97.59** / Chromium
**155.0.8059.85**. The parent pins TV source commit
`668aee89a25084f703cfa54df302686fc933b463`; `upstream.json` records the
matching Brave ancestry anchor and Chromium version.

## Monitoring

- Review official Brave stable releases and Android release notes at least
  weekly.
- Check Chromium security release announcements and the Chromium security
  dashboard for fixes relevant to the pinned milestone.
- Treat a new stable Brave release, a Chromium security fix, or a high/critical
  advisory affecting the pinned version as a refresh trigger.
- Record advisory/release date, affected versions, fixed version, CVE
  identifiers and source/tag evidence.
- Do not infer safety from green project CI: lightweight CI does not build or
  execute Chromium.

At the 30 December 2026 review, Brave's official release history lists stable
**1.101.68** (22 December) with Chromium **159.0.8154.113**. The Android
release notes list 1.101.67 (18 December) with the same Chromium revision.
This is the next stable candidate to assess, not an approved source pin.
The 1.102 line remains prerelease at this review (for example 1.102.73,
Chromium 160.0.8195.60, on 29 December). Do not use Beta or Nightly as the
production pin simply because it has a higher version number.

Official references: [Brave release history](https://versions.brave.com/history/),
[Brave release notes](https://brave.com/latest/),
[Brave Browser releases](https://github.com/brave/brave-browser/releases),
[Chromium security announcements](https://chromereleases.googleblog.com/).

## Source refresh procedure

1. Preserve the current `tv-development` branch and parent submodule gitlink
   as a known-good reference. Never force-push or rewrite the accepted baseline.
2. Create a separate source integration branch from the current TV source pin.
3. Fetch the exact official Brave stable tag and verify its signed tag and
   resolved commit. Record the corresponding Chromium version from that tag's
   `package.json`.
4. Compare the official tag with the current TV branch. Recompute ancestry and
   path overlap from the exact current head; older divergence counts from
   earlier source commits are historical, not current evidence.
5. If histories have diverged, perform a deliberate merge in the integration
   branch. Do not simply edit `upstream.json` or replace the TV branch.
6. Review conflicts and the complete diff, especially Android manifests,
   Java/Kotlin, GN/build files, Chromium DEPS/CIPD pins, product flags, TV
   remote-input handling, resources and regression tests.
7. Retain or re-apply TV-specific changes only after checking whether upstream
   changed the surrounding APIs or behavior. Remove obsolete downstream
   patches when upstream has incorporated equivalent fixes.
8. Update `upstream.json` only when the merged source package actually reports
   the new Chromium version and contains the verified upstream commit as an
   ancestor. Keep tag, commit and version exact.
9. Verify `tools/checkout.py` accepts the new ancestry and version. Update
   the parent `brave/` submodule gitlink to the reviewed merge commit.
10. Run project tests, strict mypy, Nix checks, source-side TV resource and
    remote-input regression workflows. Re-run product payload and disabled
    feature checks.
11. When a suitable full builder is available, run blocking Android analysis,
    build API 29 APKs for each supported ABI, and inspect GN args, merged
    manifest minSdk, native ABI, signatures and provenance.
12. Run Android TV emulator and physical-device acceptance before promoting
    the source pin: D-pad/OK/Back, pointer mode, focus recovery, tabs, Shields,
    downloads, media playback, website compatibility and API 29 launch.

## Severity and response targets

These are project maintenance targets, not a guarantee of upstream release
timing:

- **Critical / actively exploited:** begin source assessment immediately;
  prioritize a patched upstream release and do not wait for the weekly review.
- **High:** assess within 48 hours of a credible advisory or fixed Brave release.
- **Moderate / low:** include in the next planned stable refresh, while checking
  whether the issue is reachable in the Android TV product configuration.

If no fixed upstream release exists, document the affected component, exposure,
mitigation options and next review date. Do not claim a fix before the source
and build evidence support it.

## Rollback and provenance

Keep the previous source branch, submodule gitlink and lock file intact until
the new source passes the agreed gates. A rollback must restore a coherent set
of source commit, `upstream.json`, build configuration and artifacts; never
mix a new lock with old source or vice versa.

For every accepted refresh, preserve:
- Official tag name, signed-tag verification and resolved upstream commit.
- Chromium version and relevant CVE/advisory references.
- TV integration commit and parent submodule gitlink.
- CI run URLs, test results and reviewed conflict notes.
- Build arguments, merged manifest, ABI, APK SHA-256, signing-certificate
  fingerprint and provenance, once a full build is available.
- Emulator/device acceptance results and known limitations.

## Current gate

Keep Brave 1.97.59 / Chromium 155.0.8059.85 pinned. The v1.101.68 stable
candidate is for a separate integration branch only. Android 10/API 29 is the
intended minimum but remains unverified until a full build of the exact source
pin confirms the GN values, merged APK manifest and runtime behavior.
