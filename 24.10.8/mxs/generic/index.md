---
layout: default
title: "OpenWrt 24.10.8 mxs/generic"
---

# OpenWrt 24.10.8 mxs/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.8](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/) / [mxs](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/mxs/)

- OpenWrt version: `24.10.8`
- Target: `mxs`
- Subtarget: `generic`
- Package architecture: `arm_arm926ej-s`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.8/targets/mxs/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.8/mxs/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_arm_arm926ej-s.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm926ej-s/curl-quic_8.24.0-r1_arm_arm926ej-s.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/mxs/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/mxs/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/mxs/generic/Packages.sig)

