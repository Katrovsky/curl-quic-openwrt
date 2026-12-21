---
layout: default
title: "OpenWrt 24.10.7 gemini/generic"
---

# OpenWrt 24.10.7 gemini/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.7](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/) / [gemini](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/gemini/)

- OpenWrt version: `24.10.7`
- Target: `gemini`
- Subtarget: `generic`
- Package architecture: `arm_fa526`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.7/targets/gemini/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.7/gemini/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_arm_fa526.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_fa526/curl-quic_8.24.0-r1_arm_fa526.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/gemini/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/gemini/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.7/gemini/generic/Packages.sig)

