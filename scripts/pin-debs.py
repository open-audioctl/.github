#!/usr/bin/env python3
"""Pin a complete, tested amd64 release in a standalone QML module."""

import argparse
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

COMPONENTS = ("daemon", "razer", "sony", "soundcore", "technics", "fifine")
REVISION_RE = re.compile(r"[0-9a-f]{40}")
PKGREL_RE = re.compile(r"[1-9][0-9]*")


def _parse_srcinfo(content: str, package: str, version: str) -> str:
    """Validate .SRCINFO metadata and return pkgver-pkgrel."""
    scalars: dict[str, str] = {}
    pkgnames: list[str] = []
    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, value = line.partition("=")
        if not sep:
            raise ValueError(f"{package}: malformed .SRCINFO line {raw_line!r}")
        key = key.strip()
        value = value.strip()
        if key == "pkgname":
            pkgnames.append(value)
        elif key in ("pkgbase", "pkgver", "pkgrel"):
            if key in scalars:
                raise ValueError(f"{package}: duplicate .SRCINFO {key}")
            scalars[key] = value

    if scalars.get("pkgbase") != package:
        raise ValueError(
            f"{package}: unexpected .SRCINFO pkgbase {scalars.get('pkgbase')!r}"
        )
    if pkgnames != [package]:
        raise ValueError(f"{package}: unexpected .SRCINFO pkgname {pkgnames!r}")
    pkgver = scalars.get("pkgver", "")
    if pkgver != version:
        raise ValueError(
            f"{package}: .SRCINFO pkgver {pkgver!r} does not match release {version!r}"
        )
    pkgrel = scalars.get("pkgrel", "")
    if not PKGREL_RE.fullmatch(pkgrel):
        raise ValueError(f"{package}: invalid .SRCINFO pkgrel {pkgrel!r}")
    return f"{pkgver}-{pkgrel}"


def pin_aur(aur_root: Path, package: str, version: str) -> tuple[str, str]:
    """Read immutable AUR origin/master metadata without mutating the clone."""
    repo = aur_root / package
    if not repo.is_dir():
        raise ValueError(f"{package}: missing AUR clone at {repo}")

    def git(*args: str) -> str:
        return subprocess.check_output(
            ["git", "-C", str(repo), *args],
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_NO_REPLACE_OBJECTS": "1"},
            text=True,
            timeout=10,
        )

    remote_url = git("remote", "get-url", "origin").strip()
    remote_pattern = (
        r"(?:https://aur\.archlinux\.org/|ssh://aur@aur\.archlinux\.org/|aur@aur\.archlinux\.org:)"
        + re.escape(package)
        + r"(?:\.git)?"
    )
    if not re.fullmatch(remote_pattern, remote_url):
        raise ValueError(f"{package}: unexpected AUR origin URL {remote_url!r}")

    revision = git("rev-parse", "--verify", "refs/remotes/origin/master").strip()
    if not REVISION_RE.fullmatch(revision):
        raise ValueError(f"{package}: invalid AUR revision {revision!r}")

    srcinfo = git("show", f"{revision}:.SRCINFO")
    aur_version = _parse_srcinfo(srcinfo, package, version)
    return aur_version, revision


def pin(directory: Path, version: str, component: str, aur_root: Path) -> dict:
    """Verify binary identity and its recorded digest before emitting a constant."""
    daemon = component == "daemon"
    driver = "" if daemon else component
    package = "open-audioctl" if daemon else f"open-audioctl-driver-{driver}"
    filename = f"{package}_{version}-1_amd64.deb"
    path = directory / filename
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"missing regular file {filename}")
    expected = {"Package": package, "Version": f"{version}-1", "Architecture": "amd64"}
    for key, value in expected.items():
        actual = subprocess.check_output(
            ["dpkg-deb", "-f", path, key], text=True, timeout=10
        ).strip()
        if actual != value:
            raise ValueError(f"{filename}: unexpected {key} {actual!r}")
    with path.open("rb") as stream:
        checksum = hashlib.file_digest(stream, "sha256").hexdigest()
    checksum_path = directory / f"{filename}.sha256"
    if checksum_path.is_symlink() or not checksum_path.is_file():
        raise ValueError(f"missing regular file {filename}.sha256")
    recorded = checksum_path.read_text(encoding="utf-8").split()
    if len(recorded) != 2 or recorded[0] != checksum or recorded[1].lstrip("*") != filename:
        raise ValueError(f"{filename}.sha256 does not match the approved artifact")
    aur_version, aur_revision = pin_aur(aur_root, package, version)
    return {
        "driverId": driver,
        "package": package,
        "repository": "open-audioctl/daemon" if daemon else f"open-audioctl/driver-{driver}",
        "tag": f"v{version}",
        "file": filename,
        "version": f"{version}-1",
        "aurVersion": aur_version,
        "aurRevision": aur_revision,
        "architecture": "amd64",
        "sha256": checksum,
        "distributions": ["debian:13", "ubuntu:26.04", "ubuntu:24.04"],
    }


def component_versions(default: str, overrides: list[str]) -> dict[str, str]:
    """Resolve a default version plus explicit per-component overrides."""
    versions = {component: default for component in COMPONENTS}
    seen = set()
    for override in overrides:
        component, separator, version = override.partition("=")
        if not separator or component not in versions or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
            raise ValueError(f"invalid component override {override!r}; expected COMPONENT=X.Y.Z")
        if component in seen:
            raise ValueError(f"duplicate component override {component!r}")
        seen.add(component)
        versions[component] = version
    return versions


def main() -> None:
    """Read immutable release files and write one complete module to stdout."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="default X.Y.Z for components without an override")
    parser.add_argument("directory", type=Path)
    parser.add_argument(
        "--aur-root",
        type=Path,
        required=True,
        metavar="PATH",
        help="directory containing fetched, read-only AUR clones per package",
    )
    parser.add_argument(
        "--component",
        action="append",
        default=[],
        metavar="NAME=X.Y.Z",
        help=f"override one component version; names: {', '.join(COMPONENTS)}",
    )
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", args.version):
        parser.error("expected major.minor.patch")
    try:
        versions = component_versions(args.version, args.component)
        packages = [
            pin(args.directory, versions[component], component, args.aur_root)
            for component in COMPONENTS
        ]
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        parser.error(str(error))
    print(".pragma library\nconst PACKAGES = " + json.dumps(packages, indent=4) + ";")


if __name__ == "__main__":
    main()
