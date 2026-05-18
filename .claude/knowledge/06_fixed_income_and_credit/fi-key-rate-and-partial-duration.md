---
Use when: extending duration to non-parallel curve shifts; framing key-rate / partial duration as the right tool for curve-twist and butterfly exposures
Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.5/pp.275-310
Supporting sources:
  - Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.92-110
Repo touchpoints:
  - .claude/knowledge/06_fixed_income_and_credit/fi-duration-and-convexity.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md
Out of scope: portfolio-immunization recipes, multi-currency hedging, factor-model duration decomposition
Version family: CFA 2022 L1; Hull (recent edition)
CFA Relevance: core
Source Stance: primary-cfa
deliverable-ready: true
---

# Key-Rate and Partial Duration

## Intuition

Modified duration assumes a parallel yield-curve shift —
all rates change by the same `Δy`. Real curves rarely
move that way: the front end and the back end can move
differently (twist), or the middle can move opposite to
the wings (butterfly). Key-rate duration measures
sensitivity to a shift at one specific tenor while
holding others fixed; partial duration is the
generalization to a portfolio of bond positions.
**Source:** CFA L1 Curriculum (2022) Vol.5/pp.275-310.

```
yield (%)
   ^
   |        twist: front rises, back falls
   |  before        ____
   |  -------*  *  /    \  *  *
   |       *      /  *  *
   |     *      /         <-- 5y key-rate shock
   |   *      /
   |  *
   |
   +-----------------------------------> tenor
   1y  2y  3y  5y  7y  10y  20y  30y
   key-rate duration measures sensitivity to one
   tenor's shock, holding others constant.
```

## Definition

Key-rate duration `KRD_i` is the bond's price sensitivity
to a 1-basis-point shift at the `i`-th key-rate node,
holding all other key rates fixed:
`KRD_i = -(∂P / ∂y_i) / P`. The standard set of key-rate
nodes is `{1y, 2y, 3y, 5y, 7y, 10y, 20y, 30y}` though
practitioners pick benchmarks aligned with their hedging
instruments. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.275-310.

The sum of key-rate durations equals the modified
duration under a parallel shift: `D_mod = ∑_i KRD_i`.
This recovers the parallel-shift case as a special-case
restriction. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.275-310.

Partial duration generalizes the concept to a portfolio:
each position contributes its own key-rate durations
weighted by position size; the portfolio's net key-rate
duration vector is the aggregate exposure to each tenor.
**Source:** CFA L1 Curriculum (2022) Vol.5/pp.295-310.

## Mathematical Reasoning

For a non-parallel shift with Δy_i at each tenor, the
price change is approximately
`ΔP / P ≈ -∑_i KRD_i · Δy_i`. This recovers the parallel-
shift duration approximation when all `Δy_i = Δy` are
equal. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.275-310.

A duration-matched portfolio (matched to a benchmark's
modified duration) is NOT immunized against twist or
butterfly shifts. Immunization across non-parallel
shifts requires matching the entire key-rate-duration
vector, not just the scalar sum. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.295-310.

The forward-curve algebra of
[`fi-spot-par-forward-curves.md`](./fi-spot-par-forward-curves.md#mathematical-reasoning)
provides the natural change-of-basis: a single key-rate
shift maps to a band of forward-rate adjustments. The
mapping clarifies why a 5y key-rate shock produces an
asymmetric forward-rate response — it raises forward
rates only between the 4y and 6y horizons, leaving
adjacent forwards roughly unchanged. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.275-310.

The basic duration view of
[`fi-duration-and-convexity.md`](./fi-duration-and-convexity.md#definition)
is the special case where all key-rate durations move
together; key-rate duration is the strict
generalization that survives non-parallel shifts.
**Source:** CFA L1 Curriculum (2022) Vol.5/pp.275-310;
Hull §4 pp.92-110.

## See Also

- [`fi-duration-and-convexity.md`](fi-duration-and-convexity.md) — parallel-shift duration as the special case
- [`fi-spot-par-forward-curves.md`](fi-spot-par-forward-curves.md) — forward-curve algebra mapping key-rate shocks to forward-rate bands

## Escalate to Raw When

Open CFA L1 Curriculum Vol.5 Reading 45 directly when
any of the criteria below applies. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.275-310.

- A factor-model decomposition (level / slope /
  curvature factors) of the curve is needed; this card
  treats key rates as the primitive. **Source:** CFA
  L1 Curriculum (2022) Vol.5/pp.275-310.
- Multi-currency hedging across cross-currency basis is
  required; this card stays in single-currency space.
  **Source:** CFA L1 Curriculum (2022) Vol.5/pp.275-310.
- Stochastic-volatility curve dynamics drive the
  hedging horizon; this card uses point-in-time partial
  derivatives. **Source:** Hull §4 pp.92-110.
