---
layout: default
title: "OpenWrt 25.12.2 x86/legacy"
---

# OpenWrt 25.12.2 x86/legacy

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.2](https://Katrovsky.github.io/curl-quic-openwrt/25.12.2/) / [x86](https://Katrovsky.github.io/curl-quic-openwrt/25.12.2/x86/)

- OpenWrt version: `25.12.2`
- Target: `x86`
- Subtarget: `legacy`
- Package architecture: `i386_pentium-mmx`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.2/targets/x86/legacy/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/i386_pentium-mmx/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/i386_pentium-mmx/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/i386_pentium-mmx/packages.adb)

Architecture feed: [i386_pentium-mmx](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/i386_pentium-mmx/)

