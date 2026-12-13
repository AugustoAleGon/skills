# vercel-composition-patterns provenance

- Source: https://github.com/vercel-labs/agent-skills
- Pinned commit: `18e8440f8e9eebe072fe1617bf19af957e942a97`.
- Imported upstream path: `skills/composition-patterns/` (REFERENCE.md, README.md, SKILL.md, metadata.json, and rules/).
- License: MIT, declared in upstream `SKILL.md` frontmatter. The repository README also declares MIT; no standalone LICENSE or NOTICE was found at the pinned revision. [LICENSE](LICENSE) records the declaration and supplies standard MIT text without inventing a copyright notice.
- Upstream author: `vercel`.

This is a modified standalone import.

## Local modifications

- Expressed upstream Markdown hard line breaks with backslashes instead of trailing spaces; rendered line breaks are preserved.

- Kept the complete rule directory, source README, skill entry point, and metadata; moved upstream `REFERENCE.md` to [references/full-guide.md](references/full-guide.md) to retain the standalone guide path after the upstream rename. Moved `metadata.json` to `references/upstream-metadata.json` because the Skills CLI excludes files named `metadata.json`.
- Updated relative rule links for the moved compiled guide.
- Added brief version/dependency compatibility guidance to the entry point; upstream examples remain guidance and do not require dependency installation or application changes.
- No upstream authoring content was omitted. The README is retained because it has no dependency on an absent build workspace.
- No scripts, plugin hooks, or repository-level agent instructions were added.

## Verification and limits

The bundle consists of Markdown and JSON. The examples mention React Native, Expo, and optional community libraries; compatibility must be checked against the consumer project's actual dependencies. No upstream checks or example snippets were executed as an app build.

## Updating

Use the collection maintenance workflow against the pinned source. Keep the compiled-guide and metadata relocations, license record, compatibility note, and standalone installation. Update this file and the collection source record together.
