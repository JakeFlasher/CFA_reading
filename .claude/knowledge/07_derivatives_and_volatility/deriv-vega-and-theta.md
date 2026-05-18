---
Use when: a card needs the vega and theta Greek definitions, the BSM-PDE-implied gamma-theta-vega relationship for hedged portfolios, and the practitioner intuition for time-decay and volatility-sensitivity profiles
Primary raw source: Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.445-460
Supporting sources:
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.5/pp.440-455
Repo touchpoints:
  - .claude/knowledge/07_derivatives_and_volatility/deriv-greeks-overview.md
  - .claude/knowledge/07_derivatives_and_volatility/deriv-delta-and-hedging.md
  - .claude/knowledge/07_derivatives_and_volatility/deriv-bsm-formula.md
Out of scope: higher-order vega Greeks (vanna, volga), vol-surface dynamics, stochastic-vol-aware vega
Version family: Hull (recent edition); CFA 2022 L1
CFA Relevance: extension
Source Stance: primary-hull
deliverable-ready: true
---

# Vega and Theta

## Intuition

Vega measures how much an option's price responds to a change
in the volatility input. A long-option position is long vega:
higher implied vol means a wider terminal-price distribution,
which makes the convex option payoff more valuable. Theta
measures how much an option loses per unit of calendar time
(per day in practitioner units). Long-option positions are
short theta: time-decay erodes the optionality value as expiry
approaches. Under BSM these two Greeks are linked by the
gamma-theta-vega relationship that follows from the option-
pricing PDE. **Source:** Hull §19 pp.445-460.

```
vega and theta profiles for an at-the-money European call

vega                                  theta
   ^                                     ^
   |    *                                |
   |  *   *                              |
   |*       *                            |  *  *  *  *
   *           *                         *           *
   |              *                       |             *
   |                 *                    |               *
   +-->                                   +-->
   peaks ATM, decays           negative; magnitude grows
   at K << S or K >> S         as expiry approaches
```

## Definition

**Vega** `ν = ∂V / ∂σ` measures the option's first-order
sensitivity to the volatility input. For a European call or
put under BSM, `vega = S · sqrt(T) · N'(d_1)`, where `N'(·)` is
the standard-normal density. Vega is positive for both long
calls and long puts (a long-option position benefits from
higher vol), peaks at-the-money, and decays toward zero deep
in- or out-of-the-money. Vega's units are price per unit of
volatility (in practice quoted as dollars per 1% vol move).
**Source:** Hull §19 pp.445-450.

**Theta** `Θ = ∂V / ∂t` measures the option's first-order
sensitivity to calendar-time progress (note: `t` here denotes
the current calendar time, not zero). For a European call under
BSM,
`Θ_call = -(S · σ · N'(d_1)) / (2 · sqrt(T)) - r · K · exp(-r ·
T) · N(d_2)`,
which is negative (the option loses value as expiry approaches)
and peaks in magnitude at-the-money near expiry. The European-
put theta has an analogous formula. Theta's units are price per
unit of time (per day or per year depending on convention).
**Source:** Hull §19 pp.450-455.

## Mathematical Reasoning

The BSM partial differential equation
`∂V/∂t + (1/2) · σ^2 · S^2 · ∂²V/∂S^2 + r · S · ∂V/∂S = r · V`
constrains theta, gamma, and delta algebraically. Substituting
the Greek symbols, the PDE rearranges to
`Θ + (1/2) · σ^2 · S^2 · Γ + r · S · Δ - r · V = 0`,
which expresses theta as a deterministic function of the other
Greeks. This is why a delta-hedged BSM portfolio (with `Δ` of
the underlying offsetting the option's delta) earns the risk-
free rate instantaneously: the residual `(1/2) · σ^2 · S^2 · Γ
+ Θ` is identically zero modulo the `r · (V - Δ · S)` term.
**Source:** Hull §19 pp.450-455.

Vega and gamma are linked but not identically. Vega is the
sensitivity to the implied-vol input; gamma is the sensitivity
to the spot's second derivative. Under BSM with constant `σ`,
the relationship `vega = σ · S^2 · T · Γ` holds for European
calls and puts (a calculation that follows from
differentiating the BSM closed form with respect to `σ` and
comparing to the second derivative with respect to `S`).
Practitioners use this to convert between vega and gamma
exposures, especially when comparing positions with different
maturities. **Source:** Hull §19 pp.450-455.

The practitioner's view of vega and theta as profile shapes
matters more than the algebraic formulas. An at-the-money
straddle (long call + long put at the same strike) is delta-
neutral by construction, has its largest vega and gamma, and
its theta is the most negative; this is the canonical "long
vol" position whose P&L tracks realized-vs-implied-vol over the
option's life. A risk-reversal (long call, short put at
different strikes) has less vega and more delta. The vol-
surface-aware extensions in
[`deriv-vol-surface-anatomy.md`](deriv-vol-surface-anatomy.md#definition)
modify these profiles by introducing strike-dependent implied
vol; the BSM-flat-vol formulas above are the baseline.
**Source:** Hull §19 pp.450-455.

## See Also

- [`deriv-greeks-overview.md`](deriv-greeks-overview.md) — full Greeks taxonomy that places vega and theta against delta, gamma, rho
- [`deriv-delta-and-hedging.md`](deriv-delta-and-hedging.md) — gamma-theta-vega relationship as the algebraic basis for delta-hedged BSM portfolios earning the risk-free rate
- [`deriv-bsm-formula.md`](deriv-bsm-formula.md) — closed-form vega and theta as partial derivatives of the BSM call / put price

## Escalate to Raw When

Open Hull chapter 19 directly when any of the criteria below
applies. **Source:** Hull §19 pp.445-460.

- Higher-order vega Greeks (vanna `∂²V / ∂S ∂σ`, volga `∂²V /
  ∂σ²`) are needed for second-order vol exposure. **Source:**
  Hull §19 pp.450-460.
- Vol-surface-aware theta (smile-consistent decay, forward-vol
  carry) is needed; the BSM-flat-vol formula understates real-
  market theta because the smile changes shape with calendar
  time. **Source:** Hull §20 pp.460-485.
- Stochastic-vol-aware vega is needed; under Heston / SABR the
  vega becomes a vector across the model's parameters and the
  BSM closed form no longer applies. **Source:** Hull §27
  pp.626-660.
