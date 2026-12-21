#!/usr/bin/env bash
#
# Build script for curl-quic:
# Builds OpenSSL, nghttp3 and ngtcp2 as static libraries for curl.
#
set -euo pipefail

echo "=================================================="
echo "== Building curl-quic with HTTP/3 (QUIC) support =="
echo "=================================================="

WORK_DIR="${BUILD_DIR:-$(pwd)}"
DEPS_DIR="${WORK_DIR}/deps-install"
SRC_DEPS="${WORK_DIR}/deps-src"
DESTDIR="${DESTDIR:-}"
PREFIX="${PREFIX:-/usr}"

mkdir -p "${DEPS_DIR}" "${SRC_DEPS}"

# Parallel jobs
NPROC=$(nproc 2>/dev/null || echo 2)

echo "Toolchain settings:"
echo "  CC:      ${CC:-gcc}"
echo "  CXX:     ${CXX:-g++}"
echo "  AR:      ${AR:-ar}"
echo "  RANLIB:  ${RANLIB:-ranlib}"
echo "  STRIP:   ${STRIP:-strip}"
echo "  HOST:    ${HOST:-}"
echo "  PREFIX:  ${PREFIX}"
echo "  DESTDIR: ${DESTDIR}"
echo "  JOBS:    ${NPROC}"

# Ensure toolchain directories are in PATH
if [[ "${CC}" == *"/"* ]]; then
    export PATH="$(dirname "${CC}"):${PATH}"
fi

export AR="${AR:-ar}"
export RANLIB="${RANLIB:-ranlib}"

# Some 32-bit OpenWrt toolchains need libatomic for OpenSSL's 64-bit atomics.
ATOMIC_LIBS=""
atomic_archive=""
if ! printf 'unsigned long long x; int main(void) { return __atomic_load_n(&x, 5); }\n' |
    $CC $CFLAGS -x c - -o "${WORK_DIR}/atomic-probe" >/dev/null 2>&1; then
    atomic_archive="$($CC $CFLAGS -print-file-name=libatomic.a)"
    if [[ ! -f "$atomic_archive" ]]; then
        echo "The target toolchain needs a static libatomic.a" >&2
        exit 1
    fi
    # libtool may rewrite -latomic to the shared library even with -Bstatic.
    ATOMIC_LIBS="$atomic_archive"
fi

# 1. Build OpenSSL with the QUIC API used by ngtcp2.
OPENSSL_DIR="${SRC_DEPS}/openssl"
OPENSSL_OPTS=()
case "${HOST}" in
    aarch64*) OPENSSL_TARGET=linux-aarch64 ;;
    x86_64*) OPENSSL_TARGET=linux-x86_64 ;;
    armeb*) OPENSSL_TARGET=linux-generic32; OPENSSL_OPTS=(no-asm) ;;
    arm*) OPENSSL_TARGET=linux-armv4 ;;
    *) OPENSSL_TARGET=linux-generic32; OPENSSL_OPTS=(no-asm) ;;
esac
if [ ! -f "${DEPS_DIR}/openssl/lib/libssl.a" ] && [ ! -f "${DEPS_DIR}/openssl/lib64/libssl.a" ]; then
    echo "--> [1/4] Building OpenSSL..."
    mkdir -p "${OPENSSL_DIR}"
    tar -xf "${DL_DIR}/openssl-${OPENSSL_VERSION}.tar.gz" --strip-components=1 -C "${OPENSSL_DIR}"

    pushd "${OPENSSL_DIR}" > /dev/null
    LDLIBS="$ATOMIC_LIBS" ./Configure "${OPENSSL_TARGET}" \
        --prefix="${DEPS_DIR}/openssl" \
        --openssldir=/etc/ssl \
        --libdir=lib \
        "${OPENSSL_OPTS[@]}" \
        no-shared \
        no-tests \
        no-module
    make -j"${NPROC}"
    DESTDIR="" make install_sw
    popd > /dev/null
    echo "--> OpenSSL installed to ${DEPS_DIR}/openssl"
else
    echo "--> [1/4] OpenSSL already built, skipping."
fi

OPENSSL_LIBDIR="${DEPS_DIR}/openssl/lib"

# 2. Build nghttp3
NGHTTP3_DIR="${SRC_DEPS}/nghttp3"
if [ ! -f "${DEPS_DIR}/nghttp3/lib/libnghttp3.a" ] && [ ! -f "${DEPS_DIR}/nghttp3/lib64/libnghttp3.a" ]; then
    echo "--> [2/4] Building nghttp3..."
    mkdir -p "${NGHTTP3_DIR}"
    tar -xf "${DL_DIR}/nghttp3-${NGHTTP3_VERSION}.tar.xz" --strip-components=1 -C "${NGHTTP3_DIR}"

    mkdir -p "${NGHTTP3_DIR}/build"
    pushd "${NGHTTP3_DIR}/build" > /dev/null
    cmake .. \
        -DCMAKE_INSTALL_PREFIX="${DEPS_DIR}/nghttp3" \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DCMAKE_C_COMPILER="${CC}" \
        -DCMAKE_AR="$(which "${AR}" || echo "${AR}")" \
        -DCMAKE_RANLIB="$(which "${RANLIB}" || echo "${RANLIB}")" \
        -DCMAKE_SYSTEM_NAME=Linux \
        -DCMAKE_SYSTEM_PROCESSOR="${HOST%%-*}" \
        -DENABLE_LIB_ONLY=ON \
        -DENABLE_STATIC_LIB=ON \
        -DENABLE_SHARED_LIB=OFF \
        -DCMAKE_BUILD_TYPE=Release
    cmake --build . -j"${NPROC}"
    DESTDIR="" cmake --install .
    popd > /dev/null
    echo "--> nghttp3 installed to ${DEPS_DIR}/nghttp3"
else
    echo "--> [2/4] nghttp3 already built, skipping."
fi

if [ -d "${DEPS_DIR}/nghttp3/lib64" ]; then
    NGHTTP3_LIBDIR="${DEPS_DIR}/nghttp3/lib64"
else
    NGHTTP3_LIBDIR="${DEPS_DIR}/nghttp3/lib"
fi

# 3. Build ngtcp2
NGTCP2_DIR="${SRC_DEPS}/ngtcp2"
if [ ! -f "${DEPS_DIR}/ngtcp2/lib/libngtcp2.a" ] && [ ! -f "${DEPS_DIR}/ngtcp2/lib64/libngtcp2.a" ]; then
    echo "--> [3/4] Building ngtcp2..."
    mkdir -p "${NGTCP2_DIR}"
    tar -xf "${DL_DIR}/ngtcp2-${NGTCP2_VERSION}.tar.xz" --strip-components=1 -C "${NGTCP2_DIR}"

    # FindOpenSSL does not include libatomic in its static-library checks.
    # Supply the archive after OpenSSL so the linker can resolve its symbols.
    if [[ -n "$atomic_archive" ]]; then
        sed -i '/set(CMAKE_REQUIRED_LIBRARIES  "${OPENSSL_LIBRARIES}")/a\    list(APPEND CMAKE_REQUIRED_LIBRARIES "${OPENWRT_ATOMIC_LIBRARY}")' "${NGTCP2_DIR}/CMakeLists.txt"
    fi

    mkdir -p "${NGTCP2_DIR}/build"
    pushd "${NGTCP2_DIR}/build" > /dev/null
    PKG_CONFIG_PATH="${OPENSSL_LIBDIR}/pkgconfig:${NGHTTP3_LIBDIR}/pkgconfig" \
    cmake .. \
        -DCMAKE_INSTALL_PREFIX="${DEPS_DIR}/ngtcp2" \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DCMAKE_C_COMPILER="${CC}" \
        -DCMAKE_AR="$(which "${AR}" || echo "${AR}")" \
        -DCMAKE_RANLIB="$(which "${RANLIB}" || echo "${RANLIB}")" \
        -DCMAKE_SYSTEM_NAME=Linux \
        -DCMAKE_SYSTEM_PROCESSOR="${HOST%%-*}" \
        -DENABLE_LIB_ONLY=ON \
        -DENABLE_STATIC_LIB=ON \
        -DENABLE_SHARED_LIB=OFF \
        -DENABLE_OPENSSL=ON \
        -DOPENSSL_ROOT_DIR="${DEPS_DIR}/openssl" \
        -DOPENSSL_INCLUDE_DIR="${DEPS_DIR}/openssl/include" \
        -DOPENSSL_CRYPTO_LIBRARY="${OPENSSL_LIBDIR}/libcrypto.a" \
        -DOPENSSL_SSL_LIBRARY="${OPENSSL_LIBDIR}/libssl.a" \
        -DOPENWRT_ATOMIC_LIBRARY="$atomic_archive" \
        -DCMAKE_BUILD_TYPE=Release || {
            for log in CMakeFiles/CMakeConfigureLog.yaml CMakeFiles/CMakeError.log; do
                if [[ -f "$log" ]]; then tail -n 180 "$log"; fi
            done
            exit 1
        }
    cmake --build . -j"${NPROC}"
    DESTDIR="" cmake --install .
    popd > /dev/null
    echo "--> ngtcp2 installed to ${DEPS_DIR}/ngtcp2"
else
    echo "--> [3/4] ngtcp2 already built, skipping."
fi

if [ -d "${DEPS_DIR}/ngtcp2/lib64" ]; then
    NGTCP2_LIBDIR="${DEPS_DIR}/ngtcp2/lib64"
else
    NGTCP2_LIBDIR="${DEPS_DIR}/ngtcp2/lib"
fi

# Consolidate all .pc files in one location so pkg-config finds them all
COMBINED_PKGCONFIG="${DEPS_DIR}/pkgconfig"
mkdir -p "${COMBINED_PKGCONFIG}"
find "${DEPS_DIR}" -name "*.pc" -exec cp -v {} "${COMBINED_PKGCONFIG}/" \;

# 4. Build curl
echo "--> [4/4] Building curl with HTTP/3..."
CURL_SRC="${WORK_DIR}/curl"
mkdir -p "${CURL_SRC}"

CURL_TARBALL="${DL_DIR}/curl-${CURL_VERSION}.tar.xz"
tar -xf "${CURL_TARBALL}" --strip-components=1 -C "${CURL_SRC}"

pushd "${CURL_SRC}" > /dev/null

export PKG_CONFIG_SYSROOT_DIR=""
export PKG_CONFIG_PATH="${COMBINED_PKGCONFIG}:${OPENSSL_LIBDIR}/pkgconfig:${NGHTTP3_LIBDIR}/pkgconfig:${NGTCP2_LIBDIR}/pkgconfig"
export PKG_CONFIG_LIBDIR="${PKG_CONFIG_PATH}"

echo "Available pkg-config files in ${COMBINED_PKGCONFIG}:"
ls -la "${COMBINED_PKGCONFIG}"

./configure \
    --host="${HOST}" \
    --prefix="${PREFIX}" \
    --disable-shared \
    --enable-static \
    --with-openssl="${DEPS_DIR}/openssl" \
    --with-ngtcp2="${DEPS_DIR}/ngtcp2" \
    --with-nghttp3="${DEPS_DIR}/nghttp3" \
    --with-ca-bundle=/etc/ssl/certs/ca-certificates.crt \
    --enable-http \
    --enable-ipv6 \
    --enable-pthreads \
    --enable-websockets \
    --without-zlib \
    --disable-ldap \
    --disable-ldaps \
    --disable-rtsp \
    --disable-dict \
    --disable-telnet \
    --disable-tftp \
    --disable-pop3 \
    --disable-imap \
    --disable-smb \
    --disable-smtp \
    --disable-gopher \
    --disable-manual \
    --without-brotli \
    --without-zstd \
    --without-libidn2 \
    --without-libpsl \
    --without-librtmp \
    --without-libssh2 \
    --without-libssh \
    CC="${CC}" \
    CFLAGS="${CFLAGS} -O2 -I${DEPS_DIR}/openssl/include -I${DEPS_DIR}/nghttp3/include -I${DEPS_DIR}/ngtcp2/include" \
    LDFLAGS="-L${OPENSSL_LIBDIR} -L${NGHTTP3_LIBDIR} -L${NGTCP2_LIBDIR} ${LDFLAGS} -static-libgcc" \
    LIBS="-lssl -lcrypto -lpthread -ldl $ATOMIC_LIBS" \
    OPENSSL_CFLAGS="-I${DEPS_DIR}/openssl/include" \
    OPENSSL_LIBS="-L${OPENSSL_LIBDIR} -lssl -lcrypto -ldl -lpthread $ATOMIC_LIBS"

make -j"${NPROC}"
make install DESTDIR="${DESTDIR}"
popd > /dev/null

if ! grep -q '^#define USE_NGTCP2 1' "${CURL_SRC}/lib/curl_config.h"; then
    echo "curl was built without ngtcp2" >&2
    exit 1
fi

mapfile -t needed < <("${READELF}" -d "${DESTDIR}${PREFIX}/bin/curl" |
    sed -n 's/.*Shared library: \[\(.*\)\].*/\1/p')
if (( ${#needed[@]} != 1 )) || [[ "${needed[0]}" != libc.so ]]; then
    echo "Expected only libc.so as a dynamic dependency, found: ${needed[*]}" >&2
    exit 1
fi

# Strip final executable
if [ -n "${STRIP:-}" ] && [ -f "${DESTDIR}${PREFIX}/bin/curl" ]; then
    echo "--> Stripping curl binary..."
    "${STRIP}" "${DESTDIR}${PREFIX}/bin/curl"
fi

echo "=================================================="
echo "== Build finished successfully!                =="
echo "=================================================="
ls -lh "${DESTDIR}${PREFIX}/bin/curl"
