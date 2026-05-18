# CFA Quick-Read — Portfolio Management & Asset Pricing Volume Outline

## About This Outline

This outline maps each chapter section in the portfolio management
& asset pricing volume to one or more authored cards under
`.claude/knowledge/09_portfolio_management_and_asset_pricing/`.
Each leaf section either:

1. names ≥1 backing card by relative path, **or**
2. is explicitly marked `[appendix-only]` or `[reference-only]`
   (the AC-17 outline gate's exemption set; outside scope of this
   volume but documented for the operator).

Every backing card in the map exists on disk (verified by
`scripts/kb/lint_cards.py --check-outline`). The volume draft at
`volumes/pm-volume-draft.md` (AC-47) inherits citations from these
backing cards.

The six chapters below are listed in the order they will appear in
the assembled draft. Total backing-card coverage: 24 of 24 09 cards
(no orphans, no exemptions).

## Chapter 1 — Portfolio Anatomy and Risk-Return Foundations

This chapter introduces the portfolio perspective — evaluating a
basket as a single decision unit — develops the return and risk
measures that operate on the portfolio's joint distribution, and
shows how diversification across imperfectly correlated assets
produces a portfolio variance below the weighted average of the
component variances.

### 1.1 The Portfolio Perspective

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-perspective.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-perspective.md)

### 1.2 Return and Risk Fundamentals

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-return-and-risk-fundamentals.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-return-and-risk-fundamentals.md)

### 1.3 Diversification and Correlation

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-diversification-and-correlation.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-diversification-and-correlation.md)

## Chapter 2 — Mean-Variance Geometry: Frontier, CML, CAPM, SML

This chapter develops the geometric core of modern portfolio
theory. The mean-variance efficient frontier sets the boundary of
attainable risk-return combinations; introducing a riskless asset
produces the Capital Market Line and the tangency market portfolio;
the CAPM derives the equilibrium pricing implication; the Security
Market Line is the same equation in `(beta, E[R])` space; beta
itself is the single-factor-systematic exposure measure; and the
systematic / idiosyncratic decomposition shows why the priced
beta exposure earns a premium while residual idiosyncratic risk
does not, bridging the single-factor CAPM into the multifactor
pricing structure of Chapter 3.

### 2.1 The Efficient Frontier

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-frontier.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-frontier.md)

### 2.2 The Capital Market Line

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capital-market-line.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capital-market-line.md)

### 2.3 CAPM and the Security Market Line

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capm-and-sml.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capm-and-sml.md)

### 2.4 Beta and Factor Exposure

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-beta-and-factor-exposure.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-beta-and-factor-exposure.md)

### 2.5 Systematic vs Idiosyncratic Risk

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-systematic-vs-idiosyncratic-risk.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-systematic-vs-idiosyncratic-risk.md)

## Chapter 3 — Factor Models and Multifactor Pricing

This chapter extends the single-factor CAPM into the multifactor
pricing structure that empirical work uses, then steps through the
asset-pricing-theory extension on multifactor pricing and the
stochastic discount factor as the unifying object of asset pricing.

### 3.1 Factor Models — Intuition

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-factor-models-intuition.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-factor-models-intuition.md)

### 3.2 Multifactor Asset Pricing — Intuition

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-multifactor-asset-pricing-intuition.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-multifactor-asset-pricing-intuition.md)

### 3.3 Stochastic Discount Factor — Intuition

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-stochastic-discount-factor-intuition.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-stochastic-discount-factor-intuition.md)

## Chapter 4 — Investment Policy and the Allocation Process

This chapter develops the L1-process surface — the IPS as the
governing document, the return / risk objective and ability-vs-
willingness decomposition, the LLTTU constraint families, the
investor-type taxonomy, the strategic and tactical allocation
choices, and the rebalancing mechanics that maintain the policy
target through market drift.

### 4.1 The Investment Policy Statement

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investment-policy-statement.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investment-policy-statement.md)

### 4.2 Risk Tolerance and Objectives

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-risk-tolerance-and-objectives.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-risk-tolerance-and-objectives.md)

### 4.3 Portfolio Constraints (LLTTU)

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-constraints.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-constraints.md)

### 4.4 Investor Types

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investor-types.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investor-types.md)

### 4.5 Asset Allocation Process

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-allocation-process.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-allocation-process.md)

### 4.6 Rebalancing Mechanics

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-rebalancing-mechanics.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-rebalancing-mechanics.md)

## Chapter 5 — Active vs Passive and Market Efficiency

This chapter pairs the L1-core active-vs-passive choice rule and
the three Fama-style forms of market efficiency with the Pedersen
efficiently-inefficient extension that recasts efficiency as an
equilibrium between active and passive.

### 5.1 The Active vs Passive Decision

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-active-vs-passive-decision.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-active-vs-passive-decision.md)

### 5.2 The Three Forms of Market Efficiency

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-market-efficiency-core.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-market-efficiency-core.md)

### 5.3 Efficiently Inefficient Markets and Anomalies

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-markets-and-anomalies.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-markets-and-anomalies.md)

## Chapter 6 — Performance Measurement, Active Risk, and Anomalies

The closing chapter pairs the symbolic-form definitions of the
Sharpe / Treynor / Information ratios with the active-risk and
tracking-error measurement framework, then closes with the
Pedersen-anchored treatment of active management under capacity
constraints and the empirical cross-sectional anomalies that
populate the multifactor pricing structure.

### 6.1 Performance Ratios — Sharpe, Treynor, Information

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-performance-ratios-definitions.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-performance-ratios-definitions.md)

### 6.2 Tracking Error and Active Risk

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-tracking-error-and-active-risk.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-tracking-error-and-active-risk.md)

### 6.3 Active Management and Alpha

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-active-management-and-alpha.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-active-management-and-alpha.md)

### 6.4 Anomalies and Cross-Sectional Pricing

- Backing: [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-anomalies-and-cross-sectional-pricing.md`](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-anomalies-and-cross-sectional-pricing.md)

## Cross-Reference Sanity Check

- Total cards backing the outline: 24 (full DEC-15 target).
- Stub sections: 0 (every leaf carries a backing-card link).
- Out-of-scope sections: 0 (no `[appendix-only]` /
  `[reference-only]` flags needed; every authored 09 card lives
  in exactly one leaf).
- Chapter count: 6 (within the AC-46 6-8 chapter window; well
  below AC-19's 12-chapter VOL-002 threshold).
- Card-batch coverage: batch 1 (7 cards) split across chapter 1
  (3 cards) and chapter 2 (4 cards); batch 2 (6 cards) split
  across chapters 4 / 5 / 6; batch 3 (6 cards) split across
  chapters 2 / 4 / 6 (the systematic-vs-idiosyncratic card sits
  in chapter 2 to satisfy the topological order
  `_dependency_order.md` declares: it depends on
  `pm-beta-and-factor-exposure.md` and
  `pm-diversification-and-correlation.md`); batch 4 extension
  (5 cards) split across chapters 3 / 5 / 6.
