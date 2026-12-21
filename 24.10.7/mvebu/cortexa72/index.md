---
layout: default
title: "OpenWrt 24.10.7 mvebu/cortexa72"
---

# OpenWrt 24.10.7 mvebu/cortexa72

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.7](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/) / [mvebu](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/mvebu/)

- OpenWrt version: `24.10.7`
- Target: `mvebu`
- Subtarget: `cortexa72`
- Package architecture: `aarch64_cortex-a72`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.7/targets/mvebu/cortexa72/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.7/mvebu/cortexa72" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_aarch64_cortex-a72.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a72/curl-quic_8.24.0-r1_aarch64_cortex-a72.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/mvebu/cortexa72/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/mvebu/cortexa72/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/mvebu/cortexa72/Packages.sig)

