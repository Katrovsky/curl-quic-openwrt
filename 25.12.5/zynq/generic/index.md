---
layout: default
title: "OpenWrt 25.12.5 zynq/generic"
---

# OpenWrt 25.12.5 zynq/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.5](https://Katrovsky.github.io/curl-quic-openwrt/25.12.5/) / [zynq](https://Katrovsky.github.io/curl-quic-openwrt/25.12.5/zynq/)

- OpenWrt version: `25.12.5`
- Target: `zynq`
- Subtarget: `generic`
- Package architecture: `arm_cortex-a9_neon`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.5/targets/zynq/generic/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a9_neon/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a9_neon/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a9_neon/packages.adb)

Architecture feed: [arm_cortex-a9_neon](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a9_neon/)

