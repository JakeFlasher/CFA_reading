# Documented-Rule Registry — CFA Quick-Read Series

This registry is the **machine-checkable source of truth** for every
rule that has been promoted from prose (in `_style_guide_common.md`,
per-topic `_style_guide.md`, `SKILL.md`, or `CLAUDE.md`) to a project
contract. The registry only verifies its OWN consistency; full prose
coverage of those documents remains a human-review responsibility.

`scripts/kb/check_rule_registry.py` validates this file:

- Every `Rule ID:` declared in `.claude/knowledge/_style_guide_common.md`
  has at least one row here.
- Every `automatic` row names a diagnostic code that exists in
  `scripts/kb/lint_cards.py` (resolved by grepping for the
  `"<code>"` token).
- Every `human-review-only` row carries a non-empty rationale.
- Table shape and column count are consistent.

The cadence is "every Codex AGREE/COMPLETE closure round AND once per
RLCR review-phase round" (DEC-10 RESOLVED). A review-phase audit may
record `no rule changes` when no documented rule changed.

## Registry

| Rule ID | Source | Enforcement | Diagnostic Code | Rationale | Last Audit |
|---------|--------|-------------|-----------------|-----------|------------|
| RULE-RIGOR-DENSITY | _style_guide_common.md#Rigor Density Ceiling | human-review-only | - | The "single intuition / single definition / single math section" structural property is not currently validated by a deterministic check; SEC-001 and SEC-002 enforce required sections and ordering, but not single-instance count. | round-5 |
| RULE-CARD-LENGTH | _style_guide_common.md#Rigor Density Ceiling | human-review-only | - | The 90-180 line target and 220-line split trigger are soft signals about content density, not hard contracts. Reviewers spot-check during card calibration; no deterministic gate. | round-5 |
| RULE-MATH-RIGOR | _style_guide_common.md#Rigor Density Ceiling | human-review-only | - | The broader rule "do not invent proofs the source does not give" requires reading the cited source; it cannot be reduced to a regex. NUM-001 and NUM-002 catch the worked-numerical-example surface; the deeper rigor judgment is reviewer-side. | round-5 |
| RULE-ASCII-WIDTH | _style_guide_common.md#ASCII Diagram Complexity | automatic | PRIM-001 | - | round-5 |
| RULE-ASCII-PRIMITIVES | _style_guide_common.md#ASCII Diagram Complexity | automatic | PRIM-002 | - | round-5 |
| RULE-ASCII-PRIMITIVES | _style_guide_common.md#ASCII Diagram Complexity | automatic | PRIM-005 | - | round-5 |
| RULE-DIAGRAM-ASCII-ONLY | _style_guide_common.md#ASCII Diagram Complexity | automatic | PRIM-006 | - | round-5 |
| RULE-CITE-TAIL | _style_guide_common.md#Citation Density Rule | automatic | DENS-001 | - | round-5 |
| RULE-CITE-CFA-VOL | _style_guide_common.md#Citation Density Rule | automatic | CITE-005 | - | round-5 |
| RULE-NUM-NO-WORKED-EXAMPLE | _style_guide_common.md#Prohibited Patterns | automatic | NUM-001 | - | round-5 |
| RULE-NUM-NO-MULTILINE-ARITHMETIC | _style_guide_common.md#Prohibited Patterns | automatic | NUM-002 | - | round-5 |
| RULE-EPUB-BLACKLIST | _style_guide_common.md#Prohibited Patterns | automatic | EPUB-001 | - | round-5 |
| RULE-EPUB-BLACKLIST | _style_guide_common.md#Prohibited Patterns | automatic | EPUB-002 | - | round-5 |
| RULE-EPUB-BLACKLIST | _style_guide_common.md#Prohibited Patterns | automatic | EPUB-003 | - | round-5 |
| RULE-FUTURE-CARD-LINKS | _style_guide_common.md#Prohibited Patterns | automatic | DENS-001 | - | round-5 |
| RULE-PLACEHOLDER-CLOSURE | _style_guide_common.md#Prohibited Patterns | automatic | CITE-013 | - | round-5 |
| RULE-ROLE-MAP-COVERAGE | _source_role_map.md (per closed subcorpus) | automatic | SCOPE-001 | - | role-map-coverage-audit |
| RULE-ROLE-MAP-COVERAGE | _source_role_map.md (per closed subcorpus) | automatic | SCOPE-002 | - | role-map-coverage-audit |
| RULE-ROLE-MAP-COVERAGE | _source_role_map.md (per closed subcorpus) | automatic | SCOPE-003 | - | role-map-coverage-audit |

## Diagnostic-code provenance notes

- `DENS-001` covers both the "every paragraph ends with citation
  evidence" rule (RULE-CITE-TAIL) and the "anchored relative-path
  links must resolve to existing files with target headings and
  source markers" rule (RULE-FUTURE-CARD-LINKS, transitive-evidence).
  AC-16 extends DENS-001's link resolver to exempt sections
  (`## See Also`, `## Escalate to Raw When`); see Round-2 summary.
- `CITE-013` covers RULE-PLACEHOLDER-CLOSURE (added Round 5). The
  diagnostic emits at WARNING severity by default (drafting
  permitted under DEC-8 RESOLVED) and is promoted to ERROR by the
  `--strict` flag at AC-23 / AC-26 closure (and the parallel
  AC-30 / AC-31 paths). The strict promotion was originally only
  applied inside `lint_cards_path`; Round 6 lifted it to `main()`
  so all linter modes (`--check-document`, `--check-outline`,
  `--check-skills`, `--check-deps`, `--check-primitives`,
  `--check-style-guide`) honor the flag uniformly.
- `EPUB-*` codes form a defense-in-depth triple: EPUB-001 catches
  frontmatter EPUB citations, EPUB-002 catches body inline `.epub`
  matches, EPUB-003 catches author-year form references to
  blacklisted EPUBs (Maitland, 饕餮海/饕饕海, 攻守).
- `PRIM-002` / `PRIM-005` together enforce
  RULE-ASCII-PRIMITIVES because the instantiation-comment contract
  has two failure modes: missing instantiation comment and drift
  between declared and instantiation.

## Out of scope

Per-topic-only rules that exist in `08_convertible_bonds/_style_guide.md`
(e.g. the Hull `pp.602-615` ban → CITE-011, the Black-Scholes
assumption warning) are NOT required to appear in this registry.
The registry's coverage requirement is shared `Rule ID:` declarations.
Per-topic prose-only rules remain human-review responsibility.
