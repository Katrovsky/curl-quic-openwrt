---
layout: default
title: "OpenWrt 25.12.2 sunxi/arm926ejs"
---

# OpenWrt 25.12.2 sunxi/arm926ejs

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.2](https://Katrovsky.github.io/curl-quic-openwrt/25.12.2/) / [sunxi](https://Katrovsky.github.io/curl-quic-openwrt/25.12.2/sunxi/)

- OpenWrt version: `25.12.2`
- Target: `sunxi`
- Subtarget: `arm926ejs`
- Package architecture: `arm_arm926ej-s`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.2/targets/sunxi/arm926ejs/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_arm926ej-s/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_arm926ej-s/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_arm926ej-s/packages.adb)

Architecture feed: [arm_arm926ej-s](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_arm926ej-s/)

