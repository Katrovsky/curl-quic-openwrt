#!/usr/bin/env python3
"""Select missing or stale feed versions without rebuilding unchanged releases."""

import hashlib
import json
import os
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
discover = runpy.run_path(str(root / "scripts/discover-feeds.py"))
versions = discover["versions"]()
smoke = os.environ.get("SMOKE") == "true"
force = os.environ.get("FORCE") == "true"
if os.environ.get("REQUESTED_SERIES") and not smoke:
    requested = set(os.environ["REQUESTED_SERIES"].replace(" ", "").split(","))
    if not requested.issubset(discover["SERIES"]):
        raise SystemExit("Requested series must be 24.10 or 25.12")
    versions = [v for v in versions if v.rsplit(".", 1)[0] in requested]

files = [
    "package/curl-quic/Makefile",
    "package/curl-quic/build-bundle.sh",
    "scripts/build-feed.sh",
    "scripts/discover-feeds.py",
    "scripts/discover-series.py",
    ".github/workflows/build-version.yml",
]
digest = hashlib.sha256()
for file in files:
    content = (root / file).read_bytes()
    if file == ".github/workflows/build-version.yml":
        # Cache action upgrades do not change the verified source archives or
        # the package recipe. Preserve fingerprints of existing publications.
        for action in (b"actions/cache", b"actions/cache/restore"):
            for version in (b"v5", b"v6"):
                content = content.replace(action + b"@" + version, action + b"@v4")
    digest.update(file.encode() + b"\0" + content + b"\0")
fingerprint = digest.hexdigest()
previous = {}
if Path("previous-manifest.json").exists():
    previous = json.loads(Path("previous-manifest.json").read_text())
groups = []
for series in discover["SERIES"]:
    releases = [v for v in versions if v.startswith(series + ".")]
    if not releases:
        continue
    if smoke:
        releases = releases[:1]
    saved = previous.get("series", {}).get(series, {})
    if smoke or force or saved.get("fingerprint") != fingerprint or saved.get("releases") != releases:
        groups.append({"series": series, "versions": releases})
with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
    print("matrix=" + json.dumps({"include": groups}, separators=(",", ":")), file=output)
    print("series=" + json.dumps([g["series"] for g in groups], separators=(",", ":")), file=output)
    print(f"count={len(groups)}", file=output)
    print(f"fingerprint={fingerprint}", file=output)
