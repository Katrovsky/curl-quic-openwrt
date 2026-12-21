---
layout: default
title: "OpenWrt 25.12.1 realtek/rtl930x_nand"
---

# OpenWrt 25.12.1 realtek/rtl930x_nand

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [25.12.1](https://katrovsky.github.io/curl-quic-openwrt/25.12.1/) / [realtek](https://katrovsky.github.io/curl-quic-openwrt/25.12.1/realtek/)

- OpenWrt version: `25.12.1`
- Target: `realtek`
- Subtarget: `rtl930x_nand`
- Package architecture: `mips_24kc`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.1/targets/realtek/rtl930x_nand/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mips_24kc/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mips_24kc/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mips_24kc/packages.adb)

Architecture feed: [mips_24kc](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/mips_24kc/)

