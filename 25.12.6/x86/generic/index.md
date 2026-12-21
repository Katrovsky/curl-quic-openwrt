---
layout: default
title: "OpenWrt 25.12.6 x86/generic"
---

# OpenWrt 25.12.6 x86/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.6](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/) / [x86](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/x86/)

- OpenWrt version: `25.12.6`
- Target: `x86`
- Subtarget: `generic`
- Package architecture: `i386_pentium4`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.6/targets/x86/generic/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/i386_pentium4/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/i386_pentium4/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/i386_pentium4/packages.adb)

Architecture feed: [i386_pentium4](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/i386_pentium4/)

