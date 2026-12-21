---
layout: default
title: "OpenWrt 24.10.4 realtek/rtl838x"
---

# OpenWrt 24.10.4 realtek/rtl838x

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.4](https://Katrovsky.github.io/curl-quic-openwrt/24.10.4/) / [realtek](https://Katrovsky.github.io/curl-quic-openwrt/24.10.4/realtek/)

- OpenWrt version: `24.10.4`
- Target: `realtek`
- Subtarget: `rtl838x`
- Package architecture: `mips_4kec`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.4/targets/realtek/rtl838x/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_4kec"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_4kec/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_4kec/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_4kec/Packages.sig)
- [curl-quic_8.24.0-r1_mips_4kec.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_4kec/curl-quic_8.24.0-r1_mips_4kec.ipk)

Architecture feed: [mips_4kec](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_4kec/)

