---
layout: default
title: "OpenWrt 25.12.3 apm821xx/sata"
---

# OpenWrt 25.12.3 apm821xx/sata

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.3](https://katrovsky.github.io/curl-quic-openwrt/25.12.3/) / [apm821xx](https://katrovsky.github.io/curl-quic-openwrt/25.12.3/apm821xx/)

- OpenWrt version: `25.12.3`
- Target: `apm821xx`
- Subtarget: `sata`
- Package architecture: `powerpc_464fp`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.3/targets/apm821xx/sata/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/powerpc_464fp/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/powerpc_464fp/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/powerpc_464fp/packages.adb)

Architecture feed: [powerpc_464fp](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/powerpc_464fp/)

