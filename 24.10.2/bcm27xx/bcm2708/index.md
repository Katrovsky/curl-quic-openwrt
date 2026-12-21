---
layout: default
title: "OpenWrt 24.10.2 bcm27xx/bcm2708"
---

# OpenWrt 24.10.2 bcm27xx/bcm2708

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.2](https://Katrovsky.github.io/curl-quic-openwrt/24.10.2/) / [bcm27xx](https://Katrovsky.github.io/curl-quic-openwrt/24.10.2/bcm27xx/)

- OpenWrt version: `24.10.2`
- Target: `bcm27xx`
- Subtarget: `bcm2708`
- Package architecture: `arm_arm1176jzf-s_vfp`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.2/targets/bcm27xx/bcm2708/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp/Packages.sig)
- [curl-quic_8.24.0-r1_arm_arm1176jzf-s_vfp.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp/curl-quic_8.24.0-r1_arm_arm1176jzf-s_vfp.ipk)

Architecture feed: [arm_arm1176jzf-s_vfp](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp/)

