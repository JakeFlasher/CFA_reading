---
Use when: distinguishing zero (spot), par, and forward rates as three views of the same discount-factor term structure
Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.5/pp.130-160
Supporting sources:
  - Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.84-110
  - 06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf pp.10-35
Repo touchpoints:
  - .claude/knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-term-structure-theories.md
Out of scope: short-rate model calibration, swap-curve construction details, multi-currency basis
Version family: CFA 2022 L1; Hull (recent edition); Brigo+Mercurio 2006 2ed
CFA Relevance: core
Source Stance: primary-cfa
deliverable-ready: true
---

# Spot, Par, and Forward Curves

## Intuition

Three rate curves describe the same term-structure surface:
the spot (zero) rate `z(t)` discounts a single cashflow at
horizon `t`; the par rate `c(T)` is the coupon rate that
makes a fixed-coupon bond of maturity `T` price at par; the
forward rate `f(t_1, t_2)` is the rate implied between two
future horizons. They are three views of the same discount-
factor function `D(t)`. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.130-160.

```
<!-- primitive: yield-curve source: _diagram_primitives.md -->
yield (%)
   ^                                       forward
   |                                . - - .
   |                              .         . - - .
   |                            *                  par
   |                       *                   ====
   |                  *                  zero
   |             o
   |        o
   |   o
   +-----------------------------------------------> T (years)
   0    1     2     3     5     7    10    20    30
   legend:  o zero rate    * par rate    . forward
```

## Definition

The spot (zero) rate `z(t)` is defined by `D(t) = exp(-z(t)
· t)` (continuous compounding) or `D(t) = (1 + z(t))^(-t)`
(annual compounding). It discounts a single risk-free
cashflow at horizon `t`. **Source:** CFA L1 Curriculum
(2022) Vol.5/pp.130-150;
Hull §4 pp.84-110.

The par rate `c(T)` is the coupon rate at which a fixed-
coupon bond of tenor `T` prices at par (price = face). For
annual compounding it solves
`1 = sum_{i=1}^{T} c(T) · D(i) + D(T)`. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.140-160; Hull §4 pp.84-110.

The forward rate `f(t_1, t_2)` between horizons `t_1 < t_2`
is the rate implied today by no-arbitrage: it makes the
investment "buy `D(t_2)` directly" equivalent to "buy
`D(t_1)` and roll forward at `f(t_1, t_2)`". For continuous
compounding,
`f(t_1, t_2) = (z(t_2) · t_2 - z(t_1) · t_1) / (t_2 - t_1)`.
**Source:** Hull §4 pp.95-110;
Brigo+Mercurio (2006) §1.4 pp.10-35.

## Mathematical Reasoning

The three curves are equivalent representations of `D(t)`:
given any one, the others are recoverable by no-arbitrage
algebra. The mapping is informationally lossless on a
no-arbitrage market. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.140-160; Hull §4 pp.95-110.

Par rates are derived quotes, not additive pricing primitives:
combining bonds requires summing discounted cashflows, not
averaging coupon rates or par rates. The spot / discount-factor
curve is the linear pricing primitive. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.140-160; Brigo+Mercurio (2006)
§1.4 pp.10-35.

The forward curve is the marginal rate: when the spot curve
is upward-sloping, the forward curve lies above it; when
flat, all three coincide; when inverted, forwards lie below
spots. The relationship is not assumption-laden — it follows
from the discount-factor algebra alone. **Source:** Hull §4
pp.95-110.

The yield-to-maturity from
[`fi-yield-and-price-mechanics.md`](./fi-yield-and-price-mechanics.md#mathematical-reasoning)
is a single internal rate that flattens the term structure
to a constant level; the spot curve preserves the term
structure's shape and is the preferred input to bond
portfolio pricing. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.130-160.

## See Also

- [`fi-yield-and-price-mechanics.md`](fi-yield-and-price-mechanics.md) — pricing under a single yield vs the full term structure
- [`fi-term-structure-theories.md`](fi-term-structure-theories.md) — economic theories of the curve's shape

## Escalate to Raw When

Open Hull Chapter 4 or Brigo+Mercurio Chapter 1 directly when
any of the criteria below applies. **Source:** Hull §4
pp.84-110; Brigo+Mercurio (2006) §1.4 pp.10-35.

- Bootstrapping a zero curve from a vector of par bond prices
  requires a specific interpolation choice (linear in zero,
  cubic spline, etc.) whose effect this card does not
  develop. **Source:** Hull §4 pp.95-110.
- Forward-rate agreement (FRA) and swap pricing apply the
  same forward-rate machinery in a derivative context;
  follow [`fi-term-structure-theories.md`](./fi-term-structure-theories.md#mathematical-reasoning)
  and Hull's swap chapter for that extension. **Source:**
  Hull §4 pp.95-110.
- Multi-curve / collateralized discounting (post-2008
  practice) departs from the single-curve assumption used
  here and requires a basis-curve framework. **Source:**
  Brigo+Mercurio (2006) §1.4 pp.10-35.
