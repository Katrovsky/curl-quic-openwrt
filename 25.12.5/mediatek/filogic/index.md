---
layout: default
title: "OpenWrt 25.12.5 mediatek/filogic"
---

# OpenWrt 25.12.5 mediatek/filogic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.5](https://katrovsky.github.io/curl-quic-openwrt/25.12.5/) / [mediatek](https://katrovsky.github.io/curl-quic-openwrt/25.12.5/mediatek/)

- OpenWrt version: `25.12.5`
- Target: `mediatek`
- Subtarget: `filogic`
- Package architecture: `aarch64_cortex-a53`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.5/targets/mediatek/filogic/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a53/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a53/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a53/packages.adb)

Architecture feed: [aarch64_cortex-a53](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a53/)

