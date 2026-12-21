---
layout: default
title: "OpenWrt 25.12.1 ipq40xx/chromium"
---

# OpenWrt 25.12.1 ipq40xx/chromium

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.1](https://Katrovsky.github.io/curl-quic-openwrt/25.12.1/) / [ipq40xx](https://Katrovsky.github.io/curl-quic-openwrt/25.12.1/ipq40xx/)

- OpenWrt version: `25.12.1`
- Target: `ipq40xx`
- Subtarget: `chromium`
- Package architecture: `arm_cortex-a7_neon-vfpv4`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.1/targets/ipq40xx/chromium/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a7_neon-vfpv4/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a7_neon-vfpv4/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a7_neon-vfpv4/packages.adb)

Architecture feed: [arm_cortex-a7_neon-vfpv4](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a7_neon-vfpv4/)

