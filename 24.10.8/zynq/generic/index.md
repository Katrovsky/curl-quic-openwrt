---
layout: default
title: "OpenWrt 24.10.8 zynq/generic"
---

# OpenWrt 24.10.8 zynq/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.8](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/) / [zynq](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/zynq/)

- OpenWrt version: `24.10.8`
- Target: `zynq`
- Subtarget: `generic`
- Package architecture: `arm_cortex-a9_neon`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.8/targets/zynq/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.8/zynq/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_arm_cortex-a9_neon.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_neon/curl-quic_8.24.0-r1_arm_cortex-a9_neon.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/zynq/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/zynq/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/zynq/generic/Packages.sig)

