# SPDX-License-Identifier: GPL-2.0-only
include $(TOPDIR)/rules.mk

PKG_NAME:=curl
PKG_VERSION:=8.24.0
PKG_RELEASE:=1001
PKG_SOURCE:=$(PKG_NAME)-$(PKG_VERSION).tar.xz
PKG_SOURCE_URL:=https://github.com/curl/curl/releases/download/curl-$(subst .,_,$(PKG_VERSION))/ \
	https://curl.se/download/
PKG_HASH:=fc2186817a3966cc99567da5d7284bcd5ed0538d654a634f666ebeeeebe4b174

PKG_LICENSE:=MIT
PKG_LICENSE_FILES:=COPYING
PKG_CPE_ID:=cpe:/a:haxx:libcurl
PKG_ABI_VERSION:=4
PKG_INSTALL:=1
PKG_BUILD_PARALLEL:=1
PKG_CONFIG_DEPENDS:=CONFIG_SYSTEM_CURL_HTTP3

include $(INCLUDE_DIR)/package.mk

define Package/curl
  SECTION:=net
  CATEGORY:=Network
  SUBMENU:=File Transfer
  TITLE:=Client-side URL transfer utility
  URL:=https://curl.se/
  DEPENDS:=+libcurl
endef

define Package/libcurl
  SECTION:=libs
  CATEGORY:=Libraries
  TITLE:=Client-side URL transfer library
  URL:=https://curl.se/
  ABI_VERSION:=$(PKG_ABI_VERSION)
  DEPENDS:=+libopenssl +libnghttp2 +libssh2 +zlib +libzstd +ca-bundle
  DEPENDS += +SYSTEM_CURL_HTTP3:libnghttp3 +SYSTEM_CURL_HTTP3:libngtcp2
endef

define Package/libcurl/config
	config SYSTEM_CURL_HTTP3
		bool "Enable HTTP/3 using system ngtcp2"
		default n
		help
		  Requires an OpenSSL and ngtcp2 build with the OpenSSL QUIC API.
endef

TARGET_CFLAGS += $(FPIC) -ffunction-sections -fdata-sections
TARGET_LDFLAGS += -Wl,--gc-sections

CONFIGURE_ARGS += \
	--enable-shared --disable-static \
	--with-openssl="$(STAGING_DIR)/usr" \
	--with-nghttp2="$(STAGING_DIR)/usr" \
	--with-libssh2="$(STAGING_DIR)/usr" \
	--with-zlib="$(STAGING_DIR)/usr" \
	--with-zstd="$(STAGING_DIR)/usr" \
	--with-ca-bundle=/etc/ssl/certs/ca-certificates.crt \
	--without-ca-path --without-libpsl --without-brotli \
	--without-libidn2 --without-librtmp --without-gnutls \
	--without-mbedtls --without-wolfssl \
	--disable-ares --enable-threaded-resolver \
	--enable-ipv6 --enable-websockets --enable-hsts --enable-alt-svc \
	--enable-cookies --enable-proxy --enable-http-auth --enable-crypto-auth \
	--disable-ech --disable-manual --disable-docs --disable-debug \
	--disable-telnet --disable-gopher --disable-dict --disable-tftp \
	--disable-rtsp --disable-ldap --disable-ldaps --disable-smb \
	$(if $(CONFIG_SYSTEM_CURL_HTTP3),--with-ngtcp2="$(STAGING_DIR)/usr" --with-nghttp3="$(STAGING_DIR)/usr",--without-ngtcp2 --without-nghttp3)

define Build/InstallDev
	$(INSTALL_DIR) $(1)/usr/bin $(1)/usr/include $(1)/usr/lib/pkgconfig
	$(INSTALL_BIN) $(PKG_INSTALL_DIR)/usr/bin/curl-config $(1)/usr/bin/
	$(CP) $(PKG_INSTALL_DIR)/usr/include/curl $(1)/usr/include/
	$(CP) $(PKG_INSTALL_DIR)/usr/lib/libcurl.so* $(1)/usr/lib/
	$(CP) $(PKG_INSTALL_DIR)/usr/lib/pkgconfig/libcurl.pc $(1)/usr/lib/pkgconfig/
	$(SED) 's,^\(prefix\|exec_prefix\)=.*,\1=$(STAGING_DIR)/usr,g' $(1)/usr/bin/curl-config
endef

define Package/libcurl/install
	$(INSTALL_DIR) $(1)/usr/lib
	$(CP) $(PKG_INSTALL_DIR)/usr/lib/libcurl.so.4* $(1)/usr/lib/
endef

define Package/curl/install
	$(INSTALL_DIR) $(1)/usr/bin
	$(INSTALL_BIN) $(PKG_INSTALL_DIR)/usr/bin/curl $(1)/usr/bin/
endef

$(eval $(call BuildPackage,libcurl))
$(eval $(call BuildPackage,curl))
