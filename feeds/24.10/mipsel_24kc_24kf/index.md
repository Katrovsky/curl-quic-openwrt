---
layout: default
title: "24.10 / mipsel_24kc_24kf"
---

# 24.10 / mipsel_24kc_24kf

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/)

OpenWrt 24.10 · IPK · SDK 24.10.0

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf/Packages.sig)
- [curl-quic_8.24.0-r1_mipsel_24kc_24kf.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mipsel_24kc_24kf/curl-quic_8.24.0-r1_mipsel_24kc_24kf.ipk)

