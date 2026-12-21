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

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.8/mvebu/cortexa9" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_arm_cortex-a9_vfpv3-d16.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_vfpv3-d16/curl-quic_8.24.0-r1_arm_cortex-a9_vfpv3-d16.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/mvebu/cortexa9/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/mvebu/cortexa9/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/mvebu/cortexa9/Packages.sig)

