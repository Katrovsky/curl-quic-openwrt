---
layout: default
title: "OpenWrt 25.12.1 ixp4xx/generic"
---

# OpenWrt 25.12.1 ixp4xx/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.1](https://Katrovsky.github.io/curl-quic-openwrt/25.12.1/) / [ixp4xx](https://Katrovsky.github.io/curl-quic-openwrt/25.12.1/ixp4xx/)

- OpenWrt version: `25.12.1`
- Target: `ixp4xx`
- Subtarget: `generic`
- Package architecture: `armeb_xscale`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.1/targets/ixp4xx/generic/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/armeb_xscale/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/armeb_xscale/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/armeb_xscale/packages.adb)

Architecture feed: [armeb_xscale](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/armeb_xscale/)

