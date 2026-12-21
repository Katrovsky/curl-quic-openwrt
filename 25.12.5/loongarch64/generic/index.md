---
layout: default
title: "OpenWrt 25.12.5 loongarch64/generic"
---

# OpenWrt 25.12.5 loongarch64/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.5](https://Katrovsky.github.io/curl-quic-openwrt/25.12.5/) / [loongarch64](https://Katrovsky.github.io/curl-quic-openwrt/25.12.5/loongarch64/)

- OpenWrt version: `25.12.5`
- Target: `loongarch64`
- Subtarget: `generic`
- Package architecture: `loongarch64_generic`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.5/targets/loongarch64/generic/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/loongarch64_generic/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/loongarch64_generic/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/loongarch64_generic/packages.adb)

Architecture feed: [loongarch64_generic](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/loongarch64_generic/)

