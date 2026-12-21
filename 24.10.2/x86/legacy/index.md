---
layout: default
title: "OpenWrt 24.10.2 x86/legacy"
---

# OpenWrt 24.10.2 x86/legacy

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.2](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/) / [x86](https://katrovsky.github.io/curl-quic-openwrt/24.10.2/x86/)

- OpenWrt version: `24.10.2`
- Target: `x86`
- Subtarget: `legacy`
- Package architecture: `i386_pentium-mmx`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.2/targets/x86/legacy/)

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

Architecture feed: [i386_pentium-mmx](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/i386_pentium-mmx/)

