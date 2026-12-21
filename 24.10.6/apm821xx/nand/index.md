---
layout: default
title: "OpenWrt 24.10.6 apm821xx/nand"
---

# OpenWrt 24.10.6 apm821xx/nand

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.6](https://Katrovsky.github.io/curl-quic-openwrt/24.10.6/) / [apm821xx](https://Katrovsky.github.io/curl-quic-openwrt/24.10.6/apm821xx/)

- OpenWrt version: `24.10.6`
- Target: `apm821xx`
- Subtarget: `nand`
- Package architecture: `powerpc_464fp`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.6/targets/apm821xx/nand/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp/Packages.sig)
- [curl-quic_8.24.0-r1_powerpc_464fp.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp/curl-quic_8.24.0-r1_powerpc_464fp.ipk)

Architecture feed: [powerpc_464fp](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp/)

