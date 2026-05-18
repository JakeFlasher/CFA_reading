---
name: understanding-equity-valuation
description: Routes equity-valuation, intrinsic-value, multiples, factor-scoring, and cost-of-equity questions to the distilled cards under .claude/knowledge/05_equity/. Use when tasks mention intrinsic value, dividend discount model, DDM, Gordon growth, sustainable growth, payout policy, equity risk premium, ERP, cost of equity, CAPM input, riskless rate, beta estimation, bottom-up beta, top-down beta, free cash flow to equity, FCFE, free cash flow to firm, FCFF, discounted cash flow, DCF, weighted-average cost of capital, WACC, adjusted present value, APV, terminal value, Gordon-growth perpetuity, exit multiple, comparable company analysis, peer-set selection, multiples taxonomy, P/E, P/B, EV/EBITDA, P/Sales, sector-specific multiples, EV/Subscriber, EV/ARR, P/Reserves, multiples dispersion, cross-sectional multiples distribution, justified P/E, sum of parts, SOTP, holding-company discount, corporate overhead, cyclicality, cycle adjustment, mid-cycle margin, CAPE, implied cost of capital, reverse-DCF, implied ERP, equity-cost-of-capital estimation, share count, diluted shares, treasury-stock method, if-converted method, private-vs-public valuation, illiquidity discount, Fama-French construction, HML, SMB, value factor, momentum factor, quality factor, low-volatility scoring, factor-score-grid, industry factor models, sector factor models, equity-style classification, or anything under .claude/knowledge/05_equity/. Forbids EPUB citations (DEC-2 EPUB-blacklist) and worked numerical examples (Critical Rule 1). All 24 deliverable cards anchor on Damodaran Investment Valuation 4ed (primary-damodaran stance), with CFA L1 Vol.4 Readings 36-38 as supporting anchors for the 19 CFA-core cards.
---

# Understanding Equity Valuation

This skill owns every question about equity intrinsic value, the
DDM and DCF families, free-cash-flow construction, multiples
relative-valuation, sum-of-parts, cyclicality adjustment, implied-
cost-of-capital recovery, equity-cost-of-capital estimation, share-
count effects, private-vs-public valuation, security-level Fama-
French construction, value / momentum / quality / low-vol factor
scoring, and industry / sector factor models. It is the fifth
complete vertical in the CFA Quick-Read Series alongside 06
(Fixed Income & Credit), 07 (Derivatives & Volatility), 08
(Convertible Bonds), and 09 (Portfolio Management & Asset Pricing).

The 05 surface decomposes 24 cards into 19 CFA-core cards anchored
on Damodaran Investment Valuation 4ed (primary-damodaran stance for
ALL 05 cards) plus 5 extension cards anchored on the same
Damodaran source at intuition depth per DEC-1 (signals + ranking +
scoring intuition only; Fama-MacBeth regression and continuous-
time econometrics deferred to future-01). The CFA-core cards cover
the L1-process surface (intrinsic value, DDM, payout/growth,
required-return foundations, ERP, P/E, P/B, DCF mechanics,
FCFE/FCFF construction, terminal value, comparable-company
analysis, sum-of-parts, cyclicality, implied-cost-of-capital
foundations, multiples dispersion, cross-sectional multiples
distribution, equity-cost-of-capital estimation, private-vs-public
valuation, share-count effects). The extension cards add security-
level Fama-French construction, value+momentum scoring,
quality+low-vol scoring, implied cost of capital from market
prices (Damodaran's monthly implied-ERP series methodology), and
industry/sector factor models. The CFA L1 Vol.4 Readings 36-38
(Overview of Equity Securities; Industry/Company Analysis;
Equity Valuation Concepts and Basic Tools) are supporting anchors
for the 19 CFA-core cards; extension cards do not require a
CFA L1 supporting cite.

## Cards (read in this order for unfamiliar tasks)

24 cards across four dependency-clean batches. Read in
dependency order; the prerequisite DAG lives in
[`_dependency_order.md`](../../knowledge/05_equity/_dependency_order.md).

### First batch (Round 5-7 — valuation foundations: intrinsic value, DDM, risk, multiples)

1. [`.claude/knowledge/05_equity/eq-intrinsic-value.md`](../../knowledge/05_equity/eq-intrinsic-value.md) — what intrinsic value is; observed-price vs fundamental-build distinction; valuation-waterfall primitive
2. [`.claude/knowledge/05_equity/eq-discount-rate-and-required-return-foundations.md`](../../knowledge/05_equity/eq-discount-rate-and-required-return-foundations.md) — discount rate `r` as required return; Rf + risk-premium decomposition; CAPM as foundational pricing model
3. [`.claude/knowledge/05_equity/eq-equity-risk-premium-intuition.md`](../../knowledge/05_equity/eq-equity-risk-premium-intuition.md) — ERP as price of equity-market risk; historical vs implied vs country-risk-premium estimation
4. [`.claude/knowledge/05_equity/eq-dividend-discount-models.md`](../../knowledge/05_equity/eq-dividend-discount-models.md) — DDM as canonical equity intrinsic-value formula; Gordon growth; multi-stage and H-model extensions
5. [`.claude/knowledge/05_equity/eq-payout-policy-and-growth.md`](../../knowledge/05_equity/eq-payout-policy-and-growth.md) — sustainable-growth identity `g = retention · ROE`; ROE-to-ROC leverage bridge
6. [`.claude/knowledge/05_equity/eq-pe-and-relative-valuation.md`](../../knowledge/05_equity/eq-pe-and-relative-valuation.md) — P/E as the canonical equity multiple; justified-P/E identity; peer / cross-sectional benchmarking
7. [`.claude/knowledge/05_equity/eq-pb-and-multiples-taxonomy.md`](../../knowledge/05_equity/eq-pb-and-multiples-taxonomy.md) — P/B + EV/EBITDA + P/Sales taxonomy; equity-vs-enterprise-value distinction

### Second batch (Round 10 — valuation methodology: DCF, FCFE/FCFF, terminal value, comparables, SOTP, cyclicality)

8. [`.claude/knowledge/05_equity/eq-dcf-mechanics.md`](../../knowledge/05_equity/eq-dcf-mechanics.md) — DCF engine; cash-flow / discount-rate dispatch (FCFE-cost-of-equity, FCFF-WACC); APV decomposition; instantiates dcf-bridge primitive
9. [`.claude/knowledge/05_equity/eq-fcfe-fcff-decomposition.md`](../../knowledge/05_equity/eq-fcfe-fcff-decomposition.md) — FCFE / FCFF construction from accounting line items; reconciliation identity; DDM-vs-FCFE potential-vs-actual-distribution gap
10. [`.claude/knowledge/05_equity/eq-terminal-value-and-sensitivity.md`](../../knowledge/05_equity/eq-terminal-value-and-sensitivity.md) — Gordon-growth perpetuity vs exit-multiple terminal value; sensitivity near convergence boundary; reinvestment consistency
11. [`.claude/knowledge/05_equity/eq-comparable-company-analysis.md`](../../knowledge/05_equity/eq-comparable-company-analysis.md) — peer-set construction; multiple-family selection; cross-multiple disagreement as diagnostic; instantiates multiples-map primitive
12. [`.claude/knowledge/05_equity/eq-sum-of-parts-valuation.md`](../../knowledge/05_equity/eq-sum-of-parts-valuation.md) — three-stage `V_operating → Firm Value → Equity Value` bridge; per-segment cost of capital via bottom-up beta; corporate overhead and holding-company discount
13. [`.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md`](../../knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md) — three normalization routes (Shiller-style averaged earnings, mid-cycle margin, mid-cycle ROC); CAPE; explicit-period reflects cycle, terminal value reflects mid-cycle

### Third batch (Round 13 — measurement and process deepening)

14. [`.claude/knowledge/05_equity/eq-implied-cost-of-capital-foundations.md`](../../knowledge/05_equity/eq-implied-cost-of-capital-foundations.md) — invert DDM/DCF to back out discount rate; Gordon-growth closed-form `r* = D_1/P_0 + g`; instantiates implied-cost-of-capital-loop primitive
15. [`.claude/knowledge/05_equity/eq-multiples-dispersion.md`](../../knowledge/05_equity/eq-multiples-dispersion.md) — within-peer-set spread; fundamentals-explained vs idiosyncratic / residual decomposition; book-value family wider dispersion
16. [`.claude/knowledge/05_equity/eq-cross-sectional-multiples-distribution.md`](../../knowledge/05_equity/eq-cross-sectional-multiples-distribution.md) — universe-wide right-skewed distribution; regression-based fundamentals-to-multiples link at L1 intuition depth per DEC-1
17. [`.claude/knowledge/05_equity/eq-equity-cost-of-capital-estimation.md`](../../knowledge/05_equity/eq-equity-cost-of-capital-estimation.md) — CAPM-input L1 process; top-down regression vs bottom-up Hamada-style unlever-then-relever beta construction; Rf / ERP / beta input consistency
18. [`.claude/knowledge/05_equity/eq-private-vs-public-equity-valuation-l1.md`](../../knowledge/05_equity/eq-private-vs-public-equity-valuation-l1.md) — illiquidity discount intuition; valuation-motive dependence; total-risk adjustment for undiversified buyer via R-squared scaling
19. [`.claude/knowledge/05_equity/eq-share-count-and-per-share-effects.md`](../../knowledge/05_equity/eq-share-count-and-per-share-effects.md) — basic vs diluted share count; treasury-stock and if-converted methods; cash-flow / share-count consistency rule

### Fourth batch (Round 16 — extension: security-level factor implementation)

20. [`.claude/knowledge/05_equity/eq-fama-french-construction-at-security-level.md`](../../knowledge/05_equity/eq-fama-french-construction-at-security-level.md) — HML (high-B/M minus low-B/M) and SMB (small-minus-big) portfolio constructions; multivariate factor-beta regression
21. [`.claude/knowledge/05_equity/eq-value-and-momentum-factor-scoring.md`](../../knowledge/05_equity/eq-value-and-momentum-factor-scoring.md) — security-level value scoring (low P/E, low P/B); security-level momentum scoring (12-minus-1 trailing return, post-earnings drift); instantiates factor-score-grid primitive
22. [`.claude/knowledge/05_equity/eq-quality-and-low-vol-factor-scoring.md`](../../knowledge/05_equity/eq-quality-and-low-vol-factor-scoring.md) — quality scoring as financial-condition INPUT (Damodaran Ch.4 distress-cost framing); low-vol scoring as risk INPUT (Damodaran Ch.8 beta + realized-vol); four-factor composite
23. [`.claude/knowledge/05_equity/eq-implied-cost-of-capital-from-market-prices.md`](../../knowledge/05_equity/eq-implied-cost-of-capital-from-market-prices.md) — aggregate-market analogue of implied-cost-of-capital inversion; Damodaran's monthly implied-ERP time series methodology
24. [`.claude/knowledge/05_equity/eq-industry-and-sector-factor-models.md`](../../knowledge/05_equity/eq-industry-and-sector-factor-models.md) — sector membership as categorical factor exposure; sector-specific multiples linkages; Damodaran Ch.21 financial-service-firms exemplar

## Boundary discipline (route to neighboring subcorpora)

These boundaries are enforced by the per-card `Out of scope:`
declarations and by the v4 plan's Cross-Link-Hub-Authoring
synthesis. Cite the target card via `Repo touchpoints:` rather
than duplicating its content.

- **M&A / spinoffs / LBOs / dividend-policy depth / buyback mechanics
  → future-04.** 05 covers comparable-company analysis on equity
  multiples, share-count effects as VALUATION INPUTS, and the SOTP
  bridge — not merger arithmetic, takeover-premium analytics,
  buyback-vs-dividend choice, or capital-structure optimization
  depth. Until future-04 lands, 05 cards use WACC as a black-box
  symbolic input and document deferral via per-card
  `Out of scope:` declarations.
- **CDS / CVA / counterparty risk / fixed-income-credit machinery
  → existing-06.** A 05 card discussing convertible-debt valuation
  or distress-cost framing routes to `fi-cds-basics.md`,
  `fi-counterparty-risk-cva.md`, `fi-credit-spread-machinery.md`
  rather than duplicating.
- **Greeks / vol surfaces / option-pricing depth → existing-07.**
  A 05 card discussing equity-linked derivatives routes to
  `deriv-greeks-overview.md`, `deriv-vol-surface-anatomy.md`,
  `deriv-monte-carlo-pricing.md`.
- **Hybrid securities (convertibles) → existing-08.** A 05 card
  discussing convertible-bond inclusion in an equity portfolio
  routes to `cb-payoff-decomposition-bond-plus-call.md`,
  `cb-investor-clientele.md`, `cb-issuer-motives.md`.
- **CAPM / SML / multifactor-pricing intuition → existing-09.**
  09 (Portfolio Management & Asset Pricing) owns the asset-pricing-
  theory framing and the cross-sectional pricing-equation
  derivation. 05 owns the security-level construction (signal
  definitions, ranking methodology, scoring intuition, bottom-up
  beta) and cites 09 cards (`pm-capm-and-sml.md`,
  `pm-multifactor-asset-pricing-intuition.md`,
  `pm-anomalies-and-cross-sectional-pricing.md`,
  `pm-beta-and-factor-exposure.md`,
  `pm-factor-models-intuition.md`)
  via `Repo touchpoints:` rather than re-deriving.
- **Behavioral overlays (anchoring, herding, narrative, prospect
  theory) → future-10.** 05 cards discussing market-anomaly
  evidence (size, low-P/E, low-P/B, momentum, reversal,
  post-earnings-announcement drift) restrict themselves to the
  empirical signal and the rational-vs-behavioral debate at
  Damodaran-Ch.6 depth. Standalone low-volatility anomaly and
  quality-outperformance / QMJ / BAB premium claims are
  post-Damodaran-2012 research outside Ch.6 coverage; deeper
  cognitive-bias attribution belongs to future-10.
- **Portfolio risk decomposition / sector exposure budgeting /
  stress / VaR / risk reporting → subcorpus 11 (Risk Management, v11 closed).** 05 covers
  security-level industry / sector classification and factor
  construction; portfolio-level risk decomposition,
  sector-exposure budgeting, stress-test framework, and
  VaR / expected-shortfall analytics belong to subcorpus 11 (Risk Management, v11 closed).
- **Tax-arbitrage / equity-execution spreads / high-frequency
  signals → future-14.** 05 multiples and factor-scoring cards
  may use trailing return inputs at intuition depth; deeper
  tax-arbitrage cross-jurisdiction adjustments, equity execution
  spread analytics, and high-frequency / intraday momentum
  signals belong to future-14.
- **Performance attribution / GIPS → future-15.** 05 covers
  signal definitions and scoring framework only; Brinson
  attribution, multi-period attribution, and GIPS compliance
  framework belong to future-15.
- **Fama-MacBeth regression / continuous-time econometrics /
  factor-premium estimation → future-01.** 05 extension cards
  stay at signals + ranking + scoring intuition depth per DEC-1;
  Fama-MacBeth two-pass regression machinery, errors-in-variables
  corrections, panel-vs-cross-section choice, IC estimation,
  factor-timing econometrics, Sharpe-ratio-targeting machinery,
  and time-series estimation depth belong to future-01.

## Style and rule references

- [`.claude/knowledge/05_equity/_style_guide.md`](../../knowledge/05_equity/_style_guide.md) — per-topic authoring standard (extends shared)
- [`.claude/knowledge/05_equity/_dependency_order.md`](../../knowledge/05_equity/_dependency_order.md) — prerequisite DAG (24-card graph)
- [`.claude/knowledge/05_equity/_diagram_primitives.md`](../../knowledge/05_equity/_diagram_primitives.md) — five named ASCII primitives (valuation-waterfall, dcf-bridge, multiples-map, factor-score-grid, implied-cost-of-capital-loop)
- [`.claude/knowledge/05_equity/_source_role_map.md`](../../knowledge/05_equity/_source_role_map.md) — per-card primary anchor and Source Stance (primary-damodaran for ALL 05 cards)
- [`.claude/knowledge/_style_guide_common.md`](../../knowledge/_style_guide_common.md) — shared cross-cutting rules
- [`CLAUDE.md`](../../../CLAUDE.md) Critical Rules 1-6 (no numerical examples, citations required, ASCII diagrams, OK/GOOD-rated PDFs only, EPUB blacklist, no invented proofs)

## Source matrix

The authorized 05 sources are recorded in
[`_corpus_planning/05_source_matrix.md`](../../../_corpus_planning/05_source_matrix.md):

- `05_Equity/Damodaran_Investment_Valuation_4ed.pdf` (audited GOOD; SHA256 `0d68f0e02293970c2e104bb7662becbd8f04d322382b572b358cb1c5944b8869`; 1356 pages; primary anchor for ALL 24 cards — both CFA-core and extension; `primary-damodaran` is the only allowed Source Stance on 05 cards)
- CFA L1 combined PDF Vol.4 (supporting anchor for the 19 CFA-core cards via Readings 36/37/38; subcorpora cell extended in Round 0 from `06,07,08,09` to `05,06,07,08,09`)

Because these source-matrix rows include `05` in their `subcorpora`
cells, cards under 05 are authorized to cite them; CITE-012
enforces this in defense-in-depth. The per-05-subcorpus FM006 branch in both
`scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`
rejects any 05 card whose `Source Stance` is anything other than
`primary-damodaran` (forbids legacy `theoretical` / `practitioner`
/ `mixed`, v3 `primary-cfa` / `primary-cochrane` / `primary-pedersen`,
and the meta-tag `supporting-only`).

## Cite consulted files

Every reply that draws on the KB ends with a `## Knowledge
Consulted` section listing the cards or raw sources actually
read. If no KB consultation was needed, write `## Knowledge
Consulted` `N/A — task not KB-relevant this round`.
