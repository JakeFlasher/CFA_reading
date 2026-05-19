---
Use when: framing the practitioner workflow that converts a vector of bond prices into a usable zero / par / forward curve — bootstrapping plus interpolation
Primary raw source: 06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf pp.1-30
Supporting sources:
  - Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.84-110
  - 06_Fixed_Income_and_Credit/Fixed income securities  valuation, risk, and risk management (Veronesi, Pietro) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.50-90
Repo touchpoints:
  - .claude/knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md
Out of scope: multi-curve / collateralized discounting, CSA-currency basis curves, swap-curve calibration to BGM
Version family: Brigo+Mercurio 2006 2ed; Hull (recent edition)
CFA Relevance: extension
Source Stance: primary-brigo
deliverable-ready: true
---

# Yield Curve Construction

## Intuition

The market doesn't quote a continuous zero curve — it
quotes a vector of bond prices (or par-rate / swap-rate
quotes). Curve construction is the inverse problem:
given the price vector, find a function `D(t)` such
that the implied bond prices match the market. The
inverse is under-determined (finitely many quotes,
infinitely many possible curves), so the modeler chooses
an interpolation rule. **Source:** Brigo+Mercurio
(2006) §1.4 pp.1-30.

```
quoted bond prices (or swap rates):
   tenor: 3M  6M  1y  2y  3y  5y  7y  10y 20y 30y
   price: o   o   o   o   o   o   o   o   o   o
                |
                | bootstrap each tenor's
                v zero rate using prior tenors
   inferred zero curve:
   z(t)
       *  *
       o    *  *
            o    *
                 o    *
                      o   *
                          o
```

## Definition

Bootstrapping recovers zero rates iteratively: start at
the shortest tenor where the bond is essentially a
zero-coupon (or treat the first par bond's coupon as
known by assumption); use the implied `D(t_1)` to price
the next bond, solving for the new tenor's `D(t_2)`;
continue. The procedure is well-defined when bond prices
and tenors are consistent with no-arbitrage. **Source:**
Brigo+Mercurio (2006) §1.4 pp.1-30; Hull §4
pp.84-110.

Interpolation choices include: linear-in-zero (simple
but produces non-smooth forwards); cubic spline on zero
rates (smooth zero, jumpy forwards); monotone cubic
splines on log-discount factors (smooth forwards,
practitioner standard). **Source:** Brigo+Mercurio
(2006) §1.4 pp.1-30.

The market data vector typically combines deposits at
the short end, futures or FRAs in the middle, and par
swaps at the long end. The transition between
instrument types introduces calibration nuances
(convexity adjustment from FRAs to forwards, swap-vs-
deposit basis). **Source:** Hull §4 pp.84-110.

## Mathematical Reasoning

The bootstrap is exact at quoted tenors and depends on
the interpolation rule between them. Different
interpolation choices produce different forward-rate
shapes even when the zero curve looks similar — small
differences in `z(t)` translate into large differences
in `f(t_1, t_2)` because the forward rate is a
difference of zero-rate cumulants. **Source:** Brigo+
Mercurio (2006) §1.4 pp.1-30.

The forward-rate algebra of
[`fi-spot-par-forward-curves.md`](./fi-spot-par-forward-curves.md#mathematical-reasoning)
makes this sensitivity precise: a non-smooth zero curve
produces a step-function forward curve, while a smooth
log-discount factor produces a smooth forward curve.
Practitioner curves favor smooth forwards because
forward rates are the inputs to derivative pricing.
**Source:** Brigo+Mercurio (2006) §1.4 pp.1-30.

Curve calibration is the inverse of the pricing
operation in
[`fi-yield-and-price-mechanics.md`](./fi-yield-and-price-mechanics.md#mathematical-reasoning):
pricing maps `(D(t_1), D(t_2), ..., D(t_N))` to
`(P_1, P_2, ..., P_N)`; bootstrapping inverts this map.
The Jacobian's conditioning depends on the bond set's
tenor coverage and coupon homogeneity. **Source:**
Brigo+Mercurio (2006) §1.4 pp.1-30.

Multi-currency / collateralized discounting introduces
basis spreads between curves and breaks the single-
curve discount-factor view. Post-2008 practitioner
calibration uses an OIS / collateralized curve for
discounting and a separate forwarding curve per
reference rate. **Source:** Brigo+Mercurio (2006)
§1.4 pp.1-30.

## See Also

- [`fi-spot-par-forward-curves.md`](fi-spot-par-forward-curves.md) — algebraic structure that bootstrapping fills in
- [`fi-yield-and-price-mechanics.md`](fi-yield-and-price-mechanics.md) — pricing forward direction that bootstrapping inverts

## Escalate to Raw When

Open Brigo+Mercurio Chapter 1 directly when any of the
criteria below applies. **Source:** Brigo+Mercurio
(2006) §1.4 pp.1-30.

- Multi-curve / OIS-discount calibration is needed;
  this card frames the single-curve case. **Source:**
  Brigo+Mercurio (2006) §1.4 pp.1-30.
- A specific interpolation algorithm (Hagan-West
  monotone cubic, tension splines) needs evaluation
  for stability and arbitrage-freeness. **Source:**
  Brigo+Mercurio (2006) §1.4 pp.1-30.
- Convexity-adjustment from FRA / futures to forward
  rates is needed for short-end calibration accuracy.
  **Source:** Hull §4 pp.84-110.
