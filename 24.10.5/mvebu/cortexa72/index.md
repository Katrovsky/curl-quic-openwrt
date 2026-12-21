---
layout: default
title: "OpenWrt 24.10.5 mvebu/cortexa72"
---

# OpenWrt 24.10.5 mvebu/cortexa72

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.5](https://Katrovsky.github.io/curl-quic-openwrt/24.10.5/) / [mvebu](https://Katrovsky.github.io/curl-quic-openwrt/24.10.5/mvebu/)

- OpenWrt version: `24.10.5`
- Target: `mvebu`
- Subtarget: `cortexa72`
- Package architecture: `aarch64_cortex-a72`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.5/targets/mvebu/cortexa72/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a72"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a72/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a72/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a72/Packages.sig)
- [curl-quic_8.24.0-r1_aarch64_cortex-a72.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a72/curl-quic_8.24.0-r1_aarch64_cortex-a72.ipk)

Architecture feed: [aarch64_cortex-a72](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/aarch64_cortex-a72/)

