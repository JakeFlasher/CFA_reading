# v18 Phase-0 Delta List (TRANSIENT — deleted at GT-AC-7 closure)

Per `plans/cfa-quick-read-kb-plan-v18-chinese-cb-sota-distillation.md` AC-1.
Pattern mirrors v13b transient delta artifact.

## Stage-A audit verdicts (task1 evidence, 2026-05-21)

19 PDFs in `20_Chinese_Convertible_Bonds_Research/` audited via `tools/audit_pdf_quality.py`:

| Path | Verdict | cpp | Pages | SHA256 |
|------|---------|----:|------:|--------|
| `academic_papers/SJTU_Antai/zhang-feng-cb-investment-strategy-2014.pdf` | GOOD | 1152.9 | 16 | 1470b04d... |
| `court_judicial/spc-bond-disputes-symposium-2020.pdf` | GOOD | 1025.5 | 10 | 908248eb... |
| `exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` | OK | 553.6 | 149 | 38c473be... |
| `exchange_rules/CSDC/csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf` | OK | 484.3 | 116 | 7b29723f... |
| `exchange_rules/CSRC/csrc-disclosure-standard-no-60.pdf` | OK | 479.3 | 29 | f07427fb... |
| `exchange_rules/PBOC/pboc-asset-management-guiding-opinions-2018.pdf` | **GOOD (post-swap)** | 808.8 | 15 | 12268147... |
| `exchange_rules/SSE/sse-cb-rules-compilation.pdf` | OK | 588.7 | 502 | 8143ac45... |
| `exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf` | OK | 478.3 | 14 | f6ace779... |
| `exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` | OK | 501.5 | 12 | 5a8886f3... |
| `industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | GOOD | 2510.4 | 56 | baa4ea45... |
| `offshore_HKEX/hkex-mb-listing-rules-ch16-convertible-equity.pdf` | GOOD | 1167.0 | 1 | 9bbf231f... |
| `offshore_HKEX/hkex-mb-listing-rules-ch28-convertible-debt.pdf` | GOOD | 1044.5 | 2 | 5ccaa1dc... |
| `sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` | OK | 556.6 | 17 | 6768f067... |
| `sell_side_research/Lianhe/lianhe-2025-annual-bond-market-development-report.pdf` | GOOD | 856.7 | 14 | 3a7f1484... |
| `sell_side_research/Lianhe/lianhe-2025-h1-default-review-h2-outlook.pdf` | GOOD | 912.6 | 15 | 4a3c9f41... |
| `sell_side_research/Lianhe/lianhe-cb-credit-risk-analysis-and-resolution-research.pdf` | GOOD | 1027.9 | 18 | f2ee4858... |
| `sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` | GOOD | 998.2 | 21 | 05ecb97d... |
| `sell_side_research/NAFMII/nafmii-2025-china-bond-market-reform-development-report.pdf` | OK | 511.1 | 58 | b5b9fc5a... |
| `sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` | GOOD | 1298.1 | 9 | ef6ef916... |

**Verdict**: 19/19 quotable (10 GOOD, 9 OK after PBOC swap from SCAN-grade Panda 0.4 PDF to GOOD-grade hffunds.cn mirror). **Plan Evolution Log entry recorded below**.

## task3 preflight (2026-05-21)

- `grep -r "deferred_books/" .claude/knowledge/ volumes/` → only `.claude/knowledge/INDEX.md` matches (documents the Critical Rule 8 hard-block policy; not a citation).
- `grep -r "21_SOTA_Acquisitions_2026/" .claude/knowledge/ volumes/ _corpus_planning/05_source_matrix.md` → zero matches (folder deleted at merge).
- `.archive/` scan: no overlap with active 10 PDFs.
- DEFER-001 + DEFER-002 lint regression: built into `scripts/kb/lint_cards.py`; CLAUDE.md Critical Rule 8 + `scripts/kb/build_manifest.py` `_validate_rows` mirror.

## Plan Evolution Log

| Round | Change | Reason | Impact on AC |
|-------|--------|--------|--------------|
| 0 | Initial v18 delta-list authored | Required by AC-1 | none |
| 0 | PBOC PDF swapped: original `pbc.gov.cn` 4.5 MB SCAN-grade Panda-producer image-PDF → smaller `hffunds.cn` 224 KB GOOD-grade text-PDF (same document content, ISBN-equivalent banfa[2018]106号) | Stage-A audit found original at 0.0 cpp; CITE-004 would fire on dependent card | AC-2 closure preserved; SHA256 updated to `12268147...` |

## Section A — existing_card_actions

Inventory: 40 cb-* cards (per `_source_role_map.md` v17 sibling-merge post-state). Most rows are NO_CHANGE; only the rows with v18 amendments are listed below (per the v13a precedent — full 40-row listing is omitted to keep this artifact terse; the implicit default for unlisted cards is NO_CHANGE).

| card_basename | action | new_supporting_pdf | new_pp_range | target_subcorpus | justification |
|---------------|--------|--------------------|--------------:|------------------|---------------|
| `cb-china-distressed-workouts` | ADD_SUPPORTING | `lianhe-2025-h1-default-review-h2-outlook.pdf` + `lianhe-cb-credit-risk-analysis-and-resolution-research.pdf` | pp.1-15, pp.1-18 | 08 | 2024-2025 default cohort (搜特/蓝盾/鸿达/岭南/中装2 + 广汇转债) post-dates the on-disk Lianhe 2025 risk-reconstruction citation; H1 review + credit-risk analysis cover resolution mechanisms specifically. |
| `cb-china-default-cohort-attribution` | ADD_SUPPORTING | `lianhe-2025-h1-default-review-h2-outlook.pdf` + `nafmii-2025-china-bond-market-reform-development-report.pdf` | pp.1-15, pp.30-50 | 08 | Updates the 2027 maturity-cliff projection with empirical 2024-2025 data; reform report supplies macro-regulatory context for issuance + secondary-market dynamics. |
| `cb-china-hkex-offshore-cb-comparison` | ADD_SUPPORTING | `clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | pp.1-30 | 08 | Asia-Pacific comparative legal coverage (Japan 新株予約権付社債 + HK CB + Singapore CB) extends the existing HKEX-only comparison. |
| `cb-china-investor-clientele` | ADD_SUPPORTING | `china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` + `pboc-asset-management-guiding-opinions-2018.pdf` | pp.1-17, pp.1-15 | 08 | First explicit Chinese allocator-side CB-heavy fund re-rating (Galaxy 2025-10-29) + macro 资管新规 framework (PBOC 2018) document the demand-side investor pipeline (固收+ flows into CB). |
| `cb-china-csdc-settlement-mechanics` | CROSS_LINK_ADD | (new card cross-link only) | n/a | 08 | Cross-link `## See Also` entry pointing to new `cb-china-csdc-settlement-depth-2023-2025`. |
| `rm-chinese-cb-default-cohort-attribution` | ADD_SUPPORTING | `lianhe-2025-h1-default-review-h2-outlook.pdf` + `lianhe-2025-annual-bond-market-development-report.pdf` | pp.1-15, pp.1-14 | 11 | Cross-vertical amendment per AC-8; Lianhe rows extend the existing rm-* cross-vertical companion's cohort context. Per-11 FM006 admit-set NOT modified. |

## Section B — new_cards_proposed (4 new cards)

| basename | topic | primary_pdf | primary_pp_range | proposed_source_stance | target_subcorpus | justification |
|----------|-------|-------------|------------------:|------------------------|------------------|---------------|
| `cb-china-szse-2025-cb-self-regulation-update` | SZSE 2025 CB self-regulation regime change | `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` | pp.1-12 | `primary-szse-2025` | New SZSE Guideline 15 (2025 revision) post-dates SSE/SZSE 2022 compilation already on disk; covers repurchased-shares for conversion + interest-payment 3-5-trading-day pre-announcement + same-day request priority. Cross-links into existing `cb-china-call-redemption-rules`, `cb-china-downward-conversion`, `cb-china-strong-call-game-theory`. |
| `cb-china-csdc-settlement-depth-2023-2025` | CSDC settlement-depth covering both SH (2023) and SZ (2025) ops | `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` (Primary as SH guide) | pp.1-30 | `primary-csdc` (dual-stance; accepts either SH or SZ PDF as Primary, mirroring v13a `primary-sse-szse` precedent) | Extends `cb-china-csdc-settlement-mechanics` with directional CB transfer + same-day request priority + restricted-vs-unrestricted CB share-nature classification. Supporting: the SZ guide as the second multi-PDF stance member. |
| `cb-china-asset-management-regulation-and-fund-suitability` | Chinese CB demand-side: allocator regulation + suitability framework | `20_Chinese_Convertible_Bonds_Research/sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` | pp.1-17 | `primary-china-galaxy` | First explicit allocator-side CB-heavy fund re-rating (R-tier reclassification of CB-heavy bond funds) is a 2025 event with no prior coverage. Supporting: PBOC 2018 资管新规 (macro framework). |
| `cb-china-vs-asian-equity-linked-comparative` | Cross-Asian comparative law: Japan 新株予約権付社債 / HK CB / Singapore CB | `20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | pp.1-56 | `primary-clifford-chance-ap` | Cleanest free-PDF pan-Asian equity-linked comparative legal text; explicitly distinguishes Japanese 新株予約権付社債 from CB terminology. Supporting: DeSpiegeleer 2014 (Hybrid Securities) for international classification framework + Zubulake 1991 (worldwide overview). |

## Section C — discovered_in_rlcr

Empty as of Round 0. Reserved for any post-Round-0 RLCR-discovered source nominations.

## New per-08 FM006 stances (4)

Per-08 FM006 admit-set extended from 14 to 18 stances (inventory-exact, stance-minimal):

| New stance | Authorizing PDF(s) | Card consumers | Authorizing matrix row(s) |
|------------|---------------------|----------------|---------------------------|
| `primary-csdc` | `csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` OR `csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf` (dual-stance, mirrors `primary-sse-szse`) | `cb-china-csdc-settlement-depth-2023-2025` | 2 new rows in `_corpus_planning/05_source_matrix.md` |
| `primary-szse-2025` | `szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` | `cb-china-szse-2025-cb-self-regulation-update` | 1 new row |
| `primary-china-galaxy` | `china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` | `cb-china-asset-management-regulation-and-fund-suitability` | 1 new row |
| `primary-clifford-chance-ap` | `clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | `cb-china-vs-asian-equity-linked-comparative` | 1 new row |

## Source-matrix activations (10 new rows planned)

To be added to `_corpus_planning/05_source_matrix.md` in M1 Phase B (task5):

| path | role | quotable | subcorpora | sha256 (prefix) |
|------|------|----------|------------|-----------------|
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/PBOC/pboc-asset-management-guiding-opinions-2018.pdf` | supporting | yes | 08 | 12268147... |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` | primary | yes | 08 | 38c473be... |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf` | primary | yes | 08 | 7b29723f... |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` | primary | yes | 08 | 5a8886f3... |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-2025-annual-bond-market-development-report.pdf` | supporting | yes | 08, 11 | 3a7f1484... |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-2025-h1-default-review-h2-outlook.pdf` | supporting | yes | 08, 11 | 4a3c9f41... |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-credit-risk-analysis-and-resolution-research.pdf` | supporting | yes | 08 | f2ee4858... |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII/nafmii-2025-china-bond-market-reform-development-report.pdf` | supporting | yes | 08 | b5b9fc5a... |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` | primary | yes | 08 | 6768f067... |
| `20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | primary | yes | 08 | baa4ea45... |

## Round 0 status

- M0 Phase A (audit): COMPLETE (19 PDFs audited, 1 SCAN→GOOD swap recorded).
- M0 Phase B (RLCR Discovery): SKIPPED (optional; no new candidates beyond plan inventory).
- M0 Phase C (preflight): COMPLETE (zero `deferred_books/` or `21_SOTA_*` references in cards/volumes).
- M1 Phase A (delta-list): IN PROGRESS — this file is authored.
- M1 Phase B (matrix rows): PLANNED — 10 rows staged above; task5 will add them to matrix file.
- M1 Phase C (check_source_matrix): PENDING Round 1.

## Closure

This file will be **deleted at AC-14 closure** per the v13b closure-cleanup precedent.
