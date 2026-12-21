---
layout: default
title: "OpenWrt 24.10.0 layerscape/armv7"
---

# OpenWrt 24.10.0 layerscape/armv7

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.0](https://Katrovsky.github.io/curl-quic-openwrt/24.10.0/) / [layerscape](https://Katrovsky.github.io/curl-quic-openwrt/24.10.0/layerscape/)

- OpenWrt version: `24.10.0`
- Target: `layerscape`
- Subtarget: `armv7`
- Package architecture: `arm_cortex-a7_neon-vfpv4`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.0/targets/layerscape/armv7/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a7_neon-vfpv4"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a7_neon-vfpv4/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a7_neon-vfpv4/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a7_neon-vfpv4/Packages.sig)
- [curl-quic_8.24.0-r1_arm_cortex-a7_neon-vfpv4.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a7_neon-vfpv4/curl-quic_8.24.0-r1_arm_cortex-a7_neon-vfpv4.ipk)

Architecture feed: [arm_cortex-a7_neon-vfpv4](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a7_neon-vfpv4/)

