---
layout: default
title: "OpenWrt 25.12.5 mpc85xx/p1010"
---

# OpenWrt 25.12.5 mpc85xx/p1010

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.5](https://Katrovsky.github.io/curl-quic-openwrt/25.12.5/) / [mpc85xx](https://Katrovsky.github.io/curl-quic-openwrt/25.12.5/mpc85xx/)

- OpenWrt version: `25.12.5`
- Target: `mpc85xx`
- Subtarget: `p1010`
- Package architecture: `powerpc_8548`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.5/targets/mpc85xx/p1010/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/powerpc_8548/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/powerpc_8548/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/powerpc_8548/packages.adb)

Architecture feed: [powerpc_8548](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/powerpc_8548/)

