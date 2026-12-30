# Brave and Chromium security-update process

## Purpose

Brave TV is a downstream Android TV fork. Security fixes arrive through the
Brave source and its pinned Chromium revision; changing the version label alone
does not update the browser. The TV fork must be reconciled with a reviewed
upstream source revision, then validated before its project pin moves.

The current known source baseline is Brave **1.97.59** / Chromium
**155.0.8059.85**. The parent project pins the exact TV source commit through
the `brave/` submodule and records the upstream ancestry anchor in
[`upstream.json`](../upstream.json). These values must remain consistent.

## Monitoring

- Review official Brave stable releases and security advisories at least weekly.
- Check Chromium security release announcements and the Chromium security
  dashboard for fixes relevant to the pinned milestone.
- Treat a new stable Brave release, a Chromium security fix, or a high/critical
  advisory affecting the pinned version as a refresh trigger.
- Record the advisory/release date, affected versions, fixed version, CVE
  identifiers and the source/tag evidence in the refresh review.
- Do not infer safety from a green project CI run: lightweight CI does not build
  or execute Chromium.

## Source refresh procedure

1. Preserve the current `tv-development` branch and parent submodule gitlink as
   a known-good reference. Never force-push or rewrite the accepted baseline.
2. Create a separate source integration branch from the current TV source pin.
3. Fetch the exact official Brave stable tag and verify its signed tag and
   resolved commit. Record the corresponding Chromium version from the source.
4. Compare the official tag with the TV branch. If histories have diverged,
   perform a deliberate merge/rebase in the integration branch; do not simply
   edit `upstream.json` or replace the whole TV branch.
5. Review conflicts and the complete diff, especially Android manifests,
   Java/Kotlin, GN/build files, Chromium DEPS/CIPD pins, product flags, TV
   remote-input handling, resources and regression tests.
6. Retain or re-apply TV-specific changes only after checking whether upstream
   has changed the surrounding APIs or behavior. Remove obsolete downstream
   patches when upstream has incorporated equivalent fixes.
7. Update `upstream.json` only when the merged source package actually reports
   the new Chromium version and contains the verified upstream commit as an
   ancestor. Keep the tag, commit and version exact.
8. Verify that `tools/checkout.py` accepts the new ancestry and version.
   Update the parent `brave/` submodule gitlink to the reviewed merge commit.
9. Run project tests, strict typing and Nix checks, plus source-side TV
   resource/remote regression workflows. Fix failures and repeat.
10. When a suitable full builder is available, run blocking Android analysis,
    build API 29 APKs for each supported ABI, and inspect generated GN args,
    merged manifest minSdk, ABI, signatures and provenance.
11. Run Android TV emulator and physical-device acceptance before promoting
    the source pin. Include D-pad/OK/Back, pointer mode, focus recovery, tabs,
    Shields, downloads, media playback, website compatibility and API 29 launch.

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

The current modern Chromium line is intentionally retained; Android 9/API 28
is not a target. Android 10/API 29 is the intended minimum, but it remains
unverified until a full build of the exact source pin confirms the GN values
and merged APK manifest. Keep the current source pin unchanged until a
security refresh is reviewed and the relevant validation gates pass.
