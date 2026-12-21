#!/bin/sh
# Install curl-quic from the signed OpenWrt feed.
set -eu

base="https://katrovsky.github.io/curl-quic-openwrt"

usage() {
    echo "Usage: sh install.sh [--dry-run]"
    echo "Detect OpenWrt, configure the signed feed and install curl-quic."
}

dry_run=0
case "${1:-}" in
    --help|-h) usage; exit 0 ;;
    --dry-run) dry_run=1 ;;
    "") ;;
    *) usage >&2; exit 1 ;;
esac
[ "$#" -le 1 ] || { usage >&2; exit 1; }

die() { echo "curl-quic: $*" >&2; exit 1; }

[ -r /etc/openwrt_release ] || die "OpenWrt release information not found"
. /etc/openwrt_release
[ "${DISTRIB_ID:-}" = OpenWrt ] || die "This installer requires OpenWrt"

release=${DISTRIB_RELEASE:-}
case "$release" in
    24.10.*) series=24.10; format=ipk ;;
    25.12.*) series=25.12; format=apk ;;
    *) die "Unsupported OpenWrt release: $release (supported: 24.10 and 25.12)" ;;
esac
patch=${release#$series.}
case "$patch" in ''|*[!0-9]*) die "A stable OpenWrt release is required" ;; esac

arch=${DISTRIB_ARCH:-}
case "$arch" in ''|[!a-z0-9]*|*..*|*[!a-z0-9_.-]*) die "Invalid package architecture" ;; esac
target=${DISTRIB_TARGET:-}
case "$target" in
    */*) ;;
    *) die "Invalid OpenWrt target" ;;
esac
case "$target" in *[!a-z0-9_./-]*|*..*|/*|*/|*/*/*) die "Invalid OpenWrt target" ;; esac

if [ "$format" = apk ]; then
    command -v apk >/dev/null 2>&1 || die "apk is required"
    # OpenWrt package feeds use DISTRIB_ARCH, which can be more specific
    # than the generic architecture reported by apk --print-arch.
    feed="$base/feeds/$series/$arch/packages.adb"
    key_name=curl-quic.pem
    config=/etc/apk/repositories.d/customfeeds.list
else
    command -v opkg >/dev/null 2>&1 || die "opkg is required"
    command -v opkg-key >/dev/null 2>&1 || die "opkg-key is required"
    feed="$base/feeds/$series/$arch"
    key_name=curl-quic.pub
    config=/etc/opkg/customfeeds.conf
fi

if [ "$dry_run" = 1 ]; then
    echo "OpenWrt $release, $arch ($format)"
    echo "Public key: $base/keys/$key_name"
    echo "Feed: $feed"
    echo "Configuration: $config"
    echo "Install: curl-quic"
    exit 0
fi

[ "$(id -u)" = 0 ] || die "Run as root"
command -v wget >/dev/null 2>&1 || die "wget is required"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM

# Check the catalog has this exact release and target before changing the router.
index=packages.adb
[ "$format" = apk ] || index=Packages.gz
wget -q -O "$tmp/index" "$base/$release/$target/$index" ||
    die "No feed available for OpenWrt $release / $target"
[ -s "$tmp/index" ] || die "Empty feed index"
wget -q -O "$tmp/$key_name" "$base/keys/$key_name" || die "Could not download signing key"
[ -s "$tmp/$key_name" ] || die "Empty signing key"

if [ "$format" = apk ]; then
    mkdir -p /etc/apk/keys
    key_path="/etc/apk/keys/$key_name"
    if [ -e "$key_path" ]; then
        cmp -s "$tmp/$key_name" "$key_path" ||
            die "Installed key differs from the published key; review key rotation manually"
    else
        cp "$tmp/$key_name" "$key_path"
        chmod 644 "$key_path"
    fi
    entry="$feed"
else
    opkg-key add "$tmp/$key_name"
    entry="src/gz curl_quic $feed"
fi

if ! grep -qxF "$entry" "$config" 2>/dev/null; then
    printf '%s\n' "$entry" >> "$config"
fi

if [ "$format" = apk ]; then
    apk update
    apk add curl-quic
else
    opkg update
    opkg install curl-quic
fi
echo "curl-quic installed. Check with: curl-quic --version"
