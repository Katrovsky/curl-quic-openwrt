---
layout: default
title: "24.10 / riscv64_riscv64"
---

# 24.10 / riscv64_riscv64

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/)

OpenWrt 24.10 Â· IPK Â· SDK 24.10.0

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [Packages](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/Packages.sig)
- [curl-quic_8.24.0-r1_riscv64_riscv64.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/riscv64_riscv64/curl-quic_8.24.0-r1_riscv64_riscv64.ipk)

