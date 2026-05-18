# Derivatives & Volatility Card Style Guide

Extends: ../_style_guide_common.md

This guide is the per-topic authoring standard for
`.claude/knowledge/07_derivatives_and_volatility/*.md`. Cross-
cutting rules (rigor density, ASCII diagram complexity, citation
density, prohibited patterns, placeholder closure) live in the
shared guide referenced above. This file carries 07-specific
additions:

- the source-authorization scope per AC-28 (CFA L1 Vol.5, Hull,
  Glasserman);
- the cross-subcorpus boundary discipline against 06 (CDS / CVA
  / CSA stays in 06 per DEC-12 RESOLVED) and 08 (convertible-
  specific volatility content stays in 08);
- the AC-28 Codex source-coverage tier-3 boundary (SVI, full
  XVA, production SABR calibration → DEC-8 placeholder OR
  cross-link to 06);
- CFA Relevance hint guidance for 07 cards;
- positive / negative exemplars (populated as cards land in
  AC-30+; empty as of Round 16).

## Topic-specific additions

### Source authorization (AC-28)

Subcorpus 07's `subcorpora` cell is set on three matrix rows
(per Round 15):

- `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` —
  authorized; cite as `CFA L1 Curriculum (2022) Vol.5/pp.<P-Q>`
  per AC-2.1 / CITE-005. Vol.5 covers Derivatives (Readings 45-
  46) plus Fixed Income.
- `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf`
  — authorized; cite as `Hull §<sec> pp.<N-M>`. Hull is the
  canonical primary anchor for option pricing, payoffs, BSM,
  binomial, Greeks, vol surface, exotics, model alternatives.
- `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf`
  — authorized; cite as `Glasserman §<sec> pp.<N-M>`. Glasserman
  anchors numerical / Monte Carlo cards (path generation,
  variance reduction, QMC, discretization, Greek sensitivity
  estimation, American MC).

Cards under 07 MUST NOT cite sources whose `subcorpora` cell
does not include `07`; CITE-012 enforces this.

### Cross-subcorpus boundary (DEC-12 RESOLVED carryover)

Subcorpus 06 holds:

- `fi-cds-basics.md` — single-name CDS pricing.
- `fi-counterparty-risk-cva.md` — CVA / DVA / FVA / wrong-way
  risk.
- `fi-collateralization-and-csa.md` — CSA mechanics.

Subcorpus 07 cards MUST NOT duplicate this content; instead,
when a 07 card needs counterparty / XVA framing it should
cross-link to the relevant 06 card via an anchored relative
path `[name](../06_fixed_income_and_credit/<card>.md#section)`
(AC-16 cross-subcorpus link resolution).

Subcorpus 08 holds:

- `cb-greeks-delta-gamma-vega.md` — convertible-specific Greeks.
- `cb-volatility-surface.md` — convertible-specific implied-vol
  surface.
- `cb-binomial-tree-valuation.md`, `cb-pde-and-free-boundary.md`,
  `cb-monte-carlo-pricing.md` — convertible-specific pricing.

Subcorpus 07 cards SHOULD cover the generic Greeks / vol-surface
/ pricing content (option-only, derivative-generic) and may
cross-link forward into 08 when a card is the foundational
generic that 08 specializes (e.g. `deriv-greeks-overview` is the
generic; `cb-greeks-delta-gamma-vega` is the convertible
specialization).

### Tier-3 coverage gaps (AC-28 Codex review)

Per the Round 15 task28a verdict (`ADEQUATE_COVERAGE`), the
following tier-3 topics fall outside the Hull / Glasserman / CFA
L1 Vol.5 anchor surface:

- SVI (volatility surface fitting) — production-practitioner
  topic; defer to DEC-8 placeholder OR exclude from card-set.
- Production SABR calibration conventions — practitioner tail;
  defer or exclude.
- Full XVA / counterparty-risk treatment — covered in 06 via
  `fi-counterparty-risk-cva.md`; cross-link rather than
  duplicate.

When authoring a 07 card that brushes these topics, the card's
body should either:

1. State the gap and stop at intuition level, OR
2. Cross-link to 06 (for XVA) or to an 11_risk_management (closed v11) / 17 card (for
   SVI / SABR — neither is yet authored), OR
3. Use `[UNCITED — verify]` placeholder during drafting under
   DEC-8 RESOLVED, with the gap explicitly noted in the
   surrounding context. AC-30 / AC-31 closure invokes the
   linter under `--strict`, which converts CITE-013 to an ERROR;
   no card or volume paragraph ships with an unresolved
   placeholder.

### CFA Relevance hint guidance for 07

The shared frontmatter field `CFA Relevance:` accepts `core`,
`adjacent`, or `extension`. For 07 cards:

- `core`: cards anchored on CFA L1 Vol.5 Reading 45 (derivative
  definitions, forward / futures / swap / option mechanics) and
  Reading 46 (forward / futures / swap valuation, option bounds,
  put-call parity, binomial valuation, American option basics).
  The card must cite the combined CFA L1 PDF using the
  `Vol.5/pp.<P-Q>` qualifier (per AC-2.1 / CITE-005).
- `extension`: cards anchored on Hull (BSM derivation, Greeks,
  vol surface mechanics, exotics, stochastic-vol / jump-diffusion,
  risk-neutral measure machinery) or Glasserman (Monte Carlo
  numerical methods). These go beyond L1 mechanics into pricing-
  machinery territory.
- `adjacent`: cards that bridge derivatives content into fixed-
  income (e.g. interest-rate caps / floors) or risk-management /
  portfolio framing; the body should explicitly note the
  boundary.

The frontmatter linter enforces (via FM004) that every
`CFA Relevance: core` card cites either the combined CFA L1 PDF
or carries a `LOS:` field. 07 authors should default to citing
CFA Vol.5 Readings 45-46 where possible.

## Positive Exemplar

(empty as of Round 16 — populated when AC-30 first-batch cards
land. The proven 06 / 08 exemplar pattern names two cards: one
math-heavy reference and one application-heavy reference. Once
07's first batch is calibrated, the exemplars selected here
should mirror that pattern: a BSM / Greeks card as the math
anchor, and a swap / payoff / option-bound card as the
application anchor.)

## Negative Exemplar

(empty as of Round 16 — populated when AC-30 first-batch cards
or the Codex calibration round surface fixable failure modes.
The 06 / 08 exemplar pattern names cards whose first drafts had
overstatements that Codex flagged; the analogous 07 entries
appear here once such drafts exist.)
