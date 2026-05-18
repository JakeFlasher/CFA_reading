---
Use when: framing what a derivative IS — the four canonical instrument types (forward, future, option, swap), the spot vs derivative market distinction, the entry-point taxonomy every later 07 card refines
Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.5/pp.380-410
Supporting sources:
  - Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.1-40
Repo touchpoints:
  - .claude/knowledge/07_derivatives_and_volatility/deriv-forward-and-futures-payoff.md
  - .claude/knowledge/07_derivatives_and_volatility/deriv-option-payoff-anatomy.md
  - .claude/knowledge/07_derivatives_and_volatility/deriv-swap-cashflow-mechanics.md
Out of scope: pricing models, Greeks, vol surface, exotics, Monte Carlo
Version family: CFA 2022 L1; Hull (recent edition)
CFA Relevance: core
Source Stance: primary-cfa
deliverable-ready: true
---

# Derivative Anatomy and Instrument Types

## Intuition

A derivative is a contract whose value depends on the price of
some underlying asset. Four canonical instrument types
parameterize the L1 surface: forward, future, option, swap.
Each has a distinctive payoff shape — linear (forward / future
/ swap-leg) or hockey-stick (option) — and a distinctive
contractual venue (over-the-counter vs exchange-traded). The
entry-point picture below shows the option payoff to introduce
the convex/non-convex axis along which the four instruments
divide. **Source:** Hull §1 pp.1-15.

```
<!-- primitive: option-payoff-diagram source: _diagram_primitives.md -->
payoff                                payoff
   ^   long call                         ^   long put
   |             /                       | \
   |            /                        |  \
   |           /                         |   \
   |          /                          |    \
   |---------+----------> S              |-----+--------> S
             K                                 K
   max(S - K, 0)                         max(K - S, 0)
```

## Definition

A **forward** is a private, customizable contract to buy or
sell an underlying asset at a specified price `K` on a future
date `T`; settlement is bilateral and there are no interim
cashflows. A **future** is the exchange-traded analogue with
daily mark-to-market through a margin account, standardized
contract size, and a clearing-house counterparty. **Source:**
CFA L1 Curriculum (2022) Vol.5/pp.380-395.

An **option** is a contract that grants the holder the right
(but not the obligation) to buy (call) or sell (put) the
underlying at strike `K` on or before expiry `T`. The holder
pays the writer an upfront premium for this asymmetric right;
the writer receives the premium and assumes a potentially
unbounded obligation (uncovered short call) or a bounded one
(short put bounded by `K`). **Source:** CFA L1 Curriculum
(2022) Vol.5/pp.395-410; Hull §10 pp.215-240.

A **swap** is a contract to exchange a stream of cashflows.
The vanilla interest-rate swap exchanges fixed-rate payments
for floating-rate payments on a notional principal; equity
swaps exchange total-return on an equity index for a financing
rate; FX swaps exchange currency-denominated cashflows. The
contract is OTC, multi-period, and unwound by netting at each
reset date. **Source:** CFA L1 Curriculum (2022) Vol.5/pp.395-
410; Hull §7 pp.156-180.

## Mathematical Reasoning

Forward / futures payoff at maturity is linear in the
underlying terminal price `S_T`: long-forward gets `S_T - K`
per contract, short-forward gets `K - S_T`. The two payoffs
sum to zero (a forward is a zero-sum bilateral contract).
Cashflow timing is a single payment at `T` for the forward;
for the future the daily mark-to-market discounts the same
terminal payoff into a sequence of small daily cashflows.
**Source:** Hull §1 pp.6-15;
Hull §2 pp.43-58.

Option payoff at expiry is convex in `S_T`: long-call gets
`max(S_T - K, 0)`; long-put gets `max(K - S_T, 0)`. The
convexity is the source of the option's non-linear sensitivity
to vol; under no arbitrage the option's pre-expiry price `V`
exceeds the intrinsic-value floor and reflects the time-value
premium that decays toward zero as `t → T`. **Source:** Hull
§10 pp.230-240; CFA L1 Curriculum (2022) Vol.5/pp.395-410.

Swap payoff at each reset date is the difference between the
two legs scaled by the notional and the day-count fraction; net
present value at inception is zero (the par swap rate is set so
the fixed leg PV equals the floating leg PV). The swap unwinds
into a strip of forward contracts on the floating-rate
benchmark, each delivering one period's net cashflow.
**Source:** Hull §7 pp.156-180.

## See Also

- [`deriv-forward-and-futures-payoff.md`](deriv-forward-and-futures-payoff.md) — linear payoff and futures-vs-forward mark-to-market difference
- [`deriv-option-payoff-anatomy.md`](deriv-option-payoff-anatomy.md) — call / put payoff, intrinsic vs time value, American vs European exercise
- [`deriv-swap-cashflow-mechanics.md`](deriv-swap-cashflow-mechanics.md) — vanilla swap as a strip of forwards on the floating leg

## Escalate to Raw When

Open CFA L1 Curriculum Vol.5 Reading 45 or Hull's introduction
chapter directly when any of the criteria below applies.
**Source:** CFA L1 Curriculum (2022) Vol.5/pp.380-410.

- The contract is non-vanilla (basket option, range accrual,
  variance swap, total-return swap on a non-equity benchmark);
  the payoff anatomy departs from the four canonical types in
  this card. **Source:** Hull §26 pp.602-626.
- Settlement / clearing mechanics matter (CCP margining,
  initial vs variation margin, ISDA / CSA boundary into 06's
  CDS / CVA / CSA cards). **Source:** Hull §2 pp.43-58.
- The card needs the L2 / L3 derivative valuation machinery
  (BSM, binomial, Monte Carlo); those live in subsequent
  batches of subcorpus 07. **Source:** Hull §13 pp.302-340.
