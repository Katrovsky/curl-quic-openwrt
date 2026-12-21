---
layout: default
title: "OpenWrt 25.12.5 mvebu/cortexa9"
---

# OpenWrt 25.12.5 mvebu/cortexa9

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.5](https://katrovsky.github.io/curl-quic-openwrt/25.12.5/) / [mvebu](https://katrovsky.github.io/curl-quic-openwrt/25.12.5/mvebu/)

- OpenWrt version: `25.12.5`
- Target: `mvebu`
- Subtarget: `cortexa9`
- Package architecture: `arm_cortex-a9_vfpv3-d16`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.5/targets/mvebu/cortexa9/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a9_vfpv3-d16/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a9_vfpv3-d16/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a9_vfpv3-d16/packages.adb)

Architecture feed: [arm_cortex-a9_vfpv3-d16](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a9_vfpv3-d16/)

