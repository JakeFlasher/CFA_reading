---
use_when: Decide which local card, skill, or raw source should own a finance question; handle mixed questions that span CFA, accounting, valuation, credit, derivatives, portfolio, risk, behavioral finance, or convertibles.
primary_raw_sources:
  - references/finance_corpus.md
  - references/sources.yaml
supporting_sources:
  - .claude/knowledge/INDEX.md
web_verified: 2026-05-03
web_sources:
  - cfa_l1_exam_2026
  - cfa_l2_exam_2026
  - cfa_l3_exam_2026
  - cfa_l3_pathways_2026
  - cfa_code_standards_2024
  - ifrs_conceptual_framework_2018
  - fasb_codification_notice
  - bis_market_risk_d457
  - bis_ccr_cva_basel3
  - treasury_daily_rates
  - damodaran_country_risk_premiums
  - cboe_options_facts
  - sec_convertible_securities
  - cfa_tvm_2025
  - cfa_probability_2026
  - cfa_estimation_inference_2026
  - cfa_simulation_methods_2026
  - cfa_capital_allocation_2026
  - cfa_corporate_governance_2026
  - cfa_alt_allocation_2026
  - sec_private_fund_2024
  - finra_alternative_products
  - cfa_backtesting_simulation_2025
  - ken_french_data_library
out_of_scope: Answering domain questions directly; this card routes to the owner.
---

# Finance Problem Router

## Routing Rules

1. CFA level, topic map, study plan, exam-style answer ->
   `studying-cfa-curriculum`.
2. Ethics, conduct, GIPS, suitability, conflicts ->
   `studying-cfa-curriculum` and
   `cfa-curriculum/ethics-professional-standards.md`.
3. Time value, probability, inference, Monte Carlo, simulation ->
   `applying-quantitative-methods`.
4. Corporate issuers, governance, capital allocation, WACC,
   capital structure, working capital, ESG, restructuring ->
   `analyzing-corporate-issuers`.
5. Financial statements, accounting quality, residual income ->
   `analyzing-financial-statements-and-equity`.
6. Equity value, DCF, multiples, cost of capital ->
   `analyzing-financial-statements-and-equity`.
7. Rates, bonds, duration, convexity, spreads ->
   `modeling-fixed-income-credit-and-derivatives`.
8. Credit, CDS, counterparty risk, XVA ->
   `modeling-fixed-income-credit-and-derivatives`.
9. Options, futures, swaps, Greeks, derivatives Monte Carlo ->
   `modeling-fixed-income-credit-and-derivatives`.
10. CAPM, factors, SDF, asset allocation, manager evaluation,
    performance attribution, backtesting ->
   `designing-portfolios-and-risk-models`.
11. IPS, suitability, client constraints, rebalancing ->
    `designing-portfolios-and-risk-models`.
12. Alternatives, private markets, hedge funds, private credit ->
    `designing-portfolios-and-risk-models`.
13. VaR, expected shortfall, stress testing, tail dependence ->
   `designing-portfolios-and-risk-models`.
14. Biases, limits to arbitrage, crisis beliefs ->
    `designing-portfolios-and-risk-models`.
15. Convertible bonds, hybrid securities, China convertibles ->
    `researching-convertible-bonds`.

## Escalation Rules

Use local raw sources when the user needs derivations, page evidence, or
book-specific framing. Use web search when the user needs current CFA
Program facts, current standards/regulations, live market data, current
company/security facts, exchange rules, or recent examples.

## Answer Format Rule

When using this KB, end the reply with:

```markdown
## Knowledge Consulted
- .claude/knowledge/...
- references/...
```

If no KB consultation was needed:

```markdown
## Knowledge Consulted
N/A -- task not KB-relevant this round.
```
