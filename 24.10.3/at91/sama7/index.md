---
layout: default
title: "OpenWrt 24.10.3 at91/sama7"
---

# OpenWrt 24.10.3 at91/sama7

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.3](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/) / [at91](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/at91/)

- OpenWrt version: `24.10.3`
- Target: `at91`
- Subtarget: `sama7`
- Package architecture: `arm_cortex-a7_vfpv4`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.3/targets/at91/sama7/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.3/at91/sama7" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_arm_cortex-a7_vfpv4.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a7_vfpv4/curl-quic_8.24.0-r1_arm_cortex-a7_vfpv4.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/at91/sama7/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/at91/sama7/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/at91/sama7/Packages.sig)

