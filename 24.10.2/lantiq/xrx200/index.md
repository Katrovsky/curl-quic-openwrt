---
layout: default
title: "OpenWrt 24.10.2 lantiq/xrx200"
---

# OpenWrt 24.10.2 lantiq/xrx200

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.2](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/) / [lantiq](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/lantiq/)

- OpenWrt version: `24.10.2`
- Target: `lantiq`
- Subtarget: `xrx200`
- Package architecture: `mips_24kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.2/targets/lantiq/xrx200/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.2/lantiq/xrx200" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/lantiq/xrx200/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/lantiq/xrx200/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/lantiq/xrx200/Packages.sig)

Package files: [mips_24kc](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/)

