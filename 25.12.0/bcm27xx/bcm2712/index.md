---
layout: default
title: "OpenWrt 25.12.0 bcm27xx/bcm2712"
---

# OpenWrt 25.12.0 bcm27xx/bcm2712

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.0](https://katrovsky.github.io/curl-quic-openwrt/25.12.0/) / [bcm27xx](https://katrovsky.github.io/curl-quic-openwrt/25.12.0/bcm27xx/)

- OpenWrt version: `25.12.0`
- Target: `bcm27xx`
- Subtarget: `bcm2712`
- Package architecture: `aarch64_cortex-a76`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.0/targets/bcm27xx/bcm2712/)

## Configure Feed

```sh
mkdir -p /etc/apk/keys
wget -O /etc/apk/keys/curl-quic.pem "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem"
echo "https://katrovsky.github.io/curl-quic-openwrt/25.12.0/bcm27xx/bcm2712/packages.adb" >> /etc/apk/repositories.d/customfeeds.list
```

## Install Packages

```sh
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a76/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/25.12.0/bcm27xx/bcm2712/packages.adb)

