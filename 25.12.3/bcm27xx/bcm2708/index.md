---
layout: default
title: "OpenWrt 25.12.3 bcm27xx/bcm2708"
---

# OpenWrt 25.12.3 bcm27xx/bcm2708

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.3](https://katrovsky.github.io/curl-quic-openwrt/25.12.3/) / [bcm27xx](https://katrovsky.github.io/curl-quic-openwrt/25.12.3/bcm27xx/)

- OpenWrt version: `25.12.3`
- Target: `bcm27xx`
- Subtarget: `bcm2708`
- Package architecture: `arm_arm1176jzf-s_vfp`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.3/targets/bcm27xx/bcm2708/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_arm1176jzf-s_vfp/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_arm1176jzf-s_vfp/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_arm1176jzf-s_vfp/packages.adb)

Architecture feed: [arm_arm1176jzf-s_vfp](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_arm1176jzf-s_vfp/)

