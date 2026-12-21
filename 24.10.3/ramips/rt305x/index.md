---
layout: default
title: "OpenWrt 24.10.3 ramips/rt305x"
---

# OpenWrt 24.10.3 ramips/rt305x

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.3](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/) / [ramips](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/ramips/)

- OpenWrt version: `24.10.3`
- Target: `ramips`
- Subtarget: `rt305x`
- Package architecture: `mipsel_24kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.3/targets/ramips/rt305x/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.3/ramips/rt305x" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_mipsel_24kc.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/curl-quic_8.24.0-r1_mipsel_24kc.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/ramips/rt305x/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/ramips/rt305x/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/ramips/rt305x/Packages.sig)

