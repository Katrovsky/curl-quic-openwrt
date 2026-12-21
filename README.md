# curl-quic for OpenWrt

Signed OpenWrt feeds for curl with HTTP/3. OpenSSL, ngtcp2 and nghttp3 are
statically linked into curl. System TLS libraries remain untouched. The
package depends on musl and the system CA bundle.

## Install

For OpenWrt 24.10 and 25.12, download and review the installer, then run it
as root.

~~~sh
wget -O /tmp/curl-quic-install.sh https://katrovsky.github.io/curl-quic-openwrt/install.sh
sh /tmp/curl-quic-install.sh
~~~

The installer detects the release and package architecture, checks that the
catalog has a feed for the target, imports the public signing key, adds the
feed without duplicating its entry, and installs curl-quic. Use
`sh /tmp/curl-quic-install.sh --dry-run` to preview the selected feed without
network access or changes. Existing APK keys are never overwritten if they
differ from the published key. Keep the official OpenWrt feeds enabled.

Open the [feed site](https://katrovsky.github.io/curl-quic-openwrt/), select your exact
OpenWrt version and platform, then follow the installation commands. The site
lists the package architecture reported by `apk --print-arch` on OpenWrt 25.12.
On 24.10, check `/etc/openwrt_release` for the target and subtarget.

OpenWrt 25.12 uses APK and `packages.adb`. OpenWrt 24.10 uses opkg and
`Packages.gz` with a signed `Packages.sig`. Keep the official feeds enabled for
dependencies. Verify signing-key fingerprints through a trusted channel before
replacing an installed key. Check HTTP/3 support with `curl-quic --version`.

The original `/<arch>/packages.adb` URLs remain available for the two
previously published architectures. New installations should use the
version-specific URLs shown on the site.

## Feed layout

`/feeds/<series>/<architecture>/` stores the shared package and index.
`/<version>/<target>/<subtarget>/` contains installation instructions and
a signed index for that exact platform. The indexes refer to the shared
package files so that the site does not duplicate large binaries.
The older `/<version>/targets/<target>/<subtarget>/` pages remain available.

The catalog is generated as Jekyll Markdown using the Midnight theme.
GitHub Actions builds and checks the rendered site before deploying it.
The theme configuration and assets live in `site/`.

To keep the site within GitHub Pages' size limit, each architecture is built
with the earliest available SDK in its release series. The executable is
checked to depend dynamically only on musl's `libc.so`. Later patch releases
in the same series use that feed. The site lists the SDK version used and
only offers an architecture when its SDK was available by that release.
This relies on musl's stable ABI within the OpenWrt series.

The site publishes public keys under `/keys/`. Its
`feed-manifest.json` records the build fingerprint and coverage. Platform
metadata comes from the official OpenWrt release downloads. Targets without
an available SDK are shown as unavailable.

## Automation

The **Publish complete OpenWrt feed** workflow discovers stable releases in
the 24.10 and 25.12 series, builds all available package architectures, signs
their indexes and generates the site with Jekyll. It runs on
relevant pushes, weekly and on demand. The `gh-pages` branch retains published
versions. Unchanged builds are skipped using a fingerprint. The workflow
checks the site size before publishing.

On a test branch the workflow builds representative architectures of each
series using temporary keys. Use the workflow's `force` input
to rebuild existing feeds. After a successful full feed deployment, the release workflow publishes all
architectures as individual IPK and APK downloads, together with a complete
feed ZIP, public signing keys and SHA-256 checksums. The smaller build workflow
is for testing. New releases use the upstream curl version in the title and
tags such as `v8.24.0-r1`.
Package assets retain names such as
`curl-quic-8.24.0-r1-aarch64_cortex-a53.apk`.

The weekly dependency updater tests upstream changes before merging them.
Repository protection rules can require review or block its merge. Enable
GitHub Pages with the GitHub Actions source and allow Actions to write
repository contents, create pull requests and dispatch workflows.

## Signing

Publishing requires these Actions secrets.

- `APK_PRIVATE_KEY` is a PEM-encoded P-256 private key.
- `USIGN_PRIVATE_KEY` and `USIGN_PUBLIC_KEY` are the matching OpenWrt
  `usign` key files for IPK indexes.

The workflow verifies IPK signatures and checks that APK keys agree across
builds. It refuses to replace an already published key. Keep private-key
backups secure and never commit them. `signing-keys/` is ignored by Git.

## Build locally

On Linux with OpenWrt SDK prerequisites installed, set `OPENWRT_VER`,
`TARGET`, `SUBTARGET`, `ARCH` and `FEED_KEY` to an absolute path to the
appropriate private key. For IPK also set `FEED_PUBLIC_KEY` to its matching
public key. Run `bash scripts/build-feed.sh`. Output is in `publish/<arch>/`.
The helper `bash scripts/build-local.sh` runs an APK test build in Docker
with a temporary key.

## Source feed

For an OpenWrt build tree, add the following to `feeds.conf`.

```text
src-git curlquic https://github.com/Katrovsky/curl-quic-openwrt.git;main
```

```sh
./scripts/feeds update curlquic
./scripts/feeds install curl-quic
```

## License

MIT for project files. Upstream components retain their respective licenses.
