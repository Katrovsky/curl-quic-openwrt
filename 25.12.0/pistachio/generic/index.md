---
layout: default
title: "OpenWrt 25.12.0 pistachio/generic"
---

# OpenWrt 25.12.0 pistachio/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.0](https://katrovsky.github.io/curl-quic-openwrt/25.12.0/) / [pistachio](https://katrovsky.github.io/curl-quic-openwrt/25.12.0/pistachio/)

- OpenWrt version: `25.12.0`
- Target: `pistachio`
- Subtarget: `generic`
- Package architecture: `mipsel_24kc_24kf`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.0/targets/pistachio/generic/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc_24kf/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc_24kf/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc_24kf/packages.adb)

Architecture feed: [mipsel_24kc_24kf](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc_24kf/)

