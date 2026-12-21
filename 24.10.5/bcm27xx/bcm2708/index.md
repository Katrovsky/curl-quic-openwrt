---
layout: default
title: "OpenWrt 24.10.5 bcm27xx/bcm2708"
---

# OpenWrt 24.10.5 bcm27xx/bcm2708

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.5](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/) / [bcm27xx](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/bcm27xx/)

- OpenWrt version: `24.10.5`
- Target: `bcm27xx`
- Subtarget: `bcm2708`
- Package architecture: `arm_arm1176jzf-s_vfp`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.5/targets/bcm27xx/bcm2708/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.5/bcm27xx/bcm2708" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_arm_arm1176jzf-s_vfp.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp/curl-quic_8.24.0-r1_arm_arm1176jzf-s_vfp.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/bcm27xx/bcm2708/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/bcm27xx/bcm2708/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/bcm27xx/bcm2708/Packages.sig)

