from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "brave/android/java/org/chromium/chrome/browser/tv/TvRemoteInput.java"
SOURCE_CONTRACT = ROOT / "brave/tools/tv-tests/TvRemoteInputContractTest.java"


class TvInputTests(unittest.TestCase):
    def test_remote_events_through_the_public_input_interface(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            commands = [
                ["javac", "-Xlint:all", "-Werror", "-d", str(output / "classes"),
                 str(SOURCE), str(ROOT / "tests/java/TvRemoteInputTest.java")],
                ["java", "-ea", "-cp", str(output / "classes"), "TvRemoteInputTest"],
            ]
            for command in commands:
                result = subprocess.run(command, cwd=output, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


    def test_extended_pinned_remote_input_contract(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            classes = output / "classes"
            classes.mkdir()
            commands = [
                ["javac", "-Xlint:all", "-Werror", "-d", str(classes),
                 str(SOURCE), str(SOURCE_CONTRACT)],
                ["java", "-ea", "-cp", str(classes), "TvRemoteInputContractTest"],
            ]
            for command in commands:
                result = subprocess.run(command, cwd=output, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("12 tests passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
