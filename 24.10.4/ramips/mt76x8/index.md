---
layout: default
title: "OpenWrt 24.10.4 ramips/mt76x8"
---

# OpenWrt 24.10.4 ramips/mt76x8

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.4](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/) / [ramips](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/ramips/)

- OpenWrt version: `24.10.4`
- Target: `ramips`
- Subtarget: `mt76x8`
- Package architecture: `mipsel_24kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.4/targets/ramips/mt76x8/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.4/ramips/mt76x8" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_mipsel_24kc.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/curl-quic_8.24.0-r1_mipsel_24kc.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/ramips/mt76x8/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/ramips/mt76x8/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/ramips/mt76x8/Packages.sig)

