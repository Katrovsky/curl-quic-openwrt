---
layout: default
title: "OpenWrt 25.12.0 ramips/mt7620"
---

# OpenWrt 25.12.0 ramips/mt7620

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.0](https://katrovsky.github.io/curl-quic-openwrt/25.12.0/) / [ramips](https://katrovsky.github.io/curl-quic-openwrt/25.12.0/ramips/)

- OpenWrt version: `25.12.0`
- Target: `ramips`
- Subtarget: `mt7620`
- Package architecture: `mipsel_24kc`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.0/targets/ramips/mt7620/)

## Configure Feed

```sh
mkdir -p /etc/apk/keys
wget -O /etc/apk/keys/curl-quic.pem "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem"
echo "https://katrovsky.github.io/curl-quic-openwrt/25.12.0/ramips/mt7620/packages.adb" >> /etc/apk/repositories.d/customfeeds.list
```

## Install Packages

```sh
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mipsel_24kc/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/25.12.0/ramips/mt7620/packages.adb)

