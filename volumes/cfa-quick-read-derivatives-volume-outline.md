# CFA Quick-Read — Derivatives & Volatility Volume Outline

## About This Outline

This outline maps each chapter section in the derivatives & volatility
volume to one or more authored cards under
`.claude/knowledge/07_derivatives_and_volatility/`. Each leaf section
either:

1. names ≥1 backing card by relative path, **or**
2. is explicitly marked `[appendix-only]` or `[reference-only]` (the
   AC-17 outline gate's exemption set; outside scope of this volume
   but documented for the operator).

Every backing card in the map exists on disk (verified by
`scripts/kb/lint_cards.py --check-outline`). The volume draft at
`volumes/derivatives-volume-draft.md` (AC-31 task31c) inherits citations
from these backing cards.

The seven chapters below are listed in the order they will appear in
the assembled draft. Total backing-card coverage: 20 of 20 07 cards
(no orphans, no exemptions).

## Chapter 1 — Derivative Anatomy and Payoffs

This chapter introduces the four canonical derivative instrument
types (forward, future, option, swap), develops their payoff
geometry, and closes with the put-call parity identity that links
options to the synthetic forward.

### 1.1 What a Derivative Is

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-anatomy-and-instrument-types.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-anatomy-and-instrument-types.md)

### 1.2 Forward and Futures Payoffs

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-forward-and-futures-payoff.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-forward-and-futures-payoff.md)

### 1.3 Option Payoff Anatomy

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-option-payoff-anatomy.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-option-payoff-anatomy.md)

### 1.4 Swap Cashflow Mechanics

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-swap-cashflow-mechanics.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-swap-cashflow-mechanics.md)

### 1.5 Put-Call Parity

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-put-call-parity.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-put-call-parity.md)

## Chapter 2 — No-Arbitrage Bounds and Discrete Pricing

This chapter pairs the model-free upper / lower bounds on European
option prices with the discrete-time binomial-tree pricing machinery
that converges to the BSM closed form as the time step shrinks.

### 2.1 No-Arbitrage Option Bounds

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-no-arbitrage-bounds.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-no-arbitrage-bounds.md)

### 2.2 Binomial-Tree Valuation

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-binomial-tree-valuation.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-binomial-tree-valuation.md)

## Chapter 3 — Black-Scholes and the Risk-Neutral Measure

This chapter steps from the discrete tree to the continuous-time
Black-Scholes-Merton closed form, then formalizes the risk-neutral
measure that underpins both binomial and BSM pricing.

### 3.1 The Black-Scholes-Merton Formula

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-bsm-formula.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-bsm-formula.md)

### 3.2 Risk-Neutral Measure and Numeraire Change

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-risk-neutral-measure.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-risk-neutral-measure.md)

## Chapter 4 — The Greeks and Hedging

This chapter introduces the partial-derivative sensitivities of the
option price (the Greeks), then develops the dynamic delta-hedging
mechanic and the BSM-PDE-implied gamma-theta-vega relationship that
quantifies a hedged book's daily P&L.

### 4.1 Greeks Overview

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-greeks-overview.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-greeks-overview.md)

### 4.2 Delta and Hedging

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-delta-and-hedging.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-delta-and-hedging.md)

### 4.3 Vega and Theta

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-vega-and-theta.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-vega-and-theta.md)

## Chapter 5 — The Implied-Volatility Surface

This chapter introduces implied volatility as the BSM inverse and
develops the strike × tenor implied-vol surface whose smile / skew /
term-structure features motivate the next chapter's stochastic
extensions.

### 5.1 Implied Volatility

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-implied-volatility.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-implied-volatility.md)

### 5.2 Vol-Surface Anatomy

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-vol-surface-anatomy.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-vol-surface-anatomy.md)

## Chapter 6 — Local and Stochastic Volatility Models

This chapter pairs the Dupire local-vol model (deterministic
state-and-time-dependent diffusion that exactly fits the implied-vol
surface) with the Heston / SABR stochastic-vol family (two-factor
joint dynamics that generate the smile from underlying-and-vol
correlation).

### 6.1 Local Volatility

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-local-volatility.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-local-volatility.md)

### 6.2 Stochastic Volatility Models

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-stochastic-vol-models.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-stochastic-vol-models.md)

## Chapter 7 — Monte Carlo and Numerical Methods

The closing chapter develops the Monte Carlo derivative-pricing
framework (risk-neutral expectation as sample mean), variance-
reduction techniques, the path-discretization machinery (Euler /
Milstein) that handles SDEs without closed-form terminal samplers,
and the methods for estimating Greeks under MC.

### 7.1 Monte Carlo Pricing

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-monte-carlo-pricing.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-monte-carlo-pricing.md)

### 7.2 Variance Reduction

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-variance-reduction.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-variance-reduction.md)

### 7.3 Path Discretization and Bias

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-discretization-and-bias.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-discretization-and-bias.md)

### 7.4 MC Greek Estimation

- Backing: [`.claude/knowledge/07_derivatives_and_volatility/deriv-mc-greek-estimation.md`](../.claude/knowledge/07_derivatives_and_volatility/deriv-mc-greek-estimation.md)

## Cross-Reference Sanity Check

- Total cards backing the outline: 20 (lower band of the AC-30
  acceptance window 20-24).
- Stub sections: 0 (every leaf carries a backing-card link).
- Out-of-scope sections: 0 (no `[appendix-only]` /
  `[reference-only]` flags needed; every authored 07 card lives
  in exactly one leaf).
- Chapter count: 7 (well below AC-19's 12-chapter VOL-002
  threshold).
