# Equity Card Style Guide

Extends: ../_style_guide_common.md

This guide is the per-topic authoring standard for
`.claude/knowledge/05_equity/*.md`. Cross-cutting rules (rigor density,
ASCII diagram complexity, citation density, prohibited patterns) live
in the shared guide referenced above. This file carries 05-specific
additions:

- the SYMBOLIC-FORMULAS-ONLY policy (algebra allowed; arithmetic
  forbidden) per Critical Rule 1;
- the PROHIBITED-PATTERNS list specific to equity valuation (DCF
  worked examples, multiples plug-ins, comparable-company merger
  arithmetic, dividend-discount numeric instantiation, terminal-value
  point estimates);
- the SOURCE-ROLE-POLICY governing which 05 cards may use which
  primary anchor (every 05 card uses `Source Stance: primary-damodaran`
  per AC-50 / AC-51 / DEC-21);
- the BOUNDARY-DISCIPLINE specifying which content belongs in 05 vs
  in adjacent existing-or-future subcorpora (future-04 / existing-09 /
  future-10 / 11_risk_management (closed v11) / future-14 / future-15 / future-01);
- the DIAGRAM-INTERPRETATION rules (axes labeled symbolically; no
  implied numeric multiples or growth rates; cross-sectional grids
  communicate ranks, not point estimates);
- positive / negative exemplars (populated as cards land; empty as of
  Round 3).

## Topic-specific additions

### SYMBOLIC-FORMULAS-ONLY policy

Symbolic algebra is allowed and encouraged. The Gordon dividend-
discount formula `P_0 = D_1 / (r - g)` may appear in any card. The
free-cash-flow-to-equity definition
`FCFE = NI + D&A - CapEx - ΔWC + ΔDebt` may appear. The Gordon
two-stage extension and the H-model linear-decay formulation may
appear symbolically. The constant-growth justified P/E ratio
`P_0 / E_1 = (1 - b) / (r - g)` may appear. The implicit-cost-of-
capital fixed-point `P_0 = sum CF_t / (1 + r*)^t` may appear with
`r*` as the unknown.

Plug-and-chug arithmetic is forbidden per the shared guide's
Prohibited Patterns section and Critical Rule 1 in `CLAUDE.md`. The
05 style guide specifies the prohibited patterns concretely below.

Rule ID: RULE-05-SYMBOLIC-FORMULAS

### PROHIBITED-PATTERNS list

05 cards MUST NOT contain any of the following patterns. Each pattern
is rejected by NUM-001 / NUM-002 (when arithmetic is detected) or by
manual review at AC-58 / AC-59 / AC-60 / AC-65 closure.

- **DCF worked examples.** "Project FCF_1 = 100, FCF_2 = 110,
  FCF_3 = 120; assume terminal growth g = 3%, WACC r = 9%; compute
  TV_3 = FCF_3 · (1 + g) / (r - g) = 120 · 1.03 / 0.06 = 2,060;
  discount to today: PV = 100 / 1.09 + 110 / 1.09² + (120 + 2,060) /
  1.09³ = ..." Symbolic formula yes; numeric instantiation no.
- **Multiples plug-ins.** "Target trades at trailing P/E = 18 vs
  sector median 14; compute relative-value premium = (18 - 14) / 14 =
  29%." Symbolic formula yes; numeric plug-in no. The
  `multiples-map` primitive captures the cross-sectional structure
  conceptually, not numerically.
- **Comparable-company merger arithmetic.** "Acquirer trades at P/E =
  20; target at P/E = 12; in a 50/50 stock-cash deal at 30% premium,
  compute pro-forma EPS accretion = ..." Merger-arithmetic worked
  examples are not in scope; the relative-value framework is.
- **Dividend-discount numeric instantiation.** "Stock pays D_1 = $2;
  required return r = 10%; growth g = 4%; compute P_0 = 2 / (0.10 -
  0.04) = $33.33." Symbolic Gordon formula yes; numeric Gordon
  evaluation no.
- **Terminal-value point estimates.** "Assuming sustainable growth =
  2.5% and exit multiple = 12× EBITDA; terminal value = 12 · 250 =
  $3,000M." The terminal-value framework (perpetuity vs exit-multiple
  formulations, sensitivity to `g` and discount rate) is in scope;
  specific point estimates are not.
- **Implied-cost-of-capital numeric solving.** "Given price = $50,
  forecast FCFE = $3, $3.5, $4 over 3 years and TV_3 = $80; solve
  iteratively: r = 10% gives PV = ...; r = 11% gives PV = ...; thus
  r* ≈ 10.4%." The implicit-cost-of-capital fixed-point loop
  (`implied-cost-of-capital-loop` primitive) is in scope; specific
  iterative solutions are not.
- **Beta / cost-of-equity worked examples.** "Bottom-up beta = 1.15;
  R_f = 4%; market risk premium = 5%; compute cost of equity =
  4% + 1.15 × 5% = 9.75%." This pattern overlaps with 09's
  PROHIBITED-PATTERNS for CAPM plug-ins; on 05 cards that estimate
  cost of equity, the symbolic CAPM and bottom-up-beta framework is
  in scope, numeric instantiation is not.

Rule ID: RULE-05-PROHIBITED-PATTERNS

### SOURCE-ROLE-POLICY

Per AC-50 / AC-51 and DEC-21:

- **Damodaran is the sole primary anchor for every 05 card.** Every
  05 card declares `Source Stance: primary-damodaran` and cites
  `05_Equity/Damodaran_Investment_Valuation_4ed.pdf` (sha256
  `0d68f0e02293970c2e104bb7662becbd8f04d322382b572b358cb1c5944b8869`,
  GOOD@1639.6 cpp, 1356pp) as the `Primary raw source:` with a
  chapter-span citation. The frontmatter linter enforces this with
  defense-in-depth: a per-05-subcorpus FM006 branch rejects any 05
  card whose `Source Stance` is not `primary-damodaran`, even if the
  stance value is itself enum-valid for some other subcorpus.

- **`primary-cfa` is forbidden as a 05 stance.** Equity content in
  CFA L1 Vol.4 is shallower than Damodaran's coverage at intuition
  depth and re-grounding 05 cards on CFA L1 would defeat the M0
  source-authorization decision. Per-subcorpus FM006 rejection covers
  this case.

- **`primary-cochrane` / `primary-pedersen` / `primary-grinold-kahn`
  are forbidden as 05 stances.** These are extension-only stances on
  09 / 11; using them on 05 would re-derive multifactor-pricing
  theory on 05 instead of citing 09. Per-subcorpus FM006 rejection
  covers this case (FM005 enum membership rejects the unknown
  stances when they are not enum-extended; per-05 FM006 rejects them
  even when they ARE enum-extended for a sibling subcorpus).

- **`supporting-only` Source Stance is FORBIDDEN on every 05 card.**
  The meta-tag is reserved for 09 (where the source-role map defines
  it as a stance whose `Primary raw source:` is the CFA L1 combined
  PDF). On 05 every card declares `primary-damodaran`; CFA Vol.4
  supporting-cite use does NOT alter that stance and does NOT
  authorize `Source Stance: supporting-only` on the card. The
  per-05-subcorpus FM006 branch (task51b in the goal-tracker
  Completed and Verified) rejects `supporting-only` on every 05
  card with a diagnostic naming AC-51 and the source-role map's
  per-05 stance-vocabulary policy.

- **CFA L1 Vol.4 may appear as `Supporting sources:`** for any 05
  card that needs to cross-reference an L1-canonical definition
  (e.g., the official "intrinsic value" terminology, the L1 process
  vocabulary for industry analysis). The supporting cite carries the
  AC-2.1 `Vol.4/pp.<P-Q>` qualifier. (Vol.4 is where CFA L1 Equity
  readings R36-R38 live — R36 "Overview of Equity Securities"
  Vol.4/pp.271-306, R37 "Introduction to Industry and Company
  Analysis" Vol.4/pp.307-360, R38 "Equity Valuation: Concepts and
  Basic Tools" Vol.4/pp.361-416. R39-R41 in the on-disk 2022
  combined PDF are Fixed-Income readings, NOT Equity. Per plan v4
  line 5 the Equity readings' combined-PDF segment is the supporting
  anchor for CFA-core 05 cards. See `_source_role_map.md` for the
  per-batch supporting-source assignment.)

Rule ID: RULE-05-SOURCE-ROLE-POLICY

### BOUNDARY-DISCIPLINE

Cross-subcorpus boundary placement (extending v3 DEC-15 / DEC-16).
Each rule specifies where 05 stops and which existing or future
subcorpus picks up. The rule is enforced by per-card `Out of scope:`
declarations and by AC-61 specialty SKILL routing.

- **WACC mechanics, optimal capital structure, dividend / buyback
  policy, M&A / spinoffs / LBOs → future-04.** A 05 card discussing
  the discount rate in a DCF does NOT re-derive the weighted-average-
  cost-of-capital formula, the trade-off / pecking-order theory of
  capital structure, or merger / takeover arithmetic. Damodaran
  Ch.25 (Acquisitions and Takeovers) is referenced for boundary
  discipline only; no 05 card anchors there. `eq-payout-policy-and-
  growth.md` and `eq-share-count-and-per-share-effects.md` use
  payout / buyback topics as valuation INPUTS only — the depth
  content is future-04 work. Until future-04 lands, 05 cards use
  WACC as a black-box symbolic input and document the deferral via
  per-card `Out of scope:` declarations rather than `Repo
  touchpoints:` (since no 04 cards exist yet to cite).

- **CAPM / SML / multifactor-pricing intuition → existing 09.**
  Multifactor-pricing intuition and CAPM / SML derivations are
  upstream in 09 (see `pm-beta-and-factor-exposure.md`,
  `pm-multifactor-asset-pricing-intuition.md`,
  `pm-capm-and-sml.md`). A 05 card discussing security-level
  Fama-French construction or factor-scoring cites those 09 cards
  rather than re-deriving the asset-pricing theory. 05 owns the
  security-level construction (signal definitions, ranking
  methodology, scoring intuition); 09 owns the cross-sectional
  pricing-equation derivation.

- **Behavioral biases in valuation (anchoring, herding, narrative) →
  future-10.** A 05 card discussing Damodaran-Ch.6 market-anomaly
  evidence (size, low-P/E, low-P/B, momentum, reversal,
  post-earnings-announcement drift) restricts itself to the
  empirical signal and the rational-vs-behavioral debate at
  Damodaran-Ch.6 depth. Standalone low-volatility anomaly and
  quality-outperformance / QMJ / BAB premium claims are post-
  Damodaran-2012 research outside Ch.6 coverage and must not be
  attributed to Damodaran spans; econometric estimation of those
  premia is deferred to future-01. Deeper cognitive-bias
  attribution and the prospect-theory framework belong in
  future-10. Cite future-10 cards as `Repo touchpoints:` only.

- **Portfolio risk decomposition, sector exposure budgeting, stress
  / VaR, risk reporting → 11_risk_management (closed v11).** Portfolio risk decomposition,
  sector exposure budgeting, stress / VaR, and risk reporting belong
  in 11_risk_management (closed v11); 05 covers only security-level industry / sector
  classification and security-level factor construction. A 05 card
  on industry-and-sector factor models (`eq-industry-and-sector-
  factor-models.md`) defines the security-classification framework
  and cites 11_risk_management (closed v11) for portfolio-level exposure budgeting.

- **Microstructure (bid-ask, market impact, execution) → future-14.**
  A 05 card discussing how a factor signal is monetized restricts
  itself to the signal definition and rebalancing rule symbolically.
  Implementation costs (bid-ask spreads, market impact, broker
  selection) belong in future-14. Cite future-14 cards as `Repo
  touchpoints:` only.

- **Sample-stat estimation / hypothesis testing / regression
  inference → future-01.** 05 cards may state the Fama-MacBeth
  regression structure symbolically and discuss factor-zoo evidence
  at intuition depth (per DEC-1 default: signals + ranking + scoring
  intuition only). Estimator bias / consistency, sampling
  distributions, t-statistics for factor premia, GRS-test for joint
  alpha significance belong in future-01.

- **Performance attribution / GIPS / benchmark construction →
  future-15.** A 05 card discussing factor-portfolio rebalancing
  defines the rebalancing rule and the factor-IC concept
  symbolically. Brinson attribution, multi-period attribution, GIPS
  compliance for factor-tilted strategies belong in future-15. Cite
  future-15 cards as `Repo touchpoints:` only.

Rule ID: RULE-05-BOUNDARY-DISCIPLINE

### DIAGRAM-INTERPRETATION rules

The 5 ASCII primitives in `_diagram_primitives.md` enforce:

- **Axes are labeled symbolically.** `value per share`, `present
  value`, `factor`, `peer set`, `security` are labels; `$50`, `12×
  EBITDA`, `growth = 4%` are not.
- **No implied numeric multiples or growth rates.** The `dcf-bridge`
  primitive shows `FCF_1, FCF_2, ..., FCF_N, TV_N` symbolically; not
  `FCF_1 = $100M`. The `valuation-waterfall` primitive shows the
  bridge structure (`+ ops value`, `+ non-op assets`, `- debt +
  claims`); not specific dollar amounts.
- **Cross-sectional grids communicate ranks, not point estimates.**
  The `multiples-map` primitive uses `+ rich`, `. in line`,
  `- cheap` cells; not `P/E = 18.4`. The `factor-score-grid`
  primitive uses `+ high`, `. neutral`, `- low` cells; not
  standardized z-scores like `+1.34`. Composite columns use small
  conceptual integers (`+2`, `0`, `-3`) as illustrative ranks, not
  computed sums.
- **Iterative loops are conceptual, not numeric traces.** The
  `implied-cost-of-capital-loop` primitive shows the fixed-point
  structure (guess → compute model price → compare → adjust); not
  a sequence of `r = 10% → PV = ...; r = 11% → PV = ...` traces.
- **Bridge / waterfall step signs are conceptual.** The
  `valuation-waterfall` primitive shows the bridge sign per step
  (additive for non-op assets, subtractive for debt) without
  committing to magnitude.

Rule ID: RULE-05-DIAGRAM-INTERPRETATION

### CFA Relevance hint guidance for 05

The shared frontmatter field `CFA Relevance:` accepts `core`,
`adjacent`, or `extension`. For 05 cards:

- `core`: REQUIRED for the 19 CFA-core 05 cards (Batches 1-3 per
  `_dependency_order.md` and `_source_role_map.md`). These cards
  are anchored on Damodaran with a chapter span; `Source Stance:
  primary-damodaran` is required. CFA L1 Vol.4 R36-R38 readings (R36
  "Overview of Equity Securities", R37 "Introduction to Industry and
  Company Analysis", R38 "Equity Valuation: Concepts and Basic
  Tools") appear in `Supporting sources:` with the AC-2.1
  `Vol.4/pp.<P-Q>` qualifier; R38 is the primary supporting reading
  for valuation-mechanic cards (P/E, P/B, DDM, intrinsic-value),
  R36 is supporting for equity-securities-perspective cards, R37 is
  supporting for industry/cyclicality cards (Batch 2). FM004 fires
  if a `CFA Relevance: core` card omits the CFA L1 supporting cite
  OR omits a `LOS:` field; this is the same contract enforced on 06
  / 07 / 08 / 09 CFA-core cards.
- `extension`: REQUIRED for the 5 AC-59 extension cards (Batch 4 in
  `_dependency_order.md`). These cards specialize 09's multifactor-
  pricing extension into security-level Fama-French / value /
  momentum / quality / low-vol / industry / sector factor
  construction at signals + ranking + scoring intuition depth (per
  DEC-1). `Source Stance: primary-damodaran` is required; CFA L1
  supporting cite is optional but encouraged where the L1 reading
  list (R36 / R37 / R38) provides background context.
- `adjacent`: reserved for the small number of 05 cards that bridge
  into future-04 (cost of capital), existing-09 (asset-pricing
  intuition), or 11_risk_management (closed v11) (portfolio risk). Source Stance remains
  `primary-damodaran`; the bridge is documented in `Repo
  touchpoints:`. As of M1 (Round 3) no 05 card is planned at
  `adjacent` — the slot is reserved for any first-batch Codex
  calibration (AC-57) that recommends an `adjacent` reclassification.

The frontmatter linter enforces (via FM004) that every
`CFA Relevance: core` card cites either the combined CFA L1 PDF
(with the `Vol.4/pp.<P-Q>` qualifier on 05) or carries a `LOS:`
field. 05 authors default to citing CFA Vol.4. Both `core` and
`extension` cards declare `Source Stance: primary-damodaran` and
are anchored on Damodaran's Investment Valuation 4ed; the
distinction is the depth of CFA L1 alignment, not the primary
anchor.

## Positive Exemplar

(empty as of Round 3 — populated when AC-56 first-batch cards land
and AC-57 first-batch Codex calibration completes. The proven 06 /
07 / 08 / 09 exemplar pattern names two cards: one math-heavy
reference and one process-heavy reference. Once 05's first batch is
calibrated, the exemplars selected here should mirror that pattern:
a DCF / FCFE / valuation-waterfall card as the math anchor, and an
industry / multiples / cross-sectional card as the process anchor.)

## Negative Exemplar

(empty as of Round 3 — populated when AC-56 first-batch cards or
the AC-57 Codex calibration surfaces fixable failure modes. The 06
/ 07 / 08 / 09 exemplar pattern names cards whose Round-0 drafts
had overstatements that Codex flagged; the analogous 05 entries
appear here once such drafts exist.)
