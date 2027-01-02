# Releasing open-audioctl

This runbook covers maintainers publishing the independent repositories in this organization. It does not authorize a release by itself. Use clean, reviewed commits and record the evidence for the exact artifacts being published.

## 1. Release contract

- Keep DriverRpc, `Manager1`, `Device1`, and SDK compatibility intact. Vendor code stays in driver repositories; shells and the daemon remain vendor-neutral.
- Every source input is a full commit SHA. Every reusable workflow and SDK reference is pinned. A branch name is not a release input.
- Build and test a candidate before tagging. Promotion uploads the same bytes; it never rebuilds them.
- Base and driver artifacts exist before a client can reference them. A client with a missing dependency or an invented hash is not releasable.
- Do not rewrite tags, overwrite release assets, or publish a different artifact under an existing version. Fix a released regression with a new version.

## 2. Components and channels

| Source | Release assets | Other channels |
|---|---|---|
| `contract`, `driver-common` | Source tag when the SDK changes | SDK consumers update full-SHA pins |
| `daemon` | Source tar, Arch package, PKGBUILD, `.SRCINFO`, checksums, amd64 `.deb` + `.sha256` | AUR `open-audioctl` |
| `driver-{sony,technics,razer,soundcore,fifine}` | Source tar, Arch package, PKGBUILD, `.SRCINFO`, checksums, amd64 `.deb` + `.sha256` | Corresponding AUR driver package |
| `ui-plasma` | Source tar, Arch package, PKGBUILD, `.SRCINFO`, checksums, all-arch `.deb` + `.sha256`, `.plasmoid` | AUR `open-audioctl-plasma`; KDE Store product `2386000` |
| `ui-omarchy` | Source tar, Arch package, PKGBUILD, `.SRCINFO`, checksums | Git plugin, AUR `open-audioctl-omarchy`; marketplace listing is separate moderation |
| `driver-template` | Test/example package only | Never offered by production recommendations |

Publish in dependency order:

1. Contract and driver-common when changed.
2. Daemon.
3. Vendor drivers, each independently.
4. Regenerate and check recommendation snapshots. A catalog change embedded in the daemon requires a daemon release even without Rust code changes.
5. Build and approve the daemon/driver Debian candidates, then pin their hashes in both clients.
6. Plasma and Omarchy after every referenced artifact is available.
7. AUR, KDE Store, and external catalog updates last. Verify each public channel after updating it.

## 3. Preflight

- All affected worktrees are clean and pushed; CI is green on the release commits.
- Cargo workspaces, `Cargo.lock`, `metadata.json`, `manifest.json`, PKGBUILD and generated `.SRCINFO` agree on versions.
- `contract/scripts/generate_catalog.py --root .. --check` reports no stale generated file.
- Recommendation vectors pass the real driver probe. Unsupported or ambiguous models produce no offer.
- The acceptance report names tested OS/shell/package versions, physical versus fixture evidence, artifact hashes, and untested hardware.
- GitHub CLI is authenticated for the organization. AUR, KDE Store, and marketplace operations use their own maintainer credentials.

## 4. Reproducible source and Arch packages

From the organization directory containing all repositories:

```bash
./daemon/scripts/build-packages.sh "$PWD/release-packages"
```

The default refuses uncommitted sources. `--allow-worktree` is for local testing only, never a published candidate. The script creates one directory per package with the offline source tar, hash-pinned PKGBUILD and `.SRCINFO`.

Build each required Arch package from that exact directory:

```bash
(cd release-packages/open-audioctl-driver-fifine && makepkg -f --noconfirm)
```

Repeat for the other components being released. For Plasma, create the Store archive from the widget root with `metadata.json` at the archive root and no test or VCS directory:

```bash
version=1.3.0
(cd ui-plasma/plasmoid && zip -qry "$OLDPWD/open-audioctl-$version.plasmoid" . -x 'tests/*')
```

Assemble only the established asset set, copy `.SRCINFO` to `default.SRCINFO` when matching the existing release layout, and create `SHA256SUMS` over every non-checksum asset. Verify the checksum file in a separate download directory before upload.

## 5. Debian candidates and immutable promotion

Each daemon, driver, and Plasma repository has a manual **Release .deb** workflow.

1. At the intended source commit, dispatch with only the proposed tag:

   ```bash
   gh workflow run release-deb.yml -R open-audioctl/driver-fifine -f tag=v1.0.0
   ```

2. Download the `deb-vX.Y.Z` artifact from the successful run. Verify the package metadata, `sha256sum -c`, dependencies, and a clean installation on each claimed distribution. Record the run ID, source SHA and approved digest.
3. Create and push the signed tag on exactly that source SHA:

   ```bash
   git tag -s v1.0.0 <full-source-sha>
   git push origin v1.0.0
   ```

4. Promote the tested artifact without rebuilding:

   ```bash
   gh workflow run release-deb.yml -R open-audioctl/driver-fifine \
     -f tag=v1.0.0 -f candidate_run_id=<run-id> -f sha256=<approved-sha256>
   ```

Promotion rejects a run from another repository, an unsuccessful build, a tag/source mismatch, or a digest mismatch. Existing asset pairs are compared byte for byte; only missing assets are filled.

### Pinning mixed versions in both clients

Collect every daemon/driver `.deb` and `.deb.sha256` in one directory. Fetch each AUR clone at `$AUR_ROOT/<package>` so its `origin/master` matches the published recipe for that component. The generator treats these clones as read-only inputs. Use each component's actual release version.

```bash
python3 .github/scripts/pin-debs.py 1.2.0 "$DEB_DIR" --aur-root "$AUR_ROOT" \
  --component daemon=1.2.2 --component technics=1.2.1 --component fifine=1.0.0 \
  > /tmp/open-audioctl-Release.js
install -m644 /tmp/open-audioctl-Release.js ui-plasma/plasmoid/contents/ui/Release.js
install -m644 /tmp/open-audioctl-Release.js ui-omarchy/Release.js
```

The generator checks Debian package metadata and checksums, and pins each AUR `origin/master` commit and its full `pkgver-pkgrel` from the committed `.SRCINFO`. Missing or mismatched input stops generation. Both clients verify all pinned AUR commits and versions in the transaction before running `makepkg`. Test the pinned transaction paths before releasing either client.

## 6. GitHub, AUR, Store, and Omarchy

### GitHub Releases

Create the release on the verified tag with concise user-facing notes. Upload the established assets from the tested build directories. Download every asset again and compare bytes and checksums. The Debian promotion may create the release first; add the remaining assets without replacing existing ones.

### AUR

For each changed package, update its AUR clone with the prepared PKGBUILD and `.SRCINFO`. Ensure the source URL names the already-published GitHub asset and its actual SHA-256. Run `makepkg -f` and a clean install before committing and pushing the AUR repository. Update the base and drivers before clients. Never publish a recipe that points to an absent release asset.

### KDE Store

Update product `2386000` with the tested `.plasmoid`, version, changelog, and real current screenshots. Download through the Store and verify the archive and displayed version in an isolated profile. A local archive installation tests only the file, not the Store channel.

### Omarchy

Verify both `omarchy plugin add https://github.com/open-audioctl/ui-omarchy.git --enable` and the AUR package. Keep stock-widget replacement optional and reversible. A marketplace submission is complete only when its issue records the verified source SHA; submission and moderator acceptance are separate states.

## 7. Local update and rollback

For transactional user-local updates:

```bash
./daemon/scripts/install-local.sh stage "$PACKAGE_OUTPUT_DIR"
./daemon/scripts/install-local.sh switch
# Verify daemon, CLI, widget, mixer, drivers, and saved settings.
./daemon/scripts/install-local.sh accept
```

Use `./daemon/scripts/install-local.sh rollback` before acceptance when necessary. System packages are rolled back with the previous verified package archives. After a public regression, stop dependent client publication and ship a new patched version; do not rewrite published history.

## 8. Adding a new driver

1. Add strict manifest/probe coverage, positive and negative recommendation vectors, and only capabilities verified for that model. Do not reuse a role or capability with a different meaning.
2. Add `recommendations.json`, CI, release workflow, packaging, and the source revision to the pinned recommendation registry.
3. Extend the generic matcher/schema only for genuinely new transport, role, or capability semantics; keep old catalog entries valid.
4. Regenerate daemon and both client snapshots and check exact reproducibility.
5. Add the driver to package building, isolated installer/sandbox lists, Debian build/promote support, and the organization repository catalog.
6. Build and test the driver `.deb`, pin its real hash in both clients, publish the driver, then publish affected clients.
7. Verify no extra driver is installed by a selected transaction and record unsupported hardware explicitly.

## 9. Changing release infrastructure

Shared workflows pin the builder by commit, so script changes require two stages:

1. Commit and push the script/dependency changes as revision A without moving builder refs.
2. Update the shared workflow builder refs to A, commit and push that as revision B.
3. Point affected repository callers to B. Existing unrelated callers may keep their verified pin until their next release.

Never use a branch reference to break this cycle. Run the candidate workflow from the intended source commit and verify its resolved revisions before approving an artifact.

## 10. Release record

Keep a concise table with component, source SHA, tag, artifact SHA-256, candidate run ID, test evidence, published channels, and rollback target. Mark external moderation and untested platforms honestly; absence of a failure is not proof that a platform was tested.
