---
layout: default
title: "24.10 / arm_arm1176jzf-s_vfp"
---

# 24.10 / arm_arm1176jzf-s_vfp

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/)

OpenWrt 24.10 Â· IPK Â· SDK 24.10.0

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp/Packages.sig)
- [curl-quic_8.24.0-r1_arm_arm1176jzf-s_vfp.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_arm1176jzf-s_vfp/curl-quic_8.24.0-r1_arm_arm1176jzf-s_vfp.ipk)

