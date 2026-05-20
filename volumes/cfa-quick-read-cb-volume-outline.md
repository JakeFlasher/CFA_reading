# CFA Quick-Read — Convertible-Bond Specialty Volume Outline

## About This Outline

This outline maps each chapter section in the convertible-bond specialty
volume to one or more authored cards under
`.claude/knowledge/08_convertible_bonds/`. Each leaf section either:

1. names ≥1 backing card by relative path, **or**
2. is explicitly marked `stub — needs card <name>` (the card needs to
   be authored before draft assembly), **or**
3. is explicitly marked `out-of-scope for this volume` (the topic is
   acknowledged but reserved for a different volume).

Every backing card in the map exists on disk (verified by
`scripts/kb/lint_cards.py --check-skills`). The volume draft at
`volumes/cb-volume-draft.md` inherits citations from these backing cards.

The chapter and leaf ordering below respects the topological order
declared in `.claude/knowledge/08_convertible_bonds/_dependency_order.md`:
every backing card appears at or after all of its declared prerequisites.

## Chapter 1 — Structure and Mechanics

This chapter introduces the convertible bond as a hybrid security and
catalogs its prospectus-level mechanics. The parity-and-conversion-value
leaf appears in this chapter as a prerequisite for the call/put-protection
discussion (the issuer-call decision is parity-driven).

### 1.1 What a Convertible Is at Issuance

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md`](../.claude/knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md)

### 1.2 The Conversion Feature

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md`](../.claude/knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md)

### 1.3 Parity, Bond Floor, and the Conversion Premium

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-parity-and-conversion-value.md`](../.claude/knowledge/08_convertible_bonds/cb-parity-and-conversion-value.md)
- Backing: [`.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md`](../.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md)
- Backing: [`.claude/knowledge/08_convertible_bonds/cb-conversion-premium.md`](../.claude/knowledge/08_convertible_bonds/cb-conversion-premium.md)

### 1.4 Issuer Call and Holder Put Provisions

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-call-and-put-protection.md`](../.claude/knowledge/08_convertible_bonds/cb-call-and-put-protection.md)

### 1.5 Mandatory vs Optional Convertibles

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-mandatory-vs-optional-conversion.md`](../.claude/knowledge/08_convertible_bonds/cb-mandatory-vs-optional-conversion.md)

### 1.6 Mandatory and Exotic Structures (PEPS, DECS, ACES, ELKS, CoCo, refix, cap-and-floor)

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-mandatory-and-exotic-structures.md`](../.claude/knowledge/08_convertible_bonds/cb-mandatory-and-exotic-structures.md)

### 1.7 Issuer Motives

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-issuer-motives.md`](../.claude/knowledge/08_convertible_bonds/cb-issuer-motives.md)

## Chapter 2 — Valuation Models

This chapter opens with the bond-plus-call identity that establishes
the convertible's risk-neutral decomposition into a straight bond plus
an embedded equity call, then layers the credit/equity regime
classification on top of that decomposition (which the regime framing
inherits as its starting payoff structure), generalizes both to the
credit-aware binomial tree, and concludes with the BSM PDE and Monte
Carlo continuum-limit perspectives.

### 2.1 Bond-Plus-Call Decomposition

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-payoff-decomposition-bond-plus-call.md`](../.claude/knowledge/08_convertible_bonds/cb-payoff-decomposition-bond-plus-call.md)

### 2.2 Credit/Equity Decomposition and Regime Classification

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-credit-vs-equity-decomposition.md`](../.claude/knowledge/08_convertible_bonds/cb-credit-vs-equity-decomposition.md)

### 2.3 Credit-Aware Binomial Tree

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-binomial-tree-valuation.md`](../.claude/knowledge/08_convertible_bonds/cb-binomial-tree-valuation.md)

### 2.4 PDE and Free Boundaries

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-pde-and-free-boundary.md`](../.claude/knowledge/08_convertible_bonds/cb-pde-and-free-boundary.md)

### 2.5 Monte Carlo for Path-Dependent Triggers

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-monte-carlo-pricing.md`](../.claude/knowledge/08_convertible_bonds/cb-monte-carlo-pricing.md)

## Chapter 3 — Credit Component

This chapter develops the credit-spread machinery, the default and
recovery models, and the bond floor in stressed credit. The regime-
classification framing was introduced in §2.2 as a prerequisite for
binomial pricing; the credit-spread machinery and default models below
extend that framing into quantitative spread and recovery primitives.

### 3.1 Credit-Spread Machinery and the Hazard Rate

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-credit-spread-machinery.md`](../.claude/knowledge/08_convertible_bonds/cb-credit-spread-machinery.md)

### 3.2 Default Models and Recovery Conventions

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-default-and-recovery.md`](../.claude/knowledge/08_convertible_bonds/cb-default-and-recovery.md)

### 3.3 The Bond Floor in Stressed Credit (Double-Signed Gamma Origin)

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md`](../.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md)
- Backing: [`.claude/knowledge/08_convertible_bonds/cb-credit-spread-machinery.md`](../.claude/knowledge/08_convertible_bonds/cb-credit-spread-machinery.md)

## Chapter 4 — Equity Component

This chapter covers the convertible's equity-side risk: the Greeks,
the volatility-surface input, and the parity-driven asymptotic
behavior.

### 4.1 Convertible Greeks

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md`](../.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md)

### 4.2 Volatility Surface as the Embedded-Call Input

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-volatility-surface.md`](../.claude/knowledge/08_convertible_bonds/cb-volatility-surface.md)

### 4.3 Asymptotic Equity Regimes (S→0, S→∞, S≈K_c)

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md`](../.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md)
- Backing: [`.claude/knowledge/08_convertible_bonds/cb-credit-vs-equity-decomposition.md`](../.claude/knowledge/08_convertible_bonds/cb-credit-vs-equity-decomposition.md)

## Chapter 5 — Arbitrage Strategies

This chapter develops the convertible-arbitrage trade, its P&L
attribution, the relative-value screens used to source opportunities,
and the investor-clientele framing (which depends on the arbitrage
strategy as its main user-class anchor).

### 5.1 The Delta-Hedged Long-CB Position

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md`](../.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md)

### 5.2 P&L Attribution: Gamma, Vega, Theta, Borrow

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md`](../.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md)
- Backing: [`.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md`](../.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md)

### 5.3 Credit-Stress Hedging and Double-Signed Gamma

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md`](../.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md)
- Backing: [`.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md`](../.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md)

### 5.4 Relative-Value Screens

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-relative-value-screens.md`](../.claude/knowledge/08_convertible_bonds/cb-relative-value-screens.md)

### 5.5 Investor Clientele

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-investor-clientele.md`](../.claude/knowledge/08_convertible_bonds/cb-investor-clientele.md)

## Chapter 6 — Chinese-Market Practice

This chapter covers the China-onshore market's distinctive trading
mechanics, strong-call (强赎) rules, downward-conversion (下修)
provisions, and the practitioner playbook for retail-dominated
convertible markets.

### 6.1 Onshore Trading Mechanics

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md`](../.claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md)

### 6.2 Strong-Call (强赎) Rules

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-china-call-redemption-rules.md`](../.claude/knowledge/08_convertible_bonds/cb-china-call-redemption-rules.md)

### 6.3 Downward Conversion (下修)

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-china-downward-conversion.md`](../.claude/knowledge/08_convertible_bonds/cb-china-downward-conversion.md)

### 6.4 Onshore Distressed-CB Practice

- [reference-only] covered by separate distressed-CB material; the leaf is intentionally outside this volume's scope and references no in-volume card.

## Chapter 7 — Chinese-CB Trading Strategy Playbook

This chapter develops the strategist-side counterpart to Chapter 6's
mechanics layer: how retail and prosumer Chinese-CB investors decide
what to buy, when to sell, and how to construct a diversified holding
under the post-2017 issuance regime. The six sections draw on two
Snowball-KOL-tradition source streams admitted as quotable primaries
(安道全 2023 3ed; 攻守 PDF edition by 饕饕海 + 优美 + 定风波).

### 7.1 CB vs Exchangeable Bond — Asymmetric Down-Reset Incentive

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-china-cb-vs-eb-comparison.md`](../.claude/knowledge/08_convertible_bonds/cb-china-cb-vs-eb-comparison.md)

### 7.2 三线—复式 Per-CB Buy and Sell Discipline

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-china-three-line-duplex-strategy.md`](../.claude/knowledge/08_convertible_bonds/cb-china-three-line-duplex-strategy.md)

### 7.3 复式兌现 Holder-Side Sell-and-Buy-Back Around 强赎

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-china-forced-redemption-tactics-2020s.md`](../.claude/knowledge/08_convertible_bonds/cb-china-forced-redemption-tactics-2020s.md)

### 7.4 双低 Defensive Screen on Price ∩ Premium

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-china-double-low-strategy.md`](../.claude/knowledge/08_convertible_bonds/cb-china-double-low-strategy.md)

### 7.5 下修博弈 Event-Driven 3-Category Taxonomy

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-china-downward-revision-game-strategy.md`](../.claude/knowledge/08_convertible_bonds/cb-china-downward-revision-game-strategy.md)

### 7.6 摊大饼 Multi-Strategy Retail Basket Discipline

- Backing: [`.claude/knowledge/08_convertible_bonds/cb-china-basket-diversification-strategy.md`](../.claude/knowledge/08_convertible_bonds/cb-china-basket-diversification-strategy.md)

## Cross-Reference Sanity Check

- Total cards backing the outline: 30 (within the acceptance
  band of 20-34, raised in v17 to accommodate the Chapter 7 import
  of 6 Chinese-CB strategy cards from sibling Section B).
- Stub sections: 0.
- Out-of-scope sections: 1 (onshore distressed-CB practice — covered
  obliquely in `cb-bond-floor-investment-value` and the China cards;
  the volume draft reduces 6.4 to a brief out-of-scope note rather
  than a substantive direct-source paragraph).

## Notes on Mapping Method

- Each leaf section names `Backing:` cards by relative path so the
  draft assembly can mechanically inherit citations from the cards.
- A single card may back multiple sections (e.g.
  `cb-greeks-delta-gamma-vega.md` backs 4.1, 4.3, and 5.2). This is
  expected and not a violation; the draft body addresses different
  facets in each section.
- Cross-references between sections use anchored relative-path links
  to the backing cards rather than between volume sections, ensuring
  the draft remains a faithful surface of the card layer.
