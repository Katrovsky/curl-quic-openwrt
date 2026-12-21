---
layout: default
title: "OpenWrt 24.10.5 x86/legacy"
---

# OpenWrt 24.10.5 x86/legacy

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.5](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/) / [x86](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/x86/)

- OpenWrt version: `24.10.5`
- Target: `x86`
- Subtarget: `legacy`
- Package architecture: `i386_pentium-mmx`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.5/targets/x86/legacy/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.5/x86/legacy" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_i386_pentium-mmx.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/i386_pentium-mmx/curl-quic_8.24.0-r1_i386_pentium-mmx.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/x86/legacy/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/x86/legacy/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/x86/legacy/Packages.sig)

