# CFA Quick-Read Series Continuation Plan v3 — Subcorpus 09 (Portfolio Management & Asset Pricing)

## Goal Description

Author subcorpus 09 (Portfolio Management & Asset Pricing) as the fourth complete vertical in the CFA Quick-Read Series, mirroring the proven 06 (Fixed Income & Credit), 07 (Derivatives & Volatility), and 08 (Convertible Bonds) single-vertical pipeline. Deliver 22-24 cards (target 24 per DEC-15) under `.claude/knowledge/09_portfolio_management_and_asset_pricing/`, a specialty SKILL, INDEX promotion, a volume outline, a volume draft, and a Codex AGREE/COMPLETE final review. Continuation plan v2 (AC-14..AC-33) closed all M0 cross-vertical infrastructure; v3 reuses that infrastructure as-is and adds zero new gate tooling. AC numbering picks up at AC-34..AC-49.

The vertical anchors on three on-disk PDFs: `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6 Readings 48-51 (already in `_corpus_planning/05_source_matrix.md`; matrix row's `subcorpora` cell extends from `06,07,08` to `06,07,08,09`); `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf` (audited GOOD: 1575.4 chars/page over 553 pages); and `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf` (audited GOOD: 2009.2 chars/page over 369 pages). Source-role policy: CFA Vol.6 is the default primary anchor for L1-core cards; Cochrane is primary only for asset-pricing-theory extension cards (those carrying `CFA Relevance: extension`); Pedersen is supporting for CFA-core cards and primary only for market-efficiency / active-management extension cards.

Cross-subcorpus boundary discipline (extending v2 DEC-12): place CDS / CVA / XVA references against 06; place Greeks / vol references against 07; place hybrid-security references against 08. New v3 boundaries: place equity-factor implementation against future-05; place VaR / stress / generic risk metrics against future-11; place wealth IPS detail (private wealth, institutional mandates) against future-13; place performance attribution / GIPS against future-15. 09 retains L1-process IPS, ratio definitions (Sharpe / Treynor / IR), factor-exposure intuition, and one multifactor-pricing extension card.

Critical rules carry over from v0/v1/v2 unchanged: no worked numerical examples (NUM-001/NUM-002 enforced; the 09 style guide adds explicit prohibition of CAPM expected-return plug-ins, portfolio-variance arithmetic, sample-covariance worked examples, Sharpe/Treynor/IR plug-ins, "investor A/B with 60/40 weights" prose); EPUB blacklist (DEC-2, EPUB-001/002/003); PDF + page citations on every paragraph; ASCII diagrams only; topic-first directory layout. Symbolic formulas like `E(R_i) = R_f + β_i · [E(R_m) - R_f]` are allowed; assigning numbers and computing the result is forbidden.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification. Acceptance criteria pick up from AC-33 (last closed in v2). All targets are conceptual; no time estimates.

- AC-34: Source-matrix authorization for subcorpus 09 — extend CFA Vol.6 row's `subcorpora` cell from `06, 07, 08` to `06, 07, 08, 09`; add new audited rows for Cochrane and Pedersen with SHA256, audit_rating ∈ {OK, GOOD}, quotable=yes, and `subcorpora: 09`. Manifest builder mirrors CITE-012 source-scope check at publication.
  - Positive Tests (expected to PASS):
    - `python3 scripts/kb/check_source_matrix.py` exits 0.
    - A 09-card citing `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.6/pp.<N-M>` lints clean.
    - A 09-card citing `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf` lints clean.
    - `python3 scripts/kb/build_manifest.py --quiet --retraction-check` exits 0; the new rows are reflected in `.claude/kb_manifest.sqlite`.
  - Negative Tests (expected to FAIL):
    - A 09-card citing `Convertible_Bonds/.../Calamos_2003.pdf` (08-only authorization) lints with CITE-012 ERROR (source not authorized for 09).
    - A 09-card citing the Maitland 2022 EPUB lints with EPUB-001 ERROR.
    - Manifest publish rejects (retracts) any 09-card with a source-matrix SHA mismatch on Cochrane or Pedersen.

- AC-35: Source-role map at `.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` mapping CFA Vol.6 R48-R51 page spans + Cochrane chapters + Pedersen spans to candidate card families. Every planned card declares intended `CFA Relevance:` (`core` | `extension`) and `Source Stance:` (`primary-cfa` | `primary-cochrane` | `primary-pedersen` | `supporting-only`) before drafting begins.
  - Positive Tests (expected to PASS):
    - File exists with at least one entry per planned card.
    - Each entry names the primary anchor source path and an explicit page-range or chapter span.
    - CFA-core entries declare `Source Stance: primary-cfa`.
    - Theory-extension entries declare `CFA Relevance: extension` and `Source Stance: primary-cochrane` or `primary-pedersen`.
  - Negative Tests (expected to FAIL):
    - Any planned card without a declared `CFA Relevance` and `Source Stance` blocks AC-35 closure.
    - Any L1-core card declaring `Source Stance: primary-cochrane` is rejected (Cochrane is extension-only).

- AC-36: Dependency-graph skeleton at `.claude/knowledge/09_portfolio_management_and_asset_pricing/_dependency_order.md` with a planned 22-24 card DAG (24-card target per DEC-15), explicit prerequisite edges, and boundary notes for adjacent subcorpora 01 / 05 / 06 / 07 / 08 / 11 / 13 / 15. First-batch heading uses H2 or H3 (parser accepts both per Round 25 fix). Acyclic; every prerequisite resolves to another 09 card or `none`.
  - Positive Tests (expected to PASS):
    - `python3 scripts/kb/lint_cards.py --check-deps` exits 0.
    - File declares 22-24 planned card slots; first-batch carries 5-7 cards with `none`-or-in-batch prerequisites.
    - Boundary-notes section explicitly defers equity-factor implementation to 05, VaR / stress to 11, wealth IPS detail to 13, attribution / GIPS to 15.
  - Negative Tests (expected to FAIL):
    - A first-batch card whose prerequisite is not in first batch fires DEP-003 ERROR.
    - A cycle in the DAG fires DEP-001 ERROR.
    - DAG with fewer than 22 or more than 24 declared planned cards fails AC-36 manual review.

- AC-37: Diagram primitives at `.claude/knowledge/09_portfolio_management_and_asset_pricing/_diagram_primitives.md` with 5-7 unique-named ASCII primitives ≤80 columns: `efficient-frontier`, `capital-market-line`, `security-market-line`, `factor-exposure-ladder`, `allocation-waterfall`, `active-passive-decision-tree`. (`ips-funnel` deferred unless first-batch calibration mandates.) Names do not collide with any 06 / 07 / 08 primitive registry.
  - Positive Tests (expected to PASS):
    - `python3 scripts/kb/lint_cards.py --check-primitives` exits 0.
    - Each primitive body fits within 80 columns and carries a one-line description plus an allowed-use note.
    - Primitive names are unique across all four registries.
  - Negative Tests (expected to FAIL):
    - A primitive line >80 columns fires PRIM-001 ERROR.
    - A primitive name colliding with an existing registry fires PRIM-005 ERROR.
    - A primitive instantiation drifting from the registered body fires PRIM-002 ERROR.

- AC-38: Style guide at `.claude/knowledge/09_portfolio_management_and_asset_pricing/_style_guide.md` declares `Extends: ../_style_guide_common.md` and documents 09-specific rules: SYMBOLIC-FORMULAS-ONLY (allowed); PROHIBITED-PATTERNS list including CAPM-expected-return-plug-in, portfolio-variance-numeric-table, sample-covariance-arithmetic, Sharpe-Treynor-IR-plug-in, investor-A-B-percent-allocation prose; SOURCE-ROLE-POLICY (CFA primary for L1-core, Cochrane primary for theory extension, Pedersen primary for market-efficiency / active-management extension); BOUNDARY-DISCIPLINE referencing future-01/05/11/13/15 and existing-06/07/08; DIAGRAM-INTERPRETATION rules (axes labeled symbolically; no implied numeric slopes; tangency portfolios noted as concept not point estimate).
  - Positive Tests (expected to PASS):
    - `python3 scripts/kb/lint_cards.py --check-style-guide` exits 0.
    - Header declares `Extends: ../_style_guide_common.md`.
    - Override rows reference only Rule IDs present in `_style_guide_common.md` plus newly-declared 09-only Rule IDs with non-empty rationale.
  - Negative Tests (expected to FAIL):
    - Missing `Extends:` declaration fires STYLE-002 ERROR.
    - Override row referencing an unknown shared Rule ID fires STYLE-003 ERROR.

- AC-39: First batch — 5-7 dependency-clean cards anchored on CFA Vol.6 Readings 48-51, prerequisites resolving only to `none` or first-batch members. Candidate first-batch topics: `pm-portfolio-perspective`, `pm-return-and-risk-fundamentals`, `pm-diversification-and-correlation`, `pm-efficient-frontier`, `pm-capital-market-line`, `pm-capm-and-sml`, `pm-beta-and-factor-exposure`. Every card carries `CFA Relevance:` and `Source Stance:` per AC-35.
  - Positive Tests (expected to PASS):
    - `python3 scripts/kb/lint_cards.py` exits 0.
    - First batch contains 5-7 cards; every card validates frontmatter (FM-*) and body sections.
    - All first-batch cards declare CFA Vol.6 as `Primary raw source:`.
  - Negative Tests (expected to FAIL):
    - A first-batch card containing a worked numerical example fires NUM-001 ERROR.
    - A first-batch card citing Cochrane as primary fails AC-39 review (extension-only restriction).
    - A first-batch card without `CFA Relevance:` or `Source Stance:` fires FM-* ERROR.

- AC-40: First-batch Codex calibration with verdict AGREE_WITH_CHANGES_APPLIED (precedent: Round 0 / Round 8 / Round 17). All REQUIRED_CHANGES applied or explicitly rejected with rationale; calibration artifact captured at `.humanize/rlcr/<loop-id>/round-<N>-codex-calibration.md`.
  - Positive Tests (expected to PASS):
    - Calibration artifact file exists and contains the verdict.
    - Every REQUIRED_CHANGE has a corresponding card edit or a documented rejection.
    - Post-calibration `lint_cards.py --strict` and `--check-deps` exit 0.
  - Negative Tests (expected to FAIL):
    - Calibration verdict DISAGREE without applied changes blocks AC-40.
    - REQUIRED_CHANGE without a corresponding edit or rejection rationale blocks AC-40.

- AC-41: Remaining CFA-core batches reach 18-20 CFA-core cards covering: factor-models-intuition (core), market-efficiency (core CFA), allocation-process, rebalancing-mechanics, ips-l1-process (per DEC-18), performance-ratios-definitions (Sharpe / Treynor / IR per DEC-19), active-vs-passive-decision (core CFA framing). Every CFA-core card declares `Source Stance: primary-cfa`.
  - Positive Tests (expected to PASS):
    - Card count under `.claude/knowledge/09_*/` reaches 18-20 CFA-core deliverables.
    - All `[UNCITED — verify]` placeholders resolved before this AC closes (CITE-008 / CITE-013 clean).
    - `python3 scripts/kb/lint_cards.py --strict` exits 0.
  - Negative Tests (expected to FAIL):
    - A CFA-core card declaring `Source Stance: primary-cochrane` or `primary-pedersen` fails AC-41 (boundary violation).
    - Any deliverable-ready card with `[UNCITED — verify]` fires CITE-008 ERROR.

- AC-42: Cochrane / Pedersen-backed extension batches author 4-6 cards with `CFA Relevance: extension`. Total card count reaches 22-24 (target 24 per DEC-15). Extension topics: multifactor-asset-pricing-intuition (Cochrane primary per DEC-20), efficient-markets-and-anomalies (Pedersen primary per DEC-17), at most one additional theory-extension card per Codex calibration recommendation.
  - Positive Tests (expected to PASS):
    - 4-6 extension cards declare `CFA Relevance: extension`.
    - Cochrane-primary cards cite Cochrane page ranges; Pedersen-primary cards cite Pedersen.
    - Total 09 card count is 22-24.
  - Negative Tests (expected to FAIL):
    - An extension card without `CFA Relevance: extension` frontmatter blocks AC-42.
    - More than 26 total cards triggers DEC-7-style split-pressure review and blocks AC-42 until reduced.

- AC-43: Full placeholder + future-link + structural closure across the 09 deliverable. Run the complete deterministic-gate stack: `lint_cards.py --strict`, `--check-deps`, `--check-primitives`, `--check-style-guide`, `--check-skills`, `build_manifest.py --quiet --retraction-check`, all pytest entries.
  - Positive Tests (expected to PASS):
    - `python3 scripts/kb/lint_cards.py` exits 0.
    - `python3 scripts/kb/lint_cards.py --strict` exits 0.
    - `python3 scripts/kb/lint_cards.py --check-deps` exits 0.
    - `python3 scripts/kb/lint_cards.py --check-primitives` exits 0.
    - `python3 scripts/kb/lint_cards.py --check-style-guide` exits 0.
    - `python3 scripts/kb/lint_cards.py --check-skills` exits 0.
    - `python3 scripts/kb/build_manifest.py --quiet --retraction-check` exits 0.
    - `python -m pytest scripts/kb/tests/ tools/tests/ -q` exits 0 (≥7 passed).
  - Negative Tests (expected to FAIL):
    - Any unresolved `[UNCITED — verify]` in a deliverable card fires CITE-008 ERROR (default lint exit 1).
    - Any unresolved future-card-link target fires DEP-005 (broken-link) ERROR.
    - Any 09-card citing an EPUB fires EPUB-001 ERROR.
    - Any 09-card with worked numerical example fires NUM-001 / NUM-002 ERROR.

- AC-44: Specialty SKILL at `.claude/skills/understanding-portfolio-management-and-asset-pricing/SKILL.md` listing every 09 card by relative path, trigger keywords (Markowitz, CAPM, Fama-French, Sharpe, IPS, Cochrane, Pedersen, factor exposure, beta, allocation, efficient frontier, market efficiency, active-passive), source authorization scope (CFA Vol.6, Cochrane, Pedersen), and explicit boundary routing (defer Greeks/vol to 07; CDS/CVA/XVA to 06; hybrids to 08; equity-factor implementation to 05; VaR/stress to 11; wealth IPS to 13; attribution/GIPS to 15).
  - Positive Tests (expected to PASS):
    - `python3 scripts/kb/lint_cards.py --check-skills` exits 0.
    - SKILL.md lists all 22-24 on-disk `pm-*.md` cards by relative path.
  - Negative Tests (expected to FAIL):
    - A 09 card not listed in SKILL.md fires SKILL-001 ERROR.
    - A SKILL.md entry pointing at a non-existent card fires SKILL-002 ERROR.

- AC-45: Meta-router promotion at `.claude/skills/navigating-cfa-kb/SKILL.md`: 09 row promoted from placeholder to full Curriculum-core paragraph naming `understanding-portfolio-management-and-asset-pricing` specialty skill; trigger keywords expanded (~4× per Round 20 / 21 task31 precedent); explicit precedence rules disambiguate from 05 (equity-factor implementation), 07 (generic Greeks / hedging), 11 (risk metrics), 13 (wealth IPS), 15 (attribution / GIPS). `INDEX.md` 09 row changes from `empty / 0` to `complete / 24`; total-authored bumps from 66 to 90; Skills→subcorpus map extends with the new specialty; Status section rewrites from "Three complete verticals" to "Four complete verticals".
  - Positive Tests (expected to PASS):
    - INDEX.md 09 row reads `complete / 24` (assuming DEC-15=24 fixed) or `complete / N` where N matches on-disk count.
    - Total-authored cell is 90 if N=24.
    - Meta-router 09 paragraph names the specialty skill.
  - Negative Tests (expected to FAIL):
    - Total-authored mismatch with on-disk count fails review.
    - Status section still saying "Three complete verticals" fails review.

- AC-46: Volume outline at `volumes/cfa-quick-read-pm-volume-outline.md` with 6-8 chapters covering all 22-24 cards in leaves; pedagogical chapter ordering (return → risk → trade-off → optimization → factor exposure → allocation → active vs passive → measurement); every leaf maps to ≥1 backing card by relative path or carries `[appendix-only]` / `[reference-only]`.
  - Positive Tests (expected to PASS):
    - `python3 scripts/kb/lint_cards.py --check-outline volumes/cfa-quick-read-pm-volume-outline.md` exits 0.
    - Every on-disk 09 card is referenced by ≥1 H3 leaf or covered by a flagged appendix link.
  - Negative Tests (expected to FAIL):
    - A leaf without backing-card link and without `[appendix-only]` flag fires OUTLINE-001 ERROR.
    - An on-disk 09 card not referenced anywhere in leaf scope or appendix-flagged scope fires OUTLINE-002 ERROR.

- AC-47: Volume draft at `volumes/pm-volume-draft.md` ~80-110 KB / 6-8 chapters per AC-19 thresholds; every non-heading paragraph carries terminal `**Source:**` evidence or anchored `[Backing card](../.claude/knowledge/09_*/<card>.md#section)` link to a section with `**Source:**`. Symbolic formulas only; no worked numerical examples.
  - Positive Tests (expected to PASS):
    - `python3 scripts/kb/check_volume_citations.py volumes/pm-volume-draft.md` exits 0.
    - `python3 scripts/kb/lint_cards.py --check-document volumes/pm-volume-draft.md --strict` exits 0.
    - Volume size and chapter count under VOL-001 / VOL-002 thresholds.
  - Negative Tests (expected to FAIL):
    - A non-heading paragraph without source / link evidence fires DENS-001 ERROR.
    - Any `[UNCITED — verify]` in the draft under `--strict` fires CITE-013 escalated ERROR.
    - Any worked numerical example fires NUM-001 / NUM-002 ERROR.

- AC-48: Final cross-vertical Codex review focused on 09 boundaries with 05 / 06 / 07 / 08 / 11 / 13 / 15; cross-link discipline minimal-not-decorative (only when paragraph would otherwise duplicate content); 08-quality-bar carryover (per v2 DEC-11). Verdict AGREE/COMPLETE; closure requires all REQUIRED_CHANGES applied or explicitly rejected with rationale and final Codex AGREE/COMPLETE. Target ≤3 iterations (precedent: 06 in 2 iterations Round 14, 07 in 3 iterations Round 21); a fourth iteration triggered by a real defect is acceptable and does not invalidate the AC.
  - Positive Tests (expected to PASS):
    - Final Codex review artifact contains verdict AGREE/COMPLETE.
    - Every REQUIRED_CHANGE has a corresponding card / SKILL / outline / draft edit or a documented rejection.
    - All 16+ deterministic gates exit 0 post-review.
  - Negative Tests (expected to FAIL):
    - DISAGREE verdict without applied changes blocks AC-48.
    - REQUIRED_CHANGE without corresponding edit or rejection rationale blocks AC-48.

- AC-49: Manifest scaling smoke test at ~90 cards (66 + 24 nominal). Query set extended from the 6-query v2 baseline to add `CAPM`, `efficient frontier`, `beta`, `allocation`, `Sharpe`, `active risk`. Median latencies <50 ms target / 200 ms hard threshold (DEC-14 carryover).
  - Positive Tests (expected to PASS):
    - `python3 scripts/kb/smoke_manifest_scaling.py` exits 0 / PASS.
    - Each new query returns ≥1 hit from subcorpus 09.
    - Median-of-5 latency per query <50 ms.
  - Negative Tests (expected to FAIL):
    - A new query returning zero 09 hits fires the missing-expected-subcorpus assertion.
    - Median latency ≥200 ms triggers the hard-threshold investigation.

## Path Boundaries

Path boundaries define the acceptable range of implementation quality and choices.

### Upper Bound (Maximum Acceptable Scope)

The implementation includes 24 deliverable-ready 09 cards (DEC-15 target), 18-20 CFA-core cards (`primary-cfa`) plus 4-6 Cochrane/Pedersen-backed extension cards (`CFA Relevance: extension`); 6 ASCII diagram primitives (no IPS-funnel unless mandated by calibration); a single combined-volume outline and draft titled "Portfolio Management & Asset Pricing"; specialty SKILL with full keyword expansion and explicit precedence rules against 05 / 06 / 07 / 08 / 11 / 13 / 15; meta-router and INDEX promotion to "Four complete verticals"; manifest scaling smoke test extended with 6 new portfolio-mgmt queries; final Codex review reaching AGREE/COMPLETE within ≤3 iterations target. Zero new gate tooling; zero new diagnostic codes. Reuses all M0 cross-vertical infrastructure (shared style guide, source matrix `subcorpora` column, outline-coverage gate, rule registry, manifest builder, FTS5 manifest scaling).

### Lower Bound (Minimum Acceptable Scope)

The implementation includes 22 deliverable-ready 09 cards (DEC-15 lower-band fallback) covering only CFA L1 Vol.6 Readings 48-51 essentials plus minimum 2-3 extension cards (multifactor-pricing intuition + efficient-markets); 5 ASCII diagram primitives (efficient-frontier, CML, SML, factor-exposure-ladder, allocation-waterfall — no active-passive-tree if calibration deems it unnecessary); the combined volume outline and draft pass `--check-outline` and `check_volume_citations.py + --check-document --strict`; specialty SKILL exists; INDEX promoted to `complete / 22`; manifest smoke test extended with at least the 3 highest-priority new queries (CAPM, efficient frontier, allocation); final Codex review reaches AGREE/COMPLETE (iteration count not capped). All deterministic gates pass.

### Allowed Choices

- Can use: existing M0 cross-vertical infrastructure (`scripts/kb/lint_cards.py`, `build_manifest.py`, `check_volume_citations.py`, `check_source_matrix.py`, `check_rule_registry.py`, `smoke_manifest_scaling.py`, `_style_guide_common.md`, `_corpus_planning/05_source_matrix.md`); existing diagnostic codes (CITE-001..013, EPUB-001..003, NUM-001/002, OUTLINE-001/002, VOL-001/002, DEP-001..005, PRIM-001..006, SKILL-001/002, STYLE-001..003, FM-*); CFA Vol.6, Cochrane, Pedersen as anchor sources after audit; symbolic formulas in cards and book paragraphs; ASCII primitives ≤80 columns.
- Cannot use: EPUB sources (DEC-2 blacklist; EPUB-001/002/003 enforce); worked numerical examples (NUM-001/002 enforce; the 09 style guide adds explicit prohibition list including CAPM plug-in, portfolio-variance arithmetic, sample-covariance worked, Sharpe/Treynor/IR plug-ins, investor-A/B percent allocation prose); new gate tooling (the `Cannot use` constraint blocks linter regex changes — the `\d{2}[ab]?` extension that would enable a 09a/09b split is forbidden); subcorpus split into sibling directories (DEC-7 reactive policy carries over but split-pressure threshold is 28 cards; v3 plans 22-24); a stand-alone "asset pricing" volume separate from the portfolio-management volume; cross-link decoration (links must be load-bearing, not decorative — only when a paragraph would otherwise duplicate content).

> **Note on Deterministic Designs**: The plan is highly deterministic by virtue of mirroring 06/07/08; the upper and lower bounds differ only in card count (24 vs 22), primitive count (6 vs 5), and query-set size (6 vs 3 new queries). All other design choices are fixed by the existing M0 contract.

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

The pipeline mirrors v2's M1 (subcorpus 06) and M2 (subcorpus 07) milestones. Phase order:

1. **Source readiness (AC-34, AC-35).** Run `tools/audit_pdf_quality.py` against Cochrane + Pedersen; record SHA256 + audit_rating. Edit `_corpus_planning/05_source_matrix.md`: extend CFA Vol.6 row's `subcorpora` cell to `06, 07, 08, 09`; add Cochrane and Pedersen rows. Author `_source_role_map.md` mapping CFA Vol.6 R48-R51 page spans + Cochrane chapters + Pedersen spans to candidate card families. Each planned card declares intended `CFA Relevance` and `Source Stance` upfront.

2. **Planning artifacts (AC-36, AC-37, AC-38).** Author the dep-graph skeleton with 22-24 planned slots and explicit boundary notes. Author the 6 ASCII primitives, validating each fits within 80 columns and names don't collide with 06/07/08 registries. Author the style guide extending common, with explicit no-plug-in prohibition for CAPM / portfolio-variance / sample-covariance / Sharpe / Treynor / IR / investor-A-B-percent prose.

3. **First batch (AC-39, AC-40).** Author 5-7 dependency-clean cards anchored on CFA Vol.6 Readings 48-51. Run Codex calibration; apply or reject REQUIRED_CHANGES. Update `_style_guide.md`, `_dependency_order.md`, or `_source_role_map.md` with calibration lessons (precedent: Round 0 / Round 8 / Round 17 calibration bumps).

4. **Remaining batches (AC-41, AC-42).** Author 18-20 CFA-core cards across batches 2-4: factor models intuition, market efficiency, allocation, rebalancing, IPS L1-process, performance ratios, active-vs-passive. Then 4-6 extension cards (Cochrane theory + Pedersen efficient-markets) across batch 5. Strict-lint at every batch boundary; all `[UNCITED — verify]` resolved before AC-43.

5. **Closure + promotion (AC-43, AC-44, AC-45).** Run full deterministic gate stack. Author specialty SKILL listing all 22-24 cards with triggers and boundary routing. Promote in meta-router with explicit precedence rules; promote in INDEX with full count and "Four complete verticals" status.

6. **Volume + final review + scaling (AC-46, AC-47, AC-48, AC-49).** Author volume outline (pedagogical chapter ordering); author volume draft (paragraph-level citations). Final cross-vertical Codex review with boundary check against 05/06/07/08/11/13/15. Extend manifest scaling smoke-test with 6 new queries; run `smoke_manifest_scaling.py` at ~90 cards.

### Relevant References

- `.claude/knowledge/06_fixed_income_and_credit/` — 22-card vertical; reference for `_dependency_order.md`, `_diagram_primitives.md`, `_style_guide.md` shape.
- `.claude/knowledge/07_derivatives_and_volatility/` — 20-card vertical; reference for primitive registry (5 primitives) and SKILL.md shape.
- `.claude/knowledge/08_convertible_bonds/` — 24-card vertical; reference for upper-band card-count handling and AC-32 cross-link augmentation pattern.
- `.claude/knowledge/_style_guide_common.md` — shared style guide; 09 style guide declares `Extends: ../_style_guide_common.md`.
- `_corpus_planning/05_source_matrix.md` — multi-vertical source matrix; AC-34 extends it.
- `_corpus_planning/06_rule_registry.md` — documented-rule registry; no new rows expected.
- `scripts/kb/lint_cards.py` — card linter; subcorpus-agnostic, used as-is.
- `scripts/kb/check_volume_citations.py` — volume-draft citation gate; supports `--strict` (Round 27) and surfaces document-mode WARNINGs (Round 26).
- `scripts/kb/smoke_manifest_scaling.py` — AC-33 manifest-scaling smoke test; extend QUERY_SPEC for AC-49.
- `volumes/cfa-quick-read-fi-volume-outline.md` and `volumes/fi-volume-draft.md` — 06 outline + draft templates.
- `volumes/cfa-quick-read-derivatives-volume-outline.md` and `volumes/derivatives-volume-draft.md` — 07 outline + draft templates.
- `plans/cfa-quick-read-kb-plan-v2.md` — v2 closed plan documenting M0 infrastructure.
- `.humanize/rlcr/2026-05-05_03-22-01/goal-tracker.md` — v2 closure history (read-only reference; v3 starts a new RLCR loop with a new goal-tracker).
- `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf` (audit GOOD) and `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf` (audit GOOD) — anchor PDFs.

## Dependencies and Sequence

### Milestones

1. **M0 — Source readiness:** AC-34 → AC-35 (sequential).
   - Phase A: PDF audit + matrix extension + manifest CITE-012 mirror probe.
   - Phase B: Source-role map authoring with per-card `CFA Relevance` + `Source Stance` declarations.

2. **M1 — Planning artifacts:** AC-36, AC-37, AC-38 (parallel after M0).
   - Phase A: Dep-graph skeleton with boundary notes.
   - Phase B: Diagram primitives.
   - Phase C: Style guide.

3. **M2 — Card authoring:** AC-39 → AC-40 → AC-41 → AC-42 → AC-43 (sequential).
   - Phase A: First batch + Codex calibration.
   - Phase B: Remaining CFA-core batches; placeholder closure.
   - Phase C: Extension batches; full deterministic-gate closure.

4. **M3 — Promotion + Volume:** AC-44, AC-45, AC-46, AC-47 (sequential).
   - Phase A: Specialty SKILL.
   - Phase B: Meta-router + INDEX promotion.
   - Phase C: Volume outline.
   - Phase D: Volume draft.

5. **M4 — Final review + scaling:** AC-48, AC-49 (sequential).
   - Phase A: Final cross-vertical Codex review with boundary check.
   - Phase B: Manifest scaling smoke test at ~90 cards.

Dependencies between milestones: M0 must close before M1; M1 must close before M2 (AC-37 primitives are referenced by first-batch cards in AC-39); M2's full closure (AC-43) must precede M3 (specialty SKILL needs final card list); M3 must precede M4 (final Codex review references the complete deliverable surface).

## Task Breakdown

Each task carries exactly one routing tag.

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task34 | Run `tools/audit_pdf_quality.py` against Cochrane + Pedersen; extend CFA Vol.6 row's `subcorpora` cell; add Cochrane + Pedersen rows; verify CITE-012 negative probe and manifest CITE-012 mirror | AC-34 | coding | - |
| task35 | Author `_source_role_map.md` mapping Vol.6 / Cochrane / Pedersen spans to candidate card families with per-card `CFA Relevance` + `Source Stance` declarations | AC-35 | coding | task34 |
| task36 | Author `_dependency_order.md` skeleton with 22-24 planned slots, explicit prerequisites, and boundary notes for 01/05/06/07/08/11/13/15 | AC-36 | coding | task35 |
| task37 | Author `_diagram_primitives.md` with 6 ASCII primitives ≤80 cols; validate name uniqueness against 06/07/08 registries | AC-37 | coding | task35 |
| task38 | Author `_style_guide.md` extending `_style_guide_common.md` with 09-specific PROHIBITED-PATTERNS, SOURCE-ROLE-POLICY, BOUNDARY-DISCIPLINE, DIAGRAM-INTERPRETATION rules | AC-38 | coding | task35 |
| task39 | Author first batch (5-7 cards) anchored on CFA Vol.6 R48-R51 with frontmatter `CFA Relevance: core` and `Source Stance: primary-cfa` | AC-39 | coding | task36, task37, task38 |
| task39a | Codex calibration on first batch; capture verdict + REQUIRED_CHANGES; apply or reject with rationale | AC-40 | analyze | task39 |
| task41a | Author batch 2 (CAPM/SML extensions, factor models intuition, market efficiency core) | AC-41 | coding | task39a |
| task41b | Author batch 3 (allocation process, rebalancing mechanics, IPS L1-process, performance ratios definitions, active-vs-passive decision) | AC-41 | coding | task41a |
| task42 | Author extension batch (Cochrane multifactor-pricing intuition; Pedersen efficient-markets-and-anomalies; up to 4 extension cards) | AC-42 | coding | task41b |
| task43 | Run full deterministic-gate stack (lint default + strict + check-deps + check-primitives + check-style-guide + check-skills + manifest + pytest); resolve any gate failures | AC-43 | coding | task42 |
| task44 | Author specialty SKILL at `.claude/skills/understanding-portfolio-management-and-asset-pricing/SKILL.md` listing all 22-24 cards | AC-44 | coding | task43 |
| task45 | Promote 09 in `navigating-cfa-kb/SKILL.md` (specialty paragraph + precedence rules); update `INDEX.md` (count, total-authored, Status section) | AC-45 | coding | task44 |
| task46 | Author volume outline at `volumes/cfa-quick-read-pm-volume-outline.md` with pedagogical chapter ordering and full leaf coverage; pass `--check-outline` | AC-46 | coding | task43 |
| task47 | Author volume draft at `volumes/pm-volume-draft.md` with paragraph-level citations; pass `check_volume_citations.py` and `--check-document --strict` | AC-47 | coding | task46 |
| task48 | Cross-vertical Codex review of complete 09 deliverable with boundary check against 05/06/07/08/11/13/15; apply REQUIRED_CHANGES; reach AGREE/COMPLETE | AC-48 | analyze | task45, task47 |
| task49 | Extend `smoke_manifest_scaling.py` QUERY_SPEC with CAPM, efficient frontier, beta, allocation, Sharpe, active risk; run at ~90 cards | AC-49 | coding | task48 |

## Claude-Codex Deliberation

### Agreements

- AC-34..AC-49 partition is the right operational shape (5 milestones, 16 ACs); each AC has a distinct closure artifact or gate.
- 22-24 card target band is defensible; lands at 88-90 authored cards from the current 66-card base, near the AC-49 manifest scaling target.
- Source choices are credible: CFA Vol.6 (already authorized for 06/07/08), Cochrane (audit GOOD: 1575 cpp / 553 pages), Pedersen (audit GOOD: 2009 cpp / 369 pages).
- Source-role policy: CFA primary for L1-core; Cochrane primary only for theory-extension; Pedersen supporting for CFA-core, primary only for market-efficiency / active-management extension.
- Boundary discipline against 05 / 06 / 07 / 08 / 11 / 13 / 15 is sufficient with the explicit deferral rules in DEC-18 / DEC-19 / DEC-20.
- The 6-primitive set (efficient-frontier, CML, SML, factor-exposure-ladder, allocation-waterfall, active-passive-decision-tree) covers the visual spine without overfitting; IPS-funnel deferred unless calibration mandates.
- Pre-resolved DECs (DEC-15..DEC-21) are directionally correct and preserve CFA as the core L1 authority.

### Resolved Disagreements

- AC-48 hard ≤3 iterations cap → reworded to "target ≤3 iterations; closure requires AGREE/COMPLETE": Codex disagreed with the hard cap on the grounds that a fourth iteration triggered by a real defect should not invalidate the AC. Resolution: iterations are a target; AGREE/COMPLETE is the closure condition. (Source: Codex round 1 DISAGREE.)
- Gate command paths in AC-43, AC-46, AC-47 → made executable: Codex flagged shorthand `--check-outline` / `--check-document` without paths. Resolution: every command in the AC test list now names the explicit path argument. (Source: Codex round 1 REQUIRED_CHANGES.)
- AC-43 gate stack → expanded to include `--check-deps`, `--check-primitives`, `--check-style-guide`, `--check-skills`: Codex flagged that the M1 artifacts have their own gates that default `--strict` does not exercise. Resolution: all sub-gate commands are now explicitly listed. (Source: Codex round 1 REQUIRED_CHANGES.)
- AC-41 / AC-42 boundary between CFA-core and extension cards → made explicit: Codex flagged that listing `market-efficiency` and `active-vs-passive-decision` in AC-41 (CFA-core) while DEC-17 allows Pedersen primary for those topics could cause source-role drift. Resolution: AC-41 CFA-core cards must declare `Source Stance: primary-cfa`; Pedersen-primary cards on the same general topic (efficient-markets-and-anomalies) live in AC-42 as `CFA Relevance: extension`. (Source: Codex round 1 REQUIRED_CHANGES.)
- AC-34 manifest CITE-012 mirror probe → added: Codex flagged that source authorization should be checked at both linter and manifest layers. Resolution: AC-34 now explicitly tests both `check_source_matrix.py` exit and `build_manifest.py --quiet --retraction-check` exit. (Source: Codex round 1 REQUIRED_CHANGES.)

### Convergence Status

- Final Status: `converged`
- Convergence rounds executed: 1 (Codex returned AGREE on overall structure, 4 REQUIRED_CHANGES applied, 5 OPTIONAL_IMPROVEMENTS — 4 applied, 1 deferred to first-batch calibration as a calibration-driven refinement, 0 UNRESOLVED).

## Pending User Decisions

The user has standing instruction to delegate all DECs to the agent for autonomous resolution via Codex consultation. Each DEC below is therefore RESOLVED before plan execution begins; the resolution status acts as the authoritative answer for the RLCR loop.

- DEC-15: 09 card-count target.
  - Claude Position: 22-24 card band, 24 target.
  - Codex Position: 22-24 band, 24 default.
  - Tradeoff Summary: 22 minimum supports CFA-core coverage; 24 mid-band lands at 90 authored cards (manifest scaling target) and gives room for 4 extension cards.
  - Decision Status: `RESOLVED — 24-card target; 22-24 band acceptable.`

- DEC-16: Cochrane primary for extension cards.
  - Claude Position: yes after audit GOOD/OK.
  - Codex Position: yes, only for cards declared `CFA Relevance: extension` after PDF audit passes.
  - Tradeoff Summary: Cochrane is foundational asset-pricing theory; allowing primary status preserves citation rigor while extension-only restriction prevents displacing CFA as the core L1 authority.
  - Decision Status: `RESOLVED — Cochrane primary allowed only for extension cards; CFA-core cards must use primary-cfa.`

- DEC-17: Pedersen role.
  - Claude Position: supporting for CFA-core; primary for active/efficient-markets extension.
  - Codex Position: same.
  - Tradeoff Summary: Pedersen's strengths are market microstructure / hedge-fund-style alpha; not the right primary anchor for CFA-core process cards.
  - Decision Status: `RESOLVED — Pedersen supporting for CFA-core; primary only for market-efficiency / active-management extension cards.`

- DEC-18: IPS in 09 vs deferral to 13.
  - Claude Position: one L1-process card in 09; wealth detail to 13.
  - Codex Position: same.
  - Tradeoff Summary: IPS is L1 portfolio-management process content; private-wealth and institutional mandate detail belongs in 13.
  - Decision Status: `RESOLVED — one L1-process IPS card in 09 (covers purpose, objectives, constraints); private-wealth and institutional detail deferred to 13.`

- DEC-19: Performance measurement scope in 09.
  - Claude Position: definitions only (Sharpe / Treynor / IR); attribution / GIPS to 15.
  - Codex Position: same.
  - Tradeoff Summary: Performance ratios are needed for portfolio-selection context (CAPM-adjacent); attribution and GIPS are downstream and warrant their own vertical.
  - Decision Status: `RESOLVED — Sharpe / Treynor / IR ratio definitions only; attribution and GIPS deferred to 15.`

- DEC-20: Factor models scope.
  - Claude Position: one core intuition card (factor exposure) + one extension card (multifactor pricing); equity-factor implementation to 05.
  - Codex Position: same.
  - Tradeoff Summary: Factor exposure is L1-core intuition; multifactor pricing is extension theory; security-level factor implementation is equity territory.
  - Decision Status: `RESOLVED — one core (pm-beta-and-factor-exposure) + one extension (pm-multifactor-asset-pricing-intuition); equity-factor implementation deferred to 05.`

- DEC-21: Volume title.
  - Claude Position: keep "Portfolio Management & Asset Pricing".
  - Codex Position: keep, but ensure outline visibly balances both halves.
  - Tradeoff Summary: Title accurately reflects the dual scope; pedagogical chapter ordering must visibly balance management process content with asset-pricing theory.
  - Decision Status: `RESOLVED — keep "Portfolio Management & Asset Pricing"; AC-46 outline reviewer must verify both halves are visibly represented.`

## Implementation Notes

### Code Style Requirements

- Implementation code, card body text, volume-draft prose, and inline comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", "task34", "task39a", or similar workflow markers.
- These terms are for plan documentation only, not for the resulting cards / volume / SKILL files.
- Use descriptive, domain-appropriate naming in card filenames (e.g., `pm-portfolio-perspective.md`, not `ac39-card1.md`), in card sections, and in volume chapter titles.
- BitLesson references in card frontmatter or body are allowed only when documenting a recurring discipline (e.g., BL-20260504-marker-resolution-check carryover); they are not plan-progress markers.

--- Original Design Draft Start ---

# Methodology-Mirror Replica For Portfolio Management Subcorpus 09

## Original Idea

Author subcorpus 09 (Portfolio Management & Asset Pricing) — the fourth complete vertical in the CFA Quick-Read Series, mirroring the proven 06 / 07 / 08 single-vertical pipeline. Codex selected 09 over alternatives because: (a) CFA L1 weight ~5-8% with high-leverage bridge concepts (diversification, CAPM, factor exposure, allocation, risk budgeting); (b) diagram-first content fits Critical Rule 1 (no worked numerical examples) — efficient frontier geometry, capital market line, security market line, beta decomposition, allocation waterfalls, active-vs-passive decision trees all admit clean ASCII treatments; (c) source already authorized — `CFA_2022_Level_I_Volumes_1-6.pdf` covers L1 portfolio management readings (Vol.6) and is in `_corpus_planning/05_source_matrix.md`; (d) high cross-link density with the three closed verticals — fixed-income duration/credit becomes portfolio exposure, derivatives become hedging/overlay, convertibles become hybrid allocation. Goal: 20-26 cards in `.claude/knowledge/09_portfolio_management_and_asset_pricing/`, plus volume outline + draft under `volumes/`, plus specialty SKILL + meta-router + INDEX promotion, all with no `[UNCITED — verify]` placeholders and Codex AGREE/COMPLETE final review. Re-use M0 cross-vertical infrastructure as-is (shared style guide, source matrix, outline-coverage gate, rule registry, manifest scaling); no new gate tooling expected. Anchor on CFA Vol.6 readings for portfolio management and quantitative risk/return; secondary anchors (Bodie+Kane+Marcus or Maginn institutional) added only if a CFA-primary first pass leaves a structural gap. Constraint inheritance: forbid EPUB citations (DEC-2 EPUB-blacklist); allow `[UNCITED — verify]` only during drafting iterations and not in deliverable cards (CITE-008 ERROR / CITE-013 WARNING gate); cross-subcorpus boundary discipline (place CDS / CVA / XVA references against 06; place Greeks / vol references against 07; place hybrid-security references against 08).

## Primary Direction: Methodology-Mirror Replica

### Rationale

Replays the exact 06/07/08 single-vertical pipeline shape (dep-graph-first → batches → SKILL → outline → draft → final review) without structural innovation, optimizing for predictable RLCR-loop closure latency.

### Approach Summary

Replicate the proven 06/07/08 single-vertical pipeline as a deterministic gate-first sequence, with zero structural innovation:

**Phase 1 — Source matrix extension (AC-14 precedent).** Extend `_corpus_planning/05_source_matrix.md` to add `09` to the `subcorpora` cell of existing CFA L1 Vol.6 row (already in matrix). If on-disk Cochrane (`09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf`) and Pedersen (`Pedersen_2015_Efficiently_Inefficient.pdf`) PDFs survive `tools/audit_pdf_quality.py` rating ≥ OK, add new rows authorizing them for subcorpus 09. CITE-012 negative probe verifies a 09-card cannot cite an unauthorized source.

**Phase 2 — Planning artifacts (AC-21 / AC-29 analog).** Author three scaffold files under `.claude/knowledge/09_portfolio_management_and_asset_pricing/`: `_dependency_order.md` (skeleton DAG; populated during first-batch authoring), `_diagram_primitives.md` (5-7 unique-named ASCII primitives ≤80 cols: efficient-frontier-curve, capital-market-line, security-market-line, allocation-waterfall, factor-exposure-ladder, IPS-funnel, active-passive-decision-tree), and `_style_guide.md` (declares `Extends: ../_style_guide_common.md` and documents 09-specific topical content: source authorization scope, cross-subcorpus boundary discipline per DEC-12, CFA Relevance hint guidance).

**Phase 3 — Card authoring in dependency-clean batches (AC-22 / AC-30 analog).** First batch: 5-7 cards anchored on CFA L1 Vol.6 readings 48-51 (portfolio management, risk-return Part I/II, planning), prerequisites resolving only to `none` or first-batch members. Topics: pm-portfolio-perspective, pm-return-and-risk-fundamentals, pm-diversification-and-correlation, pm-efficient-frontier, pm-capital-market-line. Each batch closes with a Codex calibration round (RLCR `task22a`/`task30a` analog); REQUIRED_CHANGES applied or rejected with rationale. Subsequent batches build to 22-26 total: CAPM and SML (batch 2), factor models and APT (batch 3), allocation/rebalancing/IPS (batch 4), active-vs-passive and performance attribution (batch 5).

**Phase 4 — Specialty SKILL + meta-router + INDEX promotion (AC-24 / AC-31 task31 analog).** New `.claude/skills/understanding-portfolio-management-and-asset-pricing/SKILL.md` enumerating every 09 card by relative path; meta-router `navigating-cfa-kb/SKILL.md` 09 row promoted from skeleton to full Curriculum-core paragraph; `INDEX.md` 09 row changed from `empty/0` to `complete/N`, total-authored bumped from 66 to ~90, Skills→subcorpus map extended, Status section rewritten from "Three complete verticals" to "Four complete verticals".

**Phase 5 — Volume outline + draft (AC-25 / AC-26 / AC-31 task31b/c analog).** `volumes/cfa-quick-read-portfolio-volume-outline.md` with 6-8 chapters covering all 09 cards in leaves; `lint_cards.py --check-outline` exits 0. `volumes/portfolio-volume-draft.md` (~100-120 KB / 6-8 chapters per AC-19), every non-heading paragraph carries terminal `**Source:**` evidence or anchored `[Backing card](../.claude/knowledge/09_*/<card>.md#section)` link; both AC-26-pattern closure gates (`check_volume_citations.py` and `lint --check-document --strict`) exit 0.

**Phase 6 — Final cross-vertical Codex review (AC-27 / AC-31 task31a analog).** Two-to-three iteration Codex review of the complete 09 card set, outline, and draft, with cross-subcorpus boundary check + subcorpus-08 quality bar (per DEC-11). REQUIRED_CHANGES applied in-place; AGREE/COMPLETE within ≤3 iterations target.

**Affected components.** Source matrix +3 rows; new directory `.claude/knowledge/09_portfolio_management_and_asset_pricing/` with 22-26 cards + 3 scaffolds; new `.claude/skills/understanding-portfolio-management-and-asset-pricing/`; one-line edits to `INDEX.md` and `navigating-cfa-kb/SKILL.md`; two new files under `volumes/`. Zero changes to gate tooling.

### Objective Evidence

- `.claude/knowledge/06_fixed_income_and_credit/` (22 cards, `_dependency_order.md`, `_diagram_primitives.md` with 5 primitives, `_style_guide.md` extending common guide) and `.claude/knowledge/07_derivatives_and_volatility/` (20 cards, parallel structure) and `.claude/knowledge/08_convertible_bonds/` (24 cards, parallel structure) — three identical scaffolds proving the pipeline is replicable across topic domains.
- `scripts/kb/lint_cards.py` (~1500 lines, 41+ diagnostics) and `scripts/kb/build_manifest.py` and `scripts/kb/check_volume_citations.py` are subcorpus-agnostic — `_SUBCORPUS_DIR_RE` matches any `<NN>_<topic>` directory; no 09-specific code paths needed.
- `_corpus_planning/05_source_matrix.md` already restructured (AC-14): `subcorpora` column lists authorized topic codes; CFA L1 Vol.6 row exists; multi-vertical extensions on Hull, Glasserman are precedent for adding `09`.
- `.claude/knowledge/_style_guide_common.md` (147 lines, 11+ stable Rule IDs) is inherited via `Extends:` declaration; 06/07 already inherit it.
- `_corpus_planning/06_rule_registry.md` covers all shared rules; no new registry rows expected for 09.
- `scripts/kb/smoke_manifest_scaling.py` profiled 66-card manifest at 0.02-0.05 ms median latency (well under 50 ms target / 200 ms hard threshold per DEC-14); scaling to ~90 cards expected to remain sub-linear with no profiling work needed.
- `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf` and `Pedersen_2015_Efficiently_Inefficient.pdf` already on disk under the topic directory; CFA Vol.6 in `CFA_Program_Curriculum/`.
- `plans/cfa-quick-read-kb-plan-v2.md` documents the methodology-pipeline explicitly; subcorpus 06 closed in 9 RLCR rounds (Rounds 5-14), subcorpus 07 in 7 rounds (Rounds 15-21) — predicted 4-7 rounds for 09.
- `.claude/skills/navigating-cfa-kb/SKILL.md` already enumerates 09 in the 17-area routing table with placeholder trigger keywords (Markowitz, CAPM, Fama-French, Sharpe, IPS, Cochrane); promotion to populated row is one-line edit.

### Known Risks

- **CFA Vol.6 page-range gap.** Cochrane and Pedersen anchor asset-pricing theory; CFA Vol.6 Readings 48-51 anchor practitioner allocation/IPS content. First-batch Codex calibration may flag a "practitioner allocation processes and client constraints" gap that neither secondary source directly anchors. Mitigation: `[UNCITED — verify]` placeholder during drafting (permitted under DEC-8), resolve before AC-23/26 closure either by acquiring Maginn institutional text or by re-anchoring on existing sources at the intuition level they support.
- **Diagram-primitive scope inflation.** The 7-primitive candidate list (efficient-frontier, CML, SML, allocation-waterfall, factor-exposure-ladder, IPS-funnel, active-passive-tree) may exceed the 5-primitive baseline used by 06/07. PRIM-001 enforces ≤80 cols; some allocation-waterfall variants may need multi-panel layout that fits the column constraint without losing clarity. Mitigation: invest design-time on 80-col ASCII proofs of concept before locking the registry.
- **Active-vs-passive decision-tree readability tradeoff.** Single decision-tree diagram + card body risks either over-compression (unreadable tree) or over-length (>220-line split threshold). Mitigation: split into two cards — one decision-tree-anchored, one factor-decomposition-anchored — per 06/07 precedent (e.g., separate spot/par/forward curves card from term-structure-theories card).
- **Cross-vertical inbound link surfacing late.** Once 09 cards exist, 06/07/08 cards may benefit from inbound `Repo touchpoints:` references — but AC-32 (existing 08-only audit) doesn't cover 09 inbound. Mitigation: scope a `task32-extended` deliverable in the new plan to extend AC-32-style audit retroactively, or accept that inbound cross-links are added on-demand in future review-phase rounds.
- **AC-23/26 closure latency variance.** Predicted 4-7 RLCR rounds based on 06/07 precedent, but unforeseen Codex feedback (e.g., factor-model rigor disputes, active-vs-passive tone questions) could extend the cycle. Mitigation: plan budgets 1-2 defensive review-phase rounds post-closure as 06/07 did.

## Alternative Directions Considered

### Alt-1: CFA-L1-Reading-Mirror

- Gist: Map every 09 card 1:1 to a CFA L1 Vol.6 reading or LOS subsection (R48 → one card, R49 → one card, etc.) rather than to a concept-dep-graph node. Volume outline chapters mirror reading order rather than concept clustering. Optimizes for exam-prep fidelity and CFA-curriculum traceability over conceptual cohesion or cross-link reuse.
- Objective Evidence:
  - `.claude/knowledge/06_fixed_income_and_credit/` houses 22 cards mapping to 6 CFA Vol.5 readings (~3.7 cards/reading), not 1:1 — example: Reading 45 (Embedded Options) is cited by 4 separate cards. Precedent is MANY-to-ONE, not 1:1.
  - `.claude/knowledge/07_derivatives_and_volatility/` only 1 of 20 cards anchors to CFA Vol.5 R45 directly; primary anchors are Hull and Glasserman.
  - `volumes/cfa-quick-read-fi-volume-outline.md` chapters are concept-titled (e.g., "What a Vanilla Bond Is") not reading-titled.
  - CFA Vol.6 readings 48-51 each bundle 3-9 LOS, so a 1:1 reading-mirror with only 4 cards would be drastically under-granular versus the 22-card 06 / 20-card 07 baseline.
- Why not primary: Existing 06/07 precedent contradicts 1:1 mapping; a 4-card reading-mirror is too sparse for parity with the established 20-26-card-per-vertical band.

### Alt-2: Cross-Link-Hub Authoring

- Gist: Prioritize authoring the 5-8 cards that act as hubs into the closed 06/07/08 corpus (FI-duration-as-portfolio-exposure, derivative-as-overlay, convertible-as-hybrid-allocation) ahead of stand-alone portfolio-only material. Treat `Repo touchpoints:` density as the primary success metric; every Tier-1 hub card declares cross-vertical touchpoints from inception (mirroring Round 22 AC-32 retroactive augmentation of four cb-* cards).
- Objective Evidence:
  - Round 22 AC-32 added cross-vertical `Repo touchpoints:` to four cb-* cards: cb-credit-spread-machinery → fi-credit-spread-machinery + fi-default-models-and-recovery; cb-greeks-delta-gamma-vega → deriv-greeks-overview + deriv-delta-and-hedging + deriv-vega-and-theta; cb-volatility-surface → deriv-implied-volatility + deriv-vol-surface-anatomy + deriv-local-volatility — direct precedent for hub-card authoring.
  - `.claude/skills/navigating-cfa-kb/SKILL.md` already has 09 row with trigger keywords (Markowitz, CAPM, Fama-French, Sharpe, IPS, Cochrane); routing rule explicitly maps portfolio-theory queries to subcorpus 09.
  - `scripts/kb/check_volume_citations.py` cross-subcorpus link resolution (AC-16) is proven and tested for relative-path links across `.claude/knowledge/<NN>_*/` boundaries.
  - Idea brief (d) explicitly frames 09 as a hub: "FI duration becomes portfolio exposure; derivatives become hedging/overlay; convertibles become hybrid allocation."
- Why not primary: Hub-density is a flavor of the methodology-mirror's first-batch scope decisions rather than a competing pipeline shape; the primary direction subsumes this discipline as a Tier-1 card-scope guideline (synthesis note below).

### Alt-3: Theory-Practice Two-Volume Split

- Gist: Pre-commit to splitting 09 into two sibling subcorpora (`09a_asset_pricing_theory/` for CAPM/APT/factor models and `09b_portfolio_management_practice/` for IPS/allocation/rebalancing) before authoring begins, treating it as two parallel mini-verticals rather than one 24-card vertical.
- Objective Evidence:
  - DEC-7 in `plans/cfa-quick-read-kb-plan-v2.md` allows split for subcorpus 06 only if the dependency graph exceeds 28 cards; 06 closed at 22 cards and the split did NOT fire.
  - `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` define `_SUBCORPUS_DIR_RE = re.compile(r"^(\d{2})_[a-z][a-z0-9_]*$")` — this regex REJECTS any `09a` or `09b` directory; supporting the split would require regex change to `\d{2}[ab]?` in two files plus source-matrix `subcorpora` column extension.
  - `_corpus_planning/02_recommended_books.md` defines exactly 17 topic codes; `09` is a single entry; splitting requires enum extension or sibling notation that doesn't exist.
- Why not primary: Requires linter regex change in two files plus source-matrix and INDEX schema extensions, violating the idea brief's explicit constraint "no new gate tooling expected"; DEC-7 graph-informed (reactive) policy is the proven precedent — a pre-commit split has no precedent and unnecessarily doubles outline/draft/SKILL surface area.

### Alt-4: Diagram-Primitive-First Authoring

- Gist: Identify the 6-8 ASCII primitives that span CFA L1 portfolio content before the dep-graph or first-batch cards, then author cards as primitive-justifying nodes — treating diagrams as the spine and card scope as derivative of which primitive(s) the card instantiates.
- Objective Evidence:
  - `.claude/knowledge/06_fixed_income_and_credit/_diagram_primitives.md` declares 5 required primitives; `.claude/knowledge/07_derivatives_and_volatility/_diagram_primitives.md` declares 5; `.claude/knowledge/08_convertible_bonds/_diagram_primitives.md` declares 7.
  - `scripts/kb/lint_cards.py` `check_primitives()` enforces PRIM-001..006 (overwidth, drift, banned fence languages, declared-vs-instantiated hash, empty-body, registry membership); proven on 66 cards.
  - Goal-tracker Round 7 (AC-21 closure) and Round 16 (AC-29 closure) both confirm primitives were authored in the planning-artifacts phase BEFORE first-batch card authoring — gate-first sequencing already requires primitive-first authoring.
  - 06/07/08 cards each instantiate 1-2 primitives by literal copy; PRIM-002 detects drift.
- Why not primary: This is mostly a restatement of existing gate-first methodology (primitives ARE authored before first-batch per AC-21/AC-29 precedent); the primary direction already includes this phase. The novel angle — letting primitive scope drive card scope — is preserved in the synthesis note as a Phase-2 design discipline.

### Alt-5: Pedagogical-Stack Top-Down

- Gist: Order first-batch card declaration by reader-facing narrative (return → risk → trade-off → optimization → attribution) rather than by dependency-graph topological order, accepting forward-references inside the batch in exchange for first-card readability.
- Objective Evidence:
  - `scripts/kb/lint_cards.py` DEP-003 enforces first-batch closure via set-membership only (every prerequisite must resolve to a first-batch member or `none`); it does NOT enforce within-batch declaration order. Pedagogical reordering would not violate the gate.
  - `volumes/cb-volume-draft.md` chapter sequence (structure → valuation → credit → equity → arbitrage → geography) is pedagogical-narrative-driven, not dependency-graph-driven — so the volume layer already practices pedagogical ordering even when card declaration is topological.
  - 06, 07, 08 all declare first-batch cards in topological order (anatomy roots first); no closed subcorpus has used pedagogical-first declaration order.
- Why not primary: No closed-subcorpus precedent for explicit pedagogical reordering of first-batch declaration; risk surface (forward-references, outline alignment, primitive-definition order) is real and unforced. The primary direction preserves pedagogical narrative at the volume-outline + volume-draft layer (where 08 already does it), keeping the dep-graph topological as 06/07/08 did.

## Synthesis Notes

The five alternatives offer complementary refinements rather than orthogonal alternatives. **Cross-Link-Hub (Alt-2)** maps directly into the primary's first-batch scope decisions: card scope for the 5-8 hub cards (CAPM, factor exposure, allocation overlay, active-vs-passive) should explicitly enumerate `Repo touchpoints:` into 06/07/08 from inception, mirroring AC-32's Round-22 retroactive augmentation rather than deferring it to a future audit. **Diagram-Primitive-First (Alt-4)** is mostly already in the primary's gate-first sequencing per AC-21/AC-29 precedent; the residual angle worth preserving is investing gate-time on 80-column ASCII proofs-of-concept for the harder primitives (`factor-exposure-ladder`, `allocation-waterfall`) before committing the dep-graph topology, since these primitives may anchor multiple cards. **Theory-Practice Split (Alt-3)** is rejected as primary because it requires linter regex changes violating the "no new gate tooling" constraint; however its theory-vs-practice content axis is preserved as the natural batch boundary inside one vertical (Batch 1-3: theory — return/risk primitives → CAPM/SML → factor models; Batch 4-5: practice — IPS/allocation/rebalancing/attribution). **Pedagogical-Stack (Alt-5)** is rejected as primary because no closed subcorpus has used pedagogical-first declaration order; however the volume-outline (AC-25 analog) and volume-draft (AC-26 analog) chapter ordering will follow pedagogical narrative as `volumes/cb-volume-draft.md` already does, keeping the dep-graph topological as 06/07/08 did. **CFA-L1-Reading-Mirror (Alt-1)** is rejected as primary because the 06/07 precedent contradicts 1:1 reading-to-card mapping (06 uses 22 cards for 6 readings); however reading-page-range citations remain mandatory in every card's `Primary raw source:` field, ensuring exam-fidelity at the citation level even when the card boundary is concept-driven.

--- Original Design Draft End ---
