---
layout: default
title: "OpenWrt 25.12.6 mpc85xx/p1020"
---

# OpenWrt 25.12.6 mpc85xx/p1020

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.6](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/) / [mpc85xx](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/mpc85xx/)

- OpenWrt version: `25.12.6`
- Target: `mpc85xx`
- Subtarget: `p1020`
- Package architecture: `powerpc_8548`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.6/targets/mpc85xx/p1020/)

## Configure Feed

```sh
mkdir -p /etc/apk/keys
wget -O /etc/apk/keys/curl-quic.pem "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem"
echo "https://katrovsky.github.io/curl-quic-openwrt/25.12.6/mpc85xx/p1020/packages.adb" >> /etc/apk/repositories.d/customfeeds.list
```

## Install Packages

```sh
apk update
apk add curl-quic
```

## Feed files

- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/25.12.6/mpc85xx/p1020/packages.adb)

Package files: [powerpc_8548](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/powerpc_8548/)

