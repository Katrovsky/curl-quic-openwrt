---
layout: default
title: "OpenWrt 24.10.6 kirkwood/generic"
---

# OpenWrt 24.10.6 kirkwood/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.6](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/) / [kirkwood](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/kirkwood/)

- OpenWrt version: `24.10.6`
- Target: `kirkwood`
- Subtarget: `generic`
- Package architecture: `arm_xscale`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.6/targets/kirkwood/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_xscale"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_xscale/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_xscale/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_xscale/Packages.sig)
- [curl-quic_8.24.0-r1_arm_xscale.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_xscale/curl-quic_8.24.0-r1_arm_xscale.ipk)

Architecture feed: [arm_xscale](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_xscale/)

