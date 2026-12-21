---
layout: default
title: "OpenWrt 24.10.8 armsr/armv8"
---

# OpenWrt 24.10.8 armsr/armv8

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.8](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/) / [armsr](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/armsr/)

- OpenWrt version: `24.10.8`
- Target: `armsr`
- Subtarget: `armv8`
- Package architecture: `aarch64_generic`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.8/targets/armsr/armv8/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.8/armsr/armv8" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_aarch64_generic.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_generic/curl-quic_8.24.0-r1_aarch64_generic.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/armsr/armv8/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/armsr/armv8/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/armsr/armv8/Packages.sig)

