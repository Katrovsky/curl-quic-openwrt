---
layout: default
title: "OpenWrt 24.10.5 bmips/bcm63268"
---

# OpenWrt 24.10.5 bmips/bcm63268

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.5](https://Katrovsky.github.io/curl-quic-openwrt/24.10.5/) / [bmips](https://Katrovsky.github.io/curl-quic-openwrt/24.10.5/bmips/)

- OpenWrt version: `24.10.5`
- Target: `bmips`
- Subtarget: `bcm63268`
- Package architecture: `mips_mips32`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.5/targets/bmips/bcm63268/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_mips32"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_mips32/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_mips32/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_mips32/Packages.sig)
- [curl-quic_8.24.0-r1_mips_mips32.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_mips32/curl-quic_8.24.0-r1_mips_mips32.ipk)

Architecture feed: [mips_mips32](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_mips32/)

