#!/usr/bin/env python3
"""Update pinned upstream versions and SHA-256 digests from official releases."""

import json
import os
from pathlib import Path
import re
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
MAKEFILE = ROOT / "package/curl-quic/Makefile"
TARGETS = ROOT / ".github/build-targets.json"


def releases(repo):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "curl-quic-updater"}
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    result = []
    for page in range(1, 6):
        url = f"https://api.github.com/repos/{repo}/releases?per_page=100&page={page}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
            batch = json.load(response)
        result.extend(r for r in batch if not r["draft"] and not r["prerelease"])
        if len(batch) < 100:
            break
    return result


def newest(repo, pattern):
    candidates = []
    for release in releases(repo):
        match = re.fullmatch(pattern, release["tag_name"])
        if match:
            version = match.group(1).replace("_", ".")
            candidates.append((tuple(map(int, version.split("."))), version, release))
    if not candidates:
        raise RuntimeError(f"No matching stable release for {repo}")
    _, version, release = max(candidates, key=lambda x: x[0])
    return version, release


def digest(release, filename):
    for asset in release["assets"]:
        if asset["name"] == filename:
            value = asset.get("digest") or ""
            if re.fullmatch(r"sha256:[0-9a-f]{64}", value):
                return value.split(":", 1)[1]
            raise RuntimeError(f"No SHA-256 digest for {filename}")
    raise RuntimeError(f"Missing release asset {filename}")


def assignment(source, name):
    match = re.search(rf"^{name}:=(.+)$", source, re.M)
    if not match:
        raise RuntimeError(f"Missing {name}")
    return match.group(1)


def replace(source, name, value):
    source, count = re.subn(rf"^{name}:=.+$", f"{name}:={value}", source, flags=re.M)
    if count != 1:
        raise RuntimeError(f"Expected one {name}, got {count}")
    return source


def version_tuple(version):
    return tuple(map(int, version.split(".")))


def main():
    original = MAKEFILE.read_text(encoding="utf-8")
    source = original
    config = json.loads(TARGETS.read_text(encoding="utf-8"))
    old_curl = assignment(source, "PKG_VERSION")
    specs = [
        ("PKG_VERSION", "PKG_HASH", "curl/curl", r"curl-(\d+_\d+_\d+)", "curl-{}.tar.xz"),
        ("NGHTTP3_VERSION", "NGHTTP3_HASH", "ngtcp2/nghttp3", r"v(\d+\.\d+\.\d+)", "nghttp3-{}.tar.xz"),
        ("NGTCP2_VERSION", "NGTCP2_HASH", "ngtcp2/ngtcp2", r"v(\d+\.\d+\.\d+)", "ngtcp2-{}.tar.xz"),
        ("OPENSSL_VERSION", "OPENSSL_HASH", "openssl/openssl", r"openssl-(3\.5\.\d+)", "openssl-{}.tar.gz"),
    ]
    for version_key, hash_key, repo, pattern, filename in specs:
        version, release = newest(repo, pattern)
        current = assignment(source, version_key)
        if version_tuple(version) <= version_tuple(current):
            continue
        sha = digest(release, filename.format(version))
        source = replace(replace(source, version_key, version), hash_key, sha)
        print(f"{repo}: {current} -> {version}")

    sdk, _ = newest("openwrt/openwrt", r"v(25\.12\.\d+)")
    sdk_changed = version_tuple(sdk) > version_tuple(config["openwrt_version"])
    if sdk_changed:
        print(f"OpenWrt SDK: {config['openwrt_version']} -> {sdk}")
        config["openwrt_version"] = sdk
    if source == original and not sdk_changed:
        print("All pinned versions are current.")
        return
    revision = 1 if assignment(source, "PKG_VERSION") != old_curl else int(assignment(source, "PKG_RELEASE")) + 1
    source = replace(source, "PKG_RELEASE", str(revision))
    MAKEFILE.write_text(source, encoding="utf-8", newline="\n")
    if sdk_changed:
        TARGETS.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
