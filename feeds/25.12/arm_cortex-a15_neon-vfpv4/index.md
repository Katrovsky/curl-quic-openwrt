---
layout: default
title: "25.12 / arm_cortex-a15_neon-vfpv4"
---

# 25.12 / arm_cortex-a15_neon-vfpv4

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/)

OpenWrt 25.12 Â· APK Â· SDK 25.12.0

## Configure Feed

```sh
mkdir -p /etc/apk/keys
wget -O /etc/apk/keys/curl-quic.pem "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem"
echo "https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a15_neon-vfpv4/packages.adb" >> /etc/apk/repositories.d/customfeeds.list
```

## Install Packages

```sh
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a15_neon-vfpv4/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_cortex-a15_neon-vfpv4/packages.adb)

