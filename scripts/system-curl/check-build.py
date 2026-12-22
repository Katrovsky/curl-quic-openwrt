#!/usr/bin/env python3
"""Check target ELF files and collect the two OpenWrt packages."""
from pathlib import Path
import re
import shutil
import subprocess
import sys

sdk, output = map(Path, sys.argv[1:3])
http3 = sys.argv[3] == "1"
target, subtarget = sys.argv[4:6]

def one(paths, description):
    paths = list(paths)
    if len(paths) != 1:
        raise SystemExit(f"Expected one {description}, found {paths}")
    return paths[0]

install = one(sdk.glob("build_dir/target-*/curl-*/ipkg-install/usr/bin/curl"), "installed curl")
library = one(install.parent.parent.glob("lib/libcurl.so.4"), "libcurl SONAME link")

def dynamic(path):
    return subprocess.check_output(["readelf", "-d", str(path)], text=True)

cli_info, lib_info = dynamic(install), dynamic(library)
if not re.search(r"\(NEEDED\).*\[libcurl\.so\.4\]", cli_info):
    raise SystemExit("CLI does not link to libcurl.so.4")
if not re.search(r"\(SONAME\).*\[libcurl\.so\.4\]", lib_info):
    raise SystemExit("Unexpected libcurl SONAME")
if re.search(r"\((?:RPATH|RUNPATH)\)", cli_info + lib_info):
    raise SystemExit("Unexpected runtime library search path")
for dependency in ("libssl.so", "libcrypto.so", "libnghttp2", "libssh2", "libzstd", "libz.so"):
    if dependency not in lib_info:
        raise SystemExit(f"Missing dynamic dependency: {dependency}")
if http3 and not all(name in lib_info for name in ("libngtcp2", "libnghttp3")):
    raise SystemExit("HTTP/3 libraries missing from libcurl")
if not http3 and "libngtcp2" in lib_info:
    raise SystemExit("Unexpected QUIC dependency")

packages = []
for path in (sdk / "bin/packages").rglob("*"):
    if path.suffix not in (".ipk", ".apk") or not path.is_file():
        continue
    if re.match(r"^(curl|libcurl4|libcurl)[_-]8\.24\.0-r1001(?:_|\.apk$)", path.name):
        packages.append(path)
if len(packages) != 2:
    raise SystemExit(f"Expected curl and libcurl packages, found {packages}")
for path in packages:
    shutil.copyfile(path, output / path.name)
(output / "elf-report.txt").write_text(
    f"Target: {target}/{subtarget}\n\ncurl:\n{cli_info}\nlibcurl:\n{lib_info}", encoding="utf-8")
print("ELF checks passed:", *(p.name for p in packages))
