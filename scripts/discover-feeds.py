#!/usr/bin/env python3
"""Discover stable OpenWrt releases and one SDK per package architecture."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import time
import urllib.error
import urllib.request

SERIES = ("24.10", "25.12")
DOWNLOADS = "https://downloads.openwrt.org/releases"


def fetch(url, headers=None):
    request = urllib.request.Request(url, headers={"User-Agent": "curl-quic-feed", **(headers or {})})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code == 404 or error.code < 500 or attempt == 3:
                raise
        except OSError:
            if attempt == 3:
                raise
        time.sleep(2 ** attempt)


class DirectoryLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.names = set()

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        href = dict(attrs).get("href", "")
        if re.fullmatch(r"[a-z0-9][a-z0-9_.-]*/", href):
            self.names.add(href[:-1])


def directories(url):
    parser = DirectoryLinks()
    parser.feed(fetch(url).decode("utf-8"))
    return sorted(parser.names)


def versions():
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    result = set()
    for page in range(1, 6):
        batch = json.loads(fetch(f"https://api.github.com/repos/openwrt/openwrt/releases?per_page=100&page={page}", headers))
        for release in batch:
            tag = release["tag_name"]
            if not release["draft"] and not release["prerelease"] and re.fullmatch(r"v\d+\.\d+\.\d+", tag):
                version = tag[1:]
                if any(version.startswith(series + ".") for series in SERIES):
                    result.add(version)
        if len(batch) < 100:
            break
    if not result:
        raise RuntimeError("No stable OpenWrt releases found")
    return sorted(result, key=lambda v: tuple(map(int, v.split("."))), reverse=True)


def discover(version):
    if not re.fullmatch(r"(24\.10|25\.12)\.\d+", version):
        raise ValueError("Unsupported OpenWrt release")
    base = f"{DOWNLOADS}/{version}/targets"
    targets = directories(base + "/")
    with ThreadPoolExecutor(max_workers=8) as pool:
        subdirs = list(pool.map(lambda target: (target, directories(f"{base}/{target}/")), targets))
        platforms = [(target, sub) for target, subs in subdirs for sub in subs]

        def metadata(platform):
            target, sub = platform
            try:
                data = json.loads(fetch(f"{base}/{target}/{sub}/profiles.json"))
            except urllib.error.HTTPError as error:
                if error.code == 404:
                    return None
                raise
            arch = data.get("arch_packages", "")
            if not re.fullmatch(r"[a-z0-9][a-z0-9_.-]*", arch):
                raise ValueError(f"Invalid package architecture for {target}/{sub}")
            return {"target": target, "subtarget": sub, "arch": arch}

        found = [item for item in pool.map(metadata, platforms) if item]
    grouped = {}
    for item in found:
        grouped.setdefault(item["arch"], []).append(item)
    builds = []
    for arch, candidates in sorted(grouped.items()):
        # Some targets do not publish SDKs. Pick a representative that does.
        candidates.sort(key=lambda t: (t["target"] not in ("mediatek", "x86"), t["target"], t["subtarget"]))
        for item in candidates:
            try:
                sums = fetch(f"{base}/{item['target']}/{item['subtarget']}/sha256sums").decode()
            except urllib.error.HTTPError as error:
                if error.code == 404:
                    continue
                raise
            if "openwrt-sdk-" in sums and "Linux-x86_64.tar.zst" in sums:
                builds.append(item)
                break
        else:
            print(f"::warning::No SDK available for {arch}")
    if not builds:
        raise RuntimeError("No SDK builds found")
    return builds, found


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version")
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--metadata", default="platforms.json")
    args = parser.parse_args()
    if args.version:
        builds, platforms = discover(args.version)
        if args.smoke:
            selected = [b for b in builds if b["arch"] in ("aarch64_cortex-a53", "x86_64")]
            for prefix in ("mips_", "armeb_", "riscv64"):
                candidate = next((b for b in builds if b["arch"].startswith(prefix)), None)
                if candidate:
                    selected.append(candidate)
            builds = selected
            if not builds:
                raise RuntimeError("No smoke-test architectures found")
        Path(args.metadata).write_text(json.dumps({"builds": builds, "platforms": platforms}, indent=2) + "\n")
        value = {"include": builds}
        output_name = "matrix"
    else:
        value = versions()
        if args.smoke:
            value = [next(v for v in value if v.startswith(series + ".")) for series in SERIES]
        output_name = "versions"
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        print(f"{output_name}={json.dumps(value, separators=(',', ':'))}", file=output)


if __name__ == "__main__":
    main()
