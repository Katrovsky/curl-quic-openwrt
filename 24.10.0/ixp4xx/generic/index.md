---
layout: default
title: "OpenWrt 24.10.0 ixp4xx/generic"
---

# OpenWrt 24.10.0 ixp4xx/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.0](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/) / [ixp4xx](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/ixp4xx/)

- OpenWrt version: `24.10.0`
- Target: `ixp4xx`
- Subtarget: `generic`
- Package architecture: `armeb_xscale`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.0/targets/ixp4xx/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.0/ixp4xx/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_armeb_xscale.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/armeb_xscale/curl-quic_8.24.0-r1_armeb_xscale.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/ixp4xx/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/ixp4xx/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/ixp4xx/generic/Packages.sig)

