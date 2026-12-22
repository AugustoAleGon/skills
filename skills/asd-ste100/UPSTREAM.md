# ASD-STE100 provenance

- Source: https://github.com/danyuchn/asd-ste100-skill
- Pinned commit: `d0840dcf1696a499e86b80a1f49af674b53f419c`
- Imported/adapted paths: `SKILL.md`, `examples/`, `references/`,
  `scripts/`, and `LICENSE`.
- License: MIT. Copyright (c) 2026 Dustin Yuchen Teng. See [LICENSE](LICENSE).
- Upstream has no separate NOTICE at this revision.

This is a modified standalone import in AugustoAleGon/skills.

## Local modifications

- Kept the upstream name `asd-ste100`; narrowed discovery to requested technical
  rewriting. Recorded upstream version `0.4.1` as `metadata.upstream-version`.
- Made resource links relative and clickable, and made linter invocation resolve
  from the installed skill directory instead of the consumer's working directory.
- Documented Python 3.10+, standard-library-only execution, heuristic findings,
  and the distinction between structural linting and meaning preservation.
- Corrected before/after examples: retain distinct actions, uncertainty,
  recommendation strength, and source claims. Removed added instructions and
  unsupported architecture claims. Corrected the examples' writing-rules link.
- Updated the linter and its expanded built-in self-tests from upstream,
  including its executable mode. Preserved the intentionally invalid edge-case
  fixture and the writing-rules reference.
- Retained the local Example D instead of the upstream replacement: both reject
  invented facts, while the local version also separates preserving source claims
  from endorsing them or performing factual editing.
- Kept the local one-meaning-per-word illustration: use the same verb for the
  same action, but do not equate inspecting something with confirming receipt.
  Adopted the upstream "Rule illustrations" label without claiming examples are
  official wording or dictionary-approved.
- Corrected upstream multiline code-span lookahead so headings, list items, and
  fenced blocks cannot hide later prose findings. Added collection-level public
  CLI regression tests for these boundaries and the accepted linter changes.
- Kept the standalone linter's block-boundary protection and public CLI tests
  while adopting the newer CommonMark/GitHub-aware inline-markup parsing.
- The newer linter parses a leading YAML front matter block and checks its
  `description` value as prose; other metadata remains excluded, and reported
  source line and column positions remain stable.
- Corrected description-key discovery to skip multiline quoted values of other
  metadata fields, including escaped quotes. Public CLI regressions cover false
  description keys and a genuine description following the quoted value.
- Omitted the repository README's upstream installation instructions. This
  collection uses the Skills CLI source documented in its root README.
- Added this provenance file; preserved the upstream MIT license unchanged.

## Update history

- Updated from `c5026c9e262e62bf8c500a46a195a92b2469765f` to
  `d0840dcf1696a499e86b80a1f49af674b53f419c`. Accepted cached regular verb
  inflection matching in `synonym-rotation` (dropped final `e`, consonant `y`
  to `i`, doubled final consonant excluding `begin`/`w`/`x`/`y`) and CommonMark
  fixes for blank list items, HTML blocks inside list items, and quotes left of
  outer list items, along with expanded built-in self-tests. Upstream adopted
  the prior local `list_stack.copy()` and `list_depth` restoration fixes;
  preserved the local multiline quoted-metadata guard in front-matter
  description discovery and added public CLI regression tests. No other
  imported files changed.
- Updated from `b390edb3521d5bc53f9cba0d4f2abfd7311464c7` to
  `c5026c9e262e62bf8c500a46a195a92b2469765f`. Accepted the Markdown list,
  block quote, HTML block, and code fence boundary fixes and expanded
  self-tests. Preserved the quoted-metadata guard and added public CLI tests
  that check finding positions and exit statuses. Adapted the quoted fence
  fix to copy the list stack with its quote depths: upstream's list slice
  discarded that metadata and could crash when the outer list resumed.
  When a fence ends a quoted child item, restore the parent's quote depth
  before measuring indentation so that code inside the fence stays masked.
  No other imported files changed.
- Updated from `d5caf54905eac776e9bb3a247be84153701ff4f8` to
  `b390edb3521d5bc53f9cba0d4f2abfd7311464c7`. Accepted the Markdown fixes for
  wrapped prose, lists and fences, code spans near tables, and autolinks. Also
  accepted filename exclusion from synonym rotation and clean CLI errors for
  invalid UTF-8 files. Preserved the quoted-metadata guard, added public CLI
  regressions, and clarified that STE-flavored rewriting does not disable lint
  rules unless the caller passes `--disable synonym-rotation` for that check.
  References, the edge-case fixture, and the MIT license remain unchanged.
- Updated from `d48bfca52a2424b7f17c0de1d718e0c3b9d8f223` to
  `d5caf54905eac776e9bb3a247be84153701ff4f8`. Accepted emphasis-aware sentence
  boundaries, GitHub autolink handling, inline HTML and list/fence parsing fixes,
  and expanded self-tests. Preserved the local multiline quoted-metadata guard
  in front-matter description discovery and its public CLI regressions. Added
  public CLI coverage for emphasis/autolinks, literal globs, and fences inside
  list items. Portable instructions, examples, references, and licensing remain
  unchanged; the upstream snapshot changed only `scripts/ste-lint.py`.
- Updated from `3944283c183eea13fe5bd902b572da3b4de8bf44` to
  `833810d3866645f579085aa76803541892bde692`.
  Accepted Markdown/frontmatter parsing fixes, modal-perfect detection, expanded
  self-tests, and cumulative repeated `--disable` flags. Portable metadata,
  relative links, corrected examples, and the MIT license remain unchanged.
- Updated from `833810d3866645f579085aa76803541892bde692` to
  `d48bfca52a2424b7f17c0de1d718e0c3b9d8f223`. Accepted CommonMark/GitHub-aware
  handling for inline links, code spans, HTML markup, block containers, lists,
  and paragraph boundaries, plus parsing description prose from YAML front
  matter. Kept the local Example D and all portable skill instructions,
  examples, references, and licensing unchanged; the upstream snapshot changed
  only `scripts/ste-lint.py`.

## Verification and limits

Run `python3 skills/asd-ste100/scripts/ste-lint.py --selftest` from the collection
root. Running the linter on `examples/linter-edge-cases.md` must exit 1 and report
exactly two `dangling-conjunction` findings. A nonzero exit for that fixture is
expected. Other examples intentionally contain prose that violates lint rules.

The skill does not bundle ASD's official dictionary or standard. It does not
certify STE compliance. The linter does not prove that a rewrite preserves
meaning, and synonym findings require contextual review.

Collection tests cover packaging and Skills CLI installation for Claude Code,
Codex, and Cursor. They do not establish real rewriting behavior in each host.

## Updating

Use the collection maintenance workflow against the pinned root paths. Preserve
the example corrections, portable metadata, relative links, and license. Update
this file and `sources.json` together, then run collection and linter checks.
