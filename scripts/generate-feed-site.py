#!/usr/bin/env python3
"""Publish one signed feed per series/architecture and pages for each release."""

import json
import os
from pathlib import Path
import re
import shutil
from urllib.parse import urlsplit

site = Path(os.environ["SITE_DIR"]).resolve()
incoming = Path(os.environ.get("INCOMING_DIR", "incoming")).resolve()
series_to_build = json.loads(os.environ["BUILT_SERIES"])
fingerprint = os.environ["BUILD_FINGERPRINT"]
base = os.environ["SITE_BASE_URL"].rstrip("/")
repo = os.environ["REPOSITORY_URL"]
manifest_file = site / "feed-manifest.json"
manifest = json.loads(manifest_file.read_text()) if manifest_file.exists() else {"series": {}}
valid_name = re.compile(r"[a-z0-9][a-z0-9_.-]*")
valid_series = re.compile(r"(24\.10|25\.12)")
valid_version = re.compile(r"(24\.10|25\.12)\.\d+")


def version_key(version):
    return tuple(map(int, version.split(".")))


def link(path, label):
    return f"[{label}]({base}/{path})"


def feed_files(series, arch):
    directory = site / "feeds" / series / arch
    files = sorted(p.name for p in directory.iterdir()
                   if p.is_file() and p.name not in ("index.html", "index.md"))
    return "\n".join(f"- {link(f'feeds/{series}/{arch}/{name}', name)}" for name in files)


def page(path, title, body, crumbs):
    directory = site / path
    directory.mkdir(parents=True, exist_ok=True)
    # Replace pages from the previous HTML generator during migration.
    (directory / "index.html").unlink(missing_ok=True)
    content = f"---\nlayout: default\ntitle: {json.dumps(title)}\n---\n\n# {title}\n\n"
    if crumbs:
        content += f"Index of {crumbs}\n\n"
    (directory / "index.md").write_text(content + body + "\n", encoding="utf-8")


def install_commands(feed, fmt):
    if fmt == "apk":
        return f"""mkdir -p /etc/apk/keys
wget -O /etc/apk/keys/curl-quic.pem "{base}/keys/curl-quic.pem"
echo "{feed}/packages.adb" >> /etc/apk/repositories.d/customfeeds.list""", "apk update\napk add curl-quic"
    return f"""wget -O /tmp/curl-quic.pub "{base}/keys/curl-quic.pub"
opkg-key add /tmp/curl-quic.pub
echo "src/gz curl_quic {feed}" >> /etc/opkg/customfeeds.conf""", "opkg update\nopkg install curl-quic"


def command_section(feed, fmt):
    configure, install = install_commands(feed, fmt)
    return f"## Configure Feed\n\n```sh\n{configure}\n```\n\n## Install Packages\n\n```sh\n{install}\n```\n"


def versioned_indexes(series, arch, path, fmt):
    source = site / "feeds" / series / arch / "versioned-index"
    destination = site / path
    destination.mkdir(parents=True, exist_ok=True)
    names = ("Packages", "Packages.gz", "Packages.sig") if fmt == "ipk" else ("packages.adb",)
    for name in names:
        if not (source / name).is_file() or not (source / name).stat().st_size:
            raise SystemExit(f"Missing versioned index: {source / name}")
        shutil.copyfile(source / name, destination / name)
    return names


for series in series_to_build:
    if not valid_series.fullmatch(series):
        raise SystemExit(f"Invalid series {series}")
    fmt = "ipk" if series == "24.10" else "apk"
    metadata = json.loads((incoming / f"platforms-{series}" / "series.json").read_text())
    builds, platforms = metadata["builds"], metadata["platforms"]
    arches = [b["arch"] for b in builds]
    if not arches or len(set(arches)) != len(arches) or not all(valid_name.fullmatch(a) for a in arches):
        raise SystemExit(f"Invalid architecture list for {series}")
    destination = site / "feeds" / series
    if destination.is_symlink():
        raise SystemExit("Refusing to replace a symlink")
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True)
    key_name = "curl-quic.pub" if fmt == "ipk" else "curl-quic.pem"
    key_dest = site / "keys" / key_name
    key_dest.parent.mkdir(exist_ok=True)
    for build in builds:
        arch = build["arch"]
        source = incoming / f"feed-{series}-{arch}" / arch
        indexes = ["Packages", "Packages.gz", "Packages.sig"] if fmt == "ipk" else ["packages.adb"]
        if not all((source / name).is_file() and (source / name).stat().st_size for name in indexes):
            raise SystemExit(f"Incomplete index for {series}/{arch}")
        if len(list(source.glob(f"*.{fmt}"))) != 1 or not (source / key_name).is_file():
            raise SystemExit(f"Incomplete package or key for {series}/{arch}")
        key = (source / key_name).read_bytes()
        if key_dest.exists() and key_dest.read_bytes() != key:
            raise SystemExit(f"Signing key changed for {fmt}; review key rotation before publishing")
        key_dest.write_bytes(key)
        shutil.copytree(source, destination / arch)
        (destination / arch / key_name).unlink()
    (site / "metadata").mkdir(exist_ok=True)
    (site / "metadata" / f"{series}.json").write_text(json.dumps(metadata, indent=2) + "\n")
    manifest["series"][series] = {
        "format": fmt, "fingerprint": fingerprint,
        "releases": sorted(platforms, key=version_key, reverse=True),
        "sdk_by_arch": {b["arch"]: b["sdk"] for b in builds},
    }

if not manifest["series"]:
    raise SystemExit("No published feeds")
manifest_file.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
(site / ".nojekyll").unlink(missing_ok=True)
shutil.copytree("site/assets", site / "assets", dirs_exist_ok=True)
shutil.copytree("site/_includes", site / "_includes", dirs_exist_ok=True)
shutil.copyfile("install.sh", site / "install.sh")
origin = urlsplit(base)
config = Path("site/_config.yml").read_text(encoding="utf-8")
config += f"\nurl: {json.dumps(origin.scheme + '://' + origin.netloc)}\n"
config += f"baseurl: {json.dumps(origin.path)}\nrepository: {json.dumps(repo.removeprefix('https://github.com/'))}\n"
(site / "_config.yml").write_text(config, encoding="utf-8")
# Remove assets used only by the previous HTML template.
for old in ("assets/feed.css", "assets/feed.js"):
    (site / old).unlink(missing_ok=True)
home = link("", "Feed")
cards = []
for series, data in sorted(manifest["series"].items(), reverse=True):
    metadata = json.loads((site / "metadata" / f"{series}.json").read_text())
    sdk_by_arch = data["sdk_by_arch"]
    for arch, sdk in sorted(sdk_by_arch.items()):
        feed = f"{base}/feeds/{series}/{arch}"
        file_links = feed_files(series, arch)
        body = f"OpenWrt {series} Â· {data['format'].upper()} Â· SDK {sdk}\n\n"
        body += command_section(feed, data["format"]) + f"\n## Feed files\n\n{file_links}\n"
        page(f"feeds/{series}/{arch}", f"{series} / {arch}", body, home)
    for version in data["releases"]:
        if not valid_version.fullmatch(version) or not version.startswith(series + "."):
            raise SystemExit("Invalid release metadata")
        platforms = metadata["platforms"][version]
        targets = {}
        for platform in sorted(platforms, key=lambda p: (p["target"], p["subtarget"])):
            target, sub, arch = (platform[k] for k in ("target", "subtarget", "arch"))
            if not all(valid_name.fullmatch(x) for x in (target, sub, arch)):
                raise SystemExit("Invalid platform metadata")
            sdk = sdk_by_arch.get(arch)
            available = sdk and version_key(sdk) <= version_key(version)
            targets.setdefault(target, []).append(sub)
            if available:
                path = f"{version}/{target}/{sub}"
                indexes = versioned_indexes(series, arch, path, data["format"])
                crumbs = home + " / " + link(version + "/", version) + " / " + link(f"{version}/{target}/", target)
                body = f"- OpenWrt version: `{version}`\n- Target: `{target}`\n- Subtarget: `{sub}`\n"
                body += f"- Package architecture: `{arch}`\n- Package format: `{data['format']}`\n"
                body += f"\n## Upstream OpenWrt target\n\n[Official downloads](https://downloads.openwrt.org/releases/{version}/targets/{target}/{sub}/)\n"
                body += "\n" + command_section(f"{base}/{path}", data["format"])
                index_links = "\n".join(f"- {link(f'{path}/{name}', name)}" for name in indexes)
                packages = sorted((site / "feeds" / series / arch).glob(f"*.{data['format']}"))
                if not packages:
                    raise SystemExit(f"No packages for {series}/{arch}")
                package_links = "\n".join(
                    f"- {link(f'feeds/{series}/{arch}/{package.name}', package.name)}" for package in packages)
                body += f"\n## Feed files\n\n{package_links}\n{index_links}\n"
                page(path, f"OpenWrt {version} {target}/{sub}", body, crumbs)
                page(f"{version}/targets/{target}/{sub}", f"OpenWrt {version} {target}/{sub}",
                     f"Continue to {link(path + '/', 'installation instructions')}.\n", home)
            else:
                page(f"{version}/{target}/{sub}", f"OpenWrt {version} {target}/{sub}",
                     "SDK unavailable for this release.\n", home + " / " + link(version + "/", version))
        for target, subs in targets.items():
            body = "## Subtargets\n\n" + "\n".join(
                f"- {link(f'{version}/{target}/{sub}/', sub)}" for sub in subs)
            page(f"{version}/{target}", f"OpenWrt {version} {target}", body,
                 home + " / " + link(version + "/", version))
        body = "Choose a target.\n\n## Targets\n\n" + "\n".join(
            f"- {link(f'{version}/{target}/', target)}" for target in targets)
        page(version, f"OpenWrt {version}", body, home)
        cards.append((version, f"- {link(version + '/', version)}"))

cards.sort(key=lambda item: version_key(item[0]), reverse=True)
page("", "curl-quic OpenWrt Feed",
     "Signed curl-quic packages with HTTP/3 support.\n\n"
     f"## Quick install\n\nDownload and review the [installer]({base}/install.sh), then run as root.\n\n"
     f"```sh\nwget -O /tmp/curl-quic-install.sh {base}/install.sh\nsh /tmp/curl-quic-install.sh\n```\n\n"
     "OpenWrt 24.10 uses opkg and IPK packages. OpenWrt 25.12 uses apk and APK packages.\n\n"
     "## Available OpenWrt versions\n\n" + "\n".join(c for _, c in cards), "")

# Keep the original architecture-only APK URLs working for existing clients.
if "25.12" in manifest["series"]:
    for arch in ("aarch64_cortex-a53", "x86_64"):
        if arch in manifest["series"]["25.12"]["sdk_by_arch"]:
            shutil.copytree(site / "feeds/25.12" / arch, site / arch, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns("index.html"))
    shutil.copyfile(site / "keys/curl-quic.pem", site / "curl-quic.pem")
    if (site / "keys/curl-quic.pub").exists():
        shutil.copyfile(site / "keys/curl-quic.pub", site / "curl-quic.pub")
