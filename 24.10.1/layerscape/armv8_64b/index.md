---
layout: default
title: "OpenWrt 24.10.1 layerscape/armv8_64b"
---

# OpenWrt 24.10.1 layerscape/armv8_64b

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.1](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/) / [layerscape](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/layerscape/)

- OpenWrt version: `24.10.1`
- Target: `layerscape`
- Subtarget: `armv8_64b`
- Package architecture: `aarch64_generic`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.1/targets/layerscape/armv8_64b/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.1/layerscape/armv8_64b" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_aarch64_generic.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_generic/curl-quic_8.24.0-r1_aarch64_generic.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/layerscape/armv8_64b/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/layerscape/armv8_64b/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/layerscape/armv8_64b/Packages.sig)

