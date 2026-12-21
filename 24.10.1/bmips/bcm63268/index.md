---
layout: default
title: "OpenWrt 24.10.1 bmips/bcm63268"
---

# OpenWrt 24.10.1 bmips/bcm63268

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.1](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/) / [bmips](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/bmips/)

- OpenWrt version: `24.10.1`
- Target: `bmips`
- Subtarget: `bcm63268`
- Package architecture: `mips_mips32`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.1/targets/bmips/bcm63268/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.1/bmips/bcm63268" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_mips_mips32.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_mips32/curl-quic_8.24.0-r1_mips_mips32.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/bmips/bcm63268/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/bmips/bcm63268/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/bmips/bcm63268/Packages.sig)

