# Subcorpus 07 — Derivatives & Volatility Dependency Order

This file orders subcorpus-07 cards by prerequisite. The file is
authored as a planning skeleton in Round 16 (AC-29 closure) and
will be populated across AC-30 (first batch in the next round)
and the remaining batches that follow Codex calibration. As of
Round 16 there are zero `- card:` graph nodes; the linter's
`--check-deps` mode accepts the empty graph (the same convention
that AC-21 / Round 7 used for subcorpus 06 before AC-22 first-
batch authoring).

The linter's `--check-deps` mode reads `- card: <name>.md` lines
to build the prerequisite DAG and `- prerequisite: <name>.md`
lines to record edges. When AC-30 begins, every newly authored
card declares one node here; every prerequisite resolves to a
card declared earlier in the same file (the subcorpus-08
protocol). DEP-005 (Round 20 generalization) ensures the inverse:
every on-disk `deriv-*.md` card under
`.claude/knowledge/07_derivatives_and_volatility/` must appear as
a `- card:` declaration here.

## Planned topic flow

The 20-24 card target unfolds in 4-5 planned batches per the
proven subcorpus-08 / subcorpus-06 protocol (anatomy → core
pricing → risk parameters → application). The exact sequencing
is fixed when first-batch authoring lands (AC-30); the
placeholder ordering below is informed by the AC-29 source-
coverage review (Round 15 task28a, ADEQUATE_COVERAGE) and the
AC-29 primitive list.

### First batch (Round 17 — derivative anatomy and payoffs)

Anchored on Hull Ch.1-12 and CFA L1 Vol.5 Readings 45-46. Six
dependency-clean cards covering derivative kinds (forward,
future, option, swap), payoff anatomy, put-call parity, and the
no-arbitrage one-period bound on option prices. The first-batch
ceiling matches the subcorpus-08 / subcorpus-06 first-batch
protocol: every prerequisite is either `none` or a card within
the batch.

- card: `deriv-anatomy-and-instrument-types.md`
  - prerequisite: none
- card: `deriv-forward-and-futures-payoff.md`
  - prerequisite: `deriv-anatomy-and-instrument-types.md`
- card: `deriv-option-payoff-anatomy.md`
  - prerequisite: `deriv-anatomy-and-instrument-types.md`
- card: `deriv-swap-cashflow-mechanics.md`
  - prerequisite: `deriv-anatomy-and-instrument-types.md`
  - prerequisite: `deriv-forward-and-futures-payoff.md`
- card: `deriv-put-call-parity.md`
  - prerequisite: `deriv-option-payoff-anatomy.md`
  - prerequisite: `deriv-forward-and-futures-payoff.md`
- card: `deriv-no-arbitrage-bounds.md`
  - prerequisite: `deriv-option-payoff-anatomy.md`
  - prerequisite: `deriv-put-call-parity.md`

### Second batch (Round 18 — option pricing and Greeks)

Built on the first batch. Anchored on Hull Ch.13-19 + Ch.28 +
CFA L1 Vol.5 Reading 46. Six cards covering binomial / BSM /
risk-neutral measure / Greeks taxonomy / delta-hedging /
vega-theta.

- card: `deriv-binomial-tree-valuation.md`
  - prerequisite: `deriv-option-payoff-anatomy.md`
  - prerequisite: `deriv-no-arbitrage-bounds.md`
- card: `deriv-bsm-formula.md`
  - prerequisite: `deriv-binomial-tree-valuation.md`
  - prerequisite: `deriv-option-payoff-anatomy.md`
- card: `deriv-risk-neutral-measure.md`
  - prerequisite: `deriv-binomial-tree-valuation.md`
  - prerequisite: `deriv-bsm-formula.md`
- card: `deriv-greeks-overview.md`
  - prerequisite: `deriv-bsm-formula.md`
- card: `deriv-delta-and-hedging.md`
  - prerequisite: `deriv-greeks-overview.md`
  - prerequisite: `deriv-bsm-formula.md`
- card: `deriv-vega-and-theta.md`
  - prerequisite: `deriv-greeks-overview.md`
  - prerequisite: `deriv-delta-and-hedging.md`

### Third batch (Round 18 — volatility surface and stochastic extensions)

Built on the prior two batches. Anchored on Hull Ch.20 + Ch.27.
Four cards covering implied vol / vol-surface anatomy /
local-vol Dupire / stochastic vol Heston-SABR.

- card: `deriv-implied-volatility.md`
  - prerequisite: `deriv-bsm-formula.md`
- card: `deriv-vol-surface-anatomy.md`
  - prerequisite: `deriv-implied-volatility.md`
- card: `deriv-local-volatility.md`
  - prerequisite: `deriv-vol-surface-anatomy.md`
- card: `deriv-stochastic-vol-models.md`
  - prerequisite: `deriv-vol-surface-anatomy.md`
  - prerequisite: `deriv-local-volatility.md`

### Fourth batch (Round 18 — Monte Carlo and numerical methods)

Built on the prior three batches. Anchored on Glasserman
Ch.1-8. Four cards covering MC pricing foundations / variance
reduction / discretization-and-bias / MC Greek estimation.

- card: `deriv-monte-carlo-pricing.md`
  - prerequisite: `deriv-risk-neutral-measure.md`
- card: `deriv-variance-reduction.md`
  - prerequisite: `deriv-monte-carlo-pricing.md`
- card: `deriv-discretization-and-bias.md`
  - prerequisite: `deriv-monte-carlo-pricing.md`
- card: `deriv-mc-greek-estimation.md`
  - prerequisite: `deriv-monte-carlo-pricing.md`
  - prerequisite: `deriv-greeks-overview.md`
  - prerequisite: `deriv-variance-reduction.md`

### Fifth batch (optional — exotics, model risk, application)

Anchored on Hull Ch.26-27 plus selective Glasserman application
chapters. Asian / barrier / lookback exotics, model-risk
framing, the boundary cross-references back into 06 for
counterparty / CDS / XVA per DEC-12 RESOLVED.

(Unpopulated.)

## Sequencing notes

The graph will follow the proven subcorpus-08 / subcorpus-06
protocol:

1. Every first-batch card's prerequisites resolve to other
   first-batch members or `none`.
2. Each later-batch card's prerequisites resolve to cards in
   the same or earlier batch. The DAG is acyclic and every node
   has its prerequisites authored.
3. Tier-3 topics from the AC-28 Codex source-coverage review
   (SVI surface fitting, production SABR calibration, full XVA)
   are excluded or referred back to 06 per the Round-15 verdict;
   no `[UNCITED — verify]` placeholders are anticipated for
   tier-1 or tier-2 content (Hull and Glasserman are
   comprehensive enough).

## Card count

20 deliverable cards as of Round 18 (lower band of the 20-24
target per AC-30). All declared as graph nodes; all
prerequisites resolve. AC-31 closure verifies all gates and the
volume artifacts.
