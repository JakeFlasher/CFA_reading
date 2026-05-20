# Subcorpus 08 — Finalized Stance Vocabulary

This document is the authoritative artifact for the subcorpus 08
(Convertible Bonds) admissible `Source Stance:` vocabulary. It exists
as a standalone file in `_corpus_planning/` because the parent
implementation plan must remain unmodified during the iterative review
loop; this file is the committed record of the inventory-derived
finalized stance set that the per-08 FM006 validator branches enforce.

## Methodology

The admissible set is derived by inventorying every `cb-*.md` card's
`Primary raw source:` frontmatter field across the 24 closed cards in
`.claude/knowledge/08_convertible_bonds/`. The set is **inventory-exact**:
every admitted primary-anchor stance is currently used by at least one
card; no forward-compatibility stances are admitted. Two source-matrix
constraints further narrow the set:

1. A stance whose corresponding source-matrix row is
   `primary_or_supporting: supporting` cannot serve as a primary
   anchor — `CITE-009` rejects such citations. The Philips 1997,
   Thorp+Kassouf 1967, and Zubulake source-matrix rows in
   `_corpus_planning/05_source_matrix.md` are all `supporting`, so
   no `primary-philips`, `primary-thorpkassouf`, or `primary-zubulake`
   stance is admissible.
2. A stance whose corresponding source-matrix row is `primary` but
   which is NOT cited as primary by any closed-vertical card is
   removed from the set per the inventory-exact rule. This includes
   `primary-koziol` (Koziol matrix row is `primary` but no `cb-*.md`
   card declares it as Primary raw source) and `primary-cfa` (the
   CFA L1 combined PDF is matrix-authorized for 08 but no current
   `cb-*.md` card anchors directly on Vol.5 derivatives readings).

## 24-card inventory

| Card | Primary anchor (full path) | Mapped stance |
|------|----------------------------|---------------|
| `cb-arbitrage-strategy.md` | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` | `primary-calamos` |
| `cb-binomial-tree-valuation.md` | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` | `primary-hull` |
| `cb-bond-anatomy-and-cashflows.md` | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` | `primary-despiegeleer` |
| `cb-bond-floor-investment-value.md` | `DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` | `primary-despiegeleer` |
| `cb-call-and-put-protection.md` | `DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` | `primary-despiegeleer` |
| `cb-china-call-redemption-rules.md` | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` | `primary-anduquan` |
| `cb-china-downward-conversion.md` | 安道全 可转债投资魔法书 | `primary-anduquan` |
| `cb-china-trading-mechanics.md` | 安道全 可转债投资魔法书 | `primary-anduquan` |
| `cb-conversion-feature-mechanics.md` | DeSpiegeleer 2014 | `primary-despiegeleer` |
| `cb-conversion-premium.md` | Calamos 2003 | `primary-calamos` |
| `cb-credit-spread-machinery.md` | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` | `primary-lando` |
| `cb-credit-vs-equity-decomposition.md` | Calamos 2003 | `primary-calamos` |
| `cb-default-and-recovery.md` | Lando | `primary-lando` |
| `cb-greeks-delta-gamma-vega.md` | DeSpiegeleer 2014 | `primary-despiegeleer` |
| `cb-investor-clientele.md` | Calamos 2003 | `primary-calamos` |
| `cb-issuer-motives.md` | Calamos 2003 | `primary-calamos` |
| `cb-mandatory-and-exotic-structures.md` | DeSpiegeleer 2014 | `primary-despiegeleer` |
| `cb-mandatory-vs-optional-conversion.md` | DeSpiegeleer 2014 | `primary-despiegeleer` |
| `cb-monte-carlo-pricing.md` | `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` | `primary-glasserman` |
| `cb-parity-and-conversion-value.md` | DeSpiegeleer 2014 | `primary-despiegeleer` |
| `cb-payoff-decomposition-bond-plus-call.md` | Hull | `primary-hull` |
| `cb-pde-and-free-boundary.md` | DeSpiegeleer 2014 | `primary-despiegeleer` |
| `cb-relative-value-screens.md` | Calamos 2003 | `primary-calamos` |
| `cb-volatility-surface.md` | Hull | `primary-hull` |

Closed-baseline distribution (pre-v13a, 24 cards): 6 `primary-calamos` + 9 `primary-despiegeleer` + 3 `primary-anduquan` + 3 `primary-hull` + 2 `primary-lando` + 1 `primary-glasserman` = 24. Post-v13a distribution (34 cards = baseline 24 + 10 new v13a-authored cards: `cb-china-csrc-disclosure-timing` Round 2, `cb-china-distressed-workouts` Round 4, `cb-china-default-cohort-attribution` Round 5, `cb-china-no-call-commitments` Round 6, `cb-china-downward-reset-signaling` Round 8, `cb-china-strong-call-game-theory` Round 9, `cb-china-exchange-price-limit-suitability-rules` Round 12, `cb-china-csdc-settlement-mechanics` Round 12, `cb-china-t-plus-zero-arbitrage` Round 13, `cb-china-hkex-offshore-cb-comparison` Round 15; see `_source_role_map.md` for the current per-card breakdown which records the Round-3 demotion of `cb-china-trading-mechanics` from `primary-anduquan` to `primary-anduquan-3ed` and the Round-6 + Round-8 + Round-9 admissions of `cb-china-no-call-commitments`, `cb-china-downward-reset-signaling`, and `cb-china-strong-call-game-theory` to `primary-anduquan-3ed`, plus the Round-12 admission of the 2 Batch-5 cards to the new `primary-sse-szse` stance).

## Finalized admissible 08 stance set

The subcorpus 08 FM006 branch admits exactly the following fifteen
values (fourteen primary anchors + `supporting-only`). Seven new primary
stances were added across v13a Rounds 2-15 per the inventory-exact rule
(stance admitted only when a card cites it as primary):
`primary-csrc` (Round 2, anchoring `cb-china-csrc-disclosure-timing`
on CSRC Standard No. 60), `primary-anduquan-3ed` (Round 3, anchoring
the UPGRADE_PRIMARY rewrite of `cb-china-trading-mechanics` on 安道全
2023 3ed under the post-2022 SSE/SZSE CB rule regime),
`primary-lianhe-research` (Round 4, anchoring `cb-china-distressed-
workouts` on the Lianhe 2025 distressed-CB workout taxonomy),
`primary-nafmii-dajia` (Round 5, anchoring `cb-china-default-cohort-
attribution` on the NAFMII Dajia 2024 life-cycle credit-risk taxonomy),
`primary-sse-szse` (Round 12, anchoring `cb-china-exchange-price-
limit-suitability-rules` and `cb-china-csdc-settlement-mechanics` on
the SSE compilation PDF + SZSE 2022 final rule PDF — the only
multi-PDF stance, accepting EITHER PDF as Primary), `primary-
sjtu-antai` (Round 13, anchoring `cb-china-t-plus-zero-arbitrage`
on the SJTU Antai Zhang+Feng 2014 working paper on Chinese CB
T/T+1 conversion-arbitrage strategy regimes), and `primary-hkex`
(Round 15, anchoring `cb-china-hkex-offshore-cb-comparison` on
HKEX Main Board Listing Rules Ch.16 Convertible Equity Securities
+ Ch.28 Convertible Debt Securities — the second multi-PDF stance,
accepting EITHER PDF as Primary). One further primary stance was
added in v17 sibling-merge Section B: `primary-tao-tao-hai`
(v17, anchoring the four 攻守-anchored China-CB strategy cards
imported from the sibling repo — `cb-china-basket-diversification-
strategy` (摊大饼), `cb-china-cb-vs-eb-comparison`,
`cb-china-double-low-strategy` (双低), and
`cb-china-downward-revision-game-strategy` (下修博弈) — on the 攻守
PDF by 饕饕海 + 优美 + 定风波).

| Stance | Required `Primary raw source:` substring |
|--------|-------------------------------------------|
| `primary-calamos` | `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` |
| `primary-despiegeleer` | `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` |
| `primary-anduquan` | `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` |
| `primary-anduquan-3ed` (v13a Round 3) | `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` |
| `primary-hull` | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` |
| `primary-lando` | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` |
| `primary-glasserman` | `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` |
| `primary-csrc` (v13a Round 2) | `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSRC/csrc-disclosure-standard-no-60.pdf` |
| `primary-lianhe-research` (v13a Round 4) | `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` |
| `primary-nafmii-dajia` (v13a Round 5) | `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` |
| `primary-sse-szse` (v13a Round 12) | `20_Chinese_Convertible_Bonds_Research/exchange_rules/SSE/sse-cb-rules-compilation.pdf` OR `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf` (combined SSE-SZSE exchange-rule anchor; either PDF satisfies the per-08 FM006 path check) |
| `primary-sjtu-antai` (v13a Round 13) | `20_Chinese_Convertible_Bonds_Research/academic_papers/SJTU_Antai/zhang-feng-cb-investment-strategy-2014.pdf` |
| `primary-hkex` (v13a Round 15) | `20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch16-convertible-equity.pdf` OR `20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch28-convertible-debt.pdf` (HKEX Main Board Listing Rules Convertible Securities anchor; either PDF satisfies the per-08 FM006 path check) |
| `primary-tao-tao-hai` (v17) | `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf` (饕饕海 + 优美 + 定风波 Snowball-KOL 攻守 PDF retail-CB strategy anchor; v17 sibling-merge admission) |
| `primary-csdc` (v18) | `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` OR `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf` (CSDC settlement business guides — SH 2023 + SZ 2025; v18 dual-stance per primary-sse-szse precedent; either PDF satisfies the per-08 FM006 path check) |
| `primary-szse-2025` (v18) | `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` (SZSE 自律监管指引第15号 2025年修订; v18 SZSE 2025 self-regulation update anchor) |
| `primary-china-galaxy` (v18) | `20_Chinese_Convertible_Bonds_Research/sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` (中国银河证券 公募基金产品适当性风险等级 2025-10-29 版; v18 first allocator-side CB-heavy fund re-rating anchor) |
| `primary-clifford-chance-ap` (v18) | `20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` (Clifford Chance Guide to Equity-Linked Products in Asia Pacific 2e Feb 2025; v18 cross-Asian comparative anchor) |
| `supporting-only` | Any of the 18 admissible primaries above |

## `supporting-only` semantics for subcorpus 08

A card declaring `Source Stance: supporting-only` on subcorpus 08
satisfies the 08 FM006 branch if and only if its `Primary raw source:`
substring-matches one of the eighteen admissible 08 primary-anchor
paths listed above (six original anchors from the closed 24-card
baseline plus seven v13a Round 2-15 additions: `primary-csrc`
(Round 2), `primary-anduquan-3ed` (Round 3), `primary-lianhe-research`
(Round 4), `primary-nafmii-dajia` (Round 5), `primary-sse-szse`
(Round 12), `primary-sjtu-antai` (Round 13), `primary-hkex`
(Round 15); plus one v17 sibling-merge addition: `primary-tao-tao-hai`;
plus four v18 SOTA-distillation additions: `primary-csdc` (dual-stance,
SH 2023 + SZ 2025 per primary-sse-szse precedent), `primary-szse-2025`,
`primary-china-galaxy`, `primary-clifford-chance-ap`).
This differs from subcorpus 09's `supporting-only`
semantic, which requires the CFA L1 combined PDF specifically. The
divergence is intentional: 08 has fourteen legitimate primary anchors
(none of which is the CFA combined PDF), so the "primary is the anchor
of last resort" framing maps to the per-subcorpus admissible set
rather than to one canonical CFA anchor.

## Rejected stances on subcorpus 08

The per-08 FM006 branch rejects, with explicit error messages, every
stance value outside the fifteen admitted above (fourteen primary
anchors + `supporting-only`). Notably rejected:

- `primary-cfa` — admissible globally for verticals 03 / 09 / 17, not 08
  (no current `cb-*.md` card anchors on Vol.5 derivatives readings).
- `primary-cochrane` / `primary-pedersen` — admissible only on 09
  extension cards (DEC-16 / DEC-17 of the v3 plan).
- `primary-damodaran` — admissible only on 05 cards.
- `primary-penman` — admissible only on 03 cards.
- `primary-cfa-notes` — admissible globally for 01 / 03 / 05 / 17.
- `primary-brigo` / `primary-crepey` — admissible only on 06 cards.
- Legacy `theoretical` / `practitioner` / `mixed` — removed from
  `ALLOWED_SOURCE_STANCE` entirely.
- `primary-philips` / `primary-thorpkassouf` / `primary-zubulake` —
  removed from `ALLOWED_SOURCE_STANCE` entirely (Philips / Thorp+
  Kassouf / Zubulake source-matrix rows are `primary_or_supporting:
  supporting`, so admitting these stances as primary would trigger
  CITE-009).
- `primary-koziol` — removed from `ALLOWED_SOURCE_STANCE` entirely
  (no current `cb-*.md` card cites Koziol as primary; the inventory-
  exact rule forbids unused primary stances).

## Future-research disposition for the un-admitted but quotable anchors

Koziol, Philips, Thorp+Kassouf, and Zubulake remain matrix-registered
and quotable. They appear in card `Supporting sources:` frontmatter
fields where applicable. If a future plan opens a new convertible-
specialty card that legitimately anchors PRIMARILY on Koziol's
strategic-investor framing, that plan re-admits `primary-koziol` to
`ALLOWED_SOURCE_STANCE` and the per-08 admissible set. The supporting-
anchor matrix rows for Philips / Thorp+Kassouf / Zubulake cannot be
re-admitted as primary stances unless their matrix rows are first
upgraded to `primary_or_supporting: primary` per the source-matrix
policy.

## Status

This document is the durable committed record of the finalized 08
stance vocabulary. The corresponding plan file is treated as immutable
during active development sessions, so the vocabulary finalization
lives here as a standalone artifact rather than inside the plan body.
