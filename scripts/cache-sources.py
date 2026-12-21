#!/usr/bin/env python3
"""Download and verify the source archives shared by all SDK builds."""

import hashlib
from pathlib import Path
import re
import subprocess
import sys

destination = Path(sys.argv[1])
destination.mkdir(parents=True, exist_ok=True)
makefile = Path("package/curl-quic/Makefile").read_text(encoding="utf-8")


def value(name):
    match = re.search(rf"^{name}:=([^\r\n]+)$", makefile, re.MULTILINE)
    if not match:
        raise ValueError(f"Missing {name}")
    return match.group(1).strip()


def valid(path, expected):
    return path.is_file() and hashlib.file_digest(path.open("rb"), "sha256").hexdigest() == expected


curl_version = value("PKG_VERSION")
nghttp3_version = value("NGHTTP3_VERSION")
ngtcp2_version = value("NGTCP2_VERSION")
openssl_version = value("OPENSSL_VERSION")
archives = [
    (f"curl-{curl_version}.tar.xz", value("PKG_HASH"),
     f"https://github.com/curl/curl/releases/download/curl-{curl_version.replace('.', '_')}"),
    (f"nghttp3-{nghttp3_version}.tar.xz", value("NGHTTP3_HASH"),
     f"https://github.com/ngtcp2/nghttp3/releases/download/v{nghttp3_version}"),
    (f"ngtcp2-{ngtcp2_version}.tar.xz", value("NGTCP2_HASH"),
     f"https://github.com/ngtcp2/ngtcp2/releases/download/v{ngtcp2_version}"),
    (f"openssl-{openssl_version}.tar.gz", value("OPENSSL_HASH"),
     f"https://github.com/openssl/openssl/releases/download/openssl-{openssl_version}"),
]
for name, checksum, base in archives:
    if not re.fullmatch(r"[a-f0-9]{64}", checksum):
        raise ValueError(f"Invalid checksum for {name}")
    path = destination / name
    if valid(path, checksum):
        print(f"Verified cached {name}", flush=True)
        continue
    temporary = path.with_suffix(path.suffix + ".tmp")
    for url in (f"{base}/{name}", f"https://sources.openwrt.org/{name}"):
        result = subprocess.run(["curl", "-fLsS", "--retry", "3", "-o", str(temporary), url])
        if result.returncode == 0 and valid(temporary, checksum):
            temporary.replace(path)
            break
    else:
        temporary.unlink(missing_ok=True)
        raise RuntimeError(f"Could not download and verify {name}")
