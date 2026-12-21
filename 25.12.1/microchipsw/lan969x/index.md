---
layout: default
title: "OpenWrt 25.12.1 microchipsw/lan969x"
---

# OpenWrt 25.12.1 microchipsw/lan969x

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.1](https://katrovsky.github.io/curl-quic-openwrt/25.12.1/) / [microchipsw](https://katrovsky.github.io/curl-quic-openwrt/25.12.1/microchipsw/)

- OpenWrt version: `25.12.1`
- Target: `microchipsw`
- Subtarget: `lan969x`
- Package architecture: `aarch64_cortex-a53`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.1/targets/microchipsw/lan969x/)

## Configure Feed

```sh
mkdir -p /etc/apk/keys
wget -O /etc/apk/keys/curl-quic.pem "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem"
echo "https://katrovsky.github.io/curl-quic-openwrt/25.12.1/microchipsw/lan969x/packages.adb" >> /etc/apk/repositories.d/customfeeds.list
```

## Install Packages

```sh
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a53/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/25.12.1/microchipsw/lan969x/packages.adb)

