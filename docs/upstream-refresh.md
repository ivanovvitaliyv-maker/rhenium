# Brave upstream refresh gate

**Status: preparation only. No upstream source update is being merged.**

## Current pinned baseline — 30 December 2026

- Parent project: `ivanovvitaliyv-maker/rhenium`.
- Owned Brave source fork: `ivanovvitaliyv-maker/brave-tv-core`, branch `tv-development`.
- Current parent `brave/` submodule gitlink: `c8a6c0d0377610148bc27230a1b8032c58cac1b7`.
- Current source lock: Brave `v1.97.59`, Brave Core commit `c7357bfd2a76c2467ba1ae62593a81ae92c05205`, Chromium `155.0.8059.85`.
- The source package reports Brave `1.97.59` and Chromium `155.0.8059.85`; these match `upstream.json`.
- Intended Android floor: API 29 / Android 10. Android 9 / API 28 is deliberately excluded to retain the modern Chromium line.
- No APK has been built from this exact source pin. API 29 is not yet a verified runtime or manifest result.

Keep the known-good source pin unchanged while preparing a separate refresh. Never update `upstream.json` just to make a version number look current.

## Upstream release watch

The official Brave release channel lists stable `1.101.68` (22 December 2026), paired with Chromium `159.0.8154.113`; the GitHub release includes Android APK assets. Its signed Brave Core tag resolves to `7f787fb072e48b9d49afea29a657e411b96e5d10`. The `1.101.67` tag is the preceding Android release and uses the same Chromium revision. `1.101.68` is the candidate to assess, not an instruction to merge it.

The `1.102` line is prerelease at this audit date (for example `1.102.73`, Chromium `160.0.8195.60`, dated 29 December). Do not use Beta or Nightly as the production pin simply because it has a higher version number.

Official references:
- [Brave release history](https://versions.brave.com/history/)
- [Brave release notes](https://brave.com/latest/)
- [Brave Browser releases](https://github.com/brave/brave-browser/releases)
- [Brave release schedule](https://github.com/brave/brave-browser/wiki/Brave-Release-Schedule)
- [Chromium security announcements](https://chromereleases.googleblog.com/)

The 30 December comparison against Brave Core `v1.101.68` reports a diverged history from common ancestor `34a4ddf56c9f1b909ff96d180a2e013d473f2d9a`: the current TV branch is 567 commits ahead and 2,090 commits behind the official stable tag. The official `v1.101.68` tag signature verifies as valid. This is a large integration, not a routine version bump. The initial GitHub compare response exposes up to 300 changed paths per side; at least 124 paths overlap in that returned window, including `DEPS`, top-level and Android GN files, `android/java/AndroidManifest.xml`, `BraveActivity.java`, tab-management, bookmark, New Tab Page and preference code. This is an initial risk inventory, not a complete merge-conflict list; generate a full tree-to-tree diff on a full checkout before resolving the refresh. A separate assessment branch `upstream/v1.101.68-assessment` has been created at the current TV source commit; it is an untouched rollback-safe starting point, not an upstream merge. Recompute the comparison if either branch moves before the refresh begins.

See the [candidate-specific Brave 1.101.68 assessment](upstream-v1.101.68-assessment.md) for verified tag signatures, source divergence, overlapping Android paths and the candidate's newer Node/pnpm requirements.

## Security-update policy

1. Check Brave stable releases and Android release notes at least weekly. Check Chromium security announcements at the same time.
2. Start an expedited assessment when Brave publishes a stable Android/Chromium security update, especially when an issue is known exploited or rated critical/high. Do not wait for the next routine review.
3. Record the release channel, publication date, Brave tag, signed tag object, resolved Brave Core commit, Chromium version and Android release notes. Verify the tag signature and compare the tag's `package.json` Chromium pin.
4. Distinguish stable from Beta/Nightly using the official release channel/history, not version number alone.
5. Create a new source integration branch from the current `tv-development` commit. Preserve `tv-development` and the parent gitlink as rollback points.
6. Merge the selected official stable Brave Core tag into that branch. Resolve and review conflicts in TV input/navigation, Android manifests/resources, package removals, GN/build configuration, Chromium patches and dependency pins. Do not cherry-pick only the Chromium version number.
7. Run patch applicability checks against the exact newly pinned Chromium source; inspect every downstream patch and its resulting source. Re-run product payload and disabled-feature checks.
8. Update `upstream.json` only after the merged source package actually reports the selected Chromium version and contains the verified upstream commit as an ancestor.
9. Update the parent submodule gitlink in a separate project integration branch. Keep source branch, gitlink and lock synchronized.
10. Run project tests, strict mypy, Nix checks, source resource validation and the Android build. Verify API 29, merged manifest, ABI, signature, checksums and provenance. Then run remote/navigation, Shields, tabs, downloads, playback and lifecycle acceptance.

For a security update, the release notes and Chromium security changelog must be reviewed before integration. A successful merge or CI run alone does not establish that the fix is present in the generated APK.

## Build and verification gate

The lightweight GitHub-hosted checks validate project tooling, source resources and pure-Java input policy. They do not compile Chromium. The full APK workflow still requires a persistent high-memory Linux builder; it is currently unavailable. Development can continue without APKs, but no source refresh can be declared build-verified.

When build capacity returns, verify all intended ABIs independently:
- ARM32 for compatible 32-bit Android TV boxes.
- ARM64 for modern Android TV hardware and Pixel-class devices.
- x86-64 for emulator coverage.

For each build, retain the exact source/project commits, `upstream.json`, GN arguments, merged manifest/badging, APK SHA-256, signer details and build logs. Do not relabel old artifacts as builds of a newer source pin.

## Current decision

Keep Brave `v1.97.59` / Chromium `155.0.8059.85` pinned. Prepare, but do not merge, the `v1.101.68` stable candidate until current-source ancestry, patch conflicts, product removals, API 29 compatibility and the full build can be validated.
