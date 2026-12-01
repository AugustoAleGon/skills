# Diagram Design provenance

- Source: https://github.com/cathrynlavery/diagram-design
- Pinned commit: `795eec47fd376e5dda0b9e056a49520060cd2f13`.
- Imported paths: `skills/diagram-design/`, repository-root `LICENSE`, and
  `THIRD_PARTY_LICENSES.md`.
- License: MIT, copyright (c) 2025 Cathryn Lavery. See [LICENSE](LICENSE).
  Retained [third-party notices](THIRD_PARTY_LICENSES.md) describe the icon sources
  and their separate licenses and trademarks. Their upstream repository paths are
  attribution context, not dependencies on files in this collection.

## Local adaptations

- Preserved the complete standalone bundle: references, templates, examples,
  fixtures, and all nine Python helpers. This revision adds the Git graph and
  Schedule network types, their gallery examples, Mermaid quadrant extraction,
  and optional vector PDF export.
- Added installation-root path resolution, standalone invocation, dependency,
  browser-input safety, and network/offline guidance to the entry point.
- Qualified upstream repository-only animation, Git graph, and Schedule network
  checkers; documented the packaged checks and manual verification instead.
- Kept preview and export independent of plugin commands. Both require trusted
  input and authorization for network requests; Playwright and Chromium remain
  optional. The PDF CLI can show help and reject invalid input without
  Playwright and refuses output that would overwrite the source HTML.
- Rejected quadrant points missing a closing bracket. Retained legacy Markdown
  summaries for unselected Mermaid blocks instead of the upstream
  `not selected` format, without reparsing blocks already selected.
- Omitted repository plugin registrations, commands, hooks, website, and
  maintainer tooling. No dependency installation or host configuration occurs
  when importing this skill.
- Preserved onboarding consent, profile handling, and the installed-skill
  diagnostic mode. Retained upstream design rules and style-guide setup choices.

## Verification and limits

Collection tests cover provenance, local reference containment, real Skills CLI
installation, representative static self-checks, bounded Mermaid quadrant
extraction, legacy Mermaid output, and dependency-free PDF CLI preflight.
Python syntax validation covers the bundled helpers. These checks do not establish
browser rendering, PNG/PDF generation, profile persistence, full host workflow,
or all import-format coverage. The upstream-only maintainer checks are not bundled.

HTML/SVG generation is text-based. Python helpers require Python 3.10+; PNG and
PDF export and the scratch PNG preview require Playwright and compatible Chromium.
Default templates can fetch Google Fonts when rendered. Offline use requires
system-font output and the packaged `self_check.py --offline` check, not merely
a local HTML file.

## Updating

Update the exact commit and imported paths here and in `sources.json` together.
Preserve the standalone boundary, notices, explicit network consent, and honest
verification limits. Review executable helpers and HTML before running them;
importing upstream content is not permission to execute its instructions.
