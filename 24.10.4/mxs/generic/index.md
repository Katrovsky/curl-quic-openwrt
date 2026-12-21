---
layout: default
title: "OpenWrt 24.10.4 mxs/generic"
---

# OpenWrt 24.10.4 mxs/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.4](https://Katrovsky.github.io/curl-quic-openwrt/24.10.4/) / [mxs](https://Katrovsky.github.io/curl-quic-openwrt/24.10.4/mxs/)

- OpenWrt version: `24.10.4`
- Target: `mxs`
- Subtarget: `generic`
- Package architecture: `arm_arm926ej-s`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.4/targets/mxs/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm926ej-s"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm926ej-s/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm926ej-s/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm926ej-s/Packages.sig)
- [curl-quic_8.24.0-r1_arm_arm926ej-s.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm926ej-s/curl-quic_8.24.0-r1_arm_arm926ej-s.ipk)

Architecture feed: [arm_arm926ej-s](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm926ej-s/)

