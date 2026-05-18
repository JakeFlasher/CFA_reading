---
name: modeling-fixed-income-credit-and-derivatives
description: Use for bond math, yield curves, duration, convexity, credit spread analysis, default models, ratings migration, CDS, counterparty risk, CVA/DVA/FVA/XVA, derivatives, options, futures, swaps, Greeks, and Monte Carlo pricing.
---

# Modeling Fixed Income, Credit, And Derivatives

## Read First

- `.claude/knowledge/fixed-income-credit/fixed-income-yield-duration-convexity.md`
- `.claude/knowledge/fixed-income-credit/credit-risk-structured-xva.md`
- `.claude/knowledge/derivatives/options-futures-risk-neutral-pricing.md`

## Primary Raw Sources

- `brigo_mercurio_interest_rate_models`
- `lando_credit_risk_modeling`
- `crepey_bielecki_brigo_counterparty_risk`
- `hull_options_futures_derivatives`
- `glasserman_monte_carlo_financial_engineering`

## Workflow

1. Identify the claim and cash-flow priority.
2. Separate real-world forecasting from risk-neutral pricing.
3. Match curve, spread, volatility, and recovery assumptions to the
   question.
4. Use duration/convexity for first-pass bond risk; use term-structure
   and option models when cash flows are state-dependent.
5. For counterparty risk, check netting, collateral, wrong-way risk, and
   exposure path.

## Browse When

The task needs live curves, current credit spreads, exchange contract
specs, current ISDA/regulatory language, or Basel capital rules.
