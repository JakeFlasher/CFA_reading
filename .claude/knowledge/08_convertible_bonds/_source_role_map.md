# Subcorpus 08 — Source-Role Map

This file maps every authored 08 card to its primary anchor source, its
supporting anchors, and explicit page spans, plus the per-card
`CFA Relevance` and `Source Stance` declarations enforced by the per-08
FM006 branch. The map is reverse-engineered from the 24 already-closed
`cb-*.md` cards' frontmatter. The finalized admissible 08 stance
vocabulary is recorded in
`_corpus_planning/07_subcorpus_08_stance_vocabulary.md`.

## Source-stance vocabulary

The ten primary-anchor `Source Stance:` values plus `supporting-only`
on subcorpus 08 cards (inventory-exact; matches the 27-card stance
distribution; 4 new primary stances added across v13a Rounds 2-5) are:

- `primary-calamos` — `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf`.
- `primary-despiegeleer` — `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf`.
- `primary-anduquan` — `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` (legacy primary; 2014 2ed). 2 cards still use this stance (cb-china-call-redemption-rules + cb-china-downward-conversion) where Round-3 ADD_SUPPORTING amendments kept the 2014 primary.
- `primary-anduquan-3ed` — `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书"三线—复式"策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` (v13a Round 3 admission; post-2022 SSE/SZSE rule regime). 1 card (cb-china-trading-mechanics) uses this stance after UPGRADE_PRIMARY rewrite.
- `primary-hull` — `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf`.
- `primary-lando` — `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf`.
- `primary-glasserman` — `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf`.
- `primary-csrc` — `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSRC/csrc-disclosure-standard-no-60.pdf` (v13a Round 2 admission; CSRC regulatory anchor).
- `primary-lianhe-research` — `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` (v13a Round 4 admission; distressed-CB workout taxonomy).
- `primary-nafmii-dajia` — `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` (v13a Round 5 admission; life-cycle credit-risk taxonomy).
- `supporting-only` — `Primary raw source:` is any of the nine admissible
  08 primaries above.

Philips, Thorp+Kassouf, and Zubulake are matrix-registered as
`primary_or_supporting: supporting`; their corresponding `primary-*`
stance values are NOT admitted (CITE-009 would reject the citation).
Koziol is matrix-registered as `primary` but no current `cb-*.md` card
declares it as primary; the inventory-exact rule excludes it. All four
remain available as quotable `Supporting sources:` entries.

Stance distribution across the 28 `cb-*.md` cards (24 closed + 4 v13a
authored: cb-china-csrc-disclosure-timing Round 2, cb-china-distressed-
workouts Round 4, cb-china-default-cohort-attribution Round 5,
cb-china-no-call-commitments Round 6):

| Stance | Count | Cards |
|--------|------:|-------|
| `primary-calamos` | 6 | `cb-arbitrage-strategy`, `cb-conversion-premium`, `cb-credit-vs-equity-decomposition`, `cb-investor-clientele`, `cb-issuer-motives`, `cb-relative-value-screens` |
| `primary-despiegeleer` | 9 | `cb-bond-anatomy-and-cashflows`, `cb-bond-floor-investment-value`, `cb-call-and-put-protection`, `cb-conversion-feature-mechanics`, `cb-greeks-delta-gamma-vega`, `cb-mandatory-and-exotic-structures`, `cb-mandatory-vs-optional-conversion`, `cb-parity-and-conversion-value`, `cb-pde-and-free-boundary` |
| `primary-anduquan` | 2 | `cb-china-call-redemption-rules`, `cb-china-downward-conversion` (was 3 pre-Round-3; cb-china-trading-mechanics upgraded to primary-anduquan-3ed in Round 3) |
| `primary-anduquan-3ed` | 2 | `cb-china-trading-mechanics` (UPGRADE_PRIMARY Round 3), `cb-china-no-call-commitments` (authored Round 6) |
| `primary-hull` | 3 | `cb-binomial-tree-valuation`, `cb-payoff-decomposition-bond-plus-call`, `cb-volatility-surface` |
| `primary-lando` | 2 | `cb-credit-spread-machinery`, `cb-default-and-recovery` |
| `primary-glasserman` | 1 | `cb-monte-carlo-pricing` |
| `primary-csrc` | 1 | `cb-china-csrc-disclosure-timing` (authored Round 2) |
| `primary-lianhe-research` | 1 | `cb-china-distressed-workouts` (authored Round 4) |
| `primary-nafmii-dajia` | 1 | `cb-china-default-cohort-attribution` (authored Round 5) |

## Per-anchor chapter / page-span index

- **Calamos 2003**: Ch.1-12 anchored via `pp.3-95` (arbitrage foundations), `pp.50-80` (conversion premium), `pp.130-260` (credit/equity decomposition and screens), `pp.220-260` (investor clientele, issuer motives).
- **DeSpiegeleer 2014**: Ch.1-7 anchored via `pp.21-200` covering bond anatomy, parity, conversion features, call/put protection, Greeks, mandatory/exotic structures, PDE/free-boundary.
- **Hull**: §10.11 `pp.241-242` (embedded-call view of convertibles), §27.4 `pp.650-653` (convertible tree with credit), §20-21 `pp.450-550` (vol surface).
- **Lando**: Ch.2-3 `pp.60-200` (hazard-rate + defaultable term structure for CB credit machinery).
- **Glasserman**: Ch.4-5 + Ch.7 `pp.300-450` (variance reduction + Greeks for CB Monte Carlo).
- **安道全**: Ch.3-8 `pp.20-200` (Chinese-market mechanics).

## Per-card source-role map (28 rows post-v13a-Round-6)

| Card | Stance | CFA Relevance | Primary anchor + span | Supporting anchors + spans | Coverage verdict |
|------|--------|----------------|------------------------|------------------------------|-------------------|
| `cb-arbitrage-strategy.md` | primary-calamos | extension | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.3-95 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.260-300; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-110; `Convertible_Bonds/classic_books_CB_english/Thorp_Kassouf_1967_Beat_the_Market.pdf` pp.50-130 | sufficient |
| `cb-binomial-tree-valuation.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-242 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-145; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-90 | sufficient |
| `cb-bond-anatomy-and-cashflows.md` | primary-despiegeleer | core | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.21-30 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.3-12; `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.5-18; `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.42-58 | sufficient |
| `cb-bond-floor-investment-value.md` | primary-despiegeleer | adjacent | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.40-58 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.30-50; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-90 | sufficient |
| `cb-call-and-put-protection.md` | primary-despiegeleer | extension | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.50-78 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.95-130; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-china-call-redemption-rules.md` | primary-anduquan | extension | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.80-150 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.95-130; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.50-78; `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书"三线—复式"策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.27-71 (added v13a Round 3 ADD_SUPPORTING); `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.17-48 (added v13a Round 3 ADD_SUPPORTING) | sufficient |
| `cb-china-csrc-disclosure-timing.md` | primary-csrc | extension | `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSRC/csrc-disclosure-standard-no-60.pdf` pp.2-7 | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.20-100; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.21-30 | sufficient |
| `cb-china-default-cohort-attribution.md` | primary-nafmii-dajia | extension | `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` pp.1-9 | `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` pp.1-15; `20_Chinese_Convertible_Bonds_Research/court_judicial/spc-bond-disputes-symposium-2020.pdf` pp.1-10; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.100-200; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-170 | sufficient |
| `cb-china-distressed-workouts.md` | primary-lianhe-research | extension | `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` pp.1-15 | `20_Chinese_Convertible_Bonds_Research/court_judicial/spc-bond-disputes-symposium-2020.pdf` pp.1-10; `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` pp.1-9; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.100-200; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-170 | sufficient |
| `cb-china-no-call-commitments.md` | primary-anduquan-3ed | extension | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书"三线—复式"策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.41-45 | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.80-150; `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.17-48; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.50-78 | sufficient |
| `cb-china-downward-conversion.md` | primary-anduquan | extension | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.100-200 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.110-145; `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书"三线—复式"策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.25-83 (added v13a Round 3 ADD_SUPPORTING); `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.16-26 (added v13a Round 3 ADD_SUPPORTING) — Koziol pp.50-100 dropped from Supporting in v13a Round 4 scope-trim (strategic-investor framework migrates to planned cb-china-downward-reset-signaling card) | sufficient |
| `cb-china-trading-mechanics.md` | primary-anduquan-3ed | extension | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书"三线—复式"策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` pp.4-92 | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` pp.20-100 (demoted to Supporting in v13a Round 3); `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` pp.26-96 (added v13a Round 3); `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.50-90; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.95-130 | sufficient |
| `cb-conversion-feature-mechanics.md` | primary-despiegeleer | adjacent | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.30-44 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.13-30; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-242; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-conversion-premium.md` | primary-calamos | adjacent | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.50-80 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.55-80; `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` pp.30-55 | sufficient |
| `cb-credit-spread-machinery.md` | primary-lando | extension | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-130 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-130; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-credit-vs-equity-decomposition.md` | primary-calamos | extension | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-170 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.65-110; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-90 | sufficient |
| `cb-default-and-recovery.md` | primary-lando | extension | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.100-200 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-130; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-170 | sufficient |
| `cb-greeks-delta-gamma-vega.md` | primary-despiegeleer | extension | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.40-58 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.250-300; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-242; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-investor-clientele.md` | primary-calamos | extension | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.220-260 | `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` pp.50-130; `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.90-150 | sufficient |
| `cb-issuer-motives.md` | primary-calamos | extension | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.220-260 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.20-30; `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` pp.15-50; `Convertible_Bonds/classic_pricing_books_english/Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf` pp.20-50 | sufficient |
| `cb-mandatory-and-exotic-structures.md` | primary-despiegeleer | extension | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.110-200 | `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.50-150; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.180-220; `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` pp.30-100 | sufficient |
| `cb-mandatory-vs-optional-conversion.md` | primary-despiegeleer | extension | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.110-145 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.180-220; `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` pp.50-90 | sufficient |
| `cb-monte-carlo-pricing.md` | primary-glasserman | extension | `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` pp.300-450 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-145; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-parity-and-conversion-value.md` | primary-despiegeleer | adjacent | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.32-50 | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.40-65; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-242; `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653 | sufficient |
| `cb-payoff-decomposition-bond-plus-call.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-242 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653; `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.65-110; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.80-120 | sufficient |
| `cb-pde-and-free-boundary.md` | primary-despiegeleer | extension | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.95-145 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.650-653; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-130 | sufficient |
| `cb-relative-value-screens.md` | primary-calamos | extension | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-260 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.65-110; `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` pp.90-130 | sufficient |
| `cb-volatility-surface.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.450-550 | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` pp.130-180; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.260-300 | sufficient |

## Boundary deferrals

- **Koziol (Strategic-Investor Valuation), Philips (Market History), Thorp+Kassouf (Historical Arbitrage), Zubulake (Worldwide Overview)** — RESERVED for possible future 08 specialty cards. Currently appear only in `Supporting sources:` of existing cards.
- **CFA Vol.5 derivatives readings (R45-R46)** — CROSS-LINK to subcorpus 07 (`deriv-*.md`) for the CFA-aligned derivatives core. 08 currently does not author standalone CFA-anchored cards because the convertible specialty cards subsume the CFA L1 surface.
- **Lando Pt.II+ (advanced reduced-form dynamics)** — DEFER.
- **Glasserman Ch.8+ (American options, advanced MC)** — DEFER.
- **Hull §35-37 (energy/weather/insurance/real options/case studies)** — OUT OF L1 SCOPE.
