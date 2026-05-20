# Draft v18 — Distill 2026-05-21 Chinese-CB SOTA Acquisitions into Knowledge Cards

## Original Idea

The 2026-05-21 SOTA acquisition + Chinese-CB-filter passes added **10 net-new
Chinese-CB-direct PDFs** (after dedup) into
`/home/jakeshea/CFA_reading/20_Chinese_Convertible_Bonds_Research/`. The
folder now holds **19 PDFs total** (the original 9 v13a sources plus 10
2026-05-21 acquisitions). The new acquisitions cover Chinese regulatory
mechanics (PBOC, CSDC, SZSE 2025), Lianhe 2025 risk reports, NAFMII 2025
reform report, China Galaxy Securities suitability framework, and Clifford
Chance 2e Asia-Pacific equity-linked products guide.

Plan v18 distills these 10 net-new PDFs into knowledge cards under
`.claude/knowledge/08_convertible_bonds/` (and cross-vertical companions in
06 / 11 where genuinely warranted), respecting:

- **CLAUDE.md Critical Rule 8 hard-block (2026-05-21)**: no card may cite any
  PDF under `deferred_books/`. Enforced by `scripts/kb/lint_cards.py`
  DEFER-001/002 and mirrored in `scripts/kb/build_manifest.py`
  `_validate_rows`.
- **Chinese-CB scope filter (2026-05-21)**: new cards must serve Chinese-CB
  market or investment use cases. Generic CB pricing or non-Chinese
  regulatory content is out of scope.
- **DEC-2 EPUB-blacklist** (no .epub citations).
- **Critical Rule 1** (no worked numerics).
- **Critical Rule 2** (PDF + page-span on every fact).
- **Critical Rule 3** (ASCII diagrams only).

## Net-new Chinese-CB sources to distill (10 PDFs, all in `20_Chinese_Convertible_Bonds_Research/`)

| # | Path under 20_ | Topic | Tier |
|---|----------------|-------|------|
| 1 | `exchange_rules/PBOC/pboc-asset-management-guiding-opinions-2018.pdf` | 2018 资管新规 — Chinese asset-management regulation that defines CB demand-side (固收+ flows) | S |
| 2 | `exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` | CSDC Shanghai 2023 settlement business guide — T+0 directional CB transfer mechanics | S |
| 3 | `exchange_rules/CSDC/csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf` | CSDC Shenzhen 2025-03 issuer business guide — directional-CB mechanics + same-day request priority | S |
| 4 | `exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` | SZSE 自律监管指引第15号 (CB) 2025年修订 — current Shenzhen CB-issuer self-regulation rules | S |
| 5 | `sell_side_research/Lianhe/lianhe-2025-annual-bond-market-development-report.pdf` | Lianhe 2025 annual Chinese bond market development; CB sub-segment statistics | A |
| 6 | `sell_side_research/Lianhe/lianhe-2025-h1-default-review-h2-outlook.pdf` | Lianhe 2025 H1 China bond default review + H2 outlook; documents 2024-2025 CB default cohort (搜特 / 蓝盾 / 鸿达 / 岭南 / 中装2 + 广汇转债 case) | S |
| 7 | `sell_side_research/Lianhe/lianhe-cb-credit-risk-analysis-and-resolution-research.pdf` | Lianhe Chinese-CB-specific credit risk analysis + resolution mechanisms | S |
| 8 | `sell_side_research/NAFMII/nafmii-2025-china-bond-market-reform-development-report.pdf` | NAFMII 中国债券市场改革发展报告 (2025); CB issuance + secondary-market mechanics chapter | A |
| 9 | `sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` | 中国银河证券 2025-10-29 公募基金产品适当性风险等级; first explicit allocator-side CB-heavy fund re-rating | S |
| 10 | `industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | Clifford Chance Asia-Pacific Equity-Linked Products 2e Feb 2025; cross-Asian comparative incl. Chinese-issuer equity-linked market | A |

## Card-authoring target slate (estimated 5-8 new cb-china-* + 1-2 cross-vertical)

Topic gaps these PDFs close:

1. **PBOC 资管新规 + Chinese CB demand-side allocator regulation** → 1 new card `cb-china-asset-management-regulation-and-fund-suitability` anchoring on PBOC 资管新规 + Galaxy Securities suitability (Tier-S; explains the 固收+ → CB demand pipeline + 2025 suitability re-rating)
2. **CSDC settlement mechanics depth** → 1 new card `cb-china-csdc-settlement-depth-2023-2025` anchoring on CSDC Shanghai (2023) + Shenzhen (2025) guides (Tier-S; extends existing `cb-china-csdc-settlement-mechanics` with directional CB transfer + same-day request priority)
3. **SZSE 2025 self-regulation update** → AMEND existing `cb-china-call-redemption-rules` + `cb-china-downward-conversion` + `cb-china-strong-call-game-theory` cards to cite the 2025 SZSE Guideline 15 instead of (or in addition to) the 2022 SSE rule compilation (ADD_SUPPORTING per v13a Phase-0 delta-list pattern)
4. **Lianhe 2024-2025 default cohort + workout resolution** → AMEND existing `cb-china-distressed-workouts` + `cb-china-default-cohort-attribution` cards to cite Lianhe 2025 H1 review + Lianhe CB credit risk analysis report (ADD_SUPPORTING)
5. **NAFMII 2025 China Bond Market Reform** → 1 new card `cb-china-2025-bond-market-reform-context` anchoring on NAFMII 2025 reform report (Tier-A; macro-regulatory context for CB market structure evolution)
6. **Clifford Chance Asia-Pacific comparative** → 1 new card `cb-china-vs-asian-equity-linked-comparative` anchoring on Clifford Chance 2e + DeSpiegeleer for Japan 新株予約権付社債 / HK CB / Singapore CB comparison (Tier-A; complements existing `cb-china-hkex-offshore-cb-comparison`)
7. **Cross-vertical companion in subcorpus 11 (Risk Management)**: amend `rm-chinese-cb-default-cohort-attribution` to cite Lianhe 2025 H1 review + 2025 annual report (ADD_SUPPORTING)

Total estimated: **4 new cb-china-* cards + 4 existing-card amendments + 1 cross-vertical amendment** (consistent with the v13a 10-new-card precedent).

## Phase 0 delta-list

Re-instantiate `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` (transient, deleted at closure) with Section A (40 existing card rows; ADD_SUPPORTING actions only for the existing cards above) + Section B (4 new cards) + Section C (RLCR discoveries if any).

## Per-08 FM006 stance vocabulary additions

New primary stances likely needed (inventory-exact per v13a pattern):

- `primary-pboc` (PBOC 资管新规)
- `primary-csdc` (CSDC settlement guides)
- `primary-szse-2025` (SZSE Guideline 15 2025)
- `primary-lianhe-2025-cb` (extend existing primary-lianhe-research)
- `primary-nafmii-2025` (NAFMII reform report)
- `primary-china-galaxy` (Galaxy Securities suitability)
- `primary-clifford-chance-ap` (Asia-Pacific equity-linked guide)

Mirror in both `scripts/kb/lint_cards.py` per-08 FM006 branch + `scripts/kb/build_manifest.py` admit-set, with corresponding PDF constants. Pre-flight test fixtures.

## Source-matrix activation

Add 10 new rows to `_corpus_planning/05_source_matrix.md` with full schema:
- `path`, `format`, `edition`, `audit_rating`, `citation_method`, `quotable: yes`, `primary_or_supporting: primary`, `cfa_relevance_hint: extension`, `source_sha256`, `subcorpora: 08` (or `08, 11` for the cross-vertical Lianhe rows).
Run `tools/audit_pdf_quality.py` on each to confirm OK/GOOD rating before promoting to `quotable: yes`.

## Acceptance gates

- `python scripts/kb/lint_cards.py` exit 0 (and `--check-deps`, `--check-skills`, `--check-style-guide`, `--check-primitives`)
- `python scripts/kb/check_source_matrix.py` exit 0
- `python scripts/kb/build_manifest.py --retraction-check` exit 0
- `python scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md` exit 0
- `pytest scripts/kb/tests/ tools/tests/` all green
- HTML deterministic re-build SHA256-equal across two `--strict` runs
- Final GT-AC-7 cross-vertical Codex review verdict AGREE / AGREE_WITH_CHANGES_APPLIED
- New DEFER-001/002 lint diagnostics fire correctly on synthetic fixtures (positive + negative)

## Constraints

- All Chinese-CB-filter scope constraints from `project_chinese_cb_filter_2026-05-21.md` memory entry
- All deferred-folder hard-block from `feedback_deferred_books_hardblock.md` memory entry
- No EPUB citations (DEC-2)
- No worked numerics (Critical Rule 1)
- ASCII diagrams only (Critical Rule 3)
- PDF + page-span citation on every fact (Critical Rule 2)
- `deferred_books/` paths hard-blocked (Critical Rule 8)

## Out of scope

- Re-activation of any deferred PDF (would require explicit user approval)
- Authoring new generic-CB-pricing cards not serving Chinese-CB use cases
- Re-broadening the active-citation surface beyond Chinese-CB
- Touching the v17 sibling-merge cards (cb-china-three-line-duplex-strategy, etc.) beyond minimal cross-link updates
- Tier-B paid book acquisitions (defer to a later acquisition phase)

## Handoff

Once gen-plan produces the full plan file, invoke
`/humanize:start-rlcr-loop --track-plan-file --skip-quiz --privacy <plan-path>`
to start the iterative Codex-reviewed authoring loop. If gen-plan surfaces
DECs, resolve them via `/humanize:ask-codex` autonomously per the user's
"no blocking issues" instruction.
