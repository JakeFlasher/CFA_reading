# Subcorpus 06 — Source-Role Map

This file maps every authored 06 card to its primary anchor source, its
supporting anchors, and explicit page or chapter spans, plus the per-card
`CFA Relevance` and `Source Stance` declarations enforced by the per-06
FM006 branch in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`.
The map is reverse-engineered from the 22 already-closed `fi-*.md` cards'
frontmatter. Each `Primary anchor` cell uses the exact repo-relative path
recorded in `_corpus_planning/05_source_matrix.md`. CFA-core anchors carry
a `Vol.5/pp.<N-M>` page span per the combined-PDF citation convention;
extension anchors carry a `pp.<N-M>` span.

## Source-stance vocabulary

The six allowed values for `Source Stance:` on subcorpus 06 cards are:

- `primary-cfa` — card's `Primary raw source:` is
  `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` with a
  `Vol.5/pp.<N-M>` span (the Fixed Income readings R41-R46). Admissible
  on both CFA-core and extension 06 cards.
- `primary-hull` — `Primary raw source:` substring-matches
  `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf`.
- `primary-lando` — `Primary raw source:` substring-matches
  `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf`.
- `primary-brigo` — `Primary raw source:` substring-matches
  `06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf`.
- `primary-crepey` — `Primary raw source:` substring-matches
  `06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf`.
- `supporting-only` — `Primary raw source:` is one of the five admissible
  06 primaries above; the per-06 `supporting-only` semantic does NOT
  require the CFA L1 combined PDF specifically (this differs from
  subcorpus 09's `supporting-only`). Currently unused by any 06 card.

The legacy `{theoretical, practitioner, mixed}` vocabulary previously used
by 06 cards has been migrated to the new vocabulary; the per-06 FM006
branch rejects every value outside the six above, including cross-
subcorpus stance values.

## CFA L1 Vol.5 reading scope (Fixed Income readings)

| Reading | Title | Vol.5 publisher page span (approx.) |
|---|---|---|
| R41 | Fixed-Income Securities: Defining Elements | pp.5-48 |
| R42 | Fixed-Income Markets: Issuance, Trading, and Funding | pp.49-100 |
| R43 | Introduction to Fixed-Income Valuation | pp.110-180 |
| R44 | Introduction to Asset-Backed Securities | pp.181-240 |
| R45 | Understanding Fixed-Income Risk and Return | pp.250-310 |
| R46 | Fundamentals of Credit Analysis | pp.330-380 |

## Hull / Lando / Brigo-Mercurio / Crepey chapter indices

- Hull (cited by 06 cards): §4-5 (Interest Rates, Forwards), §6-7 (Futures, Swaps), §28 (HJM-extension context), §31 (Interest-Rate Models for Pricing).
- Lando: Ch.2 (Hazard-Rate Models), Ch.3 (Defaultable Term Structure).
- Brigo+Mercurio: Ch.1-3 (Yield-Curve Bootstrap), Ch.4-5 (Short-Rate Models / HJM).
- Crepey+Bielecki+Brigo: Pt.I Ch.2 (CDS Basics), Ch.3-5 (Counterparty Exposure, CVA/DVA/FVA), Pt.II (Collateralization, CSA, Funding).

## Per-card source-role map (23 rows post-v13a-Round-10)

| Card | Stance | CFA Relevance | Primary anchor + span | Supporting anchors + spans | Coverage verdict |
|------|--------|----------------|------------------------|------------------------------|-------------------|
| `fi-bond-anatomy-and-cashflows.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.5-30 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.78-92 | sufficient |
| `fi-callable-and-putable-bonds.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.290-310 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-260 | sufficient |
| `fi-cash-bond-liquidity.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.50-100 | `06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf` pp.150-200 | sufficient |
| `fi-cds-basics.md` | primary-crepey | extension | `06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf` pp.20-60 | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.130-170 | sufficient |
| `fi-collateralization-and-csa.md` | primary-crepey | extension | `06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf` pp.200-300 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.165-180 | sufficient |
| `fi-counterparty-risk-cva.md` | primary-crepey | extension | `06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf` pp.60-150 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.555-575 | sufficient |
| `fi-credit-risk-fundamentals.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.330-370 | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.5-30 | sufficient |
| `fi-credit-spread-machinery.md` | primary-lando | extension | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.20-60 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.350-380 | sufficient |
| `fi-default-models-and-recovery.md` | primary-lando | extension | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-130 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.350-380 | sufficient |
| `fi-duration-and-convexity.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.250-300 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.92-105 | sufficient |
| `fi-floaters-and-reset-mechanics.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.130-150 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.140-160 | sufficient |
| `fi-hjm-forward-rate-framework.md` | primary-brigo | extension | `06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf` pp.155-190 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.720-740 | sufficient |
| `fi-key-rate-and-partial-duration.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.275-310 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.92-110 | sufficient |
| `fi-oas-and-effective-duration.md` | primary-cfa | extension | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.290-310 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.241-260 | sufficient |
| `fi-prepayment-risk-intuition.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.190-220 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.183-200 | sufficient |
| `fi-relative-value-screens.md` | primary-cfa | extension | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.350-380 | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.150-180 | sufficient |
| `fi-securitization-fundamentals.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.181-220 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.183-200 | sufficient |
| `fi-short-rate-models.md` | primary-brigo | extension | `06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf` pp.55-130 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.690-720 | sufficient |
| `fi-spot-par-forward-curves.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.130-160 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.84-110; `06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf` pp.10-35 | sufficient |
| `fi-term-structure-theories.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.95-110 | `06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf` pp.10-190; `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.150-180 | sufficient |
| `fi-yield-and-price-mechanics.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.110-150 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.84-95 | sufficient |
| `fi-yield-curve-construction.md` | primary-brigo | extension | `06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf` pp.1-30 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.84-110 | sufficient |
| `fi-chinese-cb-recovery.md` | primary-lando | extension | `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.130-200 | `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` pp.1-15; `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` pp.1-9; `20_Chinese_Convertible_Bonds_Research/court_judicial/spc-bond-disputes-symposium-2020.pdf` pp.1-10; `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` pp.60-130; `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` pp.130-170 | sufficient |

Stance distribution: 13 `primary-cfa` + 1 `primary-hull` + 3 `primary-lando` + 3 `primary-brigo` + 3 `primary-crepey` + 0 `supporting-only` = 23 cards (v13a Round 10 added `fi-chinese-cb-recovery.md` as the third `primary-lando` card; Chinese-CB practitioner sources cited as Supporting only per Crepey-precedent).

## Boundary deferrals

The 06 vertical anchors primarily on CFA Vol.5 (13 cards) and the four
extension PDFs (Hull, Lando, Brigo+Mercurio, Crepey+Bielecki+Brigo). The
following adjacent topics are deferred to other subcorpora or out of
CFA L1 scope:

- **Hull §30 (advanced interest-rate models beyond HJM)** — DEFER. CFA L1 short-rate / HJM intuition is covered via Brigo Ch.4-5 anchors at L1-aligned depth; deeper calibration / multi-factor models are out of L1 scope.
- **Hull §32-37 (credit derivatives, energy/weather/insurance, real options)** — DEFER. Credit derivatives cross-link to existing 06 CDS / CVA / FVA cards; energy/weather/insurance derivatives are out of CFA L1 scope; real options route to future-04 Corporate Finance (Damodaran Ch.28-29 territory).
- **Brigo+Mercurio Ch.6+ (multi-factor short-rate models, market models, calibration depth)** — DEFER to a future specialty plan.
- **Crepey+Bielecki+Brigo Pt.III+ (advanced CVA / KVA / non-default-close-out depth)** — DEFER to a future specialty plan.
- **Lando Pt.II+ (advanced reduced-form credit dynamics, copula models)** — DEFER to a future specialty plan.
