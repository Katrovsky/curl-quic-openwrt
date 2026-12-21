include $(TOPDIR)/rules.mk

PKG_NAME:=curl-quic
PKG_VERSION:=8.24.0
PKG_RELEASE:=1

PKG_SOURCE:=curl-$(PKG_VERSION).tar.xz
PKG_SOURCE_URL:=https://github.com/curl/curl/releases/download/curl-$(subst .,_,$(PKG_VERSION))/
PKG_HASH:=fc2186817a3966cc99567da5d7284bcd5ed0538d654a634f666ebeeeebe4b174

NGHTTP3_VERSION:=1.20.0
NGHTTP3_HASH:=f1a1e398cf4351e9f9949165cb8e5051888762e1c69dc0b0d47deb348d1d7864
NGTCP2_VERSION:=1.27.0
NGTCP2_HASH:=47a45831928b84f6829834326820b25ecc5728a4971dd1b0cbd7dd4aed99c4d7
OPENSSL_VERSION:=3.5.10
OPENSSL_HASH:=809c73022dfbda5dc7c6c6908cb838d59cbbace61c02f4e6b5cbf0b3c456ca03

PKG_LICENSE:=MIT
PKG_LICENSE_FILES:=COPYING
PKG_MAINTAINER:=OpenWrt Community

PKG_BUILD_DIR:=$(BUILD_DIR)/$(PKG_NAME)-$(PKG_VERSION)

include $(INCLUDE_DIR)/package.mk

# Auxiliary sources for QUIC stack
define Download/nghttp3
  FILE:=nghttp3-$(NGHTTP3_VERSION).tar.xz
  URL:=https://github.com/ngtcp2/nghttp3/releases/download/v$(NGHTTP3_VERSION)/
  HASH:=$(NGHTTP3_HASH)
endef
$(eval $(call Download,nghttp3))

define Download/ngtcp2
  FILE:=ngtcp2-$(NGTCP2_VERSION).tar.xz
  URL:=https://github.com/ngtcp2/ngtcp2/releases/download/v$(NGTCP2_VERSION)/
  HASH:=$(NGTCP2_HASH)
endef
$(eval $(call Download,ngtcp2))

define Download/openssl
  FILE:=openssl-$(OPENSSL_VERSION).tar.gz
  URL:=https://github.com/openssl/openssl/releases/download/openssl-$(OPENSSL_VERSION)/
  HASH:=$(OPENSSL_HASH)
endef
$(eval $(call Download,openssl))

define Package/curl-quic
  SECTION:=net
  CATEGORY:=Network
  SUBMENU:=File Transfer
  TITLE:=cURL with HTTP/3 (QUIC) support
  URL:=https://curl.se/
  DEPENDS:=+ca-bundle
  PROVIDES:=curl
endef

define Package/curl-quic/description
  cURL command line tool compiled with full HTTP/3 (QUIC) support
  using statically linked ngtcp2, nghttp3 and OpenSSL.
  Does not require the system TLS libraries.
endef

define Build/Prepare
	mkdir -p $(PKG_BUILD_DIR)
	$(CP) ./build-bundle.sh $(PKG_BUILD_DIR)/
	chmod +x $(PKG_BUILD_DIR)/build-bundle.sh
endef

define Build/Compile
	DESTDIR="$(PKG_INSTALL_DIR)" \
	PREFIX="/usr" \
	BUILD_DIR="$(PKG_BUILD_DIR)" \
	DL_DIR="$(DL_DIR)" \
	STAGING_DIR="$(STAGING_DIR)" \
	CC="$(TARGET_CC)" \
	CXX="$(TARGET_CXX)" \
	AR="$(TARGET_AR)" \
	RANLIB="$(TARGET_RANLIB)" \
	STRIP="$(TARGET_CROSS)strip" \
	CFLAGS="$(TARGET_CFLAGS)" \
	LDFLAGS="$(TARGET_LDFLAGS)" \
	HOST="$(GNU_TARGET_NAME)" \
	CURL_VERSION="$(PKG_VERSION)" \
	NGHTTP3_VERSION="$(NGHTTP3_VERSION)" \
	NGTCP2_VERSION="$(NGTCP2_VERSION)" \
	OPENSSL_VERSION="$(OPENSSL_VERSION)" \
	READELF="$(TARGET_CROSS)readelf" \
	bash $(PKG_BUILD_DIR)/build-bundle.sh
endef

define Package/curl-quic/install
	$(INSTALL_DIR) $(1)/usr/bin
	$(INSTALL_BIN) $(PKG_INSTALL_DIR)/usr/bin/curl $(1)/usr/bin/curl-quic
	$(LN) curl-quic $(1)/usr/bin/curl
endef

$(eval $(call BuildPackage,curl-quic))
