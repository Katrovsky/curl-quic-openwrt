---
layout: default
title: "OpenWrt 25.12.6 realtek/rtl930x"
---

# OpenWrt 25.12.6 realtek/rtl930x

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.6](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/) / [realtek](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/realtek/)

- OpenWrt version: `25.12.6`
- Target: `realtek`
- Subtarget: `rtl930x`
- Package architecture: `mips_24kc`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.6/targets/realtek/rtl930x/)

## Configure Feed

```sh
mkdir -p /etc/apk/keys
wget -O /etc/apk/keys/curl-quic.pem "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem"
echo "https://katrovsky.github.io/curl-quic-openwrt/25.12.6/realtek/rtl930x/packages.adb" >> /etc/apk/repositories.d/customfeeds.list
```

## Install Packages

```sh
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mips_24kc/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/realtek/rtl930x/packages.adb)

