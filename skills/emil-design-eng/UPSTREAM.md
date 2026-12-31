# emil-design-eng provenance

- Source: https://github.com/emilkowalski/skills
- Pinned commit: `3ee2f065beba5b627beba0217d79d17b9c2a8423`.
- Imported paths: `skills/emil-design-eng` (`RECIPES.md`, `SKILL.md`, `TECHNIQUES.md`) and repository-root `LICENSE`.
- License: MIT, copyright (c) 2026 Emil Kowalski. See [LICENSE](LICENSE).

## Local adaptations

- Replaced the parent-relative `../pick-ui-library/SKILL.md` path in `SKILL.md` with a portable reference to the optional `pick-ui-library` skill (if installed) so the bundle remains self-contained.
- Preserved `RECIPES.md` and `TECHNIQUES.md` unchanged.
- Omitted upstream `.claude-plugin/` plugin/marketplace manifests, root `README.md`, `performance-cheatsheet.md`, and `ui-cheatsheet.md`.
- No Claude plugin namespacing (`/emil:*`), hooks, installers, or host configuration are imported. No named agent or model is required.

## Verification and limits

Collection tests check provenance, local references, and real Skills CLI installation.
They do not establish full host workflow coverage. Text-only guidance for web UI motion and polish. Browser DevTools inspection and companion skills such as `pick-ui-library` or `animate-expo` are optional and external to this bundle.

## Updating

Update the exact commit and imported paths here and in `sources.json` together.
Keep the standalone boundary and notices. Review upstream changes before applying them.
