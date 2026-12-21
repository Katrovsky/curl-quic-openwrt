---
layout: default
title: "OpenWrt 24.10.2 qoriq/generic"
---

# OpenWrt 24.10.2 qoriq/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.2](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/) / [qoriq](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/qoriq/)

- OpenWrt version: `24.10.2`
- Target: `qoriq`
- Subtarget: `generic`
- Package architecture: `powerpc64_e5500`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.2/targets/qoriq/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.2/qoriq/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_powerpc64_e5500.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc64_e5500/curl-quic_8.24.0-r1_powerpc64_e5500.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/qoriq/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/qoriq/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/qoriq/generic/Packages.sig)

