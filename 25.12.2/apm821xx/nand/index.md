---
layout: default
title: "OpenWrt 25.12.2 apm821xx/nand"
---

# OpenWrt 25.12.2 apm821xx/nand

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.2](https://katrovsky.github.io/curl-quic-openwrt/25.12.2/) / [apm821xx](https://katrovsky.github.io/curl-quic-openwrt/25.12.2/apm821xx/)

- OpenWrt version: `25.12.2`
- Target: `apm821xx`
- Subtarget: `nand`
- Package architecture: `powerpc_464fp`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.2/targets/apm821xx/nand/)

## Configure Feed

```sh
mkdir -p /etc/apk/keys
wget -O /etc/apk/keys/curl-quic.pem "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem"
echo "https://katrovsky.github.io/curl-quic-openwrt/25.12.2/apm821xx/nand/packages.adb" >> /etc/apk/repositories.d/customfeeds.list
```

## Install Packages

```sh
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/powerpc_464fp/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/25.12.2/apm821xx/nand/packages.adb)

