# CFA Quick-Read Series — Shared Card Style Guide

This is the cross-cutting authoring standard for every distilled knowledge
card under `.claude/knowledge/<NN>_*/<card>.md`. Each per-topic guide
(`.claude/knowledge/<NN>_*/_style_guide.md`) MUST declare
`Extends: ../_style_guide_common.md` in its preamble and may add
topic-specific exemplars, banned spans, and additional rules. Per-topic
overrides go in a structured `## Overrides` table with columns
`Rule ID | Override Text | Rationale`.

Each cross-cutting rule below carries a stable `Rule ID:` so per-topic
guides can override or extend it without ambiguity. The linter
(`scripts/kb/lint_cards.py --check-style-guide`) reads these IDs:

- `STYLE-001` — required subsection missing in this shared guide.
- `STYLE-002` — a per-topic `_style_guide.md` lacks the `Extends:`
  declaration.
- `STYLE-003` — a per-topic `## Overrides` table references an unknown
  shared rule ID, OR an override row's rationale is empty.

The diagnostic-code surface is documented in `lint_cards.py` and
catalogued in `_corpus_planning/06_rule_registry.md` (AC-18).

## Rigor Density Ceiling

A card has at most **one** intuition pass at the top, **one** rigorous
definition section, and **one** mathematical-reasoning section. The
math section's ceiling is "what the cited source proves or asserts":
authors may restate, derive within the source's own rigor, and label
asymptotics, but must not invent proofs the source does not give
(Critical Rule 6 in `CLAUDE.md`).

Each card targets 90–180 lines. Going past 220 lines is a signal to
split the topic into two cards along the natural dependency boundary
documented in the per-topic `_dependency_order.md`.

Rule ID: RULE-RIGOR-DENSITY
Rule ID: RULE-CARD-LENGTH
Rule ID: RULE-MATH-RIGOR

## ASCII Diagram Complexity

- One to two ASCII diagrams per card. Three or more requires explicit
  justification.
- Every diagram line must be at most **80 columns** including leading
  whitespace. The linter enforces this against both
  `_diagram_primitives.md` and card body diagrams (PRIM-001 / PRIM-003).
- Diagrams that visually duplicate a primitive in
  `_diagram_primitives.md` must carry the instantiation comment as the
  first line inside the code fence:

      <!-- primitive: <name> source: _diagram_primitives.md -->

  The linter compares the whitespace-normalized SHA256 of the diagram
  body to the canonical primitive (PRIM-002 / PRIM-005). Drift between
  an instantiation and the primitive is a hard error.
- Decision trees, T-accounts, parity overlays, payoff curves, and
  cash-flow ladders are first-class diagrams. Avoid bar-chart-style
  ASCII art that can only be read at a single zoom level.
- **No image diagrams of any kind** (PIL, matplotlib, mermaid,
  plantuml, graphviz, dot, d2, kroki, vega, vegalite). ASCII-only per
  Critical Rule 3 in `CLAUDE.md`. The linter rejects banned fence
  languages via PRIM-006.

Rule ID: RULE-ASCII-WIDTH
Rule ID: RULE-ASCII-PRIMITIVES
Rule ID: RULE-DIAGRAM-ASCII-ONLY

## Citation Density Rule

Every non-heading, non-formula, non-`See Also`, non-`Escalate to Raw
When` paragraph or list item in a `deliverable-ready: true` card MUST
end with one of:

- an inline `**Source:** <author> (<year>) §<section> pp.<N-M>` line
  (or its CFA-volume-disambiguated variant), or
- a footnote marker `[^src1]` resolved later in the card, or
- an anchored relative-path link of the form
  `(./<other-card>.md#section)` resolving to a section that itself
  carries a `**Source:**` line (transitive evidence, Round 9).

The linter enforces this as DENS-001. List items count individually:
introducing a list with a `**Source:**`-bearing lead paragraph does
NOT license uncited bullets.

Multi-line formula displays count as formula-only paragraphs and are
not subject to DENS-001 in isolation, but the paragraph that
introduces the formula must itself carry a citation.

The combined CFA L1 PDF requires `Vol.<N>/pp.<P-Q>` qualification per
AC-2.1 (linter code CITE-005). A bare `pp.123-145` against
`CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` is rejected.

Rule ID: RULE-CITE-TAIL
Rule ID: RULE-CITE-CFA-VOL

## Prohibited Patterns

- **Worked numerical examples** of the form `Example 1: ...`, `Suppose
  coupon = 5%, price = 95.50, n = 10 years`, `Compute YTM = ...`. The
  linter flags as NUM-001 / NUM-002 (Critical Rule 1 in `CLAUDE.md`).
- **Multi-line arithmetic blocks** of three or more consecutive lines
  containing both operators (`+ − × ÷ * /`) and numerals (NUM-002).
- **Image diagrams** of any kind — see ASCII Diagram Complexity above.
- **Any EPUB citation** in `Primary raw source:`, `Supporting sources:`,
  or card body — DEC-2 EPUB-blacklist; linter codes EPUB-001 /
  EPUB-002 / EPUB-003 with defense-in-depth in the manifest builder.
- **Undisambiguated combined-CFA-PDF citations** (CITE-005 above).
- **LLM-generated math proofs** the source does not contain.
  Paraphrase what the source proves; assert and label what the source
  merely asserts (Critical Rule 6).
- **Future-card markdown links to files that don't exist.** Either
  reference future cards as plain text (no link) or stub the file
  with frontmatter and a TODO body before linking.
- **Unresolved `[UNCITED — verify]` placeholders at AC closure.**
  The token is permitted during card drafting under DEC-8 RESOLVED
  (bounded source-acquisition debt) but must be removed before
  AC-23 / AC-26 (and parallel AC-30 / AC-31) closure. The linter
  emits CITE-013 as a WARNING by default; closure-time invocations
  use `--strict`, which converts WARNING-severity diagnostics to
  ERROR for both card lint and `--check-document` paths.

Rule ID: RULE-NUM-NO-WORKED-EXAMPLE
Rule ID: RULE-NUM-NO-MULTILINE-ARITHMETIC
Rule ID: RULE-EPUB-BLACKLIST
Rule ID: RULE-FUTURE-CARD-LINKS
Rule ID: RULE-PLACEHOLDER-CLOSURE
Rule ID: RULE-ROLE-MAP-COVERAGE

## Positive Exemplar

The shared guide names a class of card-shape rather than a specific
instance — per-topic guides (e.g.
`.claude/knowledge/08_convertible_bonds/_style_guide.md`) reference
the topic-specific exemplar that demonstrates the cross-cutting rules.
A well-shaped card (per the shared rules above) hits these markers:
single intuition pass, single rigorous definition, math at the
source's rigor only, one or two ASCII diagrams within 80 columns,
every paragraph carrying citation evidence, no worked numerical
example.

## Negative Exemplar

A poorly-shaped card multiplies intuition passes, paraphrases proofs
the source does not give, exceeds 80 columns in diagrams, or has
paragraphs without citation evidence. Concrete instances live in
per-topic guides; the shared guide enumerates the failure pattern.
