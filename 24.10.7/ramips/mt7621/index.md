---
layout: default
title: "OpenWrt 24.10.7 ramips/mt7621"
---

# OpenWrt 24.10.7 ramips/mt7621

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.7](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/) / [ramips](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/ramips/)

- OpenWrt version: `24.10.7`
- Target: `ramips`
- Subtarget: `mt7621`
- Package architecture: `mipsel_24kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.7/targets/ramips/mt7621/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.7/ramips/mt7621" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_mipsel_24kc.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/curl-quic_8.24.0-r1_mipsel_24kc.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/ramips/mt7621/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/ramips/mt7621/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/ramips/mt7621/Packages.sig)

