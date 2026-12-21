---
layout: default
title: "OpenWrt 24.10.1 qualcommax/ipq807x"
---

# OpenWrt 24.10.1 qualcommax/ipq807x

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.1](https://Katrovsky.github.io/curl-quic-openwrt/24.10.1/) / [qualcommax](https://Katrovsky.github.io/curl-quic-openwrt/24.10.1/qualcommax/)

- OpenWrt version: `24.10.1`
- Target: `qualcommax`
- Subtarget: `ipq807x`
- Package architecture: `aarch64_cortex-a53`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.1/targets/qualcommax/ipq807x/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/Packages.sig)
- [curl-quic_8.24.0-r1_aarch64_cortex-a53.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/curl-quic_8.24.0-r1_aarch64_cortex-a53.ipk)

Architecture feed: [aarch64_cortex-a53](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/)

