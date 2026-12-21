---
layout: default
title: "OpenWrt 24.10.8 mvebu/cortexa9"
---

# OpenWrt 24.10.8 mvebu/cortexa9

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.8](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/) / [mvebu](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/mvebu/)

- OpenWrt version: `24.10.8`
- Target: `mvebu`
- Subtarget: `cortexa9`
- Package architecture: `arm_cortex-a9_vfpv3-d16`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.8/targets/mvebu/cortexa9/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_vfpv3-d16"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_vfpv3-d16/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_vfpv3-d16/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_vfpv3-d16/Packages.sig)
- [curl-quic_8.24.0-r1_arm_cortex-a9_vfpv3-d16.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_vfpv3-d16/curl-quic_8.24.0-r1_arm_cortex-a9_vfpv3-d16.ipk)

Architecture feed: [arm_cortex-a9_vfpv3-d16](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_vfpv3-d16/)

