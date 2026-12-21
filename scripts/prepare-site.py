#!/usr/bin/env python3
"""Validate architecture feeds and assemble the GitHub Pages root."""

from pathlib import Path
import re
import shutil

root = Path("publish")
architectures = []
public_key = None
for directory in sorted(root.iterdir()):
    if not directory.is_dir() or not re.fullmatch(r"[a-z0-9_][a-z0-9_.-]*", directory.name):
        raise SystemExit(f"Unexpected feed entry: {directory}")
    index = directory / "packages.adb"
    key = directory / "curl-quic.pem"
    packages = list(directory.glob("*.apk"))
    if not index.is_file() or not index.stat().st_size or not key.is_file() or not packages:
        raise SystemExit(f"Incomplete feed: {directory}")
    if public_key is not None and key.read_bytes() != public_key.read_bytes():
        raise SystemExit("Architecture feeds were signed with different keys")
    public_key = key
    architectures.append(directory.name)
if not architectures:
    raise SystemExit("No feeds found")

shutil.copyfile(public_key, root / "curl-quic.pem")
# Preserve the old download URL for clients using the previous instructions.
shutil.copyfile(public_key, root / "curl-quic.pub")
