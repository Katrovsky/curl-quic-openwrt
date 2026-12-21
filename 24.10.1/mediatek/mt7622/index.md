---
layout: default
title: "OpenWrt 24.10.1 mediatek/mt7622"
---

# OpenWrt 24.10.1 mediatek/mt7622

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.1](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/) / [mediatek](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/mediatek/)

- OpenWrt version: `24.10.1`
- Target: `mediatek`
- Subtarget: `mt7622`
- Package architecture: `aarch64_cortex-a53`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.1/targets/mediatek/mt7622/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.1/mediatek/mt7622" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_aarch64_cortex-a53.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/curl-quic_8.24.0-r1_aarch64_cortex-a53.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/mediatek/mt7622/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/mediatek/mt7622/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/mediatek/mt7622/Packages.sig)

