---
layout: default
title: "OpenWrt 25.12.6 rockchip/armv8"
---

# OpenWrt 25.12.6 rockchip/armv8

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.6](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/) / [rockchip](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/rockchip/)

- OpenWrt version: `25.12.6`
- Target: `rockchip`
- Subtarget: `armv8`
- Package architecture: `aarch64_generic`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.6/targets/rockchip/armv8/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_generic/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_generic/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_generic/packages.adb)

Architecture feed: [aarch64_generic](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_generic/)

