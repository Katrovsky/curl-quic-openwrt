import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "prepare-release.py"


class PrepareReleaseTest(unittest.TestCase):
    def test_complete_release(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = root / "package/curl-quic"
            package.mkdir(parents=True)
            (package / "Makefile").write_text(
                "PKG_VERSION:=8.24.0\nPKG_RELEASE:=1\nOPENSSL_VERSION:=3.5.10\n"
                "NGTCP2_VERSION:=1.27.0\nNGHTTP3_VERSION:=1.20.0\n", encoding="utf-8")
            published = root / "published"
            (published / "keys").mkdir(parents=True)
            for key in ("curl-quic.pem", "curl-quic.pub"):
                (published / "keys" / key).write_bytes(key.encode())
            manifest = {"series": {}}
            for series, fmt in (("24.10", "ipk"), ("25.12", "apk")):
                manifest["series"][series] = {
                    "format": fmt, "releases": [series + ".1"],
                    "sdk_by_arch": {"x86_64": series + ".1"}}
                directory = published / "feeds" / series / "x86_64"
                directory.mkdir(parents=True)
                name = ("curl-quic_8.24.0-r1_x86_64.ipk" if fmt == "ipk"
                        else "curl-quic-8.24.0-r1.apk")
                (directory / name).write_bytes(b"package")
                for index in (("Packages", "Packages.gz", "Packages.sig")
                              if fmt == "ipk" else ("packages.adb",)):
                    (directory / index).write_bytes(b"index")
            (published / "feed-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            env = dict(os.environ, GITHUB_REPOSITORY="Example/project",
                       PUBLISHED_DIR="published", RELEASE_DIR="release-assets")
            subprocess.run([sys.executable, "-B", str(SCRIPT)], cwd=root, env=env, check=True)
            assets = root / "release-assets"
            sums = (assets / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(sums), 5)
            for line in sums:
                digest, filename = line.split("  ", 1)
                self.assertEqual(hashlib.sha256((assets / filename).read_bytes()).hexdigest(), digest)
            self.assertTrue((assets / "curl-quic-8.24.0-r1-x86_64.ipk").is_file())
            self.assertTrue((assets / "curl-quic-8.24.0-r1-x86_64.apk").is_file())
            with zipfile.ZipFile(assets / "curl-quic-feed.zip") as archive:
                self.assertIn("feeds/24.10/x86_64/Packages.sig", archive.namelist())
                self.assertIn("feeds/25.12/x86_64/packages.adb", archive.namelist())
                self.assertIn("keys/curl-quic.pem", archive.namelist())
            self.assertIn("https://example.github.io/project/",
                          (root / "release-notes.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
