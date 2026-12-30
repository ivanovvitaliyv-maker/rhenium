# Brave TV development privacy notes

> **Draft only — not a published privacy policy.** Brave TV has no public APK or
> release package yet. This document records known development-stage behavior;
> it is not a legal representation that every upstream component or network
> path has been audited. A release-specific policy, named privacy contact and
> data-flow review are required before distribution.

## Product and account status

Brave TV is an independent Android TV / Google TV browser project built from
Brave and Chromium source. It is not an official Brave release. The final
application ID, distribution channel and support contact have not been set.
Do not use the historical Rhenium package identity or its support address for
this project.

## Browser and website traffic

When a future build is used to browse, the browser will need to contact websites,
the selected search provider and any services those pages load. Those services
may receive the device's network address, browser request information, cookies
and information submitted by the user. Their own privacy terms apply.

Normal browser features can store tabs, history, bookmarks, cookies, site
storage, cache, downloads and preferences locally. Private browsing is intended
to isolate a session from normal browsing; it does not make activity anonymous
to websites, the network operator or the internet provider. Downloads and
explicitly saved data may remain on the device.

Brave Shields and filter lists are part of the planned browser functionality.
The precise update endpoints, telemetry behavior, crash reporting and all
retained upstream component network requests must be re-audited against the
final build before publication. Do not rely on historical Rhenium privacy
statements as evidence for Brave TV.

## Optional phone remote

The current development design supports an optional phone controller on the
same local network, after approval on the TV. The implementation currently
uses **unencrypted local HTTP**. Network participants may be able to observe
remote commands and entered text. Do not use it for passwords or sensitive
information. Encrypted authenticated transport is a release blocker.

## Permissions and external applications

Websites may request Android capabilities such as camera, microphone or
location, subject to the browser and operating-system permission flows.
Downloaded APKs are handed to Android's package installer; the browser must
not install them silently. The exact permission set and external-app behavior
must be checked from the final merged manifest and on supported TV devices.

## Contact and requests

There is no dedicated Brave TV privacy contact yet. Until one is established,
project questions can be raised through the public
[GitHub issue tracker](https://github.com/ivanovvitaliyv-maker/rhenium/issues).
Do not include passwords, browsing records or other sensitive information in
public issues. A private contact and a data-retention/deletion process must be
published before a public release.

## Publication gate

Before distribution, replace this draft with a reviewed policy that names the
legal project operator and contact, accurately describes the exact release
package and its data flows, identifies analytics/crash/update services and
retention, explains user rights and deletion requests, and has an effective
date. Review the actual APK, not only this source repository.
