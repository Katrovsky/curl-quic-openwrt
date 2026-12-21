---
layout: default
title: "OpenWrt 24.10.6 ramips/rt3883"
---

# OpenWrt 24.10.6 ramips/rt3883

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.6](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/) / [ramips](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/ramips/)

- OpenWrt version: `24.10.6`
- Target: `ramips`
- Subtarget: `rt3883`
- Package architecture: `mipsel_74kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.6/targets/ramips/rt3883/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.6/ramips/rt3883" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_mipsel_74kc.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_74kc/curl-quic_8.24.0-r1_mipsel_74kc.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/ramips/rt3883/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/ramips/rt3883/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/ramips/rt3883/Packages.sig)

