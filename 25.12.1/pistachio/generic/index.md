---
layout: default
title: "OpenWrt 25.12.1 pistachio/generic"
---

# OpenWrt 25.12.1 pistachio/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.1](https://Katrovsky.github.io/curl-quic-openwrt/25.12.1/) / [pistachio](https://Katrovsky.github.io/curl-quic-openwrt/25.12.1/pistachio/)

- OpenWrt version: `25.12.1`
- Target: `pistachio`
- Subtarget: `generic`
- Package architecture: `mipsel_24kc_24kf`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.1/targets/pistachio/generic/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc_24kf/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc_24kf/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc_24kf/packages.adb)

Architecture feed: [mipsel_24kc_24kf](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc_24kf/)

