---
layout: default
title: "OpenWrt 24.10.2 bcm53xx/generic"
---

# OpenWrt 24.10.2 bcm53xx/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.2](https://Katrovsky.github.io/curl-quic-openwrt/24.10.2/) / [bcm53xx](https://Katrovsky.github.io/curl-quic-openwrt/24.10.2/bcm53xx/)

- OpenWrt version: `24.10.2`
- Target: `bcm53xx`
- Subtarget: `generic`
- Package architecture: `arm_cortex-a9`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.2/targets/bcm53xx/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9/Packages.sig)
- [curl-quic_8.24.0-r1_arm_cortex-a9.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9/curl-quic_8.24.0-r1_arm_cortex-a9.ipk)

Architecture feed: [arm_cortex-a9](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9/)

