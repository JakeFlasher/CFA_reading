# v15 06 FI Extension Merge: Sibling-Authored FI Cards Into Master

> **Drafted**: 2026-05-19, post v14 QM merge closure (master HEAD `3aa64f6`).
> **Template basis**: `plans/cfa-quick-read-kb-plan-v14-merge-sibling-qm-extension.md` plus lessons learned across that plan's Rounds 0-3 + post-merge hygiene commit.
> **Source sibling**: `/home/jakeshea/CFA_reading_06_addons` (sibling closed its own v14 06-FI add-on plan at Round 10 Finalize, commit `476bfe4`; ~10 RLCR rounds of internal review).

## Goal Description

Bring master `/home/jakeshea/CFA_reading` to functional equivalence with sibling `/home/jakeshea/CFA_reading_06_addons` v14 06-FI add-on by importing **13 new fi-* cards** (8 Tuckman-primary cash-bond practitioner cards across 3 topical clusters + 5 Davidson+Levin-primary MBS-specialty cards across 3 topical clusters), **5 new source-matrix rows** (Tuckman+Serrat 2011 3e, Veronesi 2010 1e, Fabozzi ed. 2012 8e, Davidson+Levin 2014 1e, Duffie+Singleton 2003/2012 reprint — all already on master disk; matrix-row registration only), per-06 FM006 stance vocabulary extension from 6 → 8 values (adds `primary-tuckman` and `primary-davidson-levin`; existing `{primary-cfa, primary-hull, primary-lando, primary-brigo, primary-crepey, supporting-only}` preserved), paired test fixtures, per-06 framework-file growth (`_source_role_map.md` +23 lines, `_dependency_order.md` +85 lines, `_chapter_overviews.md` +46 lines, `_style_guide.md` +40 lines), and a single-commit `MIN_CARDS` bump (235 → 248) plus a new `fixed_income_required` FTS5 predicate set in `smoke_manifest_scaling.py`.

The merge is **one-way** sibling → master. Master's **two** previously-closed extensions must be preserved as authoritative under a hard SHA256 diff-zero invariant: (1) v13a/v13b Chinese-CB closure (10 cb-china-* cards + `fi-chinese-cb-recovery.md` + `rm-chinese-cb-default-cohort-attribution.md` + 8 Chinese-CB PDFs + per-08 13-value FM006 admit-set + cb_required FTS5 predicates); (2) v14 QM extension closure (4 qm-* cards + per-01 FM006 7-value admit-set + qm-required predicates + the data-driven `_STANCE_PDF_SINGLE`/`_STANCE_PDF_DUAL` dispatch tables introduced during v14 QM refactor).

Provenance is preserved via **filesystem copy** from the sibling tree with commit messages referencing the originating sibling v14-06-FI Round N (per DEC-3, mirroring the v14 QM merge). Sibling-modified files outside `06_fixed_income_and_credit/` are triaged individually (per DEC-2). New per-06 FM006 stances are added to the existing `_STANCE_PDF_SINGLE` dispatch table introduced in v14 QM (refactor extension, NOT a separate dispatch path).

**Critical engineering constraint discovered from v14 QM**: master's `scripts/kb/lint_cards.py` is at 1998 lines (under the 2000-line modularity limit but with only ~2 lines of headroom). Adding the v15 06-FI scope requires either (a) extracting the entire FM006 dispatch system into a `_lint_fm006_dispatch.py` helper module (proper refactor), (b) further trimming comments and compacting PDF-constant declarations to free headroom, or (c) accepting a brief over-limit during M2 with a clean post-M3 compaction. See DEC-5 below.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: Live baseline capture and dirty-worktree protection complete before any edit
  - Positive Tests:
    - Plan ledger records current `MIN_CARDS` literal (expected `235` post-v14 QM), current data-row count of `_corpus_planning/05_source_matrix.md` (expected `50` post-v14 QM), current deliverable-ready card count from `python3 scripts/kb/build_manifest.py --retraction-check` (expected `235`), current per-06 FM006 admit-set from both validators (expected `{primary-cfa, primary-hull, primary-lando, primary-brigo, primary-crepey, supporting-only}`, 6 values), current `.claude/retracted_cards.json` SHA256 (expected `4f53cda1...` content `[]`).
    - Current per-01 FM006 admit-set and `_STANCE_PDF_SINGLE` / `_STANCE_PDF_DUAL` dispatch-table contents from v14 QM are documented as the inherited starting state.
    - `git status --short` and `git diff --stat` outputs captured.
  - Negative Tests:
    - Plan references stale `MIN_CARDS = 231` (pre-v14-QM) instead of actual `235`.
    - Subsequent work proceeds while uncommitted user changes overlap with target files.

- AC-2: Pre-merge 4-bucket inventory of every sibling-master differing file
  - Positive Tests:
    - `diff -rq /home/jakeshea/CFA_reading /home/jakeshea/CFA_reading_06_addons` output is captured (filtered for `.git`/`.humanize`/`__pycache__`/`.pytest_cache`) and every differing file is classified into one of `{import, ignore, manually-review, preserve-master-authoritative}` with rationale. Expected total: ~159 differing entries (already enumerated during plan drafting).
    - Inventory explicitly distinguishes sibling-modified 01 QM framework files (sibling lacks v14 QM — preserve-master) from 06 FI framework files (need 3-way merge: master has v13a Crepey extension + fi-chinese-cb-recovery; sibling has v14-FI extension).
  - Negative Tests:
    - Sibling-modified 01 QM framework files silently overwrite master's v14 QM closure state.
    - Sibling's pre-v14-QM `_STANCE_PDF_SINGLE` absence (sibling never had it) is treated as deletion in master rather than as "sibling fork point preceded v14 QM."

- AC-3: Master's v13a/v13b Chinese-CB closure AND v14 QM closure preserved as hard invariants
  - Positive Tests:
    - **v13a/v13b CB paths SHA256 diff-zero** (15 paths: 13 cb-china-*.md cards + fi-chinese-cb-recovery.md + rm-chinese-cb-default-cohort-attribution.md + 9 Chinese-CB PDFs + plans/cfa-quick-read-kb-plan-v13-china-cb-deep-research.md). Use the same baseline-capture-then-recheck pattern as v14 QM AC-3.
    - **v14 QM paths SHA256 diff-zero** (NEW invariant): 4 qm-*.md cards under `01_quantitative_methods/`; per-01 framework files (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`, `_diagram_primitives.md`) at their post-Round-3 HEAD SHA256; `volumes/qm-volume-draft.md` and `volumes/cfa-quick-read-quantitative-methods-volume-outline.md` at their HEAD SHA256.
    - **Validator code preserved (path-scoped)**: per-08 FM006 admit-set literal text in `lint_cards.py` and `build_manifest.py` unchanged; per-01 FM006 admit-set literal text unchanged; `_STANCE_PDF_SINGLE` / `_STANCE_PDF_DUAL` v14-QM-era entries unchanged (the dict GAINS 2 entries for primary-tuckman + primary-davidson-levin but the v14-QM entries are byte-identical).
    - cb_required and qm_required FTS5 predicate sets in `smoke_manifest_scaling.py` unchanged in shape.
  - Negative Tests:
    - Any master-side Chinese-CB card, companion, PDF, plan file, per-08 stance, or cb_required predicate is deleted, modified, or downgraded.
    - Any of the 4 v14 QM cards is deleted or modified.
    - Per-01 FM006 admit-set shrinks below 7 values OR the dispatch table loses v14 QM entries.

- AC-4: Source matrix admission before card import
  - Positive Tests:
    - 5 new rows added to `_corpus_planning/05_source_matrix.md`: Tuckman+Serrat 2011 3e (`primary`, audit GOOD 1669.3 cpp, subcorpora=06), Veronesi 2010 1e (`supporting`, GOOD 1654.8 cpp, subcorpora=06), Fabozzi ed. 2012 8e (`supporting`, GOOD 1928.1 cpp, **subcorpora=06, 04, 12** per sibling's DEC-6 cross-subcorpus pre-authorization), Davidson+Levin 2014 1e (`primary`, GOOD 1742.6 cpp, subcorpora=06), Duffie+Singleton 2003/2012 reprint (`supporting`, GOOD 1787.9 cpp, **subcorpora=06, 11** per sibling's DEC-6 cross-subcorpus pre-authorization).
    - Each row's `source_sha256` re-audited via `tools/audit_pdf_quality.py` against the on-disk PDFs in master's `06_Fixed_Income_and_Credit/` (already byte-identical to sibling, confirmed during plan drafting).
    - `python3 scripts/kb/check_source_matrix.py` exits 0; matrix row count 50 → 55.
  - Negative Tests:
    - Any FI card lands before its primary source is matrix-registered.
    - Fabozzi or Duffie+Singleton row marked `primary_or_supporting: primary` (both must remain `supporting` per AC-3 of sibling's plan).
    - A new card cites Fabozzi or Veronesi or Duffie+Singleton as `Primary raw source:` (rejected by CITE-009 since matrix says supporting).

- AC-5: Per-06 FM006 stance vocabulary extended to 8 values with paired GOOD-quotable matrix rows
  - Positive Tests:
    - `lint_cards.py` per-06 FM006 branch admits exactly `{primary-cfa, primary-hull, primary-lando, primary-brigo, primary-crepey, primary-tuckman, primary-davidson-levin, supporting-only}` (8 values; was 6).
    - `build_manifest.py` per-06 FM006 mirror admits the same 8 values.
    - `ALLOWED_SOURCE_STANCE` global set gains `primary-tuckman` and `primary-davidson-levin` (2 entries).
    - `_STANCE_PDF_SINGLE` dispatch table (introduced during v14 QM refactor) gains 2 entries: `primary-tuckman → TUCKMAN_PDF` and `primary-davidson-levin → DAVIDSON_LEVIN_PDF` (with empty note strings per the v14 QM convention; cross-vertical clarifying notes optional).
    - 2 new PDF constants defined in BOTH validators: `TUCKMAN_PDF = "06_Fixed_Income_and_Credit/Wiley Finance  Fixed Income Securities  Tools for Todays Markets (University Edition) (3rd Edition) (Tuckman, Bruce(Author)) (z-library.sk, 1lib.sk, z-lib.sk).pdf"` and `DAVIDSON_LEVIN_PDF = "06_Fixed_Income_and_Credit/[Financial Management Association Survey and Synthesis] Andrew Davidson, Alexander Levin - Mortgage Valuation Models_ Embedded Options, Risk, and Uncertainty (2014, Oxford University Press) - libgen.li.pdf"`.
    - `SUBCORPUS_06_PRIMARIES` frozenset extended from 5 → 7 entries (+TUCKMAN_PDF, +DAVIDSON_LEVIN_PDF).
    - Per-06 `_source_role_map.md` stance-vocabulary block documents the 8-value vocabulary; each new stance is paired one-to-one with a GOOD-quotable matrix row (primary-tuckman ↔ Tuckman+Serrat 2011 3e; primary-davidson-levin ↔ Davidson+Levin 2014 1e).
  - Negative Tests:
    - Admit-set diverges across the three sites (lint, manifest, role map).
    - A 06 card declaring `primary-tuckman` cites a non-Tuckman PDF as `Primary raw source:` (rejected by FM006 elif chain).
    - A non-06 card declares `primary-tuckman` or `primary-davidson-levin` (rejected by per-NN scope checks; both stances are 06-only).
    - `SUBCORPUS_06_PRIMARIES` is not extended (would create FM006 inconsistency between admit-set and primaries-set).

- AC-6: FM006 lint↔manifest synchronization tested with paired per-06 fixtures and cross-vertical regression
  - Positive Tests:
    - `scripts/kb/tests/test_fm006_per_vertical_stance.py` gains per-06 v14-FI fixtures (paired positive admit + negative cross-vertical reject + FM006-COUPLING wrong-primary tests for both new stances). Target ≥10 new fixtures.
    - Cross-vertical regression: a per-01 stance (e.g., `primary-esl`) on a 06 card is rejected by both validators; a per-06 stance (e.g., `primary-tuckman`) on a 01 card is rejected by both validators; admitting the new 06 stances leaves per-01, per-08, per-11 admit-sets unchanged.
    - `pytest scripts/kb/tests/` exits 0 (currently 137 passed; after v15: 137 + new fixtures all PASS).
  - Negative Tests:
    - A stance passes `lint_cards.py` but fails `build_manifest.py`, or vice versa.
    - A per-08 or per-01 stance is silently admitted in per-06.

- AC-7: Thirteen named FI cards imported intact
  - Positive Tests:
    - The 13 files are present in `.claude/knowledge/06_fixed_income_and_credit/` with full YAML frontmatter (`Use when`, `Primary raw source`, `Supporting sources`, `Repo touchpoints`, `Out of scope`, `Version family`, `CFA Relevance`, `Source Stance`, `deliverable-ready: true`).
    - **8 Tuckman-primary cards**: `fi-on-the-run-off-the-run-mechanics`, `fi-swap-spreads-and-libor-curve`, `fi-repo-and-specials-mechanics`, `fi-treasury-futures-basis`, `fi-butterfly-and-curve-trades`, `fi-term-structure-factor-models`, `fi-binomial-tree-callable-pricing-l2`, `fi-arbitrage-free-valuation-l2`.
    - **5 Davidson+Levin-primary cards**: `fi-mbs-prepayment-models`, `fi-mbs-burnout-and-seasoning`, `fi-mbs-oas-calculation-depth`, `fi-cmo-tranching-mechanics`, `fi-mbs-key-rate-and-effective-duration`.
    - `python3 scripts/kb/lint_cards.py` exits 0 for each.
  - Negative Tests:
    - Any of the 13 cards is missing, truncated, or carries an unaccepted stance value.
    - Frontmatter `deliverable-ready` is missing or `false`.

- AC-8: Critical Rule 1 enforcement on imported FI content
  - Positive Tests:
    - `python3 scripts/kb/lint_cards.py` runs NUM-001 and NUM-002 active on the 13 imported cards and exits 0.
    - Manual spot-check confirms no worked numerical examples — particularly important for Tuckman's cash-bond cards which routinely cover YTM arithmetic, conversion factors, and PSA-style coupon dollar examples in the source. Cards must paraphrase the methodology symbolically without plugging in specific numbers.
  - Negative Tests:
    - Any card contains a worked example such as "compute YTM given price = 95.50, coupon = 4%, n = 10".
    - A PSA or burnout card walks through specific CPR percentages from a sample pool.

- AC-9: EPUB blacklist compliance
  - Positive Tests:
    - No `.epub` path appears in `Primary raw source:` or `Supporting sources:` frontmatter.
    - `python3 scripts/kb/lint_cards.py` runs EPUB-001, EPUB-002, EPUB-003 active and exits 0.
  - Negative Tests:
    - Any imported card cites a `.epub` path.

- AC-10: Citation integrity (syntactic + semantic spot-check; **NOT deferred — lesson from v14 QM Round 1/2**)
  - Positive Tests:
    - Every `Primary raw source:` path exists on disk under `/home/jakeshea/CFA_reading/06_Fixed_Income_and_Credit/` with SHA256 matching the matrix row (confirmed during AC-4 audit step).
    - Page ranges fall within the source PDF's page count (`pdfinfo` verified per card).
    - Every non-heading, non-formula, non-See-Also, non-Escalate paragraph carries a `**Source:**` citation per DENS-001.
    - **For each of the 13 cards**: at least one substantive claim per section (Intuition, Definition, Mathematical Reasoning) is cross-checked against a 1-2-sentence excerpt from the cited PDF page via `pdftotext`. **Total ≥39 spot-check rows** (13 × 3). Recorded in `.humanize/rlcr/<loop>/ac10-semantic-spot-check.md` with the same format used in v14 QM (card path / section / claim / cited PDF / page span / pdftotext extraction method / 1-2 sentence excerpt / verdict SUPPORTED or FIXED).
    - **Lesson from v14 QM**: cited page spans must COVER the claim in-range, not "just beyond." If a claim is supported only by content outside the cited span, the citation MUST be tightened during this round (do not defer as non-blocking).
  - Negative Tests:
    - A cited page is beyond the source PDF's page count.
    - A paragraph lacks a Source: citation.
    - A spot-check claim does not appear on the cited page; OR the claim appears only beyond the cited range and the citation is not tightened during this round.

- AC-11: Per-06 framework files coherent and SCOPE-symmetric
  - Positive Tests:
    - `.claude/knowledge/06_fixed_income_and_credit/_source_role_map.md` enumerates the post-v15 card set: master's pre-existing 23 cards (22 v2-closed + 1 v13a fi-chinese-cb-recovery) plus 13 new = 36 rows. Stance-vocabulary section documents the 8-value v14-FI extension.
    - `_dependency_order.md` includes the 13 new cards in a valid topological order; `python3 scripts/kb/lint_cards.py --check-deps` exits 0.
    - `_chapter_overviews.md` includes per-chapter mention of each new card.
    - `_style_guide.md` per-06 boundary-discipline rule (added by sibling task13.1) is merged into master's existing per-06 style guide preserving any v13a additions.
    - SCOPE-001 / SCOPE-002 / SCOPE-003 diagnostics exit 0 for subcorpus 06.
  - Negative Tests:
    - A card is in the manifest but missing from `_source_role_map.md`.
    - A new card is missing from `_dependency_order.md` or the DAG is non-topological.
    - The merge silently drops master's v13a fi-chinese-cb-recovery entry from any of the 4 framework files.

- AC-12: Volume disposition (per DEC-1)
  - Positive Tests (DEC-1 path-A, default following sibling's DEC-7 = defer):
    - No new entries in `volumes/`. The 13 new cards are NOT yet woven into an FI volume draft (sibling's plan deferred volume integration to a future round).
    - Existing `volumes/cb-volume-draft.md` and other unrelated volumes unchanged.
  - Positive Tests (DEC-1 path-B if user chooses build-now):
    - `volumes/fi-volume-draft.md` and `volumes/cfa-quick-read-fi-volume-outline.md` are authored covering the 23+13 = 36 cards with Option-D backing-card-link pattern.
    - `python3 scripts/kb/check_volume_citations.py volumes/fi-volume-draft.md` exits 0.
  - Negative Tests:
    - Stale partial FI volume lands without `check_volume_citations.py` validation.

- AC-13: Manifest rebuild with zero unintended retractions
  - Positive Tests:
    - `python3 scripts/kb/build_manifest.py --retraction-check` exits 0 after all 13 cards land.
    - Aggregate card count = `baseline_master_count + 13 = 235 + 13 = 248`.
    - The 13 new cards appear with `deliverable_ready: true`.
    - `.claude/retracted_cards.json` is unchanged from the AC-1 baseline.
  - Negative Tests:
    - Any pre-existing master card flips to `deliverable_ready: false`.
    - The manifest gains fewer than 13 new cards (some FI cards silently dropped).

- AC-14: Smoke floor reconciled and `fixed_income_required` predicate set added
  - Positive Tests:
    - `MIN_CARDS` updated from `235` → `248` in `scripts/kb/smoke_manifest_scaling.py` in a single commit at end of merge.
    - New `fixed_income_required` predicate set added with 9 predicates per sibling's AC-7: `{Tuckman, Davidson, "repo specials", "conversion factor", PSA, PAC, burnout, "CMO tranching", "swap spread"}` — chosen by sibling's Codex Round-2 OPTIONAL_IMPROVEMENT to minimize collision with existing predicates.
    - Each `fixed_income_required` predicate produces ≥1 FTS5 hit on the v15-post-merge manifest.
    - Existing predicate sets (`shared`, `equity_required`, `cross_vertical_05_required`, `fra_required`, `cross_vertical_03_required`, `qm_required`, `ethics_required`, `economics_required`, `risk_required`, `cb_required`) unchanged in shape.
    - `python3 scripts/kb/smoke_manifest_scaling.py` exits 0.
  - Negative Tests:
    - Floor bumped before all 13 cards land (partial-merge gate failure).
    - Floor left stale at 235 after closure.
    - A `fixed_income_required` predicate has 0 FTS5 hits.

- AC-15: Full gate stack passes at closure
  - Positive Tests:
    - All of the following exit 0:
      - `python3 scripts/kb/lint_cards.py`
      - `python3 scripts/kb/lint_cards.py --check-deps`
      - `python3 scripts/kb/lint_cards.py --check-skills`
      - `python3 scripts/kb/lint_cards.py --check-style-guide`
      - `python3 scripts/kb/lint_cards.py --check-primitives`
      - `python3 scripts/kb/check_source_matrix.py`
      - `python3 scripts/kb/build_manifest.py --retraction-check`
      - `python3 scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md` (preserved volume) AND `volumes/fi-volume-draft.md` if DEC-1 chooses build-now
      - `python3 scripts/kb/smoke_manifest_scaling.py`
      - `pytest scripts/kb/tests/ tools/tests/`
  - Negative Tests:
    - Any single gate fails or is skipped.

- AC-16: Sibling-modified non-FI files triaged individually (per DEC-2)
  - Positive Tests:
    - Every sibling-modified file outside `06_fixed_income_and_credit/` is enumerated with one of: `import`, `ignore`, `preserve-master-authoritative`, or `merge-by-hand`.
    - Triage explicitly covers: sibling's 01_quantitative_methods/* (sibling lacks v14 QM — preserve-master-authoritative), 02 economics edits, 08 cb-* edits, scripts/kb/* deltas outside the per-06 expansion (notably the lint_cards.py / build_manifest.py / test_fm006 file changes which need scoped patches not bulk-replace because sibling lacks v14 QM dispatch tables), INDEX.md, STATUS.md, README.md, `_corpus_planning/` files.
  - Negative Tests:
    - Sibling's pre-v14-QM scripts/kb/lint_cards.py silently overwrites master's post-v14-QM dispatch-table refactor.
    - Sibling's 02 economics edits overwrite master's Review-Round 17-21 work.

- AC-17: Transient artifact exclusion broadened
  - Positive Tests:
    - Sibling-side files NOT imported into master include: `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` (sibling has its own; master deleted at v13b closure), sibling's `.humanize/rlcr/2026-05-19_01-06-39/` outputs, sibling's `.humanize/skill/2026-05-19_*` outputs, sibling's `.humanize/ideas/v14-06-fi-addons-input-*.md`, sibling-side generated HTML under `.claude/dist*/`, sibling-side `kb_manifest.sqlite` / `kb_manifest.json`.
  - Negative Tests:
    - Any of the above sibling transient artifacts lands in master.

- AC-18: Closure audit evidence ledger **appended to STATUS.md** (NOT the plan — lesson from v14 QM Round 1)
  - Positive Tests:
    - `STATUS.md` carries a new section `## v15 06 FI Extension Merge — Closure Audit Ledger (AC-18)` containing: accepted-files table (≥21 rows), preserved-master / ignored / not-imported table (≥17 rows), quantitative deltas (matrix 50→55, cards 235→248, MIN_CARDS 235→248, retracted_cards SHA unchanged, zero new retraction events, lint_cards.py post-v15 line count), exact gate commands with exit codes, AC-3 SHA256 diff-zero proof pointer/table covering BOTH v13a/v13b CB AND v14 QM paths, AC-19 row-to-card coverage table.
    - The plan file is NOT modified after session start (will be session-locked by start-rlcr-loop hook).
  - Negative Tests:
    - The plan file gains an AC-18 closure ledger section (forbidden during active loop).
    - The closure ledger omits the v14 QM preserve invariant.

- AC-19: Stance/row orphan policy
  - Positive Tests (default expectation — no path-B exception needed for v15):
    - Both `primary-tuckman` and `primary-davidson-levin` are USED by accepted cards (Tuckman by 8 cards, Davidson+Levin by 5 cards). No path-B "stance reserved for future" exception clauses required.
    - Every per-06 imported quotable matrix row has at least one citation from an accepted card:
      - Tuckman ↔ 8 primary-tuckman cards
      - Davidson+Levin ↔ 5 primary-davidson-levin cards
      - Veronesi ↔ supporting in ≥1 card (verify via grep)
      - Fabozzi ↔ supporting in ≥1 card (verify via grep)
      - Duffie+Singleton ↔ supporting in ≥1 card (verify via grep)
  - Negative Tests:
    - Any imported quotable matrix row has zero accepted-card citations (would require fix via additional cross-link from existing 06 cards, or row removal).
    - A rejected card leaves orphan rows / stances / fixtures / framework references at closure.

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

Imports all 13 sibling v14-FI cards into `.claude/knowledge/06_fixed_income_and_credit/`, adds 5 source-matrix rows (2 primary GOOD-quotable + 3 supporting GOOD-quotable with cross-subcorpus pre-authorization for Fabozzi & Duffie+Singleton), extends per-06 FM006 to 8 values with new entries added to the existing v14-QM-introduced `_STANCE_PDF_SINGLE` dispatch table, adds ≥10 paired test fixtures plus cross-vertical regression, grows per-06 framework files (`_source_role_map.md` ~+23 lines, `_dependency_order.md` ~+85 lines, `_chapter_overviews.md` ~+46 lines, `_style_guide.md` ~+40 lines), bumps `MIN_CARDS` 235→248, adds the `fixed_income_required` FTS5 predicate set, updates STATUS.md/README.md/INDEX.md/per-06 SKILL.md, runs the full gate stack including pytest, captures a closure audit ledger with SHA256 diff-zero proof for **both** v13a/v13b CB and v14 QM closures, commits each milestone as a logical checkpoint with messages referencing the originating sibling v14-06-FI Round N. If DEC-1 chooses build-now, additionally authors a fi-volume-draft.md + outline.

### Lower Bound (Minimum Acceptable Scope)

Imports the 13 FI cards, adds the 5 matrix rows, extends per-06 FM006 to 8 values with paired stance↔row coupling, adds ≥10 paired test fixtures + cross-vertical regression, updates the per-06 framework files for SCOPE symmetry, bumps `MIN_CARDS` 235→248 in a single commit, passes the full gate stack at closure, and produces the closure audit ledger with SHA256 diff-zero proof for both prior closures. Volume integration deferred per DEC-1 default (path-A). README/STATUS/INDEX updates limited to status-line changes.

Upper and lower bounds converge at the AC level (all 19 ACs must be satisfied for closure). They differ in: (i) volume integration (DEC-1), and (ii) surrounding-doc polish surface.

### Allowed Choices

- Provenance method **fixed per DEC-3**: filesystem copy from `/home/jakeshea/CFA_reading_06_addons` via `cp`/`rsync`, with commit messages referencing sibling v14-06-FI Round N. Git cherry-pick and manual re-author NOT allowed.
- Non-FI triage policy **fixed per DEC-2**: every sibling-modified file outside `06_fixed_income_and_credit/` is individually reviewed. Default disposition `preserve-master-authoritative` (sibling forked from a pre-v14-QM-and-pre-v13a-CB state, so master is ahead on 01 QM and 08/06/11 cb-china domains).
- Stance-vocabulary breadth **fixed per DEC-4**: 8-value sibling-compatible admit-set (existing 6 + new 2). Both new stances are used by accepted cards — no path-B exception needed.
- Validator-modularity-limit strategy **per DEC-5**: see Pending User Decisions.
- Deliverable scope **per DEC-1**: see Pending User Decisions.
- Can use: existing gate stack; existing v14-QM-era dispatch tables (`_STANCE_PDF_SINGLE` / `_STANCE_PDF_DUAL` in `lint_cards.py`); pytest harness; standard Python stdlib; `diff -rq`, `cp`, `rsync`, `sha256sum`, `pdfinfo`, `pdftotext`.
- Cannot use: pandoc, PyYAML, networkx, graphviz, pydot, JavaScript frameworks, remote network calls, CDN-loaded assets (per CLAUDE.md). Cannot bypass any of the 9 deterministic gates. Cannot weaken Critical Rule 1 NUM-001/002 or DEC-2 EPUB blacklist regex. Cannot modify per-01 / per-02 / per-03 / per-05 / per-07 / per-08 / per-09 / per-11 / per-17 FM006 branches (only per-06 changes are in scope). Cannot modify the v14-QM dispatch-table entries (only ADD primary-tuckman + primary-davidson-levin entries).

## Feasibility Hints and Suggestions

### Conceptual Approach

The merge runs as a 7-milestone sequence largely mirroring the v14 QM merge:

```
sibling /CFA_reading_06_addons       master /CFA_reading
        ┌──────────────┐                   ┌──────────────┐
        │ 13 new FI    │                   │ baseline:    │
        │ cards + 5    │                   │ 235 cards,   │
        │ matrix rows  │   filesystem      │ 50 matrix    │
        │ + per-06     │   copy with       │ rows, per-06 │
        │ FM006 8-val  │── attribution ──▶ │ FM006 6-val  │
        │ (+ Tuckman   │                   │ + v13a/v13b  │
        │  + Davidson  │                   │ CB + v14 QM  │
        │  +Levin) +   │                   │ closures     │
        │ fixed-inc    │                   │ (preserved)  │
        │ FTS5 set     │                   │              │
        └──────────────┘                   └──────────────┘
                                                   │
                                                   ▼
                            ┌──────────────────────────────────────┐
                            │ M0  Baseline + Decisions + Inventory │
                            │       + dual SHA256 baselines        │
                            │       (v13a/v13b CB + v14 QM)        │
                            ├──────────────────────────────────────┤
                            │ M1  Source matrix admission          │
                            │      (5 rows + check_source_matrix)  │
                            ├──────────────────────────────────────┤
                            │ M2  Per-06 FM006 extension           │
                            │      (lint + manifest + role_map +   │
                            │       ≥10 paired test fixtures +     │
                            │       dispatch-table extension +     │
                            │       2000-line-limit strategy)      │
                            ├──────────────────────────────────────┤
                            │ M3  Card import (13 cards + per-06   │
                            │      framework files coherent)       │
                            ├──────────────────────────────────────┤
                            │ M4  Manifest rebuild + MIN_CARDS     │
                            │      bump 235 → 248 + new            │
                            │      fixed_income_required predicates │
                            ├──────────────────────────────────────┤
                            │ M5  Non-FI triage + volume disp      │
                            │      (DEC-2 review + DEC-1 volume)   │
                            ├──────────────────────────────────────┤
                            │ M6  Final gates + closure ledger     │
                            │      (dual SHA256 diff proof +       │
                            │       11-gate stack + STATUS.md      │
                            │       AC-18 ledger + README sync)    │
                            └──────────────────────────────────────┘
```

Key lessons applied from v14 QM:
- AC-3 invariant now covers **two** previous closures (v13a/v13b CB AND v14 QM); SHA256 baseline at M0 must include both sets.
- AC-10 spot-check must use in-range excerpts; tightening citations (if any) happens in this round, not deferred.
- AC-18 closure ledger goes to STATUS.md, not the plan (plan is session-locked).
- Code/comment style: no `AC-`, `Milestone`, `Step`, `Phase` plan-workflow markers in implementation code/comments.
- Dispatch-table refactor pattern from v14 QM is the extension target — new entries added in lockstep across lint admit-set + manifest mirror + dispatch table + role-map vocabulary block + test fixtures.

### Relevant References

- `/home/jakeshea/CFA_reading/scripts/kb/lint_cards.py` — 1998 lines post-v14-QM; `_STANCE_PDF_SINGLE` at ~line 500, per-06 FM006 branch at ~line 1180+. Critical: under 2000-line limit by 2 lines only.
- `/home/jakeshea/CFA_reading/scripts/kb/build_manifest.py` — `_validate_rows()` per-06 mirror; `_STANCE_PDF_SINGLE`-equivalent NOT YET refactored (Round 5 finding deferred; v15 could optionally absorb).
- `/home/jakeshea/CFA_reading/scripts/kb/smoke_manifest_scaling.py` — `MIN_CARDS=235`; predicate sets to extend with `fixed_income_required` 9-predicate group.
- `/home/jakeshea/CFA_reading/scripts/kb/tests/test_fm006_per_vertical_stance.py` — 905 lines post-v14-QM; sibling's test file is 754 lines (PRE-v14-QM); cannot bulk-replace.
- `/home/jakeshea/CFA_reading/_corpus_planning/05_source_matrix.md` — 50-row baseline post-v14-QM; AC-4 adds 5 rows → 55.
- `/home/jakeshea/CFA_reading_06_addons/.claude/knowledge/06_fixed_income_and_credit/` — 13 new fi-* card source files (sibling-only).
- `/home/jakeshea/CFA_reading_06_addons/plans/cfa-quick-read-kb-plan-v14.md` — sibling's plan (88KB, 12 ACs, 10 RLCR rounds).
- `/home/jakeshea/CFA_reading_06_addons/.humanize/rlcr/2026-05-19_01-06-39/` — sibling's RLCR round outputs (10 rounds + Finalize).
- `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v14-merge-sibling-qm-extension.md` — this plan's template basis.

## Dependencies and Sequence

### Milestones

1. M0: Baseline + Decisions + Inventory (AC-1, AC-2)
   - Capture live state: `MIN_CARDS`, matrix row count, deliverable-ready, per-06 admit-set, per-01 admit-set + dispatch-table contents (v14-QM inheritance), retracted_cards SHA, `git status`/`git diff`.
   - **Dual SHA256 baseline capture**: (a) v13a/v13b CB paths (15 items per v14-QM plan); (b) v14 QM paths (4 qm-*.md cards + per-01 framework files + qm-volume-draft.md + volume outline).
   - Resolve DEC-1 / DEC-2 / DEC-3 / DEC-4 / DEC-5 before M1 begins.
   - Run `diff -rq` between master and sibling; classify ~159 differing entries into 4 buckets.

2. M1: Source matrix admission (AC-4)
   - Re-audit 5 FI source PDFs via `tools/audit_pdf_quality.py` (PDFs already byte-identical to sibling on disk; just verify SHA256 + GOOD audit).
   - Insert 5 new rows into `_corpus_planning/05_source_matrix.md` with cross-subcorpus pre-authorization for Fabozzi (06, 04, 12) and Duffie+Singleton (06, 11).
   - Run `python3 scripts/kb/check_source_matrix.py` to gate.

3. M2: Per-06 FM006 extension + dispatch table extension (AC-5, AC-6)
   - Edit `scripts/kb/lint_cards.py` per-06 FM006 admit-set 6 → 8 values.
   - Edit `scripts/kb/build_manifest.py` per-06 FM006 mirror.
   - Add 2 new PDF constants (TUCKMAN_PDF, DAVIDSON_LEVIN_PDF) to BOTH validators.
   - Add 2 entries to `_STANCE_PDF_SINGLE` dispatch table (lint_cards.py).
   - Add 2 elif branches in build_manifest.py's per-stance coupling chain (manifest does NOT yet have a dispatch table per the deferred Round-5 finding; we extend the elif chain to mirror v14-QM additions).
   - Extend `SUBCORPUS_06_PRIMARIES` frozenset by 2 entries.
   - Edit per-06 `_source_role_map.md` stance-vocabulary block to document 8-value vocabulary.
   - Author ≥10 paired test fixtures + cross-vertical regression in `test_fm006_per_vertical_stance.py` (scoped append; do NOT bulk-replace because sibling's test file lacks v14-QM fixtures).
   - **DEC-5-aware**: monitor `wc -l scripts/kb/lint_cards.py` during M2. If exceeds 2000, apply DEC-5 strategy (refactor / compact / extract).
   - Run `pytest scripts/kb/tests/test_fm006_per_vertical_stance.py` to gate.

4. M3: Card import (AC-7, AC-8, AC-9, AC-10, AC-11)
   - Filesystem-copy 13 sibling FI cards into `.claude/knowledge/06_fixed_income_and_credit/`.
   - **3-way merge** of per-06 framework files (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`): master has v13a fi-chinese-cb-recovery additions; sibling has v14-FI additions; output must contain both.
   - Update `.claude/skills/understanding-fixed-income-and-credit/SKILL.md` to enumerate 23 (master pre-merge) + 13 (new) = 36 cards.
   - Run lint suite to gate.
   - Perform **AC-10 semantic spot-check** (≥39 rows in `.humanize/rlcr/<loop>/ac10-semantic-spot-check.md`). If any claim is out-of-range, tighten citation during M3 (do not defer).

5. M4: Manifest rebuild + MIN_CARDS bump + fixed_income_required predicates (AC-13, AC-14)
   - Run `python3 scripts/kb/build_manifest.py --retraction-check`; verify 13 cards added, zero retractions, aggregate count = 248.
   - In a single commit, edit `scripts/kb/smoke_manifest_scaling.py`:
     - Bump `MIN_CARDS` 235 → 248.
     - Add `fixed_income_required` predicate set with 9 predicates per sibling AC-7.
   - Run smoke test to gate.

6. M5: Non-FI triage + volume disposition (AC-16, AC-17, AC-12)
   - Execute individual-review triage of sibling-modified non-FI files per DEC-2; apply imports/preserves/merges as classified in M0 inventory.
   - Verify no transient sibling artifacts leaked.
   - Execute DEC-1 volume disposition (default: defer; path-B: build now).

7. M6: Final gates + closure ledger (AC-3, AC-15, AC-18, AC-19)
   - **Dual post-merge SHA256 diff-zero verify** (v13a/v13b CB paths + v14 QM paths).
   - Run full 11-gate stack.
   - Produce row-to-card coverage table; verify AC-19 (all stances used; all rows cited).
   - Update STATUS.md / README.md / INDEX.md with closure notes; append AC-18 closure ledger to STATUS.md (NOT to plan).

### Inter-milestone dependencies

- M0 must complete before M1 (baseline + decisions feed all downstream work).
- M1 must complete before M2 (matrix rows must exist before stance↔row coupling can be tested).
- M2 must complete before M3 (cards declare stances; stances must be admitted first).
- M3 must complete before M4 (manifest counts the cards).
- M4 must complete before M5 (manifest stability is prerequisite for volume citation checks).
- M5 must complete before M6.
- AC-3 dual SHA256 diff proof captured at M0 and verified at M6.

## Task Breakdown

Each task carries exactly one routing tag (`coding` = Claude executes; `analyze` = Codex/Opus consultation).

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task-01 | Capture live baseline (MIN_CARDS=235, matrix row count=50, deliverable-ready, per-06 admit-set, per-01 admit-set + dispatch-table contents, retracted_cards SHA, git status, git diff) | AC-1 | coding | - |
| task-02 | Run `diff -rq` master vs sibling (filtered); classify ~159 entries into 4 buckets; append inventory ledger | AC-2 | coding | task-01 |
| task-03a | Capture SHA256 baseline for v13a/v13b CB paths (15 items) | AC-3 | coding | task-01 |
| task-03b | Capture SHA256 baseline for v14 QM paths (4 cards + per-01 framework + volumes) | AC-3 | coding | task-01 |
| task-04 | Re-audit 5 FI source PDFs via `tools/audit_pdf_quality.py`; verify GOOD ratings + SHA256 match | AC-4 | coding | task-02 |
| task-05 | Insert 5 new rows into `_corpus_planning/05_source_matrix.md` with cross-subcorpus pre-authorization | AC-4 | coding | task-04 |
| task-06 | Run `check_source_matrix.py`; iterate until exit 0 | AC-4 | coding | task-05 |
| task-07a | Edit lint_cards.py: per-06 FM006 admit-set 6→8; ALLOWED_SOURCE_STANCE +2; 2 PDF constants; SUBCORPUS_06_PRIMARIES +2 | AC-5 | coding | task-06 |
| task-07b | Edit lint_cards.py: 2 entries added to `_STANCE_PDF_SINGLE` dispatch table for primary-tuckman + primary-davidson-levin | AC-5 | coding | task-07a |
| task-08 | Edit build_manifest.py: per-06 FM006 mirror; ALLOWED_SOURCE_STANCE +2; PDF constants; 2 new elif branches in coupling chain | AC-5 | coding | task-07b |
| task-09 | Edit `_source_role_map.md` 8-value vocabulary block + stance↔row pairing notes | AC-5 | coding | task-08 |
| task-10 | Append ≥10 paired per-06 test fixtures + cross-vertical regression to `test_fm006_per_vertical_stance.py` (scoped, no bulk-replace) | AC-6 | coding | task-09 |
| task-11 | Run pytest on test_fm006; iterate until exit 0 | AC-6 | coding | task-10 |
| task-11b | Verify lint_cards.py line count under 2000 (or apply DEC-5 strategy) | AC-5 / DEC-5 | coding | task-11 |
| task-12 | Filesystem-copy 13 sibling FI cards into `.claude/knowledge/06_fixed_income_and_credit/` | AC-7 | coding | task-11b |
| task-13 | 3-way merge of per-06 framework files (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`); preserve master v13a additions + sibling v14-FI additions | AC-11 | coding | task-12 |
| task-14 | Update `.claude/skills/understanding-fixed-income-and-credit/SKILL.md` to 36 cards | AC-11 | coding | task-13 |
| task-15 | Run lint suite (`--check-deps`, `--check-skills`, `--check-style-guide`, `--check-primitives`); iterate until exit 0 | AC-7, AC-8, AC-9, AC-11 | coding | task-14 |
| task-16 | AC-10 semantic spot-check: 39 rows (13 cards × 3 sections); record in `.humanize/rlcr/<loop>/ac10-semantic-spot-check.md`; tighten any out-of-range citations during this task | AC-10 | coding | task-15 |
| task-codex-mid | Mid-merge Codex (or Opus sub-agent) calibration reviewing M3 outcomes before manifest rebuild | AC-7, AC-10 | analyze | task-16 |
| task-17 | Run `build_manifest.py --retraction-check`; verify 13 cards added, zero retractions, aggregate=248 | AC-13 | coding | task-codex-mid |
| task-18 | Edit `smoke_manifest_scaling.py`: bump `MIN_CARDS` 235→248 + add `fixed_income_required` predicate set (9 predicates) | AC-14 | coding | task-17 |
| task-19 | Run `smoke_manifest_scaling.py`; verify all 9 `fixed_income_required` predicates produce ≥1 hit | AC-14 | coding | task-18 |
| task-20 | DEC-1 volume disposition (default defer; path-B = author fi-volume-draft.md + outline) | AC-12 | coding | task-19 |
| task-21 | Execute individual-review triage of sibling-modified non-FI files per M0 inventory; apply imports / preserves / merges per DEC-2 | AC-16 | coding | task-20 |
| task-22 | Verify no sibling transient artifacts leaked (AC-17 exclusion list) | AC-17 | coding | task-21 |
| task-23a | Compute post-merge SHA256 of v13a/v13b CB paths from task-03a baseline; diff-zero proof | AC-3 | coding | task-22 |
| task-23b | Compute post-merge SHA256 of v14 QM paths from task-03b baseline; diff-zero proof | AC-3 | coding | task-22 |
| task-24 | Run full 11-gate closure stack; iterate until all exit 0 | AC-15 | coding | task-23b |
| task-25 | Produce row-to-card coverage table; verify AC-19 (all stances used + all rows cited) | AC-19 | coding | task-24 |
| task-26 | Update STATUS.md / README.md / INDEX.md with v15 closure notes (235→248 aggregate; 06 vertical promoted to 36 cards) | AC-18 | coding | task-25 |
| task-27 | Append `## v15 06 FI Extension Merge — Closure Audit Ledger (AC-18)` to **STATUS.md** (NOT to plan); include accepted/preserved/rejected tables, deltas, gate commands, dual SHA256 diff proof, row-to-card coverage table | AC-18 | coding | task-26 |
| task-codex-final | Final cross-vertical Codex (or Opus) sign-off reviewing closure ledger + dual SHA256 preservation proof | AC-3, AC-18 | analyze | task-27 |

## Claude-Codex Deliberation

### Initial Agreements (pre-RLCR; to be re-tested in convergence rounds)

- 19 ACs cover sibling's 12 ACs plus additions for dual-prior-closure preservation (v13a/v13b CB AND v14 QM), and explicit AC-18 STATUS.md routing.
- M0–M6 ordering reflects the source-matrix-first principle proven during v14 QM.
- Dispatch-table extension (v14 QM precedent) is the cleanest mechanism for the 2 new stances.
- All 5 source PDFs are already on master disk (no transfer needed; matrix-row registration only).

### Open Questions for First Convergence Round

- Is the 39-row AC-10 spot-check ledger over-rigorous, or right-sized for a 13-card import? (sibling did much less rigor)
- Should DEC-5 force a refactor BEFORE M2 to give lint_cards.py headroom, or accept tactical compaction?
- Is the `fixed_income_required` predicate set "Tuckman / Davidson / ..." too author-name-heavy (collision risk with body-text mentions of authors as supporting citations)?

### Convergence Status

- **Initial draft**. Codex / Opus sub-agent review pending.

## Pending User Decisions

All 5 decisions are now RESOLVED (no PENDING items remain). They are recorded here for traceability.

- DEC-1: Volume disposition. **RESOLVED — Path B (Build now)**. Author `volumes/fi-volume-draft.md` + outline covering 36 cards (23 master + 13 v15) with Option-D backing-card-link pattern. AC-12 path-B gates apply.

- DEC-2: Sibling-modified non-FI file triage. **RESOLVED — Path A (individual review)** per v14 QM precedent. Default disposition `preserve-master-authoritative` because sibling forked pre-v14-QM and pre-v13a.

- DEC-3: Provenance preservation method. **RESOLVED — Path A (filesystem copy + attribution)** per v14 QM precedent.

- DEC-4: Stance-vocabulary breadth. **RESOLVED — Path A (8-value sibling-compatible)**. Both new stances are used by accepted cards; no AC-19 path-B exception needed.

- DEC-5: `lint_cards.py` 2000-line modularity strategy. **RESOLVED — Path B (refactor)**. Extract `_STANCE_PDF_SINGLE` / `_STANCE_PDF_DUAL` dispatch tables + per-stance coupling helpers into new `scripts/kb/_lint_fm006_dispatch.py` helper module (following the existing `_lint_density.py` / `_lint_doc_overview.py` / `_lint_misc_gates.py` pattern). Saves ~80 lines from `lint_cards.py`; future-proofs for v16+. Manifest dispatch (Round 5 deferred item) also extracted to the same helper for byte-equivalent mirror.

## Execution Context

This plan is being executed **outside the formal RLCR loop** at the user's request. The `humanize:start-rlcr-loop` machinery is not active; mid-merge and final reviews use **Opus general-purpose sub-agents** (via the Agent tool) in place of Codex. The plan file is therefore NOT session-locked. Closure ledger lands in STATUS.md per the v14 QM lesson (consistent location across both plans).

## Implementation Notes

### Code Style Requirements

- Implementation code and comments must NOT contain plan-specific terminology such as `AC-`, `Milestone`, `Step`, `Phase`, or similar workflow markers (lesson from v14 QM Round 1: post-Round-0 review explicitly required removing such terms from validator comments and diagnostic messages introduced by v14).
- Use descriptive, domain-appropriate naming in code: e.g., `STANCE_ADMIT_SET_06`, `PER_06_FM006_BRANCH`, `TUCKMAN_PDF`, `DAVIDSON_LEVIN_PDF`, `FIXED_INCOME_REQUIRED_PREDICATES`. Avoid plan-workflow identifiers.
- Commit messages MAY reference the sibling's originating v14-06-FI Round N (DEC-3 attribution requirement) but master commit messages should focus on the change itself, not the plan's internal phase labels.
- Test fixture names should describe the scenario tested (e.g., `test_per_06_admits_primary_tuckman_when_paired_with_tuckman_row`), not the plan AC they cover.
- **Citation-inheritance discipline (lesson from v14 QM Round 3)**: when any card's `Primary raw source:` page span is changed, **also** update: (a) the role-map row, (b) the `_chapter_overviews.md` overview-paragraph `**Source:**` marker that propagates into the volume, (c) any volume-draft paragraph that inherits the same citation. A single grep `pp.<OLD-N-M>` outside `.humanize/` should return zero hits after the fix.

### Lessons Learned From v14 QM (applied in v15 design)

1. **AC-3 invariant scope**: extends to cover the previous merge's protected state (v15 must preserve BOTH v13a/v13b CB AND v14 QM).
2. **Plan file session-locked during RLCR loop**: AC-18 closure ledger pre-routed to STATUS.md.
3. **Citation-inheritance**: AC-10 spot-check must include in-range excerpts; tightening citations is in-scope for this round.
4. **README/STATUS per-vertical counts**: must reconcile to manifest output (lesson from v14 QM Round 3 P3 fix).
5. **No plan terminology in code**: AC-5/v14-QM-style references stripped from validator additions.
6. **Validator under 2000 lines**: DEC-5 must resolve before M2 over-shoots.
7. **Dispatch-table extension pattern**: new per-NN stances added to `_STANCE_PDF_SINGLE` via 2-line dict entries, not via 7-line elif branches.
8. **Asymmetric wiring fix**: when v15 imports cards that cross-link to 06 cards, also add back-links in those 06 cards (queued items hygiene pattern from v14 QM post-merge commit).
9. **3-way framework merge**: per-06 framework files require careful merge because master has v13a additions (fi-chinese-cb-recovery + Crepey cross-subcorpus extension) that sibling lacks.
10. **DEC-2 default preserve-master**: sibling forked from a state that lacks master's v13a/v13b AND v14 QM work; preserve-master is the strong default.
