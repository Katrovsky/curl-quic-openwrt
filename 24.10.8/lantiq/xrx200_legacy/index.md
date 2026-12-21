---
layout: default
title: "OpenWrt 24.10.8 lantiq/xrx200_legacy"
---

# OpenWrt 24.10.8 lantiq/xrx200_legacy

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.8](https://Katrovsky.github.io/curl-quic-openwrt/24.10.8/) / [lantiq](https://Katrovsky.github.io/curl-quic-openwrt/24.10.8/lantiq/)

- OpenWrt version: `24.10.8`
- Target: `lantiq`
- Subtarget: `xrx200_legacy`
- Package architecture: `mips_24kc`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.8/targets/lantiq/xrx200_legacy/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/Packages.sig)
- [curl-quic_8.24.0-r1_mips_24kc.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/curl-quic_8.24.0-r1_mips_24kc.ipk)

Architecture feed: [mips_24kc](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/mips_24kc/)

