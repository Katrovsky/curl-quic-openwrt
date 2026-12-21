---
layout: default
title: "OpenWrt 24.10.1 x86/generic"
---

# OpenWrt 24.10.1 x86/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.1](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/) / [x86](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/x86/)

- OpenWrt version: `24.10.1`
- Target: `x86`
- Subtarget: `generic`
- Package architecture: `i386_pentium4`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.1/targets/x86/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.1/x86/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_i386_pentium4.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/i386_pentium4/curl-quic_8.24.0-r1_i386_pentium4.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/x86/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/x86/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/x86/generic/Packages.sig)

