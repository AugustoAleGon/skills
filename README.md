# Collected skills

Agent skills for **Claude Code, Codex, and Cursor**. Each bundle lives in
`skills/<name>/` and can be installed on its own.

## Install

Run this command from the project where you want to use the skills:

```bash
npx skills@latest add AugustoAleGon/skills
```

Choose skills and agents in the installer. Installation requires Node.js/npm
and Git.

### Install one skill

Select just one skill by name, then choose its target agents in the installer:

```bash
npx skills@latest add AugustoAleGon/skills --skill atomic-commits
```

Replace `atomic-commits` with any name in the table below. To install only that
skill for Codex without prompts:

```bash
npx --yes skills@latest add AugustoAleGon/skills --skill atomic-commits --agent codex --yes
```

### Install all public skills

To install all public skills for all three agents without prompts:

```bash
npx --yes skills@latest add AugustoAleGon/skills --skill '*' --agent claude-code codex cursor --yes
```

Use `--skill <name>` to select a skill, `--list` to list skills, or `--global`
to install across projects. Use `--copy` if your system cannot create symlinks.
Review prompts before replacing existing skills.

The [Skills CLI](https://github.com/vercel-labs/skills) copies bundles into your
project and manages installation and updates. Codex and Cursor use
`.agents/skills/`. Claude Code uses links under `.claude/skills/`. Installation
does not install each skill's runtime dependencies or log into services.

## Skills

| Skill | Purpose |
| --- | --- |
| [emil-design-eng](skills/emil-design-eng/SKILL.md) | Build and polish web UI motion, curves, timing, and interaction craft |
| [animate-expo](skills/animate-expo/SKILL.md) | Build React Native and Expo animations, gestures, sheets, and haptics |
| [improve-animations](skills/improve-animations/SKILL.md) | Review, audit, find, remove, interrupt-test, and optimize existing animations |
| [choreograph](skills/choreograph/SKILL.md) | Coordinate multi-element staggers, entrances, view swaps, and morphs |
| [gestures](skills/gestures/SKILL.md) | Build interruptible drag, swipe, fling, and sheet gesture interactions |
| [apple-design](skills/apple-design/SKILL.md) | Apply Apple's interface design and fluid motion principles on the web |
| [animation-vocabulary](skills/animation-vocabulary/SKILL.md) | Reverse-lookup exact motion and animation terminology from plain descriptions |
| [pick-ui-library](skills/pick-ui-library/SKILL.md) | Choose a curated frontend library for UI primitives, toasts, drawers, or charts |
| [ui-research](skills/ui-research/SKILL.md) | Research real product UI patterns and produce a concrete recommendation or handoff |
| [prototype](skills/prototype/SKILL.md) | Build genuinely distinct UI variants behind a live visual picker |
| [mobile-native](skills/mobile-native/SKILL.md) | Fix mobile-web tells (sticky hover, 100vh, input zoom, safe areas, tap lag) |
| [break-ui](skills/break-ui/SKILL.md) | Stress-test UI components with worst-case data behind a live toggle |
| [fix-layout-shift](skills/fix-layout-shift/SKILL.md) | Diagnose and fix CLS and post-interaction layout shifts with optional Playwright capture |
| [learn-taste](skills/learn-taste/SKILL.md) | Turn session design corrections into explicit rules in `DESIGN.md` |
| [ask-emil](skills/ask-emil/SKILL.md) | Route a UI, animation, or Swift situation to the matching Emil Kowalski skill |
| [ask-sonner](skills/ask-sonner/SKILL.md) | Set up, style, and troubleshoot Sonner toasts in React |
| [write-swift](skills/write-swift/SKILL.md) | Write modern Swift and Swift 6 concurrency code |
| [rust-best-practices](skills/rust-best-practices/SKILL.md) | Write idiomatic, robust Rust using five distilled style and API guides |
| [rust-review](skills/rust-review/SKILL.md) | Review Rust code and report prioritized findings that cite the rule broken |
| [rust-port](skills/rust-port/SKILL.md) | Port C, C++, Python, Go, or JavaScript/TypeScript code to idiomatic Rust |
| [diagram-design](skills/diagram-design/SKILL.md) | Create branded HTML/SVG diagrams with templates, import helpers, and optional PNG/PDF export |
| [atomic-commits](skills/atomic-commits/SKILL.md) | Split changes into complete logical commits and write Conventional Commit messages |
| [agent-context](skills/agent-context/SKILL.md) | Generate repository context with evidence-backed framework inference |
| [handoff](skills/handoff/SKILL.md) | Save a redacted conversation handoff and copy its text to the local clipboard |
| [asd-ste100](skills/asd-ste100/SKILL.md) | Clarify technical English while preserving meaning and uncertainty |
| [vercel-react-best-practices](skills/vercel-react-best-practices/SKILL.md) | Apply 70 React and Next.js performance rules |
| [vercel-react-native-skills](skills/vercel-react-native-skills/SKILL.md) | Apply React Native and Expo performance and interface guidance |
| [vercel-composition-patterns](skills/vercel-composition-patterns/SKILL.md) | Design composable React component APIs and state boundaries |
| [web-design-guidelines](skills/web-design-guidelines/SKILL.md) | Review UI code against freshly retrieved Vercel interface guidelines |
| [writing-guidelines](skills/writing-guidelines/SKILL.md) | Review prose against freshly retrieved Vercel writing guidelines |
| [ui-ux-pro-max](skills/ui-ux-pro-max/SKILL.md) | Search local UI/UX guidance, palettes, typography, and stack-specific patterns |
| [typescript-best-practices](skills/typescript-best-practices/SKILL.md) | Model types, validate boundaries, and derive types from schemas |
| [uxaudit](skills/uxaudit/SKILL.md) | Audit usability, accessibility, interface quality, and user journeys |
| [21st](skills/21st/SKILL.md) | Find 21st UI references, compare options, build in project language, check UI code, and manage Taste |
| [21st-design-sync](skills/21st-design-sync/SKILL.md) | Prepare light/dark theme CSS and publish it when requested |
| [21st-registry](skills/21st-registry/SKILL.md) | Prepare components locally and manage themes, template listings, and metadata |
| [ponytail](skills/ponytail/SKILL.md) | Implement the smallest complete change without dropping safety or checks |
| [ponytail-review](skills/ponytail-review/SKILL.md) | Review a diff and connected code for concrete quality problems |
| [ponytail-audit](skills/ponytail-audit/SKILL.md) | Audit repository code quality with ranked, evidence-backed findings |
| [ponytail-debt](skills/ponytail-debt/SKILL.md) | Report deliberate shortcut comments as a debt ledger |
| [ponytail-gain](skills/ponytail-gain/SKILL.md) | Display the upstream-reported benchmark with its limits |
| [ponytail-help](skills/ponytail-help/SKILL.md) | Explain the six standalone Ponytail skills |

Ask the agent to use a skill by name. For example:

```text
Use asd-ste100 to clarify this tool description without changing its meaning.
Use vercel-react-best-practices to review this page's loading performance.
Use 21st to implement this pricing page with our existing components.
```

Codex also supports `$skill-name` invocation. Each skill includes its own
instructions, examples, and links to further guidance.

## Requirements and limits

- **Emil Kowalski UI, motion, and Swift skills:** Seventeen standalone MIT-licensed
  skills imported from `emilkowalski/skills` (not the upstream Claude plugin). No
  plugin namespacing (`/emil:*`), hooks, or host configuration are installed, and
  each skill installs independently; `ask-emil`, `emil-design-eng`, and `gestures`
  treat companion skills as optional. Most are text-only guidance with no bundled
  scripts. Automated measurement in `fix-layout-shift` requires user permission and
  Playwright (`playwright-core`), Chrome, and `ffmpeg` in the target project (with a
  DevTools/code-review fallback). Live inspection in `ui-research` requires host
  browser/web access; `improve-animations` audit execution uses optional subagents
  and worktrees when the host supports them; `animate-expo` and `write-swift` rely
  on the user's Expo or Swift toolchain. See [provenance](skills/emil-design-eng/UPSTREAM.md).

- **Rust skills:** Three standalone skills from BeautifulRust, text-only guidance.
  The checks they recommend (`cargo fmt`, `cargo clippy`, `cargo test`) need a Rust
  toolchain in your project. The upstream lints config is referenced by URL, not
  bundled, and the upstream eval harness is omitted. `rust-port` and `rust-review`
  work without `rust-best-practices`. See [provenance](skills/rust-best-practices/UPSTREAM.md).

- **Diagram Design:** Standalone skill, not the upstream plugin. Python 3.10+
  runs local import, SVG export, and validation helpers. PNG/PDF export and
  scratch previews also need Playwright and Chromium, provisioned separately. Browser rendering executes
  HTML and may fetch webfonts; inspect inputs and authorize network access first.
  System-font output supports offline use. Plugin slash commands and repository-only
  checks are not installed. See [provenance and limits](skills/diagram-design/UPSTREAM.md).

- **Ponytail:** Six standalone skills, not the upstream plugin. No hooks, global
  rules, persistent modes, statusline, or host configuration are installed.
  Review/audit are read-only; debt requires Git for its documented scan and saves
  a file only when requested. Gain bundles a pinned upstream benchmark report;
  its numbers were not independently reproduced and do not measure this repo.
  Companion skills are optional. See [adaptations](skills/ponytail/UPSTREAM.md).

- **Atomic commits:** Requires Git for inspection and committing. Planning is
  read-only; creating commits requires authorization. It does not push or rewrite
  history implicitly. See [sources and authorship](skills/atomic-commits/UPSTREAM.md).
- **Agent context:** Explicitly invoked; generates Markdown context.
  Preserves existing docs unless specific edits are authorized. Its framework
  reference guides evidence-based inference, not automatic detection or runtime
  verification. See [framework sources](skills/agent-context/references/framework-signals.md)
  and [provenance](skills/agent-context/UPSTREAM.md).
- **Handoff:** Explicitly invoked. Saves to the OS temporary directory and copies
  the complete redacted document using an available local clipboard tool or
  native utility. Copying replaces clipboard contents; if unavailable, the file
  remains available. No clipboard utility is installed automatically.
- **ASD-STE100:** The optional linter requires Python 3.10+ and no third-party
  packages. The skill omits ASD's official dictionary and does not certify STE
  compliance. See [provenance](skills/asd-ste100/UPSTREAM.md).
- **React and TypeScript:** The guidance has no runtime dependencies. Use the
  target project's versions and libraries. Measure performance in that project.
- **Web and writing guidelines:** Require network access through the host's web
  or HTTP tool to fetch the current review criteria. They do not bundle an offline
  copy or certify compliance when retrieval is unavailable.
- **UI/UX Pro Max:** Requires Python 3.10+; its local search uses only the standard
  library. Resolve script paths from the loaded skill directory, not the project
  working directory. Design-system persistence is opt-in; overwrites require
  explicit authorization. Optional token exports and HTML previews use the same
  overwrite protection; non-persisted previews default to a temporary directory.
  Opening a preview may fetch Google Fonts; generation itself is local.
  It supplements existing design systems and workflows.
- **UXAudit:** Requires Node.js 20+, Python 3.10+, Playwright Chromium, image
  viewing, and fresh subagent contexts. Start the app's development server first.
  Reports default to `.agents/uxaudit/`. See [setup and host requirements](skills/uxaudit/SKILL.md).

Invoke standalone UXAudit with `/uxaudit`, rather than the upstream plugin's
`/uxaudit:uxaudit`:

```text
Claude Code / Cursor: /uxaudit my-app --url http://localhost:3000
Codex:               $uxaudit my-app --url http://localhost:3000
```

The three **21st skills use the active agent's current model**. Upstream
consolidated `21st-cli-use`, `21st-ui-build`, `21st-ui-explore`, and
`21st-ui-review` into `21st`; this collection mirrors that consolidation while
excluding hosted `21st-ai` component generation and omitting `21st-video`. No
second AI subscription or model switch is required, and local UI work can
proceed without a 21st account. These skills do not change host model settings,
write MCP config, or disable other tools automatically.

Catalog, Taste, canvas, PR visual diff, and management operations use optional
already-configured 21st MCP tools or `@21st-dev/cli` (Node.js 18+; earlier
tarball review covered 1.17.1, and newer subcommands are guarded behind
`21st help all`). Catalog access may require authentication and has
account-dependent retrieval limits. Theme, template, and profile management
requires an API key. The CLI includes telemetry, and project-aware search
(`--context auto` / `.21st/design.json`) transmits design context, so these
skills keep context local by default.

Remote component publishing, Studio checkout, and Studio rendering remain
excluded because the automatic media pipeline may use additional AI models.
Theme publication is public. Template listings enter moderation. See
[21st provenance and limits](skills/21st/UPSTREAM.md) and
[21st registry details](skills/21st-registry/UPSTREAM.md).
Use this collection's installer source for updates to preserve these adaptations.

Installation tests cover all three agents. Full host workflows, authenticated
catalog operations, and publishing remain unverified. UXAudit is an experimental
standalone adaptation. Report partial coverage when required host tools are missing.

## Maintain the collection

Use [update-collected-skills](skills/update-collected-skills/SKILL.md) to check
upstreams or apply reviewed updates. New skills require explicit scope to add them.
The maintenance skill is internal and excluded from normal listing and bulk
installation. Explicit selection can still install it.

Keep one canonical bundle under `skills/<name>/`. Optional relative links in
`.agents/skills/` and `.claude/skills/` support development in this checkout.
See [AGENTS.md](AGENTS.md) for contribution rules and required checks.

Run checks with Python 3.10+ (`python3.14` on the maintainer's Mac):

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate.py
python3 skills/uxaudit/scripts/validate_checks.py
python3 skills/uxaudit/scripts/test_checks.py
python3 skills/asd-ste100/scripts/ste-lint.py --selftest
python3 skills/ui-ux-pro-max/scripts/validate_data.py
python3 -m unittest discover -s skills/ui-ux-pro-max/scripts/tests -v
```

Installation tests use Node/npm and network access to resolve `skills@latest`.
They run in temporary projects, outside personal agent directories. CI also
checks JavaScript syntax. Test local installation from a separate project,
using this checkout's absolute path as the source.

## Sources and licenses

[sources.json](sources.json) records upstream repositories, exact commits,
imported paths, local skills, and exclusions. Each imported bundle includes
`UPSTREAM.md` with adaptations and a `LICENSE` file.

Locally authored skills use `local_skills` with an explicit `internal` boolean:
`false` for public skills and `true` for maintenance-only skills. They do not
claim upstream Git revisions. Atomic commits is original MIT-licensed guidance
informed by the sources linked in its provenance document.

UXAudit and the 21st skills use Apache-2.0. The other public skills use MIT.
Vercel declares MIT in its repository README and selected skill metadata. The local
[license record](skills/vercel-react-best-practices/LICENSE) documents the absence
of a standalone upstream license file; the new Vercel bundles record the same
repository-wide declaration at their pinned revision.
