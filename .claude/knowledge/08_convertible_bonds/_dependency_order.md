# Convertible-Bond Card Dependency Order (Preliminary)

This file orders subcorpus-08 cards by prerequisite. The linter consumes
machine-readable lines `- card: <name>` followed by `- prerequisite: <name>` to
detect cycles (`scripts/kb/lint_cards.py --check-deps`).

The first-batch cards (Round 0 calibration target) live above the dashed line.
Cards below the line are planned for later batches once the style guide is
locked.

## First batch (Round 0 calibrated)

These are prerequisite-clean: every prerequisite is either `none` or a card
within this batch.

- card: `cb-bond-anatomy-and-cashflows.md`
  - prerequisite: none
- card: `cb-conversion-feature-mechanics.md`
  - prerequisite: `cb-bond-anatomy-and-cashflows.md`
- card: `cb-bond-floor-investment-value.md`
  - prerequisite: `cb-bond-anatomy-and-cashflows.md`
- card: `cb-parity-and-conversion-value.md`
  - prerequisite: `cb-conversion-feature-mechanics.md`
- card: `cb-conversion-premium.md`
  - prerequisite: `cb-bond-floor-investment-value.md`
  - prerequisite: `cb-parity-and-conversion-value.md`
- card: `cb-payoff-decomposition-bond-plus-call.md`
  - prerequisite: `cb-bond-floor-investment-value.md`
  - prerequisite: `cb-parity-and-conversion-value.md`

## Second batch (Round 2 — embedded-option provisions, regimes, motives, arbitrage, China mechanics)

Built on top of the first batch. Each adds an embedded option layer, a
regime-classification statistic, the arbitrageur's hedging machinery, or
the China-onshore market specifics on top of the calibrated foundation.

- card: `cb-call-and-put-protection.md`
  - prerequisite: `cb-conversion-feature-mechanics.md`
  - prerequisite: `cb-parity-and-conversion-value.md`
- card: `cb-mandatory-vs-optional-conversion.md`
  - prerequisite: `cb-conversion-feature-mechanics.md`
- card: `cb-credit-vs-equity-decomposition.md`
  - prerequisite: `cb-payoff-decomposition-bond-plus-call.md`
- card: `cb-greeks-delta-gamma-vega.md`
  - prerequisite: `cb-payoff-decomposition-bond-plus-call.md`
- card: `cb-issuer-motives.md`
  - prerequisite: `cb-bond-anatomy-and-cashflows.md`
  - prerequisite: `cb-mandatory-vs-optional-conversion.md`
- card: `cb-arbitrage-strategy.md`
  - prerequisite: `cb-greeks-delta-gamma-vega.md`
  - prerequisite: `cb-credit-vs-equity-decomposition.md`
- card: `cb-china-trading-mechanics.md`
  - prerequisite: `cb-bond-anatomy-and-cashflows.md`
  - prerequisite: `cb-conversion-feature-mechanics.md`

## Third batch (Round 3 — China-onshore depth and the pricing-machinery layer)

Built on top of the first and second batches. The China cards extend
the China-onshore mechanics from Round 2; the pricing-machinery cards
generalize the special-case bond-plus-call identity to the credit-
aware-tree / PDE / surface continuum.

- card: `cb-china-call-redemption-rules.md`
  - prerequisite: `cb-call-and-put-protection.md`
  - prerequisite: `cb-china-trading-mechanics.md`
- card: `cb-china-downward-conversion.md`
  - prerequisite: `cb-conversion-feature-mechanics.md`
  - prerequisite: `cb-china-trading-mechanics.md`
- card: `cb-binomial-tree-valuation.md`
  - prerequisite: `cb-payoff-decomposition-bond-plus-call.md`
  - prerequisite: `cb-credit-vs-equity-decomposition.md`
- card: `cb-credit-spread-machinery.md`
  - prerequisite: `cb-credit-vs-equity-decomposition.md`
- card: `cb-pde-and-free-boundary.md`
  - prerequisite: `cb-binomial-tree-valuation.md`
- card: `cb-default-and-recovery.md`
  - prerequisite: `cb-credit-spread-machinery.md`
- card: `cb-volatility-surface.md`
  - prerequisite: `cb-greeks-delta-gamma-vega.md`

## Fourth batch (Round 4 — clientele, MC pricing, relative value, exotic structures)

The capstone batch. With these four cards authored, the
"Later batches (planned, not yet authored)" list is empty and the
volume vertical is complete.

- card: `cb-investor-clientele.md`
  - prerequisite: `cb-arbitrage-strategy.md`
  - prerequisite: `cb-issuer-motives.md`
- card: `cb-monte-carlo-pricing.md`
  - prerequisite: `cb-pde-and-free-boundary.md`
- card: `cb-relative-value-screens.md`
  - prerequisite: `cb-conversion-premium.md`
  - prerequisite: `cb-credit-spread-machinery.md`
- card: `cb-mandatory-and-exotic-structures.md`
  - prerequisite: `cb-mandatory-vs-optional-conversion.md`

---

## Fifth batch (Round 5 — Chinese-CB regulatory mechanics, v13a extension)

Per `plans/cfa-quick-read-kb-plan-v13-china-cb-deep-research.md` (v13a/v13b)
this batch extends the 24-card vertical with Chinese-market regulatory
disclosure and game-theoretic cards. Section B of
`.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` enumerates
the full planned slate (9 new 08 cards + 2 cross-vertical companions);
this dependency-order section records each card as it lands on disk.

- card: `cb-china-csrc-disclosure-timing.md`
  - prerequisite: `cb-conversion-feature-mechanics.md`
  - prerequisite: `cb-china-trading-mechanics.md`
- card: `cb-china-distressed-workouts.md`
  - prerequisite: `cb-default-and-recovery.md`
  - prerequisite: `cb-china-call-redemption-rules.md`
  - prerequisite: `cb-china-downward-conversion.md`
- card: `cb-china-default-cohort-attribution.md`
  - prerequisite: `cb-china-distressed-workouts.md`
  - prerequisite: `cb-default-and-recovery.md`
  - prerequisite: `cb-credit-spread-machinery.md`
- card: `cb-china-no-call-commitments.md`
  - prerequisite: `cb-china-call-redemption-rules.md`
  - prerequisite: `cb-call-and-put-protection.md`
- card: `cb-china-downward-reset-signaling.md`
  - prerequisite: `cb-china-downward-conversion.md`
  - prerequisite: `cb-call-and-put-protection.md`
- card: `cb-china-strong-call-game-theory.md`
  - prerequisite: `cb-china-call-redemption-rules.md`
  - prerequisite: `cb-china-no-call-commitments.md`
- card: `cb-china-exchange-price-limit-suitability-rules.md`
  - prerequisite: `cb-china-trading-mechanics.md`
- card: `cb-china-csdc-settlement-mechanics.md`
  - prerequisite: `cb-china-trading-mechanics.md`
  - prerequisite: `cb-china-exchange-price-limit-suitability-rules.md`
- card: `cb-china-t-plus-zero-arbitrage.md`
  - prerequisite: `cb-arbitrage-strategy.md`
  - prerequisite: `cb-china-trading-mechanics.md`
  - prerequisite: `cb-china-csdc-settlement-mechanics.md`
- card: `cb-china-hkex-offshore-cb-comparison.md`
  - prerequisite: `cb-china-trading-mechanics.md`
  - prerequisite: `cb-china-csrc-disclosure-timing.md`
  - prerequisite: `cb-china-exchange-price-limit-suitability-rules.md`

## Sixth batch (v17 sibling-merge — Chinese-CB Trading Strategy Playbook)

Per `plans/cfa-quick-read-kb-plan-v17-merge-sibling-08-cb-section-b-extension.md`
this batch imports 6 strategy cards from the sibling repo's Section B
(retail-CB / prosumer trading playbook anchored on 安道全 2023 3ed and 攻守
PDF). Each card extends the Fifth-batch mechanics layer with strategy-side
reasoning; prerequisites link into the existing Chinese-Market Practice and
core-mechanics cards.

- card: `cb-china-cb-vs-eb-comparison.md`
  - prerequisite: `cb-china-trading-mechanics.md`
  - prerequisite: `cb-china-downward-conversion.md`
  - prerequisite: `cb-issuer-motives.md`
- card: `cb-china-three-line-duplex-strategy.md`
  - prerequisite: `cb-china-trading-mechanics.md`
  - prerequisite: `cb-china-call-redemption-rules.md`
- card: `cb-china-forced-redemption-tactics-2020s.md`
  - prerequisite: `cb-china-call-redemption-rules.md`
  - prerequisite: `cb-china-strong-call-game-theory.md`
  - prerequisite: `cb-china-three-line-duplex-strategy.md`
- card: `cb-china-double-low-strategy.md`
  - prerequisite: `cb-conversion-premium.md`
  - prerequisite: `cb-china-trading-mechanics.md`
- card: `cb-china-downward-revision-game-strategy.md`
  - prerequisite: `cb-china-downward-conversion.md`
  - prerequisite: `cb-china-downward-reset-signaling.md`
  - prerequisite: `cb-conversion-premium.md`
- card: `cb-china-basket-diversification-strategy.md`
  - prerequisite: `cb-china-double-low-strategy.md`
  - prerequisite: `cb-investor-clientele.md`
  - prerequisite: `cb-arbitrage-strategy.md`

## Later batches (planned, not yet authored)

All v13a Section-B cards are now authored (post-Round 15). Cross-vertical
companions `rm-chinese-cb-default-cohort-attribution` (subcorpus 11;
authored Round 10) and `fi-chinese-cb-recovery` (subcorpus 06; authored
Round 10) are also on disk. v13a-authored cards in the Fifth batch above
the dashed line: `cb-china-csrc-disclosure-timing` (Round 2),
`cb-china-distressed-workouts` (Round 4),
`cb-china-default-cohort-attribution` (Round 5),
`cb-china-no-call-commitments` (Round 6),
`cb-china-downward-reset-signaling` (Round 8),
`cb-china-strong-call-game-theory` (Round 9),
`cb-china-exchange-price-limit-suitability-rules` (Round 12),
`cb-china-csdc-settlement-mechanics` (Round 12),
`cb-china-t-plus-zero-arbitrage` (Round 13), and
`cb-china-hkex-offshore-cb-comparison` (Round 15).

## Seventh batch (v18 — Chinese-CB SOTA distillation, Round 2)

Per `plans/cfa-quick-read-kb-plan-v18-chinese-cb-sota-distillation.md`,
4 new cards extend the vertical with current-state (2024-2025) Chinese-CB
regulatory mechanics, demand-side allocator framework, and pan-Asian
comparative law. The stance-minimal FM006 policy admits exactly 4 new
primary stances (`primary-szse-2025`, `primary-csdc`, `primary-china-galaxy`,
`primary-clifford-chance-ap`).

- card: `cb-china-szse-2025-cb-self-regulation-update.md`
  - prerequisite: `cb-china-call-redemption-rules.md`
  - prerequisite: `cb-china-downward-conversion.md`
  - prerequisite: `cb-china-strong-call-game-theory.md`
- card: `cb-china-csdc-settlement-depth-2023-2025.md`
  - prerequisite: `cb-china-csdc-settlement-mechanics.md`
  - prerequisite: `cb-china-trading-mechanics.md`
- card: `cb-china-asset-management-regulation-and-fund-suitability.md`
  - prerequisite: `cb-investor-clientele.md`
  - prerequisite: `cb-china-trading-mechanics.md`
- card: `cb-china-vs-asian-equity-linked-comparative.md`
  - prerequisite: `cb-china-hkex-offshore-cb-comparison.md`
  - prerequisite: `cb-bond-anatomy-and-cashflows.md`

## Sequencing notes

The first-batch six are deliberately chosen so that:

1. Every prerequisite resolves to another batch member or `none`.
2. The set covers anatomy (`cb-bond-anatomy-and-cashflows`), the embedded-option
   side (`cb-conversion-feature-mechanics`, `cb-parity-and-conversion-value`),
   the bond-floor side (`cb-bond-floor-investment-value`), and their joint
   reading (`cb-conversion-premium`, `cb-payoff-decomposition-bond-plus-call`).
3. No card requires Greeks, free boundaries, or Chinese-market mechanics — those
   land in later batches once the style guide is locked.
4. `cb-payoff-decomposition-bond-plus-call` is the natural exit-card from the
   first batch into the rest of the vertical: every later card depends on
   either it or one of its prerequisites.

The dashed-line ordering is a planning artifact; the linter only enforces the
DAG (no cycles) and any `--check-deps` passes use the full file.
