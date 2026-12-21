---
layout: default
title: "OpenWrt 25.12.7 bmips/bcm63268"
---

# OpenWrt 25.12.7 bmips/bcm63268

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.7](https://katrovsky.github.io/curl-quic-openwrt/25.12.7/) / [bmips](https://katrovsky.github.io/curl-quic-openwrt/25.12.7/bmips/)

- OpenWrt version: `25.12.7`
- Target: `bmips`
- Subtarget: `bcm63268`
- Package architecture: `mips_mips32`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.7/targets/bmips/bcm63268/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mips_mips32/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mips_mips32/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mips_mips32/packages.adb)

Architecture feed: [mips_mips32](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mips_mips32/)

