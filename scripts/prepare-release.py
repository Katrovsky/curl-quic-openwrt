#!/usr/bin/env python3
"""Prepare a complete GitHub release from the published OpenWrt feeds."""

import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import zipfile

published = Path(os.environ.get("PUBLISHED_DIR", "published"))
assets = Path(os.environ.get("RELEASE_DIR", "release-assets"))
makefile = Path("package/curl-quic/Makefile").read_text(encoding="utf-8")
manifest = json.loads((published / "feed-manifest.json").read_text(encoding="utf-8"))
repo = os.environ.get("GITHUB_REPOSITORY", "Katrovsky/curl-quic-openwrt")
owner, name = repo.split("/", 1)
site = f"https://{owner.lower()}.github.io/{name}"


def assignment(key):
    match = re.search(rf"^{key}:=([^\r\n]+)$", makefile, re.MULTILINE)
    if not match:
        raise SystemExit(f"Missing {key}")
    return match.group(1).strip()


version, revision = assignment("PKG_VERSION"), assignment("PKG_RELEASE")
if not re.fullmatch(r"\d+\.\d+\.\d+", version) or not revision.isdigit():
    raise SystemExit("Invalid package version")
package_version = f"{version}-r{revision}"
if assets.exists():
    raise SystemExit(f"Release directory already exists: {assets}")
assets.mkdir(parents=True)
packages = []
coverage = []
for series, fmt in (("24.10", "ipk"), ("25.12", "apk")):
    data = manifest["series"][series]
    arches = sorted(data["sdk_by_arch"])
    if not arches or data["format"] != fmt:
        raise SystemExit(f"Invalid feed metadata for {series}")
    for arch in arches:
        if not re.fullmatch(r"[a-z0-9][a-z0-9_.-]*", arch):
            raise SystemExit(f"Invalid architecture: {arch}")
        directory = published / "feeds" / series / arch
        candidates = list(directory.glob(f"*.{fmt}"))
        expected = f"curl-quic_{package_version}_{arch}.ipk" if fmt == "ipk" else f"curl-quic-{package_version}.apk"
        if len(candidates) != 1 or candidates[0].name != expected:
            raise SystemExit(f"Missing or stale package for {series}/{arch}: expected {expected}")
        release_name = f"curl-quic-{package_version}-{arch}.{fmt}"
        destination = assets / release_name
        if destination.exists():
            raise SystemExit(f"Duplicate release asset: {release_name}")
        shutil.copyfile(candidates[0], destination)
        packages.append((series, arch, directory, candidates[0]))
    releases = data["releases"]
    coverage.append(f"- OpenWrt {series}: {len(arches)} architectures, {len(releases)} releases ({min(releases, key=lambda x: tuple(map(int, x.split('.'))))}-{max(releases, key=lambda x: tuple(map(int, x.split('.'))))}), {fmt.upper()}.")

for key in ("curl-quic.pem", "curl-quic.pub"):
    shutil.copyfile(published / "keys" / key, assets / key)

archive = assets / "curl-quic-feed.zip"
with zipfile.ZipFile(archive, "w", allowZip64=True) as zipped:
    for series, arch, directory, package in packages:
        indexes = ("Packages", "Packages.gz", "Packages.sig") if series == "24.10" else ("packages.adb",)
        for file in (package, *(directory / index for index in indexes)):
            if not file.is_file():
                raise SystemExit(f"Missing feed file: {file}")
            zipped.write(file, f"feeds/{series}/{arch}/{file.name}",
                         compress_type=zipfile.ZIP_STORED if file == package else zipfile.ZIP_DEFLATED)
    for key in ("curl-quic.pem", "curl-quic.pub"):
        zipped.write(published / "keys" / key, f"keys/{key}", compress_type=zipfile.ZIP_DEFLATED)
    zipped.write(published / "feed-manifest.json", "feed-manifest.json", compress_type=zipfile.ZIP_DEFLATED)

checksums = []
for file in sorted(assets.iterdir()):
    with file.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    checksums.append(f"{digest}  {file.name}")
(assets / "SHA256SUMS").write_text("\n".join(checksums) + "\n", encoding="utf-8")

notes = f"""## curl-quic {version}

OpenWrt packages of curl with HTTP/3 support. OpenSSL {assignment("OPENSSL_VERSION")}, ngtcp2 {assignment("NGTCP2_VERSION")} and nghttp3 {assignment("NGHTTP3_VERSION")} are statically linked. The packages use the system CA bundle.

### Coverage

{chr(10).join(coverage)}

### Installation

Choose your OpenWrt version, target and subtarget in the [signed feed catalog]({site}/). Each platform page contains the commands to install the public key, add the feed and install `curl-quic`. Keep the official OpenWrt feeds enabled for dependencies.

### Downloads

- Individual IPK and APK files are named by curl version, package revision and architecture.
- `curl-quic-feed.zip` contains the shared package repositories, signed indexes, public keys and coverage manifest.
- `curl-quic.pem` is the APK public key. `curl-quic.pub` is the IPK public key.
- `SHA256SUMS` covers the uploaded downloads.

Run `curl-quic --version` after installation to check HTTP/3 support.
"""
Path("release-notes.md").write_text(notes, encoding="utf-8")
print(f"Prepared {len(packages)} packages for {package_version}")
