---
layout: default
title: "OpenWrt 24.10.5 mediatek/filogic"
---

# OpenWrt 24.10.5 mediatek/filogic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.5](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/) / [mediatek](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/mediatek/)

- OpenWrt version: `24.10.5`
- Target: `mediatek`
- Subtarget: `filogic`
- Package architecture: `aarch64_cortex-a53`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.5/targets/mediatek/filogic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.5/mediatek/filogic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_aarch64_cortex-a53.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/curl-quic_8.24.0-r1_aarch64_cortex-a53.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/mediatek/filogic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/mediatek/filogic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/mediatek/filogic/Packages.sig)

