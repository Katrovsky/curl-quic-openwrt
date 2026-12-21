---
layout: default
title: "OpenWrt 24.10.2 ramips/mt7621"
---

# OpenWrt 24.10.2 ramips/mt7621

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.2](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/) / [ramips](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/ramips/)

- OpenWrt version: `24.10.2`
- Target: `ramips`
- Subtarget: `mt7621`
- Package architecture: `mipsel_24kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.2/targets/ramips/mt7621/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/Packages.sig)
- [curl-quic_8.24.0-r1_mipsel_24kc.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/curl-quic_8.24.0-r1_mipsel_24kc.ipk)

Architecture feed: [mipsel_24kc](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc/)

