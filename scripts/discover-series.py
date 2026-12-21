#!/usr/bin/env python3
"""Find the earliest available SDK for each architecture in a release series."""

from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import runpy

discover = runpy.run_path("scripts/discover-feeds.py")
versions = sorted(json.loads(os.environ["SERIES_VERSIONS"]), key=lambda v: tuple(map(int, v.split("."))))
smoke = os.environ.get("SMOKE") == "true"
if not versions:
    raise SystemExit("No versions selected")
if smoke:
    versions = versions[:1]

with ThreadPoolExecutor(max_workers=2) as pool:
    results = list(pool.map(discover["discover"], versions))

builds = {}
platforms = {}
for version, (available, targets) in zip(versions, results):
    platforms[version] = targets
    for build in available:
        builds.setdefault(build["arch"], dict(build, sdk=version))

if smoke:
    selected = {a: b for a, b in builds.items() if a in ("aarch64_cortex-a53", "x86_64")}
    for prefix in ("mips_", "armeb_", "riscv64"):
        candidate = next((b for a, b in sorted(builds.items()) if a.startswith(prefix)), None)
        if candidate:
            selected[candidate["arch"]] = candidate
    builds = selected
if not builds:
    raise SystemExit("No SDK architectures found")
matrix = sorted(builds.values(), key=lambda b: b["arch"])
Path("series.json").write_text(json.dumps({"builds": matrix, "platforms": platforms}, indent=2) + "\n")
with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
    print("matrix=" + json.dumps({"include": matrix}, separators=(",", ":")), file=output)
