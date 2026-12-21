import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class JekyllFeedTest(unittest.TestCase):
    def test_generate_and_regenerate(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            output, incoming = root / "site", root / "incoming"
            for series, fmt in (("24.10", "ipk"), ("25.12", "apk")):
                version = series + ".0"
                arch = "x86_64"
                metadata = {
                    "builds": [{"arch": arch, "sdk": version}],
                    "platforms": {version: [{"target": "x86", "subtarget": "64", "arch": arch}]},
                }
                platform = incoming / f"platforms-{series}"
                platform.mkdir(parents=True)
                (platform / "series.json").write_text(json.dumps(metadata))
                feed = incoming / f"feed-{series}-{arch}" / arch
                feed.mkdir(parents=True)
                files = ["Packages", "Packages.gz", "Packages.sig", "curl-quic.pub"] if fmt == "ipk" else ["packages.adb", "curl-quic.pem"]
                for name in files + [f"curl-quic-test.{fmt}"]:
                    (feed / name).write_bytes(name.encode())
                versioned = feed / "versioned-index"
                versioned.mkdir()
                for name in (["Packages", "Packages.gz", "Packages.sig"] if fmt == "ipk" else ["packages.adb"]):
                    (versioned / name).write_bytes(("versioned-" + name).encode())
            output.mkdir()
            (output / "index.html").write_text("old")
            (output / ".nojekyll").touch()
            env = dict(os.environ, SITE_DIR=str(output), INCOMING_DIR=str(incoming),
                       BUILT_SERIES='["24.10","25.12"]', BUILD_FINGERPRINT="test",
                       SITE_BASE_URL="https://example.org/curl-quic",
                       REPOSITORY_URL="https://github.com/example/curl-quic")
            command = [sys.executable, "scripts/generate-feed-site.py"]
            subprocess.run(command, cwd=ROOT, env=env, check=True)
            self.assertFalse((output / ".nojekyll").exists())
            self.assertEqual((output / "install.sh").read_bytes(), (ROOT / "install.sh").read_bytes())
            self.assertIn("install.sh", (output / "index.md").read_text())
            self.assertFalse((output / "index.html").exists())
            self.assertIn("theme: jekyll-theme-midnight", (output / "_config.yml").read_text())
            leaf = (output / "25.12.0/x86/64/index.md").read_text()
            self.assertIn("layout: default", leaf)
            self.assertIn("/etc/apk/repositories.d/customfeeds.list", leaf)
            self.assertIn('echo "https://example.org/curl-quic/25.12.0/x86/64/packages.adb"', leaf)
            self.assertNotIn("grep -qxF", leaf)
            self.assertIn("[curl-quic-test.apk](https://example.org/curl-quic/feeds/25.12/x86_64/curl-quic-test.apk)", leaf)
            self.assertEqual((output / "25.12.0/x86/64/packages.adb").read_bytes(), b"versioned-packages.adb")
            self.assertTrue((output / "24.10.0/x86/64/Packages.sig").exists())
            self.assertTrue((output / "24.10.0/x86/index.md").exists())
            self.assertTrue((output / "25.12.0/targets/x86/64/index.md").exists())
            env["BUILT_SERIES"] = "[]"
            subprocess.run(command, cwd=ROOT, env=env, check=True)
            self.assertEqual(leaf, (output / "25.12.0/x86/64/index.md").read_text())


if __name__ == "__main__":
    unittest.main()
