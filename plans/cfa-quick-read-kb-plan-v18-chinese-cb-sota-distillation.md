# CFA Quick-Read KB Plan v18 — Distill 2026-05-21 Chinese-CB SOTA Acquisitions into Knowledge Cards

## Goal Description

Distill the **10 net-new Chinese-CB-direct PDFs** acquired by the 2026-05-21 SOTA pass (now merged into `20_Chinese_Convertible_Bonds_Research/`) into knowledge cards under `.claude/knowledge/08_convertible_bonds/`, plus 1 cross-vertical ADD_SUPPORTING amendment in `.claude/knowledge/11_risk_management/`. The deliverable extends the v13a Chinese-CB sub-vertical (10 cards, AGREE/COMPLETE) and the v17 sibling-merge Section B (6 cards) with current-state (2024-2025) coverage of Chinese CB regulatory mechanics (PBOC 资管新规, CSDC SH/SZ business guides, SZSE 2025 Guideline 15), Chinese-CB credit-risk research (Lianhe 2025 annual + H1 default review + CB credit-risk analysis), Chinese bond market reform context (NAFMII 2025), Chinese CB-fund allocator suitability (China Galaxy 2025), and Asia-Pacific equity-linked comparative law (Clifford Chance 2e Feb 2025). The plan honors every CLAUDE.md Critical Rule — particularly **Rule 8 (deferred-folder hard-block, 2026-05-21)** — and the **Chinese-CB scope filter** documented in the `project_chinese_cb_filter_2026-05-21` user memory.

A **stance-minimal** policy is adopted (Codex Phase-3 recommendation): only stances actually used as `Primary raw source` by accepted new cards are added to the per-08 FM006 admit-set; broader/adjacent sources stay supporting-only via ADD_SUPPORTING amendments to existing cards. The Phase-0 delta-list artifact (transient, deleted at GT-AC-7 closure) governs every card amendment and addition per the v13a precedent.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: Phase-0 delta-list governs all card work and is deleted at closure.
  - Positive Tests:
    - `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` exists during the loop as a transient artifact with three sections — Section A `existing_card_actions:` (one row per current 40 cards; columns `card_basename`, `action ∈ {NO_CHANGE, CROSS_LINK_ADD, ADD_SUPPORTING}`, `new_supporting_pdf`, `new_pp_range`, `target_subcorpus`, `justification`), Section B `new_cards_proposed:` (one row per new card; columns `basename`, `topic`, `primary_pdf`, `primary_pp_range`, `proposed_source_stance`, `target_subcorpus`, `justification`), Section C `discovered_in_rlcr:` (one row per RLCR-discovered source accepted post-Round-0).
    - Every existing-card amendment maps to a Section-A row with `action ≠ NO_CHANGE`.
    - Every new card maps to a Section-B or Section-C row.
    - At final GT-AC-7 closure the artifact is deleted (mirroring v13b).
  - Negative Tests:
    - Amending an existing card without a Section-A row is rejected at review.
    - Authoring a new card without a Section-B or Section-C row is rejected.
    - A Section-B row that proposes a `Primary raw source:` whose matrix row carries `quotable: no` blocks the corresponding card edit until the row is promoted via AC-2 + AC-3.

- AC-2: PDF audit gate for the 10 newly-merged Chinese-CB PDFs.
  - Positive Tests:
    - `tools/audit_pdf_quality.py` reports `OK` or `GOOD` on all 10 PDFs at the paths under `20_Chinese_Convertible_Bonds_Research/`.
    - Each PDF's SHA256 is recorded and stable across two consecutive runs of the audit tool.
    - Page-span citations chosen for each card are verified to lie within the PDF's page count via the existing CITE-007 path bound.
  - Negative Tests:
    - Promoting any new PDF's matrix row to `quotable: yes` before its Stage-A `OK`/`GOOD` verdict is recorded fires `CITE-004` on any dependent card.
    - A SHA256 drift on a re-audit rejects the row from `quotable: yes` until the drift is investigated and resolved.
    - Inline-citing any `.epub` path or any `deferred_books/*` path in any card body or matrix `Primary`/`Supporting` cell fires `EPUB-001/002/003` or `DEFER-001/002` lint errors.

- AC-3: Source-matrix activation for the 10 new Chinese-CB rows.
  - Positive Tests:
    - Each of the 10 PDFs has its own row in `_corpus_planning/05_source_matrix.md` with populated `path`, `format`, `edition`, `audit_rating`, `citation_method`, `quotable: yes`, `primary_or_supporting`, `cfa_relevance_hint: extension`, `source_sha256`, `subcorpora: 08` (or `08, 11` for Lianhe rows feeding the cross-vertical 11 amendment) BEFORE any card cites them.
    - `python scripts/kb/check_source_matrix.py` exits 0.
    - The matrix row for the China Galaxy Securities PDF carries `primary_or_supporting: primary` only if a new card uses it as `Primary raw source:`; otherwise `supporting`.
  - Negative Tests:
    - A new card with `Primary raw source:` pointing at a path absent from the matrix fires `CITE-002`.
    - A new card citing a source whose matrix row carries `quotable: no` fires `CITE-003`.
    - A cross-vertical 11 card citing a Lianhe row whose `subcorpora:` cell omits `11` fires `CITE-012`.

- AC-4: Stale-path guard. No citation references the historical `21_SOTA_Acquisitions_2026/` path or any `deferred_books/*` path.
  - Positive Tests:
    - `grep -r "21_SOTA_Acquisitions_2026/" .claude/knowledge/ volumes/ _corpus_planning/05_source_matrix.md` returns no hits (the standalone 21_ folder no longer exists post-merge).
    - `grep -r "deferred_books/" .claude/knowledge/ volumes/` returns no hits.
    - All citations to the 10 new PDFs use the canonical `20_Chinese_Convertible_Bonds_Research/<subfolder>/<file>.pdf` path.
  - Negative Tests:
    - Any card citing a `deferred_books/*` path fires `DEFER-001` (frontmatter) or `DEFER-002` (body).
    - Any matrix row referencing a `21_SOTA_Acquisitions_2026/` path or a `deferred_books/*` path is rejected by `_validate_rows` in `scripts/kb/build_manifest.py`.

- AC-5: Stance-minimal FM006 vocabulary extension (per-08 admit-set).
  - Positive Tests:
    - The per-08 FM006 admit-set is extended in `scripts/kb/lint_cards.py`, `scripts/kb/build_manifest.py`, and `scripts/kb/_lint_fm006_dispatch.py` (if present as a third surface) with exactly the stances actually used by accepted new cards: `primary-csdc` (dual: accepts either CSDC SH or CSDC SZ PDF as Primary), `primary-szse-2025` (SZSE Guideline 15 2025), `primary-china-galaxy` (Galaxy Securities 2025), and `primary-clifford-chance-ap` (Clifford Chance APAC 2e). Existing `primary-lianhe-research` is reused for any new Lianhe-anchored cards (no new Lianhe stance unless a new card requires it).
    - Each new stance is paired with the matching PDF constant in the same files (e.g., `CSDC_SH_PDF`, `CSDC_SZ_PDF`, `SZSE_GUIDELINE_15_2025_PDF`, etc.) under the existing FM006-COUPLING dispatch.
    - Per-08 FM006 stance-vocabulary document `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` is extended in lockstep.
    - Paired test fixtures in `scripts/kb/tests/test_fm006_per_vertical_stance.py` validate (a) admission of each new stance, (b) rejection on non-08 cards, (c) rejection on 08 cards whose `Primary raw source:` does not match the stance's PDF.
  - Negative Tests:
    - Adding any orphan stance (admitted but used by zero accepted cards) is rejected as a SCOPE-001 / inventory-exact violation.
    - A stance added to `lint_cards.py` but not `build_manifest.py` (or vice versa) fails the FM006 mirror cross-check.
    - PBOC 2018 and NAFMII 2025 reform reports do NOT receive primary stances (used only as supporting via ADD_SUPPORTING amendments to existing cards).

- AC-6: New cards authored (stance-minimal slate of 4).
  - Positive Tests:
    - `cb-china-asset-management-regulation-and-fund-suitability.md` exists with `Primary raw source: 20_Chinese_Convertible_Bonds_Research/sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf pp.<N-M>`, `Source Stance: primary-china-galaxy`, `Supporting sources:` includes PBOC 2018 (`20_Chinese_Convertible_Bonds_Research/exchange_rules/PBOC/pboc-asset-management-guiding-opinions-2018.pdf pp.<N-M>`) + at least one existing v13a Chinese-CB card as `Repo touchpoints:`.
    - `cb-china-csdc-settlement-depth-2023-2025.md` exists with `Primary raw source:` pointing to one of the two CSDC PDFs (either SH or SZ), `Source Stance: primary-csdc`, `Supporting sources:` includes the other CSDC PDF + existing `cb-china-csdc-settlement-mechanics.md` as touchpoint.
    - `cb-china-szse-2025-cb-self-regulation-update.md` exists with `Primary raw source: 20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf pp.<N-M>`, `Source Stance: primary-szse-2025`, cross-links to existing `cb-china-call-redemption-rules`, `cb-china-downward-conversion`, `cb-china-strong-call-game-theory`.
    - `cb-china-vs-asian-equity-linked-comparative.md` exists with `Primary raw source: 20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf pp.<N-M>`, `Source Stance: primary-clifford-chance-ap`, `Supporting sources:` includes DeSpiegeleer 2014 + existing `cb-china-hkex-offshore-cb-comparison`.
    - All 4 new cards pass `scripts/kb/lint_cards.py` clean (zero errors).
  - Negative Tests:
    - A new card with body `**Source:**` markers that don't match the frontmatter `Primary` / `Supporting` paths fires DENS-001.
    - A new card without `## Intuition`, `## Definition`, `## Mathematical Reasoning`, `## See Also`, `## Escalate to Raw When` sections fires SEC-001/002.
    - A new card without an ASCII diagram fires SEC-003.
    - A new card with worked numerical examples fires NUM-001/002.
    - Authoring a 5th new card on a topic not in the Section-B inventory is rejected as scope creep.

- AC-7: Existing-card ADD_SUPPORTING amendments (slate of 5).
  - Positive Tests:
    - `cb-china-distressed-workouts.md` Supporting sources extended with `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-2025-h1-default-review-h2-outlook.pdf pp.<N-M>` AND `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-credit-risk-analysis-and-resolution-research.pdf pp.<N-M>`; body extended with one `**Source:**` marker tied to the 2024-2025 default cohort (搜特 / 蓝盾 / 鸿达 / 岭南 / 中装2 + 广汇转债 case).
    - `cb-china-default-cohort-attribution.md` Supporting sources extended with Lianhe 2025 H1 review + NAFMII 2025 reform report; body extended with one `**Source:**` marker reflecting the updated cohort + the 2027 maturity-cliff empirical confirmation.
    - `cb-china-hkex-offshore-cb-comparison.md` Supporting sources extended with Clifford Chance APAC 2e Feb 2025 (under any of the new card's cross-references).
    - `cb-china-investor-clientele.md` Supporting sources extended with China Galaxy Securities 2025-10-29 suitability + PBOC 资管新规 2018.
    - `cb-china-csdc-settlement-mechanics.md` cross-links to new `cb-china-csdc-settlement-depth-2023-2025` via `## See Also`.
    - All 5 amended cards pass `scripts/kb/lint_cards.py` clean.
  - Negative Tests:
    - An amendment that promotes a Supporting source to Primary on an existing card is out of scope and rejected.
    - An amendment that removes an existing citation is rejected unless the citation is dead (target deleted from disk or matrix-deactivated).
    - An amendment without a corresponding Section-A delta-list row is rejected.

- AC-8: Cross-vertical 11 amendment (per-11 FM006 unchanged).
  - Positive Tests:
    - `.claude/knowledge/11_risk_management/rm-chinese-cb-default-cohort-attribution.md` Supporting sources extended with Lianhe 2025 H1 review + Lianhe 2025 annual report; body extended with one `**Source:**` marker for the 2024-2025 default cohort.
    - The per-11 FM006 admit-set is NOT modified (no new Chinese-CB primary stance imported into 11; primary remains `primary-mcneil`).
    - The matrix rows for Lianhe 2025 H1 + Lianhe 2025 annual carry `subcorpora: 08, 11` (mirroring v13a Crepey precedent of `06, 11`).
    - Per-11 `_source_role_map.md` updated to reflect the Lianhe 2025 H1 + annual rows as supporting-only on this one card.
  - Negative Tests:
    - Adding a new 11 card under v18 is out of scope and rejected.
    - Importing `primary-lianhe-research` into the per-11 admit-set is rejected (per-11 admits only `{primary-mcneil, primary-cfa, primary-cfa-notes}`).
    - A 11-card body citing a Lianhe path whose matrix `subcorpora:` cell omits `11` fires CITE-012.

- AC-9: Volume draft + per-08 chapter overviews updated in lockstep.
  - Positive Tests:
    - `volumes/cb-volume-draft.md` Chapter 6 (Chinese-Market Practice) extended with one new section per new card (4 new section heads), each carrying a `[Backing card](.../_chapter_overviews.md#chapter-6-overview)` link.
    - `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` extended with paragraphs covering each of the 4 new cards under Chapter 6.
    - `scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md` exits 0 (TRANS-001 backing-card transitivity satisfied).
    - The 6-chapter explicit map `CHAPTER_OVERVIEW_MAP_V1` in `_chapter_overviews.md` extended with the 4 new card basenames under Chapter 6.
  - Negative Tests:
    - A new card not listed in `_chapter_overviews.md` fires TRANS-002 / SCOPE-002.
    - A new section in `cb-volume-draft.md` without a `[Backing card]` link fires TRANS-001.

- AC-10: Per-08 framework files updated (source-role map, dependency order, style guide, stance vocab).
  - Positive Tests:
    - `_source_role_map.md` extended with 4 new card rows (full per-card schema: stance, CFA relevance, primary anchor + span, supporting anchors + spans, coverage verdict); stance vocabulary section extended with 4 new stances + per-stance card-usage counts.
    - `_dependency_order.md` extended with a Section "Seventh batch (v18 — Chinese-CB SOTA distillation)" listing the 4 new cards + their prerequisites (selected from existing 40-card inventory).
    - `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` extended with the 4 new stances + their authorizing matrix rows.
    - `scripts/kb/lint_cards.py --check-deps` exits 0.
    - `scripts/kb/lint_cards.py --check-style-guide` exits 0.
    - `scripts/kb/lint_cards.py --check-primitives` exits 0.
  - Negative Tests:
    - A new card declared on disk but missing from `_dependency_order.md` fires DEP-005.
    - A new card declared in `_dependency_order.md` but missing on disk fires DEP-004.
    - A SCOPE-001/002/003 role-map ↔ card-set symmetry violation fires.

- AC-11: SKILL router + INDEX promotion.
  - Positive Tests:
    - `.claude/skills/understanding-convertible-bonds/SKILL.md` extended with 4 new card entries under a "Seventh batch (v18)" section, listing each by relative path with one-line description.
    - `scripts/kb/lint_cards.py --check-skills` exits 0.
    - `.claude/knowledge/INDEX.md` Subcorpus 08 row card-count updated from 40 to 44; cumulative card count updated.
  - Negative Tests:
    - A new card not listed in any SKILL.md fires SKILL-001.
    - SKILL.md frontmatter malformed fires SKILL-002.

- AC-12: Manifest scaling smoke test + required-predicate coverage.
  - Positive Tests:
    - `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS` bumped from current `258` to `262` (258 + 4 new) and the test exits 0.
    - The cb_required FTS5 predicate set is extended to include at least 2 new Chinese-CB-2025-specific terms (e.g., `资管新规`/`asset management`, `SZSE Guideline 15`, `CSDC settlement`, `China Galaxy suitability`, `equity-linked Asia Pacific`), and each new predicate matches at least one card hit.
    - `python scripts/kb/build_manifest.py --retraction-check` exits 0 with the new 262 card count and zero retractions.
  - Negative Tests:
    - A new predicate that returns zero hits fires the negative-test enforcement in `smoke_manifest_scaling.py`.
    - A card whose SHA256 in the matrix differs from the file on disk triggers the AC-9.2 retraction policy and downgrades the card to `deliverable_ready: false`.

- AC-13: All defensive gates pass.
  - Positive Tests:
    - `python3 scripts/kb/lint_cards.py` → exit 0
    - `python3 scripts/kb/lint_cards.py --check-deps` → exit 0
    - `python3 scripts/kb/lint_cards.py --check-skills` → exit 0
    - `python3 scripts/kb/lint_cards.py --check-style-guide` → exit 0
    - `python3 scripts/kb/lint_cards.py --check-primitives` → exit 0
    - `python3 scripts/kb/check_source_matrix.py` → exit 0
    - `python3 scripts/kb/build_manifest.py --retraction-check` → exit 0 (262 cards)
    - `python3 scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md` → exit 0
    - `python3 scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md` → exit 0
    - `python3 scripts/kb/smoke_manifest_scaling.py` → exit 0
    - `pytest scripts/kb/tests/ tools/tests/` → all green
    - DEFER-001 / DEFER-002 regression fixtures (positive + negative) pass.
  - Negative Tests:
    - Any gate failing blocks closure.
    - A new pytest fixture for the new stance vocabulary that fails admission or rejection blocks closure.

- AC-14: Final cross-vertical Codex review (GT-AC-7 mirror of v11 Round 9 + v13b Round 18).
  - Positive Tests:
    - A final `/humanize:ask-codex` review is run with Phase A (08-side cross-vertical consistency: 4 new cards have live Out-of-scope + See-Also surfaces to authored siblings; ADD_SUPPORTING amendments preserve existing primary-stance discipline) and Phase B (cross-vertical companion discipline: 11 amendment uses per-11 primary unchanged; matrix `subcorpora: 08, 11` enforced for Lianhe rows).
    - Codex verdict is `AGREE` or `AGREE_WITH_CHANGES_APPLIED` (with any REQUIRED_CHANGES applied in a final repair round).
    - `STATUS.md` updated with v18 closure ledger (mirroring v13a/v13b/v14/v15/v16 closure blocks).
    - `_phase_0_delta_list.md` deleted at closure.
  - Negative Tests:
    - Codex DISAGREE verdict blocks closure pending revision.
    - Any REQUIRED_CHANGE not applied blocks `_phase_0_delta_list.md` deletion.
    - Any unresolved Phase A or Phase B finding blocks closure.

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)
- 4 new `cb-china-*` cards in subcorpus 08 (asset-management + fund-suitability, CSDC settlement depth, SZSE 2025 self-regulation update, Asia-Pacific equity-linked comparative).
- 5 ADD_SUPPORTING amendments to existing 08 cards (`cb-china-distressed-workouts`, `cb-china-default-cohort-attribution`, `cb-china-hkex-offshore-cb-comparison`, `cb-china-investor-clientele`, `cb-china-csdc-settlement-mechanics` cross-link).
- 1 ADD_SUPPORTING cross-vertical amendment to `.claude/knowledge/11_risk_management/rm-chinese-cb-default-cohort-attribution.md`.
- 4 new primary stances in per-08 FM006 (`primary-csdc` dual, `primary-szse-2025`, `primary-china-galaxy`, `primary-clifford-chance-ap`); existing `primary-lianhe-research` reused without churn.
- 10 new matrix rows (one per new PDF) with full schema.
- Documentation refresh: per-08 `_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_corpus_planning/07_subcorpus_08_stance_vocabulary.md`, SKILL router, INDEX, STATUS.md, `cb-volume-draft.md` Chapter 6 extension.
- Manifest `MIN_CARDS` bump 258 → 262; cb_required FTS predicates extended.

### Lower Bound (Minimum Acceptable Scope)
- 2 new cards (CSDC settlement depth + SZSE 2025 update) — the highest-priority Chinese-CB regulatory updates.
- 3 ADD_SUPPORTING amendments (distressed-workouts, default-cohort, csdc-settlement-mechanics cross-link).
- 2 new primary stances (`primary-csdc`, `primary-szse-2025`); the 4 Lianhe + NAFMII + Galaxy + Clifford Chance PDFs all stay supporting-only with no new stances.
- 6 new matrix rows (the 2 new-primary anchors + 4 supporting-only sources used in amendments).
- All other Chinese-CB SOTA PDFs (PBOC, Lianhe annual + CB credit risk, NAFMII reform, Galaxy, Clifford Chance) are matrix-registered as quotable `supporting` and consumed only by ADD_SUPPORTING amendments.
- Cross-vertical 11 amendment is also in lower bound (it is the smallest cross-vertical change possible).

### Allowed Choices
- Can use: ADD_SUPPORTING and CROSS_LINK_ADD actions on existing cards; new card authoring with stance-minimal FM006 extension; multi-PDF dual stance (`primary-csdc`) per `primary-sse-szse` precedent; v13a Phase-0-delta-list / GT-AC-7 closure pattern; Chinese-character filenames where the PDF was downloaded with such a name (but prefer kebab-case for new acquisitions, as already done in the merge pass).
- Cannot use: any `deferred_books/*` path; any `.epub` path; any worked numerical examples; primary stance for sources used only as supporting; new 11 card; touching v17 sibling-merge cards (`cb-china-three-line-duplex-strategy`, `cb-china-forced-redemption-tactics-2020s`, `cb-china-basket-diversification-strategy`, `cb-china-cb-vs-eb-comparison`, `cb-china-double-low-strategy`, `cb-china-downward-revision-game-strategy`) beyond minimal cross-link updates; re-activating any deferred PDF without explicit user approval; importing Chinese-CB primary stances into per-11 admit-set; bumping `schema_version` on any closed-vertical card.

## Feasibility Hints and Suggestions

### Conceptual Approach

Follow the v13a + v17 sibling-merge pattern, end-to-end:

1. Audit all 10 PDFs (Stage-A `tools/audit_pdf_quality.py`); record SHA256 + page count + verdict. Defer any `POOR`/`SCAN` PDFs.
2. Author Phase-0 delta-list at `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` with Section A (40 existing rows) + Section B (4 new card rows) + Section C (RLCR discoveries if any). Each row carries explicit page-span evidence + stance impact + matrix-row status.
3. Activate 10 new matrix rows in `_corpus_planning/05_source_matrix.md` (`quotable: yes` only after audit verdict recorded). For Lianhe rows feeding cross-vertical 11, set `subcorpora: 08, 11`.
4. Extend per-08 FM006 admit-set (stance-minimal: 4 new stances). Mirror in `scripts/kb/lint_cards.py`, `scripts/kb/build_manifest.py`, and `_lint_fm006_dispatch.py` (if present); add PDF constants; extend `_corpus_planning/07_subcorpus_08_stance_vocabulary.md`; add paired test fixtures in `scripts/kb/tests/test_fm006_per_vertical_stance.py`.
5. Author 4 new cards in dependency order:
   - **`cb-china-szse-2025-cb-self-regulation-update`** (prerequisites: `cb-china-call-redemption-rules`, `cb-china-downward-conversion`, `cb-china-strong-call-game-theory`).
   - **`cb-china-csdc-settlement-depth-2023-2025`** (prerequisites: `cb-china-csdc-settlement-mechanics`, `cb-china-trading-mechanics`).
   - **`cb-china-asset-management-regulation-and-fund-suitability`** (prerequisites: `cb-china-investor-clientele`, `cb-china-trading-mechanics`).
   - **`cb-china-vs-asian-equity-linked-comparative`** (prerequisites: `cb-china-hkex-offshore-cb-comparison`, `cb-bond-anatomy-and-cashflows`).
6. Apply 5 ADD_SUPPORTING amendments to existing 08 cards + 1 cross-vertical 11 amendment.
7. Refresh per-08 framework files (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`); extend SKILL router; update INDEX + STATUS.
8. Run all defensive gates; bump `MIN_CARDS` 258 → 262 in `smoke_manifest_scaling.py` and add cb-2025-required predicates.
9. Rebuild HTML deterministically (`scripts/kb/build_html_volumes.py`); verify SHA256 stability across two `--strict` runs.
10. Final GT-AC-7 cross-vertical Codex review (Phase A: 08-side consistency; Phase B: 11 cross-vertical companion discipline); apply REQUIRED_CHANGES if any; delete `_phase_0_delta_list.md` at AGREE/COMPLETE verdict.

### Relevant References
- `plans/cfa-quick-read-kb-plan-v13-china-cb-deep-research.md` — v13a/v13b precedent for Chinese-CB sub-vertical extension (10 new cards + 2 cross-vertical companions); Phase-0 delta-list pattern; per-08 FM006 stance vocab expansion; GT-AC-7 closure gate.
- `plans/cfa-quick-read-kb-plan-v17-merge-sibling-08-cb-section-b-extension.md` — v17 sibling-merge precedent for 6 new cb-china-* cards via Section B import.
- `plans/cfa-quick-read-kb-plan-v11.md` — Round 9 GT-AC-7 + AC-20 Phase A/B template for cross-vertical closure.
- `.claude/knowledge/08_convertible_bonds/_source_role_map.md` — per-card stance + anchor schema (40-row reference).
- `.claude/knowledge/08_convertible_bonds/_dependency_order.md` — DAG structure (1st-6th batches; v18 = 7th).
- `_corpus_planning/05_source_matrix.md` — source-eligibility matrix (49 rows; v18 adds 10 rows for total 59).
- `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` — per-08 stance vocab (14 stances; v18 adds 4 → 18).
- `scripts/kb/lint_cards.py` — FM006 admit-set + DEFER-001/002 + EPUB-001..003 + CITE-001..013.
- `scripts/kb/build_manifest.py` — FM006 mirror + DEFER mirror + EPUB mirror + retraction policy.
- `scripts/kb/tests/test_fm006_per_vertical_stance.py` — paired-fixture test suite (905 lines post-v14).
- `volumes/cb-volume-draft.md` — Chapter 6 (Chinese-Market Practice) — v18 extends with 4 new sections.
- `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` — `CHAPTER_OVERVIEW_MAP_V1` explicit map.
- `CLAUDE.md` Critical Rules 1-8 (Rule 8 = deferred-folder hard-block).
- `~/.claude/projects/-home-jakeshea-CFA-reading/memory/project_chinese_cb_filter_2026-05-21.md` — active-scope policy.
- `~/.claude/projects/-home-jakeshea-CFA-reading/memory/feedback_deferred_books_hardblock.md` — hard-block policy.

## Dependencies and Sequence

### Milestones

1. **M0 — Discovery + Audit Round**.
   - Phase A: Run `tools/audit_pdf_quality.py` on all 10 new PDFs; record verdict + SHA256.
   - Phase B: Optional RLCR Discovery Round 0 (Codex + Gemini consult to surface any post-2025-10 Chinese-CB publications not yet on disk); accepted nominations land in Section C of the Phase-0 delta-list.
   - Phase C: Pre-RLCR preflight scan of `deferred_books/` to confirm no overlap with the active 10 PDFs.

2. **M1 — Phase-0 delta-list + matrix activation**.
   - Phase A: Author `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` with Section A/B/C.
   - Phase B: Add 10 new rows to `_corpus_planning/05_source_matrix.md` with full schema; promote `quotable: yes` after audit verdict recorded.
   - Phase C: Run `python scripts/kb/check_source_matrix.py` to verify.

3. **M2 — FM006 vocab extension (stance-minimal)**.
   - Phase A: Extend per-08 FM006 admit-set in `scripts/kb/lint_cards.py` + `scripts/kb/build_manifest.py` (+ `_lint_fm006_dispatch.py` if present) with `primary-csdc`, `primary-szse-2025`, `primary-china-galaxy`, `primary-clifford-chance-ap`; add matching PDF constants under FM006-COUPLING dispatch.
   - Phase B: Extend `_corpus_planning/07_subcorpus_08_stance_vocabulary.md`.
   - Phase C: Add paired test fixtures to `scripts/kb/tests/test_fm006_per_vertical_stance.py`; run `pytest scripts/kb/tests/test_fm006_per_vertical_stance.py` clean.

4. **M3 — Card authoring (4 new + 5 ADD_SUPPORTING amendments)**.
   - Phase A: Author the 4 new cards in dependency order (SZSE 2025 → CSDC depth → asset-management + suitability → Asia-Pacific comparative); each card passes lint clean before next is started.
   - Phase B: Apply 5 ADD_SUPPORTING amendments to existing 08 cards (distressed-workouts, default-cohort-attribution, hkex-offshore-comparison, investor-clientele, csdc-settlement-mechanics-cross-link).
   - Phase C: Per-08 `_source_role_map.md` + `_dependency_order.md` + `_chapter_overviews.md` updated in lockstep.

5. **M4 — Cross-vertical 11 amendment**.
   - Phase A: Apply ADD_SUPPORTING to `rm-chinese-cb-default-cohort-attribution.md` (Lianhe 2025 H1 + annual).
   - Phase B: Update matrix `subcorpora:` to `08, 11` for the 2 Lianhe rows.
   - Phase C: Update per-11 `_source_role_map.md`; verify per-11 FM006 admit-set unchanged.

6. **M5 — Volume draft + SKILL + INDEX + STATUS refresh**.
   - Phase A: Extend `volumes/cb-volume-draft.md` Chapter 6 with 4 new sections + `[Backing card]` links.
   - Phase B: Extend `.claude/skills/understanding-convertible-bonds/SKILL.md` with 4 new card entries.
   - Phase C: Update `.claude/knowledge/INDEX.md` Subcorpus 08 row (40 → 44) + STATUS.md v18 closure ledger.

7. **M6 — Final gates + HTML rebuild + GT-AC-7 closure**.
   - Phase A: Run all defensive gates (AC-13 list); bump `MIN_CARDS` 258 → 262 in `smoke_manifest_scaling.py`; add cb-2025-required predicates.
   - Phase B: Rebuild HTML deterministically (`scripts/kb/build_html_volumes.py --strict`); verify SHA256 stability across two consecutive runs.
   - Phase C: Final `/humanize:ask-codex` GT-AC-7 cross-vertical review (Phase A 08-side + Phase B 11 companion). Apply REQUIRED_CHANGES if any. Delete `_phase_0_delta_list.md`.

Dependencies: M0 → M1 → M2 → M3 → M4 → M5 → M6 strictly sequential. M3 Phase A cards may be authored in any order within M3 once M2 lands, but each card must pass lint before the next is started. M4 may run in parallel with M3 Phase C if all required matrix rows are activated.

## Task Breakdown

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task1 | Run `tools/audit_pdf_quality.py` on all 10 new Chinese-CB PDFs; record SHA256 + verdict | AC-2 | coding | - |
| task2 | (Optional) RLCR Discovery Round 0: invoke `/humanize:ask-codex` + `/humanize:ask-gemini` to surface any post-2025-10 Chinese-CB acquisitions; record in Section C of Phase-0 delta-list | AC-1 | analyze | task1 |
| task3 | Pre-RLCR preflight: scan `deferred_books/` + `.archive/` + `_corpus_planning/02_recommended_books.md` for any overlap with active 10 PDFs | AC-1, AC-4 | coding | task1 |
| task4 | Author `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` Sections A/B/C | AC-1 | coding | task1, task3 |
| task5 | Add 10 new rows to `_corpus_planning/05_source_matrix.md`; promote `quotable: yes` per audit; set `subcorpora: 08` (or `08, 11` for 2 Lianhe rows) | AC-3 | coding | task1, task4 |
| task6 | Extend per-08 FM006 admit-set in `lint_cards.py` + `build_manifest.py` + `_lint_fm006_dispatch.py` (if present) with 4 new stances; add matching PDF constants; extend `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` | AC-5 | coding | task5 |
| task7 | Add paired test fixtures to `scripts/kb/tests/test_fm006_per_vertical_stance.py` for the 4 new stances (positive + cross-vertical-rejection + wrong-primary-rejection) | AC-5 | coding | task6 |
| task8 | Author `cb-china-szse-2025-cb-self-regulation-update.md` (Primary: SZSE Guideline 15 2025) | AC-6 | coding | task6 |
| task9 | Author `cb-china-csdc-settlement-depth-2023-2025.md` (Primary: dual `primary-csdc` accepting either CSDC SH or SZ) | AC-6 | coding | task6 |
| task10 | Author `cb-china-asset-management-regulation-and-fund-suitability.md` (Primary: China Galaxy 2025-10-29; Supporting: PBOC 2018) | AC-6 | coding | task6 |
| task11 | Author `cb-china-vs-asian-equity-linked-comparative.md` (Primary: Clifford Chance APAC 2e; Supporting: DeSpiegeleer 2014) | AC-6 | coding | task6 |
| task12 | Apply 5 ADD_SUPPORTING amendments to existing 08 cards (distressed-workouts, default-cohort-attribution, hkex-offshore-comparison, investor-clientele, csdc-settlement-mechanics cross-link) | AC-7 | coding | task5, task8-task11 |
| task13 | Apply ADD_SUPPORTING amendment to `.claude/knowledge/11_risk_management/rm-chinese-cb-default-cohort-attribution.md` (Lianhe 2025 H1 + annual) | AC-8 | coding | task5, task12 |
| task14 | Update per-08 `_source_role_map.md` (4 new card rows + extend stance vocabulary section with 4 new stances + per-stance card-usage counts) | AC-10 | coding | task12, task13 |
| task15 | Update per-08 `_dependency_order.md` (new "Seventh batch (v18)" section with 4 new cards + prerequisites) | AC-10 | coding | task8-task11 |
| task16 | Update `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` (extend Chapter 6 with 4 new card basenames in `CHAPTER_OVERVIEW_MAP_V1`) | AC-9 | coding | task8-task11 |
| task17 | Update per-11 `_source_role_map.md` (Lianhe 2025 H1 + annual rows as supporting-only on `rm-chinese-cb-default-cohort-attribution`) | AC-8 | coding | task13 |
| task18 | Extend `volumes/cb-volume-draft.md` Chapter 6 with 4 new sections + `[Backing card]` links | AC-9 | coding | task16 |
| task19 | Extend `.claude/skills/understanding-convertible-bonds/SKILL.md` with 4 new card entries under "Seventh batch (v18)" | AC-11 | coding | task8-task11 |
| task20 | Update `.claude/knowledge/INDEX.md` Subcorpus 08 row (40 → 44) + cumulative card count | AC-11 | coding | task8-task11 |
| task21 | Update `STATUS.md` with v18 closure ledger (mirroring v13a/v13b/v14/v15/v16 closure blocks) | AC-14 | coding | task8-task13 |
| task22 | Bump `MIN_CARDS` 258 → 262 in `scripts/kb/smoke_manifest_scaling.py`; add cb-2025-required FTS predicates (at least 2 new) | AC-12 | coding | task8-task11 |
| task23 | Run all defensive gates (AC-13 list: lint, manifest, check-source-matrix, check-document, smoke, pytest); fix any errors | AC-13 | coding | task22 |
| task24 | Rebuild HTML deterministically (`scripts/kb/build_html_volumes.py --strict`); verify SHA256 stability across two consecutive runs | AC-13 | coding | task23 |
| task25 | Final `/humanize:ask-codex` GT-AC-7 cross-vertical review (Phase A 08-side consistency + Phase B 11 companion); apply REQUIRED_CHANGES if any | AC-14 | analyze | task24 |
| task26 | Delete `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` at AGREE/COMPLETE Codex verdict | AC-1, AC-14 | coding | task25 |

## Claude-Codex Deliberation

### Agreements

- Stance-minimal FM006 expansion: only stances actually used by accepted new cards as `Primary raw source:` enter the per-08 admit-set; broader sources stay supporting-only via ADD_SUPPORTING amendments.
- Phase-0 delta-list mandatory; deleted at GT-AC-7 closure (mirroring v13b).
- Matrix-first activation: every cited PDF has an activated matrix row with verdict + SHA256 before any card cites it.
- Stale-path guard via `grep -r` checks for `21_SOTA_Acquisitions_2026/` and `deferred_books/` paths (enforced by DEFER-001/002 + CITE-002).
- Cross-vertical 11 amendment uses per-11 primary stances unchanged; new Chinese-CB primaries do NOT enter per-11 admit-set.
- Multi-PDF stance `primary-csdc` (dual SH+SZ) follows the `primary-sse-szse` precedent.
- v18 deliberately smaller-scope than v13a (4 new cards vs v13a's 10 new + 2 cross-vertical) because v17 already added 6 sibling-merge Section B cards and the Chinese-CB sub-vertical is approaching saturation.

### Resolved Disagreements

- **Topic: Primary vs supporting role for broad-but-Chinese-CB-adjacent sources (PBOC 2018, Galaxy Securities, NAFMII reform, Clifford Chance APAC, all Lianhe 2025).**
  - Claude initial position: All 7 proposed primary stances admitted; all 7 PDFs anchor new cards.
  - Codex Phase-3 position: Stance-minimal — only stances actually used by accepted Primary cards; broader sources stay supporting-only.
  - **Resolution**: Adopted Codex stance-minimal. Final new-stance count = 4 (`primary-csdc`, `primary-szse-2025`, `primary-china-galaxy`, `primary-clifford-chance-ap`). PBOC 2018, NAFMII 2025 reform, Lianhe 2025 annual, Lianhe 2025 H1, Lianhe CB Credit Risk Analysis = supporting-only. Rationale: prevents orphan stances; preserves strict stance↔PDF coupling; mirrors v13a per-08 FM006 inventory-exact discipline.

- **Topic: CSDC Shanghai + Shenzhen guides — one dual stance or two split stances?**
  - Claude initial position: Open to either; defaulted to one dual `primary-csdc`.
  - Codex Phase-3 position: Dual stance acceptable only if the two PDFs are true substitutes; if they cover distinct operational layers, split.
  - **Resolution**: Adopted ONE dual `primary-csdc` stance (accepting either SH or SZ PDF as Primary). Rationale: both are CSDC settlement-business guides covering complementary operational layers (SH = settlement account / cash settlement; SZ = securities issuer business including CB issuer mechanics) that a single `cb-china-csdc-settlement-depth-2023-2025` card cites as twin Primary candidates. The `primary-sse-szse` precedent (v13a Round 12) demonstrates this pattern is admissible.

- **Topic: Cross-vertical 11 scope — amend existing card or add new card?**
  - Claude initial position: Open to either; defaulted to amend.
  - Codex Phase-3 position: Amend the existing `rm-chinese-cb-default-cohort-attribution`; do not add a new 11 card under v18.
  - **Resolution**: Amend existing. Rationale: the Lianhe 2025 H1 + annual reports update the cohort already covered by `rm-chinese-cb-default-cohort-attribution`; adding a new 11 card would duplicate coverage and risk per-11 FM006 vocabulary churn.

- **Topic: Card-count ambition — mirror v13a's 10-card scope or smaller?**
  - Claude initial position: Default to 4 new + 5 amendments (consistent with stance-minimal).
  - Codex Phase-3 position: Smaller scope is correct because v17 already added 6 Chinese-CB strategy cards and the sub-vertical is approaching saturation.
  - **Resolution**: Confirmed 4 new + 5 amendments + 1 cross-vertical amendment.

### Convergence Status

- Final Status: `converged`
- Convergence rounds: 1 (Phase-3 Codex first-pass directly resolved all 4 disagreements; no Phase-5 second-Codex round needed since all REQUIRED_CHANGES were adopted by Claude in the candidate plan).
- All 4 DECs resolved autonomously per user instruction ("if there are any pending user DECs, consult codex and resolve them on your own").

## Pending User Decisions

None. All DECs surfaced in Codex Phase-3 analysis (`QUESTIONS_FOR_USER`) were resolved autonomously per the user's "no blocking issues" directive issued 2026-05-21. The resolutions are documented in **Resolved Disagreements** above. If the user wishes to override any resolution after reviewing the plan, the relevant `AC-*` may be re-opened and the corresponding task adjusted before RLCR loop convergence.

## Implementation Notes

### Code Style Requirements
- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", "v18", "task1", or similar workflow markers.
- These terms are for plan documentation only, not for the resulting codebase.
- Use descriptive, domain-appropriate naming in code instead (e.g., `cb-china-szse-2025-cb-self-regulation-update.md`, not `task8-output.md`).

### Existing Conventions to Preserve
- Per-card frontmatter schema (`Use when`, `Primary raw source`, `Supporting sources`, `Repo touchpoints`, `Out of scope`, `Version family`, `CFA Relevance`, `Source Stance`, `deliverable-ready`).
- ASCII diagrams only; no `mermaid`/`plantuml`/`graphviz` etc.
- Body section structure: `## Intuition`, `## Definition`, `## Mathematical Reasoning`, `## See Also`, `## Escalate to Raw When`.
- Citation density: every non-heading paragraph carries a `**Source:** <book> §<chapter> pp.<N-M>` marker.
- Source-marker token vocabulary on Chinese-CB cards: `ASSERTS`, `DEFINES`, `MANDATES`, `RECOMMENDS`, `PROHIBITS`, `APPLIES` (mirroring v8 ethics-source-markers + v13a Chinese-regulatory pattern).

## Output File Convention

This template is used to produce the main output file (e.g., `plan.md`).

### Translated Language Variant

When `alternative_plan_language` resolves to a supported language name through merged config loading, a translated variant of the output file is also written after the main file. Humanize loads config from merged layers in this order: default config, optional user config, then optional project config; `alternative_plan_language` may be set at any of those layers. The variant filename is constructed by inserting `_<code>` (the ISO 639-1 code from the built-in mapping table) immediately before the file extension:

- `plan.md` becomes `plan_<code>.md` (e.g. `plan_zh.md` for Chinese, `plan_ko.md` for Korean)
- `docs/my-plan.md` becomes `docs/my-plan_<code>.md`
- `output` (no extension) becomes `output_<code>`

The translated variant file contains a full translation of the main plan file's current content in the configured language. All identifiers (`AC-*`, task IDs, file paths, API names, command flags) remain unchanged, as they are language-neutral.

When `alternative_plan_language` is empty, absent, set to `"English"`, or set to an unsupported language, no translated variant is written. Humanize does not auto-create `.humanize/config.json` when no project config file is present.

--- Original Design Draft Start ---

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

--- Original Design Draft End ---
