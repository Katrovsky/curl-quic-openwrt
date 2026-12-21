---
layout: default
title: "OpenWrt 25.12.0 bcm27xx/bcm2711"
---

# OpenWrt 25.12.0 bcm27xx/bcm2711

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.0](https://Katrovsky.github.io/curl-quic-openwrt/25.12.0/) / [bcm27xx](https://Katrovsky.github.io/curl-quic-openwrt/25.12.0/bcm27xx/)

- OpenWrt version: `25.12.0`
- Target: `bcm27xx`
- Subtarget: `bcm2711`
- Package architecture: `aarch64_cortex-a72`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.0/targets/bcm27xx/bcm2711/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a72/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a72/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a72/packages.adb)

Architecture feed: [aarch64_cortex-a72](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/aarch64_cortex-a72/)

