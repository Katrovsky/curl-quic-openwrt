---
layout: default
title: "OpenWrt 24.10.0 starfive/generic"
---

# OpenWrt 24.10.0 starfive/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.0](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/) / [starfive](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/starfive/)

- OpenWrt version: `24.10.0`
- Target: `starfive`
- Subtarget: `generic`
- Package architecture: `riscv64_riscv64`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.0/targets/starfive/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.0/starfive/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/starfive/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/starfive/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/starfive/generic/Packages.sig)

Package files: [riscv64_riscv64](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/)

