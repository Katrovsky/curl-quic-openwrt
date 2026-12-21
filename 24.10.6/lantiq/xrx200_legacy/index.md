---
layout: default
title: "OpenWrt 24.10.6 lantiq/xrx200_legacy"
---

# OpenWrt 24.10.6 lantiq/xrx200_legacy

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.6](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/) / [lantiq](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/lantiq/)

- OpenWrt version: `24.10.6`
- Target: `lantiq`
- Subtarget: `xrx200_legacy`
- Package architecture: `mips_24kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.6/targets/lantiq/xrx200_legacy/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.6/lantiq/xrx200_legacy" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_mips_24kc.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/curl-quic_8.24.0-r1_mips_24kc.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/lantiq/xrx200_legacy/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/lantiq/xrx200_legacy/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/lantiq/xrx200_legacy/Packages.sig)

