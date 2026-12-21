---
layout: default
title: "OpenWrt 24.10.7 bcm53xx/generic"
---

# OpenWrt 24.10.7 bcm53xx/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.7](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/) / [bcm53xx](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/bcm53xx/)

- OpenWrt version: `24.10.7`
- Target: `bcm53xx`
- Subtarget: `generic`
- Package architecture: `arm_cortex-a9`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.7/targets/bcm53xx/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.7/bcm53xx/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_arm_cortex-a9.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9/curl-quic_8.24.0-r1_arm_cortex-a9.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/bcm53xx/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/bcm53xx/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/bcm53xx/generic/Packages.sig)

