## Summary

<!-- Briefly describe what this PR changes and why. -->

## Type of Change

- [ ] Bug fix (non-breaking change fixing an issue)
- [ ] New model / hardware support
- [ ] New feature or contract enhancement
- [ ] Refactoring / documentation / packaging

## Verification Checklist

AI coding tools are welcome during development. Commits and pull requests containing AI or LLM `Co-Authored-By:` trailers or similar model, tool, or service attribution will be rejected.

- [ ] I reviewed and tested every change and take responsibility for it. My commits and pull request contain no AI or LLM `Co-Authored-By:` trailers or similar model, tool, or service attribution.

- [ ] Clean-room implementation only (no proprietary binaries, APKs, raw captures, or copied vendor code)
- [ ] Zero secrets, personal MAC addresses, real credentials, or host-specific paths in code, tests, or fixtures
- [ ] Formatting and lint checks pass (`cargo fmt --all -- --check`, `cargo clippy --locked --workspace --all-targets --all-features -- -D warnings`, or `qmllint` for UI)
- [ ] Unit, vector, and conformance tests pass (`cargo test --locked --workspace --all-features` / `qmltestrunner`)
- [ ] Protocol crate dependency boundary preserved (no Linux I/O or runtime crates in `open-audioctl-<vendor>`)
- [ ] Hardware / destructive write paths require explicit `confirmed: true` and are verified with negative tests
- [ ] `CHANGELOG.md` and documentation updated where user-visible behavior changed
