---
layout: default
title: "OpenWrt 24.10.5 starfive/generic"
---

# OpenWrt 24.10.5 starfive/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [24.10.5](https://Katrovsky.github.io/curl-quic-openwrt/24.10.5/) / [starfive](https://Katrovsky.github.io/curl-quic-openwrt/24.10.5/starfive/)

- OpenWrt version: `24.10.5`
- Target: `starfive`
- Subtarget: `generic`
- Package architecture: `riscv64_riscv64`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.5/targets/starfive/generic/)

## Configure and install

```sh
wget -O /tmp/curl-quic.pub https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub
opkg-key add /tmp/curl-quic.pub
feed="src/gz curl_quic https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64"
grep -qxF "$feed" /etc/opkg/customfeeds.conf 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/opkg/customfeeds.conf
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/Packages)
- [Packages.gz](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/Packages.gz)
- [Packages.sig](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/Packages.sig)
- [curl-quic_8.24.0-r1_riscv64_riscv64.ipk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/curl-quic_8.24.0-r1_riscv64_riscv64.ipk)

Architecture feed: [riscv64_riscv64](https://Katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/)

