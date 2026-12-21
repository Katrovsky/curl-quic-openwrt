#!/usr/bin/env bash
# Build one OpenWrt SDK target and create a signed package feed.
set -euo pipefail

: "${OPENWRT_VER:?}" "${TARGET:?}" "${SUBTARGET:?}" "${ARCH:?}"
case "$OPENWRT_VER" in
  24.10.*) FORMAT=ipk ;;
  25.12.*) FORMAT=apk ;;
  *) echo "Unsupported OpenWrt release: $OPENWRT_VER" >&2; exit 1 ;;
esac
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SDK_DIR="${SDK_DIR:-${RUNNER_TEMP:-/tmp}/openwrt-sdk}"
CACHE_DIR="${CACHE_DIR:-$HOME/.openwrt-cache}"
SDK_URL="https://downloads.openwrt.org/releases/${OPENWRT_VER}/targets/${TARGET}/${SUBTARGET}"
mkdir -p "$CACHE_DIR/sdk" "$CACHE_DIR/dl" "$SDK_DIR"

curl -fsSL --retry 3 "$SDK_URL/sha256sums" -o "$CACHE_DIR/sdk/sha256sums-${OPENWRT_VER}-${TARGET}-${SUBTARGET}"
SUMS="$CACHE_DIR/sdk/sha256sums-${OPENWRT_VER}-${TARGET}-${SUBTARGET}"
mapfile -t archives < <(awk -v prefix="openwrt-sdk-${OPENWRT_VER}-${TARGET}-${SUBTARGET}_" '
  {name=$2; sub(/^\*/, "", name); if (index(name, prefix)==1 && name ~ /Linux-x86_64\.tar\.zst$/) print name}
' "$SUMS")
if (( ${#archives[@]} != 1 )); then
  echo "Expected exactly one SDK archive, found ${#archives[@]}" >&2
  exit 1
fi
archive="${archives[0]}"
checksum="$(awk -v name="$archive" '{file=$2; sub(/^\*/, "", file); if (file==name) print $1}' "$SUMS")"
[[ "$checksum" =~ ^[0-9a-f]{64}$ ]] || { echo "Invalid SDK checksum" >&2; exit 1; }
if [[ ! -f "$CACHE_DIR/sdk/$archive" ]]; then
  curl -fsSL --retry 3 "$SDK_URL/$archive" -o "$CACHE_DIR/sdk/$archive"
fi
printf '%s  %s\n' "$checksum" "$CACHE_DIR/sdk/$archive" | sha256sum -c -
tar --zstd -xf "$CACHE_DIR/sdk/$archive" -C "$SDK_DIR" --strip-components=1
mkdir -p "$SDK_DIR/dl" "$SDK_DIR/package/curl-quic"
cp -a "$CACHE_DIR/dl/." "$SDK_DIR/dl/"
cp -a "$ROOT/package/curl-quic/." "$SDK_DIR/package/curl-quic/"
if [[ "$FORMAT" == apk ]]; then
  : "${FEED_KEY:?}"
  cp "$FEED_KEY" "$SDK_DIR/private-key.pem"
  chmod 600 "$SDK_DIR/private-key.pem"
  openssl pkey -in "$SDK_DIR/private-key.pem" -pubout -out "$SDK_DIR/public-key.pem"
fi

cd "$SDK_DIR"
if [[ "$FORMAT" == apk ]]; then
  printf '\nCONFIG_SIGNED_PACKAGES=y\n' >> .config
else
  printf '\n# CONFIG_SIGNED_PACKAGES is not set\n' >> .config
fi
make defconfig
make package/curl-quic/compile V=s -j"$(nproc)"
make package/index V=s
cp -a dl/. "$CACHE_DIR/dl/"

if [[ "$FORMAT" == apk ]]; then
  pattern='curl-quic-*.apk'
else
  pattern='curl-quic_*.ipk'
fi
mapfile -d '' -t packages < <(find "bin/packages/$ARCH" -type f -name "$pattern" -print0)
if (( ${#packages[@]} != 1 )); then
  echo "Expected one curl-quic package for $ARCH, found ${#packages[@]}" >&2
  exit 1
fi
FEED_DIR="${OUTPUT_DIR:-$ROOT/publish}/$ARCH"
mkdir -p "$FEED_DIR"
cp "${packages[@]}" "$FEED_DIR/"
cd "$FEED_DIR"
if [[ "$FORMAT" == apk ]]; then
  cp "$SDK_DIR/public-key.pem" curl-quic.pem
  "$SDK_DIR/staging_dir/host/bin/apk" mkndx --root "$SDK_DIR" --keys-dir "$SDK_DIR" \
    --allow-untrusted --sign "$SDK_DIR/private-key.pem" --output packages.adb ./*.apk
  test -s packages.adb
else
  USIGN="$SDK_DIR/staging_dir/host/bin/usign"
  if [[ "${TEST_KEYS:-0}" == 1 ]]; then
    FEED_KEY="$SDK_DIR/test-usign.sec"
    FEED_PUBLIC_KEY="$SDK_DIR/test-usign.pub"
    "$USIGN" -G -s "$FEED_KEY" -p "$FEED_PUBLIC_KEY"
  fi
  : "${FEED_KEY:?}" "${FEED_PUBLIC_KEY:?}"
  cp "$FEED_PUBLIC_KEY" curl-quic.pub
  MKHASH="$SDK_DIR/staging_dir/host/bin/mkhash" \
    "$SDK_DIR/scripts/ipkg-make-index.sh" . > Packages.manifest
  grep -vE '^(Maintainer|LicenseFiles|Source|SourceName|Require|SourceDateEpoch)' \
    Packages.manifest > Packages
  if (( (64 + $(stat -c%s Packages)) % 128 == 110 || (64 + $(stat -c%s Packages)) % 128 == 111 )); then
    printf '\n\n' >> Packages
  fi
  gzip -9nc Packages > Packages.gz
  "$USIGN" -S -m Packages -s "$FEED_KEY"
  "$USIGN" -V -p curl-quic.pub -m Packages -x Packages.sig
  grep -qx 'Package: curl-quic' Packages
  rm Packages.manifest
fi
echo "Signed feed created in $FEED_DIR"
