---
layout: default
title: "OpenWrt 24.10.4 lantiq/xrx200_legacy"
---

# OpenWrt 24.10.4 lantiq/xrx200_legacy

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.4](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/) / [lantiq](https://katrovsky.github.io/curl-quic-openwrt/24.10.4/lantiq/)

- OpenWrt version: `24.10.4`
- Target: `lantiq`
- Subtarget: `xrx200_legacy`
- Package architecture: `mips_24kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.4/targets/lantiq/xrx200_legacy/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/Packages.sig)
- [curl-quic_8.24.0-r1_mips_24kc.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/curl-quic_8.24.0-r1_mips_24kc.ipk)

Architecture feed: [mips_24kc](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/)

