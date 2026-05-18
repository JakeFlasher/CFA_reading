# CFA Quick-Read KB Plan v11 — Subcorpus 11 Risk Management Vertical (FRA-Mirror Bi-Anchor Hybrid + Track B Hygiene + Track C1 Backfill)

## Goal Description

Author the `.claude/knowledge/11_risk_management/` vertical end-to-end as the 10th Codex-verified-complete vertical of the CFA Quick-Read Series, mirroring the v5 FRA bi-anchor methodology with a per-11 FM006 stance branch admitting `{primary-cfa, primary-mcneil, primary-cfa-notes}` only. Deliverables span **22-24 cards across 4 dependency-clean batches** (Foundations / Notes-anchored Mechanics / Market-Risk Depth / Credit-and-Operational), targeting `volumes/rm-volume-draft.md` as **4 topical chapters** per resolved DEC-4. Track A deliverables: per-11 FM006 stance branch in both validators with mirrored fixtures, per-card source-role map at McNeil/CFA/notes page-span depth, dependency-order DAG, 4-5 risk-specific diagram primitives, style guide extending `_style_guide_common.md` with risk-specific PROHIBITED-PATTERNS and BOUNDARY-DISCIPLINE against 06/07/09/17, `.claude/skills/understanding-risk-management/SKILL.md`, volume outline + draft, `.claude/knowledge/11_risk_management/_chapter_overviews.md` with `CHAPTER_OVERVIEW_MAP_V1` explicit-map block (TRANS-002 pattern enables HTML render readiness), FTS5 manifest scaling smoke test extension to `MIN_CARDS = 214` with 10 risk-required predicates, and `INDEX.md` / `STATUS.md` / `README.md` / `CLAUDE.md` updates promoting 11 to closed. Track B hygiene: extend matrix CFA combined-PDF row `subcorpora` cell to add `11`, extend matrix Crepey row from `06` to `06, 11` per resolved DEC-2, fix INDEX.md "8 closed-vertical" → "10 closed-vertical" stale wording at v11 close, and sync notes-ledger intro line 18 to match the current matrix `01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 17` set. Track C1 infrastructure backfill: author 4 new `_chapter_overviews.md` files under `.claude/knowledge/05_equity/`, `.claude/knowledge/06_fixed_income_and_credit/`, `.claude/knowledge/07_derivatives_and_volatility/`, `.claude/knowledge/09_portfolio_management_and_asset_pricing/` each carrying a `CHAPTER_OVERVIEW_MAP_V1` JSON block at the 02-Economics/08-Convertibles density, enabling the existing `scripts/kb/build_html_volumes.py` builder to render these 4 books in a follow-on Aggregate-HTML plan. Closure verified by final cross-vertical Codex review verdict AGREE/COMPLETE.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: Source authorization preflight
  - Positive Tests (expected to PASS):
    - `_corpus_planning/05_source_matrix.md` row for `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` lists `11` in its `subcorpora` cell (extended from `01, 02, 03, 05, 06, 07, 08, 09, 17` to `01, 02, 03, 05, 06, 07, 08, 09, 11, 17`).
    - `_corpus_planning/05_source_matrix.md` row for `06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf` lists `11` in its `subcorpora` cell (extended from `06` to `06, 11`) per resolved DEC-2.
    - `_corpus_planning/05_source_matrix.md` row for `11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf` confirms `audit_rating: GOOD`, `quotable: yes`, `primary_or_supporting: primary`, `subcorpora: 11`, edition `McNeil+Frey+Embrechts 2015 Revised Edition`, and the recorded SHA256.
    - `python scripts/kb/check_source_matrix.py` exits 0 against the extended matrix.
    - `python tools/audit_pdf_quality.py 11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf` re-confirms `GOOD` rating with the same SHA recorded in the matrix.
  - Negative Tests (expected to FAIL):
    - A draft 11 card declaring `Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.6/pp.555-572` is rejected by `lint_cards.py` CITE-012 if the matrix row's `subcorpora` cell still omits `11`.
    - A draft 11 card citing `06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf` is rejected by CITE-012 if Crepey row's `subcorpora` cell remains `06`-only.
    - A draft 11 card declaring `Primary raw source: 11_Risk_Management/McNeil_Frey_Embrechts_2005_Quantitative_Risk_Management.pdf` is rejected per DEC-5 (2015 Revised exclusive; no 2005 1ed row in matrix).

- AC-2: Per-11 FM006 stance branch in both validators
  - Positive Tests:
    - `scripts/kb/lint_cards.py` admits exactly `{primary-cfa, primary-mcneil, primary-cfa-notes}` on cards under `.claude/knowledge/11_risk_management/`.
    - `scripts/kb/build_manifest.py` mirrors the same per-11 vocabulary as defense-in-depth (Round-17 manifest-mirrors-linter pattern).
    - Global `ALLOWED_SOURCE_STANCE` in both files extended to include `primary-mcneil` (going from 17 to 18 values per the v10 baseline).
    - `_ROLE_MAP_ACTIVATED_SUBCORPORA` in `scripts/kb/lint_cards.py` lists `"11_risk_management": "rm"` (the `rm-` prefix matches the names declared in the notes ledger Ch.11 row).
    - A new `MCNEIL_PDF` constant in `scripts/kb/lint_cards.py` matches the matrix-recorded relative path `11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf`.
  - Negative Tests:
    - 11 card declaring `Source Stance: supporting-only` fails FM006 with explicit message naming the 3 admissible values.
    - 11 card declaring `Source Stance: primary-crepey` fails per-11 FM006 (Crepey is supporting-only in v11 per the resolved stance vocabulary; matrix authorization in AC-1 enables citation but not primary-stance declaration).
    - 11 card declaring `Source Stance: primary-penman` / `primary-damodaran` / `primary-cochrane` / `primary-pedersen` / `primary-mwg` / `primary-romer` is rejected by per-11 FM006.
    - 11 card declaring `Source Stance: primary-mcneil` with `Primary raw source:` pointing at any non-McNeil PDF (e.g., CFA combined PDF or Crepey) fails the source-role coupling check, mirroring the per-03 / per-05 / per-09 coupling enforcement.

- AC-3: FM006 fixtures (admitted + rejected)
  - Positive Tests:
    - At least 10 pytest fixtures in `scripts/kb/tests/test_lint_cards_fixtures/` cover positive admission of all 3 stances (3 fixtures) and negative rejection of all 7 cross-subcorpus stances on 11 (`primary-penman`, `primary-damodaran`, `primary-cochrane`, `primary-pedersen`, `primary-mwg`, `primary-romer`, `supporting-only`).
    - At least 4 mirror fixtures in `scripts/kb/tests/test_build_manifest.py` exercise the per-11 stance vocabulary on the manifest validator.
    - `pytest scripts/kb/tests/ tools/tests/` exits 0 after fixtures land.
  - Negative Tests:
    - Removing the per-11 FM006 branch fires at least one fixture failure (regression-locked).
    - Replacing `primary-mcneil` with `primary-mcneil-frey` in any fixture name vs implementation lookup fires a fixture failure.

- AC-4: Per-11 source-role map at per-card depth (mirrors v5 FRA's 24-card table + v10 Econ's reading-table preamble)
  - Positive Tests:
    - `.claude/knowledge/11_risk_management/_source_role_map.md` exists and contains: (a) per-11 stance vocabulary preamble (admitted: `{primary-cfa, primary-mcneil, primary-cfa-notes}`; rejected: legacy + per-09 + per-05 + per-03 + per-02 + per-01 + per-17 + `primary-crepey`); (b) CFA L1 Vol.6 risk-relevant reading-table extracted via `pdftotext -layout` (Risk Management coverage within R48-R51 portfolio-management readings + any explicit risk readings); (c) McNeil chapter index (chapter → topic mapping for cards using `primary-mcneil`); (d) notes ledger Ch.11 page-span pre-map (pp.81-88 with topic → basename rows); (e) per-card row table with columns: Card | Stance | CFA Relevance | Primary anchor + span | Supporting anchors + spans | Coverage verdict | Reason | Cross-vertical boundary note.
    - Every card on disk under `.claude/knowledge/11_risk_management/` matches exactly one row in the per-card table (SCOPE-001 closure).
    - Every per-card row references a card filename that exists on disk (SCOPE-002 closure).
    - No duplicate card-row keys (SCOPE-003 closure).
    - For Crepey-supporting cards, the row's Supporting anchors column explicitly names Crepey + page span; cards' Primary stance remains `primary-mcneil` or `primary-cfa`, never `primary-crepey`.
  - Negative Tests:
    - A new card on disk without a row in the per-card table fires SCOPE-001.
    - A per-card row whose card filename is missing on disk fires SCOPE-002.
    - Two rows with the same card key fire SCOPE-003.
    - A per-card row with `Source Stance: primary-crepey` is rejected by Codex review (Crepey is supporting-only per AC-2 stance vocabulary).

- AC-5: Per-11 dependency-order graph with 4 dependency-clean batches
  - Positive Tests:
    - `.claude/knowledge/11_risk_management/_dependency_order.md` declares **22-24 cards in 4 batches**: Batch 0 Foundations (5-6 cards on risk-measure axioms, coherent risk measures, VaR vs ES taxonomy, sensitivity-vs-simulation classification, risk-type taxonomy), Batch 1 Notes-anchored mechanics (5 cards from notes ledger Ch.11: `rm-value-at-risk-notes`, `rm-delta-gamma-vega-pl-decomposition`, `rm-backtesting-investment-strategies`, `rm-real-rate-policy-rate-notes`, `rm-value-added-active-return`), Batch 2 Market-risk depth (5-6 cards on parametric VaR, historical-simulation VaR, Monte Carlo VaR, expected shortfall, scenario analysis, stress testing — anchored on McNeil Ch.2/Ch.7-9), Batch 3 Credit + operational extension (**5-7 cards** on credit-risk metrics, credit-VaR, operational risk basics, portfolio-level XVA/CVA/FVA aggregation using Crepey as supporting, integrated firm-wide risk aggregation — anchored on McNeil Ch.10-13). The 22-24 envelope is satisfied by per-batch sums in the inclusive ranges 5-6 Batch 0 + 5 Batch 1 + 5-6 Batch 2 + 5-7 Batch 3.
    - All Batch 0 cards declare `prerequisite: none` (DEP-003 first-batch closure).
    - The DAG is acyclic (DEP-001) and bidirectionally consistent with the on-disk card set (DEP-004 / DEP-005).
    - Cross-batch prerequisite edges are unidirectional (later batches may depend on earlier batches; never reverse).
  - Negative Tests:
    - Total card count below 22 or above 24 is rejected by Codex review (DEC-3 constraint).
    - Adding a back-edge from Batch 2 → Batch 0 fires DEP-001 (cycle).
    - Declaring a prerequisite to a card not on disk fires DEP-004.
    - A card on disk not declared in any batch fires DEP-005.

- AC-6: Per-11 diagram-primitives library (4-5 ASCII primitives, ≤80 columns each, zero collision with the 51 existing primitives across 01/02/03/05/06/07/08/09/17)
  - Positive Tests:
    - `.claude/knowledge/11_risk_management/_diagram_primitives.md` declares 4-5 primitives, each with a stable name, a multi-line ASCII block, instantiation comments, and a whitespace-normalized SHA256 hash.
    - Reserved candidate names (subject to zero-collision audit at authoring time): `var-tail-and-es`, `pl-distribution-decomposition`, `scenario-pyramid`, `risk-aggregation-tree`, `backtest-failure-cones`.
    - PRIM-005 lint passes (no duplicate names within the 11 file and across cross-vertical registries); PRIM-006 lint passes (no external rendering languages).
    - Every primitive declared has ≥1 instantiation across the 22-24 authored cards.
  - Negative Tests:
    - A primitive named `t-account` is rejected (03 reserved); `cb-t-account` likewise (08 reserved); any other registered name from the 51-primitive inventory is rejected.
    - A primitive line exceeding 80 columns fails RULE-ASCII-WIDTH.
    - A primitive referencing `mermaid`, `plantuml`, `graphviz`, `dot`, `d2`, `kroki`, `vega`, or `vegalite` fails PRIM-006.

- AC-7: Per-11 style guide extending `_style_guide_common.md`
  - Positive Tests:
    - `.claude/knowledge/11_risk_management/_style_guide.md` exists and references `_style_guide_common.md` plus declares 5+ per-11 rules.
    - SYMBOLIC-FORMULAS-ONLY allows algebraic forms (VaR quantile q_α(L), ES E[L | L ≥ q_α], CVA aggregation as Σ over counterparties of EE · LGD · PD) but prohibits worked numerical plug-ins (VaR plug-in evaluated at numeric volatility).
    - PROHIBITED-PATTERNS enumerates: VaR numerical evaluation, ES numerical evaluation, delta-gamma-vega numerical P&L trace, backtest numeric exceedance count, credit-VaR portfolio numeric example, CVA aggregation numeric example, stress-test numeric loss scenario.
    - SOURCE-ROLE-POLICY constrains primary stances to the 3 admitted by per-11 FM006 and explicitly states Crepey is supporting-only (citation authorized via matrix per AC-1, but `Source Stance: primary-crepey` is rejected per AC-2).
    - BOUNDARY-DISCIPLINE documents deferral routing: 06 owns single-counterparty CVA/DVA/XVA calc mechanics (cards `fi-counterparty-risk-cva.md`, `fi-collateralization-and-csa.md`); 11 owns portfolio aggregation + coherent risk measures + integrated firm-wide risk aggregation. 09 owns tracking-error and active-risk at portfolio level; 11 owns VaR/ES/backtesting at market/credit/operational level. 02 owns macroeconomic real/policy-rate context; 11 owns rates as risk inputs only. 07 owns option Greeks at instrument level; 11 owns Greeks-based P&L decomposition at portfolio level. 17 owns ethics and GIPS; 11 stays out of GIPS performance attribution (defer to future-15).
    - DIAGRAM-INTERPRETATION rules require VaR-tail diagrams to show structural distribution shape (no fixed numeric VaR values); risk-aggregation trees to show structural relationships (no numeric correlation values).
  - Negative Tests:
    - A 11 card with a worked numerical example fails NUM-001 (shared) plus per-11 SYMBOLIC-FORMULAS-ONLY.
    - A 11 card whose `Source Stance` is outside the 3-admitted set fails per-11 SOURCE-ROLE-POLICY.
    - A 11 card duplicating mechanics already in `fi-counterparty-risk-cva.md` (06) is rejected by Codex BOUNDARY-DISCIPLINE review.
    - A 11 card duplicating tracking-error mechanics from `pm-tracking-error-and-active-risk.md` (09) is rejected by Codex BOUNDARY-DISCIPLINE review.

- AC-8: Batch 0 Foundations — 5-6 cards land with Codex calibration AGREE or AGREE_WITH_CHANGES_APPLIED
  - Positive Tests:
    - 5-6 cards exist under `.claude/knowledge/11_risk_management/` for the Foundations topics (risk-measure axioms incl. coherence/monotonicity/positive-homogeneity/translation-invariance/subadditivity; VaR vs ES taxonomy; sensitivity-based vs simulation-based measures; risk-type taxonomy market/credit/liquidity/operational; risk-perspective comparison).
    - Each card carries mandatory frontmatter and satisfies RULE-RIGOR-DENSITY, RULE-CARD-LENGTH, RULE-CITE-TAIL, RULE-NUM-NO-WORKED-EXAMPLE.
    - Each card declares `Source Stance: primary-mcneil` (anchor on McNeil Ch.1-3) or `Source Stance: primary-cfa` (anchor on CFA L1 Vol.6 risk-objectives content).
    - `python scripts/kb/lint_cards.py` exits 0 on the 5-6 cards.
    - Batch 0 ends with a Codex calibration round returning AGREE or AGREE_WITH_CHANGES_APPLIED.
  - Negative Tests:
    - A Batch 0 card with `Source Stance: primary-cfa-notes` is rejected (notes pp.81-88 is Batch 1 surface; Batch 0 anchors are McNeil + CFA).
    - A Batch 0 card without 1+ instantiated diagram primitive is rejected by Codex review.
    - A Codex calibration verdict of DISAGREE blocks progression to Batch 1.

- AC-9: Batch 1 Notes-anchored mechanics — 5 cards land
  - Positive Tests:
    - 5 cards exist with exactly the basenames pre-mapped in `.claude/knowledge/_cfa_note_2_chapter_ledger.md` Ch.11: `rm-value-at-risk-notes`, `rm-delta-gamma-vega-pl-decomposition`, `rm-backtesting-investment-strategies`, `rm-real-rate-policy-rate-notes`, `rm-value-added-active-return`.
    - Each card declares `Source Stance: primary-cfa-notes` with `Primary raw source: notes/CFA_note_2.ocr.pdf pp.<N-M>` falling within pp.81-88.
    - Cross-vertical boundary notes (per AC-7 BOUNDARY-DISCIPLINE) explicitly disambiguate `rm-real-rate-policy-rate-notes` vs 02 economics monetary-policy cards (11 frames rates as risk inputs only) and `rm-value-added-active-return` vs 09 `pm-active-management-and-alpha.md` / `pm-tracking-error-and-active-risk.md` (11 frames realized-vs-expected alpha in risk decomposition, not manager-skill evaluation).
    - `python scripts/kb/lint_cards.py` exits 0.
    - Batch 1 ends with Codex calibration AGREE or AGREE_WITH_CHANGES_APPLIED.
  - Negative Tests:
    - A Batch 1 card with `Source Stance: primary-mcneil` is rejected (Batch 1 is notes-anchored).
    - A Batch 1 card with a page span outside pp.81-88 is rejected.
    - A Batch 1 card whose body re-derives 02 economics monetary-policy mechanics or 09 PM manager-skill alpha decomposition fails BOUNDARY-DISCIPLINE.

- AC-10: Batch 2 Market-risk depth — 5-6 cards land
  - Positive Tests:
    - 5-6 cards on parametric VaR, historical-simulation VaR, Monte Carlo VaR, expected shortfall (coherent risk measure with subadditivity), scenario analysis (forward-looking deterministic), stress testing (extreme historical / hypothetical).
    - Each card declares `Source Stance: primary-mcneil` anchored on McNeil Ch.2 / Ch.7-9 (with explicit page spans verified via `pdftotext`).
    - Cards stay at intuition + symbolic-form depth; no worked numerical VaR computation; no Monte Carlo numerical convergence trace.
    - `python scripts/kb/lint_cards.py` exits 0.
    - Batch 2 ends with Codex calibration AGREE or AGREE_WITH_CHANGES_APPLIED.
  - Negative Tests:
    - A Batch 2 card invoking EVT / GEV / GPD parameter estimation at McNeil Ch.7 depth without explicit "extension intuition only" framing is flagged by Codex review (boundary against future-01 quantitative econometrics).
    - A Batch 2 card containing a worked Monte Carlo numerical example fails NUM-001.

- AC-11: Batch 3 Credit + operational extension — 5-7 cards land with explicit operational-risk subset
  - Positive Tests:
    - **5-7 cards** on credit-risk metrics restatement (PD/LGD/EAD as risk inputs, not 06 derivation), credit-VaR, operational risk basics, portfolio-level XVA/CVA/FVA aggregation (Crepey supporting only; primary remains McNeil), integrated firm-wide risk aggregation (McNeil Ch.13).
    - **Operational-risk subset: at least 2 cards (preferably 3) explicitly cover operational risk topics** (operational risk basics, integrated firm-wide risk aggregation including the operational-risk overlay, portfolio-XVA-aggregation as operational risk overlay). This enforces DEC-NEW-A's dedicated Chapter 4 default unless the AC-4 source-span audit determined McNeil Ch.13 too thin (fallback documented in AC-13).
    - Each card declares `Source Stance: primary-mcneil` anchored on McNeil Ch.10-13; Crepey may appear in `Supporting sources:` for portfolio-XVA-aggregation cards.
    - Cards explicitly cross-link to 06 cards (`fi-counterparty-risk-cva.md`, `fi-collateralization-and-csa.md`, `fi-cds-basics.md`, `fi-default-models-and-recovery.md`) for single-counterparty mechanics; 11 cards add only portfolio-aggregation layer.
    - `python scripts/kb/lint_cards.py` exits 0.
    - Batch 3 ends with Codex calibration AGREE or AGREE_WITH_CHANGES_APPLIED.
  - Negative Tests:
    - A Batch 3 card with `Source Stance: primary-crepey` is rejected by per-11 FM006.
    - A Batch 3 card duplicating single-counterparty CVA derivation already in `fi-counterparty-risk-cva.md` is rejected by BOUNDARY-DISCIPLINE.
    - A Batch 3 card extending operational risk into GIPS performance-attribution territory is rejected (defer to future-15).
    - Fewer than 2 operational-risk cards in Batch 3 is rejected by Codex review unless the AC-4 source-span audit documented McNeil Ch.13 as too thin AND AC-13 relabeled Chapter 4 to "Credit and Operational Extension" merged-chapter fallback.

- AC-12: Skill router + meta-router promotion
  - Positive Tests:
    - `.claude/skills/understanding-risk-management/SKILL.md` exists, lists all 22-24 `rm-*` cards by relative path across the 4 batch sections, declares risk-specific trigger keywords (VaR, value-at-risk, expected shortfall, ES, coherent risk measure, stress test, scenario analysis, backtesting, delta-gamma-vega P&L, value-added, active return as risk metric, credit-VaR, portfolio XVA aggregation, operational risk, integrated firm-wide risk, McNeil), and includes an 11-vertical boundary-routing section (against 04/06/07/09/10/12/13/14/15/16/17).
    - `.claude/skills/navigating-cfa-kb/SKILL.md` meta-router updated to add an 11 Risk Management routing entry.
    - `python scripts/kb/lint_cards.py --check-skills` passes (every authored card appears in exactly one specialty SKILL.md card table).
  - Negative Tests:
    - A `rm-*` card on disk not listed in `understanding-risk-management/SKILL.md` fires `--check-skills` failure.
    - A `rm-*` card appearing in both the new SKILL.md AND another existing SKILL.md fires `--check-skills` failure.

- AC-13: Volume outline
  - Positive Tests:
    - `volumes/cfa-quick-read-risk-management-volume-outline.md` declares **4 topical chapters** (Foundations / Market Risk / Credit Risk / Operational Risk) per resolved DEC-4. Chapter 4 default title is "Operational Risk"; per DEC-NEW-A fallback, if AC-4 source-span audit determined McNeil Ch.13 yields fewer than 3 cards-worth of distinct operational-risk topical content, Chapter 4 is relabeled "Credit and Operational Extension" (merged chapter; still 4 chapters total) and the operational-risk cards merge into it.
    - Every leaf section maps to ≥1 backing `rm-*` card by relative path.
    - All 22-24 authored cards appear as backing cards at least once.
    - `python scripts/kb/lint_cards.py --check-outline volumes/cfa-quick-read-risk-management-volume-outline.md` exits 0.
    - `python scripts/kb/lint_cards.py --check-outline-topological volumes/cfa-quick-read-risk-management-volume-outline.md` exits 0 (no card appears in a leaf before any of its declared prerequisites — Round-14 BL-20260505-volume-topological-order discipline).
  - Negative Tests:
    - A 5-chapter outline (splitting Market into VaR-Mechanics and Stress-Scenario) is rejected unless Batch 2 grew beyond 6 cards (in which case an in-loop DEC re-resolution is required).
    - A leaf section without a backing-card link fires OUTLINE-001.
    - A card declared in the outline but not on disk fires OUTLINE-002.

- AC-14: Volume draft
  - Positive Tests:
    - `volumes/rm-volume-draft.md` exists, contains 4 chapters with H3 subsections matching authored card basenames 1:1 by topic-paragraph correspondence.
    - Every non-heading, non-formula paragraph carries a `**Source:**` marker or anchored `[Backing card](...)` link to `.claude/knowledge/11_risk_management/_chapter_overviews.md#chapter-N-overview`.
    - Draft size 80-110 KB (mirrors v5 FRA / v10 Econ envelope).
    - `python scripts/kb/check_volume_citations.py volumes/rm-volume-draft.md` exits 0.
    - `python scripts/kb/lint_cards.py --check-document --strict volumes/rm-volume-draft.md` exits 0.
    - No worked numerical example anywhere in the draft (NUM-001 / per-11 SYMBOLIC-FORMULAS-ONLY).
  - Negative Tests:
    - A paragraph without a terminal `**Source:**` marker or resolvable anchored link fails DENS-001 / TRANS-001.
    - A worked numerical VaR or ES computation in the body fails NUM-001.
    - Draft size below 60 KB or above 130 KB fires Codex review.

- AC-15: Per-11 `_chapter_overviews.md` with `CHAPTER_OVERVIEW_MAP_V1` explicit-map block
  - Positive Tests:
    - `.claude/knowledge/11_risk_management/_chapter_overviews.md` exists with a top-of-file CHAPTER_OVERVIEW_MAP_V1 JSON block declaring `schema_version`, `subcorpus: "11_risk_management"`, `chapters[]` (4 entries, each with `n`, `title`, `cards[]`), `preface_cards`, `closing_cards`, `out_of_scope[]`, `allow_duplicate_card_coverage`.
    - All 22-24 `rm-*` card basenames covered across the 4 chapter `cards[]` lists with TRANS-002 explicit-map per-card identity coverage.
    - File body contains 4 per-chapter overview sections (one per declared chapter) each carrying topic-paragraph correspondence to the cards in its chapter's `cards[]` list.
    - `python scripts/kb/lint_cards.py --check-trans` exits 0 (TRANS-001 and TRANS-002-EXPLICIT-MAP both pass).
  - Negative Tests:
    - A card listed in `cards[]` that does not exist on disk fires TRANS-002 missing-card diagnostic.
    - Two chapters with the same `n` fire TRANS-002 duplicate-chapter-number.
    - A card appearing in two chapters' `cards[]` without `allow_duplicate_card_coverage: true` fires TRANS-002 duplicate-card-coverage.
    - The JSON block missing any required key (`schema_version`, `subcorpus`, `chapters`, `preface_cards`, `closing_cards`, `out_of_scope`, `allow_duplicate_card_coverage`) fires TRANS-002 missing-key.

- AC-16: Manifest scaling smoke test extension
  - Positive Tests:
    - `scripts/kb/smoke_manifest_scaling.py` extends `MIN_CARDS = 192` → `214` (192 + 22 floor) and adds 10 risk-required FTS5 predicates: `VaR`, `expected shortfall`, `backtesting`, `coherent risk`, `stress test`, `scenario analysis`, `hazard rate`, `default probability`, `value-added`, `active return`. Predicates are empirically validated against the authored card text before being added (avoiding the Round-15 wording-mismatch failure mode).
    - Each predicate query returns at least one hit from subcorpus 11 after Batch 3 closes.
    - Median latency per query under the DEC-14 50 ms target.
    - Negative-test enforcement: any required-kind predicate missing its expected 11 hit fails the script with non-zero exit.
  - Negative Tests:
    - Setting `MIN_CARDS = 200` (below 214) is rejected by the smoke test if 11 cards push the manifest above 200.
    - A predicate (e.g., `Conditional Value-at-Risk` instead of `expected shortfall`) that does not appear in the authored 11 cards' text returns zero hits and fails the script.

- AC-17: Closure docs — INDEX / STATUS / README / CLAUDE / notes-ledger updates
  - Positive Tests:
    - `.claude/knowledge/INDEX.md` row for `11_risk_management/` updated from `empty | 0` to `**complete** | **22-24**` with the closure note "v11 closure" and the McNeil primary anchor + Crepey supporting + CFA L1 Vol.6 risk-readings + notes pp.81-88 sources listed.
    - `.claude/knowledge/INDEX.md` "All 8 closed-vertical subcorpora" wording (line ~101) updated to "All 10 closed-vertical subcorpora" (jumping from the post-v10 stale "8" through "9" to the v11-closure value "10"; verify the exact source-line wording at edit time).
    - `STATUS.md` active-milestone block bumped to "**ten Codex-verified-complete verticals**" (01/02/03/05/06/07/08/09/11/17 = 218-220 cards in aggregate FTS5 manifest) with the v11 closure summary; named follow-on plans bump to v12 = Behavioral Finance (subcorpus 10), Aggregate-HTML-Book-Bundle.
    - `README.md` Status section updated to "**ten Codex-verified-complete verticals**" mirroring STATUS.md.
    - `CLAUDE.md` "Current state" line updated to "ten Codex-verified-complete verticals" with subcorpus 11 closure note.
    - `.claude/knowledge/_cfa_note_2_chapter_ledger.md` line 18 `subcorpora` list updated from `01, 03, 04, 05, 06, 07, 09, 11` to `01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 17` to match the current matrix row for `notes/CFA_note_2.ocr.pdf`.
  - Negative Tests:
    - Any of the 5 doc-update sites left at pre-v11 wording is rejected by Codex final review.
    - `STATUS.md` claiming "eleven Codex-verified-complete verticals" without v12 closure is rejected.

- AC-18: Track B hygiene — fix Crepey/11 mismatch and notes-ledger sync (line ~101 wording transition owned by AC-17)
  - Positive Tests:
    - INDEX.md line ~23 (the 11 row) lists `McNeil_Frey_Embrechts_QRM.pdf` AND `Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf` AND `CFA L1 Vol.6` AND `notes/CFA_note_2.ocr.pdf` Ch.11 as 11 anchors; consistent with the matrix `subcorpora` extensions in AC-1.
    - Notes-ledger intro line 18 matches the matrix `subcorpora` list `01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 17` exactly.
    - Note: the INDEX.md line ~101 "8 closed-vertical" → "10 closed-vertical" wording transition is OUT OF SCOPE for AC-18 and is handled exclusively by AC-17 task17 at v11 closure time (mirroring the v10 plan's direct "7" → "9" jump pattern without an intermediate state).
  - Negative Tests:
    - INDEX.md continuing to claim Crepey as 11-relevant while matrix Crepey row still says `06` only fires SCOPE-INDEX-MATRIX mismatch flagged by Codex review.
    - The 2 hygiene sites in scope (INDEX line ~23 + notes-ledger line 18) left at pre-v11 state are rejected by Codex final review.

- AC-19: Track C1 backfill — author `_chapter_overviews.md` with `CHAPTER_OVERVIEW_MAP_V1` for 05/06/07/09
  - Positive Tests:
    - `.claude/knowledge/05_equity/_chapter_overviews.md` exists with top-of-file CHAPTER_OVERVIEW_MAP_V1 JSON block declaring `subcorpus: "05_equity"`, `chapters[]` matching `volumes/cfa-quick-read-equity-volume-outline.md` chapter structure, with all 24 `eq-*` card basenames covered across the chapter `cards[]` lists.
    - `.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md` exists with `subcorpus: "06_fixed_income_and_credit"`, all 22 `fi-*` card basenames covered.
    - `.claude/knowledge/07_derivatives_and_volatility/_chapter_overviews.md` exists with `subcorpus: "07_derivatives_and_volatility"`, all 20 `deriv-*` card basenames covered.
    - `.claude/knowledge/09_portfolio_management_and_asset_pricing/_chapter_overviews.md` exists with `subcorpus: "09_portfolio_management_and_asset_pricing"`, all 24 `pm-*` card basenames covered.
    - Each new file passes `python scripts/kb/lint_cards.py --check-trans` (TRANS-002-EXPLICIT-MAP per-card identity coverage).
    - Each file's chapter structure aligns with its corresponding `volumes/<topic>-volume-draft.md` chapter structure (so the future Aggregate-HTML plan can render books without further authoring).
  - Negative Tests:
    - A card in an `cards[]` list that does not exist on disk fires TRANS-002 missing-card.
    - A card in a vertical's directory not appearing in any chapter `cards[]` fires TRANS-002 per-card identity coverage gap.
    - Two chapters with the same `n` fire TRANS-002 duplicate-chapter-number.
    - The 4 files asserting `subcorpus: "<wrong-topic>"` in their JSON block fires TRANS-002 subcorpus-mismatch.

- AC-20: Closure-time future-11 link rewrites + final Codex review
  - Positive Tests:
    - The 5 substantive content-card future-11 deferral rewrites (in `05_equity/eq-intrinsic-value.md`, `09_portfolio_management_and_asset_pricing/pm-return-and-risk-fundamentals.md`, `09.../pm-systematic-vs-idiosyncratic-risk.md`, `09.../pm-tracking-error-and-active-risk.md`, `09.../pm-efficient-markets-and-anomalies.md`) replace each `(deferred to future-11)` token with an explicit cross-link to the appropriate authored `rm-*` card via a `[rm-...](../11_risk_management/rm-....md)` markdown link, mirroring the v10 AC-11 pattern at `05_equity/eq-cyclicality-and-cycle-adjustment.md` line 11.
    - The ~10 infrastructure-doc future-11 references in `_style_guide.md` / `_dependency_order.md` / `_source_role_map.md` files across 05/09/01/03 are either rewritten to cross-link or retained as "closed via v11; see `.claude/knowledge/11_risk_management/`" annotations.
    - Rewrites land AFTER Batch 3 (AC-11) closes (so all target `rm-*` cards exist on disk before cross-links are authored).
    - `python scripts/kb/lint_cards.py` exits 0 across the whole repo after rewrites (no broken anchored-card-links per DENS-001 transitive-evidence layer).
    - Final cross-vertical Codex review of the full 218-220 card manifest + 10 closed verticals + v11 deliverables returns AGREE/COMPLETE.
  - Negative Tests:
    - A rewrite landing before Batch 3 closes (so the target `rm-*` card does not exist on disk) fires DENS-001 unresolvable-anchored-link.
    - A `future-11` token surviving in any content card or infra doc after AC-20 closes is rejected by Codex final review.
    - A Codex final-review verdict of DISAGREE blocks v11 plan closure.

## Path Boundaries

Path boundaries define the acceptable range of implementation quality and choices.

### Upper Bound (Maximum Acceptable Scope)
The implementation lands **24 cards** under `.claude/knowledge/11_risk_management/` across 4 dependency-clean batches (Foundations 6 + Notes 5 + Market 6 + Credit-Operational 7); per-11 FM006 stance branch in both `lint_cards.py` and `build_manifest.py` with 14+ fixtures; per-card source-role map with extracted CFA L1 Vol.6 risk-reading table + McNeil chapter index + notes Ch.11 page-span map + cross-vertical boundary notes for every card; dependency-order DAG with bidirectional consistency; 5 risk-specific diagram primitives (var-tail-and-es, pl-distribution-decomposition, scenario-pyramid, risk-aggregation-tree, backtest-failure-cones) each with ≥1 instantiation; full per-11 style guide with 5+ rules including PROHIBITED-PATTERNS / SOURCE-ROLE-POLICY / BOUNDARY-DISCIPLINE / DIAGRAM-INTERPRETATION / SYMBOLIC-FORMULAS-ONLY; `understanding-risk-management/SKILL.md` with all 24 cards + 11-vertical boundary routing + 15+ risk-specific trigger keywords; meta-router updated; 4-chapter volume outline + 80-110 KB volume draft with TRANS-001 backing-card links and Layer-9 paragraph/source alignment; v11 `_chapter_overviews.md` with CHAPTER_OVERVIEW_MAP_V1 explicit-map; manifest smoke test extended to `MIN_CARDS = 216` with 10 risk-required predicates; all 5 closure-doc updates (INDEX / STATUS / README / CLAUDE / notes-ledger); Track B Crepey/11 matrix extension + CFA combined-PDF subcorpora extension + INDEX stale-wording fix; Track C1 backfill of 4 `_chapter_overviews.md` files for 05/06/07/09 with full CHAPTER_OVERVIEW_MAP_V1 blocks at the 02/08 density (~250-350 LOC each); 5 substantive content-card future-11 rewrites + ~10 infra-doc rewrites; final Codex review AGREE/COMPLETE.

### Lower Bound (Minimum Acceptable Scope)
The implementation lands **22 cards** under `.claude/knowledge/11_risk_management/` across 4 dependency-clean batches (Foundations 5 + Notes 5 + Market 5 + Credit-Operational 7, OR any 22-card distribution honoring the per-batch lower bounds); per-11 FM006 stance branch in both validators with 10 fixtures; per-card source-role map covering all 22 cards; dependency-order DAG; 4 diagram primitives with ≥1 instantiation each; per-11 style guide with the 5 required rules; SKILL router + meta-router update; 4-chapter volume outline + volume draft 80+ KB with citation discipline; v11 `_chapter_overviews.md` with CHAPTER_OVERVIEW_MAP_V1 block; manifest smoke test `MIN_CARDS = 214` with the 10 risk-required predicates; all 5 closure-doc updates; Track B all 3 hygiene fixes; Track C1 backfill of all 4 `_chapter_overviews.md` files (chapter `cards[]` lists complete; chapter overview prose at minimum-viable density); 5 substantive content-card future-11 rewrites; final Codex review AGREE/COMPLETE.

### Allowed Choices
- **Can use**: McNeil-Frey-Embrechts QRM 2015 Revised exclusively for `primary-mcneil` cards; CFA L1 combined PDF Vol.6 risk-related readings for `primary-cfa` cards; notes/CFA_note_2.ocr.pdf pp.81-88 for `primary-cfa-notes` cards; Crepey/Bielecki/Brigo Counterparty-Risk-and-Funding as Supporting source for portfolio-aggregation cards (citation authorized via matrix extension; primary stance NOT admitted); existing diagram-primitive registry pattern; existing `_chapter_overviews.md` CHAPTER_OVERVIEW_MAP_V1 schema for both v11 own overviews and Track C1 backfill; Python stdlib + existing humanize plugin tooling (`/humanize:ask-codex` for Codex calibration rounds and final review); existing `scripts/kb/lint_cards.py`, `scripts/kb/build_manifest.py`, `scripts/kb/check_volume_citations.py`, `scripts/kb/check_source_matrix.py`, `tools/audit_pdf_quality.py` gate suite.
- **Cannot use**: McNeil-Frey-Embrechts 2005 1ed (not in matrix; DEC-5 exclusive); EPUB sources (DEC-2 EPUB-blacklist); image-based diagrams (Critical Rule 3 — ASCII only); worked numerical examples (Critical Rule 1); `Source Stance: primary-crepey` (Crepey is supporting-only per the resolved per-11 stance vocabulary); CFA L2 / L3 supporting authorization (matrix `subcorpora: 13, 15, 16` only); new gate tooling beyond the per-11 FM006 branch + fixture additions in `lint_cards.py` and `build_manifest.py` (per the v3-onward "no new gate tooling" minimal-extension constraint); 5-chapter volume-draft split unless Batch 2 grows beyond 6 cards (in which case in-loop DEC re-resolution required); cross-vertical card authoring beyond v11 + Track C1 chapter-overview backfill (no rewriting closed verticals' card bodies except for the 5 future-11 deferral rewrites in AC-20).

> **Note on Deterministic Designs**: This plan is highly deterministic following the v5 FRA / v10 Econ template. The per-11 FM006 stance vocabulary (`{primary-cfa, primary-mcneil, primary-cfa-notes}`), the 4-batch structure with the 5 pre-mapped notes cards as Batch 1, the 4-chapter volume layout, the McNeil 2015 Revised exclusive edition, and the Crepey-supporting-only policy are all fixed per resolved DECs. The 22-24 card band is the only material variable; the natural per-batch sums (5+5+5+7 to 6+5+6+7) constrain it tightly.

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

```
M0 Preflight
  ├─ AC-1 source-matrix authorization (extend CFA combined-PDF + Crepey subcorpora cells; verify McNeil row)
  ├─ AC-2 per-11 FM006 branches in lint_cards.py + build_manifest.py (mirror per-03 v5 branch with s/penman/mcneil/)
  ├─ AC-3 fixtures (3 positive + 7 negative + 4 mirror)
  └─ AC-18 Track B hygiene (Crepey/CFA matrix consistency)

M1 Planning artifacts
  ├─ AC-4 _source_role_map.md (extract CFA L1 Vol.6 risk readings via pdftotext; map McNeil chapters; pre-map notes Ch.11)
  ├─ AC-5 _dependency_order.md (22-24 cards in 4 batches; topological DAG)
  ├─ AC-6 _diagram_primitives.md (4-5 risk primitives, zero-collision audit)
  └─ AC-7 _style_guide.md (5 rules including BOUNDARY-DISCIPLINE against 06/09/02/17)

M2 Card authoring (4 batches with Codex calibration after each)
  ├─ AC-8 Batch 0 Foundations (5-6 cards on axioms + taxonomy)
  ├─ AC-9 Batch 1 Notes (5 pre-mapped cards + boundary notes for 02/09 overlaps)
  ├─ AC-10 Batch 2 Market (5-6 cards on VaR/ES/scenario/stress, McNeil Ch.2/7-9)
  └─ AC-11 Batch 3 Credit-Operational (5-7 cards, McNeil Ch.10-13, Crepey supporting; ≥2 ops cards)

M3 Closure deliverables
  ├─ AC-12 SKILL router + meta-router promotion
  ├─ AC-13 volume outline (4 chapters, topological check)
  ├─ AC-14 volume draft (80-110 KB, citation discipline, no worked examples)
  └─ AC-15 _chapter_overviews.md with CHAPTER_OVERVIEW_MAP_V1 explicit-map

M4 Manifest, docs, Track C1
  ├─ AC-16 smoke test extension (MIN_CARDS = 214 + 10 risk predicates)
  ├─ AC-17 INDEX/STATUS/README/CLAUDE/notes-ledger updates
  └─ AC-19 Track C1 backfill (4 _chapter_overviews.md files for 05/06/07/09)

M5 Cross-vertical close + final review
  ├─ AC-20 future-11 link rewrites (after Batch 3 + AC-15 complete)
  └─ AC-20 final Codex review AGREE/COMPLETE
```

### Relevant References
- `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` — v5 FRA bi-anchor pattern template (the direct mirror for v11)
- `.claude/knowledge/02_economics/_source_role_map.md` — v10 Econ tri-anchor extension pattern (reading-table preamble + per-card table)
- `scripts/kb/lint_cards.py` per-stance FM006 chain (per-03 branch is the template to mirror for per-11)
- `scripts/kb/lint_cards.py` per-02 FM006 branch (multi-anchor stance enforcement template)
- `scripts/kb/build_manifest.py` per-05 FM006 mirror pattern (defense-in-depth template)
- `scripts/kb/lint_cards.py` PDF path constants (where `MCNEIL_PDF` lands)
- `scripts/kb/lint_cards.py` `_ROLE_MAP_ACTIVATED_SUBCORPORA` — add `"11_risk_management": "rm"` entry
- `.claude/knowledge/02_economics/_chapter_overviews.md` — CHAPTER_OVERVIEW_MAP_V1 schema template (the 293-line v10 instance) for both v11 own overviews (AC-15) and Track C1 backfill (AC-19)
- `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` — second CHAPTER_OVERVIEW_MAP_V1 example (385 lines) for cross-validation of the schema
- `scripts/kb/lint_cards.py` TRANS-002-EXPLICIT-MAP diagnostic (added in v9; 6 sub-checks: required-keys / unique-chapter-numbers / no-within-chapter-duplicates / no-missing-cards / per-chapter-paragraph-match / per-card-identity-coverage)
- `scripts/kb/build_html_volumes.py` — already parameterized; consumes CHAPTER_OVERVIEW_MAP_V1 from any subcorpus (relevant for the follow-on Aggregate-HTML plan, NOT v11 itself)
- `scripts/kb/smoke_manifest_scaling.py` — smoke test driver; extend `MIN_CARDS` and add `rm_required` query kind
- `plans/cfa-quick-read-kb-plan-v5.md` AC-67..AC-83 — v5 FRA AC template (the 17-AC structure to mirror for v11's 20 ACs)
- `plans/cfa-quick-read-kb-plan-v10.md` AC-11 + `05_equity/eq-cyclicality-and-cycle-adjustment.md` line 11 — concrete future-XX rewrite template (the exact pattern AC-20 replicates 5×)
- `notes/CFA_note_2.ocr.pdf` pp.81-88 — Batch 1 spine
- `_corpus_planning/05_source_matrix.md` lines 168, 172, 183 — CFA combined-PDF row, Crepey row, McNeil row (AC-1 edit targets)
- `.claude/knowledge/_cfa_note_2_chapter_ledger.md` Ch.11 entry (line 44) — Batch 1 card-basename source of truth
- `.humanize/bitlesson.md` lessons `BL-20260504-marker-resolution-check` (DENS-001 / resolver discipline), `BL-20260505-stance-enum-vs-plan-vocabulary` (parallel enum extension), `BL-20260505-volume-topological-order` (`--check-outline-topological` enforcement)

## Dependencies and Sequence

### Milestones

1. **M0 Preflight**: AC-1, AC-2, AC-3, AC-18 (Track B done early so per-11 cards never lint-fail on matrix authorization gaps; doc-hygiene riding the matrix edit minimizes context-switching).
   - Phase A: AC-1 matrix authorization (CFA combined-PDF row + Crepey row + McNeil row verification).
   - Phase B: AC-2 per-11 FM006 branches in `lint_cards.py` + `build_manifest.py` + `MCNEIL_PDF` constant + `_ROLE_MAP_ACTIVATED_SUBCORPORA` extension.
   - Phase C: AC-3 fixtures (10 positive/negative + 4 mirror) → `pytest scripts/kb/tests/` exits 0.
   - Phase D: AC-18 Track B INDEX line ~23 11-row anchors + notes-ledger line 18 sync (INDEX line ~101 wording transition is deferred to AC-17 task17 at M4 Phase B).

2. **M1 Planning artifacts**: AC-4, AC-5, AC-6, AC-7 (gate authoring scaffolding before cards land).
   - Phase A: AC-4 `_source_role_map.md` (pdftotext extraction of CFA L1 Vol.6 risk readings + McNeil chapter index + notes Ch.11 page map + 22-24 per-card rows).
   - Phase B: AC-5 `_dependency_order.md` (22-24 cards in 4 batches, topological DAG, all Batch 0 `prerequisite: none`).
   - Phase C: AC-6 `_diagram_primitives.md` (4-5 risk primitives, collision-checked against 51 existing).
   - Phase D: AC-7 `_style_guide.md` (5 rules including SOURCE-ROLE-POLICY explicitly stating Crepey-supporting-only, BOUNDARY-DISCIPLINE against 06/07/09/17/02).

3. **M2 Card authoring** (4 batches with per-batch Codex calibration; each batch blocks the next).
   - Phase A: AC-8 Batch 0 Foundations (5-6 cards on axioms + coherent + VaR/ES taxonomy + sensitivity vs simulation + risk types) → Codex calibration AGREE.
   - Phase B: AC-9 Batch 1 Notes-anchored mechanics (5 pre-mapped cards) → Codex calibration AGREE; resolves the `rm-real-rate-policy-rate-notes` and `rm-value-added-active-return` boundary audit.
   - Phase C: AC-10 Batch 2 Market-risk depth (5-6 cards on parametric/historical/MC VaR + ES + scenario + stress, McNeil Ch.2/7-9) → Codex calibration AGREE.
   - Phase D: AC-11 Batch 3 Credit + operational extension (5-7 cards on credit-VaR + portfolio XVA aggregation with Crepey supporting + operational risk + firm-wide aggregation, McNeil Ch.10-13; with ≥2 operational-risk cards per AC-11) → Codex calibration AGREE.

4. **M3 Closure deliverables**: AC-12, AC-13, AC-14, AC-15 (after all 22-24 cards exist on disk).
   - Phase A: AC-12 SKILL router + meta-router promotion + `--check-skills` passes.
   - Phase B: AC-13 volume outline (4 chapters, topological check passes via `--check-outline-topological`).
   - Phase C: AC-14 volume draft (80-110 KB, citation discipline, no worked examples).
   - Phase D: AC-15 `_chapter_overviews.md` with CHAPTER_OVERVIEW_MAP_V1 explicit-map block → TRANS-002 passes.

5. **M4 Manifest, docs, Track C1**: AC-16, AC-17, AC-19 (parallel-safe after M3 closes; Track C1 has zero dependency on v11 card content).
   - Phase A: AC-16 manifest smoke test extension (`MIN_CARDS = 214` + 10 risk predicates empirically validated against authored card text).
   - Phase B: AC-17 INDEX / STATUS / README / CLAUDE / notes-ledger doc updates.
   - Phase C: AC-19 Track C1 backfill of 4 `_chapter_overviews.md` files for 05/06/07/09 (each with CHAPTER_OVERVIEW_MAP_V1 block; TRANS-002 passes on each).

6. **M5 Cross-vertical close + final review**: AC-20 (must run AFTER M3 + M4 so rewrites land against existing target `rm-*` cards).
   - Phase A: 5 substantive content-card future-11 deferral rewrites in `05_equity/eq-intrinsic-value.md` + 4 `09_portfolio_management_and_asset_pricing/pm-*` cards (cross-link to authored `rm-*` cards via markdown links).
   - Phase B: ~10 infrastructure-doc future-11 references rewritten or annotated.
   - Phase C: Final Codex cross-vertical review of the full 218-220 card manifest + all 10 closed verticals + v11 deliverables + Track B/C1 → AGREE/COMPLETE verdict.

## Task Breakdown

Each task must include exactly one routing tag:
- `coding`: implemented by Claude
- `analyze`: executed via Codex (`/humanize:ask-codex`)

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|-----------|
| task1a | Extend CFA combined-PDF matrix row `subcorpora` cell to add `11`; extend Crepey row from `06` to `06, 11`; verify McNeil row | AC-1 | coding | - |
| task1b | Run `python tools/audit_pdf_quality.py 11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf` to confirm GOOD rating; run `python scripts/kb/check_source_matrix.py` to confirm matrix integrity | AC-1 | coding | task1a |
| task2a | Add `MCNEIL_PDF` constant + per-11 FM006 branch in `scripts/kb/lint_cards.py` (mirror per-03 branch with s/penman/mcneil/); add `"11_risk_management": "rm"` to `_ROLE_MAP_ACTIVATED_SUBCORPORA`; add `primary-mcneil` to global `ALLOWED_SOURCE_STANCE` | AC-2 | coding | task1b |
| task2b | Add parallel per-11 FM006 branch in `scripts/kb/build_manifest.py` (defense-in-depth mirror); add `primary-mcneil` to its `ALLOWED_SOURCE_STANCE` | AC-2 | coding | task2a |
| task3 | Add 10+ pytest fixtures in `scripts/kb/tests/test_lint_cards_fixtures/` (3 positive admissions + 7 negative rejections) + 4 mirror fixtures in `scripts/kb/tests/test_build_manifest.py`; run `pytest scripts/kb/tests/ tools/tests/` to confirm exit 0 | AC-3 | coding | task2b |
| task18 | Track B hygiene: fix INDEX.md line ~23 (11 row anchors consistent with matrix) and notes-ledger line 18 sync (`01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 17`). The INDEX.md line ~101 "8 closed-vertical" → "10 closed-vertical" wording transition is owned by task17 (AC-17 closure-doc updates) and is NOT touched here, since the v11 plan promotes the count directly from "8" to "10" at closure time (mirroring the v10 plan's "7" → "9" jump pattern). | AC-18 | coding | task1a |
| task4a | Extract CFA L1 Vol.6 risk-relevant reading-table via `pdftotext -layout` of the combined PDF TOC; identify Vol.6 readings covering risk objectives / risk tolerance / risk-adjusted performance | AC-4 | analyze | task3 |
| task4b | Author `.claude/knowledge/11_risk_management/_source_role_map.md` with per-11 stance vocabulary preamble + CFA reading-table + McNeil chapter index + notes Ch.11 pre-map + 22-24 per-card rows | AC-4 | coding | task4a |
| task5 | Author `.claude/knowledge/11_risk_management/_dependency_order.md` with 22-24 cards in 4 batches; verify topological DAG | AC-5 | coding | task4b |
| task6a | Audit candidate primitive names against the 51-primitive registry across 01/02/03/05/06/07/08/09/17 `_diagram_primitives.md` files; confirm zero collision | AC-6 | analyze | task5 |
| task6b | Author `.claude/knowledge/11_risk_management/_diagram_primitives.md` with 4-5 risk primitives (collision-checked, ≤80 cols, SHA256-stable) | AC-6 | coding | task6a |
| task7 | Author `.claude/knowledge/11_risk_management/_style_guide.md` extending `_style_guide_common.md` with 5 per-11 rules (SYMBOLIC-FORMULAS-ONLY, PROHIBITED-PATTERNS, SOURCE-ROLE-POLICY, BOUNDARY-DISCIPLINE, DIAGRAM-INTERPRETATION) | AC-7 | coding | task6b |
| task8a | Author Batch 0 Foundations cards (5-6 cards on risk axioms, coherent risk measures, VaR/ES taxonomy, sensitivity-vs-simulation classification, risk-type taxonomy); each with mandatory frontmatter + 1+ diagram instantiation + symbolic-only mathematics | AC-8 | coding | task7 |
| task8b | Run Codex calibration round on Batch 0 via `/humanize:ask-codex`; revise per REQUIRED_CHANGES until verdict AGREE or AGREE_WITH_CHANGES_APPLIED | AC-8 | analyze | task8a |
| task9a | Author Batch 1 Notes-anchored cards (5 cards from notes ledger Ch.11 pre-map); verify each anchor span lies within pp.81-88 and each card's boundary notes explicitly disambiguate 02 economics and 09 PM overlaps | AC-9 | coding | task8b |
| task9b | Run Codex calibration round on Batch 1; revise per REQUIRED_CHANGES until AGREE/AGREE_WITH_CHANGES_APPLIED | AC-9 | analyze | task9a |
| task10a | Author Batch 2 Market-risk cards (5-6 cards on parametric/historical/MC VaR + ES + scenario + stress); each anchored on verified McNeil Ch.2/Ch.7-9 page spans | AC-10 | coding | task9b |
| task10b | Run Codex calibration round on Batch 2; revise per REQUIRED_CHANGES until AGREE/AGREE_WITH_CHANGES_APPLIED | AC-10 | analyze | task10a |
| task11a | Author Batch 3 Credit-Operational cards (5-7 cards on credit-VaR + operational + portfolio XVA aggregation + firm-wide aggregation, with at least 2 cards explicitly covering operational risk topics per AC-11); Crepey appears as Supporting source for portfolio-XVA-aggregation cards (never as Primary) | AC-11 | coding | task10b |
| task11b | Run Codex calibration round on Batch 3; revise per REQUIRED_CHANGES until AGREE/AGREE_WITH_CHANGES_APPLIED | AC-11 | analyze | task11a |
| task12 | Author `.claude/skills/understanding-risk-management/SKILL.md` listing all 22-24 cards + 15+ trigger keywords + 11-vertical boundary routing (against 04/06/07/09/10/12/13/14/15/16/17); update `.claude/skills/navigating-cfa-kb/SKILL.md` meta-router; verify `--check-skills` exits 0 | AC-12 | coding | task11b |
| task13 | Author `volumes/cfa-quick-read-risk-management-volume-outline.md` with 4 chapters mapping every authored card; verify `--check-outline` and `--check-outline-topological` both exit 0 | AC-13 | coding | task12 |
| task14 | Author `volumes/rm-volume-draft.md` (80-110 KB, 4 chapters, citation-disciplined, no worked examples); verify `check_volume_citations.py` and `--check-document --strict` both exit 0 | AC-14 | coding | task13 |
| task15 | Author `.claude/knowledge/11_risk_management/_chapter_overviews.md` with CHAPTER_OVERVIEW_MAP_V1 JSON block covering all 22-24 cards across 4 chapters; verify `--check-trans` exits 0 | AC-15 | coding | task14 |
| task16a | Audit authored card text empirically to confirm the 10 candidate risk-required FTS5 predicates appear at least once each in the 11 cards (avoid Round-15 wording-mismatch failure mode) | AC-16 | analyze | task15 |
| task16b | Extend `scripts/kb/smoke_manifest_scaling.py` with `MIN_CARDS = 214` and 10 `rm_required` FTS5 predicates; verify all queries return ≥1 expected-subcorpus hit and median latency under 50 ms | AC-16 | coding | task16a |
| task17 | Update INDEX.md (line ~23 11 row + line ~101 "10 closed-vertical"), STATUS.md, README.md, CLAUDE.md, and notes-ledger line 18 sync | AC-17 | coding | task16b |
| task19a | Audit each of `volumes/equity-volume-draft.md`, `volumes/fi-volume-draft.md`, `volumes/derivatives-volume-draft.md`, `volumes/pm-volume-draft.md` to extract chapter structure and verify card-basename coverage matches the corresponding subcorpus directory | AC-19 | analyze | task17 |
| task19b | Author `.claude/knowledge/05_equity/_chapter_overviews.md` with CHAPTER_OVERVIEW_MAP_V1 block covering all 24 eq-* cards across the equity volume's chapter structure | AC-19 | coding | task19a |
| task19c | Author `.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md` covering all 22 fi-* cards | AC-19 | coding | task19a |
| task19d | Author `.claude/knowledge/07_derivatives_and_volatility/_chapter_overviews.md` covering all 20 deriv-* cards | AC-19 | coding | task19a |
| task19e | Author `.claude/knowledge/09_portfolio_management_and_asset_pricing/_chapter_overviews.md` covering all 24 pm-* cards | AC-19 | coding | task19a |
| task19f | Run `python scripts/kb/lint_cards.py --check-trans` across the whole repo; verify TRANS-002-EXPLICIT-MAP passes for all 4 new files plus v11 own overviews | AC-19 | coding | task19b, task19c, task19d, task19e |
| task20a | Author rewrites of the 5 substantive content-card future-11 deferrals in `05_equity/eq-intrinsic-value.md` and the 4 `09_portfolio_management_and_asset_pricing/pm-*` cards; each cross-links to the appropriate authored `rm-*` card | AC-20 | coding | task15 |
| task20b | Author rewrites or annotations of the ~10 infrastructure-doc future-11 references across 01/03/05/09 `_style_guide.md` / `_dependency_order.md` / `_source_role_map.md` files | AC-20 | coding | task20a |
| task20c | Run `python scripts/kb/lint_cards.py` across whole repo + `python scripts/kb/build_manifest.py --retraction-check`; verify no broken cross-links and manifest publishes cleanly | AC-20 | coding | task20b |
| task20d | Run final Codex cross-vertical review of the full 218-220 card manifest + 10 closed verticals + v11 deliverables + Track B/C1; iterate until AGREE/COMPLETE | AC-20 | analyze | task20c |

## Claude-Codex Deliberation

### Agreements
- v11 Risk Management is unambiguously the next vertical (per STATUS.md DEC-1 of v10 and Codex's independent gap audit verdict AGREE).
- Faithful-FRA-Mirror Hybrid is the primary direction (highest evidence density; doubly-closed v5+v6 precedent; mechanical FM006 extension).
- McNeil-Frey-Embrechts QRM 2015 Revised is the McNeil-cohort primary anchor (matrix row 183 confirmed; SHA-registered; audit GOOD 2220.8 cpp).
- Notes ledger Ch.11 pre-maps 5 Batch 1 cards with deterministic basenames — no naming ambiguity.
- 4-chapter volume layout (Foundations / Market / Credit / Operational) matches resolved DEC-4 and aligns with v10 Econ 4-chapter precedent at 5-6 cards/chapter density.
- Track B Crepey/11 matrix extension + INDEX/notes-ledger doc-hygiene fixes are bundled into M0 alongside source-matrix authorization (low-cost coupling).
- Track C1 backfill of 4 `_chapter_overviews.md` files for 05/06/07/09 lands in M4 (after v11 card content closes; zero dependency on v11 content).
- AC-20 future-11 rewrites MUST land after Batch 3 (M2 Phase D) and `_chapter_overviews.md` (M3 Phase D) to avoid broken-link churn.
- Per-batch Codex calibration is closure-blocking for each batch (mirroring v5/v10 pattern).

### Resolved Disagreements
- **Crepey stance vocabulary (raised by Codex in first-pass analysis)**: Claude initial proposal `{primary-cfa, primary-mcneil, primary-cfa-notes}` admitting Crepey as supporting-only; Codex first-pass asked whether `primary-crepey` should be admitted for portfolio-XVA cards. **Resolution: keep Crepey supporting-only** in v11 stance vocabulary; rationale: McNeil Ch.13 covers integrated firm-wide risk aggregation natively, so portfolio-XVA cards can declare `primary-mcneil` with Crepey in `Supporting sources:` for XVA-specific page-span citations. Admitting `primary-crepey` would inflate the per-11 FM006 surface (and increase stance-vocabulary maintenance burden) without unlocking content McNeil doesn't already cover. This is documented in AC-2 negative test + AC-7 SOURCE-ROLE-POLICY.
- **Track C1 closure-blocking status (raised by Codex first-pass)**: Claude initial proposal kept C1 as a regular M4 milestone (parallel-safe); Codex asked whether C1 should be closure-blocking for v11. **Resolution: C1 IS closure-blocking** per AC-19; rationale: resolved DEC-1 explicitly chose A+B+C1 over A+B-only; if C1 were not closure-blocking, the practical effect would be A+B-only at v11 close (and C1 would slip indefinitely). C1 is sized at ~1000 LOC across 4 files; this is achievable within v11's expected 7-10 round closure timeline.
- **Operational risk depth in Batch 3 (raised by Codex first-pass)**: Codex asked whether operational risk gets its own chapter or just a capstone card if McNeil support is thinner. **Resolution: Operational risk gets a dedicated chapter (Chapter 4)** per DEC-4; Batch 3 includes 2-3 operational-risk cards minimum (operational risk basics, integrated firm-wide risk aggregation, portfolio-XVA-as-operational-overlay). If McNeil Ch.13 yields thinner content than expected at AC-1 source-span audit, the in-loop fallback is to relabel Chapter 4 "Credit and Operational Extension" and merge the lighter operational content with credit; this remains a 4-chapter layout.
- **Smoke-test predicate empirical validation (raised by Codex first-pass)**: Codex pointed out predicates like `hazard rate` and `default probability` may miss if Batch 3 uses different wording (Round-15 BL-20260504-marker-resolution-check pattern). **Resolution: AC-16 sub-divided into task16a (empirical audit of authored card text against the 10 candidate predicates) + task16b (extension only after empirical confirmation)**; if a predicate doesn't appear in card text, it's replaced with an alternative wording from the card surface rather than being added speculatively.
- **`tools/audit_pdf_quality.py` vs `scripts/kb/audit_pdf_quality.py` path (raised by Codex first-pass)**: Codex caught a path error in the draft. **Resolution: AC-1 names the correct path `tools/audit_pdf_quality.py`** (this is the path that exists in the repo per `ls tools/` confirmation).
- **Batch 3 cardinality inconsistency (raised by Codex convergence round 1)**: AC-5 and AC-11 said "5-6 cards" while Path Boundaries upper said `6+5+6+7=24` and lower said `5+5+5+7=22` (i.e., Batch 3 = 7 in both bounds). **Resolution: harmonize Batch 3 to 5-7 cards** in AC-5 and AC-11; the Path Boundary distribution sums stay (5+5+5+7=22 lower; 6+5+6+7=24 upper), with the per-batch ranges 5-6 / 5 / 5-6 / 5-7 satisfying both bounds.
- **Operational-risk subset enforcement (raised by Codex convergence round 1)**: AC-11 did not enforce a minimum operational-risk card count or the Ch.13-thin-content fallback trigger from DEC-NEW-A. **Resolution: AC-11 positive tests add "at least 2 cards (preferably 3) explicitly cover operational risk topics"** with a negative test triggering Codex review if fewer than 2 operational-risk cards land AND no AC-4 source-span audit + AC-13 chapter-relabel fallback was documented. AC-13 positive tests also document the Chapter 4 fallback title transition.
- **task18 / AC-18 closure-state mismatch (raised by Codex convergence round 1)**: task18 said "intermediate state '9 closed-vertical'" while AC-18 required "10 closed-vertical" — contradictory. **Resolution: task18 limits to INDEX line ~23 (11 row anchors) + notes-ledger line 18 sync only**; the line ~101 "8 → 10 closed-vertical" wording transition is owned exclusively by task17 (AC-17), mirroring the v10 plan's direct "7" → "9" jump pattern (no intermediate "9 closed-vertical" state during v11 since v11 itself is the closure event taking 9 to 10).
- **task19f dependency chain (raised by Codex convergence round 1)**: task19f depended only on task19e but verified all 4 Track C1 files. **Resolution: task19f depends on task19b + task19c + task19d + task19e** (all 4 authoring tasks must complete before the cross-cutting lint check runs).
- **AC-12 / AC-14 / AC-19 polish (raised by Codex convergence round 1 as OPTIONAL)**: AC-12 said "10-vertical boundary-routing" but listed 11 targets → corrected to "11-vertical"; AC-14 positive test said `--check-document` while task14 said `--check-document --strict` → both aligned to `--check-document --strict`; DEC-NEW-A fallback details added to AC-13 positive tests (Chapter 4 title transition documentation).

### Convergence Status
- Final Status: `converged` after Phase 5 convergence round 2 (Codex round-1 surfaced 4 REQUIRED_CHANGES + 3 OPTIONAL_IMPROVEMENTS, all 7 applied; Codex round-2 verified resolution and surfaced 2 REQUIRED_CHANGES that were propagation gaps for the Batch 3 "5-7 cards" change in 3 secondary locations (Feasibility Hints tree + M2 Phase D milestone + task11a), all 3 propagation fixes applied + archival note added to the original draft section per round-2 OPTIONAL_IMPROVEMENT; no remaining REQUIRED_CHANGES at convergence-round-2 close).

## Pending User Decisions

- DEC-2-REVIEW: Crepey matrix extension (06 → 06,11) — flagged for later user review by Codex DEC-resolution proxy
  - Claude Position: Extend matrix per resolved DEC-2; v11 Crepey use stays portfolio-aggregation oriented; primary stance NOT admitted (supporting-only).
  - Codex Position: Agreed with extending matrix at DEC resolution but flagged for user confirmation post-plan-generation because the extension changes source scope and authorizes cross-vertical reuse.
  - Tradeoff Summary: Extending matrix preserves INDEX.md's Crepey-for-11 claim and gives v11 cards Crepey as a supporting source for portfolio-XVA aggregation without forcing Crepey-rederivation work. Striking from INDEX would keep matrix scope tighter but eliminate Crepey as a v11 citation option entirely. The resolution is operationally safe (no new content collision with 06), but the user should confirm the boundary at plan-review time.
  - Decision Status: `PENDING` (pre-resolved by Codex proxy per user instruction "let codex help resolve the 5 open DECs"; user confirmation requested before v11 plan execution begins).

- DEC-NEW-A: Operational-risk chapter depth contingency
  - Claude Position: Keep Chapter 4 as "Operational Risk" dedicated chapter with 2-3 cards minimum (Resolved Disagreement above).
  - Codex Position: Acceptable; fallback to "Credit and Operational Extension" merged chapter if McNeil Ch.13 yields thinner content than expected.
  - Tradeoff Summary: A dedicated Chapter 4 mirrors the McNeil Part III structure cleanly but may feel sparse if operational-risk content is thin; a merged "Credit and Operational" chapter is more compact but loses topical separation. The in-loop fallback is built into AC-13 (relabel Chapter 4 if needed; still 4 chapters).
  - Decision Status: `PENDING` (auto-resolved in-loop at AC-1 source-span audit; defaults to dedicated Chapter 4 unless McNeil Ch.13 yields <3 cards-worth of distinct topical content).

- DEC-NEW-B: Notes-card boundary disposition for `rm-real-rate-policy-rate-notes` vs 02 Economics
  - Claude Position: Keep `rm-real-rate-policy-rate-notes` in v11 (Batch 1) with explicit BOUNDARY-DISCIPLINE annotation framing rates as risk inputs only; 02 owns the macroeconomic mechanics derivation.
  - Codex Position: Acceptable but flag for re-audit at AC-9 Batch 1 if notes pp.84-86 content does not clearly frame the rate discussion as risk-management oriented.
  - Tradeoff Summary: Keeping the card in v11 honors the notes-ledger pre-mapping but creates audit-time work to verify the boundary; relocating to 02 (or collapsing into an existing 02 card) would honor the notes content's true topicality but break the ledger pre-mapping.
  - Decision Status: `PENDING` (auto-resolved in-loop at AC-9 task9a notes-audit step; defaults to keeping in v11 with BOUNDARY-DISCIPLINE annotation).

## Implementation Notes

### Code Style Requirements
- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", or similar workflow markers.
- These terms are for plan documentation only, not for the resulting codebase or knowledge-card bodies.
- Knowledge cards use domain-appropriate language: risk-measure axioms, VaR estimator, ES decomposition, etc., not "Batch 0 card", "task8a output", or "AC-8 deliverable".
- Card frontmatter `Use when:` lines describe trigger conditions; they do not reference plan acceptance criteria.
- Volume draft prose uses chapter-narrative-appropriate language; no internal references to ACs, tasks, or milestones.
- Source-role map per-card table rows reference card filenames and PDF page spans only; no AC references in `Reason` column.
- The per-11 FM006 branch in `lint_cards.py` and `build_manifest.py` follows the existing per-subcorpus branch naming convention (e.g., `_check_fm006_per_11` mirroring `_check_fm006_per_03`); branch comments describe the stance vocabulary, not plan ACs.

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

> **Archival note**: The draft below is the pre-resolution input to gen-plan. Some draft prose pre-dates the resolved DECs (e.g., draft Approach Summary says "20-25 cards" / "4-5 chapters" / "Track C1 deferred" / `MIN_CARDS = 212-217`). The authoritative current scope is the structured plan above (22-24 cards, 4 chapters, A+B+C1 with C1 closure-blocking, `MIN_CARDS = 214`); refer to the Resolved Decisions section near the bottom of this draft and the AC-1..AC-20 block above for ground truth. The draft body is preserved verbatim for provenance.



# Tri-Anchor FRA-Mirror Closure For v11 Risk Management

## Original Idea

v11 Risk Management Vertical (subcorpus 11) + targeted cross-vertical infrastructure hygiene — the consensus next stage from Claude's gap analysis and Codex's independent verification (verdict: AGREE on v11 Risk Mgmt next).

## Scope summary

The CFA Quick-Read Series has 9 of 17 verticals closed (196 cards in the aggregate FTS5 manifest). Per STATUS.md's resolved DEC-1 of v10 plan and Codex's independent gap audit, v11 Risk Management is unambiguously the strongest next vertical move because:

1. **Primary anchor on disk**: `11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf` (audit GOOD 2220.8 cpp; SHA-registered; matrix row says `subcorpora: 11`; `primary_or_supporting: primary`; `cfa_relevance_hint: extension`).

2. **Notes ledger pre-mapped 5 cards** in `.claude/knowledge/_cfa_note_2_chapter_ledger.md` Ch.11 (pp.81-88) — VaR, delta-gamma-vega P&L decomposition, backtesting investment strategies, real/policy rate, value-added/active return — anchored on `notes/CFA_note_2.ocr.pdf` (audit GOOD 1683.2 cpp).

3. **Multiple future-11 deferrals** exist from closed verticals: 06 Fixed Income's tracking-error / VaR boundary, 09 PM's portfolio-risk machinery, 17 Ethics' regulatory-capital boundary. These give v11 organic cross-link entry points.

4. **Hybrid-stance pattern is already validated**: v7 QM (notes-only anchor + LOS field), v8 Ethics (CFA-only), v5 FRA bi-anchor (CFA + Penman), v10 Econ tri-anchor (MWG + Romer + CFA + CFA-notes). The v11 plan mirrors v5/v10 with a per-11 FM006 stance branch admitting {primary-cfa, primary-mcneil, primary-cfa-notes} only.

## Three-track design (Codex-validated scoping)

### Track A — v11 Risk Management vertical (primary)

- **Target card count**: 20-25 cards across 4 dependency-clean batches.
  - Batch 0 (Foundations): 5-6 cards on risk-measure axioms, coherent risk measures, VaR vs ES, sensitivity-based vs simulation-based measures, risk taxonomy (market/credit/liquidity/operational).
  - Batch 1 (Notes-anchored mechanics): 5 cards from notes ledger Ch.11 (VaR, delta-gamma-vega P&L, backtesting, real/policy rate, value-added).
  - Batch 2 (Market-risk depth): 4-6 cards on parametric VaR, historical-simulation VaR, Monte Carlo VaR, expected shortfall, scenario analysis, stress testing — anchored on McNeil Ch.2/Ch.7-9.
  - Batch 3 (Credit + operational extension): 4-6 cards on credit-risk metrics (PD/LGD/EAD restated), credit-VaR, operational risk basics, integrated firm-wide risk aggregation — anchored on McNeil Ch.10-13.
- **Per-11 FM006 stance branch**: admits {primary-cfa, primary-mcneil, primary-cfa-notes} only. Mirrors v5 FRA pattern in `scripts/kb/lint_cards.py` + `scripts/kb/build_manifest.py`.
- **Diagram primitives**: 4-5 new (var-tail-and-es, p&l-distribution-decomposition, scenario-pyramid, risk-aggregation-tree, backtest-failure-cones). Zero-collision audit against the 51 existing primitives across 01/02/03/05/06/07/08/09/17.
- **Cross-vertical bridges**: explicit boundary-discipline rewrites of the future-11 stubs in 06 (CDS/CVA/FVA cards may now cross-link to v11 credit-VaR), 09 (tracking-error / active-risk cards may now cross-link to v11 VaR/ES), 17 (GIPS attribution still defers to future-15, NOT v11). Closure-time link rewrites needed in ~5-8 specific cards.
- **Closure deliverables**: `_dependency_order.md`, `_diagram_primitives.md`, `_style_guide.md`, `_source_role_map.md`, `_chapter_overviews.md` with TRANS-001 backing-card-link coverage, `.claude/skills/understanding-risk-management/SKILL.md`, `volumes/cfa-quick-read-risk-management-volume-outline.md`, `volumes/rm-volume-draft.md`, manifest scaling smoke test extension (MIN_CARDS = 212-217 with 10 risk-required FTS5 predicates: VaR, expected shortfall, backtesting, coherent, stress, scenario, hazard rate, default probability, value-added, active return).

### Track B — Infrastructure hygiene at v11 kickoff (REQUIRED bundle, per Codex)

- **Fix Crepey/11 matrix mismatch**: INDEX.md line 23 lists `Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf` as 11 anchor, but the matrix row authorizes 06 only. Either extend matrix row to `06, 11` (if v11 wants XVA/CVA depth from Crepey) OR strike Crepey from the 11 INDEX row. Decision required at plan time.
- **Stale doc cleanup**: INDEX.md line 101 says "All 8 closed-vertical subcorpora" — should now say "All 9 closed-vertical subcorpora". Notes ledger intro line 18 says `subcorpora: 01, 03, 04, 05, 06, 07, 09, 11` but the matrix now lists `01, 02, 03, 05, 06, 07, 09, 11, 12, 17` — sync needed.

### Track C — Aggregate-HTML-Book-Bundle infrastructure (parallel, per Codex's preferred scoping)

Codex flagged this as the natural parallel infra and proposed a clean scoping in three sub-steps:

1. **Add missing `_chapter_overviews.md`** for 05, 06, 07, 09 (the 4 closed verticals that currently lack them; only 01/02/03/08/17 have them). These are needed before the CB-pattern HTML builder works for them.
2. **Render 7 missing books**: extend the `scripts/kb/build_html_volumes.py` pattern (already proven for 08 cb-book and 02 economics-book) to 01/03/05/06/07/09/17.
3. **Create a true aggregate manifest/index**: the current `.claude/dist_volumes/volume_manifest.json` reflects only the last built volume, not a multi-volume bundle. Need a multi-vol aggregator with cross-volume index, search, and (optionally) printable PDF/EPUB assembly.

## Path boundaries

- **Upper bound**: full Track A + Track B + Track C all in one plan (would be 30-40 acceptance criteria; ~15-20 RLCR rounds based on v10's 6 rounds + v3 PM's 7 rounds patterns).
- **Lower bound**: Track A + Track B only (Track C deferred to v12 or a standalone Aggregate-HTML plan). Conservative ~20 ACs; ~7-10 rounds.
- **Recommended middle**: Track A + Track B + Track C step 1 only (`_chapter_overviews.md` backfill for 05/06/07/09). Defers the HTML render and aggregator to a standalone Aggregate-HTML plan run AFTER v11 closes. ~25 ACs; ~10-12 rounds.

## Resolved decisions (Codex proxy, 2026-05-17; user unavailable)

DEC-1 — **RESOLVED: A+B+C1**. Keep v11 Risk Management as the primary deliverable, fix the immediate doc-hygiene issues, and backfill `_chapter_overviews.md` for 05/06/07/09 because those are now known to be renderable under `CHAPTER_OVERVIEW_MAP_V1`. Defer C2/C3 because rendering seven books plus aggregate manifest work risks turning a v11 vertical plan into infrastructure cleanup. Downstream constraint: gen-plan AC-set must include 4 explicit ACs (one per backfilled subcorpus) authoring `CHAPTER_OVERVIEW_MAP_V1` JSON blocks at the 02/08 EXPLICIT-MAP density; rendering 7 books and aggregator are out of scope for v11 and route to a standalone Aggregate-HTML follow-on plan.

DEC-2 — **RESOLVED: Extend matrix**. Change Crepey row's `subcorpora` cell from `06` to `06, 11`. INDEX.md already asserts 11 relevance, and matrix extension at vertical-opening time has precedent; the clean boundary is that 06 owns single-counterparty CVA/DVA/XVA mechanics while 11 may use Crepey for portfolio-level XVA/CVA/FVA aggregation. Downstream constraint: any v11 Crepey use must stay aggregation/risk-management oriented, not duplicate Fixed Income calc cards; `_style_guide.md` BOUNDARY-DISCIPLINE must explicitly call this out. **FLAGGED FOR LATER USER REVIEW** (per Codex): user should confirm the 06/11 boundary after the v11 plan is generated, since this changes source scope and authorizes cross-vertical reuse.

DEC-3 — **RESOLVED: 22-24 cards**. The natural batch envelope tops out around 23 (Batch 0=6 + Batch 1=5 + Batch 2=6 + Batch 3=6), and this range mirrors proven successful verticals like FRA (24) and PM (24) without forcing v11 into the larger v10 Economics shape (29). Downstream constraint: gen-plan should set the lower-bound AC at 22 and upper-bound at 24 (treat 24 as a ceiling unless RLCR discovers a genuinely missing AC, not as a quota to pad).

DEC-4 — **RESOLVED: 4 chapters**. Volume draft uses 4 chapters: Foundations / Market / Credit / Operational. At 22-24 cards this gives a workable 5-6 cards per chapter, denser than FRA (6 chapters / 24 cards) but less sprawling than v10 Econ (4 chapters / 29 cards). Downstream constraint: keep stress/scenario material inside Market unless Batch 2 clearly grows beyond 6 cards during closure (in which case a 5-chapter re-split is permissible via in-loop DEC).

DEC-5 — **RESOLVED: 2015 Revised exclusive**. Gate McNeil-Frey-Embrechts to the 2015 Revised edition only. It is already matrix-registered and audit GOOD, while the 2005 1ed is not on disk and would require full matrix addition (SHA + audit + role + subcorpora cell). Downstream constraint: any 2005 1ed material becomes future research, not part of v11 closure; gen-plan AC-set must not introduce optional 2005 citations.

## Why this is the right next stage now

- Content urgency: 8 of 17 verticals are empty; reaching 10/17 closes a psychological milestone (>50%).
- Infrastructure urgency: 9 closed verticals with only 2 HTML books deployed creates a tangible UX gap.
- Hygiene urgency: 3 Codex-surfaced doc inconsistencies are cheapest to fix during the v11 kickoff round contract.
- All three tracks are independently named in STATUS.md's roadmap; bundling them into one v11 plan is the least-coordination-cost way to land them coherently.

## Primary Direction: Faithful-FRA-Mirror Hybrid

### Rationale

Treat v11 as a near-exact replay of the v5 FRA bi-anchor pattern (CFA-primary curriculum spine + McNeil extension surface), where most cards declare `Source Stance: primary-cfa` against CFA L1 risk-related sections + notes ledger Ch.11, and a smaller cohort declares `Source Stance: primary-mcneil` for the depth-extension cards. This is the lowest-divergence-from-precedent path and gives the most predictable closure trajectory.

### Approach Summary

Implement v11 Risk Management as a near-exact replay of the v5 FRA bi-anchor pattern, where: (1) the **primary anchor** is `11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf` (2015 Revised; audit GOOD 2220.8 cpp; SHA registered; matrix row `subcorpora: 11`, role `primary`, hint `extension`); (2) the **secondary anchor** is CFA L1 Vol.6 (Portfolio Management risk-related sections) plus `notes/CFA_note_2.ocr.pdf` pp.81-88 (Ch.11) for the 5 pre-mapped notes cards (VaR, delta-gamma-vega P&L decomposition, backtesting, real/policy rate, value-added/active return); (3) the **per-11 FM006 stance vocabulary** exactly mirrors v5 FRA's three-value policy at `scripts/kb/lint_cards.py` lines 660-748, admitting only `{primary-mcneil, primary-cfa, primary-cfa-notes}` and rejecting all other stances on 11 cards via parallel branches in both lint_cards.py and build_manifest.py; (4) **card count** is 20-25 cards across 4 dependency-clean batches: Batch 0 (Foundations, 5-6 cards on risk axioms, coherent risk measures, VaR vs ES taxonomy, risk taxonomy market/credit/liquidity/operational), Batch 1 (Notes-anchored mechanics, the 5 pre-mapped basenames), Batch 2 (Market-risk depth, 4-6 cards anchored on McNeil Ch.2/Ch.7-9 covering parametric/historical/Monte Carlo VaR + ES + scenario + stress), Batch 3 (Credit + operational extension, 4-6 cards anchored on McNeil Ch.10-13). Affected components: per-11 FM006 branches added to lint_cards.py (~20-30 LOC mirroring per-03 FRA pattern), parallel branch in build_manifest.py (~20-30 LOC), new MCNEIL_PDF constant in lint_cards.py, source-matrix CFA-combined-PDF row extension to add `11` to its `subcorpora` cell (currently `01, 02, 03, 05, 06, 07, 08, 09, 17`), 4 planning artifacts under `.claude/knowledge/11_risk_management/` (`_source_role_map.md` + `_dependency_order.md` + `_diagram_primitives.md` + `_style_guide.md`), the auxiliary `_chapter_overviews.md` with TRANS-001 backing-card-link coverage, `.claude/skills/understanding-risk-management/SKILL.md` specialty router, `volumes/cfa-quick-read-risk-management-volume-outline.md` (4-5 chapters), `volumes/rm-volume-draft.md` (80-110 KB), manifest scaling smoke test extension bumping `MIN_CARDS = 192` → `212-217` with 10 risk-required FTS5 predicates (VaR, expected shortfall, backtesting, coherent, stress, scenario, hazard rate, default probability, value-added, active return), Track B doc-hygiene edits absorbed at AC-0-equivalent preflight (Crepey/11 matrix mismatch resolution + INDEX line 101 stale wording + notes-ledger intro sync), and Track C1 backfill of `_chapter_overviews.md` for 05/06/07/09 deferred to a follow-on Aggregate-HTML plan per the user's A+B+C1 default.

### Objective Evidence

- v5 FRA bi-anchor precedent (the exact mirror being replicated): `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` (lines 25-75) defines the vocabulary pattern for 3-value hybrid stance (`primary-penman`, `primary-cfa`, `primary-cfa-notes`) with per-subcorpus FM006 enforcement; `_dependency_order.md` declares 24 FRA cards in 4 batches; `_diagram_primitives.md` carries 7 ASCII templates (t-account, accrual-to-cash-bridge, statement-articulation-map, ratio-decomposition-tree, reporting-quality-ladder); `_style_guide.md` (29 KB) carries 7+ required rules including Layer-9 paragraph/source-alignment as composition-time gate and BOUNDARY-DISCIPLINE for 10+ vertical routing.
- v5 FRA plan template at `plans/cfa-quick-read-kb-plan-v5.md` lines 1-300: acceptance-criteria AC-67..AC-83 (17 criteria) exactly mirrored for v11 as AC-<N>..AC-<M>; structure proven for two full closure loops (v5 Rounds 0-21 + v6 Rounds 0-1).
- v10 Econ tri-anchor precedent (validating multi-anchor + notes pattern): STATUS.md lines 233-238 with per-02 FM006 admitting `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` only and notes Ch.9 integrated as primary on 1 card; `scripts/kb/lint_cards.py` lines 707-732 as reference implementation for multi-stance validation.
- `_cfa_note_2_chapter_ledger.md` line 44: Risk Management Ch.11 (pp.81-88) pre-mapped with 5 specific card basenames (`rm-value-at-risk-notes`, `rm-delta-gamma-vega-pl-decomposition`, `rm-backtesting-investment-strategies`, `rm-real-rate-policy-rate-notes`, `rm-value-added-active-return`) — ready to distill, zero authoring ambiguity, all 5 pre-assigned to Batch 1.
- McNeil PDF authorization: `_corpus_planning/05_source_matrix.md` line 183: row registered with SHA256 `75ad995464da51e83023d08886c3325c22de8bd2cd6d5cf27da32329882c4205`, audit GOOD (2220.8 cpp), `quotable: yes`, `primary`, `extension` hint, `subcorpora: 11` ONLY (does not yet include CFA Vol.6 shared anchor row).
- Planning-artifact 4-tier structure proven 9× across closed verticals: `_source_role_map.md`, `_dependency_order.md`, `_diagram_primitives.md`, `_style_guide.md` skeleton uniform; v11 inherits the exact skeleton.
- CFA combined-PDF row (Track B preflight item): current matrix row 168 has `subcorpora: 01, 02, 03, 05, 06, 07, 08, 09, 17` — `11` is absent. v11 must decide DEC-2-equivalent: add `11` to this row (if Vol.6 Portfolio-Management content is used as supporting anchor) OR rely on McNeil + notes only.
- Per-subcorpus FM006 enforcement sites: `scripts/kb/lint_cards.py` lines 660-748 (per-stance FM006 chains: primary-penman at 660-668, primary-mcneil would follow same shape at ~670, primary-cfa-notes at 690-698); `scripts/kb/build_manifest.py` lines 583-596 (per-05 damodaran branch parallels lint_cards.py). v11 mirror = ~15-20 LOC addition at corresponding location.
- ALLOWED_SOURCE_STANCE global set at `scripts/kb/lint_cards.py` line 172 and `scripts/kb/build_manifest.py` line 116: extending to include `primary-mcneil` requires 1 line per file.
- Backing-card-link / TRANS-001 transitivity discipline: `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` proven auxiliary file with 6 chapter-overview sections; `scripts/kb/lint_cards.py` line 1252 `_is_auxiliary_file` recognizes `_*.md` pattern; TRANS-001 diagnostic (added in v6 Round 1) enforces one-level backing-card transitivity only.
- Volume outline + draft pattern: `volumes/cfa-quick-read-fra-volume-outline.md` (6-chapter topological outline; every leaf maps to ≥1 backing card; `--check-outline` deterministic gate proven in 05/09/02/17); `volumes/fra-volume-draft.md` (80-110 KB body; 6 chapters; every paragraph carries `**Source:**` marker; symbolic formulas only; Layer-9 paragraph/source-alignment proven in v5 AC-81 closure).
- Manifest scaling smoke test extension pattern: `scripts/kb/smoke_manifest_scaling.py` current `MIN_CARDS = 192`; v5 FRA precedent AC-83 extended `MIN_CARDS = 136` with 10 FTS5 predicates; v11 target `MIN_CARDS = 212-217` with the 10 risk-required predicates named in the Original Idea.
- Skill router pattern: `.claude/skills/understanding-financial-reporting-analysis/SKILL.md` (v5 FRA closure) lists all 24 fra-* cards in 4 batch sections + 10-vertical boundary routing + ~30 FRA-specific trigger keywords. v11 target `understanding-risk-management/SKILL.md` will list all 20-25 rm-* cards with risk-specific triggers (VaR, expected shortfall, stress test, scenario analysis, backtesting, value-added, active return, coherent risk, etc.).

### Known Risks

- McNeil + CFA Vol.6 ambiguity: the matrix currently does not authorize CFA combined-PDF for subcorpus 11. If v11 plans to use Vol.6 as supporting anchor for Portfolio-Management risk-context surface, the combined-PDF matrix row must be extended; if v11 relies solely on McNeil + notes, no matrix change is needed. Mitigation: DEC-2-equivalent at plan time; recommend extending matrix to `01, 02, 03, 05, 06, 07, 08, 09, 11, 17` for future cross-link compatibility.
- 5 notes cards may be underweight for Batch 1: the notes ledger Ch.11 provides exactly 5 pre-mapped cards. If Batch 1 = exactly 5 cards, the batch is at the lower scope boundary. Mitigation: the Original Idea proposes Batch 0 (Foundations 5-6 from McNeil/CFA) separate from Batch 1 (Notes 5 fixed); total Batch 0+1 = 10-11 cards lands inside the v5/v10 envelope.
- Crepey/11 matrix mismatch unresolved in current matrix (INDEX.md claims Crepey is 11-relevant, matrix row 172 authorizes only 06). Mitigation: Track B hygiene item; resolve during v11 AC-0-equivalent preflight; DEC-2 in Original Idea gates the choice.
- Per-11 FM006 branch adds ~40-60 LOC across two files. Mitigation: pattern is proven 8× (per-05 Damodaran, per-06/07/08 legacy stances, per-09 Cochrane/Pedersen, per-02/01/17 CFA-notes variants); the 40-60 LOC is mechanical copy-paste from v5 FRA's per-03 branch with `s/penman/mcneil/` substitution; linting errors catch typos. Risk: low-to-medium.
- Smoke test query-set expansion: adding 10 new FTS5 predicates to `smoke_manifest_scaling.py` requires empirical testing against live McNeil PDF coverage to ensure all 10 hit correctly. Mitigation: v10 Econ (10 new queries for 29 cards) and v5 FRA (10 new queries for 24 cards) both completed this successfully; pattern is proven; risk: low.
- Volume-draft topical structure (4 vs 5 chapters): DEC-4-equivalent flagged in Original Idea (4 chapters Foundations/Market/Credit/Operational vs 5 chapters splitting Market into VaR-mechanics and Stress-and-Scenario). Mitigation: v5 FRA (6 chapters) and v10 Econ (4 chapters) both passed deterministic gates and Codex review; either structure is defensible. Resolve at AC-equivalent for role-map authoring.
- Boundary-creep risk vs 06 / 07 / 09: 06 already owns counterparty CVA/DVA calc machinery via Crepey; v11 must scope to portfolio aggregation + coherent risk measures, not duplicate single-counterparty XVA. Mitigation: explicit boundary documented in both `_style_guide.md` files; Codex review check for duplication.
- Final card count band (20 vs 25) depends on DEC-3-equivalent and batch-distribution outcomes during Batch 0 authoring. Mitigation: precedent shows v5 FRA arrived at 24 cards (within 19-24 band) and v10 Econ at 29 (within tri-anchor band); ±2 card variance is normal.

## Alternative Directions Considered

### Alt-1: Theory-First Stratified (McNeil-anchored, CFA-thin)
- Gist: Invert the CFA-vs-extension ratio by treating McNeil 2015 as the dominant spine (EVT, copulas, integrated risk aggregation, regulatory capital, coherent risk measures) and using CFA L1 + notes only for the L1-exam-bridge surface. Per-11 FM006 admits `{primary-mcneil, primary-cfa, primary-cfa-notes}` with most cards declaring `primary-mcneil`. Card count 20-25 across 4 batches mapped to McNeil's structure: Foundations (Ch.1-3 risk axioms + coherent measures), Market Risk (Ch.9 with Ch.4-5 EVT support), Credit Risk (Ch.10-12 PD/LGD/portfolio models), Operational Risk (Ch.13 with aggregate loss theory).
- Objective Evidence:
  - `.claude/knowledge/05_equity/_source_role_map.md` proves single-extension-anchor dominance: ALL 24 cards (19 core + 5 extension) declare `Source Stance: primary-damodaran`; zero cards declare `primary-cfa`; CFA Vol.4 relegated to supporting role only.
  - `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` implements the v5 DEC-2 hybrid policy with three admissible stances (`primary-penman`, `primary-cfa`, `primary-cfa-notes`); per-03 FM006 branch in `lint_cards.py` (line 875-877) enforces this 3-element set exclusively on 03 cards.
  - `.claude/knowledge/02_economics/_source_role_map.md` uses a 4-element stance set (`primary-cfa`, `primary-mwg`, `primary-romer`, `primary-cfa-notes`); per-02 FM006 branch (line 906-911) enforces vocabulary exclusively; per-card table shows 12 primary-MWG + 9 primary-Romer extension cards coexisting with 7 primary-CFA core cards.
  - McNeil TOC extracted via pdftotext (pp.1-30): Part I Introduction (Ch.1-3), Part II Methodology (Ch.4-8 time series / EVT / copulas / aggregate risk), Part III Applications (Ch.9-13 market / credit / portfolio-credit / credit-derivatives / operational), Part IV Special Topics (Ch.14-17 multivariate / advanced EVT / dynamic / counterparty).
  - `scripts/kb/lint_cards.py` lines 840-857 (per-05 FM006), 858-894 (per-03), 895-931 (per-01), 932+ (per-17) — pattern site library; PDF path constants at lines 294-360 (DAMODARAN_PDF, PENMAN_PDF, MWG_PDF, ROMER_PDF, HULL_PDF, LANDO_PDF, BRIGO_PDF, CREPEY_PDF, GLASSERMAN_PDF, CALAMOS_PDF, DESPIEGELEER_PDF, ANDUQUAN_PDF); adding MCNEIL_PDF requires ~5 LOC.
  - ALLOWED_SOURCE_STANCE global enum at `scripts/kb/lint_cards.py` lines 172-211 already lists `primary-damodaran`, `primary-penman`, `primary-mwg`, `primary-romer`, `primary-cfa-notes`; adding `primary-mcneil` is one line.
- Why not primary: Stronger long-term reference value but breaks the L1-exam-fidelity premise the user signaled by anchoring on the 5 notes-ledger cards as Batch 1 spine; FRA-mirror keeps the user's lived study experience (the notes) at the spine while still admitting `primary-mcneil` for depth cards.

### Alt-2: Notes-First Hybrid (v7 QM precedent applied to risk)
- Gist: Open with the 5 notes-ledger cards as the entire Batch 0 spine, then layer McNeil and CFA L1 as depth around the notes. Per-11 FM006 admits `{primary-cfa-notes, primary-mcneil}` (no separate primary-cfa). Lower bound 5 cards (notes-only minimal viable); upper bound 13 cards mirroring v7 QM. Cross-link discipline: 09 `pm-tracking-error-and-active-risk.md`'s `Out of scope:` already defers "VaR / parametric / historical / Monte Carlo machinery" to future-11 — clean boundary for v11 to capture.
- Objective Evidence:
  - `.claude/knowledge/01_quantitative_methods/_source_role_map.md` (lines 39-62) defines v7 QM's per-card source-stance discipline with `{primary-cfa-notes, primary-cfa}` 2-value enum; narrow page spans (pp.N-M, NOT broad bands); coverage verdicts (`sufficient` / `thin-defer` / `collapse-into:`); AC-1 audit-stance invariant (lines 74-102).
  - `plans/cfa-quick-read-kb-plan-v7.md` (250-line plan) documents exact v7 methodology: AC-1 (source-role map + audit) gates Milestone 1 (lines 211-215); pre-maps candidate universe (13 cards: 1 prototype + 12 siblings) against topic-taxonomy + ledger; per-batch Codex calibration; closes with cross-link hygiene (AC-13 lines 145-157).
  - `.claude/knowledge/01_quantitative_methods/` structure: 13 cards in 3 batches per `_dependency_order.md` lines 15-63. Batch 0 (4 foundational regressions), Batch 1 (4 inference/diagnostics), Batch 2 (extends or defers). v11 Batch 0 (5 notes cards) mirrors QM Batch 0 (4 regression cards) in structure and intent.
  - `scripts/kb/lint_cards.py` per-01 FM006 branch lines 895-931: admits `{primary-cfa-notes, primary-cfa}` ONLY on subcorpus 01 cards; rejects all others. Direct template for per-11 admitting `{primary-cfa-notes, primary-mcneil}`.
  - `_cfa_note_2_chapter_ledger.md` line 44: 5 pre-mapped basenames for v11 with narrow pp.81-88 (8 pages, denser than QM's pp.1-20 = 1.54 pp./card vs v11's 0.65 pp./card).
  - `09_portfolio_management_and_asset_pricing/pm-tracking-error-and-active-risk.md` `Out of scope:` line explicitly defers "VaR / parametric / historical / Monte Carlo risk-metric machinery (deferred to future-11)" — clean cross-link target.
  - `pm-active-management-and-alpha.md` (Pedersen-primary extension) anchors on active-manager evaluation framing — provides boundary against `rm-value-added-active-return` to keep 11 in realized-vs-expected-alpha risk context (not manager-skill context).
- Why not primary: Privileges the lived study experience but the 5 notes cards may underweight Batch 1 vs FRA-mirror's tri-anchor + 24-card v5 envelope; also `rm-value-added-active-return` overlap with 09 `pm-active-management-and-alpha` needs audit-time resolution that adds AC-1 risk not present in FRA-mirror's broader scope.

### Alt-3: Minimal Track-A Slice (defer B and C entirely)
- Gist: Strip the scope to a 15-card narrowest viable v11 (foundations 4-5 + notes 5 + market 5-6) with 14 mandatory ACs across 3 batches, deferring all Track B hygiene and Track C HTML infrastructure. Closes the vertical in 3-4 RLCR rounds, mirroring v7 QM (13 cards, 0 rounds) and v8 Ethics (16 cards, 1 round) as proven minimum-scope precedents. Per-11 FM006 admits `{primary-cfa, primary-mcneil, primary-cfa-notes}`.
- Objective Evidence:
  - `plans/cfa-quick-read-kb-plan-v7.md`: 14 ACs / 13 cards / 0 rounds (smallest precedent); status closed immediate.
  - `plans/cfa-quick-read-kb-plan-v8.md`: 15 ACs / 12 cards lower-bound / 16 cards upper-bound / 1 round; lower bound proves 12 cards remain deliverable with full AC infrastructure intact.
  - `plans/cfa-quick-read-kb-plan-v10.md`: 15 ACs / 29 cards / 6 rounds (mid-scope comparator).
  - `plans/cfa-quick-read-kb-plan-v3.md`: 21 ACs / 24 cards / 7 rounds (upper-scope comparator).
  - No ACs marked as skippable or polish-only in v7/v8/v10 plans; minimum mandatory AC structure = 14-15 per vertical.
  - Track B Crepey/11 mismatch = 1-2 lines of edits (INDEX line 25 or matrix row line 172); INDEX.md line 101 stale = 1 line; total Track B surface ~3-5 lines.
  - Track C cost estimate from existing `_chapter_overviews.md` files: 01 = 171 lines / 13 cards (~13 LOC/card); 02 = 293 / 29 (~10 LOC/card); 03 = 234 / 24 (~10 LOC/card); 08 = 385 / 24 (~16 LOC/card); 17 = 223 / 16 (~14 LOC/card). Backfilling 05/06/07/09 (90 cards total) at 12 LOC/card avg = ~1,170 LOC across 4 files.
- Why not primary: Maximum velocity but leaves the 3 Codex-flagged hygiene inconsistencies on the table; FRA-mirror absorbs Track B doc fixes at AC-0-equivalent preflight (~5-line edit cost) without expanding the AC count materially.

### Alt-4: Infra-First, Vertical-Second (priority inversion)
- Gist: Invert the proposed priority — ship the Aggregate-HTML-Book-Bundle (C1 + C2 + C3 full) for the 4 EXPLICIT-MAP-ready closed verticals (05/06/07/09) BEFORE launching v11. Authorize 4 missing `_chapter_overviews.md` with CHAPTER_OVERVIEW_MAP_V1 JSON blocks (~250-350 LOC each, mirroring 08/02 schema); invoke `build_html_volumes.py` per vertical to render 4 new books (40-180 KB each); then author an aggregator INDEX.html (~150-250 LOC) listing all 9 books. Defers v11 vertical authoring to a follow-on plan.
- Objective Evidence:
  - `scripts/kb/build_html_volumes.py` (1924 LOC): fully parameterized by `--subcorpus <NN_topic>` and `--volume <path>` (required, rejects bare `08` form); constructor lines 1781-1823 demonstrate zero 08-specific hardcoding; path resolution lines 1823-1831 constructs `repo_root / ".claude" / "knowledge" / args.subcorpus / "_chapter_overviews.md"` generically.
  - Existing CHAPTER_OVERVIEW_MAP_V1 schema in 08 (385 lines) + 02 (293 lines) with named HTML comment block at top containing JSON keys `schema_version`, `subcorpus`, `chapters[]`, `preface_cards`, `closing_cards`, `out_of_scope[]`, `allow_duplicate_card_coverage`. Consumed by `build_html_volumes.py` lines 1862-1869 via `_parse_explicit_map`.
  - 05/06/07/09 volume drafts already carry 41 + 23 + 20 + 48 = 132 total backing-card refs embedded; no draft rewrites needed; only overview authoring blocks C2.
  - `.claude/dist_volumes/` current state: cb-book.html (175 KB), economics-book.html (48 KB), volume_manifest.json (2.2 KB) — single per-volume manifest; no aggregate yet exists.
  - `scripts/kb/tests/test_build_html_volumes.py`: 36 fixtures, all parametric (zero subcorpus-specific); fixtures apply identically to 06/07/09/05.
  - `plans/cb-interactive-html-book-plan.md` (560 lines): AC-1..AC-20 closed across Rounds 0-3; established closure-contract; deliverable pattern is template for C2 invocations.
  - `scripts/kb/build_html_summary.py` (2301 LOC) already builds single `.claude/dist_summary/INDEX.html` aggregating the CFA notes cheatsheet — prior art for single-output orchestration; pattern reusable for C3.
  - FRA-pattern verticals 01/03/17 require EXPLICIT MAP retroactively OR builder generalization; `build_html_volumes.py:1862-1869` raises SystemExit if `_chapter_overviews.md` lacks `CHAPTER_OVERVIEW_MAP_V1` block.
- Why not primary: Ships measurable user value across 9 verticals immediately but defers the 10/17 content milestone and the 5 Codex-flagged future-11 deferrals stay open; FRA-mirror closes the content gap and a follow-on Aggregate-HTML plan can run after v11 without dependency loss (Track C1 is already named as the user's deferred follow-on).

### Alt-5: Cross-Vertical Boundary Repair Bundle (v11 + closure-time link rewrites as co-equal track)
- Gist: Open v11 in tight coordination with rewriting every future-11 reference across the 9 closed verticals as co-equal ACs in the same plan. Audit enumerates 28 future-11 occurrences = 5 substantive content-card body rewrites (eq-intrinsic-value in 05 + pm-return-and-risk-fundamentals + pm-systematic-vs-idiosyncratic-risk + pm-tracking-error-and-active-risk + pm-efficient-markets-and-anomalies in 09) + ~10 infrastructure-doc updates across `_style_guide.md` / `_dependency_order.md` / `_source_role_map.md` files. Directly mirrors v10 AC-11 pattern (authored ec-commodity-price-forecasting + rewrote eq-cyclicality-and-cycle-adjustment's future-02 deferral as cross-link). Extracts maximum cross-vertical-integration value from opening v11.
- Objective Evidence:
  - `plans/cfa-quick-read-kb-plan-v10.md` (78,572 bytes): AC-11 task11a concrete pattern — "Resolve the 1 active future-02 reference in .claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md per resolved DEC-6: rewrite the 05 deferral text to point at the newly-authored ec-commodity-price-forecasting.md".
  - `.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md` line 11 shows completed v10 pattern: `Out of scope` now reads "commodity-price forecasting framework (covered in 02 Economics per resolved DEC-6 — see [`ec-commodity-price-forecasting`](../02_economics/ec-commodity-price-forecasting.md))".
  - Grep enumeration of future-11 references: 5 substantive content cards (`eq-intrinsic-value`, `pm-return-and-risk-fundamentals`, `pm-systematic-vs-idiosyncratic-risk`, `pm-tracking-error-and-active-risk`, `pm-efficient-markets-and-anomalies`) + ~10 infrastructure docs across `_style_guide.md`, `_dependency_order.md`, `_source_role_map.md` for subcorpora 01/03/05/09.
  - 06 Fixed Income + 17 Ethics carry zero future-11 references (verified by grep); boundary is clean and no blockers from those subcorpora.
  - `_cfa_note_2_chapter_ledger.md` Ch.11 pre-mapping for 5 v11 cards reduces naming risk.
  - v10 plan AC-0..AC-13 framework directly copyable; FM006 stance vocabulary is solved pattern; task-table precedent (task11a / task11b) directly copyable to v11.
- Why not primary: Highest cross-vertical-integration value but expands AC count materially (~5-8 additional rewrite ACs); FRA-mirror keeps rewrites at the closure-time-footnote level the user explicitly named ("Closure-time link rewrites needed in ~5-8 specific cards"), avoiding co-equal status that would inflate plan surface without changing closure-state outcome.

## Synthesis Notes

If the user redirects from Faithful-FRA-Mirror to one of the alternatives, several elements fold cleanly into a revised primary: from **Alt-1 Theory-First**, the McNeil-chapter mapping (Part I Ch.1-3 axioms → Batch 0, Part II Ch.4-8 EVT/copulas → optional Batch 4 extension, Part III Ch.9-13 applications → Batches 2-3) sharpens the primary's batch-content design — adopt the chapter map even under FRA-mirror if AC-1 audit reveals deeper-than-expected McNeil coverage. From **Alt-2 Notes-First**, the pre-audit of `rm-value-added-active-return` vs 09 `pm-active-management-and-alpha` should be incorporated as a Batch-1-specific AC-1 source-span audit task regardless of which primary stance vocabulary lands. From **Alt-3 Minimal Slice**, the 14-15 mandatory AC count should be treated as the FRA-mirror's *ceiling* (not floor) to prevent scope creep — particularly resist the temptation to bolt on Alt-5's co-equal cross-vertical rewrite ACs. From **Alt-4 Infra-First**, the discovery that `build_html_volumes.py` requires EXPLICIT MAP (so 01/03/17 FRA-pattern verticals can't be backfilled without schema conversion) is essential context for whatever follow-on Aggregate-HTML plan handles Track C — bake this constraint into the v11 plan's "deferred-but-named" Track C1 scope so the follow-on plan starts correctly. From **Alt-5 Boundary Repair**, the enumerated list of 5 substantive content-card future-11 rewrites IS the closure-time link-rewrite work Track A names; ingest the enumeration as part of the FRA-mirror's closure-time AC (mirroring v10's AC-11 task11a structure), but keep it as a single closure AC rather than promoting each rewrite to a co-equal track — the work is the same; the AC-budget framing differs. The synthesis is that FRA-mirror remains the spine because it has the densest precedent and the lowest implementation risk, with the alternatives' useful artifacts (McNeil chapter map, notes-vs-09 audit, AC ceiling, EXPLICIT-MAP constraint, future-11 rewrite enumeration) folded in as enhancements to the primary's existing structure rather than as priority shifts.

--- Original Design Draft End ---
