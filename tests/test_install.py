import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SHELL = shutil.which("sh")
if not SHELL and os.name == "nt" and shutil.which("git"):
    candidate = Path(shutil.which("git")).resolve().parent.parent / "bin/sh.exe"
    if candidate.is_file():
        SHELL = str(candidate)


@unittest.skipUnless(SHELL, "POSIX shell required")
class InstallerTest(unittest.TestCase):
    def test_install_and_repeat(self):
        for release, arch, target, manager in (
            ("25.12.7", "aarch64_cortex-a53", "mediatek/filogic", "apk"),
            ("24.10.8", "x86_64", "x86/64", "opkg"),
        ):
            with self.subTest(manager=manager), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                etc, bin_dir = root / "etc", root / "bin"
                etc.mkdir()
                bin_dir.mkdir()
                (etc / "apk/repositories.d").mkdir(parents=True)
                (etc / "opkg").mkdir()
                (etc / "openwrt_release").write_text(
                    f"DISTRIB_ID='OpenWrt'\nDISTRIB_RELEASE='{release}'\n"
                    f"DISTRIB_ARCH='{arch}'\nDISTRIB_TARGET='{target}'\n", encoding="utf-8")
                script = (ROOT / "install.sh").read_text(encoding="utf-8")
                script = script.replace("/etc/", etc.as_posix() + "/").replace("id -u", "printf 0")
                installer = root / "install.sh"
                installer.write_bytes(script.replace("\r\n", "\n").encode())
                stubs = {
                    "id": "echo 0",
                    "wget": 'case "$4" in */keys/*) echo key > "$3";; *) echo index > "$3";; esac',
                    "apk": f'if [ "$1" = --print-arch ]; then echo aarch64; else echo "apk $*" >> "$TEST_LOG"; fi',
                    "opkg": 'echo "opkg $*" >> "$TEST_LOG"',
                    "opkg-key": 'echo "opkg-key $*" >> "$TEST_LOG"',
                }
                for name, body in stubs.items():
                    path = bin_dir / name
                    path.write_bytes(("#!/bin/sh\n" + body + "\n").encode())
                    path.chmod(0o755)
                env = dict(os.environ, PATH=str(bin_dir) + os.pathsep + os.environ["PATH"],
                           TEST_LOG=(root / "log").as_posix())
                command = [SHELL, installer.as_posix()]
                preview = subprocess.run(command + ["--dry-run"], env=env, capture_output=True, text=True)
                self.assertEqual(preview.returncode, 0, preview.stderr)
                self.assertIn(f"/feeds/{release.rsplit('.', 1)[0]}/{arch}", preview.stdout)
                self.assertFalse((root / "log").exists())
                for _ in range(2):
                    result = subprocess.run(command, env=env, capture_output=True, text=True)
                    self.assertEqual(result.returncode, 0, result.stderr)
                config = (etc / "apk/repositories.d/customfeeds.list" if manager == "apk"
                          else etc / "opkg/customfeeds.conf")
                self.assertEqual(len(config.read_text().splitlines()), 1)
                log = (root / "log").read_text()
                self.assertIn("apk add curl-quic" if manager == "apk" else "opkg install curl-quic", log)

    def test_help(self):
        result = subprocess.run([SHELL, (ROOT / "install.sh").as_posix(), "--help"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--dry-run", result.stdout)


if __name__ == "__main__":
    unittest.main()
