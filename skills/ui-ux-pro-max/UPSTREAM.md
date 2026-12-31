# Upstream provenance

- Repository: <https://github.com/nextlevelbuilder/ui-ux-pro-max-skill>
- Revision: `c5bf3c9aa812be584b444577f8699df2a906097e`
- Imported paths: `.claude/skills/ui-ux-pro-max/**`, repository-root `LICENSE`
- License: MIT; the upstream root `LICENSE` is included as `LICENSE`.

## Local adaptations

- Retained the upstream search engine, local datasets, references, fixtures, and tests from `.claude/skills/ui-ux-pro-max` as one self-contained bundle.
- Updated `SKILL.md` to invoke `scripts/search.py` from the absolute directory containing the loaded `SKILL.md`, with a quoted placeholder that supports spaces. Removed the Claude-specific `CLAUDE_PLUGIN_ROOT` assumption; no installer, user-home path, or project working-directory assumption is required.
- Narrowed skill discovery so this reference supplements an existing design system and component workflow (including 21st UI) rather than replacing them. Dedicated UX audits remain outside this reference; use dedicated UX-audit tooling if available.
- Preserve normalized whitespace in `scripts/design_system.py` and normalized line endings in `data/styles.csv`.
- Keep plain design-system JSON output compatible with the prior CLI. Token and preview metadata appears only when requested; `ui_direction` appears only with `--ui-direction`. Keep pattern derivation and dial-conflict details internal to generation and rendered guidance. Require explicit authorization for project-file persistence and for overwriting with `--force`; a standalone preview normally writes to a temp file.
- Unlike upstream, persist requested token and preview files only as a set with their newly written Master. An existing Master or a requested sidecar blocks writing the set unless `--force` was supplied. A run without sidecars still allows a new page override beside an existing Master.

## Upstream repository-only tests omitted

The following upstream tests or cases depend on repository-level tools absent from `.claude/skills/ui-ux-pro-max`. Runtime CLI portability is covered locally by `tests/test_ui_ux_pro_max.py`.

- `scripts/tests/test_catalog_refresh.py` — invokes repository-root `scripts/refresh-google-fonts.py` and `scripts/refresh-icon-catalog.py` to test offline catalog-generation pipelines.
- `scripts/tests/test_catalog_summary_line_endings.py` — imports repository-root `scripts/generate-catalog-summary.py` and checks generated snapshot hashes.
- `scripts/tests/test_relevance_evaluator.py` — imports repository-root `scripts/evaluate-relevance.py` and tests relevance-evaluation metrics and fixtures.
- `scripts/tests/test_skill_script_paths.py` — scans both repository-wide `.claude/skills` and `cli/assets/skills` trees and depends on the root catalog-summary generator; it is an asset-packaging check, not a runtime CLI test.
- The Node round-trip in `scripts/tests/test_design_system_tokens.py` — depends on the repository-only `cli/assets/skills/design-system/scripts/generate-tokens.cjs`. Retain the standalone token export, persistence, and CLI checks.

## Update history

### 2026-12-31 — `c5bf3c9aa812be584b444577f8699df2a906097e`

Reviewed the upstream changes from `1752d28c14474ef8e2240e8732898e0fe8de7c71` and imported:

- Missing/unreadable required data-file hardening (`DataFileError` and `_read_csv_rows` in `design_system.py`, `exit_with_error` and non-zero exit handling in `search.py` for domain, stack, and `--design-system` text/JSON modes), plus `scripts/tests/test_missing_data_files.py`.
- Search and catalog fixes: everyday local-business and store/pharmacy keywords in `products.csv` plus `"drug store"` / `"medical store"` synonyms in `core.py`, `供电商`/`供電商` lookbehind fix so power-supplier queries do not match e-commerce, 3-digit CSS shorthand hex color lookup (`#abc` -> `#aabbcc`), and BCP 47 explicit Chinese script precedence (`zh-Hans-TW`, `zh-Hant-CN`) in `design_system.py`.
- Stack freshness updates: React Server Components security floor raised to `19.2.9+` / `19.3.1+` (CVE-2026-126187) in `data/stacks/react.csv` and Three.js raycaster/touch NDC offset using `canvas.getBoundingClientRect()` in `data/stacks/threejs.csv`, plus matching bundled unit tests.

Preserved the existing local CLI JSON shape, Master/sidecar persistence safeguards, and standalone `unittest` invocation docs. Did not import the `scripts/tests/fixtures/relevance-thresholds.json` runtime fingerprint update because the repository-only relevance evaluator is not shipped here.

### 2026-12-22 — `1752d28c14474ef8e2240e8732898e0fe8de7c71`

Reviewed the upstream changes from `425e9b04ff3f37abb03b75401cb1861e521681fa` and imported:

- Nuxt UI 4.13.3 stack guidance (updated applicability and security advisory plus 9 new rows covering `UToggle`, `UToggleGroup`, `useToast().promise`, `UChatPrompt` file attachments and streaming queue, `ui.eslint`, `UCommandPalette` `ignoreFilter`, built-in `aria-busy`/`aria-expanded`, and `UChatAttachment`), refreshed `catalog-summary.json` (`stackGuidelines: 1355`), and two updated SwiftUI Apple documentation links.
- Brazilian Portuguese product/UI search aliases (accented and unaccented) in `core.py` and the `_style_identity` tie-breaking fix so equally specific styles stay ambiguous instead of picking by ID order.
- Unicode-preserving, UTF-8 byte-bounded `safe_slug` in `design_system.py` so non-ASCII project and page names (including combining marks) produce distinct, safe slugs instead of collapsing to `"default"`.
- Query Contract item 3 clarification in `SKILL.md` (for a component bug in a known stack, run `--domain` first, then `--stack`), plus the matching `test_core.py`, `test_web_stack_freshness.py`, `test_persist_slug.py`, and `test_portuguese_search_aliases.py` unit tests.

Adapted `scripts/tests/test_query_contract_order.py` into a standalone `unittest` check against the bundled `SKILL.md` instead of probing upstream's repository-only `src/ui-ux-pro-max/templates/base/skill-content.md`. Preserved the existing local CLI JSON shape, Master/sidecar persistence safeguards, and standalone invocation paths. Did not import the `scripts/tests/fixtures/relevance-thresholds.json` runtime fingerprint update because the repository-only relevance evaluator is not shipped here.

### 2026-12-15 — `425e9b04ff3f37abb03b75401cb1861e521681fa`

Reviewed the upstream changes from `dc798091282c826f85948d65968ac75492e62b9d` and imported:

- Preview locale normalization for underscore/whitespace language tags (such as `ar_SA` and whitespace-only values) in `design_system.py` and `preview.py`.
- Bounded `safe_slug` length (`MAX_SLUG_LENGTH = 80`) with a deterministic SHA-1 suffix so long project and page names remain distinct and writable across filesystems.
- Stricter CLI validation in `search.py` rejecting `--page` without `--persist` and rejecting `--output-dir` or `--force` without `--persist` or `--preview`.
- Updated Adobe Spectrum (`spectrum.adobe.com`) provenance/validator host and Three.js manual links (`#installation`, `#color-management`), plus matching bundled unit tests.

Preserved the existing local CLI JSON shape, Master/sidecar persistence safeguards, and standalone test suite. Did not import the `scripts/tests/fixtures/relevance-thresholds.json` runtime fingerprint update because the repository-only relevance evaluator is not shipped here.

### 2026-12-13 — `dc798091282c826f85948d65968ac75492e62b9d`

Reviewed the upstream changes from `8dcc92c1970fa40d204dcdcce42bda9862371501` and imported:

- Chinese and Japanese search aliases, Chinese script-aware preview locale and typography, independent preview chrome direction, and display-width-aware terminal output.
- Dense/internal app-shell recommendations, explicit light-theme handling, word-boundary matching for page overrides, and RTL filtering that does not discard lower-ranked compatible results.
- CLI option validation, preview font-name filtering, reference navigation, and two Compose documentation URL updates.

Preserved the existing CLI JSON shape for invocations without new options, the nonpersistent defaults, and the Master/sidecar preflight. Adapted the font-name test to check allowed output and the page-type test to use the existing portable CLI suite. Kept the standalone `unittest` runner and did not import the relevance-evaluator fingerprint update; the repository-only evaluator is not shipped here.

### 2026-11-30 — `8dcc92c1970fa40d204dcdcce42bda9862371501`

Reviewed the upstream changes from `4f2dbb67e64969a9a30ab00742f2d55d66ddec2b` and imported:

- PySide6/QSS stack data and routing, two map product profiles and palettes, map and form UX guidance, ambient motion presets, and the matching validation and provenance data.
- Exact hex palette lookup, Arabic search synonyms, and optional locale-aware design previews.
- Token JSON/CSS exports and HTML previews, with standalone output paths and safeguards for existing Master and sidecar files. Opening a preview can request Google Fonts.

Kept the local IME test and quick-reference ordering. Adapted form and map reference tests to inspect the bundled reference instead of repository templates. Did not import changes to the relevance-evaluator benchmark fixtures or the repository-only tests above.

### 2026-11-09 — `4f2dbb67e64969a9a30ab00742f2d55d66ddec2b`

Reviewed the upstream changes from `713eef51b04efc98d6fa565323b495f7c9c89fd4` and applied the compatible additions:

- Added the Apple Native Experience style row, its provenance record, and the matching active/searchable catalog counts. It is guidance for platform-aware interfaces, not a requirement to use Liquid Glass or blur.
- Added the IME Composition Enter UX guideline and provenance record, refreshed the UX count, and linked its search ID from the quick reference. The legacy `keyCode === 229` fallback remains scoped to custom web Enter shortcuts.
- Updated standalone search guidance and tests for both additions. The IME tests exercise the published CSV JavaScript example and local quick-reference entry; they do not depend on upstream repository-level docs or install tooling.

The upstream `test_ime_composition.py` repository-doc probe was adapted to inspect the bundled quick reference directly. Repository-only test modules and upstream-only relevance fingerprint fixture changes were not imported; they do not ship with this standalone bundle or validate these new skill behaviors. Existing standalone search paths, local adaptations, and persistence safeguards remain unchanged.
