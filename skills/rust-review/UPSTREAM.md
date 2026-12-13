# rust-review provenance

- Source: https://github.com/morganlinton/BeautifulRust
- Pinned commit: `355776404b0a115df476401f86e3cbe2bc9cd15d`.
- Imported paths: `skills/rust-review/SKILL.md` and repository-root `LICENSE`.
- License: MIT, copyright (c) 2026 Morgan Linton. See [LICENSE](LICENSE).

## Local adaptations

- Adapted the documented-intent rule to distinguish design trade-offs from proven defects.
- Omitted `evals/`, the `lints/` configuration, MCP server, plugin registrations, scripts, and website tooling. The entry point suggests the upstream lints config by URL; the files are not bundled.
- The entry point refers to the `rust-best-practices` rules. That skill is optional and installs separately; this skill works without it.
- No hooks, installers, or host configuration are imported. No named agent or model is required.

## Verification and limits

Collection tests check provenance, local references, and real Skills CLI installation.
They do not establish full host workflow coverage. The upstream benchmark and its
reported results were not reproduced here. The skills are text-only guidance; the
commands they recommend (`cargo fmt`, `cargo clippy`, `cargo test`) run only in the
user's Rust project and need a Rust toolchain.

## Updating

Update the exact commit and imported paths here and in `sources.json` together.
Keep the standalone boundary and notices. Review upstream changes before applying them.
