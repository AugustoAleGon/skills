# break-ui provenance

- Source: https://github.com/emilkowalski/skills
- Pinned commit: `3ee2f065beba5b627beba0217d79d17b9c2a8423`.
- Imported paths: `skills/break-ui` (`CATALOG.md`, `SKILL.md`) and repository-root `LICENSE`.
- License: MIT, copyright (c) 2026 Emil Kowalski. See [LICENSE](LICENSE).

## Local adaptations

- Preserved `SKILL.md` and `CATALOG.md` unchanged.
- Omitted upstream `.claude-plugin/` plugin/marketplace manifests, root `README.md`, `performance-cheatsheet.md`, and `ui-cheatsheet.md`.
- No Claude plugin namespacing (`/emil:*`), hooks, installers, or host configuration are imported. No named agent or model is required.

## Verification and limits

Collection tests check provenance, local references, and real Skills CLI installation.
They do not establish full host workflow coverage. Text-only guidance for stress-testing UI with worst-case data. Visual verification at multiple widths/zoom levels depends on host browser tooling; otherwise the skill falls back to static CSS/code analysis.

## Updating

Update the exact commit and imported paths here and in `sources.json` together.
Keep the standalone boundary and notices. Review upstream changes before applying them.
