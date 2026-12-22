#!/usr/bin/env bash
# Test installation and upgrade in an isolated official OpenWrt x86_64 rootfs.
set -euo pipefail
version=${1:?Usage: lifecycle.sh VERSION PACKAGE_DIR}
packages=$(cd "${2:?Missing package directory}" && pwd)
case "$version" in
  24.10.8) archive=openwrt-24.10.8-x86-64-rootfs.tar.gz
    hash=6c94190246a54088e3984fc0c4cbbb518972abb2b10a28e30a0c41554eea8b9d ;;
  25.12.7) archive=openwrt-25.12.7-x86-64-generic-targz-rootfs.tar.gz
    hash=21ed1d7965b5f0074c52a341bc6efc1087968178dee16bf18e1a1767e1fcd8fd ;;
  *) echo "Unsupported rootfs" >&2; exit 1 ;;
esac
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 4 "https://downloads.openwrt.org/releases/$version/targets/x86/64/$archive" -o "$work/rootfs.tar.gz"
printf '%s  %s\n' "$hash" "$work/rootfs.tar.gz" | sha256sum -c -
mkdir "$work/root"
tar -xzf "$work/rootfs.tar.gz" -C "$work/root"
proot -0 -r "$work/root" -b /dev -b /proc -b /sys -b /etc/resolv.conf \
  -b "$packages:/packages" -w / /bin/sh -ec '
    if command -v apk >/dev/null; then
      apk update
      apk add curl
      apk add --allow-untrusted /packages/*.apk
      apk info -v curl | grep -q "8.24.0-r1001"
      curl --version
      apk del curl
      apk info | grep -q "^curl$" && exit 1
      if apk info | grep -q "^libcurl"; then
        apk del "$(apk info | grep "^libcurl" | head -n 1)"
      fi
    else
      opkg update
      opkg install curl
      opkg install /packages/*.ipk
      opkg status curl | grep -q "Version: 8.24.0-r1001"
      curl --version
      opkg remove curl
      opkg status curl | grep -q "Status:.*installed" && exit 1
      lib=$(opkg list-installed | awk "/^libcurl/ {print \$1; exit}")
      [ -z "$lib" ] || opkg remove "$lib"
    fi
  ' > "$packages/lifecycle-report.txt" 2>&1 || { cat "$packages/lifecycle-report.txt"; exit 1; }
cat "$packages/lifecycle-report.txt"
