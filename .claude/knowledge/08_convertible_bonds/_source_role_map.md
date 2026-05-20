# Subcorpus 08 — Source-Role Map

This file maps every authored 08 card to its primary anchor source, its
supporting anchors, and explicit page spans, plus the per-card
`CFA Relevance` and `Source Stance` declarations enforced by the per-08
FM006 branch. The map is reverse-engineered from the 24 already-closed
`cb-*.md` cards' frontmatter. The finalized admissible 08 stance
vocabulary is recorded in
`_corpus_planning/07_subcorpus_08_stance_vocabulary.md`.

## Source-stance vocabulary

The fourteen primary-anchor `Source Stance:` values plus `supporting-only`
on subcorpus 08 cards (inventory-exact; matches the 40-card stance
distribution; 7 new primary stances added across v13a Rounds 2-15 plus
1 in v17 sibling-merge Section B) are:

- `primary-calamos` — `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf`.
- `primary-despiegeleer` — `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf`.
- `primary-anduquan` — `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` (legacy primary; 2014 2ed). 2 cards still use this stance (cb-china-call-redemption-rules + cb-china-downward-conversion) where Round-3 ADD_SUPPORTING amendments kept the 2014 primary.
- `primary-anduquan-3ed` — `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (v13a Round 3 admission; post-2022 SSE/SZSE rule regime). 6 cards use this stance: 4 v13a-authored — `cb-china-trading-mechanics` (UPGRADE_PRIMARY Round 3), `cb-china-no-call-commitments` (authored Round 6), `cb-china-downward-reset-signaling` (authored Round 8), and `cb-china-strong-call-game-theory` (authored Round 9) — plus 2 v17-imported — `cb-china-three-line-duplex-strategy` (v17 sibling-merge Section B) and `cb-china-forced-redemption-tactics-2020s` (v17 sibling-merge Section B).
- `primary-hull` — `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf`.
- `primary-lando` — `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf`.
- `primary-glasserman` — `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf`.
- `primary-csrc` — `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSRC/csrc-disclosure-standard-no-60.pdf` (v13a Round 2 admission; CSRC regulatory anchor).
- `primary-lianhe-research` — `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` (v13a Round 4 admission; distressed-CB workout taxonomy).
- `primary-nafmii-dajia` — `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` (v13a Round 5 admission; life-cycle credit-risk taxonomy).
- `primary-sse-szse` — `20_Chinese_Convertible_Bonds_Research/exchange_rules/SSE/sse-cb-rules-compilation.pdf` OR `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf` (v13a Round 12 admission; combined SSE-SZSE exchange-rule anchor — the only multi-PDF stance, accepting either PDF as Primary). 2 cards use this stance: `cb-china-exchange-price-limit-suitability-rules` (anchor SSE compilation) and `cb-china-csdc-settlement-mechanics` (anchor SZSE 2022 rule).
- `primary-sjtu-antai` — `20_Chinese_Convertible_Bonds_Research/academic_papers/SJTU_Antai/zhang-feng-cb-investment-strategy-2014.pdf` (v13a Round 13 admission; SJTU Antai Zhang+Feng 2014 working paper on Chinese CB T/T+1 conversion-arbitrage strategy regimes under 融资融券 short-borrow availability). 1 card uses this stance: `cb-china-t-plus-zero-arbitrage` (authored Round 13, source-tightened Rounds 14-15).
- `primary-hkex` — `20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch16-convertible-equity.pdf` OR `20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch28-convertible-debt.pdf` (v13a Round 15 admission; HKEX Main Board Listing Rules Convertible Securities anchor — the second multi-PDF stance after `primary-sse-szse`, accepting either PDF as Primary). 1 card uses this stance: `cb-china-hkex-offshore-cb-comparison` (authored Round 15).
- `primary-tao-tao-hai` — `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf` (v17 sibling-merge Section B admission; 饕饕海 + 优美 + 定风波 Snowball-KOL 攻守 PDF retail-CB strategy anchor). 4 cards use this stance: `cb-china-basket-diversification-strategy` (摊大饼), `cb-china-cb-vs-eb-comparison`, `cb-china-double-low-strategy` (双低), and `cb-china-downward-revision-game-strategy` (下修博弈) — all v17-imported.
- `supporting-only` — `Primary raw source:` is any of the fourteen admissible
  08 primaries above.

Philips, Thorp+Kassouf, and Zubulake are matrix-registered as
`primary_or_supporting: supporting`; their corresponding `primary-*`
stance values are NOT admitted (CITE-009 would reject the citation).
Koziol is matrix-registered as `primary` but no current `cb-*.md` card
declares it as primary; the inventory-exact rule excludes it. All four
remain available as quotable `Supporting sources:` entries.

Stance distribution across the 40 `cb-*.md` cards (24 closed + 10 v13a
authored + 6 v17 sibling-merge Section B imports: cb-china-csrc-disclosure-timing
Round 2, cb-china-distressed-workouts Round 4, cb-china-default-cohort-attribution
Round 5, cb-china-no-call-commitments Round 6, cb-china-downward-reset-signaling
Round 8, cb-china-strong-call-game-theory Round 9,
cb-china-exchange-price-limit-suitability-rules Round 12,
cb-china-csdc-settlement-mechanics Round 12,
cb-china-t-plus-zero-arbitrage Round 13,
cb-china-hkex-offshore-cb-comparison Round 15;
plus the 6 v17 Section B imports: cb-china-three-line-duplex-strategy,
cb-china-forced-redemption-tactics-2020s, cb-china-basket-diversification-strategy,
cb-china-cb-vs-eb-comparison, cb-china-double-low-strategy,
cb-china-downward-revision-game-strategy):

| Stance | Count | Cards |
|--------|------:|-------|
| `primary-calamos` | 6 | `cb-arbitrage-strategy`, `cb-conversion-premium`, `cb-credit-vs-equity-decomposition`, `cb-investor-clientele`, `cb-issuer-motives`, `cb-relative-value-screens` |
| `primary-despiegeleer` | 9 | `cb-bond-anatomy-and-cashflows`, `cb-bond-floor-investment-value`, `cb-call-and-put-protection`, `cb-conversion-feature-mechanics`, `cb-greeks-delta-gamma-vega`, `cb-mandatory-and-exotic-structures`, `cb-mandatory-vs-optional-conversion`, `cb-parity-and-conversion-value`, `cb-pde-and-free-boundary` |
| `primary-anduquan` | 2 | `cb-china-call-redemption-rules`, `cb-china-downward-conversion` (was 3 pre-Round-3; cb-china-trading-mechanics upgraded to primary-anduquan-3ed in Round 3) |
| `primary-anduquan-3ed` | 6 | `cb-china-trading-mechanics` (UPGRADE_PRIMARY Round 3), `cb-china-no-call-commitments` (authored Round 6), `cb-china-downward-reset-signaling` (authored Round 8), `cb-china-strong-call-game-theory` (authored Round 9), `cb-china-three-line-duplex-strategy` (v17 import), `cb-china-forced-redemption-tactics-2020s` (v17 import) |
| `primary-tao-tao-hai` | 4 | `cb-china-basket-diversification-strategy` (v17 import), `cb-china-cb-vs-eb-comparison` (v17 import), `cb-china-double-low-strategy` (v17 import), `cb-china-downward-revision-game-strategy` (v17 import) |
| `primary-hull` | 3 | `cb-binomial-tree-valuation`, `cb-payoff-decomposition-bond-plus-call`, `cb-volatility-surface` |
| `primary-lando` | 2 | `cb-credit-spread-machinery`, `cb-default-and-recovery` |
| `primary-glasserman` | 1 | `cb-monte-carlo-pricing` |
| `primary-csrc` | 1 | `cb-china-csrc-disclosure-timing` (authored Round 2) |
| `primary-lianhe-research` | 1 | `cb-china-distressed-workouts` (authored Round 4) |
| `primary-nafmii-dajia` | 1 | `cb-china-default-cohort-attribution` (authored Round 5) |
| `primary-sse-szse` | 2 | `cb-china-exchange-price-limit-suitability-rules` (authored Round 12; anchor SSE compilation pp.450-498), `cb-china-csdc-settlement-mechanics` (authored Round 12; anchor SZSE 2022 rule pp.1-14) |
| `primary-sjtu-antai` | 1 | `cb-china-t-plus-zero-arbitrage` (authored Round 13; anchor SJTU Antai Zhang+Feng 2014 pp.1-16) |
| `primary-hkex` | 1 | `cb-china-hkex-offshore-cb-comparison` (authored Round 15; anchor HKEX Ch.28 Convertible Debt Securities pp.1-2 + Ch.16 Convertible Equity Securities pp.1-1 as Supporting) |

## Per-anchor chapter / page-span index

- **Calamos 2003**: Ch.1-12 anchored via `pp.3-95` (arbitrage foundations), `pp.50-80` (conversion premium), `pp.130-260` (credit/equity decomposition and screens), `pp.220-260` (investor clientele, issuer motives).
- **DeSpiegeleer 2014**: Ch.1-7 anchored via `pp.21-200` covering bond anatomy, parity, conversion features, call/put protection, Greeks, mandatory/exotic structures, PDE/free-boundary.
- **Hull**: §10.11 `pp.241-242` (embedded-call view of convertibles), §27.4 `pp.650-653` (convertible tree with credit), §20-21 `pp.450-550` (vol surface).
- **Lando**: Ch.2-3 `pp.60-200` (hazard-rate + defaultable term structure for CB credit machinery).
- **Glasserman**: Ch.4-5 + Ch.7 `pp.300-450` (variance reduction + Greeks for CB Monte Carlo).
- **安道全**: Ch.3-8 `pp.20-200` (Chinese-market mechanics).

## Per-card source-role map (40 rows post-v17 sibling-merge Section B)

| Card | Stance | CFA Relevance | Primary anchor + span | Supporting anchors + spans | Coverage verdict |
|------|--------|----------------|------------------------|------------------------------|-------------------|
| `cb-arbitrage-strategy.md` | primary-calamos | extension | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.3-95 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.260-300; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-110; `Convertible_Bonds/classic_books_CB_english/Thorp_Kassouf_1967_Beat_the_Market.pdf` pp.50-130 | sufficient |
| `cb-binomial-tree-valuation.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-242 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-145; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-90 | sufficient |
| `cb-bond-anatomy-and-cashflows.md` | primary-despiegeleer | core | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.21-30 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.3-12; `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.5-18; `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.42-58 | sufficient |
| `cb-bond-floor-investment-value.md` | primary-despiegeleer | adjacent | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.40-58 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.30-50; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-90 | sufficient |
| `cb-call-and-put-protection.md` | primary-despiegeleer | extension | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.50-78 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.95-130; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-china-call-redemption-rules.md` | primary-anduquan | extension | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.80-150 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.95-130; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.50-78; `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.27-71 (added v13a Round 3 ADD_SUPPORTING); `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.17-48 (added v13a Round 3 ADD_SUPPORTING) | sufficient |
| `cb-china-csrc-disclosure-timing.md` | primary-csrc | extension | `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSRC/csrc-disclosure-standard-no-60.pdf` pp.2-7 | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.20-100; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.21-30 | sufficient |
| `cb-china-default-cohort-attribution.md` | primary-nafmii-dajia | extension | `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` pp.1-9 | `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` pp.1-15; `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-2025-h1-default-review-h2-outlook.pdf` pp.1-15 (v18 ADD_SUPPORTING); `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII/nafmii-2025-china-bond-market-reform-development-report.pdf` pp.30-50 (v18 ADD_SUPPORTING); `20_Chinese_Convertible_Bonds_Research/court_judicial/spc-bond-disputes-symposium-2020.pdf` pp.1-10; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.100-200; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-170 | sufficient |
| `cb-china-distressed-workouts.md` | primary-lianhe-research | extension | `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` pp.1-15 | `20_Chinese_Convertible_Bonds_Research/court_judicial/spc-bond-disputes-symposium-2020.pdf` pp.1-10; `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` pp.1-9; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.100-200; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-170 | sufficient |
| `cb-china-downward-reset-signaling.md` | primary-anduquan-3ed | extension | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.25-83 | `Convertible_Bonds/classic_pricing_books_english/Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf` pp.50-100 (migrated here from cb-china-downward-conversion in v13a Round 4 scope-trim); `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.100-200; `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.16-26; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.110-145 | sufficient |
| `cb-china-no-call-commitments.md` | primary-anduquan-3ed | extension | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.41-45 | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.80-150; `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.17-48; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.50-78 | sufficient |
| `cb-china-strong-call-game-theory.md` | primary-anduquan-3ed | extension | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.27-71 | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.80-150; `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.17-48; `Convertible_Bonds/classic_pricing_books_english/Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf` pp.20-50; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.50-78 | sufficient |
| `cb-china-downward-conversion.md` | primary-anduquan | extension | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.100-200 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.110-145; `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.25-83 (added v13a Round 3 ADD_SUPPORTING); `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.16-26 (added v13a Round 3 ADD_SUPPORTING) — Koziol pp.50-100 dropped from Supporting in v13a Round 4 scope-trim (strategic-investor framework migrated to `cb-china-downward-reset-signaling.md` in v13a Round 8) | sufficient |
| `cb-china-trading-mechanics.md` | primary-anduquan-3ed | extension | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.4-92 | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.20-100 (demoted to Supporting in v13a Round 3); `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.26-96 (added v13a Round 3); `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.50-90; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.95-130 | sufficient |
| `cb-china-exchange-price-limit-suitability-rules.md` | primary-sse-szse | extension | `20_Chinese_Convertible_Bonds_Research/exchange_rules/SSE/sse-cb-rules-compilation.pdf` pp.450-498 | `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf` pp.1-14; `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.27-71; `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.17-48 | sufficient |
| `cb-china-csdc-settlement-mechanics.md` | primary-sse-szse | extension | `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf` pp.1-14 (cited clauses §五-§十 + §三十九-§四十) | `20_Chinese_Convertible_Bonds_Research/exchange_rules/SSE/sse-cb-rules-compilation.pdf` pp.450-466; `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.4-92; `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.20-100 | sufficient (Round-13 source-tightened to claim only SSE/SZSE-rule-supported conventions; CSDC depository-side operational details out of scope) |
| `cb-china-t-plus-zero-arbitrage.md` | primary-sjtu-antai | extension | `20_Chinese_Convertible_Bonds_Research/academic_papers/SJTU_Antai/zhang-feng-cb-investment-strategy-2014.pdf` pp.1-16 | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.4-92; `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.17-48; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-130 (international comparison context only); `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.260-300 (international comparison context only) | sufficient (Round-14/Round-15 source-tightened to Zhang+Feng's actual T/T+1 conversion-arbitrage strategy regimes; Critical Rule 1: back-testing tables not imported; DeSpiegeleer/Calamos cited only as a single international-comparison paragraph, NOT as primary or supporting evidence for the China-onshore Zhang+Feng strategies; Round-15 Strategy A risk text aligned with C-14's "同当日卖空锁定" no-overnight-risk content) |
| `cb-china-hkex-offshore-cb-comparison.md` | primary-hkex | extension | `20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch28-convertible-debt.pdf` pp.1-2 | `20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch16-convertible-equity.pdf` pp.1-1; `20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` pp.1-30 (v18 ADD_SUPPORTING); `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.21-30 (international classification framework); `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.5-50 (cross-jurisdictional issuance patterns) | sufficient |
| `cb-conversion-feature-mechanics.md` | primary-despiegeleer | adjacent | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.30-44 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.13-30; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-242; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-conversion-premium.md` | primary-calamos | adjacent | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.50-80 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.55-80; `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` pp.30-55 | sufficient |
| `cb-credit-spread-machinery.md` | primary-lando | extension | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-130 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-130; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-credit-vs-equity-decomposition.md` | primary-calamos | extension | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-170 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.65-110; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-90 | sufficient |
| `cb-default-and-recovery.md` | primary-lando | extension | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.100-200 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-130; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-170 | sufficient |
| `cb-greeks-delta-gamma-vega.md` | primary-despiegeleer | extension | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.40-58 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.250-300; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-242; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-investor-clientele.md` | primary-calamos | extension | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.220-260 | `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` pp.50-130; `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.90-150; `20_Chinese_Convertible_Bonds_Research/sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` pp.1-17 (v18 ADD_SUPPORTING); `20_Chinese_Convertible_Bonds_Research/exchange_rules/PBOC/pboc-asset-management-guiding-opinions-2018.pdf` pp.1-15 (v18 ADD_SUPPORTING) | sufficient |
| `cb-issuer-motives.md` | primary-calamos | extension | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.220-260 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.20-30; `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` pp.15-50; `Convertible_Bonds/classic_pricing_books_english/Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf` pp.20-50 | sufficient |
| `cb-mandatory-and-exotic-structures.md` | primary-despiegeleer | extension | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.110-200 | `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.50-150; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.180-220; `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` pp.30-100 | sufficient |
| `cb-mandatory-vs-optional-conversion.md` | primary-despiegeleer | extension | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.110-145 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.180-220; `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.50-90 | sufficient |
| `cb-monte-carlo-pricing.md` | primary-glasserman | extension | `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` pp.300-450 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-145; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-parity-and-conversion-value.md` | primary-despiegeleer | adjacent | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.32-50 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.40-65; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-242; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-payoff-decomposition-bond-plus-call.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-242 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.65-110; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.80-120 | sufficient |
| `cb-pde-and-free-boundary.md` | primary-despiegeleer | extension | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-145 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-130 | sufficient |
| `cb-relative-value-screens.md` | primary-calamos | extension | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-260 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.65-110; `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` pp.90-130 | sufficient |
| `cb-volatility-surface.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.450-550 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.130-180; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.260-300 | sufficient |
| `cb-china-three-line-duplex-strategy.md` | primary-anduquan-3ed | extension | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.97-149 | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.200-220; `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.80-150 | sufficient (v17 import; 安道全 三线—复式 buy-side price-thresholds + sell-side strong-call trigger) |
| `cb-china-forced-redemption-tactics-2020s.md` | primary-anduquan-3ed | extension | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.171-298 | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.80-150 | sufficient (v17 import; holder-side 复式兌现 playbook anchored on strong-call trigger price) |
| `cb-china-basket-diversification-strategy.md` | primary-tao-tao-hai | extension | `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf` pp.63-86 | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.97-149 | sufficient (v17 import; 摊大饼 multi-strategy retail-CB basket discipline) |
| `cb-china-cb-vs-eb-comparison.md` | primary-tao-tao-hai | extension | `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf` pp.38-62 | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.10-59 | sufficient (v17 import; CB vs Exchangeable-Bond framing driven by shareholder-incentive asymmetry on 下修 willingness) |
| `cb-china-double-low-strategy.md` | primary-tao-tao-hai | extension | `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf` pp.63-86 | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.97-149; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.50-80 | sufficient (v17 import; 双低 defensive screen on price ∩ premium via 双低数值 composite score) |
| `cb-china-downward-revision-game-strategy.md` | primary-tao-tao-hai | extension | `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf` pp.63-86 | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.97-149; `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.100-200 | sufficient (v17 import; 下修博弈 3-category taxonomy 被动 / 主动 / 特殊事件 plus per-category selection criteria; outbound boundary excludes corporate-action mechanics + signaling-game payoff) |

## Boundary deferrals

- **Koziol (Strategic-Investor Valuation), Philips (Market History), Thorp+Kassouf (Historical Arbitrage), Zubulake (Worldwide Overview)** — RESERVED for possible future 08 specialty cards. Currently appear only in `Supporting sources:` of existing cards.
- **CFA Vol.5 derivatives readings (R45-R46)** — CROSS-LINK to subcorpus 07 (`deriv-*.md`) for the CFA-aligned derivatives core. 08 currently does not author standalone CFA-anchored cards because the convertible specialty cards subsume the CFA L1 surface.
- **Lando Pt.II+ (advanced reduced-form dynamics)** — DEFER.
- **Glasserman Ch.8+ (American options, advanced MC)** — DEFER.
- **Hull §35-37 (energy/weather/insurance/real options/case studies)** — OUT OF L1 SCOPE.

## v17 sibling-merge Section B topical-collision boundary discipline

The v17 sibling-merge round imports 6 China-CB strategy cards from the
sibling repository's Section B (Chinese retail-CB trading playbook). The
new `primary-tao-tao-hai` admit-set entry, the 4-card-usage line for
`primary-tao-tao-hai`, the 6-card-usage line for `primary-anduquan-3ed`,
and the updated 40-card distribution are recorded in the
`Source-stance vocabulary` section above (top of file). This section
records only what is NOT duplicated there: the outbound-only boundary
discipline applied to the 3 overlap cards per plan DEC-C.

Topical-collision boundary discipline (v17 plan DEC-C resolved outbound-only):

- `cb-china-downward-revision-game-strategy` declares `Out of scope:` against
  corporate-action mechanics + signaling-game payoff structure; outbound
  `See also:` points to `cb-china-downward-conversion` (mechanics) and
  `cb-china-downward-reset-signaling` (signaling-game).
- `cb-china-forced-redemption-tactics-2020s` declares `Out of scope:`
  against call-rule machinery + issuer-side strong-call game theory;
  outbound `See also:` points to `cb-china-call-redemption-rules` (rules)
  and `cb-china-strong-call-game-theory` (issuer-side equilibrium).
- `cb-china-basket-diversification-strategy` declares `Out of scope:`
  against cross-issuer fair-value / vol / credit-equity multifactor desk-
  arbitrage screens (Calamos-style); outbound `See also:` points to
  `cb-relative-value-screens`. No boundary required against
  `cb-china-distressed-workouts` (distinct surface).

No reverse `See also:` edits into existing master cards (the 34 v8/v13a/v13b
cards remain byte-identical per the v17 plan's 5th SHA256 diff-zero
invariant).

## v18 SOTA distillation extension (Round 2 — 4 new cards + 5 ADD_SUPPORTING amendments)

The v18 plan extends per-08 by 4 new cards and 5 ADD_SUPPORTING amendments
to existing cards. The total cb-* card count moves from 40 to 44.

### v18 new stance vocabulary (4 inventory-exact additions)

Per-08 admit-set extended from 14 to 18 admitted primary stances:

- `primary-csdc` — dual-stance accepting either CSDC Shanghai 2023 settlement business guide OR CSDC Shenzhen 2025 issuer business guide as Primary (mirrors `primary-sse-szse` precedent). Consumed by `cb-china-csdc-settlement-depth-2023-2025`.
- `primary-szse-2025` — SZSE 自律监管指引第15号 (2025 年修订). Consumed by `cb-china-szse-2025-cb-self-regulation-update`.
- `primary-china-galaxy` — 中国银河证券 公募基金产品适当性风险等级 (2025-10-29 版). Consumed by `cb-china-asset-management-regulation-and-fund-suitability`.
- `primary-clifford-chance-ap` — Clifford Chance Guide to Equity-Linked Products in Asia Pacific 2e (Feb 2025). Consumed by `cb-china-vs-asian-equity-linked-comparative`.

### v18 new cards (4 rows)

| Card | Stance | CFA Relevance | Primary anchor + span | Coverage verdict |
|------|--------|----------------|------------------------|-------------------|
| `cb-china-szse-2025-cb-self-regulation-update.md` | primary-szse-2025 | extension | `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` pp.1-12 | sufficient |
| `cb-china-csdc-settlement-depth-2023-2025.md` | primary-csdc | extension | `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` pp.1-30 (Primary as SH guide; dual-stance accepts SZ as alternative) | sufficient |
| `cb-china-asset-management-regulation-and-fund-suitability.md` | primary-china-galaxy | extension | `20_Chinese_Convertible_Bonds_Research/sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` pp.1-17 | sufficient |
| `cb-china-vs-asian-equity-linked-comparative.md` | primary-clifford-chance-ap | extension | `20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` pp.1-56 | sufficient |

### v18 ADD_SUPPORTING amendments (5 existing 08 cards + 1 cross-vertical 11)

- `cb-china-distressed-workouts.md` — add Lianhe 2025 H1 default review + Lianhe CB credit-risk-analysis-and-resolution research as Supporting; updates 2024-2025 default cohort + resolution mechanisms coverage.
- `cb-china-default-cohort-attribution.md` — add Lianhe 2025 H1 default review + NAFMII 2025 reform report as Supporting; updates 2027 maturity-cliff empirical confirmation + macro-regulatory context.
- `cb-china-hkex-offshore-cb-comparison.md` — add Clifford Chance Asia-Pacific Equity-Linked Products 2e (Feb 2025) as Supporting; extends HKEX-only comparison with Japan / Singapore Asia-Pacific comparative.
- `cb-investor-clientele.md` — add China Galaxy Securities 2025-10-29 fund suitability + PBOC 2018 资管新规 as Supporting; documents the 固收+ demand-side pipeline and 2025 allocator-side re-rating event.
- `cb-china-csdc-settlement-mechanics.md` — CROSS_LINK_ADD only (See Also entry pointing to new `cb-china-csdc-settlement-depth-2023-2025`); no body content change.
- Cross-vertical 11: `rm-chinese-cb-default-cohort-attribution.md` — add Lianhe 2025 H1 default review + Lianhe 2025 annual market report as Supporting. Per-11 FM006 admit-set NOT modified (per-11 remains `{primary-cfa, primary-mcneil, primary-cfa-notes}`).


