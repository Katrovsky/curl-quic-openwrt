---
layout: default
title: "OpenWrt 24.10.0 ipq806x/generic"
---

# OpenWrt 24.10.0 ipq806x/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.0](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/) / [ipq806x](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/ipq806x/)

- OpenWrt version: `24.10.0`
- Target: `ipq806x`
- Subtarget: `generic`
- Package architecture: `arm_cortex-a15_neon-vfpv4`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.0/targets/ipq806x/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a15_neon-vfpv4"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a15_neon-vfpv4/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a15_neon-vfpv4/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a15_neon-vfpv4/Packages.sig)
- [curl-quic_8.24.0-r1_arm_cortex-a15_neon-vfpv4.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a15_neon-vfpv4/curl-quic_8.24.0-r1_arm_cortex-a15_neon-vfpv4.ipk)

Architecture feed: [arm_cortex-a15_neon-vfpv4](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a15_neon-vfpv4/)

