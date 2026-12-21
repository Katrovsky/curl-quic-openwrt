---
layout: default
title: "OpenWrt 25.12.1 x86/64"
---

# OpenWrt 25.12.1 x86/64

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.1](https://katrovsky.github.io/curl-quic-openwrt/25.12.1/) / [x86](https://katrovsky.github.io/curl-quic-openwrt/25.12.1/x86/)

- OpenWrt version: `25.12.1`
- Target: `x86`
- Subtarget: `64`
- Package architecture: `x86_64`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.1/targets/x86/64/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/x86_64/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/x86_64/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/x86_64/packages.adb)

Architecture feed: [x86_64](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/x86_64/)

