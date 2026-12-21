---
layout: default
title: "OpenWrt 24.10.7 bcm47xx/mips74k"
---

# OpenWrt 24.10.7 bcm47xx/mips74k

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.7](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/) / [bcm47xx](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/bcm47xx/)

- OpenWrt version: `24.10.7`
- Target: `bcm47xx`
- Subtarget: `mips74k`
- Package architecture: `mipsel_74kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.7/targets/bcm47xx/mips74k/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.7/bcm47xx/mips74k" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_mipsel_74kc.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_74kc/curl-quic_8.24.0-r1_mipsel_74kc.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/bcm47xx/mips74k/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/bcm47xx/mips74k/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/bcm47xx/mips74k/Packages.sig)

