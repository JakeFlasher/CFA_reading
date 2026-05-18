# deferred_books/ — Indefinitely Deferred Per CB-Focus Pivot 2026-05-18

This directory holds the 8 candidate-only topic folders that were INDEFINITELY DEFERRED after the user's 2026-05-18 pivot from a full 17-topic CFA Level 1 series to a CB-focused corpus (convertible bonds + convertible securities, with emphasis on Chinese CB markets).

## Contents

| Folder | Original location | Defer reason |
|--------|-------------------|--------------|
| `04_Corporate_Finance/` | repo root | Broad MBA corporate-finance; CB issuer motives covered by existing 08 |
| `12_Alternative_Investments/` | repo root | CAIA / Metrick / Geltner / Lhabitant / Geman — no dedicated CB-arb content |
| `13_Wealth_and_Institutional/` | repo root | Maginn MIP / Campbell+Viceira / Evensky / Litterman / Swensen — no CB allocation |
| `14_Microstructure_and_Trading/` | repo root | Generic Western microstructure; Chinese CB execution lives in `20_Chinese_Convertible_Bonds_Research/` |
| `15_Performance_and_Attribution/` | repo root | Bacon / Fischer+Wermers / Christopherson — no CB-portfolio attribution |
| `16_ESG/` | repo root | Schoenmaker+Schramade / Matos — Chinese green CB too thin to justify |
| `18_Climate_Finance/` | repo root | Nordhaus / Pindyck / Stern — too general for CB corpus |
| `19_Digital_Assets_and_DeFi/` | repo root | Narayanan / Antonopoulos / Schär — no tokenized CB |

Each folder contains:
- The original `_candidate_anchors.md` (book list)
- A `CLAUDE.md` defer marker explaining the indefinite-defer rationale and the conditions for re-activation

## Folders NOT moved here (kept in place at repo root)

These 3 folders contain on-disk PDFs that are actively cited by closed-vertical cards. Moving them would break source-matrix citations in `_corpus_planning/05_source_matrix.md` and the FTS5 manifest. Instead, each has an in-place `CLAUDE.md` marker scoped ONLY to `_candidate_anchors.md` future expansion:

- `02_Economics/` (5 cited PDFs feeding the closed 02 vertical's 29 cards)
- `10_Behavioral_Finance/` (2 cited PDFs feeding the v12 plan)
- `11_Risk_Management/` (McNeil PDF feeding the closed 11 vertical's 23 cards)

## Folders KEPT active at repo root (CB-relevant add-on candidates)

These 5 `_candidate_anchors.md` files remain at repo root and stay active under the CB-focus pivot:

| Folder | Justification |
|--------|---------------|
| `01_Quantitative_Methods/` | LOW priority — Hastie ESL for factor modeling and signal validation on CB-arb strategies |
| `03_Financial_Reporting_Analysis/` | CAPPED — Kieso IFRS Ch.16-17 ONLY for issuer-side CB accounting (IAS 32 compound-instrument split / IFRS 9 effective-interest / conversion-extinguishment mechanics) |
| `06_Fixed_Income_and_Credit/` | Tuckman 3e bond floor / OAS / credit-spread machinery (CB-core) |
| `07_Derivatives_and_Volatility/` | Gatheral vol surface + Shreve II martingale rigor (CB-core for embedded option valuation) |
| `09_Portfolio_Management_and_Asset_Pricing/` | LOW/MED — Grinold+Kahn for CB-arb sizing / IR / breadth (post-15-deferral, matrix `subcorpora: 09` only) |

## New CB-specialty folder at repo root

`20_Chinese_Convertible_Bonds_Research/` — NEW top-level folder for the Chinese CB research pack (sell-side annual CB reports, CSRC / SSE / SZSE rules, CSDC settlement docs, HKEX listing rules, 安道全 3e 2023 update check, academic dissertations on 可转债定价).

The existing `Convertible_Bonds/targeted_books_Chinese/` (containing 安道全 2e 2014 PDF + 安道全 3e PDF + 攻守 EPUB + 攻守 PDF) is NOT moved or renamed — existing 08 cards' citations depend on those paths.

## Re-activation

To lift a deferral:

1. Move the relevant folder back from `deferred_books/<NN_topic>/` to `<NN_topic>/` at repo root.
2. Remove the in-folder `CLAUDE.md` defer marker.
3. Update `_corpus_planning/add_on_book_list_2026-05-18.md` (or its successor) to reflect re-activation.
4. Open the relevant authoring plan in `plans/`.

## Records

- `.humanize/codex-cb-relevance-review/round-1-codex-output.md` — Codex Round 1 (AGREE_WITH_CHANGES; tightened to 5 KEEP, 11 DEFER)
- `.humanize/codex-cb-relevance-review/round-2-codex-output.md` — Codex Round 2 (AGREE_WITH_CHANGES; locked operational plan)
- `_corpus_planning/add_on_book_list_2026-05-18.md` — master roll-up (to be updated to reflect this deferral)
