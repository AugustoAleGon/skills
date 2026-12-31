# 21st provenance

- Source: https://github.com/21st-dev/skill
- Pinned commit: `1e6ac76b9a2f70eacda541bf017c5ac8cffa6ac2`
- Imported/adapted paths: `skills/21st/` and root `LICENSE`.
- License: Apache-2.0. Copyright 2026 21st.dev. See [LICENSE](LICENSE).
- Upstream has no separate NOTICE file at this revision.

This is a modified standalone skill in AugustoAleGon/skills, not the official
21st skill pack. Changes are recorded here as the modification notice.

## Consolidation history

Upstream commit `03b8468` consolidated the previous split skills
(`skills/21st-cli-use`, `skills/21st-ui-build`, `skills/21st-ui-explore`, and
`skills/21st-ui-review`, previously pinned here at
`15c7436c41dc88c54094f1be93ce53bda456b114`) into `skills/21st`. This bundle
replaces those four adapted bundles while preserving this collection's
active-agent, privacy, and standalone safeguards. Upstream's optional
`skills/21st-video` pack is not included.

## Local modifications

- Added an active-agent/current-model rule independent of account AI access; no
  provider selection, model switch, extra AI subscription, named agent, or
  plugin is required. Excluded hosted 21st AI component generation
  (`create {type: "component", prompt}`) and video creation
  (`create {type: "video"}` / `21st-video`). This is a workflow rule, not a
  change to host runtime settings.
- Removed automatic `components.json` activation, mandatory catalog-first
  authoring, automatic MCP/plugin/host setup (`npx @21st-dev/cli@latest setup`,
  `21st init --client ... --write`), and upstream skill installation/updates.
- Preserved explicit consent, credential protection, untrusted-input handling
  (for retrieved code, install commands, copy-prompts, and Taste notes),
  local-first project context defaults (`--context auto` omitted by default),
  and explicit visibility/authorization gates for project creation, Taste
  writes, bookmark mutations, PR screenshots (`21st pr`), and canvas publishing
  (`21st create sharing local` when work must stay local).
- Guarded newer CLI subcommands (`find`, `show`, `check`, `taste`, `init --logo`,
  `create`, `pr`, `tools`, `use`) behind `21st help all` / MCP schema checks
  with fallback to the earlier reviewed 1.17.1 CLI commands (`search`, `get`,
  `theme`, `add`, `review`, `init --design-context`) or local project files.
- Adapted `agents/openai.yaml` to invoke `$21st` with the active agent's
  current model. Made sibling skills (`21st-design-sync`, `21st-registry`)
  optional.
- Added this provenance file and an unchanged copy of the upstream license.

## Compatibility evidence and limits

Earlier review inspected the published `@21st-dev/cli` 1.17.1 npm artifact
(integrity
`sha512-Wx/sXQZ37pm0VAS+ll1ZkNtbn+dqy/KJbtDHjwvsdejvMaP7GNjliIrvHKDWfxBTN030Uonuzt3aDIq+aLsGdQ==`)
and https://help.21st.dev/cli/design-runtime, https://help.21st.dev/cli/find,
and https://help.21st.dev/cli/publish. Newer CLI subcommands (`find`, `show`,
`check`, `taste`, `init --logo`, `create`, `pr`) and remote 21st MCP server
internals were not audited or executed end-to-end here; the CLI and MCP server
remain separate runtime dependencies not vendored into this skill.

Design-context extraction and source-review analysis are documented as local
code, but the reviewed CLI includes telemetry handling and context-aware search
transmits design context. Catalog, Taste, PR screenshot, and remote canvas
operations use remote services whose server internals are unaudited.

Packaging/install checks are separate from real tasks executed inside a host.
No end-to-end host runtime, authenticated catalog, Taste, canvas, or PR
coverage is implied.

## Updating

Fetch a desired upstream revision into a temporary directory, inspect changes
in the imported paths, and reapply the documented adaptations. Do not use the
upstream skill installer/updater to replace this modified bundle. Update the
revision and imported paths in `sources.json` and this file; preserve license
notices and rerun the collection checks. Reassess CLI/service behavior before
loosening the active-agent rule or privacy/consent boundaries.
