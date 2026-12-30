# Brave TV development privacy status

> **Pre-release notice — not a published privacy policy.** There is no
> installable Brave TV APK at this time. This page must not be presented as a
> completed legal privacy policy or used to make release data-practice claims.

Brave TV is an independent Android TV / Google TV browser project built from
Brave and Chromium source. It is not an official Brave release. The product
name, application ID, distribution channel and public privacy contact remain
provisional.

A release-specific privacy review is still required. It must inspect the exact
source pin and built APK, including:
- browser and search-provider requests, website traffic and local browser storage;
- Shields/filter update endpoints and security/reputation services;
- telemetry, diagnostics, crash reporting and analytics flags;
- permissions and access to microphone, downloads, files and external intents;
- optional phone-remote pairing, local-network traffic, authentication and
  transport encryption;
- upstream Brave/Chromium components and third-party SDKs.

The development phone remote currently uses **unencrypted local HTTP**. Do not
use it for passwords or sensitive text. It must be replaced with authenticated,
encrypted transport or removed before public release.

Normal browser use will involve websites and any selected search provider
receiving network requests. Browser storage may include tabs, history,
bookmarks, cookies, site storage, cache, downloads and preferences. Private
browsing is not anonymity from websites, network operators or internet
providers. Exact retention and network behavior must be confirmed from the
release build.

Do not reuse historical Rhenium package identifiers, support addresses or
privacy statements for Brave TV. A named project privacy contact, complete
data-flow inventory, retention/deletion explanation and legally reviewed
policy are release blockers.
