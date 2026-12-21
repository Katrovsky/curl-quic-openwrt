---
layout: default
title: "OpenWrt 25.12.7 x86/64"
---

# OpenWrt 25.12.7 x86/64

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.7](https://Katrovsky.github.io/curl-quic-openwrt/25.12.7/) / [x86](https://Katrovsky.github.io/curl-quic-openwrt/25.12.7/x86/)

- OpenWrt version: `25.12.7`
- Target: `x86`
- Subtarget: `64`
- Package architecture: `x86_64`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.7/targets/x86/64/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/x86_64/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/x86_64/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/x86_64/packages.adb)

Architecture feed: [x86_64](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/x86_64/)

