---
layout: default
title: "OpenWrt 24.10.8 bcm27xx/bcm2712"
---

# OpenWrt 24.10.8 bcm27xx/bcm2712

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.8](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/) / [bcm27xx](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/bcm27xx/)

- OpenWrt version: `24.10.8`
- Target: `bcm27xx`
- Subtarget: `bcm2712`
- Package architecture: `aarch64_cortex-a76`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.8/targets/bcm27xx/bcm2712/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.8/bcm27xx/bcm2712" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_aarch64_cortex-a76.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a76/curl-quic_8.24.0-r1_aarch64_cortex-a76.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/bcm27xx/bcm2712/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/bcm27xx/bcm2712/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/bcm27xx/bcm2712/Packages.sig)

