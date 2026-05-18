# CFA Quick-Read — Equity Volume Outline

## About This Outline

This outline maps each chapter section in the equity volume to one
or more authored cards under `.claude/knowledge/05_equity/`. Each
leaf section either:

1. names ≥1 backing card by relative path, **or**
2. is explicitly marked `[appendix-only]` or `[reference-only]`
   (the AC-17 outline gate's exemption set; outside scope of this
   volume but documented for the operator).

Every backing card in the map exists on disk (verified by
`scripts/kb/lint_cards.py --check-outline`). The companion volume
draft at `volumes/equity-volume-draft.md` inherits citations from
these backing cards.

The six chapters below are listed in the order they will appear in
the assembled draft. Total backing-card coverage: 24 of 24 05 cards
(no orphans, no exemptions). Chapter ordering respects the
dependency DAG declared in `_dependency_order.md`: every card's
leaf appears after the leaves containing its declared prerequisites
(verified by `--check-outline-topological`).

## Chapter 1 — Equity Intrinsic Value Foundations

This opening chapter introduces the intrinsic-value frame at the
core of equity valuation — the value of an equity claim is the
present value of expected cash flows discounted at a rate
reflecting the risk of those flows — and develops the two
foundational inputs that every subsequent chapter consumes: the
required return (decomposed into a riskless rate and a risk
premium, with CAPM as Damodaran's foundational pricing model) and
the equity risk premium (the per-unit price of equity-market risk,
estimated from historical excess returns, market-implied
inversions, or country-risk-premium adjustments).

### 1.1 The Intrinsic Value Frame

- Backing: [`.claude/knowledge/05_equity/eq-intrinsic-value.md`](../.claude/knowledge/05_equity/eq-intrinsic-value.md)

### 1.2 Discount Rate and Required Return Foundations

- Backing: [`.claude/knowledge/05_equity/eq-discount-rate-and-required-return-foundations.md`](../.claude/knowledge/05_equity/eq-discount-rate-and-required-return-foundations.md)

### 1.3 Equity Risk Premium Intuition

- Backing: [`.claude/knowledge/05_equity/eq-equity-risk-premium-intuition.md`](../.claude/knowledge/05_equity/eq-equity-risk-premium-intuition.md)

## Chapter 2 — Dividend Discount Models, Growth, and Multiples Taxonomy

This chapter develops the DDM as the canonical equity intrinsic-
value formula (Gordon-growth, multi-stage, H-model variants), the
sustainable-growth identity that links payout and ROE / ROC to
long-run growth, and the multiples-relative-valuation taxonomy
(P/E and the broader P/B + EV/EBITDA + P/Sales + sector-specific
families) that supplies the alternative to discounted-cash-flow
valuation. The Gordon-growth justified-multiple identities derived
here will anchor the multiples-dispersion analysis in Chapter 5.

### 2.1 Dividend Discount Models

- Backing: [`.claude/knowledge/05_equity/eq-dividend-discount-models.md`](../.claude/knowledge/05_equity/eq-dividend-discount-models.md)

### 2.2 Payout Policy and Growth

- Backing: [`.claude/knowledge/05_equity/eq-payout-policy-and-growth.md`](../.claude/knowledge/05_equity/eq-payout-policy-and-growth.md)

### 2.3 P/E and Relative Valuation

- Backing: [`.claude/knowledge/05_equity/eq-pe-and-relative-valuation.md`](../.claude/knowledge/05_equity/eq-pe-and-relative-valuation.md)

### 2.4 P/B and Multiples Taxonomy

- Backing: [`.claude/knowledge/05_equity/eq-pb-and-multiples-taxonomy.md`](../.claude/knowledge/05_equity/eq-pb-and-multiples-taxonomy.md)

## Chapter 3 — DCF Methodology and Cash-Flow Construction

This chapter develops the discounted-cash-flow valuation engine
that the DDM specializes — equity-FCFE-discount-at-cost-of-equity
and firm-FCFF-discount-at-WACC dispatches with the matched-
assumption identity that the two recover the same equity value
under coherent assumptions, the symbolic-form construction of FCFE
and FCFF from accounting line items in the consolidated
reinvestment / net-CapEx form (no D&A double-count), and the
terminal-value mechanics (Gordon-growth perpetuity vs exit-
multiple) that close the explicit-forecast horizon.

### 3.1 DCF Mechanics

- Backing: [`.claude/knowledge/05_equity/eq-dcf-mechanics.md`](../.claude/knowledge/05_equity/eq-dcf-mechanics.md)

### 3.2 FCFE / FCFF Decomposition

- Backing: [`.claude/knowledge/05_equity/eq-fcfe-fcff-decomposition.md`](../.claude/knowledge/05_equity/eq-fcfe-fcff-decomposition.md)

### 3.3 Terminal Value and Sensitivity

- Backing: [`.claude/knowledge/05_equity/eq-terminal-value-and-sensitivity.md`](../.claude/knowledge/05_equity/eq-terminal-value-and-sensitivity.md)

## Chapter 4 — Comparable-Company, Sum-of-Parts, Cyclicality

This chapter pairs the relative-valuation methodology
(comparable-company analysis with its peer-set selection and
multiple-family choice judgements; cross-multiple disagreement as
a diagnostic) with the multi-business and through-the-cycle
adjustments that extend the basic DCF / multiples engines: sum-
of-parts valuation as the three-stage `V_operating → Firm Value
→ Equity Value` bridge for diversified firms, and cyclicality /
cycle adjustment as the normalization framework for firms whose
earnings are dominated by a multi-year economic or commodity
cycle.

### 4.1 Comparable-Company Analysis

- Backing: [`.claude/knowledge/05_equity/eq-comparable-company-analysis.md`](../.claude/knowledge/05_equity/eq-comparable-company-analysis.md)

### 4.2 Sum-of-Parts Valuation

- Backing: [`.claude/knowledge/05_equity/eq-sum-of-parts-valuation.md`](../.claude/knowledge/05_equity/eq-sum-of-parts-valuation.md)

### 4.3 Cyclicality and Cycle Adjustment

- Backing: [`.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md`](../.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md)

## Chapter 5 — Cost of Capital, Multiples Dispersion, Per-Share, and Private Valuation

This chapter develops the measurement-and-process surface — the
inversion of DDM/DCF to recover the implied cost of capital from
observed prices; the cross-firm spread of multiples within a peer
set decomposed into fundamentals-explained and idiosyncratic
components; the universe-wide cross-sectional multiples
distribution with Damodaran's regression-based fundamentals-to-
multiples link at intuition depth; the L1-process discipline for
estimating the cost of equity (CAPM input choice + Hamada-style
bottom-up beta construction); the private-vs-public valuation
adjustments anchored on the illiquidity discount; and the share-
count and per-share-effect mechanics that bridge aggregate equity
value to per-share intrinsic value.

### 5.1 Implied Cost of Capital — Foundations

- Backing: [`.claude/knowledge/05_equity/eq-implied-cost-of-capital-foundations.md`](../.claude/knowledge/05_equity/eq-implied-cost-of-capital-foundations.md)

### 5.2 Multiples Dispersion

- Backing: [`.claude/knowledge/05_equity/eq-multiples-dispersion.md`](../.claude/knowledge/05_equity/eq-multiples-dispersion.md)

### 5.3 Cross-Sectional Multiples Distribution

- Backing: [`.claude/knowledge/05_equity/eq-cross-sectional-multiples-distribution.md`](../.claude/knowledge/05_equity/eq-cross-sectional-multiples-distribution.md)

### 5.4 Equity Cost of Capital Estimation

- Backing: [`.claude/knowledge/05_equity/eq-equity-cost-of-capital-estimation.md`](../.claude/knowledge/05_equity/eq-equity-cost-of-capital-estimation.md)

### 5.5 Private vs Public Equity Valuation — L1

- Backing: [`.claude/knowledge/05_equity/eq-private-vs-public-equity-valuation-l1.md`](../.claude/knowledge/05_equity/eq-private-vs-public-equity-valuation-l1.md)

### 5.6 Share Count and Per-Share Effects

- Backing: [`.claude/knowledge/05_equity/eq-share-count-and-per-share-effects.md`](../.claude/knowledge/05_equity/eq-share-count-and-per-share-effects.md)

## Chapter 6 — Security-Level Factor Implementation (Extension)

The closing chapter specializes 09's multifactor-pricing extension
into security-level factor implementation: the canonical Fama-
French construction of HML and SMB portfolio-factor returns and
their multivariate factor-beta regression; security-level value
and momentum scoring with low-P/E / low-P/B value signals and
trailing-12-minus-1-month momentum; security-level quality and
low-vol scoring as risk / scoring INPUTS anchored on Damodaran's
distress-cost and risk-parameter framework (NOT as standalone
QMJ / BAB / low-vol-anomaly premium claims, which are post-
Damodaran-2012 research outside Ch.6 coverage); the aggregate-
market analogue of the implied-cost-of-capital inversion that
produces Damodaran's monthly implied-ERP series; and industry /
sector factor models with sector-specific multiples linkages and
the financial-service-firms exemplar.

### 6.1 Fama-French Construction at Security Level

- Backing: [`.claude/knowledge/05_equity/eq-fama-french-construction-at-security-level.md`](../.claude/knowledge/05_equity/eq-fama-french-construction-at-security-level.md)

### 6.2 Value and Momentum Factor Scoring

- Backing: [`.claude/knowledge/05_equity/eq-value-and-momentum-factor-scoring.md`](../.claude/knowledge/05_equity/eq-value-and-momentum-factor-scoring.md)

### 6.3 Quality and Low-Vol Factor Scoring

- Backing: [`.claude/knowledge/05_equity/eq-quality-and-low-vol-factor-scoring.md`](../.claude/knowledge/05_equity/eq-quality-and-low-vol-factor-scoring.md)

### 6.4 Implied Cost of Capital from Market Prices

- Backing: [`.claude/knowledge/05_equity/eq-implied-cost-of-capital-from-market-prices.md`](../.claude/knowledge/05_equity/eq-implied-cost-of-capital-from-market-prices.md)

### 6.5 Industry and Sector Factor Models

- Backing: [`.claude/knowledge/05_equity/eq-industry-and-sector-factor-models.md`](../.claude/knowledge/05_equity/eq-industry-and-sector-factor-models.md)

## Cross-Reference Sanity Check

- Total cards backing the outline: 24 (full target across the four
  authored batches).
- Stub sections: 0 (every leaf carries a backing-card link).
- Out-of-scope sections: 0 (no `[appendix-only]` /
  `[reference-only]` flags needed; every authored 05 card lives in
  exactly one leaf).
- Chapter count: 6 (within the 6-8 chapter window for an
  intuition-first single-volume specialty book).
- Card-batch coverage: the seven valuation-foundation cards (the
  first authored set) split across Chapter 1 (3 cards: intrinsic-
  value, discount-rate, ERP) and Chapter 2 (4 cards: DDM,
  payout-growth, P/E, P/B); the six valuation-methodology cards
  (the second authored set) split across Chapter 3 (3 cards: DCF,
  FCFE/FCFF, terminal value) and Chapter 4 (3 cards: comparable,
  SOTP, cyclicality); the six measurement-and-process cards (the
  third authored set) all in Chapter 5 (implied-cost-foundations,
  multiples dispersion, cross-sectional, equity-cost-estimation,
  private-vs-public, share-count); the five security-level
  factor-implementation extension cards (the fourth authored set)
  all in Chapter 6 (Fama-French, value+momentum, quality+low-vol,
  implied-cost-from-prices, industry+sector).
- Topological order: every card's leaf appears AFTER the leaves
  containing its declared prerequisites (per
  `_dependency_order.md` lines 56-146); verified by
  `lint_cards.py --check-outline-topological`. Notably:
  multiples-dispersion (5.2) and cross-sectional-multiples-
  distribution (5.3) require comparable-company-analysis (4.1) as
  prerequisite, so the multiples-cross-sectional cards are placed
  in Chapter 5 (after Chapter 4) rather than Chapter 2 alongside
  P/E and P/B; sum-of-parts (4.2) requires DCF mechanics (3.1) as
  prerequisite, so SOTP comes in Chapter 4 after Chapter 3; the
  security-level factor-implementation extension cards (Chapter 6)
  all build on prerequisites authored in Chapters 1-5 which all
  land before Chapter 6.
