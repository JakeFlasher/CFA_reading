---
use_when: Build or critique a convertible bond valuation model; explain credit-equity-rate-volatility interactions; compare tree, finite-difference, Monte Carlo, and decomposition approaches.
primary_raw_sources:
  - despiegeler_hybrid_securities
  - koziol_convertible_bonds_strategic_investors
  - hull_options_futures_derivatives
  - lando_credit_risk_modeling
supporting_sources:
  - brigo_mercurio_interest_rate_models
  - glasserman_monte_carlo_financial_engineering
  - crepey_bielecki_brigo_counterparty_risk
web_verified: 2026-05-03
web_sources:
  - sec_convertible_securities
  - cboe_options_facts
  - bis_ccr_cva_basel3
out_of_scope: Production pricing library validation or legal interpretation of indenture terms.
---

# Convertible Valuation: Credit, Equity, Rates

## Why Convertibles Are Hard

Convertibles sit at the intersection of credit, equity volatility,
interest rates, dividends, borrow, issuer call policy, investor
conversion behavior, and legal terms. A simple straight bond plus Black
Scholes call approximation can be useful for intuition but misses many
real features. Live-market work must inspect filings and term sheets,
especially when conversion ratios are resettable or market-price based.

## Main Valuation Approaches

- Decomposition: straight bond plus option; good for intuition.
- Binomial/trinomial tree: handles early exercise, calls, puts, and
  path features more naturally.
- Finite difference: useful for PDE-style equity-credit-rate models.
- Monte Carlo: useful for path-dependent and multi-factor features, but
  early exercise and issuer policy need specialized treatment.
- Reduced-form credit model: useful when default intensity and recovery
  are calibrated to credit markets.

## Core Risk Inputs

- stock price and volatility;
- dividends and stock borrow;
- credit spread, default probability, recovery;
- risk-free curve and funding curve;
- call schedule and soft-call triggers;
- put schedule;
- conversion ratio and anti-dilution/reset terms;
- liquidity and transaction costs.

## Credit-Equity Coupling

Equity and credit are negatively related in many issuer states:
declining stock price can coincide with wider credit spreads. Ignoring
this wrong-way relation can overstate hedged value and understate tail
risk.

## Model Governance

Document measure choice, calibration sources, recovery assumption,
default timing, call policy, volatility surface, dividends, borrow cost,
and hedge rebalancing assumption. Compare model price to bond floor,
parity, market price, and scenario Greeks.

## Escalate To Raw Sources When

The task needs mathematical pricing detail, strategic conversion/call
behavior, wrong-way risk, CVA/FVA overlays, or a live security model.
