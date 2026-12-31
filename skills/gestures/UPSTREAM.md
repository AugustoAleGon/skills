# gestures provenance

- Source: https://github.com/emilkowalski/skills
- Pinned commit: `3ee2f065beba5b627beba0217d79d17b9c2a8423`.
- Imported paths: `skills/gestures` (`SKILL.md`) and repository-root `LICENSE`.
- License: MIT, copyright (c) 2026 Emil Kowalski. See [LICENSE](LICENSE).

## Local adaptations

- Replaced the parent-relative `../pick-ui-library/SKILL.md` path in `SKILL.md` with a portable reference to the optional `pick-ui-library` skill (if installed) so the bundle remains self-contained.
- Omitted upstream `.claude-plugin/` plugin/marketplace manifests, root `README.md`, `performance-cheatsheet.md`, and `ui-cheatsheet.md`.
- No Claude plugin namespacing (`/emil:*`), hooks, installers, or host configuration are imported. No named agent or model is required.

## Verification and limits

Collection tests check provenance, local references, and real Skills CLI installation.
They do not establish full host workflow coverage. Text-only guidance for web gesture interactions. Third-party libraries mentioned (such as Base UI Drawer, Vaul, or Motion) and real-device testing are external to this bundle.

## Updating

Update the exact commit and imported paths here and in `sources.json` together.
Keep the standalone boundary and notices. Review upstream changes before applying them.
