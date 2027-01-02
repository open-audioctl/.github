#!/usr/bin/env python3
"""Pin a complete, tested amd64 release in a standalone QML module."""

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

COMPONENTS = ("daemon", "razer", "sony", "soundcore", "technics", "fifine")


def pin(directory: Path, version: str, component: str) -> dict:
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
    return {
        "driverId": driver,
        "package": package,
        "repository": "open-audioctl/daemon" if daemon else f"open-audioctl/driver-{driver}",
        "tag": f"v{version}",
        "file": filename,
        "version": f"{version}-1",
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
        packages = [pin(args.directory, versions[component], component) for component in COMPONENTS]
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        parser.error(str(error))
    print(".pragma library\nconst PACKAGES = " + json.dumps(packages, indent=4) + ";")


if __name__ == "__main__":
    main()
