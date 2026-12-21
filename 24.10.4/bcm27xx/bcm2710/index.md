---
layout: default
title: "OpenWrt 24.10.4 bcm27xx/bcm2710"
---

# OpenWrt 24.10.4 bcm27xx/bcm2710

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.4](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/) / [bcm27xx](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/bcm27xx/)

- OpenWrt version: `24.10.4`
- Target: `bcm27xx`
- Subtarget: `bcm2710`
- Package architecture: `aarch64_cortex-a53`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.4/targets/bcm27xx/bcm2710/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.4/bcm27xx/bcm2710" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_aarch64_cortex-a53.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/curl-quic_8.24.0-r1_aarch64_cortex-a53.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/bcm27xx/bcm2710/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/bcm27xx/bcm2710/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/bcm27xx/bcm2710/Packages.sig)

