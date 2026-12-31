# fix-layout-shift provenance

- Source: https://github.com/emilkowalski/skills
- Pinned commit: `3ee2f065beba5b627beba0217d79d17b9c2a8423`.
- Imported paths: `skills/fix-layout-shift` (`CATALOG.md`, `SKILL.md`) and repository-root `LICENSE`.
- License: MIT, copyright (c) 2026 Emil Kowalski. See [LICENSE](LICENSE).

## Local adaptations

- Adapted `SKILL.md` Phase 2 to require the user's permission before installing dev tooling (`playwright-core`, Playwright's `ffmpeg`) or writing a temporary harness in the target project.
- Preserved `CATALOG.md` and the non-browser DevTools/code-review fallback unchanged.
- Omitted upstream `.claude-plugin/` plugin/marketplace manifests, root `README.md`, `performance-cheatsheet.md`, and `ui-cheatsheet.md`.
- No Claude plugin namespacing (`/emil:*`), hooks, installers, or host configuration are imported. No named agent or model is required.

## Verification and limits

Collection tests check provenance, local references, and real Skills CLI installation.
They do not establish full host workflow coverage. Text-only guidance with an optional browser-measurement workflow. Full automated measurement requires the user's permission plus Node.js, Playwright (`playwright-core`), Chrome, and `ffmpeg` in the target project; without browser tooling, the skill falls back to DevTools or static code review.

## Updating

Update the exact commit and imported paths here and in `sources.json` together.
Keep the standalone boundary and notices. Review upstream changes before applying them.
