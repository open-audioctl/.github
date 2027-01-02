#!/usr/bin/env bash
# Ubuntu 24.04 amd64, Rust from rust-toolchain.toml, dpkg-dev, jq, python3,
# pkg-config, libdbus-1-dev, libudev-dev and libssl-dev. Use sibling checkouts
# of the pinned SDK commits. Run in a disposable copy (writes .cargo/config.toml).
# Example from the organization directory:
#   bash .github/scripts/build-deb.sh driver-sony v1.2.0 out
# CARGO_TARGET_DIR may point to a shared absolute build cache.
set -euo pipefail
umask 022
export LC_ALL=C TZ=UTC
# A source archive need not carry git timestamps. Normalize every tar member.
export SOURCE_DATE_EPOCH=946684800

fail() { echo "error: $*" >&2; exit 2; }
[[ $# == 3 ]] || fail "usage: $0 SOURCE_DIR vX.Y.Z OUTPUT_DIR"
src=$(realpath "$1")
repo=${src##*/}
tag=$2
[[ $tag =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || fail "expected vX.Y.Z"
version=${tag#v}
mkdir -p "$3"
out=$(realpath "$3")
cd "$src"
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
pkg=$stage/root
mkdir -p "$pkg/DEBIAN"
recommends=''
suggests=''
arch=amd64
case $repo in
    daemon)
        name=open-audioctl
        description='Vendor-agnostic audio device control daemon and CLI'
        depends='dbus-user-session | dbus-x11, pipewire, pulseaudio-utils'
        recommends=bluez
        suggests='open-audioctl-plasma, open-audioctl-driver-sony, open-audioctl-driver-technics, open-audioctl-driver-razer, open-audioctl-driver-soundcore, open-audioctl-driver-fifine'
        ;;
    driver-fifine|driver-razer|driver-sony|driver-soundcore|driver-technics)
        vendor=${repo#driver-}
        name=open-audioctl-$repo
        description="${vendor^} audio device driver for open-audioctl"
        depends='open-audioctl (>= 1.0.0)'
        case $vendor in sony|technics) depends+=', bluez' ;; esac
        ;;
    ui-plasma)
        name=open-audioctl-plasma
        arch=all
        description='KDE Plasma 6 audio volume, mixer and open-audioctl device widget'
        depends='plasma-workspace (>= 4:6.3), plasma-pa (>= 4:6.3), qml6-module-org-kde-kirigami, qml6-module-org-kde-plasma-plasma5support, curl, ca-certificates, util-linux'
        recommends='open-audioctl (>= 1.2.0)'
        ;;
    *) fail "unknown repository $repo" ;;
esac
file=${name}_${version}-1_${arch}.deb

if [[ $arch == all ]]; then
    dest=$pkg/usr/share/plasma/plasmoids/io.github.open_audioctl.plasma
    jq -e --arg v "$version" '.KPlugin | .Version == $v and .Id == "io.github.open_audioctl.plasma"' plasmoid/metadata.json >/dev/null
    install -Dm644 plasmoid/metadata.json "$dest/metadata.json"
    install -Dm644 -t "$dest/contents/config" plasmoid/contents/config/{config.qml,main.xml}
    install -Dm644 -t "$dest/contents/ui" plasmoid/contents/ui/*.{qml,js}
else
    [[ $(dpkg --print-architecture) == "$arch" ]] || fail "build on amd64"
    sdk=$(dirname "$src")
    opts=(--dev-config)
    if [[ $repo == daemon ]]; then opts+=(--contract-only); fi
    bash "$sdk/contract/scripts/export-sdk.sh" "${opts[@]}" .
    export CARGO_HOME="${CARGO_HOME:-$HOME/.cargo}"
    export RUSTFLAGS="--remap-path-prefix=$CARGO_HOME=/cargo --remap-path-prefix=$src=/src --remap-path-prefix=$sdk=/sdk"
    cargo metadata --locked --format-version 1 --no-deps | jq -e --arg v "$version" 'all(.packages[]; .version == $v)' >/dev/null || fail 'workspace version differs from tag'
    cargo build --locked --release
    bin=${CARGO_TARGET_DIR:-target}/release
    if [[ $repo == daemon ]]; then
        install -Dm755 -t "$pkg/usr/bin" "$bin/open-audioctl" "$bin/open-audioctld"
        binaries=("$pkg/usr/bin/open-audioctl" "$pkg/usr/bin/open-audioctld")
        install -Dm644 data/open-audioctld.service "$pkg/usr/lib/systemd/user/open-audioctld.service"
        install -Dm644 data/io.github.open_audioctl.Daemon.service "$pkg/usr/share/dbus-1/services/io.github.open_audioctl.Daemon.service"
    else
        binaries=("$pkg/usr/lib/open-audioctl/drivers/$name")
        install -Dm755 "$bin/$name" "${binaries[0]}"
        install -Dm644 manifest.toml "$pkg/usr/share/open-audioctl/drivers/$vendor.toml"
        if [[ -f udev/70-$name.rules ]]; then
            install -Dm644 "udev/70-$name.rules" "$pkg/usr/lib/udev/rules.d/70-$name.rules"
            cat > "$pkg/DEBIAN/postinst" <<'POSTINST'
#!/bin/sh
set -e
if [ "$1" = configure ] && command -v udevadm >/dev/null 2>&1; then
    udevadm control --reload-rules || true
    udevadm trigger --subsystem-match=hidraw || true
fi
POSTINST
            chmod 0755 "$pkg/DEBIAN/postinst"
        fi
    fi
    strip --strip-unneeded "${binaries[@]}"
    mkdir -p "$stage/debian"
    printf 'Source: %s\n\nPackage: %s\nArchitecture: %s\n' "$name" "$name" "$arch" > "$stage/debian/control"
    shlibs=$(cd "$stage" && dpkg-shlibdeps -O "${binaries[@]}")
    [[ $shlibs == shlibs:Depends=?* ]] || fail 'missing shared-library dependencies'
    depends="${shlibs#shlibs:Depends=}, $depends"
fi

doc=$pkg/usr/share/doc/$name
install -Dm644 LICENSE "$doc/copyright"
install -Dm644 README.md "$doc/README.md"
if [[ -f PROTOCOL.md ]]; then install -Dm644 PROTOCOL.md "$doc/PROTOCOL.md"; fi
size=$(find "$pkg/usr" -printf '%y %s\n' | awk '{total += ($1 == "f" ? int(($2+1023)/1024) : 1)} END {print total}')
cat > "$pkg/DEBIAN/control" <<CONTROL
Package: $name
Version: $version-1
Section: sound
Priority: optional
Architecture: $arch
Installed-Size: $size
Depends: $depends
Maintainer: Aleksandr Ryzhkov <ok.inferno@gmail.com>
Homepage: https://github.com/open-audioctl/$repo
Description: $description
CONTROL
if [[ -n $recommends ]]; then echo "Recommends: $recommends" >> "$pkg/DEBIAN/control"; fi
if [[ -n $suggests ]]; then echo "Suggests: $suggests" >> "$pkg/DEBIAN/control"; fi
find "$pkg" -exec touch -d "@$SOURCE_DATE_EPOCH" {} +
dpkg-deb --root-owner-group --threads-max=1 -Zxz --build "$pkg" "$stage/$file"
cd "$stage"
sha256sum "$file" | tee "$file.sha256"
dpkg-deb --info "$file"
dpkg-deb --extract "$file" check
case $repo in
    daemon)
        check/usr/bin/open-audioctl --help >/dev/null
        check/usr/bin/open-audioctld --once --fixture-dir "$src/tests/fixtures" | jq -e 'length > 0' >/dev/null
        ;;
    driver-*)
        check/usr/lib/open-audioctl/drivers/"$name" models --json |
            jq -e --arg id "$vendor" 'length > 0 and all(.[]; .driverId == $id)' >/dev/null
        ;;
    ui-plasma) cmp "$src/plasmoid/metadata.json" check/usr/share/plasma/plasmoids/io.github.open_audioctl.plasma/metadata.json ;;
esac
for asset in "$file" "$file.sha256"; do
    if [[ -e $out/$asset ]]; then
        cmp "$asset" "$out/$asset" || fail "different bytes already exist in $out/$asset"
    else
        install -m644 "$asset" "$out/$asset"
    fi
done
