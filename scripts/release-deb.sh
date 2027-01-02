#!/usr/bin/env bash
# Validate the selected build against the digest approved after testing.
# Add --publish COMMIT to promote those exact bytes to the existing Git tag.
# Example: bash release-deb.sh daemon v1.2.0 out "$sha256" --publish "$commit"
set -euo pipefail
fail() { echo "error: $*" >&2; exit 2; }
[[ $# == 4 || ( $# == 6 && $5 == --publish ) ]] || fail "usage: $0 REPO vX.Y.Z OUTPUT_DIR SHA256 [--publish COMMIT]"
repo=$1
tag=$2
expected=$4
[[ $tag =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ && $expected =~ ^[0-9a-f]{64}$ ]] || fail 'invalid release tag or SHA-256'
arch=amd64
case $repo in
    daemon) package=open-audioctl ;;
    driver-fifine|driver-razer|driver-sony|driver-soundcore|driver-technics) package=open-audioctl-$repo ;;
    ui-plasma) package=open-audioctl-plasma; arch=all ;;
    *) fail "unknown repository $repo" ;;
esac
version=${tag#v}-1
file=${package}_${version}_${arch}.deb
cd "$3"
printf '%s  %s\n' "$expected" "$file" | cmp - "$file.sha256" || fail 'checksum file differs from approved digest'
sha256sum --strict -c "$file.sha256"
[[ $(dpkg-deb -f "$file" Package) == "$package" && $(dpkg-deb -f "$file" Version) == "$version" && $(dpkg-deb -f "$file" Architecture) == "$arch" ]] || fail 'incorrect package metadata'
if [[ $# == 4 ]]; then exit 0; fi

[[ $6 =~ ^[0-9a-f]{40}$ ]] || fail 'expected a full source commit SHA'
export GH_REPO=open-audioctl/$repo
[[ $(gh api "repos/$GH_REPO/commits/tags/$tag" --jq .sha) == "$6" ]] || fail 'release tag differs from tested source commit'
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
compare_asset() {
    local asset=$1
    gh release download "$tag" --pattern "$asset" --dir "$work"
    cmp "$asset" "$work/$asset" || fail "different release bytes for $asset"
}
# Other channels may already have created the release. On retries, fill only
# missing assets, and only after checking every existing member of the pair.
if assets=$(gh release view "$tag" --json assets --jq '.assets[].name'); then
    pending=()
    for asset in "$file" "$file.sha256"; do
        if grep -Fqx "$asset" <<< "$assets"; then
            compare_asset "$asset"
        else
            pending+=("$asset")
        fi
    done
    if (( ${#pending[@]} )); then gh release upload "$tag" "${pending[@]}"; fi
else
    pending=("$file" "$file.sha256")
    gh release create "$tag" --verify-tag --title "$tag" --generate-notes "${pending[@]}"
fi
for asset in "${pending[@]}"; do compare_asset "$asset"; done
