---
layout: default
title: "24.10 / mipsel_mips32"
---

# 24.10 / mipsel_mips32

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/)

OpenWrt 24.10 · IPK · SDK 24.10.0

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_mips32"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_mips32/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_mips32/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_mips32/Packages.sig)
- [curl-quic_8.24.0-r1_mipsel_mips32.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_mips32/curl-quic_8.24.0-r1_mipsel_mips32.ipk)

