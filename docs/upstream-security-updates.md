# Brave and Chromium security-update process

## Purpose

Brave TV is a downstream Android TV fork. Security fixes arrive through the
Brave source and its pinned Chromium revision; changing the version label alone
does not update the browser. The TV fork must be reconciled with a reviewed
upstream source revision, then validated before its project pin moves.

The current source baseline is Brave **1.97.59** / Chromium
**155.0.8059.85**. The parent pins TV source commit
`c8a6c0d0377610148bc27230a1b8032c58cac1b7`; `upstream.json` records the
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

## Candidate-specific security assessment — Brave 1.101.68

See the [detailed source and toolchain assessment](upstream-v1.101.68-assessment.md), including the verified tag objects, exact ancestry comparison, partial path-overlap scan and required Node/pnpm upgrade.

The official stable Brave 1.101.68 release (22 December 2026) pins Chromium
159.0.8154.113 and provides Android APK assets. Its signed Brave Core tag
resolves to commit `7f787fb072e48b9d49afea29a657e411b96e5d10`; GitHub reports
the tag signature as valid. The prior `v1.101.67` tag resolves to
`a61ae2c6f75a853994d21e1b313acdfa2565f8fd` and uses the same Chromium
revision. The .68 tag is four commits ahead of .67 and contains additional
changes across Shields/element-picker and Speedreader code, among other files.
The candidate requires Node `>=26.13.1 <27.0.0` and pnpm `>=11.28.11`; the
current Nix shell is Node 24, so its toolchain must be upgraded before adoption.
The current pinned TV source still requires Node 24 and remains compatible with
the existing Nix environment.
The current TV branch (`c8a6c0d`) is 567 commits ahead and 2,090 commits behind
that official tag, from common ancestor `34a4ddf56c9f1b909ff96d180a2e013d473f2d9a`.
A clean assessment branch `upstream/v1.101.68-assessment` has been created at
`c8a6c0d`; no upstream merge or version-pin change has been made.

The Chrome/Chromium 159 stable update on 17 December lists 16 security fixes,
including critical `CVE-2026-155242` (FileAPI use-after-free) and high
`CVE-2026-155243` (XML use-after-free). Chrome's Android 159 release states
that it receives the same security fixes as the corresponding desktop release.
Brave 1.101.68 also lists two Brave-specific security changes: rejecting
JavaScript rules from the element picker, and preventing Speedreader from
showing content from the wrong origin after a service-worker redirect.

This makes .68 a high-priority assessment candidate. It does **not** prove
that every advisory affects this TV fork or that any fix is present in the
current pinned source. Confirm the affected Android code paths, merge the
verified source tag, inspect the resulting source and patch set, and only then
claim the fixes are integrated.

Official evidence:
- [Brave 1.101.68 release notes](https://brave.com/latest/)
- [Brave 1.101.68 GitHub release and Android assets](https://github.com/brave/brave-browser/releases/tag/v1.101.68)
- [Chrome 159 stable security update](https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01147941507.html)
- [Chrome for Android 159 update](https://chromereleases.googleblog.com/2026/12/)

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
