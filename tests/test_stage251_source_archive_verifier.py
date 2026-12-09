import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest
import warnings
import zipfile

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "verify-stage251-source-archive.py"


class SourceArchiveVerifierTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def make_zip(self, name, entries):
        path = self.root / name
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
                for item in entries:
                    if len(item) == 3:
                        member, payload, mode = item
                        info = zipfile.ZipInfo(member)
                        info.external_attr = mode << 16
                        archive.writestr(info, payload)
                    else:
                        member, payload = item
                        archive.writestr(member, payload)
        return path

    def run_audit(self, path, expected=None):
        command = [sys.executable, str(SCRIPT), str(path)]
        if expected:
            command += ["--expected-sha256", expected]
        return subprocess.run(command, text=True, capture_output=True)

    def test_valid_archive_and_sha(self):
        path = self.make_zip("valid.zip", [("app.js", b"const ok=true;"), ("tests/check.js", b"assert(true);")])
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        result = self.run_audit(path, digest)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('"crc": "PASS"', result.stdout)
        self.assertIn('"extraction_performed": false', result.stdout)

    def test_sha_mismatch_fails(self):
        path = self.make_zip("hash.zip", [("file.txt", b"content")])
        result = self.run_audit(path, "0" * 64)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SHA-256 mismatch", result.stderr)

    def test_parent_traversal_fails(self):
        path = self.make_zip("traversal.zip", [("../outside.txt", b"x")])
        result = self.run_audit(path)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("parent traversal", result.stderr)

    def test_absolute_path_fails(self):
        path = self.make_zip("absolute.zip", [("/tmp/outside.txt", b"x")])
        result = self.run_audit(path)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("absolute member path", result.stderr)

    def test_duplicate_member_fails(self):
        path = self.make_zip("duplicate.zip", [("same.txt", b"one"), ("same.txt", b"two")])
        result = self.run_audit(path)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate member path", result.stderr)

    def test_symlink_fails(self):
        path = self.make_zip("symlink.zip", [("link", b"target", 0o120777)])
        result = self.run_audit(path)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("symbolic link member", result.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
