import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest
import zipfile

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "package-stage301-source.py"


class Stage301SourceArchiveTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.temp.name)
        self.project = self.root / "project"
        self.project.mkdir()
        required = [
            "BUILD_MANIFEST.json",
            "BUILD_PACKAGE_MANIFEST_STAGE301.json",
            "android-wrapper/settings.gradle.kts",
            "android-wrapper/build.gradle.kts",
            "android-wrapper/app/build.gradle.kts",
            "android-wrapper/app/src/main/AndroidManifest.xml",
        ]
        for name in required:
            path = self.project / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("source:" + name, encoding="utf-8")
        (self.project / "android-wrapper/app/build/outputs/apk/debug").mkdir(parents=True)
        (self.project / "android-wrapper/app/build/outputs/apk/debug/app-debug.apk").write_bytes(b"generated-apk")
        (self.project / "backend/node_modules/example").mkdir(parents=True)
        (self.project / "backend/node_modules/example/package.json").write_text("{}", encoding="utf-8")
        (self.project / "www/app.js").parent.mkdir(parents=True, exist_ok=True)
        (self.project / "www/app.js").write_text("runtime", encoding="utf-8")
        executable = self.project / "scripts" / "ci-check.sh"
        executable.parent.mkdir(parents=True, exist_ok=True)
        executable.write_text("#!/bin/sh\\necho ok\\n", encoding="utf-8")
        executable.chmod(0o755)
        self.output = self.root / "out" / "source.zip"

    def tearDown(self):
        self.temp.cleanup()

    def run_packager(self, output=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.project), str(output or self.output)],
            check=True, capture_output=True, text=True
        )

    def test_keeps_gradle_build_files_but_excludes_build_output_directories(self):
        self.run_packager()
        with zipfile.ZipFile(self.output) as archive:
            names = set(archive.namelist())
            self.assertIn("android-wrapper/app/build.gradle.kts", names)
            self.assertIn("android-wrapper/build.gradle.kts", names)
            self.assertIn("android-wrapper/settings.gradle.kts", names)
            self.assertIn("www/app.js", names)
            self.assertEqual((archive.getinfo("scripts/ci-check.sh").external_attr >> 16) & 0o777, 0o755)
            self.assertNotIn("android-wrapper/app/build/outputs/apk/debug/app-debug.apk", names)
            self.assertFalse(any("/node_modules/" in "/" + name for name in names))
            self.assertIsNone(archive.testzip())

    def test_archive_is_reproducible(self):
        self.run_packager()
        first = hashlib.sha256(self.output.read_bytes()).hexdigest()
        second_path = self.root / "out" / "source-second.zip"
        self.run_packager(second_path)
        second = hashlib.sha256(second_path.read_bytes()).hexdigest()
        self.assertEqual(first, second)

    def test_missing_android_gradle_file_fails_closed(self):
        (self.project / "android-wrapper/app/build.gradle.kts").unlink()
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(self.project), str(self.output)],
            capture_output=True, text=True
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("android-wrapper/app/build.gradle.kts", result.stderr)


if __name__ == "__main__":
    unittest.main()
