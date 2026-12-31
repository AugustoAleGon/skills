# ask-emil provenance

- Source: https://github.com/emilkowalski/skills
- Pinned commit: `3ee2f065beba5b627beba0217d79d17b9c2a8423`.
- Imported paths: `skills/ask-emil` (`SKILL.md`) and repository-root `LICENSE`.
- License: MIT, copyright (c) 2026 Emil Kowalski. See [LICENSE](LICENSE).

## Local adaptations

- Adapted `SKILL.md` description and routing preamble to clarify that this skill routes over the 17 skills from `emilkowalski/skills` (not the entire host collection), that each skill installs independently, and to check whether a companion skill is installed before reading its `SKILL.md` or presenting it as immediately runnable. Clarified host-portable invocation syntax.
- Omitted upstream `.claude-plugin/` plugin/marketplace manifests, root `README.md`, `performance-cheatsheet.md`, and `ui-cheatsheet.md`.
- No Claude plugin namespacing (`/emil:*`), hooks, installers, or host configuration are imported. No named agent or model is required.

## Verification and limits

Collection tests check provenance, local references, and real Skills CLI installation.
They do not establish full host workflow coverage. This skill is text-only routing guidance. Companion skills listed in its map install independently and may not be present in every environment.

## Updating

Update the exact commit and imported paths here and in `sources.json` together.
Keep the standalone boundary and notices. Review upstream changes before applying them.
