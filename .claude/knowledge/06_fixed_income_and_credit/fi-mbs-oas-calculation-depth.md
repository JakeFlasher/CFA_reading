---
Use when: framing the option-adjusted spread (OAS) calculation for agency MBS as a Monte-Carlo procedure under the risk-neutral measure — joint simulation of the short-rate path and the prepayment-driven cash-flow stream, the constant-spread search that equates model-implied price to market price, and the OAS's interpretation as the path-averaged credit-and-liquidity premium net of the embedded prepayment optionality
Primary raw source: 06_Fixed_Income_and_Credit/[Financial Management Association Survey and Synthesis] Andrew Davidson, Alexander Levin - Mortgage Valuation Models_ Embedded Options, Risk, and Uncertainty (2014, Oxford University Press) - libgen.li.pdf pp.174-220
Supporting sources:
  - 06_Fixed_Income_and_Credit/[Financial Management Association Survey and Synthesis] Andrew Davidson, Alexander Levin - Mortgage Valuation Models_ Embedded Options, Risk, and Uncertainty (2014, Oxford University Press) - libgen.li.pdf pp.76-105
  - 06_Fixed_Income_and_Credit/[Financial Management Association Survey and Synthesis] Andrew Davidson, Alexander Levin - Mortgage Valuation Models_ Embedded Options, Risk, and Uncertainty (2014, Oxford University Press) - libgen.li.pdf pp.121-144
Repo touchpoints:
  - .claude/knowledge/06_fixed_income_and_credit/fi-oas-and-effective-duration.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-mbs-prepayment-models.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-mbs-burnout-and-seasoning.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-mbs-key-rate-and-effective-duration.md
Out of scope: structural prepayment-model decomposition (the scope of `fi-mbs-prepayment-models`); burnout and seasoning modulator calibration (the scope of `fi-mbs-burnout-and-seasoning`); short-rate model specification depth (Davidson+Levin Ch.5 territory; route to `fi-short-rate-models`); credit-OAS for non-agency MBS (Davidson+Levin Ch.13 "prOAS" territory; route to a future specialty plan); L1 OAS intuition (the scope of `fi-oas-and-effective-duration`, the L1 securitization chapter) — per the per-06 boundary-discipline rule in `_style_guide.md`, this card scopes the practitioner OAS Monte Carlo machinery Davidson+Levin Ch.9-10 adds on top of the L1 OAS intuition
Version family: Davidson+Levin 2014 1ed (Oxford University Press)
CFA Relevance: extension
Source Stance: primary-davidson-levin
deliverable-ready: true
---

# MBS OAS Calculation Depth (Monte Carlo)

## Intuition

A mortgage-backed security's cash flows are path-dependent: the prepayment behavior at each future month depends on the rate path that led there (burnout) and on the rate level at that month (refi incentive). Pricing the MBS therefore requires simulating many distinct rate paths under the risk-neutral measure, generating the prepayment-driven cash flow on each path, discounting along the path's stochastic short-rate process, and averaging across paths. The **option-adjusted spread (OAS)** is the constant additive spread on the short-rate discount curve that equates the simulated-average MBS price to the observed market price. **Source:** Davidson & Levin (2014) Ch.9 pp.174-200.

```
OAS Monte Carlo workflow
   inputs:
       - calibrated short-rate model (one-factor or HJM-style)
         producing risk-neutral rate paths r_t^(p) for p = 1, ..., N_paths
       - prepayment model from the prior cluster card
         producing path-specific CPR_t^(p) at each t and each p
       - candidate OAS spread s (to be solved)
       - market price P_market

   procedure (sketch):
       for each path p in 1..N_paths:
           initial remaining principal RP_0 := par
           initial burnout state B_0 := baseline
           for each month t in 1..T:
               incentive on path: i_t^(p) := WAC − m_t^(p)
               burnout state update: B_t^(p) := f(B_{t-1}^(p), i_t^(p))
               prepayment rate from model: CPR_t^(p) given B_t^(p)
               monthly cash flow: CF_t^(p) := scheduled + prepayment
               remaining principal update: RP_t^(p)
               path-specific discount factor:
                   D_t^(p) := exp(− Σ_{u≤t} (r_u^(p) + s) · Δt )
           path-present-value: PV_p := Σ_t D_t^(p) · CF_t^(p)
       model-implied price: P_model(s) := (1 / N_paths) · Σ_p PV_p

   OAS calibration: find s such that P_model(s) = P_market.
   solution: numerical root-finding (typically bisection or
   Newton on the price-spread relationship; convergence is
   monotonic because P_model is decreasing in s).

   interpretation:
       OAS = path-averaged net premium for credit, liquidity,
             and model risk above the calibrated rate curve,
             after stripping the embedded prepayment option's
             value via the simulation.
```

## Definition

The **Monte Carlo simulation** under the risk-neutral measure generates `N_paths` distinct rate paths consistent with the calibrated short-rate model. Each path is a sequence of monthly short rates from origination to the MBS's terminal date. **Source:** Davidson & Levin (2014) Ch.9 pp.174-200.

The **path-by-path cash-flow generation** runs the prepayment model along each rate path, propagating the burnout state from the prior month's cumulative in-the-money exposure. Each path produces a distinct cash-flow sequence and a distinct discount-factor sequence. **Source:** Davidson & Levin (2014) Ch.9 pp.174-200.

The **option-adjusted spread (OAS)** is the constant additive spread `s` such that the average across paths of the discounted-cash-flow-sum equals the observed market price. The procedure is a 1-D root-finding problem on a monotone decreasing function (raising `s` lowers the model-implied price). **Source:** Davidson & Levin (2014) Ch.10 pp.200-220.

The **effective duration** for an MBS is the negative-of-price-derivative with respect to a parallel rate shift, computed by re-running the OAS Monte Carlo with the entire short-rate curve shifted up and down by a small amount and finite-differencing. **Source:** Davidson & Levin (2014) Ch.10 pp.200-220.

The **convexity** of an MBS — typically negative because of the embedded prepayment option — is the second-derivative of price with respect to rates, computed analogously via the OAS Monte Carlo at up, base, and down rate shifts. **Source:** Davidson & Levin (2014) Ch.10 pp.200-220.

## Mathematical Reasoning

The OAS Monte Carlo unifies the rate model from [`fi-arbitrage-free-valuation-l2.md`](./fi-arbitrage-free-valuation-l2.md#mathematical-reasoning) with the prepayment model from [`fi-mbs-prepayment-models.md`](./fi-mbs-prepayment-models.md#mathematical-reasoning) and the burnout-seasoning modulators from [`fi-mbs-burnout-and-seasoning.md`](./fi-mbs-burnout-and-seasoning.md#mathematical-reasoning). The simulation is the practitioner's workhorse for any path-dependent MBS valuation. **Source:** Davidson & Levin (2014) Ch.9 pp.174-200.

The path-averaged model price `P_model(s)` is monotone-decreasing in `s` because raising the spread increases the discount factor's magnitude at every path-time pair, reducing the present-value contribution of every cash flow. Root-finding for OAS therefore converges deterministically; Davidson+Levin recommend the bisection method for robustness or Newton's method for speed when the price-spread relationship's slope is well-conditioned. **Source:** Davidson & Levin (2014) Ch.10 pp.200-220.

The number of Monte Carlo paths required to achieve a target OAS precision depends on the variance of `PV_p` across paths. Davidson+Levin discuss variance-reduction techniques (antithetic variates, control variates, importance sampling) borrowed from Glasserman's framework. A typical MBS valuation uses several hundred to several thousand paths for production OAS quotes. **Source:** Davidson & Levin (2014) Ch.9 pp.174-200.

The OAS's interpretation as the "constant additive premium" relies on the assumption that the short-rate model and prepayment model are correctly specified. When they are mis-specified, OAS absorbs the misspecification as well as the credit-and-liquidity premium. Davidson+Levin caution that OAS is therefore a model-dependent quantity; comparing OAS across MBS valued by different models or different prepayment specifications is ill-defined. **Source:** Davidson & Levin (2014) Ch.10 pp.200-220.

The connection to the L1 OAS intuition from [`fi-oas-and-effective-duration.md`](./fi-oas-and-effective-duration.md#mathematical-reasoning) is the depth shift: the L1 framework asserts OAS as the model-stripped credit-and-liquidity spread; the Davidson+Levin practitioner depth specifies what "model-stripped" actually means computationally — the OAS Monte Carlo simulation under the risk-neutral measure with the calibrated prepayment model. **Source:** Davidson & Levin (2014) Ch.10 pp.200-220.

The negative convexity of agency MBS arises from the path-dependent prepayment response: when rates fall, refi-driven prepayments accelerate and the MBS holder receives par back earlier than expected — the upside is capped. When rates rise, refi-driven prepayments slow and the MBS holder is stuck holding a low-coupon bond longer than expected — the downside is amplified. The OAS Monte Carlo captures this asymmetry by simulating both up and down rate scenarios and observing the price's nonlinear response. **Source:** Davidson & Levin (2014) Ch.10 pp.200-220.

## See Also

- [`fi-oas-and-effective-duration.md`](fi-oas-and-effective-duration.md) — L1 OAS intuition the Monte Carlo machinery quantifies
- [`fi-mbs-prepayment-models.md`](fi-mbs-prepayment-models.md) — structural prepayment-model decomposition feeding the simulation
- [`fi-mbs-burnout-and-seasoning.md`](fi-mbs-burnout-and-seasoning.md) — path-dependent modulators making Monte Carlo necessary (vs backward-induction trees)
- [`fi-mbs-key-rate-and-effective-duration.md`](fi-mbs-key-rate-and-effective-duration.md) — finite-difference duration measures computed via the OAS Monte Carlo at rate shifts
- [`fi-arbitrage-free-valuation-l2.md`](fi-arbitrage-free-valuation-l2.md) — risk-neutral measure foundation for the path simulation

## Escalate to Raw When

Open Davidson & Levin (2014) Ch.9 (Monte Carlo Methods) and Ch.10
(Applications of OAS Valuation) directly when any of the
criteria below applies.
**Source:** Davidson & Levin (2014) Ch.9-10 pp.174-220.

- The card user needs the variance-reduction technique
  selection (antithetic variates, control variates, importance
  sampling, Latin-hypercube stratification) for a specific
  MBS valuation task.
  **Source:** Davidson & Levin (2014) Ch.9 pp.174-200.
- A specific calibrated short-rate model and its risk-neutral
  path-generation algorithm is required at numerical precision
  — escalate to Davidson+Levin Ch.5 (Short-Rate Term-Structure
  Modeling).
  **Source:** Davidson & Levin (2014) Ch.5 pp.76-105.
- Credit-OAS (prOAS, the prepayment-risk-neutral variant)
  for non-agency MBS is required — out of this card's agency
  framing; escalate to Davidson+Levin Ch.13.
  **Source:** Davidson & Levin (2014) Ch.9 pp.174-200.
- The card user needs the bid-ask OAS convention or the
  cross-dealer OAS comparison protocol for trading — out of
  CFA L1 and L2 scope.
  **Source:** Davidson & Levin (2014) Ch.10 pp.200-220.
