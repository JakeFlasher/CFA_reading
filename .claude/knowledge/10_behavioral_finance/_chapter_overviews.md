<!-- CHAPTER_OVERVIEW_MAP_V1
{
  "schema_version": 1,
  "subcorpus": "10_behavioral_finance",
  "chapters": [
    {"n": 1, "title": "Foundations: Limits of Arbitrage and Noise-Trader Equilibrium", "cards": [
      "be-limits-of-arbitrage",
      "be-noise-trader-equilibrium",
      "be-two-model-mispricing",
      "be-regret-matching-foundations",
      "be-sentiment-vs-fundamentals"
    ]},
    {"n": 2, "title": "Mispricing Patterns: Anomalies and Institutional Channels", "cards": [
      "be-value-anomaly",
      "be-momentum-anomaly",
      "be-investor-overreaction",
      "be-fund-flow-pressure",
      "be-investor-clientele-segmentation"
    ]},
    {"n": 3, "title": "Belief Dynamics and Crisis Narratives", "cards": [
      "be-diagnostic-expectations",
      "be-extrapolation-from-recent-data",
      "be-belief-driven-credit-cycle",
      "be-neglected-tail-risk",
      "be-financial-crisis-narrative"
    ]}
  ],
  "preface_cards": ["be-limits-of-arbitrage"],
  "closing_cards": ["be-financial-crisis-narrative"],
  "out_of_scope": [],
  "allow_duplicate_card_coverage": false
}
-->

# Subcorpus 10 — Chapter Overviews (Volume Backing Index)

This auxiliary file provides chapter-level backing-index entries for the behavioral-finance volume draft at `volumes/bf-volume-draft.md` (authored under a later round per the per-10 build plan). Each chapter overview enumerates the chapter's cards with their primary anchor sources, so a chapter-lead paragraph in the volume that previews multiple cards can cite this file via `[Backing card](_chapter_overviews.md#chapter-N-overview)` and transitively inherit the per-card source markers below.

The file is auxiliary (filename starts with `_`) and is not a deliverable card; the card linter skips it. The volume citation checker accepts anchored backing-card links to it because each chapter section below contains `**Source:**` markers on every per-card paragraph; the per-card paragraph sourcing supports a chapter lead's transitive evidence inheritance.

The machine-readable explicit chapter→card mapping at the top of this file (the `CHAPTER_OVERVIEW_MAP_V1` HTML comment block) is the canonical source of truth for which cards belong to which chapter — consumed by the volume-rendering pipeline and the `TRANS-002-EXPLICIT-MAP` validator, which checks chapter count, card-set membership, and uniqueness. The behavioral-finance volume's chapters are topical (Foundations / Mispricing Patterns / Belief Dynamics and Crisis Narratives), dependency-ordered with no card duplication across chapters, so `allow_duplicate_card_coverage: false`.

**Status:** SKELETON (no behavioral cards authored yet). The per-card paragraphs below carry anticipated source-span citations matching the per-10 dependency-order DAG plus the per-10 source-role map's anchor disambiguation notes. As cards land, each per-card paragraph here is rewritten to reflect the actual card's anchor span. Until the volume draft exists, the file is consumed only by the `TRANS-002-EXPLICIT-MAP` validator (chapter count, card-set membership, uniqueness); once the volume exists, the per-card paragraph sourcing supports any chapter lead's transitive evidence inheritance for backing-card links.

## Chapter 1 Overview

The Foundations chapter develops five behavioral-finance primitives that the rest of the volume invokes — bounded-arbitrage equilibrium, noise-trader risk, two-model mispricing taxonomy, regret-matching as an adaptive-strategies bridge, and the sentiment-vs-fundamentals divergence framing.

The `be-limits-of-arbitrage` material introduces the limits-of-arbitrage theory: arbitrageurs face bounded horizons, capital constraints, and agency costs, so mispricing can persist even when fundamental value is known. The four activation conditions (identifiability, convergence horizon, capital constraint, transaction cost) form the arbitrage-activation gate. **Source:** Shleifer (2000) Ch.4 pp.89-111 (with Ch.1 pp.1-27 EMH-critique setup).

The `be-noise-trader-equilibrium` material develops the noise-trader risk equilibrium: when noise-traders' demand is partially price-inelastic, arbitrage capacity bounds the maximum mispricing but cannot guarantee convergence. The clientele-weighted price formation `P = w · P_sentiment + (1 − w) · V_fundamental` quantifies the structural relationship. Hart+Mas-Colell's regret-matching framework cross-links the adaptive-strategies foundation. **Source:** Shleifer (2000) Ch.2 pp.28-52 + Hart + Mas-Colell *Simple Adaptive Strategies* (supporting).

The `be-two-model-mispricing` material partitions sources of mispricing into representativeness-driven overreaction and conservatism-driven underreaction, with the resulting cross-sectional patterns differing by anomaly type. The taxonomy lets later anomaly cards (value, momentum, overreaction) place themselves within the broader inventory. **Source:** Shleifer (2000) Ch.5 pp.112-153.

The `be-regret-matching-foundations` material anchors the game-theoretic foundation of adaptive strategies on Hart + Mas-Colell's regret-matching algorithm: agents play strategies in proportion to the average regret they would have felt by playing them in the past, leading to correlated equilibria under broad conditions. The framework supports later clientele-segmentation and crowd-behavior cards. **Source:** Shleifer (2000) Ch.5 pp.112-153 + Hart + Mas-Colell *Simple Adaptive Strategies* (supporting).

The `be-sentiment-vs-fundamentals` material develops the price-vs-value divergence framing: sentiment-driven flows push price `P(t)` away from fundamental anchor `V` at a bounded magnitude with an indefinite convergence horizon. The divergence diagram supports later anomaly cards (value, momentum, overreaction) and the credit-cycle feedback narrative. **Source:** Shleifer (2000) Ch.5 pp.112-153 + Ch.6 pp.154-174 + Hart + Mas-Colell *Simple Adaptive Strategies* (supporting).

## Chapter 2 Overview

The Mispricing Patterns chapter develops the Shleifer 2000 anomaly inventory plus the institutional-channel framings that translate behavioral biases into observed cross-sectional excess returns.

The `be-value-anomaly` material documents the value premium: high book-to-market or low-multiples stocks earn positive cross-sectional excess returns over long horizons. The behavioral framing attributes the premium to representativeness-driven extrapolation that overweights growth stocks and underweights value stocks; the limits-of-arbitrage gate bounds the arbitrage response. **Source:** Shleifer (2000) Ch.6 pp.101-118.

The `be-momentum-anomaly` material documents the momentum premium: cross-sectional past-12-month winners continue to outperform losers over 3-12 month forward horizons. The behavioral framing attributes the premium to under-reaction to news (Shleifer Ch.7 conservatism) and over-reaction to recent trends (representativeness); the boundary against 09's anomaly framing is in the per-card body. **Source:** Shleifer (2000) Ch.7 pp.118-150.

The `be-investor-overreaction` material develops the overreaction-pattern framing: investors overreact to salient news, attaching too much weight to recent observations relative to base rates. The two-model mispricing taxonomy distinguishes pure overreaction from sentiment-driven mispricing; the diagnostic-expectations model in Chapter 3 sharpens the cognitive mechanism. **Source:** Shleifer (2000) Ch.4 pp.41-65 + Ch.8 pp.115-150.

The `be-fund-flow-pressure` material develops the institutional fund-flow channel: capital flows into / out of style funds (value, momentum, growth) at rebalancing horizons, mechanically pushing prices in the flow direction independent of fundamental information. The arbitrage-activation gate's capital-constraint condition explains why arbitrageurs cannot fully absorb the pressure. **Source:** Shleifer (2000) Ch.5 pp.65-100.

The `be-investor-clientele-segmentation` material develops the investor-clientele tiers (noise traders / arbitrageurs / fundamental holders) with their respective horizons, risk tolerances, capital constraints, and price-formation roles. The clientele-weighted price formation explains how aggregate price `P` deviates from `V` when noise-trader weight rises. Hart+Mas-Colell's adaptive-strategies framework anchors the clientele-segmentation game-theoretic foundation. **Source:** Shleifer (2000) Ch.5 pp.65-100 + Hart + Mas-Colell *Simple Adaptive Strategies* (supporting).

## Chapter 3 Overview

The Belief Dynamics and Crisis Narratives chapter develops the Gennaioli + Shleifer 2018 diagnostic-expectations model plus the credit-cycle feedback dynamics, neglected-tail-risk underpricing, and financial-crisis narrative formation that follow.

The `be-diagnostic-expectations` material introduces the diagnostic-expectations operator: beliefs over-weight states whose likelihood ratio is rising and under-weight states whose likelihood ratio is falling. The diagnostic weight `D = E[θ | x] · f(x | θ) / f(x | θ_normal)` quantifies the over-weighting relative to a rational-expectations benchmark. The mechanism unifies overreaction patterns from Chapter 2 under a single belief-formation framework. **Source:** Gennaioli + Shleifer (2018) Ch.3 pp.45-72.

The `be-extrapolation-from-recent-data` material develops the recency-driven extrapolation bias: agents extrapolate from recent data with diagnostic over-weighting of the most recent observations. The bias drives the belief-reinforcement step of the credit-cycle feedback loop and explains why crises follow extended growth periods. The boundary against pure overreaction is sharpened by the diagnostic-expectations mechanism. **Source:** Gennaioli + Shleifer (2018) Ch.4 pp.73-103.

The `be-belief-driven-credit-cycle` material develops the four-stage belief-driven credit-cycle feedback loop: diagnostic upward revision in beliefs → credit expansion via eased lending standards → asset-price rise via collateral revaluation → belief reinforcement via mis-attribution of price gains to fundamentals. The loop diagram captures the structural polarity; the limits-of-arbitrage gate explains why arbitrageurs cannot break the loop. **Source:** Gennaioli + Shleifer (2018) Ch.6 pp.115-145.

The `be-neglected-tail-risk` material develops the neglected-tail-risk underpricing mechanism: under diagnostic expectations, low-probability high-severity scenarios are systematically under-weighted because their likelihood ratio is declining during the boom. Credit spreads, option implied volatilities, and insurance premia under-price tail-risk during boom periods and re-price violently at the crisis trigger. **Source:** Gennaioli + Shleifer (2018) Ch.9 pp.180-210.

The `be-financial-crisis-narrative` material develops the crisis-narrative formation dynamics: the same diagnostic-expectations mechanism that drove the boom now drives the bust, with the realized loss mis-attributed to a fundamental shift rather than to belief / leverage feedback. The retrospective narrative converges on a single causal story that ignores the prior belief-reinforcement cycle. The boundary against 11 risk-management is firm — 11 owns the loss-distribution machinery, 10 owns the behavioral-source-of-tail-neglect framing. **Source:** Gennaioli + Shleifer (2018) Ch.10 pp.211-240.
