# Diagram Design provenance

- Source: https://github.com/cathrynlavery/diagram-design
- Pinned commit: `faa9d4fdd6a57736fa5061c33e97e0e6ce86b16f`.
- Previous pin: `70eafe3b5ab4637a3a6fb6a18b5dc1d4f961c3bc`.
- Imported paths: `skills/diagram-design/`, repository-root `LICENSE`, and
  `THIRD_PARTY_LICENSES.md`.
- License: MIT, copyright (c) 2025 Cathryn Lavery. See [LICENSE](LICENSE).
  Retained [third-party notices](THIRD_PARTY_LICENSES.md) describe the icon sources
  and their separate licenses and trademarks. Their upstream repository paths are
  attribution context, not dependencies on files in this collection.

## Local adaptations

- Adopted the **Route strip** and **Context map** semantic patterns, the
  **Punch card** Unit Grid variant, the **Diagrams of a codebase** evidence-and-
  claims-ledger procedure, and their nine gallery examples (`example-architecture-context-map*`,
  `example-punch-card*`, `example-timeline-route-strip*`) plus updated gallery
  index and Git graph / Schedule network / template fixes. Extracted the
  visual-type guide (`references/visual-type-guide.md`) and drawing checklist
  (`references/drawing-checklist.md`) from `SKILL.md` while keeping our
  standalone installation, preview authorization, and omitted issue-reporting
  decisions (omitting `references/reporting.md` and `scripts/report_issue.py`).
- Adopted opt-in Simplified Chinese webfont guidance and `export_svg.py`
  hardening (live Google Fonts `<link>` detection, SC `@import`, 16 MiB cap,
  unclosed-markup and active-SVG-element refusals, symlink/overwrite guards,
  single-pass ID selector retargeting, and UTF-8 stdio), `export_png.py` /
  `export_pdf.py` Chromium sandboxed-first launch with resolver blocking,
  request allowlist, proxy font fetching, and `--channel` selection (plus
  matching `references/doctor.md` channel probing), `self_check.py`
  namespace-aware unsafe element/attribute and linear CSS checks, and
  linear-time / security hardening in `drawio_extract.py`, `mermaid_extract.py`
  (preserving missing-closing-bracket rejection and legacy unselected block
  summaries), `plantuml_extract.py`, and `verify_problem_investigation.py`.
- Added Packet structure and Procedure chart types and gallery examples,
  Problem-investigation decomposition and its packaged checker, interactive
  topology with a single pinned controller, and the Blueprint, Mono-print, and
  Graphite profile presets. Ten standalone Python helpers are bundled.
- Added Mermaid Git graph, class diagram, and Sankey extraction, including their
  distinct IR fields without replacing the JSON shape for existing grammars.
  Adopted the compressed draw.io diagnostic, Excalidraw connector bounds,
  PlantUML graph-analysis fixes (including parallel undirected associations and
  undirected self-loops), Unicode-only SVG filename support, intrinsic `width`/
  `height` derivation from `viewBox` on unsized standalone SVG exports, and the
  improved static geometry and HTML checks (including inline CSS, inherited
  connector markers, and free-standing / paper-masked text collision detection
  against neighbouring node boxes and same-line siblings).
- Adopted the long-lane repeating swimlane watermark guidance and gallery
  example (`assets/example-swimlane-long.html`), fixed `CREATE` label placement
  in the state-machine examples, aligned the `balanced` import detail budget to
  `≤9` nodes / `≤12` edges, adopted the requested all-sans brand-match
  typography exception across `SKILL.md` and style/preset/onboarding references,
  and updated `profiles.md` and `onboarding.md` for `default.md` refresh and
  manual token mapping onto existing rows.
- Added installation-root path resolution, standalone invocation, dependency,
  browser-input safety, and network/offline guidance to the entry point.
  Omitted the upstream "Two script locations" intro naming 12 helpers (which
  includes omitted `report_issue.py` and `mcp_server.py`) in favor of the
  existing standalone installation section documenting the ten bundled helpers.
- Qualified upstream repository-only checks (using `<repo-root>/scripts/...`
  where shown), including the Packet structure, Procedure chart, and contrast
  validators. Documented the packaged checks, schema, and manual verification
  instead.
- Kept preview and export independent of plugin commands. Both require trusted
  input and authorization for network requests; Playwright and Chromium remain
  optional. Kept the existing PDF implementation and its preflight; the upstream
  change to browser-only SVG isolation was not imported without rendering
  verification. The CLI can show help and reject invalid input without
  Playwright and refuses output that would overwrite the source HTML.
- Rejected quadrant points missing a closing bracket. Retained legacy Markdown
  summaries for unselected Mermaid blocks instead of the upstream
  `not selected` format, without reparsing blocks already selected.
- Omitted repository plugin registrations, commands, hooks, website,
  maintainer tooling, the MCP server (`scripts/mcp_server.py`), and GitHub
  issue reporting (`references/reporting.md`, `scripts/report_issue.py`,
  including upstream's `--check-duplicates` opt-in change). Kept standalone
  doctor guidance (adding `--channel` probing) instead of adding marketplace,
  Pi pinning, or organization-mirror setup. No dependency installation or host
  configuration occurs when importing this skill.
- Preserved onboarding consent, profile handling, and the installed-skill
  diagnostic mode. Unattended runs may use the default only when the
  first-run gate would ask; they disclose it and do not write settings.

## Verification and limits

Collection tests cover provenance, local reference containment, real Skills CLI
installation, representative static self-checks and geometry diagnostics,
Mermaid grammars and legacy output, draw.io and Excalidraw extraction,
PlantUML analysis, standalone SVG export, and dependency-free PDF CLI
preflight. Python syntax validation covers the bundled helpers. These checks
do not establish browser rendering, interactive behavior, PNG/PDF generation,
profile persistence, full host workflow, or all import-format coverage.
The upstream-only maintainer checks are not bundled.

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
