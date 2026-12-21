---
layout: default
title: "OpenWrt 24.10.8 tegra/generic"
---

# OpenWrt 24.10.8 tegra/generic

Index of [Feed](https://katrovsky.github.io/curl-quic-openwrt/) / [24.10.8](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/) / [tegra](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/tegra/)

- OpenWrt version: `24.10.8`
- Target: `tegra`
- Subtarget: `generic`
- Package architecture: `arm_cortex-a9_vfpv3-d16`
- Package format: `ipk`

## Upstream OpenWrt target

[Official downloads](https://downloads.openwrt.org/releases/24.10.8/targets/tegra/generic/)

## Configure Feed

```sh
wget -O /tmp/curl-quic.pub "https://katrovsky.github.io/curl-quic-openwrt/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic https://katrovsky.github.io/curl-quic-openwrt/24.10.8/tegra/generic" >> /etc/opkg/customfeeds.conf
```

## Install Packages

```sh
opkg update
opkg install curl-quic
```

## Feed files

- [curl-quic_8.24.0-r1_arm_cortex-a9_vfpv3-d16.ipk](https://katrovsky.github.io/curl-quic-openwrt/feeds/24.10/arm_cortex-a9_vfpv3-d16/curl-quic_8.24.0-r1_arm_cortex-a9_vfpv3-d16.ipk)
- [Packages](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/tegra/generic/Packages)
- [Packages.gz](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/tegra/generic/Packages.gz)
- [Packages.sig](https://katrovsky.github.io/curl-quic-openwrt/24.10.8/tegra/generic/Packages.sig)

