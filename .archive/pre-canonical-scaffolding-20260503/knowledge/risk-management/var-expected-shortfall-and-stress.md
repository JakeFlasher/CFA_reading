---
use_when: Measure or explain VaR, expected shortfall, stress testing, tail risk, backtesting, model risk, liquidity risk, dependence, or enterprise risk.
primary_raw_sources:
  - mcneil_frey_embrechts_qrm
  - cfa_l2_2023
  - cfa_l3_2022
supporting_sources:
  - glasserman_monte_carlo_financial_engineering
  - lando_credit_risk_modeling
web_verified: 2026-05-03
web_sources:
  - bis_market_risk_d457
out_of_scope: Current bank capital requirements or institution-specific regulatory advice; browse current Basel/regulator sources.
---

# VaR, Expected Shortfall, And Stress

## VaR

Value at Risk estimates a loss quantile over a horizon at a confidence
level. It answers: "How bad can losses get before the specified tail?"
It does not answer: "How bad are losses inside the tail?"

## Expected Shortfall

Expected shortfall estimates average loss conditional on being in the
tail beyond the VaR threshold. It is more tail-sensitive than VaR and is
usually more useful for severe-loss risk, though it can be harder to
estimate robustly.

Basel's market-risk framework uses expected shortfall in the internal
models approach and separately treats non-modellable risk factors. Use
Basel/BCBS sources for current capital-language questions.

## Modeling Choices

- Historical simulation: transparent, but limited by historical sample.
- Parametric VaR: tractable, but distribution assumptions dominate.
- Monte Carlo: flexible, but model, calibration, and convergence matter.
- EVT: useful for tails, but threshold selection and sample quality are
  critical.

## Risk Types

Separate market risk, credit risk, liquidity risk, operational risk,
model risk, concentration risk, basis risk, wrong-way risk, and funding
risk. A single VaR number can hide the actual exposure.

## Stress Testing

Stress tests ask what happens under severe but plausible scenarios.
They should include historical scenarios, hypothetical scenarios,
reverse stress tests, liquidity horizons, and management action
constraints. Stress testing complements VaR/ES rather than replacing
them.

## Backtesting And Governance

Backtesting counts exceptions and diagnoses model misspecification, but
few exceptions do not prove safety. Governance should cover data
quality, model assumptions, independent validation, limits, escalation,
and review after regime change.

## Escalate To Raw Sources When

The task needs coherent risk-measure theory, EVT, copulas, credit
portfolio loss models, Monte Carlo risk engines, or current regulatory
capital text.
