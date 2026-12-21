---
layout: default
title: "OpenWrt 24.10.0 omap/generic"
---

# OpenWrt 24.10.0 omap/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.0](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/) / [omap](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/omap/)

- OpenWrt version: `24.10.0`
- Target: `omap`
- Subtarget: `generic`
- Package architecture: `arm_cortex-a8_vfpv3`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.0/targets/omap/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a8_vfpv3"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a8_vfpv3/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a8_vfpv3/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a8_vfpv3/Packages.sig)
- [curl-quic_8.24.0-r1_arm_cortex-a8_vfpv3.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a8_vfpv3/curl-quic_8.24.0-r1_arm_cortex-a8_vfpv3.ipk)

Architecture feed: [arm_cortex-a8_vfpv3](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a8_vfpv3/)

