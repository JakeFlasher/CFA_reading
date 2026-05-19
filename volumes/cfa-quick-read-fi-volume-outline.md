# CFA Quick-Read — Fixed-Income & Credit Volume Outline

## About This Outline

This outline maps each chapter section in the fixed-income & credit
volume to one or more authored cards under
`.claude/knowledge/06_fixed_income_and_credit/`. Each leaf section
either:

1. names ≥1 backing card by relative path, **or**
2. is explicitly marked `[appendix-only]` or `[reference-only]` (the
   AC-17 outline gate's exemption set; outside scope of this volume
   but documented for the operator).

Every backing card in the map exists on disk (verified by
`scripts/kb/lint_cards.py --check-outline`). The volume draft at
`volumes/fi-volume-draft.md` (AC-26) inherits citations from these
backing cards.

The nine chapters below are listed in the order they will appear
in the assembled draft. Total backing-card coverage: 36 of 36 06
cards (no orphans, no exemptions; v15 added 13 cards across
Chapter 6 / Chapter 8 / Chapter 9; v13a Round-10 added 1
cross-vertical companion in Chapter 4).

## Chapter 1 — Bond Anatomy and Yield Mathematics

This chapter introduces the vanilla fixed-coupon bond, develops
the price / yield / curve algebra, and closes with the classical
term-structure theories that interpret the curve's shape.

### 1.1 What a Vanilla Bond Is at Issuance

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-bond-anatomy-and-cashflows.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-bond-anatomy-and-cashflows.md)

### 1.2 Yield and Price Mechanics

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md)

### 1.3 Spot, Par, and Forward Curves

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md)

### 1.4 Duration and Convexity

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-duration-and-convexity.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-duration-and-convexity.md)

### 1.5 Term-Structure Theories

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-term-structure-theories.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-term-structure-theories.md)

## Chapter 2 — Embedded Options and Floating-Rate Notes

This chapter extends the vanilla bond with the two most common
contractual variations: the issuer-call / holder-put options and
the floating-rate coupon mechanism. Both reshape the price-yield
curve and require effective-duration thinking rather than
analytical Macaulay measures.

### 2.1 Callable and Putable Bonds

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-callable-and-putable-bonds.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-callable-and-putable-bonds.md)

### 2.2 Floaters and Reset Mechanics

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-floaters-and-reset-mechanics.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-floaters-and-reset-mechanics.md)

## Chapter 3 — Rate Models

This chapter steps from the static term-structure algebra to the
arbitrage-free dynamic models that price interest-rate
derivatives and embedded-option bonds. It pairs the parsimonious
short-rate family (Vasicek, CIR, Hull-White) with the more
general HJM / BGM forward-rate framework.

### 3.1 Short-Rate Models

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-short-rate-models.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-short-rate-models.md)

### 3.2 HJM Forward-Rate Framework

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-hjm-forward-rate-framework.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-hjm-forward-rate-framework.md)

## Chapter 4 — Credit Risk and Default Modeling

This chapter introduces the credit-risk primitives, develops the
hazard-rate / survival-probability machinery that quantifies
them, and contrasts the structural (Merton-style) and
reduced-form (intensity-based) families of default models.

### 4.1 Credit-Risk Fundamentals

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-credit-risk-fundamentals.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-credit-risk-fundamentals.md)

### 4.2 Credit-Spread Machinery

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-credit-spread-machinery.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-credit-spread-machinery.md)

### 4.3 Default Models and Recovery

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-default-models-and-recovery.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-default-models-and-recovery.md)

### 4.4 Chinese-CB Recovery (v13a Cross-Vertical Companion)

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-chinese-cb-recovery.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-chinese-cb-recovery.md)

## Chapter 5 — Securitization

This chapter introduces the legal-and-economic transformation
from underlying-asset cashflows to tranched claims. The two
leaves cover the vanilla L1 surface (RMBS / CMBS / ABS pool +
tranche structure) and the prepayment-risk dimension that
drives MBS valuation asymmetries.

### 5.1 Securitization Fundamentals

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-securitization-fundamentals.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-securitization-fundamentals.md)

### 5.2 Prepayment Risk

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-prepayment-risk-intuition.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-prepayment-risk-intuition.md)

## Chapter 6 — Curve Risk and Practitioner Extensions

This chapter moves from textbook duration into the practitioner
dimensions: non-parallel curve shifts (key-rate duration), the
inverse-problem of curve construction from market quotes, and
the option-adjusted spread / effective duration machinery for
option-embedded bonds. The yield-curve-construction leaf is
positioned ahead of the credit-derivative chapter because the
collateralization / CSA discount-curve machinery in §7.3 takes
the constructed curve as input.

### 6.1 Key-Rate and Partial Duration

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-key-rate-and-partial-duration.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-key-rate-and-partial-duration.md)

### 6.2 Yield-Curve Construction

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-yield-curve-construction.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-yield-curve-construction.md)

### 6.3 OAS and Effective Duration

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-oas-and-effective-duration.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-oas-and-effective-duration.md)

### 6.4 Treasury Futures Basis

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-treasury-futures-basis.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-treasury-futures-basis.md)

### 6.5 Butterfly and Curve Trades

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-butterfly-and-curve-trades.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-butterfly-and-curve-trades.md)

### 6.6 Term-Structure Factor Models

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-term-structure-factor-models.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-term-structure-factor-models.md)

### 6.7 Binomial-Tree Callable Pricing (L2)

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-binomial-tree-callable-pricing-l2.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-binomial-tree-callable-pricing-l2.md)

### 6.8 Arbitrage-Free Valuation (L2)

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-arbitrage-free-valuation-l2.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-arbitrage-free-valuation-l2.md)

## Chapter 7 — Credit Derivatives and Counterparty Risk

This chapter extends the credit-risk machinery into derivatives:
single-name credit-default-swap pricing, the counterparty-credit
valuation adjustments (CVA / DVA / FVA), and the collateral
mechanics that reshape the unsecured exposure. The collateralization /
CSA leaf consumes the constructed discount curve from §6.2 to
project the collateralized exposure path.

### 7.1 CDS Basics

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-cds-basics.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-cds-basics.md)

### 7.2 Counterparty Risk and CVA

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-counterparty-risk-cva.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-counterparty-risk-cva.md)

### 7.3 Collateralization and CSA

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-collateralization-and-csa.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-collateralization-and-csa.md)

## Chapter 8 — Market Structure and Relative Value

The closing chapter situates the bond in its market: dealer
inventory and on-the-run premia drive cash-bond liquidity, and
the relative-value screens flag mispricing across peer-group
spreads, OAS, and CDS-bond basis.

### 8.1 Cash-Bond Liquidity

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-cash-bond-liquidity.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-cash-bond-liquidity.md)

### 8.2 Relative-Value Screens

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-relative-value-screens.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-relative-value-screens.md)

### 8.3 On-the-Run / Off-the-Run Mechanics

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-on-the-run-off-the-run-mechanics.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-on-the-run-off-the-run-mechanics.md)

### 8.4 Swap Spreads and the LIBOR Curve

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-swap-spreads-and-libor-curve.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-swap-spreads-and-libor-curve.md)

### 8.5 Repo and Specials Mechanics

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-repo-and-specials-mechanics.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-repo-and-specials-mechanics.md)

## Chapter 9 — MBS Specialty

This v15 chapter is anchored entirely on Davidson+Levin 2014 and
develops MBS-specific machinery beyond the L1 Chapter 5
securitization-fundamentals scope: agency-pool prepayment models,
burnout-and-seasoning modulators, OAS Monte-Carlo calculation
depth, CMO tranching, and option-adjusted MBS duration measures.

### 9.1 MBS Prepayment Models

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-mbs-prepayment-models.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-mbs-prepayment-models.md)

### 9.2 MBS Burnout and Seasoning

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-mbs-burnout-and-seasoning.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-mbs-burnout-and-seasoning.md)

### 9.3 MBS OAS Calculation Depth

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-mbs-oas-calculation-depth.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-mbs-oas-calculation-depth.md)

### 9.4 CMO Tranching Mechanics

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-cmo-tranching-mechanics.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-cmo-tranching-mechanics.md)

### 9.5 MBS Effective and Key-Rate Duration

- Backing: [`.claude/knowledge/06_fixed_income_and_credit/fi-mbs-key-rate-and-effective-duration.md`](../.claude/knowledge/06_fixed_income_and_credit/fi-mbs-key-rate-and-effective-duration.md)

## Cross-Reference Sanity Check

- Total cards backing the outline: 36 (22 curriculum-core + 1
  v13a Round-10 cross-vertical companion + 8 Tuckman+Serrat 3e
  v15-FI-extension cash-bond practitioner + 5 Davidson+Levin 2014
  v15-FI-extension MBS specialty).
- Stub sections: 0 (every leaf carries a backing-card link).
- Out-of-scope sections: 0 (no `[appendix-only]` /
  `[reference-only]` flags needed; every authored 06 card lives
  in exactly one leaf).
- Chapter count: 9 (still well below AC-19's 12-chapter VOL-002
  threshold).
