---
layout: default
title: "OpenWrt 24.10.1 mpc85xx/p1020"
---

# OpenWrt 24.10.1 mpc85xx/p1020

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.1](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/) / [mpc85xx](https://katrovsky.github.io/curl-quic-openwrt/24.10.1/mpc85xx/)

- OpenWrt version: `24.10.1`
- Target: `mpc85xx`
- Subtarget: `p1020`
- Package architecture: `powerpc_8548`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.1/targets/mpc85xx/p1020/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_8548"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_8548/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_8548/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_8548/Packages.sig)
- [curl-quic_8.24.0-r1_powerpc_8548.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_8548/curl-quic_8.24.0-r1_powerpc_8548.ipk)

Architecture feed: [powerpc_8548](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_8548/)

