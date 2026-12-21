---
layout: default
title: "OpenWrt 24.10.4 d1/generic"
---

# OpenWrt 24.10.4 d1/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.4](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/) / [d1](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/d1/)

- OpenWrt version: `24.10.4`
- Target: `d1`
- Subtarget: `generic`
- Package architecture: `riscv64_riscv64`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.4/targets/d1/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.4/d1/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_riscv64_riscv64.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/curl-quic_8.24.0-r1_riscv64_riscv64.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/d1/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/d1/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/d1/generic/Packages.sig)

