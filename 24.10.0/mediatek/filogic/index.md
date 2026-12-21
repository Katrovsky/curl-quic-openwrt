---
layout: default
title: "OpenWrt 24.10.0 mediatek/filogic"
---

# OpenWrt 24.10.0 mediatek/filogic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.0](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/) / [mediatek](https://katrovsky.github.io/curl-quic-openwrt/24.10.0/mediatek/)

- OpenWrt version: `24.10.0`
- Target: `mediatek`
- Subtarget: `filogic`
- Package architecture: `aarch64_cortex-a53`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.0/targets/mediatek/filogic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/Packages.sig)
- [curl-quic_8.24.0-r1_aarch64_cortex-a53.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/curl-quic_8.24.0-r1_aarch64_cortex-a53.ipk)

Architecture feed: [aarch64_cortex-a53](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a53/)

