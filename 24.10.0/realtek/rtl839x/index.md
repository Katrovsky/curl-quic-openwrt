---
layout: default
title: "OpenWrt 24.10.0 realtek/rtl839x"
---

# OpenWrt 24.10.0 realtek/rtl839x

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.0](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/) / [realtek](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/realtek/)

- OpenWrt version: `24.10.0`
- Target: `realtek`
- Subtarget: `rtl839x`
- Package architecture: `mips_24kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.0/targets/realtek/rtl839x/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.0/realtek/rtl839x" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_mips_24kc.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/curl-quic_8.24.0-r1_mips_24kc.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/realtek/rtl839x/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/realtek/rtl839x/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/realtek/rtl839x/Packages.sig)

