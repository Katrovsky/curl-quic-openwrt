---
layout: default
title: "OpenWrt 25.12.5 starfive/generic"
---

# OpenWrt 25.12.5 starfive/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.5](https://katrovsky.github.io/curl-quic-openwrt/25.12.5/) / [starfive](https://katrovsky.github.io/curl-quic-openwrt/25.12.5/starfive/)

- OpenWrt version: `25.12.5`
- Target: `starfive`
- Subtarget: `generic`
- Package architecture: `riscv64_generic`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.5/targets/starfive/generic/)

## Configure Feed

```sh
mkdir -p /etc/apk/keys
wget -O /etc/apk/keys/curl-quic.pem "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem"
echo "https://katrovsky.github.io/curl-quic-openwrt/25.12.5/starfive/generic/packages.adb" >> /etc/apk/repositories.d/customfeeds.list
```

## Install Packages

```sh
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/riscv64_generic/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/25.12.5/starfive/generic/packages.adb)

