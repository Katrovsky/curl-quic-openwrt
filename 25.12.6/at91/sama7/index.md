---
layout: default
title: "OpenWrt 25.12.6 at91/sama7"
---

# OpenWrt 25.12.6 at91/sama7

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.6](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/) / [at91](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/at91/)

- OpenWrt version: `25.12.6`
- Target: `at91`
- Subtarget: `sama7`
- Package architecture: `arm_cortex-a7_vfpv4`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.6/targets/at91/sama7/)

## Configure Feed

```sh
mkdir -p /etc/apk/keys
wget -O /etc/apk/keys/curl-quic.pem "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem"
echo "https://katrovsky.github.io/curl-quic-openwrt/25.12.6/at91/sama7/packages.adb" >> /etc/apk/repositories.d/customfeeds.list
```

## Install Packages

```sh
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a7_vfpv4/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/at91/sama7/packages.adb)

