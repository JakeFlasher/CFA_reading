---
name: understanding-convertible-bonds
description: Routes convertible-bond questions to the distilled cards under .claude/knowledge/08_convertible_bonds/. Use when tasks mention convertible, CB, hybrid security, mandatory convert, reverse convertible, parity, conversion premium, conversion ratio, conversion price, bond floor, investment value, embedded call, dilution, double-signed gamma, soft call, contingent convertible (CoCo), Calamos, DeSpiegeleer, Hull §10.11 / §27.4, Lando credit risk, Thorp+Kassouf, Zubulake, Philips, 可转债, 安道全, or anything under .claude/knowledge/08_convertible_bonds/. Forbids EPUB citations (DEC-2 EPUB-blacklist) and worked numerical examples (Critical Rule 1). The first-batch deliverables target CFA L1 fixed-income / derivatives readings as the curriculum anchor; the rest of the vertical is specialty depth beyond CFA L1.
---

# Understanding Convertible Bonds

This skill owns every question about convertible bonds, hybrid securities,
embedded-option decompositions, conversion mechanics, bond-floor / parity
floors, conversion premium, convertible Greeks, and the convertible-arbitrage
playbook. It is the depth-first specialty for the CFA-1 quick-read series.

## Cards (read in this order for unfamiliar tasks)

The first six cards form the calibrated batch (Round 0) and should be read in
dependency order. The second batch (Round 2) layers on embedded-option
provisions, regime classification, the option Greeks, and issuer motives. Cards
below the dashed line in `_dependency_order.md` extend the vertical further.

### First batch (Round 0)

1. [`.claude/knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md`](../../knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md) — what a CB IS at issuance, the prospectus fields, the cash-flow stream
2. [`.claude/knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md`](../../knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md) — the embedded-call exercise mechanics, the dilution math, the continuation-value early-exercise rule
3. [`.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md`](../../knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md) — `B(t)` as the credit-risky lower bound; survival vs recovery PV; double-signed gamma
4. [`.claude/knowledge/08_convertible_bonds/cb-parity-and-conversion-value.md`](../../knowledge/08_convertible_bonds/cb-parity-and-conversion-value.md) — `q · S(t)` as the equity-side lower bound; ratio asymptotics
5. [`.claude/knowledge/08_convertible_bonds/cb-conversion-premium.md`](../../knowledge/08_convertible_bonds/cb-conversion-premium.md) — the gap `V(t) - q · S(t)` as embedded-call time value vs bond-floor cushion
6. [`.claude/knowledge/08_convertible_bonds/cb-payoff-decomposition-bond-plus-call.md`](../../knowledge/08_convertible_bonds/cb-payoff-decomposition-bond-plus-call.md) — the special-case European / no-default / non-callable identity `V = B + q · c(S, K_c, σ, r, δ, τ)`

### Second batch (Round 2)

7. [`.claude/knowledge/08_convertible_bonds/cb-call-and-put-protection.md`](../../knowledge/08_convertible_bonds/cb-call-and-put-protection.md) — issuer hard/soft call, holder put, parity-trigger mechanics, screw-clause forced conversion
8. [`.claude/knowledge/08_convertible_bonds/cb-mandatory-vs-optional-conversion.md`](../../knowledge/08_convertible_bonds/cb-mandatory-vs-optional-conversion.md) — PEPS/DECS family; flipped option ownership and concavity within `[L, U]`
9. [`.claude/knowledge/08_convertible_bonds/cb-credit-vs-equity-decomposition.md`](../../knowledge/08_convertible_bonds/cb-credit-vs-equity-decomposition.md) — practitioner-quoted `credit_pct` / `equity_pct` ratios and regime asymptotics
10. [`.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md`](../../knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md) — convertible Greeks (`Δ, Γ, ν, ρ, Θ, ε, ψ`); double-signed gamma in stress
11. [`.claude/knowledge/08_convertible_bonds/cb-issuer-motives.md`](../../knowledge/08_convertible_bonds/cb-issuer-motives.md) — coupon savings, delayed-equity, Stein-style signaling, distressed funding access
12. [`.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md`](../../knowledge/08_convertible_bonds/cb-arbitrage-strategy.md) — delta-hedged long-CB position, gamma scalp, vega P&L, theta drag, borrow-cost attribution
13. [`.claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md`](../../knowledge/08_convertible_bonds/cb-china-trading-mechanics.md) — China onshore (可转债) face/lot conventions, T+0 settlement, intraday-suspension price-limit rules

### Third batch (Round 3)

14. [`.claude/knowledge/08_convertible_bonds/cb-china-call-redemption-rules.md`](../../knowledge/08_convertible_bonds/cb-china-call-redemption-rules.md) — China strong-call (强赎) `15-of-30` parity-trigger rule, screw-clause forced conversion, post-trigger liquidity dynamics
15. [`.claude/knowledge/08_convertible_bonds/cb-china-downward-conversion.md`](../../knowledge/08_convertible_bonds/cb-china-downward-conversion.md) — China 下修 issuer-board strike-lowering proposal, shareholder-vote requirement, recent-price floor on the new strike
16. [`.claude/knowledge/08_convertible_bonds/cb-binomial-tree-valuation.md`](../../knowledge/08_convertible_bonds/cb-binomial-tree-valuation.md) — credit-aware CRR tree with default branch; backward induction with American-conversion / issuer-call / holder-put boundaries
17. [`.claude/knowledge/08_convertible_bonds/cb-credit-spread-machinery.md`](../../knowledge/08_convertible_bonds/cb-credit-spread-machinery.md) — hazard rate `h(t)`, credit-triangle `s ≈ h · (1−R)`, equity-coupled hazard, doubly-stochastic intensity
18. [`.claude/knowledge/08_convertible_bonds/cb-pde-and-free-boundary.md`](../../knowledge/08_convertible_bonds/cb-pde-and-free-boundary.md) — credit-augmented BSM PDE, three free boundaries, smooth-pasting at `S^*_conv(t)`
19. [`.claude/knowledge/08_convertible_bonds/cb-default-and-recovery.md`](../../knowledge/08_convertible_bonds/cb-default-and-recovery.md) — structural Merton vs reduced-form intensity; RFV/RMV/RTV recovery conventions; `R = 35%` practitioner default
20. [`.claude/knowledge/08_convertible_bonds/cb-volatility-surface.md`](../../knowledge/08_convertible_bonds/cb-volatility-surface.md) — implied-vol surface `σ(K, T)`; smile/skew/term structure; smile-aware embedded-call decomposition

### Fourth batch (Round 4 — capstone)

21. [`.claude/knowledge/08_convertible_bonds/cb-investor-clientele.md`](../../knowledge/08_convertible_bonds/cb-investor-clientele.md) — arbitrage funds, dedicated long-only, real-money, retail; clientele-flow imbalance term and elasticity
22. [`.claude/knowledge/08_convertible_bonds/cb-monte-carlo-pricing.md`](../../knowledge/08_convertible_bonds/cb-monte-carlo-pricing.md) — Longstaff-Schwartz regression-on-paths; soft-call trailing-window handling; default-event Bernoulli draw
23. [`.claude/knowledge/08_convertible_bonds/cb-relative-value-screens.md`](../../knowledge/08_convertible_bonds/cb-relative-value-screens.md) — adjusted conversion premium, credit/equity ratio, IV-RV gap, parity-spread; peer-group z-score ranking
24. [`.claude/knowledge/08_convertible_bonds/cb-mandatory-and-exotic-structures.md`](../../knowledge/08_convertible_bonds/cb-mandatory-and-exotic-structures.md) — PEPS/DECS/ACES/ELKS variants, contingent capital (CoCo), refix/reset, cap-and-floor

### Fifth batch (v13a Rounds 2-15 — Chinese-CB sub-vertical)

10 v13a-authored cards extend the 08 vertical with deep Chinese-market practice: regulatory mechanics, distressed workouts + default-cohort attribution, game-theoretic clauses, conversion-arbitrage strategy regimes, and HKEX offshore comparison.

25. [`.claude/knowledge/08_convertible_bonds/cb-china-csrc-disclosure-timing.md`](../../knowledge/08_convertible_bonds/cb-china-csrc-disclosure-timing.md) — CSRC Disclosure Standard No.60 prospectus disclosure cadence, CB-clause adjustment principles, shareholder-pledge disclosure
26. [`.claude/knowledge/08_convertible_bonds/cb-china-exchange-price-limit-suitability-rules.md`](../../knowledge/08_convertible_bonds/cb-china-exchange-price-limit-suitability-rules.md) — SSE/SZSE rulebook layer: price limits, suitability management, risk-disclosure, algo-trading reporting
27. [`.claude/knowledge/08_convertible_bonds/cb-china-csdc-settlement-mechanics.md`](../../knowledge/08_convertible_bonds/cb-china-csdc-settlement-mechanics.md) — Exchange-rule-side trading and settlement conventions: full-price quotation, same-day round-trip, multilateral net vs gross settlement
28. [`.claude/knowledge/08_convertible_bonds/cb-china-distressed-workouts.md`](../../knowledge/08_convertible_bonds/cb-china-distressed-workouts.md) — Distressed-CB workout taxonomy: 条款博弈 → 提前赎回 → 引入战投 → 债务重组 → 破产清算 → 退市联动
29. [`.claude/knowledge/08_convertible_bonds/cb-china-default-cohort-attribution.md`](../../knowledge/08_convertible_bonds/cb-china-default-cohort-attribution.md) — Post-2014 default-cohort risk-attribution: 搜特/鸿达/蓝盾/岭南/中装2 case taxonomy + 2027 maturity-cliff projection
30. [`.claude/knowledge/08_convertible_bonds/cb-china-no-call-commitments.md`](../../knowledge/08_convertible_bonds/cb-china-no-call-commitments.md) — 不赎回承诺 issuer non-call commitments and credible-commitment problem
31. [`.claude/knowledge/08_convertible_bonds/cb-china-downward-reset-signaling.md`](../../knowledge/08_convertible_bonds/cb-china-downward-reset-signaling.md) — 下修博弈 issuer/holder strategic interaction on downward-conversion price reset; asymmetric-information signaling
32. [`.claude/knowledge/08_convertible_bonds/cb-china-strong-call-game-theory.md`](../../knowledge/08_convertible_bonds/cb-china-strong-call-game-theory.md) — 强赎博弈 issuer/holder strategic interaction on forced-redemption timing; call vs no-call vs silent decision
33. [`.claude/knowledge/08_convertible_bonds/cb-china-t-plus-zero-arbitrage.md`](../../knowledge/08_convertible_bonds/cb-china-t-plus-zero-arbitrage.md) — Chinese CB conversion-arbitrage strategy regimes (Zhang+Feng T/T+1 cases under 融资融券 short-borrow availability)
34. [`.claude/knowledge/08_convertible_bonds/cb-china-hkex-offshore-cb-comparison.md`](../../knowledge/08_convertible_bonds/cb-china-hkex-offshore-cb-comparison.md) — HKEX Main Board Listing Rules Ch.28 + Ch.16 offshore convertible-securities listing regime contrasted against China-onshore CSRC/SSE/SZSE
35. [`.claude/knowledge/08_convertible_bonds/cb-china-cb-vs-eb-comparison.md`](../../knowledge/08_convertible_bonds/cb-china-cb-vs-eb-comparison.md) — CB vs Exchangeable-Bond framing ("牛市都一样, 熊市大不同") driven by shareholder-incentive asymmetry on 下修 willingness
36. [`.claude/knowledge/08_convertible_bonds/cb-china-three-line-duplex-strategy.md`](../../knowledge/08_convertible_bonds/cb-china-three-line-duplex-strategy.md) — 安道全 三线—复式 buy-side price-thresholds (建仓线 / 加仓线 / 重仓线) paired with sell-side strong-call-trigger line
37. [`.claude/knowledge/08_convertible_bonds/cb-china-forced-redemption-tactics-2020s.md`](../../knowledge/08_convertible_bonds/cb-china-forced-redemption-tactics-2020s.md) — 复式兌现 holder-side sell-and-buy-back playbook anchored on strong-call trigger price
38. [`.claude/knowledge/08_convertible_bonds/cb-china-double-low-strategy.md`](../../knowledge/08_convertible_bonds/cb-china-double-low-strategy.md) — 双低 defensive screen on (price ∩ premium) via 双低数值 composite score; adjustable (X, Y) weighting
39. [`.claude/knowledge/08_convertible_bonds/cb-china-downward-revision-game-strategy.md`](../../knowledge/08_convertible_bonds/cb-china-downward-revision-game-strategy.md) — 下修博弈 3-category event-driven taxonomy (被动下修 / 主动下修 / 特殊事件博弈) with per-category selection criteria
40. [`.claude/knowledge/08_convertible_bonds/cb-china-basket-diversification-strategy.md`](../../knowledge/08_convertible_bonds/cb-china-basket-diversification-strategy.md) — 摊大饼 multi-strategy retail-CB basket (三个尽可能 + 筛选分散 + 不做预测 + 低频轮动 + 小步调仓)

### Seventh batch (v18 — Chinese-CB SOTA distillation, 4 new cards)

4 v18-authored cards extend the 08 vertical with current-state (2024-2025) Chinese-CB regulatory mechanics, demand-side allocator framework, and pan-Asian comparative law. Stance-minimal FM006 admits 4 new primaries: `primary-szse-2025`, `primary-csdc` (dual-stance SH+SZ), `primary-china-galaxy`, `primary-clifford-chance-ap`.

41. [`.claude/knowledge/08_convertible_bonds/cb-china-szse-2025-cb-self-regulation-update.md`](../../knowledge/08_convertible_bonds/cb-china-szse-2025-cb-self-regulation-update.md) — SZSE 自律监管指引第15号 (2025 修订): treasury / repurchased shares as conversion-source admission, 3-5-trading-day interest-payment pre-announcement, §32 holder-side same-day fixed-sequence application processing order (trading/transfer → put-back → conversion → custody-transfer; redemption NOT in sequence)
42. [`.claude/knowledge/08_convertible_bonds/cb-china-csdc-settlement-depth-2023-2025.md`](../../knowledge/08_convertible_bonds/cb-china-csdc-settlement-depth-2023-2025.md) — CSDC depository-side operational layering (SH 2023 + SZ 2025): directional CB transfer (定向 CB), restricted-vs-unrestricted CB share-nature classification, depository-side same-day request-priority ordering
43. [`.claude/knowledge/08_convertible_bonds/cb-china-asset-management-regulation-and-fund-suitability.md`](../../knowledge/08_convertible_bonds/cb-china-asset-management-regulation-and-fund-suitability.md) — Chinese CB demand-side pipeline: PBOC 2018 资管新规 NAV-based asset-management regime + 中国银河证券 2025-10-29 fund-suitability re-rating (first allocator-side CB-heavy fund tier-up)
44. [`.claude/knowledge/08_convertible_bonds/cb-china-vs-asian-equity-linked-comparative.md`](../../knowledge/08_convertible_bonds/cb-china-vs-asian-equity-linked-comparative.md) — cross-Asian comparative legal taxonomy (Clifford Chance APAC 2e Feb 2025): all four jurisdictions (Japan 新株予約権付社債 named per 会社法 convention, HK Ch.28, Singapore SGX-ST, China onshore) share the embedded-option CB structure; differentiated by China-specific 下修 reset + 强赎 trigger; 分離型 Japanese detachable-warrant variant out of scope

## Style and rule references

- [`.claude/knowledge/08_convertible_bonds/_style_guide.md`](../../knowledge/08_convertible_bonds/_style_guide.md) — calibrated authoring standard
- [`.claude/knowledge/08_convertible_bonds/_dependency_order.md`](../../knowledge/08_convertible_bonds/_dependency_order.md) — prerequisite DAG
- [`CLAUDE.md`](../../../CLAUDE.md) Critical Rules 1-6 (no numerical examples, citations required, ASCII diagrams, OK/GOOD-rated PDFs only, EPUB blacklist, no invented proofs)
- [`_corpus_planning/05_source_matrix.md`](../../../_corpus_planning/05_source_matrix.md) — quotable sources with audit ratings and SHA256 hashes

## Trigger keywords

- English: convertible, CB, hybrid security, mandatory convert, reverse convertible, parity, conversion ratio, conversion price, conversion premium, bond floor, investment value, embedded call, embedded option, double-signed gamma, soft call, hard call, holder put, contingent convertible, CoCo, dilution, conversion-eligible
- Authors: Calamos, DeSpiegeleer, Schoutens, Van Hulle, Hull, Lando, Glasserman, Koziol, Maitland, Philips, Thorp, Kassouf, Zubulake, 安道全, 饕餮海, 优美, 定风波
- Chinese: 可转债, 转股价, 转股溢价率, 转股比例, 强赎, 下修, 回售
- Source spans: Hull §10.11 (embedded-call view, pp.241-242), Hull §27.4 (convertible tree with credit, pp.650-653), DeSpiegeleer §2-§3, Calamos §1-§5, Lando §3-§4

## Hard rules (CLAUDE.md Critical Rules)

| # | Forbidden | Why |
|---|---|---|
| 1 | Worked numerical examples (`Example 1: ...`, `coupon = 5%`, `Compute YTM = ...`) in cards or volume drafts | Critical Rule 1: aim is mental model, not arithmetic drill. Linter codes NUM-001 / NUM-002. |
| 2 | EPUB citations in any frontmatter or body (Maitland 2022 EPUB, 攻守 EPUB) | DEC-2 EPUB-blacklist; no stable page anchors. Linter codes EPUB-001 / EPUB-002. |
| 3 | Combined-CFA-PDF citations without `Vol.<N>/pp.<P-Q>` qualifier | AC-2.1: the 4353-page combined PDF needs disambiguation. Linter code CITE-005. |
| 4 | Hull `pp.602-615` for convertible claims | Those pages are credit derivatives, not convertibles. Use Hull §10.11 pp.241-242 or §27.4 pp.650-653. |
| 5 | Image diagrams (PIL, matplotlib, mermaid, plantuml) | Critical Rule 3: ASCII only. |
| 6 | LLM-generated proofs the source does not contain | Critical Rule 6: rigor is bounded by source. |

## Allowed surfaces

- Quotable PDFs per `_corpus_planning/05_source_matrix.md` (Calamos, DeSpiegeleer, Hull, Lando, Glasserman, Koziol, Philips, Thorp+Kassouf, Zubulake, 安道全, CFA 2022 L1 with `Vol.<N>/pp.<P-Q>`).
- ASCII diagrams (call payoff, put payoff, parity vs floor overlay, T-account, decision tree). Must be ≤80 columns, with `<!-- primitive: <name> source: _diagram_primitives.md -->` comment if the diagram instantiates a primitive (once `_diagram_primitives.md` lands).
- Symbolic mathematical reasoning (named results, asymptotics, no plug-and-chug arithmetic).
- Chinese terms in parentheses inline within English card bodies, e.g. `conversion premium (转股溢价率)`. No parallel English/Chinese cards (DEC-5).

## Cross-references to other skills

- Pure equity valuation (DDM, FCFE) → `understanding-equity-valuation` skill (24 cards on disk; vertical complete)
- Term-structure dynamics, hazard rates → `understanding-fixed-income-and-credit` skill (Round 8 first-batch stub authored)
- Standalone option Greeks, vol surfaces → `understanding-derivatives-and-volatility` skill (Round 17 first-batch stub authored)
- Monte Carlo / numerical pricing → the quantitative-methods skill (subcorpus 01; not yet authored)

## Operator workflow

```
python3 tools/audit_pdf_quality.py Convertible_Bonds/ --audit-epub
                                    # Re-validate source ratings before citing.
python3 scripts/kb/lint_cards.py .claude/knowledge/08_convertible_bonds/
                                    # Schema, citation density, EPUB policy,
                                    # numerical-example heuristic.
python3 scripts/kb/lint_cards.py --check-deps --check-primitives --check-style-guide
                                    # Cross-cutting checks.
python3 scripts/kb/build_manifest.py
                                    # Rebuild .claude/kb_manifest.sqlite +
                                    # .claude/kb_manifest.json (once AC-9 lands).
```

## Cite consulted files

End every reply with `## Knowledge Consulted` listing the cards and raw
sources actually opened. The listed paths must exist on disk; reviewers may
spot-check.
