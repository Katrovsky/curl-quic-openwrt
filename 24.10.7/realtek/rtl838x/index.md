---
layout: default
title: "OpenWrt 24.10.7 realtek/rtl838x"
---

# OpenWrt 24.10.7 realtek/rtl838x

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.7](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/) / [realtek](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/realtek/)

- OpenWrt version: `24.10.7`
- Target: `realtek`
- Subtarget: `rtl838x`
- Package architecture: `mips_4kec`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.7/targets/realtek/rtl838x/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.7/realtek/rtl838x" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_mips_4kec.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_4kec/curl-quic_8.24.0-r1_mips_4kec.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/realtek/rtl838x/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/realtek/rtl838x/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/realtek/rtl838x/Packages.sig)

