---
layout: default
title: "24.10 / powerpc_464fp"
---

# 24.10 / powerpc_464fp

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/)

OpenWrt 24.10 · IPK · SDK 24.10.0

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp/Packages.sig)
- [curl-quic_8.24.0-r1_powerpc_464fp.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/powerpc_464fp/curl-quic_8.24.0-r1_powerpc_464fp.ipk)

