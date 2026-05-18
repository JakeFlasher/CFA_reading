---
Use when: framing the economic theories that explain why the yield curve takes its observed shape — expectations, liquidity-preference, and segmented-markets views
Primary raw source: Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.95-110
Supporting sources:
  - 06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf pp.10-190
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.5/pp.150-180
Repo touchpoints:
  - .claude/knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md
Out of scope: short-rate model calibration, swap-curve construction, multi-curve / collateral discounting
Version family: Hull (recent edition); Brigo+Mercurio 2006 2ed; CFA 2022 L1
CFA Relevance: extension
Source Stance: primary-hull
deliverable-ready: true
---

# Term-Structure Theories

## Intuition

The yield curve's shape — upward-sloping in normal regimes,
flat at cycle peaks, occasionally inverted before recessions
— is interpreted by three classical theories. The
expectations theory says forwards equal expected future
spots; liquidity preference adds a positive term premium;
segmented markets / preferred-habitat says supply and demand
at each tenor anchor the curve locally. The three theories
make different predictions about the relationship between
forward rates and realized future short rates. **Source:**
Hull §4 pp.95-110.

```
yield (%)
   ^
   |              .- - - .- - - .                expectations:
   |          .  .                .              forwards
   |       .                                     match expected
   |    .                                        spots
   |  o ----- spot curve today
   |
   | (under liquidity preference, forwards lie
   |  ABOVE expected future spots by a term
   |  premium that grows with horizon)
   |
   +---------------------------------------> T
        1y    5y    10y    20y    30y
```

## Definition

Pure-expectations theory: the forward rate `f(t_1, t_2)`
equals the market's expectation of the future spot rate
`E[z_{t_1}(t_2 - t_1)]`. The theory treats the forward rate as
an unbiased forecast by assuming away a term premium.
**Source:** Hull §4
pp.95-110;
CFA L1 Curriculum (2022) Vol.5/pp.150-180.

Liquidity-preference theory: holders of long-term bonds
demand a positive term premium `λ(t)` over the expected
short-rate path because long bonds carry more
mark-to-market and reinvestment risk. Forwards lie above
expected future spots:
`f(t_1, t_2) = E[z_{t_1}(t_2 - t_1)] + λ(t_2 - t_1)` with
`λ ≥ 0` and typically increasing in horizon. **Source:**
Hull §4 pp.95-110.

Segmented-markets / preferred-habitat: investors have tenor-
specific preferences (insurance liabilities, bank funding
horizons, pension-immunization needs) and the curve at each
tenor reflects local supply and demand. Forward rates are
determined locally and need not satisfy a global expectations
or premium structure. **Source:** Hull §4 pp.95-110;
CFA L1 Curriculum (2022) Vol.5/pp.160-180.

## Mathematical Reasoning

Under pure-expectations, the forward-curve algebra of
[`fi-spot-par-forward-curves.md`](./fi-spot-par-forward-curves.md#mathematical-reasoning)
identifies forward rates as the no-arbitrage rate between
two horizons; expectations theory adds the equilibrium claim
`f(t_1, t_2) = E[z_{t_1}(t_2 - t_1)]`. The empirical content
is testable: realized future short rates should match
forward predictions on average. Empirical tests reject this
prediction in many regimes, suggesting term premia exist.
**Source:** Hull §4 pp.95-110;
Brigo+Mercurio (2006) §1.5 pp.10-35.

Liquidity-preference adds a non-negative `λ(t)` term:
`f - E[z]` should be measurably positive on average, growing
with horizon. In arbitrage-free modeling, the same premium
question is handled through the difference between physical
and risk-neutral dynamics. **Source:** Hull §4 pp.95-110;
Brigo+Mercurio (2006) Ch.3-Ch.5 pp.58-190.

Segmented-markets is the weakest equilibrium claim: each
tenor's supply / demand is local and the curve fits between
the global no-arbitrage envelope and the agents' tenor-
specific preferences. It is consistent with curve-shape
shifts that the other two theories struggle to explain
(e.g. "twist" moves where short and long ends move opposite
directions). **Source:** Hull §4 pp.95-110;
CFA L1 Curriculum (2022) Vol.5/pp.160-180.

Modern arbitrage-free short-rate and forward-rate models
(Vasicek, CIR, HJM) do not rely on the classical theories as
pricing rules. They re-express the term-premium question as a
risk-neutral / physical-measure drift difference and calibrate
curve dynamics separately. The classical theories remain
conceptual scaffolding, not a substitute for model
calibration. **Source:** Brigo+Mercurio (2006) Ch.3-Ch.5
pp.58-190.

## See Also

- [`fi-spot-par-forward-curves.md`](fi-spot-par-forward-curves.md) — the no-arbitrage forward / spot algebra these theories interpret
- [`fi-yield-and-price-mechanics.md`](fi-yield-and-price-mechanics.md) — yield-to-maturity as a single-rate flattening of the curve

## Escalate to Raw When

Open Hull Chapter 4 or Brigo+Mercurio Chapter 1 directly
when any of the criteria below applies. **Source:** Hull
§4 pp.95-110; Brigo+Mercurio (2006) §1.5 pp.10-35.

- A specific short-rate model (Vasicek, CIR, Hull-White,
  HJM, BGM) needs to be calibrated and the term-structure
  theory's qualitative predictions must be cast as numerical
  parameter restrictions. **Source:** Brigo+Mercurio (2006)
  Ch.3-Ch.5 pp.58-190.
- Empirical measurement of term premia across cycles is
  required (e.g. surveys vs. options-implied forecasts).
  **Source:** Hull §4 pp.95-110.
- Multi-currency basis or collateralized-discounting
  decompositions are in scope; the single-currency
  single-curve view of this card does not apply.
  **Source:** Brigo+Mercurio (2006) §1.5 pp.10-35.
