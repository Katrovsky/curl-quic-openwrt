---
layout: default
title: "OpenWrt 24.10.3 apm821xx/sata"
---

# OpenWrt 24.10.3 apm821xx/sata

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.3](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/) / [apm821xx](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/apm821xx/)

- OpenWrt version: `24.10.3`
- Target: `apm821xx`
- Subtarget: `sata`
- Package architecture: `powerpc_464fp`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.3/targets/apm821xx/sata/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.3/apm821xx/sata" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_powerpc_464fp.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp/curl-quic_8.24.0-r1_powerpc_464fp.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/apm821xx/sata/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/apm821xx/sata/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/apm821xx/sata/Packages.sig)

