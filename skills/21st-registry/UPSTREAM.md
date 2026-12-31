# 21st-registry provenance

- Source: https://github.com/21st-dev/skill
- Pinned commit: `1e6ac76b9a2f70eacda541bf017c5ac8cffa6ac2` (no upstream file changes in `skills/21st-registry/` since `b4a32b12f7ed89c510b64e2eb67ada97ce0d2b83`)
- Imported/adapted paths: `skills/21st-registry/` and root `LICENSE`.
- License: Apache-2.0. Copyright 2026 21st.dev. See [LICENSE](LICENSE).
- Upstream has no separate NOTICE file at this revision.

This is a modified standalone skill in AugustoAleGon/skills, not the official
21st skill pack. Changes are recorded here as the modification notice.

## Local modifications

- Omitted the MCP publishing fallback and host-specific default publish prompt.
  Keep local preparation independent of accounts and require explicit authorization
  for supported remote operations. Retained the reviewed CLI 1.17.1 search workflow
  and standalone catalog guidance rather than assuming newer `find` syntax, and
  kept the companion `21st` skill optional. Component publishing remains excluded.

- Split long procedures into references/components.md and references/management.md. Kept local component/demo preparation, controls, semantic token guidance, inventory, theme/template publishing, metadata/catalog/profile/team management. Excluded remote component publishing, Studio checkout, and Studio rendering because additional model use in automatic media could not be ruled out from the reviewed client/docs. Removed host setup and hosted-generation dependencies; preserved mutation scope and stable identifiers.
- Added an active-agent/current-model rule independent of account AI access;
  no provider selection, model switch, extra AI subscription, named agent, or
  plugin is required. This does not configure or enforce host runtime settings.
- Made the bundle independently usable, with portable frontmatter and relative
  resources. Sibling skill suggestions are optional.
- Added this provenance file and an unchanged copy of the upstream license.

## Compatibility evidence and limits

The review inspected the published `@21st-dev/cli` 1.17.1 npm artifact and
https://help.21st.dev/cli/design-runtime, https://help.21st.dev/cli/find, and
https://help.21st.dev/cli/publish. The CLI is a separate runtime dependency;
its code is not vendored into this skill. The inspected tarball integrity was
`sha512-Wx/sXQZ37pm0VAS+ll1ZkNtbn+dqy/KJbtDHjwvsdejvMaP7GNjliIrvHKDWfxBTN030Uonuzt3aDIq+aLsGdQ==`.

Design-context extraction and source-review analysis are local code. Review
includes telemetry handling, and context-aware search transmits design context.
Catalog and management operations use the remote service; we do not claim to
have audited its server internals. In particular, a supplied component cover
does not prove that Studio's automatic media pipeline avoids additional models.

Packaging/install checks are separate from real tasks executed inside a host.
No end-to-end host runtime or authenticated publishing coverage is implied.

## Updating

Fetch a desired upstream revision into a temporary directory, inspect changes
in the imported paths, and reapply the documented adaptations. Do not use the
upstream skill installer/updater to replace this modified bundle. Update the
revision and imported paths in `sources.json` and this file; preserve license
notices and rerun the collection checks. Reassess CLI/service behavior before
loosening the active-agent rule or remote component limitation.
