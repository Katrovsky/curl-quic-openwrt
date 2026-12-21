---
layout: default
title: "OpenWrt 24.10.6 zynq/generic"
---

# OpenWrt 24.10.6 zynq/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.6](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/) / [zynq](https://katrovsky.github.io/curl-quic-openwrt/24.10.6/zynq/)

- OpenWrt version: `24.10.6`
- Target: `zynq`
- Subtarget: `generic`
- Package architecture: `arm_cortex-a9_neon`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.6/targets/zynq/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_neon"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_neon/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_neon/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_neon/Packages.sig)
- [curl-quic_8.24.0-r1_arm_cortex-a9_neon.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_neon/curl-quic_8.24.0-r1_arm_cortex-a9_neon.ipk)

Architecture feed: [arm_cortex-a9_neon](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_neon/)

