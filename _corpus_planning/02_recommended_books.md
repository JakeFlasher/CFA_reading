# Recommended Books and Topic Areas

This file enumerates the canonical 17 topic areas the hypergraph organizes cards by. The `topic_area` enum in `vault/schema/knowledge_card.schema.json` mirrors this list verbatim.

## Topic Areas

| # | Code | Display Name |
|---|------|--------------|
| 01 | `quantitative_methods` | Quantitative Methods |
| 02 | `economics` | Economics |
| 03 | `financial_reporting_analysis` | Financial Reporting and Analysis |
| 04 | `corporate_finance` | Corporate Finance |
| 05 | `equity` | Equity |
| 06 | `fixed_income_and_credit` | Fixed Income and Credit |
| 07 | `derivatives_and_volatility` | Derivatives and Volatility |
| 08 | `convertible_bonds` | Convertible Bonds |
| 09 | `portfolio_management_and_asset_pricing` | Portfolio Management and Asset Pricing |
| 10 | `behavioral_finance` | Behavioral Finance |
| 11 | `risk_management` | Risk Management |
| 12 | `alternative_investments` | Alternative Investments |
| 13 | `wealth_and_institutional` | Wealth and Institutional |
| 14 | `microstructure_and_trading` | Microstructure and Trading |
| 15 | `performance_and_attribution` | Performance and Attribution |
| 16 | `esg` | ESG |
| 17 | `cross_cutting` | Ethics & Professional Standards + Cross-cutting Synthesis (per v8 plan) |

## Notes

- v0.1 demo cards predominantly use `convertible_bonds` and `derivatives_and_volatility`; `fixed_income_and_credit` is used for credit-spread perspective cards from Lando.
- The `cross_cutting` slot is broadened per plan v8 DEC-1: it now hosts both (a) CFA L1 Ethics & Professional Standards readings (Vol.6 Readings 56-60, the active target of plan v8 subcorpus 17) and (b) synthesis cards whose insight genuinely spans two or more topical areas (e.g. credit-equity decomposition straddles equity, fixed income, and convertibles). For non-ethics topics, prefer placing cards under the most specific anchor; the cross-cutting slot is reserved for genuine multi-topic synthesis.
- A future expansion may split this enum further; any change requires bumping the `schema_version` on every card.
- **CB-focus pivot, 2026-05-18:** The repo-root folder `20_Chinese_Convertible_Bonds_Research/` is an **acquisition / research folder under the active `08 convertible_bonds` specialty**, NOT a new canonical `topic_area` enum value. Cards remain tagged `convertible_bonds` (topic code `08`); the `20_*` folder holds Chinese-CB acquisition queue artifacts (sell-side annual research, exchange-rule PDFs, CNINFO term-sheet prospectuses, CSI Convertible Bond Index methodology, Chinese rating-agency reports, HKEX listing rules, Chinese 可转债定价 dissertations). No schema_version bump required because no new topic_area was introduced. See `_corpus_planning/add_on_book_list_2026-05-18.md` and `.humanize/codex-cb-relevance-review/` for the full rationale.
- **Deferred topic areas (2026-05-18 CB-focus pivot):** 8 newly-created topic folders (04, 12, 13, 14, 15, 16, 18, 19) were moved into `deferred_books/`. 3 pre-existing folders (02, 10, 11) carry in-place defer markers scoped to `_candidate_anchors.md` expansion only — their existing cited PDFs / matrix rows / closed-vertical cards are NOT affected. The canonical 17-topic enum is **unchanged**; deferral is an acquisition-queue management decision, not a schema change.
