---
layout: default
title: "OpenWrt 25.12.3 at91/sama5"
---

# OpenWrt 25.12.3 at91/sama5

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.3](https://Katrovsky.github.io/curl-quic-openwrt/25.12.3/) / [at91](https://Katrovsky.github.io/curl-quic-openwrt/25.12.3/at91/)

- OpenWrt version: `25.12.3`
- Target: `at91`
- Subtarget: `sama5`
- Package architecture: `arm_cortex-a5_vfpv4`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.3/targets/at91/sama5/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a5_vfpv4/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a5_vfpv4/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a5_vfpv4/packages.adb)

Architecture feed: [arm_cortex-a5_vfpv4](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a5_vfpv4/)

