---
layout: default
title: "OpenWrt 24.10.1 ramips/rt305x"
---

# OpenWrt 24.10.1 ramips/rt305x

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.1](https://Katrovsky.github.io/curl-quic-openwrt/24.10.1/) / [ramips](https://Katrovsky.github.io/curl-quic-openwrt/24.10.1/ramips/)

- OpenWrt version: `24.10.1`
- Target: `ramips`
- Subtarget: `rt305x`
- Package architecture: `mipsel_24kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.1/targets/ramips/rt305x/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/Packages.sig)
- [curl-quic_8.24.0-r1_mipsel_24kc.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/curl-quic_8.24.0-r1_mipsel_24kc.ipk)

Architecture feed: [mipsel_24kc](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/)

