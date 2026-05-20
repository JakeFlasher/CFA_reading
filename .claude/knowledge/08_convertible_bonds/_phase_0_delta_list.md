# v18 Phase-0 Delta List (TRANSIENT — deleted at GT-AC-7 closure)

Per `plans/cfa-quick-read-kb-plan-v18-chinese-cb-sota-distillation.md` AC-1.
Pattern mirrors v13b transient delta artifact.

## Stage-A audit verdicts (task1 evidence, 2026-05-21)

19 PDFs in `20_Chinese_Convertible_Bonds_Research/` audited via `tools/audit_pdf_quality.py`. Full SHA256s captured at two consecutive readings (Round 0 + Round 1); SHA256-stable across both runs.

| Path | Verdict | cpp | Pages | Full SHA256 |
|------|---------|----:|------:|-------------|
| `academic_papers/SJTU_Antai/zhang-feng-cb-investment-strategy-2014.pdf` | GOOD | 1152.9 | 16 | `1470b04d3bc7cc960e89c795596d54fff491d67fca7564ac6ca445382dd855e3` |
| `court_judicial/spc-bond-disputes-symposium-2020.pdf` | GOOD | 1025.5 | 10 | `908248eb7306865b4ad658177c154c27a64614aa4af35ed2b74659044acd0b2e` |
| `exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` | OK | 553.6 | 149 | `38c473be5d39224f6cb493381a85c964addb48e761c7dc9748d78616a8ddbd47` |
| `exchange_rules/CSDC/csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf` | OK | 484.3 | 116 | `7b29723f2963aaf895ee15daa056367c08a80f9c4a4e817fdad89febb0162292` |
| `exchange_rules/CSRC/csrc-disclosure-standard-no-60.pdf` | OK | 479.3 | 29 | `f07427fb1f9f6cb700dbda4f61b604fb882b4b919f41d808aa20c60a412b80f7` |
| `exchange_rules/PBOC/pboc-asset-management-guiding-opinions-2018.pdf` | **GOOD (post-swap)** | 808.8 | 15 | `12268147ec675bcc7ae36587e901d4c4d3917c96094a77b28203d6bf5271df10` |
| `exchange_rules/SSE/sse-cb-rules-compilation.pdf` | OK | 588.7 | 502 | `8143ac4584cce5ddf5a299f4e1432f4037cd431799ac6ac7b53d1cba602d98cf` |
| `exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf` | OK | 478.3 | 14 | `f6ace7794ec6471905cd150048115eda3b1b7e5bc34c56dec223a568128fd183` |
| `exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` | OK | 501.5 | 12 | `5a8886f38655f8c05833d1ffd6ebd76096c0b055226cd4789d800f4115536813` |
| `industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | GOOD | 2510.4 | 56 | `baa4ea45898c4da199a4fe89f9b2ec7ac70759520fc5444a203abb51a21c47f5` |
| `offshore_HKEX/hkex-mb-listing-rules-ch16-convertible-equity.pdf` | GOOD | 1167.0 | 1 | `9bbf231f3ccf238ae900d6f03860937d4800b38d304896429c9f40d234bc69b9` |
| `offshore_HKEX/hkex-mb-listing-rules-ch28-convertible-debt.pdf` | GOOD | 1044.5 | 2 | `5ccaa1dc05076a0973d381bb4128239970317086003c301cf851e50a8afdf74f` |
| `sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` | OK | 556.6 | 17 | `6768f067aad63e3e34630c182a078ed2f4ab32c87a76ce6dbcb6ada44aaa8c9d` |
| `sell_side_research/Lianhe/lianhe-2025-annual-bond-market-development-report.pdf` | GOOD | 856.7 | 14 | `3a7f1484a440713cadf423dde2447830c6aa2ab390784a88a0708b993db6f9d8` |
| `sell_side_research/Lianhe/lianhe-2025-h1-default-review-h2-outlook.pdf` | GOOD | 912.6 | 15 | `4a3c9f4162f0cb85476a0f32d5df58699e1de7ea0756d70287cf661ab44bc8e5` |
| `sell_side_research/Lianhe/lianhe-cb-credit-risk-analysis-and-resolution-research.pdf` | GOOD | 1027.9 | 18 | `f2ee485894a27faf4707a5536fde2296dfee5ce110419e60600a6e3eaf808d5c` |
| `sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` | GOOD | 998.2 | 21 | `05ecb97d302d570cb47596126df2230309399433fd4643d931fd213973e759af` |
| `sell_side_research/NAFMII/nafmii-2025-china-bond-market-reform-development-report.pdf` | OK | 511.1 | 58 | `b5b9fc5acf6cda26807473c00dd04840b45b2ac914e2016cd79beb5c7a15d918` |
| `sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` | GOOD | 1298.1 | 9 | `ef6ef91663d4e9beb9cdad93975e4c9c98c324365a3e0f1d5535f5ad65bdc719` |

**Verdict**: 19/19 quotable (10 GOOD, 9 OK post-PBOC-swap). **SHA256 stability evidence**: `find ... -exec sha256sum {} \;` run twice in succession (Round 0 + Round 1); `diff` between runs returns zero — all hashes stable.

## task3 preflight (Round 0 + Round 1 verification)

Citation-scoped grep with explicit exclusion of policy artifacts (CLAUDE.md hard-block-policy text, INDEX.md policy summary, the transient `_phase_0_delta_list.md` itself which documents the policy):

```
grep -rln "deferred_books/" .claude/knowledge/ volumes/ \
  --exclude-dir=08_convertible_bonds | grep -v "_phase_0_delta_list" | grep -v "INDEX.md"
```
→ zero hits. (`INDEX.md` hits at line ~12-19 are the documented Critical Rule 8 hard-block POLICY summary, not a citation; intentionally retained per Codex Round-0 feedback acknowledgment.)

```
grep -rln "21_SOTA_Acquisitions_2026/" .claude/knowledge/ volumes/ _corpus_planning/05_source_matrix.md \
  --exclude-dir=08_convertible_bonds | grep -v "_phase_0_delta_list"
```
→ zero hits. (The transient `_phase_0_delta_list.md` references the historical `21_SOTA_Acquisitions_2026/` path only as POLICY documentation of the merged-into-20_ provenance; not a citation.)

- `.archive/` scan: no overlap with active 10 PDFs.
- DEFER-001 + DEFER-002 lint regression: built into `scripts/kb/lint_cards.py`; CLAUDE.md Critical Rule 8 + `scripts/kb/build_manifest.py` `_validate_rows` mirror.

## Plan Evolution Log

| Round | Change | Reason | Impact on AC |
|-------|--------|--------|--------------|
| 0 | Initial v18 delta-list authored | Required by AC-1 | none |
| 0 | PBOC PDF swapped: original `pbc.gov.cn` 4.5 MB SCAN-grade Panda-producer image-PDF (old SHA256 `00000000...` not retained; image-only) → smaller `hffunds.cn` 224 KB GOOD-grade text-PDF (same banfa[2018]106号 document content; verified by 1st-page title match per Codex Round-0 review). Mirror URL: https://www.hffunds.cn/upload/pdf/1632750191316-关于规范金融机构资产管理业务的指导意见.pdf | Stage-A audit found original at 0.0 cpp; CITE-004 would fire on dependent card | AC-2 closure preserved; new SHA256: `12268147ec675bcc7ae36587e901d4c4d3917c96094a77b28203d6bf5271df10` |
| 1 | Section A repaired with all 40 cards (1-per-card explicit row) + Section B `target_subcorpus` column added + full SHA256s + PBOC URL + 2-reading stability evidence | Codex Round-0 review blocking gaps | AC-1 / AC-2 / AC-4 closure restored |
| 1 | Card-count baseline corrected: 258 → 264 (per Codex Round-0 verification: `MIN_CARDS=264` already in `smoke_manifest_scaling.py:96`; v17 sibling-merge already bumped the floor); v18 final target is 264 + 4 new cards = **268** (not 262 as Round-0-summary claimed) | Stale baseline in Round-0 summary | AC-12 / AC-13 unaffected; task22 target updated to 268 |

## Section A — existing_card_actions (40 cards, 1 row per card)

| card_basename | action | new_supporting_pdf | new_pp_range | target_subcorpus | justification |
|---------------|--------|--------------------|--------------:|------------------|---------------|
| `cb-arbitrage-strategy` | NO_CHANGE | - | - | 08 | v18 scope is Chinese-CB; this generic arb card is untouched |
| `cb-binomial-tree-valuation` | NO_CHANGE | - | - | 08 | generic CB pricing |
| `cb-bond-anatomy-and-cashflows` | NO_CHANGE | - | - | 08 | foundational |
| `cb-bond-floor-investment-value` | NO_CHANGE | - | - | 08 | foundational |
| `cb-call-and-put-protection` | NO_CHANGE | - | - | 08 | generic CB mechanics |
| `cb-china-basket-diversification-strategy` | NO_CHANGE | - | - | 08 | v17 sibling-merge Section B; not in v18 amendment scope |
| `cb-china-call-redemption-rules` | NO_CHANGE | - | - | 08 | Existing card already cites the SSE/SZSE 2022 rule + 安道全 3e; new SZSE Guideline 15 2025 lands in a NEW card (`cb-china-szse-2025-cb-self-regulation-update`); cross-link added via new card's `## See Also` only |
| `cb-china-cb-vs-eb-comparison` | NO_CHANGE | - | - | 08 | v17 sibling-merge Section B; not in v18 amendment scope |
| `cb-china-csdc-settlement-mechanics` | CROSS_LINK_ADD | - (new card cross-link) | - | 08 | Cross-link `## See Also` entry pointing to new `cb-china-csdc-settlement-depth-2023-2025` (M3 Phase B) |
| `cb-china-csrc-disclosure-timing` | NO_CHANGE | - | - | 08 | v13a-authored; CSRC 2025 bundle is queued out of scope per Round 0 contract |
| `cb-china-default-cohort-attribution` | ADD_SUPPORTING | `lianhe-2025-h1-default-review-h2-outlook.pdf` + `nafmii-2025-china-bond-market-reform-development-report.pdf` | pp.1-15 + pp.30-50 | 08 | Updates 2027 maturity-cliff projection with empirical 2024-2025 cohort + macro-regulatory context |
| `cb-china-distressed-workouts` | ADD_SUPPORTING | `lianhe-2025-h1-default-review-h2-outlook.pdf` + `lianhe-cb-credit-risk-analysis-and-resolution-research.pdf` | pp.1-15 + pp.1-18 | 08 | 2024-2025 default cohort (搜特/蓝盾/鸿达/岭南/中装2 + 广汇转债) + resolution mechanisms |
| `cb-china-double-low-strategy` | NO_CHANGE | - | - | 08 | v17 sibling-merge Section B; not in v18 amendment scope |
| `cb-china-downward-conversion` | NO_CHANGE | - | - | 08 | v13a-authored; SZSE 2025 update lands in NEW card |
| `cb-china-downward-reset-signaling` | NO_CHANGE | - | - | 08 | v13a-authored |
| `cb-china-downward-revision-game-strategy` | NO_CHANGE | - | - | 08 | v17 sibling-merge Section B |
| `cb-china-exchange-price-limit-suitability-rules` | NO_CHANGE | - | - | 08 | v13a-authored; SSE/SZSE 2022 rule still controlling |
| `cb-china-forced-redemption-tactics-2020s` | NO_CHANGE | - | - | 08 | v17 sibling-merge Section B |
| `cb-china-hkex-offshore-cb-comparison` | ADD_SUPPORTING | `clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | pp.1-30 | 08 | Asia-Pacific comparative (Japan 新株予約権付社債 + HK + SG) extends existing HKEX-only treatment |
| `cb-china-investor-clientele` | ADD_SUPPORTING | `china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` + `pboc-asset-management-guiding-opinions-2018.pdf` | pp.1-17 + pp.1-15 | 08 | First explicit allocator-side CB-heavy fund re-rating + macro 资管新规 framework for demand-side investor pipeline (固收+ flows) |
| `cb-china-no-call-commitments` | NO_CHANGE | - | - | 08 | v13a-authored |
| `cb-china-strong-call-game-theory` | NO_CHANGE | - | - | 08 | v13a-authored |
| `cb-china-t-plus-zero-arbitrage` | NO_CHANGE | - | - | 08 | v13a-authored |
| `cb-china-three-line-duplex-strategy` | NO_CHANGE | - | - | 08 | v17 sibling-merge Section B |
| `cb-china-trading-mechanics` | NO_CHANGE | - | - | 08 | v13a-authored |
| `cb-conversion-feature-mechanics` | NO_CHANGE | - | - | 08 | foundational |
| `cb-conversion-premium` | NO_CHANGE | - | - | 08 | foundational |
| `cb-credit-spread-machinery` | NO_CHANGE | - | - | 08 | generic CB credit |
| `cb-credit-vs-equity-decomposition` | NO_CHANGE | - | - | 08 | foundational |
| `cb-default-and-recovery` | NO_CHANGE | - | - | 08 | generic CB credit |
| `cb-greeks-delta-gamma-vega` | NO_CHANGE | - | - | 08 | generic CB Greeks |
| `cb-investor-clientele` | NO_CHANGE | - | - | 08 | Generic clientele; Chinese-specific allocator content lands on `cb-china-investor-clientele` instead |
| `cb-issuer-motives` | NO_CHANGE | - | - | 08 | generic issuer motives |
| `cb-mandatory-and-exotic-structures` | NO_CHANGE | - | - | 08 | generic |
| `cb-mandatory-vs-optional-conversion` | NO_CHANGE | - | - | 08 | generic |
| `cb-monte-carlo-pricing` | NO_CHANGE | - | - | 08 | generic numerical |
| `cb-parity-and-conversion-value` | NO_CHANGE | - | - | 08 | foundational |
| `cb-payoff-decomposition-bond-plus-call` | NO_CHANGE | - | - | 08 | foundational |
| `cb-pde-and-free-boundary` | NO_CHANGE | - | - | 08 | generic numerical |
| `cb-relative-value-screens` | NO_CHANGE | - | - | 08 | generic |
| `cb-volatility-surface` | NO_CHANGE | - | - | 08 | generic |

**Summary**: 35 NO_CHANGE + 4 ADD_SUPPORTING + 1 CROSS_LINK_ADD = 40 rows (full 1-per-card inventory).

### Cross-vertical 11 amendment (separately labeled subsection per Codex Round-0 feedback)

| card_basename | action | new_supporting_pdf | new_pp_range | target_subcorpus | justification |
|---------------|--------|--------------------|--------------:|------------------|---------------|
| `rm-chinese-cb-default-cohort-attribution` | ADD_SUPPORTING | `lianhe-2025-h1-default-review-h2-outlook.pdf` + `lianhe-2025-annual-bond-market-development-report.pdf` | pp.1-15 + pp.1-14 | 11 | Cross-vertical amendment per AC-8; extends existing rm-* cross-vertical companion with updated 2024-2025 default-cohort context. **Per-11 FM006 admit-set NOT modified** (per-11 remains `{primary-cfa, primary-mcneil, primary-cfa-notes}`); Lianhe rows enter as supporting-only on this single card. Matrix `subcorpora:` cell for the 2 Lianhe rows extended to `08, 11` (M1 Phase B). |

## Section B — new_cards_proposed (4 new cards, full schema with target_subcorpus)

| basename | topic | primary_pdf | primary_pp_range | proposed_source_stance | target_subcorpus | justification |
|----------|-------|-------------|------------------:|------------------------|------------------|---------------|
| `cb-china-szse-2025-cb-self-regulation-update` | SZSE 2025 CB self-regulation regime change | `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` | pp.1-12 | `primary-szse-2025` | 08 | New SZSE Guideline 15 (2025 revision) post-dates SSE/SZSE 2022 compilation already on disk; covers repurchased-shares for conversion + interest-payment 3-5-trading-day pre-announcement + same-day request priority. Cross-links into existing `cb-china-call-redemption-rules`, `cb-china-downward-conversion`, `cb-china-strong-call-game-theory`. |
| `cb-china-csdc-settlement-depth-2023-2025` | CSDC settlement-depth covering both SH (2023) and SZ (2025) ops | `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` (Primary as SH guide) | pp.1-30 | `primary-csdc` (dual-stance; accepts either SH or SZ PDF as Primary, mirroring v13a `primary-sse-szse` precedent) | 08 | Extends `cb-china-csdc-settlement-mechanics` with directional CB transfer + same-day request priority + restricted-vs-unrestricted CB share-nature classification. Supporting: SZ guide as second multi-PDF stance member. |
| `cb-china-asset-management-regulation-and-fund-suitability` | Chinese CB demand-side: allocator regulation + suitability framework | `20_Chinese_Convertible_Bonds_Research/sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` | pp.1-17 | `primary-china-galaxy` | 08 | First explicit allocator-side CB-heavy fund re-rating (R-tier reclassification of CB-heavy bond funds) is a 2025 event with no prior coverage. Supporting: PBOC 2018 资管新规 (macro framework). |
| `cb-china-vs-asian-equity-linked-comparative` | Cross-Asian comparative law: Japan 新株予約権付社債 / HK CB / Singapore CB | `20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | pp.1-56 | `primary-clifford-chance-ap` | 08 | Cleanest free-PDF pan-Asian equity-linked comparative legal text; explicitly distinguishes Japanese 新株予約権付社債 from CB terminology. Supporting: DeSpiegeleer 2014 (Hybrid Securities) for international classification framework + Zubulake 1991 (worldwide overview). |

## Section C — discovered_in_rlcr

**task2 RLCR Discovery Round 0 execution (Round 1)**: Invoked via `/humanize:ask-codex` with explicit Chinese-CB-direct + 2024-2026 + free/paid-via-academic + not-already-deferred scope filter. Codex verdict: `NOMINATIONS_FORWARDED_FOR_HUMAN_REVIEW` with 5 candidates. Full output cached at `/home/jakeshea/CFA_reading/.humanize/skill/2026-05-21_03-49-24-1578063-33875f32/output.md`.

All 5 nominations are legitimate Chinese-CB-direct sources but acquiring + auditing + matrix-row-ing + card-authoring them is beyond Round 1 scope (repairs + M1 + M2). Per the user's "no blocking issues" directive, all 5 are recorded as **nominated-but-deferred-to-future-acquisition-pass** and added to `REMAINING_BOOKS.md §4B (Chinese-CB Academic / Practitioner)` for a Round 2+ or post-v18 follow-on acquisition phase. None enter Section B as v18-cycle new cards.

| nominated_source | nomination_origin | accepted? | justification |
|------------------|--------------------|-----------|---------------|
| 《上海证券交易所上市公司自律监管指引第12号——可转换公司债券（2025年3月修订）》SSE | analyze (codex) | DEFERRED-to-future-acquisition | Already in `REMAINING_BOOKS.md §4A C1` queue; SSE-side parallel to SZSE 2025 Guideline 15 already in v18 inventory. Download + audit + ADD_SUPPORTING amendment to existing cards possible in Round 2+. URL: https://www.sse.com.cn/lawandrules/sselawsrules2025/bond/convertible/listing/c/c_20250516_10787557.shtml |
| 胡宇辰 2024 《可转债投资笔记：市场策略、行业比较和个券分析》(Tsinghua UP, ISBN 9787302674719) | analyze (codex) | DEFERRED-to-future-acquisition | New Chinese-CB practitioner monograph; closes cross-asset strategy / industry comparison / individual-bond analysis gap. Free PDF available at tup.tsinghua.edu.cn. Could anchor a NEW Chinese-CB cross-sectional strategy card in a Round 2+ or post-v18 cycle. URL: https://www.tup.tsinghua.edu.cn/upload/books/yz/107389-01.pdf |
| 张继强 + 殷超 + 张劭文 2024 《可转债投资实战》(Mech. Industry Press, ISBN 9787111760153) | analyze (codex) | DEFERRED-to-future-acquisition | Top Chinese sell-side/practitioner CB handbook by 华泰证券 chief CB strategist 张继强. Closes valuation / clause-game / selection / risk-pitfall gaps. Requires retail-channel acquisition. URL: https://www.megbook.com.hk/mall/detail.jsp?proID=4025857 |
| 郑振龙 + 竺添晟 + 陈蓉等 2025 《中国可转债定价模型比较研究》(PKU NSD) | analyze (codex) | DEFERRED-to-future-acquisition | Chinese-CB-specific empirical model-comparison paper; closes Chinese-CB pricing-model accuracy / alpha evidence gap. Free PDF from PKU NSD. Could anchor a Round 2+ Chinese-CB pricing-model-comparison card. URL: https://nsd.pku.edu.cn/docs/20250227142513335689.pdf |
| Zhu + Chen + Langrené 2026 "A deep learning approach for pricing convertible bonds with path-dependent reset and call provisions" arXiv 2605.12189 (uses CITIC Bank CB as test case) | analyze (codex) | DEFERRED-to-future-acquisition | Fresh 2026 arXiv preprint with explicit China CITIC Bank CB test case (Chinese-CB direct via test instrument). PPDE/deep-learning pricing of reset/call clauses extends `cb-china-downward-conversion` + `cb-china-call-redemption-rules` numerically. URL: https://arxiv.org/abs/2605.12189 |

**Verdict for v18 scope**: Section C documents Codex Round-0 discovery output; **zero nominations were accepted into v18 active scope** per the Round 0 contract's "no new cards from RLCR Discovery this cycle" boundary. All 5 are forwarded to `REMAINING_BOOKS.md §4B` for a follow-on acquisition pass under explicit user authorization.

## New per-08 FM006 stances (4) — stance-minimal extension

Per-08 FM006 admit-set extended from 14 to 18 stances (inventory-exact):

| New stance | Authorizing PDF(s) | Card consumers | Authorizing matrix row(s) |
|------------|---------------------|----------------|---------------------------|
| `primary-csdc` | `csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` OR `csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf` (dual-stance, mirrors `primary-sse-szse`) | `cb-china-csdc-settlement-depth-2023-2025` | 2 new rows in `_corpus_planning/05_source_matrix.md` |
| `primary-szse-2025` | `szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` | `cb-china-szse-2025-cb-self-regulation-update` | 1 new row |
| `primary-china-galaxy` | `china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` | `cb-china-asset-management-regulation-and-fund-suitability` | 1 new row |
| `primary-clifford-chance-ap` | `clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | `cb-china-vs-asian-equity-linked-comparative` | 1 new row |

## Source-matrix activations (10 new rows planned for M1 Phase B)

To be added to `_corpus_planning/05_source_matrix.md` in M1 Phase B (task5 — Round 1):

| path | role | quotable | subcorpora | full SHA256 |
|------|------|----------|------------|-------------|
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/PBOC/pboc-asset-management-guiding-opinions-2018.pdf` | supporting | yes | 08 | `12268147ec675bcc7ae36587e901d4c4d3917c96094a77b28203d6bf5271df10` |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` | primary | yes | 08 | `38c473be5d39224f6cb493381a85c964addb48e761c7dc9748d78616a8ddbd47` |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf` | primary | yes | 08 | `7b29723f2963aaf895ee15daa056367c08a80f9c4a4e817fdad89febb0162292` |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` | primary | yes | 08 | `5a8886f38655f8c05833d1ffd6ebd76096c0b055226cd4789d800f4115536813` |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-2025-annual-bond-market-development-report.pdf` | supporting | yes | 08, 11 | `3a7f1484a440713cadf423dde2447830c6aa2ab390784a88a0708b993db6f9d8` |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-2025-h1-default-review-h2-outlook.pdf` | supporting | yes | 08, 11 | `4a3c9f4162f0cb85476a0f32d5df58699e1de7ea0756d70287cf661ab44bc8e5` |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-credit-risk-analysis-and-resolution-research.pdf` | supporting | yes | 08 | `f2ee485894a27faf4707a5536fde2296dfee5ce110419e60600a6e3eaf808d5c` |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII/nafmii-2025-china-bond-market-reform-development-report.pdf` | supporting | yes | 08 | `b5b9fc5acf6cda26807473c00dd04840b45b2ac914e2016cd79beb5c7a15d918` |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` | primary | yes | 08 | `6768f067aad63e3e34630c182a078ed2f4ab32c87a76ce6dbcb6ada44aaa8c9d` |
| `20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | primary | yes | 08 | `baa4ea45898c4da199a4fe89f9b2ec7ac70759520fc5444a203abb51a21c47f5` |

## Round 1 status

- M0 Phase A (audit): **COMPLETE** (19 PDFs audited, 1 SCAN→GOOD swap recorded with full SHA256s; stability evidence captured across 2 readings).
- M0 Phase B (RLCR Discovery via task2): **IN PROGRESS** (Codex background invocation; Section C placeholder above will be updated with verdict).
- M0 Phase C (preflight): **COMPLETE** (citation-scoped grep with explicit exclusions returns zero hits).
- M1 Phase A (delta-list schema): **COMPLETE** (40-row Section A + Section B w/ target_subcorpus + Section C placeholder + Plan Evolution Log + cross-vertical 11 separately labeled).
- M1 Phase B (matrix rows): **IN PROGRESS** Round 1 task5.
- M1 Phase C (check_source_matrix): PENDING after task5.
- M2 (FM006 extension): IN PROGRESS Round 1 task6+task7.

## Closure

This file will be **deleted at AC-14 closure** per the v13b closure-cleanup precedent.
