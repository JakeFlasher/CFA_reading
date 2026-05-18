---
Use when: a card needs the vanilla interest-rate swap fixed-vs-floating cashflow stream, the par-swap-rate definition, and the strip-of-forwards decomposition of a swap
Primary raw source: Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.156-205
Supporting sources:
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.5/pp.405-410
Repo touchpoints:
  - .claude/knowledge/07_derivatives_and_volatility/deriv-anatomy-and-instrument-types.md
  - .claude/knowledge/07_derivatives_and_volatility/deriv-forward-and-futures-payoff.md
Out of scope: option-on-swap (swaption), basis swap pricing models, Greeks, vol surface
Version family: Hull (recent edition); CFA 2022 L1
CFA Relevance: core
Source Stance: primary-hull
deliverable-ready: true
---

# Swap Cashflow Mechanics

## Intuition

A vanilla interest-rate swap exchanges a stream of fixed-rate
coupons for a stream of floating-rate coupons on a common
notional principal `N`. Party A pays the fixed rate `F` and
receives floating; Party B pays floating and receives fixed.
Each reset date the two legs net into a single cashflow whose
sign depends on whether the prevailing floating rate is above
or below the fixed rate. The swap is OTC, multi-period, and
worth zero at inception when the par swap rate is chosen
correctly. **Source:** Hull §7 pp.156-180.

```
<!-- primitive: swap-cashflow-ladder source: _diagram_primitives.md -->
inception                                            maturity
   |                                                     |
   |   F       F       F       F       F       F        |
   v   v       v       v       v       v       v        v
A--*---|---|---|---|---|---|---|---|---|---|---|---|----*    fixed leg
   t=0 t1  t2  t3  t4  t5  t6  t7  t8  t9 t10 t11 t12  T
                       |
                       |    L1      L2      L3      LN
                       v    v       v       v       v
B--*---|---|---|---|---|---|---|---|---|---|---|---|----*    float leg
       net = (F - Li) per period; A pays fixed, B pays float
```

## Definition

A **vanilla interest-rate swap** is specified by `(N, F, T, n,
ref)` where `N` is the notional principal (used for cashflow
scaling, not exchanged at inception or maturity), `F` is the
fixed coupon rate, `T` is the swap tenor, `n` is the number of
reset periods (typically semiannual or quarterly), and `ref`
is the floating-rate benchmark (historically LIBOR, now
SOFR / SONIA / OIS). At each reset date `t_i` the net cashflow
is `N · (F - L_i) · τ_i` to the fixed receiver, where `L_i` is
the prevailing floating rate at the start of the period and
`τ_i` is the day-count fraction. **Source:** Hull §7
pp.156-180; CFA L1 Curriculum (2022) Vol.5/pp.405-410.

The **par swap rate** is the fixed rate that makes the swap's
net present value zero at inception. It is determined by the
zero-coupon discount curve: the PV of the fixed leg
`N · F · Σ τ_i · D(0, t_i)` must equal the PV of the floating
leg, which under the no-arbitrage construction
`floating PV = N · (1 - D(0, T))` (the floating leg's PV equals
notional times one minus the terminal discount factor when the
floating leg is reset to the prevailing rate at each period
start). Setting the two equal gives
`F = (1 - D(0, T)) / (Σ τ_i · D(0, t_i))`. **Source:** Hull §7
pp.156-180.

## Mathematical Reasoning

A vanilla swap decomposes into a strip of forward contracts on
the floating-rate benchmark: each reset-period cashflow is
identical in shape to the cashflow from a forward-rate-
agreement (FRA) on the period's reference rate. The swap's
PV at inception is the sum of the FRA-strip PVs; setting that
sum to zero gives the par-swap-rate equation. This
decomposition is the bridge between the swap (multi-period
exchange) and the forward (single-period exchange) covered in
the prior card. **Source:** Hull §7 pp.156-180.

Post-inception the swap's mark-to-market value is non-zero in
general: when the floating-rate curve moves, the
fixed-receiver's position changes by approximately
`-DV01_swap × Δ curve`, where `DV01_swap` is the present-value
sensitivity to a one-basis-point parallel shift in the curve.
The fixed-leg's DV01 dominates for short remaining tenors and
flat curves; the floating leg's DV01 is concentrated in the
next reset period. The decomposition into duration components
is the bridge into 06's `fi-duration-and-convexity.md`
machinery. **Source:** Hull §7 pp.180-205.

Modern post-LIBOR swap markets use OIS discounting and overnight-
rate benchmarks such as SOFR / SONIA for the floating reference
rate; the dual-curve or multi-curve construction (per
[`fi-yield-curve-construction.md`](../06_fixed_income_and_credit/fi-yield-curve-construction.md#mathematical-reasoning))
adapts the par-swap-rate equation to a discount curve that
differs from the projection curve. The L1 treatment uses a
single-curve construction; the boundary into the multi-curve
practitioner machinery lies in 06. **Source:** Hull §7
pp.156-180.

## See Also

- [`deriv-anatomy-and-instrument-types.md`](deriv-anatomy-and-instrument-types.md) — taxonomy that places the swap against forward / future / option
- [`deriv-forward-and-futures-payoff.md`](deriv-forward-and-futures-payoff.md) — the FRA-strip decomposition links each swap reset to a forward

## Escalate to Raw When

Open Hull chapter 7 directly when any of the criteria below
applies. **Source:** Hull §7 pp.156-205.

- The swap is non-vanilla (basis swap, currency swap,
  amortizing notional, off-market fixed rate); the
  par-swap-rate equation generalizes per Hull §7.
  **Source:** Hull §7 pp.156-205.
- Multi-curve / OIS-discount construction matters; see 06's
  [`fi-yield-curve-construction.md`](../06_fixed_income_and_credit/fi-yield-curve-construction.md#mathematical-reasoning)
  for the modern dual-curve treatment. **Source:** Hull §7
  pp.156-180.
- Counterparty / CSA / collateral mechanics matter; see 06's
  [`fi-collateralization-and-csa.md`](../06_fixed_income_and_credit/fi-collateralization-and-csa.md#definition)
  for CSA terms and collateral-currency choice (DEC-12
  RESOLVED placement of XVA in 06). **Source:** Hull §7
  pp.180-205.
