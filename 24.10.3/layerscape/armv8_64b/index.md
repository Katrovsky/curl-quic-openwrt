---
layout: default
title: "OpenWrt 24.10.3 layerscape/armv8_64b"
---

# OpenWrt 24.10.3 layerscape/armv8_64b

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.3](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/) / [layerscape](https://katrovsky.github.io/curl-quic-openwrt/24.10.3/layerscape/)

- OpenWrt version: `24.10.3`
- Target: `layerscape`
- Subtarget: `armv8_64b`
- Package architecture: `aarch64_generic`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.3/targets/layerscape/armv8_64b/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_generic"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_generic/Packages.sig)
- [curl-quic_8.24.0-r1_aarch64_generic.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_generic/curl-quic_8.24.0-r1_aarch64_generic.ipk)

Architecture feed: [aarch64_generic](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_generic/)

