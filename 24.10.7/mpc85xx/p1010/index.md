---
layout: default
title: "OpenWrt 24.10.7 mpc85xx/p1010"
---

# OpenWrt 24.10.7 mpc85xx/p1010

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.7](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/) / [mpc85xx](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/mpc85xx/)

- OpenWrt version: `24.10.7`
- Target: `mpc85xx`
- Subtarget: `p1010`
- Package architecture: `powerpc_8548`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.7/targets/mpc85xx/p1010/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.7/mpc85xx/p1010" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_powerpc_8548.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_8548/curl-quic_8.24.0-r1_powerpc_8548.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/mpc85xx/p1010/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/mpc85xx/p1010/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/mpc85xx/p1010/Packages.sig)

