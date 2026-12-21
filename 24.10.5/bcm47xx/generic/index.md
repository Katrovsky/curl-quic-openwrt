---
layout: default
title: "OpenWrt 24.10.5 bcm47xx/generic"
---

# OpenWrt 24.10.5 bcm47xx/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.5](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/) / [bcm47xx](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/bcm47xx/)

- OpenWrt version: `24.10.5`
- Target: `bcm47xx`
- Subtarget: `generic`
- Package architecture: `mipsel_mips32`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.5/targets/bcm47xx/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.5/bcm47xx/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_mipsel_mips32.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_mips32/curl-quic_8.24.0-r1_mipsel_mips32.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/bcm47xx/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/bcm47xx/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/bcm47xx/generic/Packages.sig)

