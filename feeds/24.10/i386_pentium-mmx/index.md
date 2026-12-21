---
layout: default
title: "24.10 / i386_pentium-mmx"
---

# 24.10 / i386_pentium-mmx

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/)

OpenWrt 24.10 · IPK · SDK 24.10.0

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/i386_pentium-mmx"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/i386_pentium-mmx/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/i386_pentium-mmx/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/i386_pentium-mmx/Packages.sig)
- [curl-quic_8.24.0-r1_i386_pentium-mmx.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/i386_pentium-mmx/curl-quic_8.24.0-r1_i386_pentium-mmx.ipk)

