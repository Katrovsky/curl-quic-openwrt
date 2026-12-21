---
layout: default
title: "OpenWrt 24.10.7 qoriq/generic"
---

# OpenWrt 24.10.7 qoriq/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.7](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/) / [qoriq](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/qoriq/)

- OpenWrt version: `24.10.7`
- Target: `qoriq`
- Subtarget: `generic`
- Package architecture: `powerpc64_e5500`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.7/targets/qoriq/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc64_e5500"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc64_e5500/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc64_e5500/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc64_e5500/Packages.sig)
- [curl-quic_8.24.0-r1_powerpc64_e5500.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc64_e5500/curl-quic_8.24.0-r1_powerpc64_e5500.ipk)

Architecture feed: [powerpc64_e5500](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc64_e5500/)

