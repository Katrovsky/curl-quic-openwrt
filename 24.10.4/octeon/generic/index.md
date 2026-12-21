---
layout: default
title: "OpenWrt 24.10.4 octeon/generic"
---

# OpenWrt 24.10.4 octeon/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.4](https://Katrovsky.github.io/curl-quic-openwrt/24.10.4/) / [octeon](https://Katrovsky.github.io/curl-quic-openwrt/24.10.4/octeon/)

- OpenWrt version: `24.10.4`
- Target: `octeon`
- Subtarget: `generic`
- Package architecture: `mips64_octeonplus`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.4/targets/octeon/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips64_octeonplus"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips64_octeonplus/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips64_octeonplus/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips64_octeonplus/Packages.sig)
- [curl-quic_8.24.0-r1_mips64_octeonplus.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips64_octeonplus/curl-quic_8.24.0-r1_mips64_octeonplus.ipk)

Architecture feed: [mips64_octeonplus](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips64_octeonplus/)

