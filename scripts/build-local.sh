#!/usr/bin/env bash
# Run the same feed build in an Ubuntu container with an ephemeral test key.
set -euo pipefail

command -v docker >/dev/null || { echo "Docker is required" >&2; exit 1; }
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
uid="$(id -u)"
gid="$(id -g)"
if (( uid == 0 )); then
    echo "Run this helper as a non-root user." >&2
    exit 1
fi

docker run --rm -v "$ROOT:/workspace" -w /workspace \
    -e HOST_UID="$uid" -e HOST_GID="$gid" \
    -e OPENWRT_VER="${OPENWRT_VER:-25.12.7}" \
    -e TARGET="${TARGET:-mediatek}" -e SUBTARGET="${SUBTARGET:-filogic}" \
    -e ARCH="${ARCH:-aarch64_cortex-a53}" ubuntu:24.04 bash -c '
      set -e
      apt-get update -qq
      apt-get install -y --no-install-recommends build-essential cmake pkg-config \
        gawk flex bison gettext gcc-multilib g++-multilib libelf-dev libncurses-dev \
        zstd rsync unzip file wget perl python3 curl openssl util-linux
      mkdir -p /tmp/build-home
      chown "$HOST_UID:$HOST_GID" /tmp/build-home
      exec setpriv --reuid "$HOST_UID" --regid "$HOST_GID" --clear-groups \
        env HOME=/tmp/build-home FEED_KEY=/tmp/build-home/feed.pem bash -c '\''
          umask 077
          openssl ecparam -name prime256v1 -genkey -noout -out "$FEED_KEY"
          bash scripts/build-feed.sh
        '\''
    '
