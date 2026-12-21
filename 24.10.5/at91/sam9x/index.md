---
layout: default
title: "OpenWrt 24.10.5 at91/sam9x"
---

# OpenWrt 24.10.5 at91/sam9x

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.5](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/) / [at91](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/at91/)

- OpenWrt version: `24.10.5`
- Target: `at91`
- Subtarget: `sam9x`
- Package architecture: `arm_arm926ej-s`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.5/targets/at91/sam9x/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.5/at91/sam9x" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_arm_arm926ej-s.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm926ej-s/curl-quic_8.24.0-r1_arm_arm926ej-s.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/at91/sam9x/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/at91/sam9x/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.5/at91/sam9x/Packages.sig)

