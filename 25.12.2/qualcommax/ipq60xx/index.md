---
layout: default
title: "OpenWrt 25.12.2 qualcommax/ipq60xx"
---

# OpenWrt 25.12.2 qualcommax/ipq60xx

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.2](https://katrovsky.github.io/curl-quic-openwrt/25.12.2/) / [qualcommax](https://katrovsky.github.io/curl-quic-openwrt/25.12.2/qualcommax/)

- OpenWrt version: `25.12.2`
- Target: `qualcommax`
- Subtarget: `ipq60xx`
- Package architecture: `aarch64_cortex-a53`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.2/targets/qualcommax/ipq60xx/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a53/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a53/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a53/packages.adb)

Architecture feed: [aarch64_cortex-a53](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a53/)

