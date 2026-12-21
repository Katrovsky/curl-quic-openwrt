---
layout: default
title: "OpenWrt 25.12.7 kirkwood/generic"
---

# OpenWrt 25.12.7 kirkwood/generic

Index of [Feed](https://Katrovsky.github.io/curl-quic-openwrt/) / [25.12.7](https://Katrovsky.github.io/curl-quic-openwrt/25.12.7/) / [kirkwood](https://Katrovsky.github.io/curl-quic-openwrt/25.12.7/kirkwood/)

- OpenWrt version: `25.12.7`
- Target: `kirkwood`
- Subtarget: `generic`
- Package architecture: `arm_xscale`
- Package format: `apk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/25.12.7/targets/kirkwood/generic/)

## Configure and install

```sh
mkdir -p /etc/apk/keys /etc/apk/repositories.d
wget -O /etc/apk/keys/curl-quic.pem https://Katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pem
feed="https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_xscale/packages.adb"
grep -qxF "$feed" /etc/apk/repositories.d/customfeeds.list 2>/dev/null ||
  printf '%s\n' "$feed" >> /etc/apk/repositories.d/customfeeds.list
apk update
apk add curl-quic
```

## Feed files

- [curl-quic-8.24.0-r1.apk](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_xscale/curl-quic-8.24.0-r1.apk)
- [packages.adb](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_xscale/packages.adb)

Architecture feed: [arm_xscale](https://Katrovsky.github.io/curl-quic-openwrt/feeds/25.12/arm_xscale/)

