---
layout: default
title: "OpenWrt 24.10.4 x86/64"
---

# OpenWrt 24.10.4 x86/64

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.4](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/) / [x86](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/x86/)

- OpenWrt version: `24.10.4`
- Target: `x86`
- Subtarget: `64`
- Package architecture: `x86_64`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.4/targets/x86/64/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.4/x86/64" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_x86_64.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/x86_64/curl-quic_8.24.0-r1_x86_64.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/x86/64/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/x86/64/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/x86/64/Packages.sig)

