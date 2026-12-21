---
layout: default
title: "OpenWrt 25.12.7 ramips/mt76x8"
---

# OpenWrt 25.12.7 ramips/mt76x8

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.7](https://Katrovsky.github.io/curl-quic-openwrt/25.12.7/) / [ramips](https://Katrovsky.github.io/curl-quic-openwrt/25.12.7/ramips/)

- OpenWrt version: `25.12.7`
- Target: `ramips`
- Subtarget: `mt76x8`
- Package architecture: `mipsel_24kc`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.7/targets/ramips/mt76x8/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc/packages.adb)

Architecture feed: [mipsel_24kc](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc/)

