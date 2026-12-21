---
layout: default
title: "OpenWrt 24.10.4 loongarch64/generic"
---

# OpenWrt 24.10.4 loongarch64/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.4](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/) / [loongarch64](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/loongarch64/)

- OpenWrt version: `24.10.4`
- Target: `loongarch64`
- Subtarget: `generic`
- Package architecture: `loongarch64_generic`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.4/targets/loongarch64/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.4/loongarch64/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_loongarch64_generic.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/loongarch64_generic/curl-quic_8.24.0-r1_loongarch64_generic.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/loongarch64/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/loongarch64/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/loongarch64/generic/Packages.sig)

