#!/usr/bin/env python3
"""Emit a validated GitHub Actions build matrix."""

import json
import os
from pathlib import Path
import re

config = json.loads(Path(".github/build-targets.json").read_text())
version = os.environ.get("INPUT_VERSION") or config["openwrt_version"]
if not re.fullmatch(r"25\.12\.\d+", version):
    raise SystemExit("Expected an OpenWrt 25.12 release")
targets = config["targets"]
custom = {key: os.environ.get("INPUT_" + key.upper(), "") for key in ("target", "subtarget", "arch")}
if any(custom.values()):
    if not all(custom.values()):
        raise SystemExit("Specify target, subtarget and arch together")
    targets = [t for t in targets if t["arch"] != custom["arch"]] + [custom]
seen = set()
for target in targets:
    if not all(re.fullmatch(r"[a-z0-9_][a-z0-9_.-]*", target[key]) for key in ("target", "subtarget", "arch")):
        raise SystemExit("Invalid target, subtarget or architecture")
    if target["arch"] in seen:
        raise SystemExit("Duplicate architecture")
    seen.add(target["arch"])
with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
    print("version=" + version, file=output)
    print("matrix=" + json.dumps({"include": targets}, separators=(",", ":")), file=output)
