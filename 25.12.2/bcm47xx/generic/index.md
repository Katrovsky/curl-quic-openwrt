---
layout: default
title: "OpenWrt 25.12.2 bcm47xx/generic"
---

# OpenWrt 25.12.2 bcm47xx/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.2](https://Katrovsky.github.io/curl-quic-openwrt/25.12.2/) / [bcm47xx](https://Katrovsky.github.io/curl-quic-openwrt/25.12.2/bcm47xx/)

- OpenWrt version: `25.12.2`
- Target: `bcm47xx`
- Subtarget: `generic`
- Package architecture: `mipsel_mips32`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.2/targets/bcm47xx/generic/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_mips32/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_mips32/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_mips32/packages.adb)

Architecture feed: [mipsel_mips32](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_mips32/)

