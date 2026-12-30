from pathlib import Path
import json
import re
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
TV = ROOT / "brave" / "android" / "java"
ANDROID = "{http://schemas.android.com/apk/res/android}"


class TvResourceContractTests(unittest.TestCase):
    def test_launcher_is_discoverable_by_android_tv(self) -> None:
        manifest = (TV / "AndroidManifest.xml").read_text()
        alias = re.search(
            r"<activity-alias\b(?P<body>.*?)</activity-alias>",
            manifest,
            flags=re.DOTALL,
        )
        self.assertIsNotNone(alias, "TV launcher activity alias is missing")
        assert alias is not None
        body = alias.group("body")
        self.assertIn('android:name="org.chromium.chrome.browser.tv.TvLauncher"', body)
        self.assertIn(
            'android:targetActivity="org.chromium.chrome.browser.document.ChromeLauncherActivity"',
            body,
        )
        self.assertIn('android:exported="true"', body)
        self.assertIn('android:label="@string/app_name"', body)
        self.assertIn('android:banner="@drawable/brave_tv_banner"', body)
        self.assertIn('android.intent.category.LEANBACK_LAUNCHER', body)

    def test_tv_label_and_launcher_drawables_are_wired(self) -> None:
        strings = ET.parse(TV / "res/values-television/brave_strings.xml").getroot()
        app_name = strings.find("string[@name='app_name']")
        self.assertIsNotNone(app_name)
        assert app_name is not None
        self.assertEqual((app_name.text or "").strip(), "Brave TV")

        drawables = ET.parse(TV / "res/values-television/brave_drawables.xml").getroot()
        launcher = drawables.find("drawable[@name='ic_launcher']")
        self.assertIsNotNone(launcher)
        assert launcher is not None
        self.assertEqual((launcher.text or "").strip(), "@drawable/brave_tv_icon")

        # API 26-32 must not reference the API 33-only monochrome layer.
        adaptive = ET.parse(TV / "res/drawable-television-v26/ic_launcher.xml").getroot()
        self.assertIsNotNone(adaptive.find("background"))
        self.assertIsNotNone(adaptive.find("foreground"))
        self.assertIsNone(adaptive.find("monochrome"))

        # Android 13+ receives the optional themed-icon monochrome layer.
        modern_adaptive = ET.parse(TV / "res/drawable-television-v33/ic_launcher.xml").getroot()
        self.assertIsNotNone(modern_adaptive.find("background"))
        self.assertIsNotNone(modern_adaptive.find("foreground"))
        self.assertIsNotNone(modern_adaptive.find("monochrome"))

    def test_public_readme_does_not_link_an_upstream_rhenium_apk(self) -> None:
        readme = (ROOT / "README.md").read_text()
        self.assertIn("Brave TV (provisional)", readme)
        self.assertIn("There is no installable Brave TV APK yet.", " ".join(readme.split()))
        self.assertNotIn("github.com/smolcars/rhenium/releases", readme)
        self.assertNotIn("rhenium-0.1.1", readme)

    def test_tv_banner_keeps_the_16_by_9_contract(self) -> None:
        banner = ET.parse(TV / "brave-res/drawable/brave_tv_banner.xml").getroot()
        self.assertEqual(banner.attrib[ANDROID + "width"], "160dp")
        self.assertEqual(banner.attrib[ANDROID + "height"], "90dp")
        self.assertEqual(banner.attrib[ANDROID + "viewportWidth"], "320")
        self.assertEqual(banner.attrib[ANDROID + "viewportHeight"], "180")

    def test_android_remote_adapter_preserves_key_event_semantics(self) -> None:
        controls = (
            TV / "org/chromium/chrome/browser/tv/TvBrowserControls.java"
        ).read_text()
        for key in (
            "KEYCODE_DPAD_UP",
            "KEYCODE_DPAD_DOWN",
            "KEYCODE_DPAD_LEFT",
            "KEYCODE_DPAD_RIGHT",
            "KEYCODE_DPAD_CENTER",
            "KEYCODE_ENTER",
        ):
            self.assertIn(key, controls)
        for event in (
            "event.getRepeatCount()",
            "event.isCanceled()",
            "event.getEventTime()",
            "KeyEvent.ACTION_DOWN",
            "KeyEvent.ACTION_UP",
        ):
            self.assertIn(event, controls)
        self.assertIn("mInput.onKey(", controls)
        self.assertIn("if (!exitPageFullscreen() && !mInput.back()) showControls();", controls)

    def test_current_source_toolchain_matches_the_nix_shell(self) -> None:
        package = json.loads((ROOT / "brave/package.json").read_text())
        engines = package["devEngines"]
        node_requirement = engines["runtime"]["version"]
        pnpm_requirement = engines["packageManager"]["version"]
        flake = (ROOT / "flake.nix").read_text()

        self.assertEqual(node_requirement, ">=24.16.0 <25.0.0")
        self.assertEqual(pnpm_requirement, ">=11.11.0")
        self.assertIn("nodejs_24", flake)
        self.assertIn("(pnpm.override { nodejs-slim = nodejs_24; })", flake)

    def test_api_29_build_floor_and_source_lock_stay_aligned(self) -> None:
        workflow = (ROOT / ".github/workflows/android-build.yml").read_text()
        self.assertIn("--gn=default_min_sdk_version:29", workflow)
        self.assertIn("--gn=android_ndk_api_level:29", workflow)
        self.assertIn("sdkVersion:'29'", workflow)

        lock = json.loads((ROOT / "upstream.json").read_text())
        package = json.loads((ROOT / "brave/package.json").read_text())
        source_chromium = package["config"]["projects"]["chrome"]["tag"]
        self.assertEqual(source_chromium, lock["chromium"])
        self.assertEqual(lock["chromium"], "155.0.8059.85")


    def test_remote_focus_regressions_remain_in_source(self) -> None:
        presentation = (TV / "org/chromium/chrome/browser/tv/presentation/TvPresentation.kt").read_text()
        for token in ("FocusRequester", "focusRequester", "focusProperties",
                      "ViewCompositionStrategy.DisposeOnDetachedFromWindowOrReleasedFromPool"):
            self.assertIn(token, presentation)

        navigation = (ROOT / "brave/android/javatests/org/chromium/chrome/browser/tv/TvPresentationTest.java").read_text()
        for token in ("narrowHomeShortcutsKeepFocusAndCallbacks",
                      "narrowControlsUpdateAndBackRetainInvokerFocus",
                      "menuIconsAndLongLabelsKeepUniformTargets",
                      "longPanelTitleKeepsConservativeActionsReachable",
                      "braveTvLauncherMarkScalesWithSystemIconBounds",
                      "pressDPadUp", "pressDPadRight", "pressDPadDown",
                      "pressDPadLeft", "pressDPadCenter", "pressBack"):
            self.assertIn(token, navigation)

        startup = (ROOT / "brave/android/javatests/org/chromium/chrome/browser/tv/TvStartupTest.java").read_text()
        self.assertIn("homeLaunchNeverPaintsMobileToolbar", startup)
        self.assertIn("assertFalse(", startup)
        self.assertIn("exposed.get()", startup)


if __name__ == "__main__":
    unittest.main()
