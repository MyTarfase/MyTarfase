# Source updates for Skydiver and Tarfase Switch

These patches target the December 15, 2026 snapshots of the public Qbicorn repositories. They preserve the original authorship and licenses. They do not update the upstream downloads. Both v1.0.0 Mac downloads lack Apple notarization.

Run the following from the root of this checkout. Each command creates a new local directory, fetches the exact upstream revision and applies the changes. Neither command installs an app, needs a GitHub login, or publishes a release.

```sh
sh projects/prepare.sh skydiver
sh projects/prepare.sh tarfase-switch
```

## Skydiver

[Base revision](https://github.com/qbicorn/skydiver/commit/d0925500303fc6ab09bc233d2fbd06f8d44f53cf) · [Review changes](skydiver/update.patch)

The preparation script also applies the [Codex header fix](../proof/Skydiver-handoff.patch) with two regression tests. [See the isolated reproduction](../proof/Handoff-proof.md). If you run the preparation script, the fix is already included.

The update refreshes the README and website, explains the signing status, reuses the cross-platform WebSocket test helper and generates the installer’s checksum manifest after signing. The Windows suite still needs a Windows run and additional portability work. From the prepared directory, run `make test` with full Xcode selected. A distribution build uses `make release` with an Apple Developer ID Application certificate and a notarization profile named `skydiver`. Read `app/scripts/release.sh` first.

## Tarfase Switch

[Base revision](https://github.com/qbicorn/tarfase-switch/commit/062bbcf106e236fb605f3c2a78e73bff6c3d3971) · [Review changes](tarfase-switch/update.patch)

The update includes a new cover, Node 24 compatible Actions, Rust test corrections and a guarded Mac release script. Run `pnpm install --frozen-lockfile`, `pnpm typecheck`, `pnpm test:unit` and, from src-tauri, `cargo test --locked --lib`. Review `scripts/release-macos.sh` for the signing requirements. A Tauri updater signature is separate from Apple signing.

## Before distribution

Use a new version, an authorized signing identity and a secure build environment. The release scripts submit builds to Apple when configured and invoked. Neither has completed a signed release in this update. Verify the app, DMG and any updater on a clean Mac before publishing. Retain the existing updater key and verify the version and URLs in the update manifest. Keep private keys and passwords out of Git.
