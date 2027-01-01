#!/usr/bin/env python3
"""Pin a complete, tested amd64 release in a standalone QML module."""

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path


def pin(directory: Path, version: str, driver: str) -> dict:
    """Verify binary identity before emitting a constant for this artifact."""
    package = "open-audioctl" + (f"-driver-{driver}" if driver else "")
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
    return {
        "driverId": driver,
        "package": package,
        "repository": "open-audioctl/" + (f"driver-{driver}" if driver else "daemon"),
        "tag": f"v{version}",
        "file": filename,
        "version": f"{version}-1",
        "architecture": "amd64",
        "sha256": checksum,
        "distributions": ["debian:13", "ubuntu:26.04", "ubuntu:24.04"],
    }


def main() -> None:
    """Read immutable release files and write one complete module to stdout."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version")
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", args.version):
        parser.error("expected major.minor.patch")
    try:
        packages = [
            pin(args.directory, args.version, driver)
            for driver in ("", "razer", "sony", "soundcore", "technics")
        ]
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        parser.error(str(error))
    print(".pragma library\nconst PACKAGES = " + json.dumps(packages, indent=4) + ";")


if __name__ == "__main__":
    main()
