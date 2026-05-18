---
name: understanding-derivatives-and-volatility
description: Routes derivatives and volatility questions to the distilled cards under .claude/knowledge/07_derivatives_and_volatility/. Use when tasks mention forward, futures, option (call, put, European, American), swap, vanilla interest-rate swap, fixed-floating, put-call parity, no-arbitrage bounds, intrinsic value, time value, payoff diagram, hockey-stick, BSM, Black-Scholes, Black-Scholes-Merton, binomial, binomial tree, risk-neutral measure, equivalent martingale measure, Girsanov, change of numeraire, Greeks (delta, gamma, vega, theta, rho), delta hedging, gamma cost, implied volatility, vol surface, smile, skew, term structure, Dupire, local volatility, stochastic vol (Heston, SABR), jump-diffusion, Monte Carlo, antithetic variates, control variates, importance sampling, variance reduction, Euler scheme, Milstein scheme, weak/strong convergence, pathwise differentiation, likelihood ratio, exotic options, CFA L1 Vol.5 Reading 45, CFA L1 Vol.5 Reading 46, Hull Options/Futures/Other Derivatives, Glasserman Monte Carlo, or anything under .claude/knowledge/07_derivatives_and_volatility/. Forbids EPUB citations (DEC-2 EPUB-blacklist) and worked numerical examples (Critical Rule 1). 20 cards span Hull Ch.1-28 + CFA L1 Vol.5 Readings 45-46 + Glasserman Ch.1-7; counterparty-risk / CDS / XVA content stays in 06 per DEC-12 RESOLVED.
---

# Understanding Derivatives and Volatility

This skill owns every question about generic derivative
instruments (forward, future, option, swap), option payoff /
parity / bounds, BSM and binomial pricing, the Greeks, the
implied-volatility surface, stochastic-volatility extensions,
and the Monte Carlo numerical machinery used to price exotic
payoffs. It is the curriculum-aligned counterpart to the
specialty 08 convertible-bond skill: 07 covers the L1-aligned
derivative-generic surface; 08 dives into the convertible-
specific synthesis. Counterparty-risk / CDS / XVA content lives
in 06 per DEC-12 RESOLVED; 07 cards cross-link rather than
duplicate.

This SKILL.md was authored as a first-batch stub in Round 17
(AC-30 first-batch closure), extended in Round 18 to list all
20 cards across four batches (Batch 2 option pricing + Greeks;
Batch 3 vol surface + stochastic vol; Batch 4 Monte Carlo +
numerical methods), and content-precision repaired in Round
19 (AC-30 task30d Milstein-weak-order + binomial-parens).
Round 20 (AC-31 task31) promoted this SKILL from stub to
final and registered it in the meta-router
(`navigating-cfa-kb/SKILL.md`) and `INDEX.md`.

## Cards (read in this order for unfamiliar tasks)

20 cards as of Round 18 (lower band of the 20-24 AC-30 target,
content-precision verified Round 19). Read in dependency order;
the prerequisite DAG lives in `_dependency_order.md`.

### First batch (Round 17 — derivative anatomy and payoffs)

1. [`.claude/knowledge/07_derivatives_and_volatility/deriv-anatomy-and-instrument-types.md`](../../knowledge/07_derivatives_and_volatility/deriv-anatomy-and-instrument-types.md) — what a derivative IS; the four canonical instrument types (forward, future, option, swap); payoff-shape and venue distinctions
2. [`.claude/knowledge/07_derivatives_and_volatility/deriv-forward-and-futures-payoff.md`](../../knowledge/07_derivatives_and_volatility/deriv-forward-and-futures-payoff.md) — long / short forward payoff at maturity; cost-of-carry forward price; futures-vs-forward mark-to-market
3. [`.claude/knowledge/07_derivatives_and_volatility/deriv-option-payoff-anatomy.md`](../../knowledge/07_derivatives_and_volatility/deriv-option-payoff-anatomy.md) — call / put payoff at expiry; intrinsic vs time value; American vs European exercise
4. [`.claude/knowledge/07_derivatives_and_volatility/deriv-swap-cashflow-mechanics.md`](../../knowledge/07_derivatives_and_volatility/deriv-swap-cashflow-mechanics.md) — vanilla interest-rate swap; fixed-vs-floating cashflow; par-swap-rate equation; strip-of-forwards decomposition
5. [`.claude/knowledge/07_derivatives_and_volatility/deriv-put-call-parity.md`](../../knowledge/07_derivatives_and_volatility/deriv-put-call-parity.md) — European put-call parity `C - P = S_0 - K · exp(-r · T)`; replication-portfolio proof; dividend adjustment
6. [`.claude/knowledge/07_derivatives_and_volatility/deriv-no-arbitrage-bounds.md`](../../knowledge/07_derivatives_and_volatility/deriv-no-arbitrage-bounds.md) — model-free lower / upper bounds on European call and put prices; replication-dominance arguments

### Second batch (Round 18 — option pricing and Greeks)

7. [`.claude/knowledge/07_derivatives_and_volatility/deriv-binomial-tree-valuation.md`](../../knowledge/07_derivatives_and_volatility/deriv-binomial-tree-valuation.md) — one-period and multi-period binomial; risk-neutral probability `q = (exp(r · dt) - d) / (u - d)`; backward induction; American early-exercise check
8. [`.claude/knowledge/07_derivatives_and_volatility/deriv-bsm-formula.md`](../../knowledge/07_derivatives_and_volatility/deriv-bsm-formula.md) — Black-Scholes-Merton closed form `C = S · N(d_1) - K · exp(-r · T) · N(d_2)`; the BSM PDE; assumptions and limitations
9. [`.claude/knowledge/07_derivatives_and_volatility/deriv-risk-neutral-measure.md`](../../knowledge/07_derivatives_and_volatility/deriv-risk-neutral-measure.md) — equivalent martingale measure; numeraire change; Girsanov shift; market price of risk
10. [`.claude/knowledge/07_derivatives_and_volatility/deriv-greeks-overview.md`](../../knowledge/07_derivatives_and_volatility/deriv-greeks-overview.md) — delta, gamma, vega, theta, rho taxonomy; sign conventions; portfolio aggregation; gamma-theta-vega BSM-PDE relationship
11. [`.claude/knowledge/07_derivatives_and_volatility/deriv-delta-and-hedging.md`](../../knowledge/07_derivatives_and_volatility/deriv-delta-and-hedging.md) — delta-hedging the option writer's exposure; dynamic re-hedging; gamma cost; transaction-cost boundary
12. [`.claude/knowledge/07_derivatives_and_volatility/deriv-vega-and-theta.md`](../../knowledge/07_derivatives_and_volatility/deriv-vega-and-theta.md) — vega and theta definitions; BSM-PDE-implied gamma-theta-vega relationship; smile-aware extensions

### Third batch (Round 18 — volatility surface and stochastic extensions)

13. [`.claude/knowledge/07_derivatives_and_volatility/deriv-implied-volatility.md`](../../knowledge/07_derivatives_and_volatility/deriv-implied-volatility.md) — implied vol as the BSM inverse of market option price; ATM vol benchmark; Newton-Raphson inversion
14. [`.claude/knowledge/07_derivatives_and_volatility/deriv-vol-surface-anatomy.md`](../../knowledge/07_derivatives_and_volatility/deriv-vol-surface-anatomy.md) — strike × tenor implied-vol surface; smile / skew / term-structure features; equity vs FX vs rates patterns
15. [`.claude/knowledge/07_derivatives_and_volatility/deriv-local-volatility.md`](../../knowledge/07_derivatives_and_volatility/deriv-local-volatility.md) — Dupire local-vol equation; static fit to surface; sticky-strike smile dynamics
16. [`.claude/knowledge/07_derivatives_and_volatility/deriv-stochastic-vol-models.md`](../../knowledge/07_derivatives_and_volatility/deriv-stochastic-vol-models.md) — Heston (mean-reverting sqrt-vol) and SABR (forward-rate-and-vol joint dynamics); smile generation by joint distribution

### Fourth batch (Round 18 — Monte Carlo and numerical methods)

17. [`.claude/knowledge/07_derivatives_and_volatility/deriv-monte-carlo-pricing.md`](../../knowledge/07_derivatives_and_volatility/deriv-monte-carlo-pricing.md) — risk-neutral expectation as sample mean; `O(1 / sqrt(N))` convergence; standard-error reporting
18. [`.claude/knowledge/07_derivatives_and_volatility/deriv-variance-reduction.md`](../../knowledge/07_derivatives_and_volatility/deriv-variance-reduction.md) — antithetic, control variates, importance sampling; trade-off vs implementation cost
19. [`.claude/knowledge/07_derivatives_and_volatility/deriv-discretization-and-bias.md`](../../knowledge/07_derivatives_and_volatility/deriv-discretization-and-bias.md) — Euler / Milstein schemes; weak vs strong convergence; bias-variance trade-off
20. [`.claude/knowledge/07_derivatives_and_volatility/deriv-mc-greek-estimation.md`](../../knowledge/07_derivatives_and_volatility/deriv-mc-greek-estimation.md) — pathwise / likelihood-ratio / finite-difference Greek estimation; bias-variance comparison

### Fifth batch (optional — not authored in this corpus)

The fifth-batch placeholder for exotics / model risk /
applications was not authored in Round 18 because the 20-card
lower band of AC-30 is reached without it. Future expansions
to the 24-card upper band would add cards in this batch.

## Style and rule references

- [`.claude/knowledge/07_derivatives_and_volatility/_style_guide.md`](../../knowledge/07_derivatives_and_volatility/_style_guide.md) — per-topic authoring standard (extends shared)
- [`.claude/knowledge/07_derivatives_and_volatility/_dependency_order.md`](../../knowledge/07_derivatives_and_volatility/_dependency_order.md) — prerequisite DAG
- [`.claude/knowledge/_style_guide_common.md`](../../knowledge/_style_guide_common.md) — shared cross-cutting rules
- [`CLAUDE.md`](../../../CLAUDE.md) Critical Rules 1-6 (no numerical examples, citations required, ASCII diagrams, OK/GOOD-rated PDFs only, EPUB blacklist, no invented proofs)

## Source matrix

The authorized 07 sources are recorded in
[`_corpus_planning/05_source_matrix.md`](../../../_corpus_planning/05_source_matrix.md):

- CFA L1 combined PDF Vol.5 (primary core anchor; Readings
  45-46)
- Hull Options Futures and Other Derivatives (primary core
  anchor; canonical for option / payoff / Greeks / vol surface
  / exotics)
- Glasserman Monte Carlo Methods in Financial Engineering
  (primary extension; numerical / Monte Carlo depth)

Per AC-28 (Round 15 closure), these rows' `subcorpora` cells
include `07`. Cards under 07 are authorized to cite them;
CITE-012 enforces this in defense-in-depth. Tier-3 practitioner
content (SVI surface fitting, production SABR calibration, full
XVA) is deferred per AC-28 Codex source-coverage review:
`[UNCITED — verify]` placeholders during drafting under DEC-8,
or cross-link to 06 (CVA / CSA / CDS) per DEC-12 RESOLVED.
