---
Use when: framing the short-rate model family — Vasicek, CIR — as parsimonious arbitrage-free descriptions of the term structure
Primary raw source: 06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf pp.55-130
Supporting sources:
  - Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.690-720
Repo touchpoints:
  - .claude/knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-term-structure-theories.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-hjm-forward-rate-framework.md
Out of scope: model calibration recipes, lattice / Monte Carlo implementations, multi-factor extensions
Version family: Brigo+Mercurio 2006 2ed; Hull (recent edition)
CFA Relevance: extension
Source Stance: primary-brigo
deliverable-ready: true
---

# Short-Rate Models

## Intuition

A short-rate model parameterizes the entire term structure
with one stochastic state variable: the instantaneous risk-
free rate `r(t)`. Once `r(t)` is specified as a stochastic
process under the risk-neutral measure, every bond's price
follows by no-arbitrage. The model's appeal is parsimony —
one Markov state captures the curve. Its limitation is that
the curve dynamics are then mechanically tied to a single
factor. **Source:** Brigo+Mercurio (2006) Ch.3
pp.55-130.

```
r(t) (short rate)
   ^
   |               *  *
   |             *  *  *  *  *  random walk
   |          *  *  *     *  *  with drift toward
   |       *           mean   *  long-run mean
   |    *
   |    o-------------------------> long-run mean theta
   |
   +---------------------------------------> t
   instantaneous rate fluctuates around theta with
   speed-of-mean-reversion kappa.
```

## Definition

The Vasicek model specifies
`dr(t) = κ · (θ - r(t)) · dt + σ · dW(t)` under the risk-
neutral measure, where `κ > 0` is mean-reversion speed,
`θ` is the long-run mean, and `σ` is volatility. Bond
prices admit closed-form expressions in terms of these
three parameters; rates can go negative. **Source:** Brigo+
Mercurio (2006) §3.2 pp.55-90.

The Cox-Ingersoll-Ross (CIR) model specifies
`dr(t) = κ · (θ - r(t)) · dt + σ · sqrt(r(t)) · dW(t)`
under the risk-neutral measure; the state-dependent
diffusion bounds rates below by zero provided the Feller
condition `2 · κ · θ ≥ σ^2` holds. Bond prices remain
closed-form but the distribution of `r(t)` is non-central
chi-square rather than Gaussian. **Source:** Brigo+Mercurio
(2006) §3.4 pp.90-130;
Hull §28 pp.690-720.

The Hull-White (one-factor extended Vasicek) model
specifies `dr(t) = (θ(t) - α · r(t)) · dt + σ · dW(t)`
with `α > 0` the mean-reversion speed and `θ(t)` a
deterministic function calibrated so the model fits
today's observed term structure exactly; it preserves
Gaussian tractability at the cost of negative-rate
possibility. **Source:** Hull §28 pp.690-720;
Brigo+Mercurio (2006) §3.3 pp.65-90.

## Mathematical Reasoning

Under any one-factor Markovian short-rate dynamics
`dr(t) = μ(r, t) · dt + σ(r, t) · dW(t)` (risk-neutral),
the zero-coupon bond price `P(t, T)` satisfies the
risk-neutral bond-pricing PDE
`∂P/∂t + μ · ∂P/∂r + (1/2) · σ^2 · ∂²P/∂r² = r · P`
with terminal condition `P(T, T) = 1`. The PDE is the
Feynman-Kac counterpart of the discounted-expectation
pricing rule
`P(t, T) = E^Q[exp(- ∫_t^T r(s) · ds) | F_t]`, and every
short-rate model in this card slots into it by substituting
its `(μ, σ)` pair. **Source:** Brigo+Mercurio (2006) §3.1
pp.50-55; Hull §28 pp.690-695.

The Markovian short-rate state implies bond prices admit
the affine representation
`P(t, T) = exp(A(t, T) - B(t, T) · r(t))` where `A` and
`B` are deterministic functions of model parameters and
solve a system of Riccati ODEs derived by substituting the
ansatz into the bond-pricing PDE. Vasicek and CIR both
fall in the affine class; the calibration task reduces to
fitting `(κ, θ, σ)` to market prices. **Source:** Brigo+
Mercurio (2006) Ch.3 pp.55-130.

Term-premium effects from
[`fi-term-structure-theories.md`](./fi-term-structure-theories.md#mathematical-reasoning)
are absorbed into the model's risk-neutral drift; the
physical-measure drift differs by the market price of
risk. The classical theories survive as parameter
restrictions: pure-expectations corresponds to zero risk-
premium, liquidity-preference adds a positive premium
term. **Source:** Brigo+Mercurio (2006) Ch.3
pp.55-130.

The Hull-White extension fixes today's curve exactly by
absorbing the curve-shape mismatch into the deterministic
`θ(t)` function. This is essential for pricing path-
dependent rate derivatives (caps, floors, swaptions) where
the calibration target is not just a single curve but
an entire option surface. **Source:** Hull §28
pp.690-720.

The forward-rate framework
[`fi-hjm-forward-rate-framework.md`](./fi-hjm-forward-rate-framework.md#mathematical-reasoning)
generalizes the short-rate view by modeling the entire
forward curve as a stochastic process; short-rate models
are a special-case projection of HJM onto a one-factor
Markovian state. **Source:** Brigo+Mercurio (2006) Ch.5
pp.155-190.

## See Also

- [`fi-spot-par-forward-curves.md`](fi-spot-par-forward-curves.md) — the curve representation short-rate models project onto
- [`fi-term-structure-theories.md`](fi-term-structure-theories.md) — classical theories as parameter restrictions on short-rate models
- [`fi-hjm-forward-rate-framework.md`](fi-hjm-forward-rate-framework.md) — the forward-rate generalization of short-rate models

## Escalate to Raw When

Open Brigo+Mercurio Chapter 3 or Hull Chapter 28 directly
when any of the criteria below applies. **Source:** Brigo+
Mercurio (2006) Ch.3 pp.55-130; Hull §28 pp.690-720.

- A specific calibration to swaption / cap / floor implied
  vols is required; this card states the model family but
  does not develop the calibration loop. **Source:**
  Brigo+Mercurio (2006) Ch.3 pp.55-130.
- Two-factor or stochastic-volatility extensions are in
  scope (Hull-White two-factor, G2++); the one-factor
  Markov assumption breaks. **Source:** Hull §28
  pp.690-720.
- Real-world (physical-measure) calibration vs risk-
  neutral pricing requires explicit market-price-of-risk
  parameterization. **Source:** Brigo+Mercurio (2006)
  Ch.3 pp.55-130.
