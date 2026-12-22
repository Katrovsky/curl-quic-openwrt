# System curl for OpenWrt

This feed builds the normal curl CLI and libcurl.so.4 as separate packages.
It replaces OpenWrt's curl/libcurl packages. Do not mix it with the older
curl-quic feed, which installs /usr/bin/curl itself.

## Profiles

- OpenWrt 25.12 uses system OpenSSL, nghttp2, ngtcp2, nghttp3, libssh2,
  zlib and zstd. The HTTP/3 profile requires the OpenSSL QUIC API and
  libngtcp2_crypto_ossl from the matching OpenWrt packages feed.
- OpenWrt 24.10 uses the same system libraries except ngtcp2 and nghttp3.
  Its OpenSSL 3.0 lacks the QUIC API required by the ngtcp2 OpenSSL backend.
- ECH is disabled because stock OpenSSL lacks curl's ECH API. Brotli is
  disabled because there is no corresponding stock OpenWrt library in the
  selected feeds. IDN, PSL and Kerberos are omitted to avoid extra libraries.
- HTTP(S), HTTP/2, FTP(S), SFTP, WebSockets, DoH, HTTP and SOCKS proxies,
  HSTS, Alt-Svc, TLS 1.2/1.3, cookies and common HTTP authentication remain
  enabled. WebSockets and DoH depend on upstream curl build support.

## Reproduce

Use a non-root Linux user with Bash, Python 3, curl, zstd, tar, Git, Make,
GCC, CMake, pkg-config, binutils and the OpenWrt SDK prerequisites installed.
The script downloads the official SDK, verifies its pinned SHA-256, checks out
the pinned OpenWrt packages feed and compiles with the SDK toolchain.

~~~sh
bash scripts/system-curl/build.sh 25.12.7 mediatek filogic
bash scripts/system-curl/build.sh 24.10.8 x86 64
~~~

Supported targets and SDK hashes are listed in
scripts/system-curl/sdk-lock.json. Set OUTPUT_DIR to select an output directory,
JOBS to control parallelism, or KEEP_SDK=1 to retain the temporary SDK.
The output contains the two packages, SDK configuration, ELF report and
checksums. Run the GitHub Actions workflow on the system-curl-build branch
to reproduce the same matrix.

## Installation

These packages have the same names and SONAME as the distribution packages.
Back up the router configuration and retain access to its package manager.
Install both packages together using opkg install on 24.10 or apk add
--allow-untrusted for locally built, unsigned APK files on 25.12. The official
feeds must remain enabled for dependencies. Use signed packages from a trusted
feed for production. The workflow does not publish or sign a feed.

Check curl --version after installation. Removing libcurl can also remove
applications that depend on it. Restoring the distribution packages requires
compatible versions from the official feeds.
