---
use_when: Explain or compute forwards, futures, swaps, options, put-call parity, Greeks, binomial trees, Black-Scholes-Merton, Monte Carlo pricing, or hedging.
primary_raw_sources:
  - hull_options_futures_derivatives
  - glasserman_monte_carlo_financial_engineering
  - cfa_l1_2022
  - cfa_l2_2023
supporting_sources:
  - brigo_mercurio_interest_rate_models
web_verified: 2026-05-03
web_sources:
  - cboe_options_facts
  - isda_collateral_initiatives
out_of_scope: Current exchange contract specs, margin rules, or legal documentation; browse exchange/OCC/ISDA sources.
---

# Derivatives: Risk-Neutral Pricing And Hedging

## No-Arbitrage Core

Derivative pricing starts with replication or no-arbitrage. The
discount rate in a pricing formula is not an expected return forecast;
under risk-neutral pricing, expected discounted payoffs use
risk-neutral dynamics calibrated consistently with tradable prices.

## Forward And Futures Logic

Forwards lock in future exchange. Fair forward price depends on spot,
financing, income, storage, convenience yield, dividends, and carry.
Futures differ from forwards because daily settlement can matter when
rates and underlying price changes are correlated.

## Options Logic

Options create nonlinear payoff. Value comes from intrinsic value, time
value, volatility, rates, dividends, carry, and exercise features.
American exercise, barriers, path dependence, stochastic rates,
stochastic volatility, and credit/collateral effects require more than
plain Black-Scholes.

Cboe's current public options education frames listed options as
contracts giving the right, not the obligation, to buy or sell an
underlying at a predetermined price in a specified period. Use exchange,
OCC, and ISDA sources for current contract, clearing, suitability, and
collateral facts.

## Greeks

- Delta: first-order underlying sensitivity.
- Gamma: delta curvature.
- Vega: volatility sensitivity.
- Theta: time decay.
- Rho: rate sensitivity.
- Cross-Greeks matter in portfolios and convertibles.

Greeks are model sensitivities, not immutable truths. They change with
model choice, calibration, discrete hedging, transaction costs, and
liquidity.

## Monte Carlo Use

Monte Carlo is natural for high-dimensional, path-dependent, or
portfolio-risk problems. Use variance reduction, convergence checks,
and independent validation. American-style early exercise needs special
methods such as regression-based approaches rather than naive path
averaging.

## Escalate To Raw Sources When

The task needs formula derivation, a numerical tree, Monte Carlo
algorithm design, stochastic-rate derivatives, exotic features, or
current contract/legal details.
