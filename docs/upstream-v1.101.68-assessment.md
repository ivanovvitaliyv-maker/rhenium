# Brave 1.101.68 upstream assessment

**Decision: assess in isolation; do not merge or change the current source lock yet.**

## Candidate identity

- Channel: official Brave stable.
- Release: `v1.101.68`, published 22 December 2026.
- Brave Browser tag object: `d746ba47a501350d39def4cf4bbf2c68b85591f3`; resolves to commit `0c1f04c0229aec50ac924dd84273bc1508b05f83`. GitHub reports the tag signature valid.
- Brave Core tag object: `61548356e126cdf74c7267fa03bd7c07d47ee6a4`; resolves to commit `7f787fb072e48b9d49afea29a657e411b96e5d10`. GitHub reports the tag signature valid.
- Chromium pin in Brave Core `package.json`: `159.0.8154.113`.
- Android stable release notes identify Chrome/Chromium 159.0.8154.112 for Android and state that Android receives the corresponding desktop security fixes unless noted.

## Current TV fork comparison

- Current TV source: `c8a6c0d0377610148bc27230a1b8032c58cac1b7`.
- Common ancestor: `34a4ddf56c9f1b909ff96d180a2e013d473f2d9a`.
- Against official Brave Core `v1.101.68`: TV fork is **567 commits ahead** and **2,090 commits behind**.
- A separate branch, `upstream/v1.101.68-assessment`, has been created at the current TV source commit. It is an untouched starting point and rollback reference, not a merge.

### Initial overlapping-path scan

The GitHub compare response returned at most 300 changed paths for each side. Among those returned paths, 124 occurred on both sides; 117 were under `android/`. This is a partial overlap sample, not a complete conflict count.

Examples of high-risk overlaps:
- `android/java/AndroidManifest.xml`
- `android/BUILD.gn`
- `android/brave_java_sources.gni`
- `android/features/tab_ui/BUILD.gn`
- `android/features/tab_ui/java/src/org/chromium/chrome/browser/tasks/tab_management/BraveTabListEditorManager.java`
- Android tab UI string resources and translations
- Root `BUILD.gn`, `DEPS`, and `EXTRA_DEPS`

The merge therefore needs a full-history source checkout and a real merge/conflict review. The partial path sample must not be used as a complete merge plan.

## Toolchain compatibility

The current pinned TV source package requires Node `>=24.16.0 <25.0.0` and pnpm `>=11.11.0`. The parent Nix shell provides Node 24 and its recorded environment has pnpm 11.27.0, so this is compatible with the **current** source pin.

The candidate Brave Core `v1.101.68` package requires Node `>=26.13.1 <27.0.0` and pnpm `>=11.28.11`. The current parent Nix shell uses `nodejs_24`; it will **not** satisfy that candidate. Before merging `v1.101.68`, check the pinned Nixpkgs revision for a suitable Node 26 package, update the Nix shell and toolchain assertions, regenerate the lock if required, and rerun project checks. Do not silently use a global Node installation.

## Security priority

Chrome/Chromium 159 stable on 17 December lists 16 security fixes, including critical `CVE-2026-155242` (FileAPI use-after-free) and high `CVE-2026-155243` (XML use-after-free). The Android 159 release states that it receives the corresponding desktop security fixes unless otherwise noted. Brave 1.101.68 release notes additionally list a security fix rejecting JavaScript rules from the element picker. These are reasons to prioritize assessment, not proof that each issue is reachable in this TV fork or that a fix is already integrated.

Sources:
- [Brave 1.101.68 release](https://github.com/brave/brave-browser/releases/tag/v1.101.68)
- [Brave 1.101.68 release notes](https://brave.com/latest/)
- [Chrome 159 stable security update](https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01147941507.html)
- [Chrome for Android 159 update](https://chromereleases.googleblog.com/2026/12/)

## Required next steps

1. Preserve the current source and parent gitlink as rollback points.
2. Update the isolated assessment branch with the exact signed Brave Core tag; inspect all merge conflicts and the full diff, not only the compare sample.
3. Reconcile renamed/moved files, product flags, Android manifest/resources, GN/DEPS, Chromium patches and TV-specific remote input/focus behavior.
4. Upgrade the Nix toolchain to satisfy Node 26.13.1 and pnpm 11.28.11 before adopting this candidate.
5. Update `upstream.json` only when the merged source package actually reports Chromium `159.0.8154.113` and contains the verified upstream commit as an ancestor.
6. Run project tests, source-side TV validation, patch applicability and product-payload checks. Full Android build and device acceptance remain mandatory before promotion.

The current pin remains Brave `1.97.59` / Chromium `155.0.8059.85`. No source lock, parent submodule pointer or production branch has been changed by this assessment.
