---
layout: default
title: "OpenWrt 24.10.5 gemini/generic"
---

# OpenWrt 24.10.5 gemini/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.5](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/) / [gemini](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/gemini/)

- OpenWrt version: `24.10.5`
- Target: `gemini`
- Subtarget: `generic`
- Package architecture: `arm_fa526`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.5/targets/gemini/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_fa526"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_fa526/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_fa526/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_fa526/Packages.sig)
- [curl-quic_8.24.0-r1_arm_fa526.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_fa526/curl-quic_8.24.0-r1_arm_fa526.ipk)

Architecture feed: [arm_fa526](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_fa526/)

