---
layout: default
title: "OpenWrt 24.10.8 ixp4xx/generic"
---

# OpenWrt 24.10.8 ixp4xx/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.8](https://Katrovsky.github.io/curl-quic-openwrt/24.10.8/) / [ixp4xx](https://Katrovsky.github.io/curl-quic-openwrt/24.10.8/ixp4xx/)

- OpenWrt version: `24.10.8`
- Target: `ixp4xx`
- Subtarget: `generic`
- Package architecture: `armeb_xscale`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.8/targets/ixp4xx/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/armeb_xscale"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/armeb_xscale/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/armeb_xscale/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/armeb_xscale/Packages.sig)
- [curl-quic_8.24.0-r1_armeb_xscale.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/armeb_xscale/curl-quic_8.24.0-r1_armeb_xscale.ipk)

Architecture feed: [armeb_xscale](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/armeb_xscale/)

