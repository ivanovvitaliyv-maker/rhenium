# Brave upstream refresh gate

## Decision

Do not move the production project pin directly from Brave 1.97.59 to 1.101.68 by changing `upstream.json` alone. The newer stable tag is real and verified, but the current TV source branch and the newer upstream tag have diverged substantially. The source refresh must be performed as a reviewed source-integration operation, not a version-number edit.

## Verified source state (28 December 2026)

- Parent project: `ivanovvitaliyv-maker/rhenium`, default branch `master`.
- Project source submodule: `brave`, URL `https://github.com/ivanovvitaliyv-maker/brave-tv-core.git`.
- Current project gitlink / owned source branch `tv-development`: `d29273ea6c5949cf82e8cc32e3bff9b869b4ff38`.
- Current lock: Brave `v1.97.59`, lock commit `c7357bfd2a76c2467ba1ae62593a81ae92c05205`, Chromium `155.0.8059.85`.
- Newer official stable candidate: Brave `v1.101.68`, signed tag resolving to commit `7f787fb072e48b9d49afea29a657e411b96e5d10`, Chromium `159.0.8154.113` (release dated 22 December 2026).
- The current TV source commit is a descendant of the current lock commit. The current build helper explicitly checks this ancestry and requires the source package's Chromium version to match `upstream.json`.

## Divergence evidence

GitHub's compare endpoint reports that the current `tv-development` branch and official Brave `v1.101.68` have diverged from common ancestor `34a4ddf56c9f1b909ff96d180a2e013d473f2d9a`:

- Current TV branch side: 545 commits.
- New official stable side: 2,090 commits.
- The compare status is `diverged`, not `ahead` or `behind`.

This is a substantial integration, with likely overlapping Android, Chromium, GN, build and Brave product changes. The counts are GitHub's compare counts, not a promise that every commit can or should be merged one-for-one.

## Required refresh procedure

1. Preserve the existing `tv-development` branch and current `d29273e` project gitlink as the known-good historical source state. Do not force-push or rewrite it.
2. Create a separate source integration branch from the current TV source commit. Fetch the signed official Brave `v1.101.68` tag and verify the tag/commit identity.
3. Merge the official tag into that integration branch. Resolve conflicts deliberately, retaining TV-specific input/navigation, product-removal, package and Android changes where still applicable. Do not blindly choose either side for whole files.
4. Review the complete merge diff, especially Android manifests/resources/Java/Kotlin, GN files, Brave product flags, Chromium DEPS/CIPD pins, build scripts and TV-specific tests.
5. Update `upstream.json` only after the merged source package actually reports Chromium `159.0.8154.113`. Its `commit` must be the exact official tag commit used as the ancestry anchor, and its `tag` must identify the verified tag.
6. Confirm `tools/checkout.py` accepts the new lock/source ancestry and Chromium version. It intentionally rejects a source revision that does not contain the lock commit or whose package Chromium version differs.
7. Update the parent project's `brave/` submodule gitlink to the reviewed merge commit. Keep the parent source lock, submodule pointer and source branch in sync.
8. Run project tests, strict mypy and Nix flake checks. Then build API 30 APKs with blocking Android analysis. Verify merged manifest minSdk, native ABI, signatures and provenance.
9. Run Android TV regressions on an emulator and physical hardware before treating the refresh as accepted. Re-check remote navigation, focus, pointer mode, tabs, Shields, downloads, background playback and website compatibility.

## Build infrastructure gate

The lightweight Project checks workflow is green, but it does not compile Chromium. The manual Android APK workflow requires the self-hosted Linux runner labelled `brave-tv-builder` on the persistent builder with its existing Nix environment and Chromium cache.

As of this audit, GitHub Actions has no run for workflow ID `469655359` (`.github/workflows/android-build.yml`). Therefore there is no current-pin API 30 APK artifact or successful current-pin Android build to cite. Do not infer that a runner is online from the workflow being present.

## Release blockers that remain separate from the source refresh

- Give the app its independent final application ID, launcher identity and signing key. Never reuse official Brave or upstream Rhenium signing credentials.
- Validate API 30 at runtime on supported devices, not just in GN arguments or manifest metadata.
- Validate ARM32, ARM64 and x86-64 separately.
- Validate 4K output, HDR formats, audio codecs and multichannel/passthrough only on actual supported device/display/receiver chains. Do not promise universal Dolby Vision, Atmos or DRM support.
- Complete the product/trademark and third-party license/notice review before public distribution.

## Current decision

Keep the current source pin unchanged until the full source merge, CI, API 30 builds and TV acceptance gates pass. If the builder is not yet registered, register it on the existing persistent Linux build machine from the repository's **Settings → Actions → Runners** page; do not share its one-time registration token in chat.


## Follow-up audit (30 December 2026)

The historical 28 December source snapshot above is superseded by the following
TV-only work; its upstream divergence assessment remains relevant.

- Current TV source branch: `tv-development`, commit
  `668aee89a25084f703cfa54df302686fc933b463`.
- This revision adds a host-JVM regression suite for the production
  `TvRemoteInput` policy (12 cases) and expands the native TV presentation
  launcher/remote contracts. The source-side hosted workflow passed, including
  the Java tests, Android XML/branding assertions and `aapt2` resource
  compilation: [run 52748880299](https://github.com/ivanovvitaliyv-maker/brave-tv-core/actions/runs/52748880299).
- Parent project PR #13 is being updated to pin this exact source revision.
- The intended minimum OS has changed from the earlier API 30 plan to Android
  10/API 29, retaining the modern Chromium 155 line. API 29 is still not
  verified by a full build or merged APK manifest.
- The official Brave 1.101.68 / Chromium 159 candidate remains a separate,
  substantial source integration. Do not mix it into the TV regression work or
  update `upstream.json` until the security refresh is reviewed and validated.

The authoritative ongoing process is now
[`upstream-security-updates.md`](upstream-security-updates.md).
