---
layout: default
title: "OpenWrt 25.12.2 layerscape/armv8_64b"
---

# OpenWrt 25.12.2 layerscape/armv8_64b

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.2](https://Katrovsky.github.io/curl-quic-openwrt/25.12.2/) / [layerscape](https://Katrovsky.github.io/curl-quic-openwrt/25.12.2/layerscape/)

- OpenWrt version: `25.12.2`
- Target: `layerscape`
- Subtarget: `armv8_64b`
- Package architecture: `aarch64_generic`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.2/targets/layerscape/armv8_64b/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_generic/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_generic/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_generic/packages.adb)

Architecture feed: [aarch64_generic](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_generic/)

