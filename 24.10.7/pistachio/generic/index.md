---
layout: default
title: "OpenWrt 24.10.7 pistachio/generic"
---

# OpenWrt 24.10.7 pistachio/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.7](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/) / [pistachio](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/pistachio/)

- OpenWrt version: `24.10.7`
- Target: `pistachio`
- Subtarget: `generic`
- Package architecture: `mipsel_24kc_24kf`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.7/targets/pistachio/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf/Packages.sig)
- [curl-quic_8.24.0-r1_mipsel_24kc_24kf.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf/curl-quic_8.24.0-r1_mipsel_24kc_24kf.ipk)

Architecture feed: [mipsel_24kc_24kf](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf/)

