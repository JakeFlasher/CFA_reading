# Fixed-Income & Credit Card Style Guide

Extends: ../_style_guide_common.md

This guide is the per-topic authoring standard for
`.claude/knowledge/06_fixed_income_and_credit/*.md`. Cross-cutting
rules (rigor density, ASCII diagram complexity, citation density,
prohibited patterns) live in the shared guide referenced above.
This file carries 06-specific additions:

- the Crepey-in-06 boundary placement (per DEC-12 RESOLVED);
- the Tuckman/Fabozzi placeholder discipline (per DEC-8 RESOLVED
  and Codex Round-5 source-coverage review);
- CFA Relevance hint guidance for 06 cards;
- positive / negative exemplars (populated as cards land in
  AC-22+; empty as of Round 7).

## Topic-specific additions

### Counterparty risk / CDS / XVA placement (DEC-12)

Per DEC-12 RESOLVED, counterparty-risk, CDS, and XVA
content lives in subcorpus 06 as credit-extension material
anchored on
`Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf`.
The placement keeps the credit-spread / default / CDS narrative
self-contained in 06 rather than splitting it across 07
(derivatives) and 11 (risk management).

When authoring CDS / XVA cards in 06:

- The card's `Out of scope:` field should explicitly cede
  derivative-mechanics content (option pricing, Greeks
  decomposition) to 07 when relevant; cede portfolio-level /
  regulatory / governance framing to 11.
- `Repo touchpoints:` should cross-link to 07 and 11 where
  relevant, even when those subcorpora have no cards yet
  (the linker resolves at lint time per AC-16, and the
  touchpoint becomes valid as 07 / 11 cards land).
- 08 already holds `cb-credit-spread-machinery.md`,
  `cb-default-and-recovery.md`, and CDS-adjacent content; 06
  CDS / credit-spread cards should use anchored
  cross-subcorpus links (per AC-16) to those when appropriate
  rather than duplicating content.

### Tuckman / Fabozzi placeholder discipline (DEC-8 + Codex Round-5)

Per DEC-8 RESOLVED, Tuckman and Fabozzi acquisition is
deferred. Codex's Round-5 source-coverage review identified a
narrow tier-3 gap: practitioner Treasury / yield-curve
construction, OAS, MBS analytics, curve-risk hedging, cash-bond
liquidity. Cards in those areas may use the
`[UNCITED — verify]` placeholder during drafting, bounded by:

- CITE-013 emits a WARNING for every placeholder in any 06 card
  body (drafting permitted).
- AC-23 closure (≥22 cards) and AC-26 closure (volume draft)
  invoke the linter under `--strict`, which converts CITE-013
  to an ERROR. No card or volume paragraph ships with an
  unresolved placeholder.

Authors should:

1. Use placeholders sparingly — only on tier-3 topics where
   CFA Vol.5 / Hull / Lando / Brigo / Crepey are genuinely
   thin.
2. Record the specific gap in the placeholder's surrounding
   context (e.g. "[UNCITED — verify] — needs Tuckman ch.3 on
   on-the-run / off-the-run benchmark conventions").
3. Resolve the placeholder before AC-23 / AC-26 by either
   acquiring the missing source, anchoring on an existing
   source the gap allows, or deciding the topic stays at the
   intuition level the existing sources support.

### CFA Relevance hint guidance for 06

The shared frontmatter field `CFA Relevance:` accepts `core`,
`adjacent`, or `extension`. For 06 cards:

- `core`: cards anchored on CFA L1 Vol.5 readings 41-44
  (fixed-income securities, securitization, bond pricing,
  duration / convexity, credit risk fundamentals). The card
  must cite the combined CFA L1 PDF using the `Vol.5/pp.<P-Q>`
  qualifier (per AC-2.1 / CITE-005).
- `extension`: cards anchored on Hull (interest-rate options,
  swaps, credit derivatives), Brigo+Mercurio (rate models),
  Crepey (CDS / XVA), or Lando (reduced-form credit). These
  go beyond L1 mechanics into pricing-machinery territory.
- `adjacent`: cards that bridge fixed-income content into
  derivatives or risk-management framing; the body should
  explicitly note the boundary.

The frontmatter linter enforces (via FM004) that every
`CFA Relevance: core` card cites either the combined CFA L1 PDF
or carries a `LOS:` field. 06 authors should default to citing
CFA Vol.5 where possible.

## Positive Exemplar

(empty as of Round 7 — populated when AC-22 first-batch cards
land. The proven 08 exemplar pattern names two cards: one
math-heavy reference and one credit-aware reference. Once
06's first batch is calibrated, the exemplars selected here
should mirror that pattern: a duration / convexity card as the
math anchor, and a credit-spread / CDS card as the credit
anchor.)

## Negative Exemplar

(empty as of Round 7 — populated when AC-22 first-batch cards
or the Codex calibration round surface fixable failure modes.
The 08 exemplar pattern names cards whose Round-0 drafts had
overstatements that Codex flagged; the analogous 06 entries
appear here once such drafts exist.)
