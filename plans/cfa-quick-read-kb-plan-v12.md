# CFA_reading v12 — Subcorpus 10 Behavioral Finance Closure with Track-B Pre-Work and Track-A Cross-Vertical future-10 Closure

## Goal Description

Close subcorpus 10 (Behavioral Finance) as the **11th Codex-verified-complete vertical** under the gate-first pipeline established across v1–v11, anchored on Shleifer 2000 *Inefficient Markets* and Gennaioli + Shleifer 2018 *A Crisis of Beliefs* as Primary sources, Hart + Mas-Colell *Simple Adaptive Strategies* as Supporting, and (per DEC-1 RESOLVED) the CFA L1 combined PDF + the OCR notes admit-extended as additional Primary anchors. Bundle this with **Track-B pre-work** that extends the CFA L1 matrix row to authorize {04, 10, 12} and the OCR notes matrix row to authorize {10}, reconciles the Vol.3-vs-Vol.4 anchor conflict at `.claude/knowledge/INDEX.md:16`, and sweeps the 6 located "219 cards" stale references in active-status documents — so v13 (subcorpus 04 Corporate Finance) and v14 (subcorpus 12 Alternative Investments) can launch with the source matrix pre-authorized. **Track-A1+A2 cross-vertical closure** rewrites at least 5 substantive content-card `future-10` deferrals into concrete `be-*.md` cross-links and at least 30 infrastructure-file `future-10` rewrites across the `02/03/05/09` knowledge directories, mirroring the v11 Round 8 AC-20 Phase A/B pattern. Final state (post-v15 baseline 248 cards + 15-20 v12 BF cards): **11 closed verticals (≥263 cards lower bound, ≥268 upper bound)**, CFA L1 matrix authorized for {01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 17}, OCR notes authorized for {01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 17}, full-repo `future-10` occurrence count reduced by at least 35, and Codex final review at AGREE/COMPLETE or AGREE_WITH_CHANGES_APPLIED.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: M0 source-policy lock and matrix preflight
  - Track B (a) extends the CFA L1 combined-PDF row at `_corpus_planning/05_source_matrix.md:168` from `01, 02, 03, 05, 06, 07, 08, 09, 11, 17` to `01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 17` (adds 04, 10, 12 per DEC-1 RESOLVED).
  - Track B (a') extends the OCR notes row at `_corpus_planning/05_source_matrix.md:175` from `01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 17` to `01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 17` (adds 10).
  - Track B (a'') audits `notes/CFA_note_2.ocr.pdf` for pages that genuinely cover behavioral content (overconfidence in equity contexts, biases in fixed-income decisions, anchoring in risk-budget allocation, etc.). If pages are identified, add a new behavioral-chapter row to `.claude/knowledge/_cfa_note_2_chapter_ledger.md` with the page range and tentative `be-*` card basenames. If none are identified, document the "admit-only-defensive" state explicitly in `_corpus_planning/08_subcorpus_10_stance_vocabulary.md`.
  - New file `_corpus_planning/08_subcorpus_10_stance_vocabulary.md` authored following the `07_subcorpus_08_stance_vocabulary.md` pattern: declares per-10 admissible primary stances {primary-shleifer, primary-gennaioli-shleifer, primary-cfa, primary-cfa-notes} plus supporting-only allowing Hart+Mas-Colell.
  - Positive Tests (expected to PASS):
    - `python scripts/kb/check_source_matrix.py` exits 0 after the matrix edits.
    - The new `08_subcorpus_10_stance_vocabulary.md` file exists, lists exactly 4 admissible primary stances + 1 supporting source, and references each by exact matrix-row path.
    - A sample be-card declaring `Source Stance: primary-shleifer` with `Primary raw source: 10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf pp.5-25` lints clean.
  - Negative Tests (expected to FAIL):
    - A sample be-card declaring `Source Stance: primary-mcneil` (a per-11 stance) fails FM006 (cross-vertical stance leak).
    - A sample 04-corporate-finance card citing CFA L1 BEFORE Track B (a) lands fails CITE-012 (regression baseline).

- AC-2: Per-10 FM006 stance enforcement with primary-source coupling
  - `ALLOWED_SOURCE_STANCE` in `scripts/kb/lint_cards.py` is extended with `primary-shleifer` and `primary-gennaioli-shleifer`.
  - A new per-10 FM006 branch added in `scripts/kb/lint_cards.py` (positioned near the existing per-11 branch around line 1093) and mirrored in `scripts/kb/build_manifest.py` (near the existing per-11 mirror around line 1057). Admissible per-10 primary stances: {primary-shleifer, primary-gennaioli-shleifer, primary-cfa, primary-cfa-notes}; the supporting-only stance remains globally available. Banned: all other primary-* stances + the legacy {theoretical, practitioner, mixed} vocabulary.
  - A new FM006-COUPLING enforcement: constants `SHLEIFER_PDF`, `GENNAIOLI_SHLEIFER_PDF`, `CFA_L1_PDF`, `CFA_NOTES_OCR_PDF` are added to both `lint_cards.py` and `build_manifest.py`. The branch reads `primary_raw = card.frontmatter.get("Primary raw source", "").strip()` and enforces the (stricter-than-mcneil) `startswith` coupling: a stance of `primary-shleifer` requires `primary_raw.startswith(SHLEIFER_PDF)`; `primary-gennaioli-shleifer` requires startswith `GENNAIOLI_SHLEIFER_PDF`; `primary-cfa` requires startswith `CFA_L1_PDF`; `primary-cfa-notes` requires startswith `CFA_NOTES_OCR_PDF`. Coupling violations emit a `FM006-COUPLING` diagnostic with the expected-vs-actual PDF path.
  - At least 12 new fixtures added to `scripts/kb/tests/test_fm006_per_vertical_stance.py`: 4 admission (each stance correctly coupled to its PDF), 4 wrong-primary negatives (each stance declared but cites the wrong PDF), 4 cross-subcorpus rejections (per-10 stance declared on 01/02/11/17 cards). Each fixture has a mirror that asserts `build_manifest.py` behaves identically on the same input.
  - Positive Tests:
    - The 4 admission fixtures pass (correctly-coupled per-10 stances are accepted by both `lint_cards.py` and `build_manifest.py`).
    - All existing per-02 and per-11 fixtures continue to pass.
  - Negative Tests:
    - Each wrong-primary fixture fails with `FM006-COUPLING` diagnostic naming the expected PDF.
    - Each cross-subcorpus fixture fails with `FM006` (stance not admissible for the declared subcorpus).

- AC-3: Per-10 role-map activation and SCOPE-001/002/003 protection
  - `_ROLE_MAP_ACTIVATED_SUBCORPORA` registry at `scripts/kb/_lint_misc_gates.py:332-343` extended with the entry `"10_behavioral_finance": "be"`.
  - The `be-` basename prefix is verified already present in `scripts/kb/build_html_volumes.py:756` `_KB_CARD_BASENAME_PREFIXES` tuple (DEC-2 RESOLVED; no edit required to that tuple).
  - Positive Tests:
    - `python scripts/kb/lint_cards.py --check-role-map` detects all be-cards.
    - `python scripts/kb/lint_cards.py` over the full corpus exits 0 after per-10 role-map authoring.
  - Negative Tests:
    - A be-card lacking a row in `.claude/knowledge/10_behavioral_finance/_source_role_map.md` fails SCOPE-001.
    - A role-map row pointing to a missing be-card fails SCOPE-002.
    - A duplicate role-map row for the same be-card fails SCOPE-003.

- AC-4: Per-10 deliverable infrastructure set (5 underscore-prefixed files)
  - `.claude/knowledge/10_behavioral_finance/_dependency_order.md`: acyclic prerequisite DAG covering all 15-20 cards.
  - `.claude/knowledge/10_behavioral_finance/_diagram_primitives.md`: at least 4 primitives. Candidate set: `behavioral-bias-taxonomy` (decision tree), `limits-of-arbitrage-activation` (decision tree), `sentiment-vs-fundamentals-divergence` (price-path diagram), `belief-driven-credit-cycle-feedback` (loop diagram), optional 5th `investor-clientele-segmentation` (table-driven decision).
  - `.claude/knowledge/10_behavioral_finance/_style_guide.md`: extends `_style_guide_common.md`; explicitly declares the per-10 source-marker set (see AC-7) and the per-10 BOUNDARY-DISCIPLINE section.
  - `.claude/knowledge/10_behavioral_finance/_source_role_map.md`: one row per be-card with source attribution and stance.
  - `.claude/knowledge/10_behavioral_finance/_chapter_overviews.md`: contains a `CHAPTER_OVERVIEW_MAP_V1` JSON block following the 02/05/06/07/08/09/11 pattern.
  - Positive Tests:
    - `python scripts/kb/lint_cards.py --check-deps`, `--check-primitives`, `--check-style-guide` all exit 0.
    - The `TRANS-002-EXPLICIT-MAP` diagnostic validates the `_chapter_overviews.md` JSON block.
  - Negative Tests:
    - A dependency cycle in `_dependency_order.md` fails `--check-deps` (DEP-004/005).
    - A primitive declared in `_diagram_primitives.md` that no be-card instantiates fails the new per-card primitive-coverage test (AC-6.1).

- AC-5: Specialty SKILL.md router + navigating-cfa-kb meta-router upgrade
  - New `.claude/skills/understanding-behavioral-finance/SKILL.md` authored. Behavioral-specific trigger vocabulary: noise trader, limits to arbitrage, sentiment, overreaction, representativeness heuristic, diagnostic expectations, belief-driven crisis, behavioral anomaly, herding, overconfidence, loss aversion, neglected risk. The router section enumerates all 15-20 be-cards.
  - `.claude/skills/navigating-cfa-kb/SKILL.md` upgraded: (a) preamble specialty-skill list adds "behavioral-finance"; (b) the subcorpus-10 row in the per-vertical table (lines 28-48) updated from "empty | 0 cards" to "11th closed | <actual count>" with specialty-router pointer; (c) routing rules (lines 50-64) add the behavioral entry pattern.
  - Positive Tests:
    - `python scripts/kb/lint_cards.py --check-skills` exits 0; both SKILL.md files reference every be-card.
    - A user query matching behavioral-specific vocabulary routes to `understanding-behavioral-finance` per the SKILL trigger rules.
  - Negative Tests:
    - A be-card not listed in `understanding-behavioral-finance/SKILL.md` fails `--check-skills` with the SKILL-coverage diagnostic.
    - `navigating-cfa-kb` still showing "empty | 0 cards" for subcorpus 10 post-closure fails the Codex final-review consistency check.

- AC-6: Subcorpus 10 cards (15-20 deliverable-ready)
  - 15-20 be-cards authored across 2-3 dependency-clean batches under `.claude/knowledge/10_behavioral_finance/`. Anchor distribution: approximately 7-10 primary-shleifer (limits-of-arbitrage theory, noise-trader risk, sentiment-driven mispricing, value/momentum anomalies, two-model mispricing taxonomy); approximately 5-7 primary-gennaioli-shleifer (diagnostic expectations model, belief-driven crisis dynamics, credit-cycle feedback loops, neglected-risk underpricing); 0-2 primary-cfa or primary-cfa-notes (only if Track B (a'') identifies behavioral pages in the OCR notes or AC-7's calibration finds CFA L1 backdrop anchorable; otherwise these stances are admit-only-defensive); 2-3 cards using Hart+Mas-Colell as the supporting source (game-theoretic foundations of adaptive strategies, regret-matching crowd behavior).
  - All be-cards: lint-clean (zero NUM-*, DENS-001, EPUB-001..003 diagnostics); each card body contains at least one explicit primitive instantiation marker (see AC-6.1); each card declares Source Stance + at least 3 narrative source markers from the per-10 set (AC-7).
  - AC-6.1: Per-card primitive-coverage gate
    - New test `scripts/kb/tests/test_be_primitive_coverage.py` parses `.claude/knowledge/10_behavioral_finance/_diagram_primitives.md` for declared primitive names and asserts each be-card body contains at least one HTML comment matching the regex `<!-- primitive: ([a-z-]+) source: _diagram_primitives.md -->` where the captured name is one of the declared primitives. The comment MUST appear as the first line inside the fenced ASCII block that instantiates the primitive (matching the existing primitive-linter behavior; per Codex round-3 optional improvement).
    - Positive: every be-card has at least one well-formed primitive comment whose name is in the primitives library, placed as the first line inside the fenced ASCII block.
    - Negative: a card with no primitive comment, a malformed comment, or a comment whose name does not match any declared primitive fails the test.
  - Positive Tests:
    - `python scripts/kb/lint_cards.py` over all be-cards exits 0.
    - `python scripts/kb/build_manifest.py --retraction-check` exits 0 and the new manifest includes all 15-20 cards.
    - `pytest scripts/kb/tests/test_be_primitive_coverage.py` exits 0.
  - Negative Tests:
    - A worked-numeric calculation in a be-card body fails NUM-001.
    - A be-card paragraph lacking a `**Source:**` marker fails DENS-001.

- AC-7: Per-10 narrative-content style guide with calibration sub-criterion
  - The per-10 `_style_guide.md` declares the per-10 source-marker set: {ASSERTS, APPLIES, EXPLAINS, DOCUMENTS, PREDICTS}. Banned in v12: ethics-normative markers {REQUIRES, PROHIBITS, RECOMMENDS, PERMITS} (awkward for descriptive behavioral content) and math-flavored markers {PROVES, DECOMPOSES, ESTABLISHES} (inappropriate without deliberate justification in the card body, which v12 disallows).
  - A per-10 BOUNDARY-DISCIPLINE section follows the 02 economics template structure, explicitly partitioning topics into: Shleifer-owned (limits-of-arbitrage theory, two-model mispricing, noise-trader equilibrium); Gennaioli-Shleifer-owned (diagnostic expectations, belief-driven crisis); Hart+Mas-Colell-supporting (game-theoretic foundations, used only on adaptive-strategies cards); and per-DEC-1 CFA L1 / CFA-notes cards (only when Track B (a'') has identified anchorable content).
  - AC-7.1: Round-1 marker-set calibration sub-criterion
    - After Batch 1 closes with Codex calibration, the per-10 marker set is reviewed. If a narrative need surfaced that the 5-marker set cannot express, at most 2 additional behavioral-specific markers (e.g., MODELS, OBSERVES) may be added to per-10 `_style_guide.md` BEFORE Batch 2 begins; the addition is documented in the per-10 BitLesson.
    - Positive: per-10 marker set stable across Batch 2 + Batch 3 (no further additions after Round-1 calibration); Codex final review accepts the marker set.
    - Negative: more than 2 marker additions, or markers added AFTER Batch 2 begins, fails the calibration discipline.
  - Positive Tests:
    - `python scripts/kb/lint_cards.py --check-style-guide` exits 0.
    - A sample be-card body containing `**EXPLAINS:** Shleifer (2000) §3 pp.42-58: noise-trader risk creates a wedge between price and fundamental value.` passes.
  - Negative Tests:
    - A be-card body using `**PROVES:**` or `**REQUIRES:**` fails per-10 style-guide enforcement.

- AC-8: Volume outline + draft + chapter overviews
  - `volumes/cfa-quick-read-behavioral-finance-volume-outline.md`: 3-4 chapters; every leaf section maps to at least 1 be-card by relative path.
  - `volumes/bf-volume-draft.md`: final draft within the target 80-110 KB band (matching v11's actual 92,853-byte volume draft); every non-heading paragraph carries a `**Source:**` marker or an anchored `[Backing card](.../_chapter_overviews.md#chapter-N-overview)` link.
  - `.claude/knowledge/10_behavioral_finance/_chapter_overviews.md`: covered by AC-4; each chapter row in the JSON map corresponds to a volume-outline chapter.
  - Positive Tests:
    - `python scripts/kb/check_volume_citations.py volumes/bf-volume-draft.md` exits 0.
    - `python scripts/kb/lint_cards.py --check-document volumes/bf-volume-draft.md` exits 0.
    - File size of `volumes/bf-volume-draft.md` is in the inclusive byte range `[80*1024, 110*1024]`.
  - Negative Tests:
    - A non-heading paragraph without a `**Source:**` marker fails `check_volume_citations.py`.
    - An unresolved `[Backing card]` link (chapter anchor missing from `_chapter_overviews.md`) fails TRANS-001 (or TRANS-002 on the explicit-map path).
    - A volume draft of 50 KB or 150 KB falls outside the size band and fails the size check.

- AC-9: Manifest scaling smoke-test extension
  - `scripts/kb/smoke_manifest_scaling.py:97` `MIN_CARDS` updated manually after Batch 2 closure from 248 to `248 + actual_be_card_count` (lower bound 15 cards → 263; upper bound 20 cards → 268). Update is a one-line edit; no helper script required (per Codex round-2 confirmation).
  - A new constant `BEHAVIORAL_SUBCORPUS = "10_behavioral_finance"` is added to the QUERY_SPEC scope.
  - 8 new FTS5 predicates added to `QUERY_SPEC` entries with kind `behavioral_required`: `noise trader`, `limits of arbitrage`, `sentiment`, `overreaction`, `representativeness`, `diagnostic expectations`, `belief-driven crisis`, `behavioral anomaly`. Each predicate's expected hit-set MUST include at least one card from `BEHAVIORAL_SUBCORPUS` (not generic-any-hit).
  - Positive Tests:
    - `python scripts/kb/smoke_manifest_scaling.py` exits 0 with all 8 behavioral_required predicates returning at least 1 hit from `10_behavioral_finance`.
    - Median latency per query remains below the 50 ms DEC-14 target.
  - Negative Tests:
    - A behavioral_required predicate satisfied only by 02 or 09 cards (no 10 hit) fails the per-10 negative-test enforcement.
    - `MIN_CARDS = 248` with the post-v12 manifest of ≥263 cards triggers a stale-floor warning visible to the closure round.

- AC-10: Track B (b) Vol.3-vs-Vol.4 reconciliation
  - `.claude/knowledge/INDEX.md:16` 04_corporate_finance row updated from `CFA L1 Vol.4 (anchor TBD)` to a concrete Vol.3 reading-range anchor (e.g., `CFA L1 Vol.3 Readings 31-39`) verified against the CFA L1 combined-PDF Table of Contents. The TOC verification step is explicit: open the combined PDF, scroll to the Vol.3 split, capture the Corporate Finance reading numbers, and use those exact numbers.
  - Positive Tests:
    - INDEX.md:16 reads `Vol.3 Readings <verified-range>` and matches the matrix preamble line 131.
    - A grep for `Vol.4` in the 04_corporate_finance context returns no current-state matches.
  - Negative Tests:
    - INDEX.md still containing "Vol.4 (anchor TBD)" for 04 fails the doc-consistency check.

- AC-11: Track B (c) stale-219 doc sweep
  - Stale active-status card-count references (originally targeting "219 cards" pre-v12; the actual pre-v12 baseline is now 248 post-v13a/v14/v15) are updated post-v12 closure to the actual final count (between 263 and 268 inclusive): `README.md`, `STATUS.md`, `CLAUDE.md`, `.claude/knowledge/INDEX.md`, and any active-status references in the v11 plan file. Historical context in archived plan files (`plans/cfa-quick-read-kb-plan-v{1..10}.md`) and RLCR round summaries preserved unchanged (per Codex round-1 OPTIONAL_IMPROVEMENT).
  - "Ten verticals closed" wording updated to "Eleven verticals closed" wherever it refers to current state.
  - Positive Tests:
    - `grep -n "219 cards" README.md STATUS.md CLAUDE.md .claude/knowledge/INDEX.md` returns no current-state matches (historical-context matches must be preserved with explicit "as of v11 baseline" markers).
    - `grep -n "Ten verticals closed" README.md STATUS.md CLAUDE.md .claude/knowledge/INDEX.md` returns no current-state matches.
  - Negative Tests:
    - Any active-status document still claims "10 closed verticals" or "219 cards" as the current state.

- AC-12: Track A1+A2 cross-vertical future-10 closure
  - Track A1 (substantive): at least 5 content-card cross-link rewrites under `.claude/knowledge/02_economics`, `.claude/knowledge/03_financial_reporting_analysis`, `.claude/knowledge/05_equity`, `.claude/knowledge/09_portfolio_management_and_asset_pricing`. Each rewrites a `future-10` reference into a concrete be-card cross-link (e.g., `pm-active-management-alpha.md`'s `future-10` reference becomes a link to `be-limits-of-arbitrage.md`).
  - Track A2 (infrastructure): at least 30 occurrence-level rewrites across `_style_guide.md`, `_dependency_order.md`, `_source_role_map.md`, SKILL.md files within the same four subcorpora. Mirrors the v11 R8 AC-20 Phase A/B pattern.
  - Scan commands (precise per Codex round-2 review):
    - Substantive 4-dir scan: `rg -l "future-10" .claude/knowledge/02_economics .claude/knowledge/03_financial_reporting_analysis .claude/knowledge/05_equity .claude/knowledge/09_portfolio_management_and_asset_pricing` — baseline 41 files; target ≤36 files post-closure (≥5 file-level reductions).
    - Full-repo scan: `rg -n --hidden -g "*.md" -g "!.git" "future-10"` — baseline 55 files / 91 occurrences (Codex round-3 verified); target full-repo file count ≤15 AND occurrence count reduced by ≥35.
  - Allowed residual categories: (a) historical references in plan files `plans/cfa-quick-read-kb-plan-v{1..11}.md`; (b) `_chapter_overviews.md` cross-vertical pointers that redirect to other future-NN deferrals (e.g., a `future-10` pointer that explicitly redirects to a now-also-deferred `future-13`); (c) BitLesson entries in `.humanize/bitlesson.md`; (d) the v12 plan file itself.
  - Positive Tests:
    - Substantive 4-dir scan returns ≤36 files (down from 41).
    - Full-repo scan returns ≤15 files; occurrence count reduced by ≥35 (down from 91 to ≤56).
    - At least one v12 cross-link rewrite exists in each of the 4 target subcorpora directories.
  - Negative Tests:
    - A content card retains `future-10` as the only forward reference where a concrete be-card link is now available (Codex final review catches this).
    - Substantive scan returns >36 files (insufficient closure).

- AC-13: Cross-vertical Codex final review
  - Final round Codex review with verdict AGREE/COMPLETE or AGREE_WITH_CHANGES_APPLIED. The reviewer reads all v12 deliverables (cards, infra files, SKILL.md, volume outline + draft, chapter overviews), the matrix + lint + manifest code changes, the test-fixture additions, the doc-sweep results, and the future-10 closure metrics.
  - All 9 deterministic gates from the README "Validation gates" section pass clean post-closure.
  - Positive Tests:
    - Codex verdict in the final round transcript is AGREE/COMPLETE or AGREE_WITH_CHANGES_APPLIED.
    - All 9 deterministic gates from `README.md` pass clean from the repo root after closure.
  - Negative Tests:
    - A DISAGREE or REQUIRED_CHANGE in the final round that cannot be addressed in-loop triggers another round (loop did not converge).
    - Any of the 9 gates returns non-zero exit post-closure.

- AC-14: STATUS.md, CLAUDE.md, README.md refresh at closure
  - `STATUS.md` "What is done" section adds the 11th-closure row for subcorpus 10 with anchor-source attribution, Codex round count, closure date, and verdict.
  - `STATUS.md` "Near-term" and "Medium-term" sections updated: v12 moves from "queued" to "DONE"; v13 (subcorpus 04) becomes the nominated next; the empty-placeholder count drops to 6.
  - `CLAUDE.md` "Current state" preamble updated to "eleven Codex-verified-complete verticals".
  - `README.md` post-v12 baseline references reflect the new card count and the 11-vertical state.
  - Positive Tests:
    - STATUS.md, CLAUDE.md, and README.md all reflect 11 closed verticals, the post-v12 card count, the v12 Codex round count, and the v12 closure verdict.
  - Negative Tests:
    - STATUS.md still shows v12 as "queued" or "in progress" after closure.

## Path Boundaries

Path boundaries define the acceptable range of implementation quality and choices.

### Upper Bound (Maximum Acceptable Scope)

The implementation includes:
- 20 be-cards across 3 dependency-clean batches, with the per-DEC-1 stance distribution: 9-10 primary-shleifer, 6-7 primary-gennaioli-shleifer, 1-2 primary-cfa, 1-2 primary-cfa-notes (only if Track B (a'') identifies behavioral pages in the OCR notes), 2-3 Hart+Mas-Colell supporting-only.
- Full Track-B pre-work: CFA L1 row extended to {01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 17}; OCR notes row extended to add 10; ledger updated with behavioral chapter rows if pages identified; INDEX.md Vol.3/4 reconciliation with verified reading-range numbers; all 6 stale "219" active-status references updated.
- Full Track-A1+A2 closure: at least 10 substantive cross-link rewrites (Track A1) plus at least 40 infrastructure rewrites (Track A2); final-state full-repo `future-10` file count ≤10.
- `navigating-cfa-kb` SKILL.md fully updated (preamble + subcorpus-10 row + routing rules).
- 8 behavioral_required FTS5 predicates passing with hits from `10_behavioral_finance`.
- 5 diagram primitives (4 required + the optional `investor-clientele-segmentation`).
- Per-10 style guide with the calibration-added markers if Batch 1 surfaces gaps (≤2 additions per AC-7.1).
- At least 12 FM006 test fixtures (4 admission + 4 wrong-primary + 4 cross-subcorpus + manifest mirrors).

### Lower Bound (Minimum Acceptable Scope)

The implementation includes:
- 15 be-cards across 2 batches, with the stance distribution: 7-10 primary-shleifer, 5-7 primary-gennaioli-shleifer, 0 primary-cfa, 0 primary-cfa-notes (admit-only-defensive when OCR notes audit finds no behavioral pages), 2-3 Hart+Mas-Colell supporting-only.
- Track-B pre-work as specified in the upper bound (no reduction permitted; Track B is the deliverable for v13/v14 readiness).
- Minimum Track-A closure: at least 5 substantive cross-link rewrites (Track A1) plus at least 30 infrastructure rewrites (Track A2); final-state substantive 4-dir scan file count ≤36; full-repo file count ≤15.
- `navigating-cfa-kb` SKILL.md minimally updated (preamble specialty list + subcorpus-10 table row only).
- 8 behavioral_required FTS5 predicates passing with hits from `10_behavioral_finance`.
- 4 diagram primitives (the four required: `behavioral-bias-taxonomy`, `limits-of-arbitrage-activation`, `sentiment-vs-fundamentals-divergence`, `belief-driven-credit-cycle-feedback`).
- Per-10 style guide fixed at the 5-marker set {ASSERTS, APPLIES, EXPLAINS, DOCUMENTS, PREDICTS} with no Round-1 additions.
- 12 FM006 test fixtures (4 admission + 4 wrong-primary + 4 cross-subcorpus; manifest mirrors permitted to share fixture data via `pytest.mark.parametrize`).

### Allowed Choices

- **Card basename prefix**: `be-` (RESOLVED per DEC-2; the tuple at `scripts/kb/build_html_volumes.py:756` already includes `be-`; zero tooling change required to that file).
- **Per-10 admissible primary stance set**: {primary-shleifer, primary-gennaioli-shleifer, primary-cfa, primary-cfa-notes} (RESOLVED per DEC-1; user chose "Extend notes + ledger too").
- **Hart+Mas-Colell role**: supporting-only on ≤3 cards (RESOLVED per DEC-3).
- **Batch count**: 2 (lower bound) or 3 (upper bound).
- **Per-10 marker-set additions** (Round-1 calibration only): up to 2 additional behavioral-specific markers (e.g., MODELS, OBSERVES) may be added BEFORE Batch 2 begins if Batch 1 calibration surfaces gaps. Forbidden: math-flavored markers (PROVES, DECOMPOSES, ESTABLISHES) without deliberate justification documented in the per-10 style guide.

> **Note on Deterministic Designs**: The per-10 admissible stance set, the card basename prefix, and the Hart+Mas-Colell role are locked by RESOLVED user decisions (DEC-1, DEC-2, DEC-3). The remaining dimensions (card count, batch count, primitive count, marker-set additions, infrastructure-rewrite count) have explicit upper-vs-lower bound ranges that the implementing round may navigate.

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

Mirror the v11 Round 8 Track-A + Track-B + Track-C1 bundling pattern, sequenced across 5 milestones (M0–M5) with an estimated 7-10 Codex calibration rounds total. Round-budget reasoning: v10 closed subcorpus 02 in 6 rounds, v11 closed subcorpus 11 in 9 rounds; v12 has approximately the same tooling surface as v11 (one new vertical + Track-B + Track-A1+A2 + 12+ new fixtures + ledger audit + 4-stance FM006 branch) and similar deliverable scope, so 7-10 rounds is the realistic range with 9-10 as the most likely outcome.

1. **M0 — Source-policy preflight + matrix edits**: Track B (a), (a'), (a''). Land matrix row extensions, OCR-notes-audit, new `08_subcorpus_10_stance_vocabulary.md`. Run `check_source_matrix.py` to verify.
2. **M1 — Per-10 tooling scaffolding**: Extend `ALLOWED_SOURCE_STANCE`, add per-10 FM006 branch + FM006-COUPLING constants + enforcement in both validators, register role-map activation, add ≥12 new fixtures, verify via pytest + lint.
3. **M2 — Per-10 infrastructure authoring**: Author the 5 underscore-prefixed files (`_dependency_order.md`, `_diagram_primitives.md` with ≥4 primitives, `_style_guide.md` with 5-marker set + BOUNDARY-DISCIPLINE, `_source_role_map.md`, `_chapter_overviews.md` with CHAPTER_OVERVIEW_MAP_V1).
4. **M3 — Card authoring batches**: Batch 1 = 8-10 primary-shleifer + Hart+Mas-Colell supporting cards with primitive instantiation comments; Codex calibration; AC-7.1 marker-set review (may add ≤2 markers). Batch 2 = 5-7 primary-gennaioli-shleifer cards; Codex calibration. Optional Batch 3 toward the upper bound.
5. **M4 — Volume + skill + manifest + doc sweep + future-10 closure**: SKILL.md + navigating-cfa-kb update, volume outline + draft (80-110 KB), manifest extension (MIN_CARDS + 8 behavioral_required predicates), INDEX.md Vol.3/4 reconciliation, stale-219 sweep, Track A1+A2 cross-vertical future-10 closure.
6. **M5 — Cross-vertical Codex final review + close-out**: Final-round Codex review; address AGREE_WITH_CHANGES_APPLIED items; STATUS.md, CLAUDE.md, README.md refresh.

### Relevant References

- `plans/cfa-quick-read-kb-plan-v11.md` — v11 plan; reference for the Track A/B/C1 bundling AC structure.
- `_corpus_planning/05_source_matrix.md` — line 168 (CFA L1 row), line 175 (OCR notes row), line 180 (Hart+Mas-Colell row), lines 181-182 (Shleifer + Gennaioli-Shleifer rows).
- `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` — pattern for the new `08_subcorpus_10_stance_vocabulary.md`.
- `scripts/kb/lint_cards.py` — line 172-244 (ALLOWED_SOURCE_STANCE), line 696 (primary-mcneil coupling pattern; the coupling reference), lines 1037-1092 (per-11 FM006 branch; the closest direct model for per-10).
- `scripts/kb/build_manifest.py` — line 627 (mirror coupling pattern), lines 947-975 (per-11 mirror branch).
- `scripts/kb/_lint_misc_gates.py:332-343` — `_ROLE_MAP_ACTIVATED_SUBCORPORA` registry.
- `scripts/kb/tests/test_fm006_per_vertical_stance.py` — 59-fixture regression harness; v12 adds ≥12 fixtures.
- `scripts/kb/build_html_volumes.py:756` — `_KB_CARD_BASENAME_PREFIXES` tuple (already includes `be-`).
- `scripts/kb/smoke_manifest_scaling.py:97` — `MIN_CARDS` floor (currently 248 post-v15; raised manually to 263-268 after Batch 2).
- `.claude/knowledge/17_cross_cutting/_style_guide.md:114-142` — qualitative-marker precedent (informative reference; the per-10 5-marker set is distinct from 17's 6-marker normative set).
- `.claude/knowledge/02_economics/_style_guide.md` — BOUNDARY-DISCIPLINE template (12-subsection structure).
- `.claude/knowledge/_cfa_note_2_chapter_ledger.md` — OCR notes chapter ledger; Track B (a'') may add behavioral chapter rows.
- `.claude/knowledge/INDEX.md:16` — 04_corporate_finance row; Vol.3 reconciliation target.
- `volumes/rm-volume-draft.md` — v11 volume-draft size reference (92,853 bytes; within v12's 80-110 KB band).
- `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf`, `10_Behavioral_Finance/Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf`, `02_Economics/Hart_MasColell_Simple_Adaptive_Strategies_Regret_Matching.pdf` — primary + supporting anchors on disk.

## Dependencies and Sequence

### Milestones

1. **M0 — Source-policy preflight + matrix edits**
   - Phase A: Audit `notes/CFA_note_2.ocr.pdf` for behavioral content (Track B (a''))
   - Phase B: Extend CFA L1 matrix row to add {04, 10, 12} (Track B (a))
   - Phase C: Extend OCR notes matrix row to add 10 (Track B (a'))
   - Phase D: Author `_corpus_planning/08_subcorpus_10_stance_vocabulary.md`
   - Phase E: Verify with `check_source_matrix.py` + Codex M0 calibration
2. **M1 — Per-10 tooling scaffolding**
   - Step 1: Extend `ALLOWED_SOURCE_STANCE` with `primary-shleifer` + `primary-gennaioli-shleifer`
   - Step 2: Add per-10 FM006 branch in `lint_cards.py` (positioned near line 1093)
   - Step 3: Add `SHLEIFER_PDF`, `GENNAIOLI_SHLEIFER_PDF`, `CFA_L1_PDF`, `CFA_NOTES_OCR_PDF` constants + FM006-COUPLING `startswith` enforcement
   - Step 4: Mirror per-10 branch + coupling in `build_manifest.py` (positioned near line 1057)
   - Step 5: Add ≥12 new fixtures to `test_fm006_per_vertical_stance.py`
   - Step 6: Register `"10_behavioral_finance": "be"` in `_ROLE_MAP_ACTIVATED_SUBCORPORA`
   - Step 7: Run pytest + lint to verify
3. **M2 — Per-10 infrastructure authoring**
   - Step 1: Author `_dependency_order.md` (acyclic DAG of all planned cards)
   - Step 2: Author `_diagram_primitives.md` with ≥4 primitives
   - Step 3: Author `_style_guide.md` with 5-marker set + BOUNDARY-DISCIPLINE
   - Step 4: Author `_source_role_map.md` row per planned card
   - Step 5: Author `_chapter_overviews.md` with `CHAPTER_OVERVIEW_MAP_V1` JSON
   - Step 6: Run `lint_cards.py --check-deps --check-primitives --check-style-guide`
4. **M3 — Card authoring batches**
   - Step 1: Batch 1 = 8-10 primary-shleifer + Hart+Mas-Colell supporting cards (with primitive instantiation comments)
   - Step 2: Codex Batch-1 calibration
   - Step 3: AC-7.1 marker-set review (may add ≤2 markers before Batch 2)
   - Step 4: Batch 2 = 5-7 primary-gennaioli-shleifer cards
   - Step 5: Codex Batch-2 calibration
   - Step 6: Optional Batch 3 = remaining cards toward the upper bound (including any primary-cfa or primary-cfa-notes cards if Track B (a'') identified anchorable content)
   - Step 7: Run `test_be_primitive_coverage.py` + `lint_cards.py` over all be-cards
5. **M4 — Volume + skill + manifest + doc sweep + cross-vertical future-10 closure**
   - Step 1: Author `.claude/skills/understanding-behavioral-finance/SKILL.md`
   - Step 2: Update `.claude/skills/navigating-cfa-kb/SKILL.md`
   - Step 3: Author `volumes/cfa-quick-read-behavioral-finance-volume-outline.md`
   - Step 4: Assemble `volumes/bf-volume-draft.md` (80-110 KB)
   - Step 5: Update `smoke_manifest_scaling.py` (`MIN_CARDS` + 8 behavioral_required predicates)
   - Step 6: Reconcile `.claude/knowledge/INDEX.md:16` Vol.3/Vol.4 anchor
   - Step 7: Sweep stale "219" references in active-status documents
   - Step 8: Track A1+A2 future-10 cross-vertical closure (≥5 substantive + ≥30 infrastructure rewrites)
   - Step 9: Run all 9 deterministic gates from README
6. **M5 — Cross-vertical Codex final review and close-out**
   - Step 1: Run cross-vertical Codex final review with the full v12 deliverable set
   - Step 2: Address any AGREE_WITH_CHANGES_APPLIED items
   - Step 3: Refresh `STATUS.md` "What is done" + "Near-term" / "Medium-term" sections
   - Step 4: Refresh `CLAUDE.md` "Current state" preamble (11 verticals + updated card count)
   - Step 5: Refresh `README.md` post-v12 baseline references
   - Step 6: Commit closure with explicit AC mapping

Dependencies: M0 → M1 → M2 → M3 → M4 → M5 (sequential). Within M3, Batch 2 depends on Batch 1 Codex calibration + the AC-7.1 marker-set review. Within M4, the future-10 closure (Step 8) and the volume drafting (Steps 3-4) operate on disjoint file sets and may be executed in either order.

## Task Breakdown

Each task includes exactly one routing tag:
- `coding`: implemented by Claude
- `analyze`: executed via Codex (`/humanize:ask-codex`)

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task1 | M0 — Audit `notes/CFA_note_2.ocr.pdf` for behavioral content; identify any anchorable pages or document "no behavioral pages found" | AC-1 | analyze | - |
| task2 | M0 — Extend CFA L1 matrix row to add {04, 10, 12}; extend OCR notes row to add {10}; if task1 found pages, add ledger rows; run `check_source_matrix.py` | AC-1 | coding | task1 |
| task3 | M0 — Author `_corpus_planning/08_subcorpus_10_stance_vocabulary.md` listing 4 admissible primary stances + Hart+Mas-Colell supporting | AC-1 | coding | task2 |
| task4 | M0 — Codex calibration of source-policy lock; verify `check_source_matrix.py` exits 0 | AC-1 | analyze | task3 |
| task5 | M1 — Extend `ALLOWED_SOURCE_STANCE` with `primary-shleifer` + `primary-gennaioli-shleifer`; add per-10 FM006 branch + FM006-COUPLING constants + enforcement in `lint_cards.py` | AC-2, AC-3 | coding | task4 |
| task6 | M1 — Mirror per-10 FM006 branch + coupling in `build_manifest.py`; register `"10_behavioral_finance": "be"` in `_ROLE_MAP_ACTIVATED_SUBCORPORA` | AC-2, AC-3 | coding | task5 |
| task7 | M1 — Add ≥12 new fixtures to `test_fm006_per_vertical_stance.py` (admission + wrong-primary + cross-subcorpus + manifest mirrors); verify pytest exits 0 | AC-2 | coding | task6 |
| task8 | M2 — Author per-10 infrastructure: `_dependency_order.md`, `_diagram_primitives.md` (≥4 primitives), `_style_guide.md` (5-marker set + BOUNDARY-DISCIPLINE), `_source_role_map.md`, `_chapter_overviews.md` (CHAPTER_OVERVIEW_MAP_V1) | AC-4, AC-7 | coding | task7 |
| task9 | M2 — Codex calibration of per-10 infrastructure (marker set, primitive choice, BOUNDARY-DISCIPLINE partition) | AC-4, AC-7 | analyze | task8 |
| task10 | M3 — Author Batch 1 (8-10 primary-shleifer + 2-3 Hart+Mas-Colell supporting) be-cards; each with primitive instantiation comment | AC-6, AC-6.1 | coding | task9 |
| task11 | M3 — Codex Batch-1 calibration; AC-7.1 marker-set review (may add ≤2 markers); update per-10 `_style_guide.md` if needed | AC-6, AC-7.1 | analyze | task10 |
| task12 | M3 — Author Batch 2 (5-7 primary-gennaioli-shleifer + any primary-cfa or primary-cfa-notes cards if task1 identified anchors) be-cards | AC-6, AC-6.1 | coding | task11 |
| task13 | M3 — Codex Batch-2 calibration; run `test_be_primitive_coverage.py` + `lint_cards.py` over all be-cards | AC-6, AC-6.1 | analyze | task12 |
| task14 | M4 — Author `understanding-behavioral-finance/SKILL.md` + update `navigating-cfa-kb/SKILL.md` (preamble + row + routing) | AC-5 | coding | task13 |
| task15 | M4 — Author behavioral-finance volume outline + `bf-volume-draft.md` (80-110 KB target); verify with `check_volume_citations.py` + `lint_cards.py --check-document` | AC-8 | coding | task13 |
| task16 | M4 — Update `smoke_manifest_scaling.py` (`MIN_CARDS` bump + 8 behavioral_required predicates with subcorpus-10 hit assertions); verify the smoke test passes | AC-9 | coding | task13 |
| task17 | M4 — Track B doc hygiene: INDEX.md:16 Vol.3/4 reconciliation; stale-219 sweep across active-status docs only (historical context preserved) | AC-10, AC-11 | coding | task13 |
| task18 | M4 — Track A1+A2 cross-vertical future-10 closure: ≥5 substantive content-card rewrites + ≥30 infrastructure rewrites; verify scan metrics | AC-12 | coding | task13 |
| task19 | M4 — Run all 9 deterministic gates from README (lint variants, `check_source_matrix.py`, `build_manifest.py`, `check_volume_citations.py`); fix any failures | AC-13 | coding | task14, task15, task16, task17, task18 |
| task20 | M5 — Cross-vertical Codex final review of all v12 deliverables; address AGREE_WITH_CHANGES_APPLIED items | AC-13 | analyze | task19 |
| task21 | M5 — Refresh `STATUS.md`, `CLAUDE.md`, `README.md` post-v12 baselines (11 verticals, new card count, v12 verdict) | AC-14 | coding | task20 |

## Claude-Codex Deliberation

### Agreements

- Adopt Option B (Vertical Plus Track-C Bundle) over Options A, C, and D. Both Codex and Claude agree this minimizes total round budget across v12 + v13 + v14 by paying the matrix-edit cost once.
- Use `be-` card basename prefix (already present in `_KB_CARD_BASENAME_PREFIXES` at `scripts/kb/build_html_volumes.py:756`; zero tooling change to that file).
- Hart+Mas-Colell admitted supporting-only on ≤3 cards (matrix row 180 already authorizes for {02, 10}).
- Per-10 source-marker set is a new 5-marker set {ASSERTS, APPLIES, EXPLAINS, DOCUMENTS, PREDICTS} — NOT direct reuse of the 17 ethics 6-marker normative set, which is awkward for descriptive behavioral content.
- AC-2 enforces primary-stance↔primary-PDF coupling (not just allowed-set membership) using stripped `startswith` pattern, mirroring `primary-mcneil` at `lint_cards.py:696`.
- AC-6.1 primitive-coverage gate uses explicit HTML comment markers (`<!-- primitive: NAME source: _diagram_primitives.md -->`) as the first line inside each fenced ASCII block, parsed by a new test `test_be_primitive_coverage.py`.
- AC-12 future-10 scan commands use explicit paths (no brace expansion) and the `--hidden` flag.
- AC-9 manual `MIN_CARDS` update is acceptable (no helper script required).
- Round budget revised from initial 6-8 estimate to 7-10 (between v10's 6 and v11's 9; v11 hit 9 with a similar tooling surface).
- The FM006 stance-branch table-driven refactor is deferred to a post-v14 infrastructure round; the 11th per-NN branch added by v12 is within the deferral threshold.
- The Aggregate-HTML-Book-Bundle orchestrator is a v13-or-later sidecar, NOT bundled into v12.
- Stale-doc sweep targets only active-status claims; historical references in archived plan files and RLCR round summaries are preserved.

### Resolved Disagreements

- **Per-10 admissible primary stance set (Codex round 1 Q1+Q2; user-owned DEC-1)**: User chose "Extend notes + ledger too" via AskUserQuestion. Per-10 admits all 4 primary stances {primary-shleifer, primary-gennaioli-shleifer, primary-cfa, primary-cfa-notes}. Codex + Claude default was extension-only; user's choice expands matrix surface (CFA L1 row also adds 10; OCR notes row adds 10; ledger audited for behavioral pages with fallback to defensive-only documentation) but provides maximum stance flexibility for card authoring.
- **AC-7 source-marker set (Codex round 1 DISAGREE)**: Claude v1 proposed direct reuse of 17 ethics 6-marker normative set. Codex round 1 flagged ethics-normative markers as awkward for descriptive behavioral content. Resolution: 5-marker set {ASSERTS, APPLIES, EXPLAINS, DOCUMENTS, PREDICTS} per Codex's specific recommendation; banned both ethics-normative AND math-flavored markers; AC-7.1 allows ≤2 calibration additions after Batch 1.
- **FM006 coupling pattern (Codex round 2 open Q-A)**: Use stripped `startswith` (stricter than existing primary-mcneil containment), mirrored across `lint_cards.py` + `build_manifest.py`. Codex round 2 confirmed this acceptable upgrade.
- **AC-12 scan commands (Codex round 2 REQUIRED_CHANGE)**: Initial brace-expansion form invalid; revised to explicit paths + `--hidden` flag. Baseline verified by Codex: 41 files / 56 occurrences in 4-dir scan; 55 files / 91 occurrences in full --hidden scan.
- **Primitive-coverage pattern (Codex round 2 OPTIONAL_IMPROVEMENT; adopted)**: Name-only matching is too lax; use explicit HTML comment as first line inside the fenced ASCII block (matches existing primitive-linter behavior). Adopted as AC-6.1.
- **Track-A1+A2 future-10 closure scope (Codex first-pass Q5; user-confirmed via AskUserQuestion)**: User confirmed full v11-pattern closure (≥5 substantive + ≥30 infrastructure rewrites).

### Convergence Status

- Final Status: **converged** (Codex round 3 verdict: AGREE; no REQUIRED_CHANGES remain; 2 OPTIONAL_IMPROVEMENTS folded into v3).
- Rounds executed: 3 (round 1 surfaced 6 REQUIRED_CHANGES; round 2 surfaced 1 REQUIRED_CHANGE on AC-12 scan commands + 2 OPTIONAL_IMPROVEMENTS adopted; round 3 returned AGREE).

## Pending User Decisions

- DEC-1: Per-10 admissible primary stance set scope.
  - Claude Position: Extension-only {primary-shleifer, primary-gennaioli-shleifer} + supporting-only. Cleanest tooling; smallest matrix surface; if a v12 card needs CFA L1 backdrop, cite in Supporting sources without primary stance.
  - Codex Position: Same as Claude (extension-only default, no CFA / notes admission for 10).
  - Tradeoff Summary: Extension-only minimizes tooling churn and matrix-row surface (extends CFA L1 row only for 04, 12). Adding CFA L1 to 10 requires one additional matrix-cell edit + FM006 admit update. Adding CFA notes requires extending the OCR notes row AND adding new behavioral-chapter rows to the ledger (no behavioral chapters currently exist; would be admit-only-defensive or require identifying genuine behavioral pages in the OCR).
  - Decision Status: **RESOLVED — User chose "Extend notes + ledger too"**. Per-10 admits all 4 primary stances {primary-shleifer, primary-gennaioli-shleifer, primary-cfa, primary-cfa-notes}. Track B extends CFA L1 row to {01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 17}; extends OCR notes row to add 10; audits OCR notes for behavioral pages with ledger update on found-content OR defensive-only documentation otherwise.

- DEC-2: Card basename prefix.
  - Claude Position: `be-` (already in `_KB_CARD_BASENAME_PREFIXES` at `scripts/kb/build_html_volumes.py:756`; zero tooling change).
  - Codex Position: Same as Claude — use `be-`.
  - Tradeoff Summary: `be-` is the existing reserved slot. `bf-` would require updating multiple prefix registries.
  - Decision Status: **RESOLVED — `be-`** (Codex + Claude agreed default; user did not override).

- DEC-3: Hart+Mas-Colell inclusion.
  - Claude Position: Include as supporting-only on ≤3 cards (matrix already authorizes for {02, 10}).
  - Codex Position: Same as Claude.
  - Tradeoff Summary: Hart+Mas-Colell is matrix-supporting-only for 02 and 10; using it on ≤3 cards in v12 expands the corpus's adaptive-strategies coverage; excluding it leaves 02 cross-link opportunities open.
  - Decision Status: **RESOLVED — Include on ≤3 cards as supporting-only** (Codex + Claude agreed default; user did not override).

- DEC-4: Track A1+A2 future-10 closure scope.
  - Claude Position: Full v11-pattern closure (≥5 substantive + ≥30 infrastructure rewrites).
  - Codex Position: Same as Claude (recommended).
  - Tradeoff Summary: Full closure mirrors v11 R8 AC-20; minimal closure defers infrastructure rewrites to a later hygiene round; skip-closure leaves all 55 future-10 refs as residual debt visible to future readers.
  - Decision Status: **RESOLVED — Full v11-pattern closure** (user confirmed default via AskUserQuestion).

## Implementation Notes

### Code Style Requirements

- Implementation code and comments MUST NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", "Track A/B/C", "v12", "DEC-", or similar workflow markers.
- These terms are for plan documentation only, not for the resulting codebase.
- Use descriptive, domain-appropriate naming in code instead. For example, a new linter constant should be named `SHLEIFER_PDF`, not `AC_2_PRIMARY_SOURCE_CONSTANT`; a new test function should be `test_be_primitive_coverage()`, not `test_ac_6_1_primitive_coverage()`.
- Card body comments may reference primitive names (e.g. `<!-- primitive: behavioral-bias-taxonomy source: _diagram_primitives.md -->`) but MUST NOT reference plan-doc identifiers.
- Markdown cards may cite specific PDF page ranges in `**Source:**` markers; those are content citations, not workflow markers, and are required by the repo's citation discipline.

--- Original Design Draft Start ---

# Subcorpus 10 Closure Bundled With Track-C Pre-Work

## Original Idea

Repo-grounded idea draft for the next-stage CFA_reading plan, anchored on a Codex-verified gap analysis just completed.

REPO STATE (verified by parallel exploration + Codex round on 2026-05-18):
- 10 verticals closed (219 cards): 01 quant (13), 02 econ (29), 03 fra (24), 05 equity (24), 06 fi (22), 07 deriv (20), 08 cb (24 cards + README), 09 pm (24), 11 risk (23), 17 ethics (16). v11 Round 9 just closed (AGREE_WITH_CHANGES_APPLIED).
- 7 empty placeholders: 04 corporate_finance, 10 behavioral_finance, 12 alt_investments, 13 wealth_inst, 14 microstructure, 15 performance_attrib, 16 esg
- Source matrix _corpus_planning/05_source_matrix.md (31 rows) reconciles 100% with on-disk files
- Cross-vertical back-pressure (Codex-recomputed): future-04=76, future-15=76, future-10=68, future-13=66, future-14=23, future-12=19, future-16=6

CODEX-CONFIRMED NEXT 3-VERTICAL SEQUENCE:
- v12 = subcorpus 10 Behavioral Finance (anchored Shleifer 2000 + Gennaioli-Shleifer, both audited GOOD and matrix-registered primary; sources on disk; lowest friction; already named as queued follow-on)
- v13 = subcorpus 04 Corporate Finance (highest back-pressure of OCR-anchorable verticals; OCR notes ledger reserves pp.59-67 / 4 cards; anchored on OCR notes + CFA L1)
- v14 = subcorpus 12 Alternative Investments (OCR notes ledger reserves pp.100-113 / 15 cards; anchored on OCR notes + CFA L1)

PRE-WORK BLOCKERS CODEX FLAGGED (must land before v13 launches, ideally bundled with v12):
1. Matrix row extension: CFA L1 combined PDF row currently authorizes only {01,02,03,05,06,07,08,09,11,17}. Must extend to add 04, 12 before authoring those verticals; otherwise CITE-012 in lint_cards.py rejects cards. Quick edit + regression tests.
2. CFA L1 reading boundaries for Corporate Finance: matrix preamble says Vol.3, INDEX.md says Vol.4 TBD — doc conflict to resolve.
3. Stale 219/220 card-count references scattered across docs (CLAUDE.md, STATUS.md, README, plan files).
4. Per-NN FM006 stance branches in lint_cards.py + build_manifest.py — adding 04/10/12 will worsen duplicated logic; after 12-13 verticals consider table-driving stances (medium-term refactor, not blocking).
5. Aggregate-HTML-Book-Bundle: orchestrator should land soon after v12 or v14 (treat as sidecar, not blocker; existing per-vertical builder is fine).
6. Sourcing-blocked verticals 13/14/15/16: need a narrow sourcing-design round AFTER 10/04/12 close. 13/15/16 could potentially promote CFA L2/L3 from supporting to primary but requires new stance vocab + lint/manifest changes (engineering work, not just matrix edit). 14 needs textbook sourcing.

THE IDEA TO BRAINSTORM:
Frame a v12 + pre-work for v13/v14 next-stage plan. The core narrative I want gen-idea to explore: what should the v12 plan ACTUALLY include? Options to weigh —

OPTION A: Pure v12 = subcorpus 10 closure only (single vertical, narrowest scope)
OPTION B: v12 = subcorpus 10 closure + bundled Track C pre-work (matrix L1-row extension for 04+12, Vol.3-vs-Vol.4 reconciliation, stale-card-count doc sweep) so v13 can launch instantly
OPTION C: v12 = subcorpus 10 closure + Aggregate-HTML-Book-Bundle infrastructure (parallel track of work, defers 04/12 pre-work to v13's Round 0)
OPTION D: v12 = subcorpus 10 closure + Track C pre-work + Aggregate-HTML — too much; risk of round bloat

I want gen-idea to recommend a specific option, propose acceptance-criteria-ish goals, and identify any methodological adjustments needed (subcorpus 10's content is qualitative / less mathematical than prior verticals — does the Critical Rule 1: no worked numerics already cover it, or are there new style-guide considerations for behavioral case-study analyses, biases, narrative-empirical evidence, etc.?). Also: subcorpus 10 has primary anchors that span pure academic theory (Shleifer) and policy-flavored crisis postmortem (Gennaioli-Shleifer); should the vertical introduce a new stance like primary-shleifer and primary-gennaioli-shleifer similar to how 02 has primary-mwg / primary-romer / primary-cfa / primary-cfa-notes?

OUTPUT EXPECTATIONS:
- Produce a draft idea file (the gen-idea standard output)
- Specifically address: (a) recommended option from A/B/C/D with rationale, (b) v12 acceptance-criteria sketch (target card count, batch decomposition, deferred-to-future tokens), (c) FM006 stance branch design for subcorpus 10, (d) any new linter / matrix invariants needed, (e) round budget estimate based on prior verticals (v8 closed in 1 round, v10 in 6 rounds, v11 in 9 rounds — v12 likely in 4-8?).

## Primary Direction: Vertical Plus Track-C Bundle

### Rationale

Pair the subcorpus 10 build with the Codex-flagged pre-work blockers (L1 row extension, Vol.3/4 reconciliation, doc sweep) so v13 can launch without a separate Round 0, exploiting the natural CI-quiet windows of an RLCR loop.

### Approach Summary

Adopt OPTION B from the user's enumeration. Bundle subcorpus 10 (Behavioral Finance) card authoring with three Category-B pre-work blockers discovered by Codex, mirroring v11 Round 8's proven Track-A + Track-B + Track-C1 closure pattern.

1. **Track A — Subcorpus 10 card authoring**: ~15-20 cards across 3 batches anchored on Shleifer 2000 (limits-of-arbitrage theory, noise-trader risk, sentiment-driven mispricing) and Gennaioli-Shleifer 2018 (diagnostic expectations, belief-driven crisis dynamics, credit-cycle feedback). Per-10 FM006 stance branch admits `{primary-shleifer, primary-gennaioli-shleifer, primary-cfa-notes}` only (Note: OCR ledger reserves NO pages for behavioral finance, so `primary-cfa-notes` admission is defensive-only and may go unused). Full vertical-closure deliverable set: `_dependency_order.md`, `_diagram_primitives.md`, `_style_guide.md`, `_source_role_map.md`, `_chapter_overviews.md`, `volumes/cfa-quick-read-behavioral-finance-volume-outline.md` + `volumes/bf-volume-draft.md`, `.claude/skills/understanding-behavioral-finance/SKILL.md`, manifest extension.

2. **Track B — Matrix + doc hygiene (lands in M0 preflight)**: (a) Extend CFA L1 combined-PDF row at `_corpus_planning/05_source_matrix.md:168` from `01, 02, 03, 05, 06, 07, 08, 09, 11, 17` to `01, 02, 03, 04, 05, 06, 07, 08, 09, 11, 12, 17` so v13 (04) and v14 (12) can cite L1 without CITE-012 rejections. (b) Resolve Vol.3-vs-Vol.4 conflict at `.claude/knowledge/INDEX.md:16` from "CFA L1 Vol.4 (anchor TBD)" to a concrete Vol.3 anchor — matrix preamble (line 131) confirms Corporate Finance lives in Vol.3, and FRA's role map confirms 04 follows the Vol.3 Reading-range pattern. (c) Sweep 6 located "219 cards" stale references (README.md:14, STATUS.md:4 + line 10, CLAUDE.md:25, INDEX.md:31, v11 plan lines) — update to post-v12 baseline at closure.

3. **Track C1 — Cross-vertical FM006 fixture additions**: Add 5-7 new fixtures to `scripts/kb/tests/test_fm006_per_vertical_stance.py` covering per-10 admission + rejection of non-admissible stances (mirroring the per-11 fixture pattern that added 13 cases). Mirror the FM006 branch in both `lint_cards.py` (around line 1093) and `build_manifest.py` (around line 1057).

Sequencing: M0 lands Track B matrix edits as preflight (zero dependency on cards). M1-M3 authors Track A in 3 calibrated batches with parallel Track C1 fixture additions. M4 doc-sweep + manifest scaling smoke-test bump from `MIN_CARDS = 248` to `MIN_CARDS ≈ 263` with 8-10 behavioral-required FTS5 predicates (e.g., `noise trader`, `limits of arbitrage`, `sentiment`, `overreaction`, `representativeness`, `diagnostic expectations`, `belief-driven crisis`, `behavioral anomaly`). M5 closure + cross-vertical Codex review. Round budget estimate: **6-8 rounds** (between v10's 6 and v11's 9; below v11 because (i) only 2 primary stances vs 3, (ii) no extension-source equivalent of Crepey supporting-only, (iii) qualitative content does not require numerical-density gate exercising).

### Objective Evidence

- v11 Round 8 Track-A + Track-B + Track-C1 bundling precedent at `plans/cfa-quick-read-kb-plan-v11.md:5,221,252-258,417,423` documents the bundled-pre-work pattern as closure-blocking within 7-10 round budget (achieved in 9 rounds per STATUS.md:21).
- CFA L1 matrix row at `_corpus_planning/05_source_matrix.md:168` currently reads `subcorpora: 01, 02, 03, 05, 06, 07, 08, 09, 11, 17` — missing 04 and 12; extension pattern proven in v10 AC-0 (added 02) and v11 AC-1 (added 11).
- CITE-012 enforcement logic at `scripts/kb/lint_cards.py:1230-1245` rejects any card whose `subcorpus` is not in the matrix-row's allowed list; v13/v14 will trip this without Track B (a).
- Vol.3-vs-Vol.4 conflict located: `_corpus_planning/05_source_matrix.md:131` ("Vol.3 | Financial Reporting and Analysis (cont.); Corporate Finance") vs `.claude/knowledge/INDEX.md:16` ("CFA L1 Vol.4 (anchor TBD)"); FRA card frontmatter pattern confirms Vol.3 split.
- Original "6 stale 219 references" located at the v12-drafting baseline: `README.md:14`, `STATUS.md:4`, `STATUS.md:10`, `CLAUDE.md:25`, `.claude/knowledge/INDEX.md:31`, `plans/cfa-quick-read-kb-plan-v11.md:5,254-255`. Card-count baseline at v12 closure auto-updates to ~263 (post-v13a/v14/v15 baseline 248 + v12 lower-bound 15 cards); historical "219" references that were updated by intervening v13a/v14/v15 closures need re-checking before v12 closure ledger lands.
- Behavioral Finance primary anchors on disk: `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf` (225pp, GOOD 1831.8 cpp) and `10_Behavioral_Finance/Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf` (265pp, GOOD 1499.0 cpp); matrix rows at `_corpus_planning/05_source_matrix.md:181-182`.
- FM006 stance-branch pattern proven across 10 verticals at `scripts/kb/lint_cards.py:805-1093` (10 per-subcorpus branches) and `scripts/kb/build_manifest.py:742-1057` (mirror). Per-10 branch follows per-11 shape exactly: ~40-50 LOC per file.
- 59-fixture test array at `scripts/kb/tests/test_fm006_per_vertical_stance.py:469-527` provides the regression harness pattern; per-11 added 13 fixtures, per-10 estimated 5-7 (smaller because only 2 primary stances).
- Qualitative-content style precedent at `.claude/knowledge/17_cross_cutting/_style_guide.md:114-142` (REQUIRES / RECOMMENDS / PROHIBITS / PERMITS / APPLIES / ASSERTS source-marker set) — directly reusable for behavioral framing without inventing new linter codes.
- SCOPE-001/002/003 enforcement at `scripts/kb/lint_cards.py:1719,1778-1780` operates per-vertical via `_source_role_map.md`; no global cross-vertical scope check fires when only one new vertical is added.

### Known Risks

- **Vol.3-vs-Vol.4 inference is doc-cross-reference only**; the actual CFA 2022 L1 reading numbering for Corporate Finance (Readings 27-35 vs 31-39 vs other) needs independent verification against the combined PDF's TOC before INDEX.md is rewritten. Mitigation: Track B AC includes "audit Corporate Finance reading numbers from CFA L1 combined-PDF TOC before INDEX rewrite."
- **Behavioral finance has no OCR notes anchor** (ledger reserves no pages for subcorpus 10), so the per-10 stance branch admits `primary-cfa-notes` defensively but it will likely be unused. Mitigation: drop `primary-cfa-notes` from per-10 admissible set if Batch 0 review confirms no notes-anchored cards; minor late-loop adjustment.
- **Two primary anchors instead of one (Shleifer + Gennaioli-Shleifer)** means per-batch source attribution requires care — Shleifer 2000 is academic theory, Gennaioli-Shleifer 2018 is narrative-empirical crisis postmortem. Mitigation: per-10 BOUNDARY-DISCIPLINE section (following 02's 12-subsection template) explicitly partitions topics by anchor.
- **Stale-doc sweep risk**: 5+ files contain "219" with varied wording; bulk regex risks over-updating historical references (e.g., "the v11 closure brought 10 verticals to 219 cards" should remain). Mitigation: per-location manual review with Codex final-review check.
- **Round-count creep if Track B preflight bleeds into Track A scope**: Track B is meant for M0 (zero card dependency), but if matrix-edit regression tests surface new lint issues, the preflight could extend. Mitigation: Track B has its own dedicated AC and round budget; if preflight slips, defer the doc sweep to M4 (parallel to manifest-scaling) rather than blocking M1 Track A.
- **Two new stances (`primary-shleifer`, `primary-gennaioli-shleifer`) add 13th and 14th entries to `ALLOWED_SOURCE_STANCE`**, increasing FM006-branch duplication count from 10 to 11 (per-10 added). The 12-13 vertical refactor threshold Codex flagged remains untouched but is not blocking; v12 explicitly defers it to a post-v14 infra round.

## Alternative Directions Considered

### Alt-1: Lean Subcorpus 10 Closure

- Gist: v12 ships subcorpus 10 only — no pre-work, no infrastructure, no doc sweep. Minimum vertical closure (5 `_*.md` infra files + skill router + volume outline + volume draft + per-10 FM006 branch + ~10-15 cards). Defer all 6 Codex-flagged pre-work items to v13 Round 0 or dedicated infra rounds. Round budget: 4-6 rounds (smallest possible).
- Objective Evidence:
  - v8 ethics-vertical closure precedent at `.humanize/rlcr/2026-05-17_01-31-15/` shows 11-round closure for 16 cards (so "1 round" in STATUS.md is the contract-name, not raw round count).
  - Minimum-required deliverable set proven by 01 quant_methods (13 cards) and 17 ethics (16 cards) — 5 auxiliary `_*.md` + skill router + volume + FM006 branch.
  - FM006 per-10 branch adds 13th duplication point but does not block v12; matches the pattern v11 followed for per-11.
  - PDFs already on disk at `10_Behavioral_Finance/` (Shleifer 225pp + Gennaioli-Shleifer 265pp, both audited GOOD).
- Why not primary: Defers all 3 pre-work blockers to v13's Round 0, which means v13 launches with both a vertical authoring task AND a pre-work sweep — worse total round-budget than bundling now (the bundled cost is ~3 extra rounds in v12 vs ~5 extra rounds spread across v13 + v14).

### Alt-2: Qualitative Methodology Refresh

- Gist: Pause card production. v12 explicitly redesigns the style guide / linter for the first fundamentally interpretive vertical: add 2 new stances + author per-10 `_style_guide.md` with narrative source-marker set (BIAS / HEURISTIC / ANOMALY / CASE-STUDY) + new diagram primitives for behavioral concepts + skill router — all BEFORE authoring cards. Goal: avoid retrofit cost when behavioral case-study semantics diverge from math-flavored rules.
- Objective Evidence:
  - 17 ethics qualitative style guide at `.claude/knowledge/17_cross_cutting/_style_guide.md:114-142` (REQUIRES / RECOMMENDS / PROHIBITS) and qualitative diagram primitives at `.claude/knowledge/17_cross_cutting/_diagram_primitives.md` are the closest precedent.
  - Per-02 FM006 branch (`lint_cards.py:1000-1036`) and per-11 FM006 branch (`lint_cards.py:1037-1092`) provide the stance-addition pattern.
  - `ALLOWED_SOURCE_STANCE` set at `lint_cards.py:172-244` has grown incrementally per vertical (`primary-damodaran`, `primary-penman`, `primary-mwg`, `primary-romer`, `primary-mcneil`).
- Why not primary: Style-guide design without exemplar cards is speculative; per the explorer's own evidence, the 02/11 verticals deferred exemplar population until POST-batch-1 calibration. PRIMARY embeds this incremental methodology work inside the natural Codex-calibration cadence rather than front-loading it.

### Alt-3: HTML Orchestrator First

- Gist: Defer subcorpus 10 entirely. v12 generalizes the existing `scripts/kb/build_html_volumes.py` (1924 LOC, already `--subcorpus` parameterized) to all 10 closed verticals. Three phases: (1) backfill CHAPTER_OVERVIEW_MAP_V1 JSON for the 3 TRANS-001 verticals (01, 03, 17); (2) per-vertical render across all 10; (3) author `.claude/dist_volumes/INDEX.html` aggregator. Output: 10 single-page HTML books + cross-volume INDEX.
- Objective Evidence:
  - Builder is already subcorpus-agnostic at `scripts/kb/build_html_volumes.py:1786-1791` (CLI args) and `:1818-1833` (generic chapter-overviews path resolution).
  - 7 of 10 closed verticals already carry CHAPTER_OVERVIEW_MAP_V1 (02, 05, 06, 07, 08, 09, 11); 3 need backfill (01, 03, 17).
  - Test suite at `scripts/kb/tests/test_build_html_volumes.py` (1939 LOC, 36 fixtures) is parametric — applies identically to all 10 verticals.
  - HTML aggregator prior art at `.claude/dist_summary/INDEX.html` demonstrates the single-output-orchestration pattern.
- Why not primary: Subcorpus 10 is the named v12 vertical with PDFs already on disk and highest urgency; deferring it for infra-first work breaks the queued plan order and leaves 248 cards rather than ~263 at v12 close (post-v15 baseline 248 + v12 lower-bound 15 cards). The orchestrator is correctly slotted as a sidecar after v12 or v14 in Codex's verification, not a v12 substitute.

### Alt-4: Two-Vertical Parallel Batch

- Gist: Author subcorpus 10 AND 12 in parallel batches within a single v12 plan. Total: ~35 cards (15-20 behavioral + 15 alt-investment) across 4-5 batches with parallel Codex calibration per round. Breaks the prior "one vertical per loop" assumption. Bundles the matrix L1-row extension for 12 (Track-B preflight) automatically since the loop produces 12 cards.
- Objective Evidence:
  - OCR ledger rows at `.claude/knowledge/_cfa_note_2_chapter_ledger.md` lines 48-49 reserve 15 alt-investment cards across pp.100-113 (7 + 8 split).
  - OCR notes matrix row at `_corpus_planning/05_source_matrix.md:175` already authorizes subcorpora `01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 17` (12 included).
  - v11 Track C1 backfill (4 verticals' chapter overviews authored within one round) demonstrates multi-vertical-within-one-loop feasibility.
  - SCOPE-001/002/003 checks operate per-vertical (`lint_cards.py:1719,1778-1780`), so independent authoring is feasible.
- Why not primary: Per-batch Codex calibration discipline isn't proven for two concurrent verticals; the round-count saving requires truly parallel calibration (else round count regresses to ~12-15, the sum of two sequential verticals). The Track B preflight in PRIMARY enables 12-card authoring in v14 with bounded risk; this alternative could be revisited in v13 if PRIMARY closes cleanly.

### Alt-5: Debt-Paydown Mini-Round

- Gist: v12 ships zero new content cards. Pays down accumulated tech debt: FM006 stance-branch table-driven refactor (consolidates 605 LOC of duplicated per-vertical logic across `lint_cards.py` + `build_manifest.py` into a single STANCE_VOCABULARY table), test-fixture de-duplication, matrix L1-row extension, stale-doc sweep, Aggregate-HTML orchestrator landing. Subcorpus 10 starts v13 with cleaner runway.
- Objective Evidence:
  - v2 precedent at `plans/cfa-quick-read-kb-plan-v2.md` documents a zero-content-card infrastructure-only round (AC-14..AC-19).
  - FM006 duplication identified at `scripts/kb/lint_cards.py:805-1093` (289 LOC) and `scripts/kb/build_manifest.py:742-1057` (316 LOC) = 605 LOC total with 92% semantic overlap.
  - Registry-pattern precedent at `scripts/kb/check_rule_registry.py:32-45` and `scripts/kb/lint_cards.py:258-261` (EDGE_TYPE_REGISTRY) shows the codebase already accepts table-driven dispatch.
  - 59-fixture FM006 test array at `scripts/kb/tests/test_fm006_per_vertical_stance.py:469-527` could be parametrized to reduce per-subcorpus fixture surface ~70%.
- Why not primary: Codex's verification round explicitly said the FM006 refactor pays off "after 12-13 verticals" — paying it down at 10 closed verticals is premature; the additional duplication from one more per-10 branch is bounded. Aggregate-HTML is correctly a sidecar. The matrix L1 extension and doc sweep are CHEAP enough to bundle into PRIMARY's M0 without needing a dedicated round.

## Synthesis Notes

PRIMARY (Alt-2-bundled) is the consensus best-fit: it implements Codex's verified next-3-vertical sequence by closing v12 = subcorpus 10 while landing the Track-B preflight that v13/v14 need, mirroring the v11 R8 Track-A+B+C1 bundling proven to ship in 9 rounds. Selective elements from alternatives can fold into PRIMARY without breaking scope:

- **From Alt-1 (Lean)**: Adopt the "minimum-required deliverable set" discipline as the scope-control rule for Track A — explicitly cap card count at 15-20 (not 20-29 like v10), enforce 5 `_*.md` infra files as the only auxiliary outputs, and refuse scope creep into a 4th batch.
- **From Alt-2 (Methodology refresh)**: Author the per-10 `_style_guide.md` using 17 ethics qualitative-marker precedent (REQUIRES / RECOMMENDS / PROHIBITS) WITHOUT inventing new BIAS/HEURISTIC/ANOMALY linter codes; defer narrative-marker formalization to a post-batch-1 Codex calibration round (matches the 02/11 incremental pattern). Include the per-10 BOUNDARY-DISCIPLINE section (12 subsections, ~60 lines) following the 02 template to partition Shleifer-vs-Gennaioli-Shleifer topic ownership upfront.
- **From Alt-3 (HTML orchestrator)**: Note the orchestrator as the named v13 sidecar (NOT bundled into v12) and have the 3 TRANS-001 verticals' chapter-overview backfill (01, 03, 17) queued as a Track C2 sidecar that could land in v13's M4-equivalent.
- **From Alt-4 (Two-vertical)**: Reject for v12 but explicitly evaluate for v13 — if PRIMARY closes cleanly with bundled Track B (which authorizes 04 AND 12), v13 could attempt a 04+12 parallel batch with the parallel-calibration discipline proven empirically. PRIMARY's Track B is the enabler.
- **From Alt-5 (Debt-paydown)**: Defer the FM006 table-driven refactor to a dedicated infra round after v14 (per Codex's "after 12-13 verticals" threshold); v12 PRIMARY accepts the 13th-stance-branch duplication as known finite-horizon cost. Pull only the matrix L1-row extension forward into PRIMARY's Track B.

Key methodological note on the qualitative-content question: subcorpus 10 does NOT require Critical Rule 1 amendment — "no worked numerics" is style-agnostic. However, the per-10 `_style_guide.md` should explicitly DISALLOW the math-flavored PROVES / DECOMPOSES source-marker set (used in 01, 02, 06, 07, 09) and REQUIRE the 17 ethics-style qualitative-marker set (REQUIRES / RECOMMENDS / PROHIBITS / PERMITS / APPLIES / ASSERTS) for behavioral-claim attribution. This is a style-guide-only change with zero new linter codes — a precedent already established by 17's deviation from the math-marker default.

--- Original Design Draft End ---

## Plan Readiness Status (2026-05-19, post-v15 closure refresh)

Independent inventory pass confirms that **M0 (Track-B preflight) and M1
(per-10 tooling scaffolding) are already complete** on disk and **M2
(per-10 infrastructure authoring) is already complete in skeleton
form**, ready for card-set population. Concretely:

- **M0 Track-B matrix preflight**: DONE.
  - `_corpus_planning/05_source_matrix.md:221` CFA L1 row authorizes
    `{01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 17}` (10 + 04 + 12
    extensions present).
  - Line 228 OCR notes row authorizes
    `{01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 17}` (10 extension
    present).
  - Line 233 Hart+Mas-Colell row authorizes `{02, 10}`.
  - Lines 234-235 Shleifer 2000 + Gennaioli-Shleifer 2018 primary
    rows authorize `{10}`.
- **M0 Track-B (a'') OCR-notes behavioral-content audit**: DONE.
  Audit found zero anchorable behavioral chapters; `primary-cfa-notes`
  is admit-only-defensive (documented in
  `_corpus_planning/08_subcorpus_10_stance_vocabulary.md`).
- **M0 per-10 stance vocabulary file**: DONE.
  `_corpus_planning/08_subcorpus_10_stance_vocabulary.md` authored
  declaring the 4-stance vocabulary
  `{primary-shleifer, primary-gennaioli-shleifer, primary-cfa,
  primary-cfa-notes}`.
- **M1 per-10 FM006 branch + dispatch**: DONE.
  `_lint_fm006_dispatch.py:35` has the `primary-shleifer` entry plus
  the analogous `primary-gennaioli-shleifer` and CFA defensive entries.
  `lint_cards.py` and `build_manifest.py` have the per-10 FM006
  vocabulary block enforcement.
- **M1 per-10 FM006 test fixtures**: DONE.
  `scripts/kb/tests/test_fm006_per_vertical_stance.py` has 12 per-10
  fixtures (admit + coupling-mismatch + cross-vertical), plus
  `scripts/kb/tests/test_build_manifest_per_vertical.py` has the
  per-10 manifest mirror fixtures including 4 primary-shleifer +
  primary-gennaioli-shleifer + primary-cfa + primary-cfa-notes
  admit/reject tests.
- **M2 per-10 infrastructure files (skeleton)**: DONE.
  `.claude/knowledge/10_behavioral_finance/` contains all 5 framework
  files: `_chapter_overviews.md`, `_dependency_order.md`,
  `_diagram_primitives.md`, `_source_role_map.md`, `_style_guide.md`.
  The role map declares **Status: SKELETON (no behavioral cards
  authored yet)** with zero `be-*.md` rows mapped.
- **Remaining work (M3-M5)**:
  - **M3 Card authoring**: 0 of 15-20 `be-*.md` cards authored.
    Batch 1 = 8-10 primary-shleifer cards; Batch 2 = 5-7
    primary-gennaioli-shleifer cards; optional Batch 3 toward upper
    bound.
  - **M4 Volume + skill router + manifest**: `understanding-behavioral-
    finance/SKILL.md` does NOT yet exist (no skill router for 10).
    `volumes/be-volume-draft.md` and outline not yet authored.
    INDEX.md row 22 still says "empty 0 cards"; manifest scaling
    smoke `MIN_CARDS` and `behavioral_required` predicates not yet
    added.
  - **M5 Closure review**: not started.
- **Baseline state at refresh**: `MIN_CARDS = 248` post-v15; aggregate
  manifest 248 cards across 10 closed verticals; v12 BF would be
  the 11th.

This readiness state means v12 execution starts directly at **M3 Batch
1** (8-10 primary-shleifer card authoring) without any M0-M2
back-fill required. The remaining round-budget estimate is
**5-7 rounds** (down from the original 6-8 because M0-M2 are already
landed), with 3 rounds for Batch 1 + Batch 2 authoring, 1-2 rounds
for M4 volume + router + manifest, and 1-2 rounds for M5 closure
review.
