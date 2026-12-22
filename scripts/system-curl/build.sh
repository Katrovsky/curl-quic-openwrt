#!/usr/bin/env bash
# Build the system curl packages with an official, checksum-pinned OpenWrt SDK.
set -euo pipefail

root=$(cd "$(dirname "$0")/../.." && pwd)
key=${1:?Usage: build.sh VERSION TARGET SUBTARGET}
target=${2:?Missing target}
subtarget=${3:?Missing subtarget}
[[ "$key" =~ ^(24\.10|25\.12)\.[0-9]+$ && "$target" =~ ^[a-z0-9_-]+$ && "$subtarget" =~ ^[a-z0-9_-]+$ ]] ||
  { echo "Invalid SDK selection" >&2; exit 1; }
key="$key/$target/$subtarget"
readarray -t lock < <(python3 - "$root/scripts/system-curl/sdk-lock.json" "$key" <<'PY'
import json, sys
entry = json.load(open(sys.argv[1]))[sys.argv[2]]
print(entry["sha256"])
print(entry["packages_commit"])
print(int(entry["http3"]))
PY
)
: "${lock[0]:?Unknown SDK selection}"
checksum=${lock[0]}
packages_commit=${lock[1]}
http3=${lock[2]}
output=${OUTPUT_DIR:-"$root/system-curl-artifacts/${key//\//-}"}
mkdir -p "$output"
output=$(cd "$output" && pwd)
work=$(mktemp -d)
cleanup() {
  if [[ "${KEEP_SDK:-0}" == 1 ]]; then echo "SDK retained at $work"; else rm -rf "$work"; fi
}
trap cleanup EXIT
version="${key%%/*}"
url="https://downloads.openwrt.org/releases/$version/targets/$target/$subtarget"
curl -fsSL --retry 4 "$url/sha256sums" -o "$work/sha256sums"
archive=$(awk '$2 ~ /^\*?openwrt-sdk-.*Linux-x86_64\.tar\.zst$/ {sub(/^\*/, "", $2); print $2}' "$work/sha256sums")
[[ "$archive" != *$'\n'* && "$archive" == openwrt-sdk-"$version"-* ]] ||
  { echo "SDK archive not uniquely identified" >&2; exit 1; }
listed=$(awk -v name="$archive" '{file=$2; sub(/^\*/, "", file); if(file==name) print $1}' "$work/sha256sums")
[[ "$listed" == "$checksum" ]] || { echo "SDK checksum changed" >&2; exit 1; }
curl -fsSL --retry 4 "$url/$archive" -o "$work/sdk.tar.zst"
printf '%s  %s\n' "$checksum" "$work/sdk.tar.zst" | sha256sum -c -
mkdir "$work/sdk"
tar --zstd -xf "$work/sdk.tar.zst" -C "$work/sdk" --strip-components=1
cd "$work/sdk"
printf 'src-link systemcurl %s\nsrc-git packages https://github.com/openwrt/packages.git^%s\n' \
  "$root/system-curl" "$packages_commit" > feeds.conf
./scripts/feeds update -a
./scripts/feeds install -p systemcurl curl
./scripts/feeds install -p packages libnghttp2 libssh2 libzstd
if [[ "$http3" == 1 ]]; then
  ./scripts/feeds install -p packages libnghttp3 libngtcp2
fi
printf 'CONFIG_PACKAGE_curl=y\nCONFIG_PACKAGE_libcurl=y\n' > .config
if [[ "$http3" == 1 ]]; then echo 'CONFIG_SYSTEM_CURL_HTTP3=y' >> .config; fi
make defconfig
grep -qx 'CONFIG_PACKAGE_curl=y' .config
grep -qx 'CONFIG_PACKAGE_libcurl=y' .config
if [[ "$http3" == 1 ]]; then grep -qx 'CONFIG_SYSTEM_CURL_HTTP3=y' .config; fi
make -j"${JOBS:-$(nproc)}" package/compile V=s
python3 "$root/scripts/system-curl/check-build.py" "$PWD" "$output" "$http3" "$target" "$subtarget"
if [[ "$target/$subtarget" == x86/64 && -n "${RUNTIME_PYTHON:-}" ]]; then
  "$RUNTIME_PYTHON" "$root/scripts/system-curl/runtime-test.py" "$PWD" "$http3" "$output"
fi
cp .config "$output/sdk.config"
printf 'SDK=%s\nSDK_SHA256=%s\nPACKAGES_COMMIT=%s\nHTTP3=%s\n' \
  "$key" "$checksum" "$packages_commit" "$http3" > "$output/build-info.txt"
(cd "$output" && sha256sum -- *.ipk *.apk 2>/dev/null || true) > "$output/SHA256SUMS"
echo "Packages and reports: $output"
