#!/usr/bin/env python3
"""Refresh the SDK lock from the project's published OpenWrt coverage metadata."""
from concurrent.futures import ThreadPoolExecutor
import base64
import json
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[2]
lock_path = root / "scripts/system-curl/sdk-lock.json"
lock = json.loads(lock_path.read_text(encoding="utf-8"))

def metadata(series):
    response = subprocess.check_output([
        "gh", "api", f"repos/Katrovsky/curl-quic-openwrt/contents/metadata/{series}.json?ref=gh-pages",
        "--jq", ".content"])
    return json.loads(base64.b64decode(response))

def fetch(url):
    return subprocess.check_output(["curl", "-fsSL", "--retry", "4", url], text=True, encoding="utf-8")

def entry(build):
    version, target, subtarget = build["sdk"], build["target"], build["subtarget"]
    key = f"{version}/{target}/{subtarget}"
    if key in lock:
        return key, dict(lock[key], arch=build["arch"])
    base = f"https://downloads.openwrt.org/releases/{version}/targets/{target}/{subtarget}"
    sums = fetch(base + "/sha256sums")
    matches = re.findall(r"^([0-9a-f]{64})\s+\*?openwrt-sdk-[^\s]+Linux-x86_64\.tar\.zst$", sums, re.M)
    if len(matches) != 1:
        raise ValueError(f"SDK not unique: {key}")
    feeds = fetch(base + "/feeds.buildinfo")
    commit = re.search(r"^src-git packages \S+\^([0-9a-f]{40})$", feeds, re.M)
    if not commit:
        raise ValueError(f"Missing packages commit: {key}")
    return key, {"sha256": matches[0], "packages_commit": commit[1],
                 "http3": version.startswith("25.12."), "arch": build["arch"]}

builds = [b for series in ("24.10", "25.12") for b in metadata(series)["builds"]]
with ThreadPoolExecutor(max_workers=8) as pool:
    entries = dict(pool.map(entry, builds))
lock.update(entries)
lock_path.write_text(json.dumps(dict(sorted(lock.items())), indent=2) + "\n", encoding="utf-8")
print(f"Locked {len(lock)} SDKs")
