---
layout: default
title: "OpenWrt 24.10.5 loongarch64/generic"
---

# OpenWrt 24.10.5 loongarch64/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.5](https://Katrovsky.github.io/curl-quic-openwrt/24.10.5/) / [loongarch64](https://Katrovsky.github.io/curl-quic-openwrt/24.10.5/loongarch64/)

- OpenWrt version: `24.10.5`
- Target: `loongarch64`
- Subtarget: `generic`
- Package architecture: `loongarch64_generic`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.5/targets/loongarch64/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/loongarch64_generic"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/loongarch64_generic/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/loongarch64_generic/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/loongarch64_generic/Packages.sig)
- [curl-quic_8.24.0-r1_loongarch64_generic.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/loongarch64_generic/curl-quic_8.24.0-r1_loongarch64_generic.ipk)

Architecture feed: [loongarch64_generic](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/loongarch64_generic/)

