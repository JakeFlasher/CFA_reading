# v16 03 FRA Extension Merge: Sibling-Authored Kieso CB-Cap Cards Into Master

> **Drafted**: 2026-05-20, mid v12 M3 Batch 0 closure (master HEAD `e4992c5`).
> **Template basis**: `plans/cfa-quick-read-kb-plan-v14-merge-sibling-qm-extension.md` + `plans/cfa-quick-read-kb-plan-v15-merge-sibling-fi-extension.md` (the two prior sibling-merge templates).
> **Source sibling**: `/home/jakeshea/CFA_reading_03_addons` (sibling closed its own v14 03 Kieso CB-Cap Add-On plan; see `plans/cfa-quick-read-kb-plan-v14-03-kieso-cb-cap.md` in the sibling tree).

## Goal Description

Bring master `/home/jakeshea/CFA_reading` to functional equivalence with sibling `/home/jakeshea/CFA_reading_03_addons` v14 03 Kieso CB-Cap Add-On by importing **5 new fra-* cards** focused on issuer-side convertible-bond compound-instrument accounting under IAS 32 / IFRS 9 (mandatory liability/equity split at issuance, effective-interest amortization of the bond-side liability, conversion-event derecognition, extinguishment accounting on issuer call, compound-instrument disclosure requirements), **5 new source-matrix rows** (Kieso 4ed IFRS 2020 as `primary`, plus 4 supporting-dormant rows: Robinson+Henry+Pirie+Broihahn 2020 4ed CFA-FSA, White+Sondhi+Fried 2003 3ed, Schilit+Perler 2018 4ed *Financial Shenanigans*, Stickney+Brown+Wahlen 2013 8ed FRA-and-Valuation — all already on master disk; matrix-row registration only), per-03 FM006 stance vocabulary extension from 3 → 4 values (adds `primary-kieso`; existing `{primary-penman, primary-cfa, primary-cfa-notes}` from v5 DEC-2 hybrid policy preserved), paired test fixtures, per-03 framework-file growth (`_source_role_map.md` ~+12 lines, `_dependency_order.md` ~+25 lines, `_chapter_overviews.md` ~+50 lines with a new Chapter 7 "Issuer-Side CB Compound-Instrument Accounting", `_style_guide.md` ~+30 lines, `_future_03_resolution.md` newly imported), `volumes/fra-volume-draft.md` extended with a new Chapter 7 (~+200 lines), and a single-commit `MIN_CARDS` bump (248 → 256; revised from 258 per Round 2 Codex Path A scope-reduction) plus a new `fra_compound_required` FTS5 predicate set in `smoke_manifest_scaling.py`.

The merge is **one-way** sibling → master. Master's **four** previously-closed extensions plus the **in-progress v12 BF Batch 0** must be preserved as authoritative under a hard SHA256 diff-zero invariant: (1) v13a/v13b Chinese-CB closure (10 cb-china-* cards + `fi-chinese-cb-recovery.md` + `rm-chinese-cb-default-cohort-attribution.md` + 8 Chinese-CB PDFs + per-08 13-value FM006 admit-set + cb_required FTS5 predicates); (2) v14 QM extension closure (4 qm-* cards + per-01 framework + qm-volume-draft.md + per-01 FM006 7-value admit-set + qm-required predicates + the `_lint_fm006_dispatch.py` helper module introduced during v14 QM refactor); (3) v15 06 FI extension closure (13 fi-* cards + per-06 framework + per-06 8-value FM006 admit-set + fixed_income_required predicates + the chapter-lead Option-D backing-card links in fi-volume-draft.md); (4) v12 BF Batch 0 mid-state (5 be-* foundation cards + per-10 framework + per-10 4-value FM006 admit-set + per-10 fixtures; the v12 plan execution will resume Batches 1-2 + M4-M5 after v16 lands).

Provenance is preserved via **filesystem copy** from the sibling tree with commit messages referencing the originating sibling v14-03-Kieso round (per DEC-3, mirroring the v14 QM and v15 FI merges). Sibling-modified files outside `03_financial_reporting_analysis/` are triaged individually (per DEC-2). New per-03 FM006 stance `primary-kieso` is added to the existing `_STANCE_PDF_SINGLE` dispatch table introduced in v14 QM and extended in v15 FI (refactor extension, NOT a separate dispatch path).

**Engineering scope note**: master's `scripts/kb/lint_cards.py` is at 1977 lines post-v15 (within the 2000-line modularity limit). Adding the per-03 FM006 admit-set extension from 3 → 4 values requires ~3 lines (one new admit value: `primary-kieso`); adding the new `TUCKMAN_PDF`-style `KIESO_PDF` constant requires ~3 lines; adding the dispatch-table entry requires ~2 lines. Net `lint_cards.py` growth: ~10 lines (well under the modularity limit). `build_manifest.py` mirror grows similarly. Per Round 0.5 [P1] FIND-1: the v5 closure already admitted `primary-cfa-notes` per its DEC-2 hybrid-policy decision; the actual baseline admit-set is 3 values, not the 2 originally claimed in this plan body.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: Live baseline capture and dirty-worktree protection complete before any edit
  - Positive Tests:
    - Plan ledger records current `MIN_CARDS` literal (expected `248` post-v15, NOT yet bumped to reflect v12 Batch 0 manifest of 253), current data-row count of `_corpus_planning/05_source_matrix.md` (expected `54` post-v15 (reviewer-verified count via `awk '/^## Matrix$/,/^## Notes$/'`)), current deliverable-ready card count from `python3 scripts/kb/build_manifest.py --retraction-check` (expected `253` after v12 Batch 0), current per-03 FM006 admit-set from both validators (expected `{primary-penman, primary-cfa, primary-cfa-notes}`, 3 values (per v5 DEC-2 hybrid policy)), current `.claude/retracted_cards.json` SHA256 (expected `4f53cda1...` content `[]`).
    - Current per-01 / per-06 / per-08 / per-10 / per-11 / per-17 FM006 admit-sets from v9..v15 closures are documented as the inherited starting state.
    - `git status --short` and `git diff --stat` outputs captured.
  - Negative Tests:
    - Plan references stale `MIN_CARDS = 235` (pre-v15) or `MIN_CARDS = 214` (pre-v13a) instead of actual `248`.
    - Subsequent work proceeds while uncommitted user changes overlap with target files.

- AC-2: Pre-merge 4-bucket inventory of every sibling-master differing file
  - Positive Tests:
    - `diff -rq /home/jakeshea/CFA_reading /home/jakeshea/CFA_reading_03_addons` output is captured (filtered for `.git`/`.humanize`/`__pycache__`/`.pytest_cache`) and every differing file is classified into one of `{import, ignore, manually-review, preserve-master-authoritative}` with rationale.
    - Inventory explicitly distinguishes sibling-modified 01 QM framework files (sibling lacks v14 QM — preserve-master), 06 FI framework files (sibling lacks v15 FI — preserve-master), 08 CB framework files (sibling lacks v13a/v13b — preserve-master), 10 BF framework files (sibling lacks v12 mid-state — preserve-master), 11 RM `rm-chinese-cb-default-cohort-attribution` (sibling lacks v13a Round-10 companion — preserve-master) from 03 FRA framework files (need 3-way merge: master has v6 closure; sibling has v14-03-Kieso extension).
  - Negative Tests:
    - Sibling-modified 01 / 06 / 08 / 10 / 11 framework files silently overwrite master's v13a/v13b/v14/v15/v12-Batch-0 closure state.
    - Sibling's pre-v13a state of `MIN_CARDS = 225` overwrites master's post-v15 `MIN_CARDS = 248`.

- AC-3: Master's four prior closures + in-progress v12 BF Batch 0 preserved as hard invariants
  - Positive Tests:
    - **v13a/v13b CB paths SHA256 diff-zero** (25 paths: 13 cb-china-*.md cards + fi-chinese-cb-recovery.md + rm-chinese-cb-default-cohort-attribution.md + 9 Chinese-CB-research PDFs + plans/cfa-quick-read-kb-plan-v13-china-cb-deep-research.md; the 15-card subset of these comprises the protected card files specifically, the remaining 10 are PDFs + plan).
    - **v14 QM paths SHA256 diff-zero** (11 paths): 4 qm-*.md cards under `01_quantitative_methods/`; 5 per-01 framework files (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`, `_diagram_primitives.md`) at their post-v14 HEAD SHA256; `volumes/qm-volume-draft.md` and `volumes/cfa-quick-read-quantitative-methods-volume-outline.md` at their HEAD SHA256.
    - **v15 06 FI paths SHA256 diff-zero**: 13 v15 fi-*.md cards + per-06 framework (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`) at post-v15 HEAD; `volumes/fi-volume-draft.md` (with 9 chapter-lead Option-D backing-card links) at HEAD; `volumes/cfa-quick-read-fi-volume-outline.md` at HEAD; `scripts/kb/_lint_fm006_dispatch.py` at HEAD.
    - **v12 BF Batch 0 paths SHA256 diff-zero** (NEW invariant): 5 be-*.md foundation cards under `10_behavioral_finance/`; per-10 framework files (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`, `_diagram_primitives.md`) at post-Batch-0 HEAD; `_corpus_planning/08_subcorpus_10_stance_vocabulary.md` at HEAD.
    - **Validator code preserved (SEMANTIC invariant; SYNTACTIC refactor permitted per DEC-5 path-(a))**: per-08, per-01, per-06, per-10, per-11 FM006 admit-set VALUES (the set of admitted stances per subcorpus) unchanged; per-stance coupling rules (which PDF a stance must cite as Primary) unchanged; all 100+ existing pytest fixtures in `test_fm006_per_vertical_stance.py` + `test_build_manifest_per_vertical.py` still pass post-refactor. The SYNTACTIC form (literal text, line layout, internal helper structure) of `lint_cards.py` + `build_manifest.py` per-NN branches IS permitted to change under the DEC-5 path-(a) refactor that generalises admit-set checks into `_lint_fm006_dispatch.py`. Confirmed by user at Round 1.5 (2026-05-20). `_lint_fm006_dispatch.py` GAINS 1 entry for primary-kieso AND undergoes interpretation-(a) restructure to support cleaner v17+ per-NN extensions; the prior v15-era dict entries are preserved semantically but reorganized syntactically. Post-refactor regression gate: full pytest must pass with zero count drop (currently ~103 fixtures across both test files; post-v16 ≥111 fixtures expected after AC-6 additions).
    - cb_required, qm_required, fixed_income_required, behavioral_required (if v12 has added one) FTS5 predicate sets in `smoke_manifest_scaling.py` unchanged in shape.
  - Negative Tests:
    - Any master-side Chinese-CB card / QM card / FI card / BF card / cross-vertical companion is deleted, modified, or downgraded.
    - Per-01, per-06, per-08, per-10, per-11 FM006 admit-sets shrink OR the dispatch table loses prior entries.

- AC-4: Source matrix admission before card import
  - Positive Tests:
    - 5 new rows added to `_corpus_planning/05_source_matrix.md`: Kieso+Weygandt+Warfield 2020 4ed IFRS (`primary`, audit GOOD, subcorpora=03), Robinson+Henry+Pirie+Broihahn 2020 4ed CFA-FSA (`supporting`, GOOD, subcorpora=03, with `supporting-dormant` annotation), White+Sondhi+Fried 2003 3ed (`supporting`, GOOD, subcorpora=03, with `supporting-dormant` annotation), Schilit+Perler 2018 4ed *Financial Shenanigans* (`supporting`, GOOD, subcorpora=03, with `supporting-dormant` annotation), Stickney+Brown+Wahlen 2013 8ed FRA-and-Valuation (`supporting`, GOOD, subcorpora=03, with `supporting-dormant` annotation).
    - Each row's `source_sha256` re-audited via `tools/audit_pdf_quality.py` against the on-disk PDFs in master's `03_Financial_Reporting_Analysis/` (already byte-identical to sibling, confirmed during plan drafting).
    - `python3 scripts/kb/check_source_matrix.py` exits 0; matrix row count 54 → 59.
  - Negative Tests:
    - Any FRA card lands before its primary source is matrix-registered.
    - Kieso row marked `primary_or_supporting: supporting` (must be `primary` to admit `primary-kieso` stance).
    - Robinson / White / Schilit / Stickney rows marked `primary_or_supporting: primary` (must remain `supporting` per the sibling's DEC-9 supporting-dormant resolution).
    - A new card cites Robinson / White / Schilit / Stickney as `Primary raw source:` (rejected by CITE-009 since matrix says supporting).

- AC-5: Per-03 FM006 stance vocabulary extended to 4 values with paired GOOD-quotable matrix row
  - Positive Tests:
    - `lint_cards.py` per-03 FM006 branch admits exactly `{primary-penman, primary-cfa, primary-cfa-notes, primary-kieso}` (4 values; was 3 per v5 DEC-2 hybrid policy).
    - `build_manifest.py` per-03 FM006 mirror admits the same 4 values.
    - `ALLOWED_SOURCE_STANCE` global set gains `primary-kieso` (1 entry).
    - `_STANCE_PDF_SINGLE` dispatch table (introduced during v14 QM refactor, extended in v15 FI) gains 1 entry: `primary-kieso → KIESO_PDF` (with empty note string per the v14 QM / v15 FI convention).
    - 1 new PDF constant defined in BOTH validators: `KIESO_PDF = "03_Financial_Reporting_Analysis/Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf"`.
    - `SUBCORPUS_03_PRIMARIES` frozenset (if it exists post-v6) extended from current N entries to N+1 (+KIESO_PDF); if no per-03 primaries frozenset exists yet (Penman is the v6-era primary), per DEC-8 the user elects either (a) create one consistent with the per-06 / per-07 / per-08 pattern (the only verticals that currently have SUBCORPUS_NN_PRIMARIES frozensets), or (b) defer the frozenset creation if per-03 admit-set + ALLOWED_SOURCE_STANCE suffice (the per-10 / per-11 pattern).
    - Per-03 `_source_role_map.md` stance-vocabulary block documents the 4-value vocabulary; each stance is paired one-to-one with a GOOD-quotable matrix row (primary-cfa ↔ CFA L1 combined PDF; primary-penman ↔ Penman 2013 5ed; primary-cfa-notes ↔ `notes/CFA_note_2.ocr.pdf` per v5 DEC-2 hybrid policy; primary-kieso ↔ Kieso+Weygandt+Warfield 2020 4ed).
  - Negative Tests:
    - Admit-set diverges across the three sites (lint, manifest, role map).
    - A 03 card declaring `primary-kieso` cites a non-Kieso PDF as `Primary raw source:` (rejected by FM006 elif chain).
    - A non-03 card declares `primary-kieso` (rejected by per-NN scope checks; primary-kieso is 03-only).
    - `SUBCORPUS_03_PRIMARIES` is not extended (would create FM006 inconsistency between admit-set and primaries-set).

- AC-6: FM006 lint↔manifest synchronization tested with paired per-03 fixtures and cross-vertical regression
  - Positive Tests:
    - `scripts/kb/tests/test_fm006_per_vertical_stance.py` gains per-03 v14-03-Kieso fixtures (paired positive admit + negative cross-vertical reject + FM006-COUPLING wrong-primary tests for the new stance). Target ≥8 new fixtures (bumped from ≥6 per Round 0.5 [P3] FIND-4 — the 4-value admit-set with paired stance↔PDF coupling benefits from ~2 fixtures per stance, so 4×2 = 8 is the natural floor).
    - `scripts/kb/tests/test_build_manifest_per_vertical.py` gains 2-4 manifest-mirror fixtures for primary-kieso (positive admit on 03 + cross-vertical rejection on a non-03 subcorpus) per the AC-6 "both validators" rule established in v15 Round 7a.
    - Cross-vertical regression: a per-06 stance (e.g., `primary-tuckman`) on a 03 card is rejected by both validators; a per-03 stance (e.g., `primary-kieso`) on a 06 card is rejected by both validators; admitting the new 03 stance leaves per-01, per-06, per-08, per-10, per-11 admit-sets unchanged.
    - `pytest scripts/kb/tests/` exits 0 (currently ~104 PASS; after v16: 104 + ≥8 new fixtures all PASS).
  - Negative Tests:
    - A stance passes `lint_cards.py` but fails `build_manifest.py`, or vice versa.
    - A per-06 or per-01 stance is silently admitted in per-03.

- AC-7: Five named FRA cards imported intact
  - Positive Tests:
    - The 5 files are present in `.claude/knowledge/03_financial_reporting_analysis/` with full YAML frontmatter (`Use when`, `Primary raw source`, `Supporting sources`, `Repo touchpoints`, `Out of scope`, `Version family`, `CFA Relevance`, `Source Stance`, `deliverable-ready: true`).
    - **3 Kieso-primary cards imported** (all stance `primary-kieso`): `fra-conversion-extinguishment-accounting`, `fra-effective-interest-amortization-bond-side`, `fra-issuer-side-compound-instrument-split`.
    - **2 Kieso-primary cards deferred** per Round 2 Codex Path A (failed AC-10 semantic spot-check against Kieso Ch.16 pp.1255-1268): `fra-compound-instrument-disclosure-requirements` (IFRS 7 disclosure-baseline claims not in Ch.16; Kieso Appendix 17B has general fair-value disclosure but not the convertible-specific footnote baseline) and `fra-ifrs9-vs-ias32-compound-evolution` (fixed-for-fixed phrase has ZERO hits in full Kieso PDF; embedded-derivative appendix at pp.1425-1426 doesn't substantiate the IFRS 9 FVTPL claims). Deferred to a future repair round that explores Robinson 2020 4ed or direct IFRS 9 standard PDF as new Supporting / Primary sources.
    - `python3 scripts/kb/lint_cards.py` exits 0 for each.
  - Negative Tests:
    - Any of the 5 cards is missing, truncated, or carries an unaccepted stance value.
    - Frontmatter `deliverable-ready` is missing or `false`.

- AC-8: Critical Rule 1 enforcement on imported FRA content
  - Positive Tests:
    - `python3 scripts/kb/lint_cards.py` runs NUM-001 and NUM-002 active on the 5 imported cards and exits 0.
    - Manual spot-check confirms no worked numerical examples — particularly important for Kieso's compound-instrument accounting cards which routinely cover specific bond issuance examples with concrete face / coupon / effective-rate values in the source. Cards must paraphrase the methodology symbolically without plugging in specific numbers.
  - Negative Tests:
    - Any card contains a worked example such as "issue $1M face at 4% coupon with 6% market rate, allocating $X to liability and $Y to equity".
    - A conversion-accounting card walks through a specific dated conversion event with concrete pre/post-conversion balance-sheet entries.

- AC-9: EPUB blacklist compliance
  - Positive Tests:
    - No `.epub` path appears in `Primary raw source:` or `Supporting sources:` frontmatter.
    - `python3 scripts/kb/lint_cards.py` runs EPUB-001, EPUB-002, EPUB-003 active and exits 0.
  - Negative Tests:
    - Any imported card cites a `.epub` path.

- AC-10: Citation integrity (syntactic + semantic spot-check; **NOT deferred — lesson from v14 QM Round 1/2 and v15 Round 9**)
  - Positive Tests:
    - Every `Primary raw source:` path exists on disk under `/home/jakeshea/CFA_reading/03_Financial_Reporting_Analysis/` with SHA256 matching the matrix row (confirmed during AC-4 audit step).
    - Page ranges fall within the source PDF's page count (`pdfinfo` verified per card).
    - Every non-heading, non-formula, non-See-Also, non-Escalate paragraph carries a `**Source:**` citation per DENS-001.
    - **Kieso TOC verification (lesson from v15 Round 9)**: before card-set lint, pdftotext-extract Kieso's TOC and verify Ch.16 (Dilutive Securities and Earnings per Share — the issuer-side CB compound-instrument anchor) and Ch.17 (Investments — Debt + Equity Investments) span the page ranges cited in the imported card frontmatter and body. (Reviewer-verified during Round 0: Ch.14 = Long-Term Liabilities; Ch.15 = Equity; Ch.16 = Dilutive Securities and EPS; Ch.17 = Investments. The plan's earlier draft incorrectly labeled Ch.16 as "Long-Term Liabilities" — that's Ch.14.) If any cited chapter does not exist or any cited page span is OUT-OF-RANGE, the citation must be tightened in this round (do not defer).
    - **For each of the 5 cards**: at least one substantive claim per section (Intuition, Definition, Mathematical Reasoning) is cross-checked against a 1-2-sentence excerpt from the cited PDF page via `pdftotext`. **Total ≥15 spot-check rows** (5 × 3). Recorded in `.humanize/rlcr/<loop>/ac10-semantic-spot-check.md` with the same format used in v14 QM / v15 FI (card path / section / claim / cited PDF / page span / pdftotext extraction method / 1-2 sentence excerpt / verdict SUPPORTED or FIXED).
  - Negative Tests:
    - A cited page is beyond the source PDF's page count.
    - A paragraph lacks a Source: citation.
    - A spot-check claim does not appear on the cited page; OR the claim appears only beyond the cited range and the citation is not tightened during this round.

- AC-11: Per-03 framework files coherent and SCOPE-symmetric
  - Positive Tests:
    - `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` enumerates the post-v16 card set: master's pre-existing 24 v6-closed cards plus 5 new = 29 rows. Stance-vocabulary section documents the 3-value v14-03-Kieso extension.
    - `_dependency_order.md` includes the 5 new cards in a valid topological order; `python3 scripts/kb/lint_cards.py --check-deps` exits 0.
    - `_chapter_overviews.md` adds a new Chapter 7 "Issuer-Side CB Compound-Instrument Accounting" enumerating the 5 new cards 1:1 (Option-D / FRA-pattern backing-card-link target); pre-existing Chapters 1-6 untouched per the AC-3 v6-state invariant.
    - `_style_guide.md` per-03 boundary-discipline rule is merged from sibling preserving master's v6 closure content.
    - `_future_03_resolution.md` (newly imported from sibling) lands without overwriting any v6 state.
    - SCOPE-001 / SCOPE-002 / SCOPE-003 diagnostics exit 0 for subcorpus 03.
  - Negative Tests:
    - A card is in the manifest but missing from `_source_role_map.md`.
    - A new card is missing from `_dependency_order.md` or the DAG is non-topological.
    - The merge silently overwrites master's v6 Chapter 1-6 prose.

- AC-12: Volume disposition (per DEC-1)
  - Positive Tests (DEC-1 path-B, default following v15 precedent = build-now):
    - `volumes/fra-volume-draft.md` gains a new Chapter 7 (~+200 lines) enumerating the 3 Kieso cards (revised from 5 per Round 2 Codex Path A; 2 deferred) with the post-Option-D backing-card-link pattern (chapter-lead anchors into `_chapter_overviews.md#chapter-7-overview`).
    - Pre-existing Chapters 1-6 of `volumes/fra-volume-draft.md` are byte-identical to master HEAD (the v6 closure invariant; AC-3 component).
    - `volumes/cfa-quick-read-fra-volume-outline.md` extended with Chapter 7 outline.
    - `python3 scripts/kb/check_volume_citations.py volumes/fra-volume-draft.md` exits 0.
    - `python3 scripts/kb/lint_cards.py --check-trans` exits 0 (TRANS-001 backing-card-transitivity validates the new Chapter 7 anchors).
    - `python3 scripts/kb/lint_cards.py --check-document volumes/fra-volume-draft.md` exits 0.
  - Positive Tests (DEC-1 path-A = defer):
    - The 5 new cards are imported under `.claude/knowledge/`; no `volumes/fra-volume-draft.md` Chapter 7 is authored in this round.
  - Negative Tests:
    - Stale partial FRA volume Chapter 7 lands without `check_volume_citations.py` validation.
    - Pre-existing Chapters 1-6 of `fra-volume-draft.md` are altered.

- AC-13: Manifest rebuild with zero unintended retractions
  - Positive Tests:
    - `python3 scripts/kb/build_manifest.py --retraction-check` exits 0 after all 5 cards land.
    - Aggregate card count = `baseline_master_count + 3 = 253 + 3 = 256` (revised from 258 per Round 2 Codex Path A: 2 cards deferred — `fra-compound-instrument-disclosure-requirements` + `fra-ifrs9-vs-ias32-compound-evolution` failed AC-10 semantic spot-check against Kieso Ch.16; Kieso doesn't anchor IFRS 7 disclosure baseline or fixed-for-fixed concept).
    - The 5 new cards appear with `deliverable_ready: true`.
    - `.claude/retracted_cards.json` is unchanged from the AC-1 baseline.
  - Negative Tests:
    - Any pre-existing master card flips to `deliverable_ready: false`.
    - The manifest gains fewer than 5 new cards (some FRA cards silently dropped).

- AC-14: Smoke floor reconciled and `fra_compound_required` predicate set added
  - Positive Tests:
    - `MIN_CARDS` updated from `248` → `256` in `scripts/kb/smoke_manifest_scaling.py` in a single commit at end of merge (skips the v12 BF Batch 0 intermediate `253`; revised from 258 per Round 2 Codex Path A scope-reduction).
    - New `fra_compound_required` predicate set added with 7-9 predicates covering the new Kieso CB-cap surface: candidates include `Kieso`, `"compound instrument"`, `"liability equity split"`, `"effective interest amortization"`, `"conversion accounting"`, `"extinguishment accounting"`, `IAS\\s+32`, `IFRS\\s+9`, `"convertible bond issuance"` — final set chosen during M2 to minimize collision with existing predicates (lesson from v15 Round 2 author-name-heavy collision concern).
    - Each `fra_compound_required` predicate produces ≥1 FTS5 hit on the v16-post-merge manifest scoped to subcorpus 03.
    - Existing predicate sets (`shared`, `equity_required`, `cross_vertical_05_required`, `fra_required`, `cross_vertical_03_required`, `qm_required`, `ethics_required`, `economics_required`, `risk_required`, `cb_required`, `fixed_income_required`) unchanged in shape.
    - `python3 scripts/kb/smoke_manifest_scaling.py` exits 0.
  - Negative Tests:
    - Floor bumped before all 5 cards land (partial-merge gate failure).
    - Floor left stale at 248 after closure.
    - A `fra_compound_required` predicate has 0 FTS5 hits in subcorpus 03.

- AC-15: Full gate stack passes at closure
  - Positive Tests:
    - All of the following exit 0:
      - `python3 scripts/kb/lint_cards.py`
      - `python3 scripts/kb/lint_cards.py --check-deps`
      - `python3 scripts/kb/lint_cards.py --check-skills`
      - `python3 scripts/kb/lint_cards.py --check-style-guide`
      - `python3 scripts/kb/lint_cards.py --check-primitives`
      - `python3 scripts/kb/lint_cards.py --check-trans`
      - `python3 scripts/kb/check_source_matrix.py`
      - `python3 scripts/kb/check_rule_registry.py`
      - `python3 scripts/kb/build_manifest.py --retraction-check`
      - `python3 scripts/kb/check_volume_citations.py volumes/fra-volume-draft.md` (DEC-1 path-B)
      - `python3 scripts/kb/check_volume_citations.py volumes/fi-volume-draft.md` (v15 preserve invariant)
      - `python3 scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md` (v14 preserve invariant)
      - `python3 scripts/kb/smoke_manifest_scaling.py`
      - `pytest scripts/kb/tests/ --ignore=scripts/kb/tests/test_build_html_summary.py`
  - Negative Tests:
    - Any single gate fails or is skipped.

- AC-16: Sibling-modified non-FRA files triaged individually (per DEC-2)
  - Positive Tests:
    - Every sibling-modified file outside `03_financial_reporting_analysis/` is enumerated with one of: `import`, `ignore`, `preserve-master-authoritative`, or `merge-by-hand`.
    - Triage explicitly covers: sibling's `01_quantitative_methods/*` (sibling lacks v14 QM — preserve-master), `06_fixed_income_and_credit/*` (sibling lacks v15 FI — preserve-master), `08_convertible_bonds/*` (sibling lacks v13a/v13b — preserve-master), `10_behavioral_finance/*` (sibling lacks v12 Batch 0 — preserve-master), `11_risk_management/*` (sibling lacks v13a Round-10 cross-vertical companion — preserve-master), `scripts/kb/*` deltas (lint_cards.py / build_manifest.py / test_fm006 / smoke_manifest_scaling.py — scoped patches not bulk-replace; sibling lacks v14 QM dispatch tables AND v15 FI dispatch extensions AND v12 BF additions), INDEX.md, STATUS.md, README.md, CLAUDE.md, `_corpus_planning/` files.
  - Negative Tests:
    - Sibling's pre-v14-QM `scripts/kb/lint_cards.py` silently overwrites master's post-v15-FI dispatch-table state.
    - Sibling's 01 QM framework edits overwrite master's v14 closure state.
    - Sibling's 10 BF framework files (sibling has no v12 work) overwrite master's v12 Batch 0 SKELETON-updated state.

- AC-17: Transient artifact exclusion broadened
  - Positive Tests:
    - Sibling-side files NOT imported into master include: sibling's `.humanize/rlcr/<sibling-loops>/` outputs, sibling's `.humanize/skill/<sibling-skill-runs>/` outputs, sibling's `.humanize/ideas/v14-03-kieso-cb-cap-*.md`, sibling-side generated HTML under `.claude/dist*/`, sibling-side `kb_manifest.sqlite` / `kb_manifest.json`.
  - Negative Tests:
    - Any of the above sibling transient artifacts lands in master.

- AC-18: Closure audit evidence ledger **appended to STATUS.md** (NOT the plan — lesson from v14 QM Round 1)
  - Positive Tests:
    - `STATUS.md` carries a new section `## v16 03 FRA Extension Merge — Closure Audit Ledger (AC-18)` containing: accepted-files table (≥13 rows), preserved-master / ignored / not-imported table (≥20 rows covering 01, 06, 08, 10, 11 + plans + scripts + INDEX), quantitative deltas (matrix 54→59, cards 253→256, MIN_CARDS 248→256, retracted_cards SHA unchanged, zero new retraction events, lint_cards.py post-v16 line count), exact gate commands with exit codes, AC-3 quadruple SHA256 diff-zero proof pointer/table covering v13a/v13b CB + v14 QM + v15 FI + v12 BF Batch 0 paths, AC-19 row-to-card coverage table.
    - The plan file is NOT modified after session start (will be session-locked by start-rlcr-loop hook).
  - Negative Tests:
    - The plan file gains an AC-18 closure ledger section (forbidden during active loop).
    - The closure ledger omits the v12 BF Batch 0 preserve invariant.

- AC-19: Stance/row orphan policy
  - Positive Tests (default expectation — partial path-B exception needed for v16 supporting-dormant):
    - `primary-kieso` is USED by accepted cards (all 5 v16 cards). No path-B "stance reserved for future" exception clause needed for the primary.
    - Every per-03 imported quotable matrix row that is **primary** has at least one citation from an accepted card:
      - Kieso ↔ 5 primary-kieso cards.
    - Each `supporting-dormant` row (Robinson, White, Schilit, Stickney) is admitted to the matrix without any accepted card citation, under the explicit `supporting-dormant` annotation per the sibling's DEC-9 future-reactivation pre-authorization. Path-B exception is documented in `_source_role_map.md`'s "Supporting Sources" section.
  - Negative Tests:
    - The Kieso primary row has zero accepted-card citations (would require card-set restoration or row removal).
    - A `supporting-dormant` row is cited as `Primary raw source:` by an accepted card (fires FM006-COUPLING + matrix-vs-stance mismatch).
    - A rejected card leaves orphan rows / stances / fixtures / framework references at closure.

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

Imports all 5 sibling v14-03-Kieso cards into `.claude/knowledge/03_financial_reporting_analysis/`, adds 5 source-matrix rows (1 primary GOOD-quotable + 4 supporting-dormant GOOD-quotable with future-reactivation annotation), extends per-03 FM006 to 4 values with new `primary-kieso` entry added to the existing `_STANCE_PDF_SINGLE` dispatch table, adds ≥6 paired test fixtures plus cross-vertical regression in `test_fm006_per_vertical_stance.py` plus ≥2-4 manifest mirrors in `test_build_manifest_per_vertical.py` per the v15 Round 7a AC-6 "both validators" precedent, grows per-03 framework files (`_source_role_map.md` ~+12 lines, `_dependency_order.md` ~+25 lines, `_chapter_overviews.md` ~+50 lines with new Chapter 7, `_style_guide.md` ~+30 lines, `_future_03_resolution.md` newly imported), authors a new Chapter 7 in `volumes/fra-volume-draft.md` (~+200 lines) with Option-D backing-card-link pattern, bumps `MIN_CARDS` 248→256, adds the `fra_compound_required` FTS5 predicate set with 7-9 predicates, updates STATUS.md/README.md/INDEX.md/per-03 SKILL.md, runs the full gate stack including pytest, captures a closure audit ledger with quadruple SHA256 diff-zero proof for v13a/v13b CB + v14 QM + v15 FI + v12 BF Batch 0, commits each milestone as a logical checkpoint with messages referencing the originating sibling v14-03-Kieso round.

### Lower Bound (Minimum Acceptable Scope)

Imports the 5 FRA cards, adds the 5 matrix rows, extends per-03 FM006 to 4 values with paired stance↔row coupling, adds ≥6 paired test fixtures + cross-vertical regression + ≥2 manifest mirrors, updates the per-03 framework files for SCOPE symmetry (including the new Chapter 7 in `_chapter_overviews.md`), bumps `MIN_CARDS` 248→256 in a single commit, passes the full gate stack at closure, and produces the closure audit ledger with quadruple SHA256 diff-zero proof for all four prior closures + v12 mid-state. Volume integration deferred per DEC-1 path-A if user prefers (Chapter 7 in `_chapter_overviews.md` lands but `volumes/fra-volume-draft.md` Chapter 7 deferred to a follow-on round). README/STATUS/INDEX updates limited to status-line changes.

Upper and lower bounds converge at the AC level (all 19 ACs must be satisfied for closure). They differ in: (i) volume integration (DEC-1), and (ii) surrounding-doc polish surface.

### Allowed Choices

- Provenance method **fixed per DEC-3**: filesystem copy from `/home/jakeshea/CFA_reading_03_addons` via `cp`/`rsync`, with commit messages referencing sibling v14-03-Kieso round. Git cherry-pick and manual re-author NOT allowed.
- Non-FRA triage policy **fixed per DEC-2**: every sibling-modified file outside `03_financial_reporting_analysis/` is individually reviewed. Default disposition `preserve-master-authoritative` (sibling forked from a pre-v13a/v14/v15/v12 state, so master is ahead on 01, 06, 08, 10, 11 domains).
- Stance-vocabulary breadth **fixed per DEC-4**: 3-value sibling-compatible admit-set (existing 2 + new 1).
- Supporting-dormant policy **per DEC-9 inherited from sibling**: 4 supporting rows admitted without accepted-card citations under the supporting-dormant annotation; path-B AC-19 exception documented in role-map.
- Can use: existing gate stack; existing v14-QM-era + v15-FI-era dispatch tables (`_STANCE_PDF_SINGLE` / `_STANCE_PDF_DUAL` in `_lint_fm006_dispatch.py`); pytest harness; standard Python stdlib; `diff -rq`, `cp`, `rsync`, `sha256sum`, `pdfinfo`, `pdftotext`.
- Cannot use: pandoc, PyYAML, networkx, graphviz, pydot, JavaScript frameworks, remote network calls, CDN-loaded assets (per CLAUDE.md). Cannot bypass any of the 14 deterministic gates. Cannot weaken Critical Rule 1 NUM-001/002 or DEC-2 EPUB blacklist regex. Cannot modify per-01 / per-02 / per-05 / per-06 / per-07 / per-08 / per-09 / per-10 / per-11 / per-17 FM006 branches (only per-03 changes are in scope). Cannot modify the v14-QM / v15-FI dispatch-table entries (only ADD `primary-kieso` entry).

## Feasibility Hints and Suggestions

### Conceptual Approach

The merge runs as a 7-milestone sequence mirroring the v14 QM and v15 FI merges, scaled down for the 5-card import + 1 new stance + 1 new chapter:

```
sibling /CFA_reading_03_addons       master /CFA_reading
        ┌──────────────┐                   ┌──────────────┐
        │ 5 new FRA    │                   │ baseline:    │
        │ cards + 5    │                   │ 253 cards,   │
        │ matrix rows  │                   │ 54 matrix    │
        │ (1 primary   │   filesystem      │ rows, per-03 │
        │  + 4 sup-    │   copy with       │ FM006 2-val  │
        │  dormant) +  │── attribution ──▶ │ + v13a/v13b  │
        │ per-03 FM006 │                   │ CB + v14 QM  │
        │ 3-val (+    │                   │ + v15 FI +   │
        │  primary-    │                   │ v12 BF mid-  │
        │  kieso) +    │                   │ state (all   │
        │ Chapter 7 in │                   │ preserved)   │
        │ _chap_over   │                   │              │
        │ + fra-vol-7 │                   │              │
        └──────────────┘                   └──────────────┘
                                                   │
                                                   ▼
                            ┌──────────────────────────────────────┐
                            │ M0  Baseline + Decisions + Inventory │
                            │       + quadruple SHA256 baselines   │
                            │       (v13a/v13b CB + v14 QM + v15   │
                            │        FI + v12 BF Batch 0)          │
                            ├──────────────────────────────────────┤
                            │ M1  Source matrix admission          │
                            │      (5 rows: 1 primary + 4          │
                            │       supporting-dormant +           │
                            │       check_source_matrix)           │
                            ├──────────────────────────────────────┤
                            │ M2  Per-03 FM006 extension           │
                            │      (lint + manifest + role_map +   │
                            │       ≥6 paired test fixtures +      │
                            │       ≥2 manifest mirrors +          │
                            │       dispatch-table extension)      │
                            ├──────────────────────────────────────┤
                            │ M3  Card import (5 cards + per-03    │
                            │      framework 3-way merge +         │
                            │      new Chapter 7 in _chap_over)    │
                            ├──────────────────────────────────────┤
                            │ M4  Manifest rebuild + MIN_CARDS     │
                            │      bump 248 → 256 + new            │
                            │      fra_compound_required predicates│
                            ├──────────────────────────────────────┤
                            │ M5  Non-FRA triage + volume disp     │
                            │      (DEC-2 review + DEC-1 volume    │
                            │       Chapter 7 in fra-volume-draft) │
                            ├──────────────────────────────────────┤
                            │ M6  Final gates + closure ledger     │
                            │      (quadruple SHA256 diff proof +  │
                            │       14-gate stack + STATUS.md      │
                            │       AC-18 ledger + README sync)    │
                            └──────────────────────────────────────┘
```

Key lessons applied from v14 QM, v15 FI, v12 Batch 0:
- AC-3 invariant now covers **four** previous closures + v12 mid-state; SHA256 baseline at M0 must include all four sets.
- AC-10 spot-check must use in-range excerpts; tightening citations (if any) happens in this round, not deferred (per v14 QM Round 2 lesson + v15 Round 9 chapter-label miscoding lesson). **Kieso TOC verification at M0/M1** before card-set lint, mirroring v15 Round 9's Shleifer 2000 TOC verification.
- AC-18 closure ledger goes to STATUS.md, not the plan (plan is session-locked).
- Code/comment style: no `AC-`, `Milestone`, `Step`, `Phase` plan-workflow markers in implementation code/comments.
- Dispatch-table extension pattern from v14 QM / v15 FI is the extension target — new entry added in lockstep across lint admit-set + manifest mirror + dispatch table + role-map vocabulary block + test fixtures (lint + manifest mirrors per v15 Round 7a).
- Supporting-dormant row pattern (sibling DEC-9) admits matrix rows without accepted-card citations under explicit annotation; this is a sanctioned AC-19 path-B exception, NOT a violation.

### Relevant References

- `/home/jakeshea/CFA_reading/scripts/kb/lint_cards.py` — 1977 lines post-v15; per-03 FM006 branch location to be confirmed in M0; `_lint_fm006_dispatch.py` (179 lines) holds the dispatch table.
- `/home/jakeshea/CFA_reading/scripts/kb/build_manifest.py` — 1632 lines post-v15; per-03 mirror to be confirmed in M0.
- `/home/jakeshea/CFA_reading/scripts/kb/smoke_manifest_scaling.py` — `MIN_CARDS=248`; predicate sets to extend with `fra_compound_required` 7-9 predicate group.
- `/home/jakeshea/CFA_reading/scripts/kb/tests/test_fm006_per_vertical_stance.py` — 103 fixtures post-v15-Round-7a-[P2]; v16 adds ≥6 fixtures (target 109+ post-v16).
- `/home/jakeshea/CFA_reading/scripts/kb/tests/test_build_manifest_per_vertical.py` — 1891 lines post-v15-Round-7; v16 adds ≥2-4 manifest mirrors.
- `/home/jakeshea/CFA_reading/_corpus_planning/05_source_matrix.md` — 54-row baseline post-v15 (M0 task-01 re-verified count via `awk '/^## Matrix$/,/^## Notes$/'`; Round 0 FIND-2's claim of 53 was a false-positive); AC-4 adds 5 rows → 59.
- `/home/jakeshea/CFA_reading_03_addons/.claude/knowledge/03_financial_reporting_analysis/` — 5 new fra-* card source files (sibling-only): fra-compound-instrument-disclosure-requirements.md, fra-conversion-extinguishment-accounting.md, fra-effective-interest-amortization-bond-side.md, fra-ifrs9-vs-ias32-compound-evolution.md, fra-issuer-side-compound-instrument-split.md.
- `/home/jakeshea/CFA_reading_03_addons/plans/cfa-quick-read-kb-plan-v14-03-kieso-cb-cap.md` — sibling's plan (the v14-03-Kieso plan; reference for AC structure + DEC-9 supporting-dormant policy + DEC-10 Chapter 7 placement).
- `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v14-merge-sibling-qm-extension.md` — first sibling-merge template; reference for non-FRA triage discipline + dispatch-table extension pattern.
- `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v15-merge-sibling-fi-extension.md` — second sibling-merge template; reference for chapter-lead Option-D pattern + Round 9 chapter-label miscoding lesson + Round 7a [P2] both-validators-fixtures discipline.
- `/home/jakeshea/CFA_reading_03_addons/_corpus_planning/05_source_matrix.md` — sibling matrix with the 5 new rows (Kieso primary + Robinson/White/Schilit/Stickney supporting-dormant); rows 222+ are the targets to copy.

## Dependencies and Sequence

### Milestones

1. M0: Baseline + Decisions + Inventory (AC-1, AC-2)
   - Capture live state: `MIN_CARDS=248`, matrix row count 54, deliverable-ready 253 (after v12 BF Batch 0), per-03 admit-set `{primary-penman, primary-cfa, primary-cfa-notes}` (3 values per v5 DEC-2), per-01/06/08/10/11 admit-sets (v9..v15 inheritance), retracted_cards SHA, `git status`/`git diff`.
   - **Quadruple SHA256 baseline capture**: (a) v13a/v13b CB paths (15 items); (b) v14 QM paths (4 qm-* + 5 per-01 framework + 2 QM volume files); (c) v15 FI paths (13 fi-* + per-06 framework + fi-volume-draft.md + fi-volume-outline + `_lint_fm006_dispatch.py`); (d) v12 BF Batch 0 paths (5 be-* + per-10 framework + `_corpus_planning/08_subcorpus_10_stance_vocabulary.md`).
   - **Kieso TOC verification**: pdftotext-extract Kieso's TOC; verify Ch.16 + Ch.17 page spans against the sibling card frontmatter (lesson from v15 Round 9 systematic-miscoded-chapters finding).
   - Resolve DEC-1 / DEC-2 / DEC-3 / DEC-4 / DEC-5 / DEC-6 before M1 begins.
   - Run `diff -rq` between master and sibling; classify differing entries into 4 buckets.

2. M1: Source matrix admission (AC-4)
   - Re-audit 5 FRA source PDFs via `tools/audit_pdf_quality.py` (PDFs already on master disk; verify SHA256 + GOOD audit).
   - Insert 5 new rows into `_corpus_planning/05_source_matrix.md` (Kieso primary + 4 supporting-dormant with explicit annotation comments per sibling's DEC-9).
   - Run `python3 scripts/kb/check_source_matrix.py` to gate.

3. M2: Per-03 FM006 extension + dispatch table extension (AC-5, AC-6)
   - Edit `scripts/kb/lint_cards.py` per-03 FM006 admit-set 3 → 4 values (adds `primary-kieso`; preserves `primary-penman`, `primary-cfa`, `primary-cfa-notes`).
   - Edit `scripts/kb/build_manifest.py` per-03 FM006 mirror.
   - Add 1 new PDF constant (KIESO_PDF) to BOTH validators.
   - Add 1 entry to `_STANCE_PDF_SINGLE` dispatch table (`_lint_fm006_dispatch.py`).
   - Extend `SUBCORPUS_03_PRIMARIES` frozenset by 1 entry (create the set if it doesn't yet exist; the per-03 v6 closure may not have it).
   - Edit per-03 `_source_role_map.md` stance-vocabulary block to document 3-value vocabulary + the 4 supporting-dormant annotation per DEC-9.
   - Author ≥6 paired test fixtures + cross-vertical regression in `test_fm006_per_vertical_stance.py` (scoped append).
   - Author ≥2-4 manifest-mirror fixtures in `test_build_manifest_per_vertical.py` per v15 Round 7a [P1] precedent.
   - Run `pytest scripts/kb/tests/test_fm006_per_vertical_stance.py scripts/kb/tests/test_build_manifest_per_vertical.py` to gate.

4. M3: Card import (AC-7, AC-8, AC-9, AC-10, AC-11)
   - Filesystem-copy 5 sibling FRA cards into `.claude/knowledge/03_financial_reporting_analysis/`.
   - **3-way merge** of per-03 framework files (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`): master has v6 closure state; sibling has v14-03-Kieso additions; output must contain both, with the new Chapter 7 in `_chapter_overviews.md` topologically appended after Chapter 6.
   - Import sibling-new `_future_03_resolution.md` (no master conflict; net-additive).
   - Update `.claude/skills/understanding-financial-reporting-analysis/SKILL.md` to enumerate 24 (master pre-merge) + 5 (new) = 29 cards.
   - Run lint suite to gate.
   - Perform **AC-10 semantic spot-check** (≥15 rows in `.humanize/rlcr/<loop>/ac10-semantic-spot-check.md`). If any claim is out-of-range or any cited chapter doesn't exist in Kieso's actual TOC, tighten citation during M3 (do not defer).

5. M4: Manifest rebuild + MIN_CARDS bump + fra_compound_required predicates (AC-13, AC-14)
   - Run `python3 scripts/kb/build_manifest.py --retraction-check`; verify 5 cards added, zero retractions, aggregate count = 258.
   - In a single commit, edit `scripts/kb/smoke_manifest_scaling.py`:
     - Bump `MIN_CARDS` 248 → 258 (skips v12-side intermediate state).
     - Add `fra_compound_required` predicate set with 7-9 predicates per AC-14.
   - Run smoke test to gate.

6. M5: Non-FRA triage + volume disposition (AC-16, AC-17, AC-12)
   - Execute individual-review triage of sibling-modified non-FRA files per DEC-2; apply imports/preserves/merges as classified in M0 inventory.
   - Verify no transient sibling artifacts leaked.
   - Execute DEC-1 volume disposition (default: path-B = build new Chapter 7 in `volumes/fra-volume-draft.md`; path-A = defer).

7. M6: Final gates + closure ledger (AC-3, AC-15, AC-18, AC-19)
   - **Quadruple post-merge SHA256 diff-zero verify** (v13a/v13b CB + v14 QM + v15 FI + v12 BF Batch 0 paths).
   - Run full 14-gate stack.
   - Produce row-to-card coverage table; verify AC-19 (Kieso primary used by 5 cards; 4 supporting-dormant rows admitted under master DEC-7 / sibling DEC-9 exception).
   - Update STATUS.md / README.md / INDEX.md with closure notes; append AC-18 closure ledger to STATUS.md (NOT to plan).

### Inter-milestone dependencies

- M0 must complete before M1 (baseline + decisions + Kieso TOC verification feed all downstream work).
- M1 must complete before M2 (matrix rows must exist before stance↔row coupling can be tested).
- M2 must complete before M3 (cards declare stances; stances must be admitted first).
- M3 must complete before M4 (manifest counts the cards).
- M4 must complete before M5 (manifest stability is prerequisite for volume citation checks).
- M5 must complete before M6.
- AC-3 quadruple SHA256 diff proof captured at M0 and verified at M6.

## Task Breakdown

Each task carries exactly one routing tag (`coding` = Claude executes; `analyze` = Codex/Opus consultation).

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task-01 | Capture live baseline (MIN_CARDS=248, matrix row count=54, deliverable-ready=253, per-03 admit-set, per-01/06/08/10/11 admit-sets + dispatch-table contents, retracted_cards SHA, git status, git diff) | AC-1 | coding | - |
| task-02 | Run `diff -rq` master vs sibling (filtered); classify differing entries into 4 buckets; append inventory ledger | AC-2 | coding | task-01 |
| task-03a | Capture SHA256 baseline for v13a/v13b CB paths (15 items) | AC-3 | coding | task-01 |
| task-03b | Capture SHA256 baseline for v14 QM paths (11 items) | AC-3 | coding | task-01 |
| task-03c | Capture SHA256 baseline for v15 FI paths (~25 items including fi-volume-draft.md + Option-D backing links + `_lint_fm006_dispatch.py`) | AC-3 | coding | task-01 |
| task-03d | Capture SHA256 baseline for v12 BF Batch 0 paths (5 be-* + per-10 framework + `_corpus_planning/08_subcorpus_10_stance_vocabulary.md` = ~12 items) | AC-3 | coding | task-01 |
| task-04 | Re-audit 5 FRA source PDFs via `tools/audit_pdf_quality.py`; verify GOOD ratings + SHA256 match | AC-4 | coding | task-02 |
| task-04a | Per DEC-10 path-A: rename 5 master-side FRA PDFs under `03_Financial_Reporting_Analysis/` to canonical filenames (`Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf`, `Robinson_Henry_Pirie_Broihahn_2020_International_FSA_4ed.pdf`, `White_Sondhi_Fried_2003_Analysis_and_Use_of_Financial_Statements_3ed.pdf`, `Schilit_Perler_2018_Financial_Shenanigans_4ed.pdf`, `Stickney_Brown_Wahlen_2013_FRA_and_Valuation_8ed.pdf`); SHA256 unchanged by rename | AC-4 | coding | task-04 |
| task-04b | Pdftotext-extract Kieso TOC; verify Ch.16 + Ch.17 page spans against sibling card frontmatter (v15 Round 9 lesson: prevent systematic chapter-label miscoding) | AC-10 | coding | task-04 |
| task-05 | Insert 5 new rows into `_corpus_planning/05_source_matrix.md` (Kieso primary + 4 supporting-dormant with explicit annotation comments) | AC-4 | coding | task-04 |
| task-06 | Run `check_source_matrix.py`; iterate until exit 0 | AC-4 | coding | task-05 |
| task-07-prep | Pre-refactor pytest baseline: run full pytest at HEAD `023c312`; record fixture pass count (expected ~103 across `test_fm006_per_vertical_stance.py` + `test_build_manifest_per_vertical.py`); this is the zero-regression baseline for the DEC-5 path-(a) refactor | AC-3, AC-6 | coding | task-06 |
| task-07-refactor | DEC-5 path-(a) dispatch refactor: GENERALISE the per-NN admit-set check by hoisting it into `_lint_fm006_dispatch.py`. Replace per-NN inline admit-set checks in `lint_cards.py` (per-01 / 02 / 03 / 05 / 06 / 07 / 08 / 10 / 11 / 17 branches at lines ~880-1200) with calls to a new `try_admit_per_subcorpus(card_sub, stance) -> Optional[Diagnostic]` helper that looks up the admit-set via a `_PER_NN_ADMIT_SETS` dict literal in the helper. Same refactor mirrored in `build_manifest.py`. Preserves SEMANTIC behavior (admit-set values + coupling rules unchanged); changes SYNTACTIC form (call sites switch from inline literal to helper invocation). Post-refactor: full pytest re-run; expected fixture pass count equals task-07-prep baseline (zero regression). Lands as its own M2 sub-commit before per-03 v16 changes | AC-3, AC-5 | coding | task-07-prep |
| task-07a | Edit lint_cards.py: per-03 FM006 admit-set 3→4 (adds primary-kieso; preserves primary-penman + primary-cfa + primary-cfa-notes) — via the new refactored `_PER_NN_ADMIT_SETS["03"]` dict literal in `_lint_fm006_dispatch.py`; ALLOWED_SOURCE_STANCE +1 (primary-kieso); 1 PDF constant (KIESO_PDF); SUBCORPUS_03_PRIMARIES create with 4 entries (CFA_COMBINED + PENMAN_PDF + CFA_NOTES_PDF + KIESO_PDF) per DEC-8 path A | AC-5 | coding | task-07-refactor |
| task-07b | Edit `_lint_fm006_dispatch.py`: 1 entry added to `_STANCE_PDF_SINGLE` for primary-kieso (KIESO_PDF coupling); per-03 entry added to `_PER_NN_ADMIT_SETS` from the task-07-refactor restructure | AC-5 | coding | task-07a |
| task-08 | Edit build_manifest.py: per-03 FM006 mirror admit-set 3→4 (adds primary-kieso); KIESO_PDF constant; SUBCORPUS_03_PRIMARIES mirror (DEC-8 path A). Per Round 1.5 [P2] FIND-1: build_manifest.py does NOT have an ALLOWED_SOURCE_STANCE global set (that lives only in lint_cards.py); manifest patches are scoped to the per-03 elif branch + PDF constant + SUBCORPUS_03_PRIMARIES mirror only | AC-5 | coding | task-07b |
| task-09 | Edit `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md`: extend stance-vocabulary block to 4 values (adds `primary-kieso` paired with Kieso 4ed IFRS); HARMONIZE pre-existing prose drift per Round 1.5 [P2] FIND-2 — lines 27 + 62 currently mix "two-value" / "three-value" wording (the v5 closure left this inconsistent); rewrite uniformly to "four-value vocabulary post-v16". Add 4 plain-supporting source declarations (Robinson / White / Schilit / Stickney) per DEC-7 path A (NO "supporting-dormant" annotation; just standard supporting-sources entries) | AC-5 | coding | task-08 |
| task-10 | Append ≥8 paired per-03 test fixtures + cross-vertical regression to `test_fm006_per_vertical_stance.py` (scoped, no bulk-replace; floor bumped from ≥6 to ≥8 per Round 0.5 [P3] FIND-4 — 4-value admit-set needs ~2 fixtures per stance) | AC-6 | coding | task-09 |
| task-10b | Append ≥2-4 manifest-mirror fixtures for primary-kieso to `test_build_manifest_per_vertical.py` (per v15 Round 7a AC-6 both-validators precedent) | AC-6 | coding | task-10 |
| task-11 | Run pytest on test_fm006 + test_build_manifest_per_vertical; iterate until exit 0 | AC-6 | coding | task-10b |
| task-11b | Verify lint_cards.py + build_manifest.py line counts under 2000 (no DEC-5-style refactor expected; per-03 extension is small) | AC-5 | coding | task-11 |
| task-12 | Filesystem-copy 5 sibling FRA cards into `.claude/knowledge/03_financial_reporting_analysis/` | AC-7 | coding | task-11b |
| task-13 | 3-way merge of per-03 framework files (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`); preserve master v6 closure + sibling v14-03-Kieso additions including new Chapter 7 | AC-11 | coding | task-12 |
| task-13b | Import sibling-new `_future_03_resolution.md` (net-additive, no master conflict) | AC-11 | coding | task-13 |
| task-14 | Update `.claude/skills/understanding-financial-reporting-analysis/SKILL.md` to 29 cards | AC-11 | coding | task-13b |
| task-15 | Run lint suite (`--check-deps`, `--check-skills`, `--check-style-guide`, `--check-primitives`, `--check-trans`); iterate until exit 0 | AC-7, AC-8, AC-9, AC-11 | coding | task-14 |
| task-16 | AC-10 semantic spot-check: ≥15 rows (5 cards × 3 sections); record in `.humanize/rlcr/<loop>/ac10-semantic-spot-check.md`; tighten any out-of-range citations during this task | AC-10 | coding | task-15 |
| task-codex-mid | Mid-merge Opus sub-agent calibration reviewing M3 outcomes before manifest rebuild (Codex usage budget conservative; use Opus per established v15 / v12 pattern) | AC-7, AC-10 | analyze | task-16 |
| task-17 | Run `build_manifest.py --retraction-check`; verify 5 cards added, zero retractions, aggregate=258 | AC-13 | coding | task-codex-mid |
| task-18 | Edit `smoke_manifest_scaling.py`: bump `MIN_CARDS` 248→256 + add `fra_compound_required` predicate set (7-9 predicates) | AC-14 | coding | task-17 |
| task-19 | Run `smoke_manifest_scaling.py`; verify all `fra_compound_required` predicates produce ≥1 hit in subcorpus 03 | AC-14 | coding | task-18 |
| task-20 | DEC-1 volume disposition (default path-B = author Chapter 7 in `volumes/fra-volume-draft.md` + outline; path-A = defer) | AC-12 | coding | task-19 |
| task-21 | Execute individual-review triage of sibling-modified non-FRA files per M0 inventory; apply imports / preserves / merges per DEC-2 | AC-16 | coding | task-20 |
| task-22 | Verify no sibling transient artifacts leaked (AC-17 exclusion list) | AC-17 | coding | task-21 |
| task-23a | Compute post-merge SHA256 of v13a/v13b CB paths from task-03a baseline; diff-zero proof | AC-3 | coding | task-22 |
| task-23b | Compute post-merge SHA256 of v14 QM paths from task-03b baseline; diff-zero proof | AC-3 | coding | task-22 |
| task-23c | Compute post-merge SHA256 of v15 FI paths from task-03c baseline; diff-zero proof | AC-3 | coding | task-22 |
| task-23d | Compute post-merge SHA256 of v12 BF Batch 0 paths from task-03d baseline; diff-zero proof | AC-3 | coding | task-22 |
| task-24 | Run full 14-gate closure stack; iterate until all exit 0 | AC-15 | coding | task-23d |
| task-25 | Produce row-to-card coverage table; verify AC-19 (Kieso primary used by 5 cards; 4 supporting-dormant admitted under master DEC-7 / sibling DEC-9 exception) | AC-19 | coding | task-24 |
| task-26 | Update STATUS.md / README.md / INDEX.md / CLAUDE.md with v16 closure notes (253→258 aggregate; 03 vertical promoted to 29 cards with new Chapter 7) | AC-18 | coding | task-25 |
| task-27 | Append `## v16 03 FRA Extension Merge — Closure Audit Ledger (AC-18)` to **STATUS.md** (NOT to plan); include accepted/preserved/rejected tables, deltas, gate commands, quadruple SHA256 diff proof, row-to-card coverage table | AC-18 | coding | task-26 |
| task-codex-final | Final cross-vertical Opus sub-agent sign-off reviewing closure ledger + quadruple SHA256 preservation proof (Codex budget conservative; use Opus per established pattern) | AC-3, AC-18 | analyze | task-27 |

## Claude-Codex Deliberation

### Initial Agreements (pre-RLCR; to be re-tested in convergence rounds)

- 19 ACs cover sibling's v14-03-Kieso ACs plus additions for quadruple-prior-closure preservation (v13a/v13b CB AND v14 QM AND v15 FI AND v12 BF Batch 0), and explicit AC-18 STATUS.md routing.
- M0–M6 ordering reflects the source-matrix-first principle proven during v14 QM + v15 FI.
- Dispatch-table extension (v14 QM / v15 FI precedent) is the cleanest mechanism for the 1 new stance.
- All 5 source PDFs are already on master disk (no transfer needed; matrix-row registration only).
- Both-validators-fixture discipline from v15 Round 7a applies: manifest mirror fixtures required, not optional.
- Kieso TOC verification at M0 is mandatory (v15 Round 9 lesson).

### Open Questions for First Convergence Round

- Is the 15-row AC-10 spot-check ledger right-sized for a 5-card import, or should it be reduced to 10 (5 cards × 2 sections)?
- Should the `fra_compound_required` predicate set use technical vocabulary (e.g., `"compound instrument"`, `"liability equity split"`) or author-name-based predicates (`Kieso`, `IAS 32`, `IFRS 9`)? V15 Round 2 flagged author-name predicates as collision-risk; technical vocabulary preferred.
- Does the new Chapter 7 in `volumes/fra-volume-draft.md` require an Option-D chapter-lead backing-card-link (per v15 Round 5 [P1] FI volume pattern)? Default: yes; mirror the FRA Chapter 1-6 pattern that already exists per the v6 closure.
- Should `supporting-dormant` rows fire any new linter diagnostic, or are they handled by the existing matrix `quotable: yes` / no-citation flow?

### Convergence Status

- **Initial draft**. Codex / Opus sub-agent review pending.

## Pending User Decisions

All 9 decisions RESOLVED at Round 0 (user direct + Codex recommendation on DEC-7). DEC-11 added at Round 2 (mid-loop) per Codex Round 2 pre-M3 review verdict DISAGREE on [P0]: 2 of 5 sibling cards fail AC-10 semantic spot-check against Kieso Ch.16 pp.1255-1268. Recorded here for traceability.

- DEC-11: 2-card defer decision. **RESOLVED — Path A (defer both unsupported cards)** per Codex Round 2 follow-up consultation (2026-05-20). Defer `fra-compound-instrument-disclosure-requirements` (Kieso Ch.16 has only EPS disclosure; Appendix 17B has general fair-value disclosure but not IFRS 7 convertible-specific footnote baseline) and `fra-ifrs9-vs-ias32-compound-evolution` (fixed-for-fixed phrase has ZERO hits in full Kieso PDF). Robinson 2020 4ed CFA-Institute FSA exploration deferred to a future repair round per Codex's "tight PDF check and fully recertify every affected paraphrase" discipline standard — out of scope for v16 M3.
  - AC-7 floor: 5 → 3 imported cards.
  - AC-14 MIN_CARDS bump target: 258 → 256.
  - AC-19 row-to-card coverage: primary-kieso cited by 3 cards (not 5).
  - Matrix rows stay at 59 (Kieso primary + 4 supporting still admitted in M1; the 2 deferred cards' future-round citations would use these without re-touching the matrix).

- DEC-1: Volume disposition. **RESOLVED — Path B (build Chapter 7 now)**. Author Chapter 7 in `volumes/fra-volume-draft.md` + outline covering 3 Kieso cards (revised from 5 per Round 2 Codex Path A; 2 deferred) with Option-D backing-card-link pattern during M5.

- DEC-2: Sibling-modified non-FRA file triage. **RESOLVED — Path A (individual review)** per v14 QM / v15 FI precedent. Default disposition `preserve-master-authoritative` because sibling forked pre-v13a + pre-v14 + pre-v15 + pre-v12.

- DEC-3: Provenance preservation method. **RESOLVED — Path A (filesystem copy + attribution)** per v14 QM / v15 FI precedent.

- DEC-4: Stance-vocabulary breadth. **RESOLVED — Path A (3-value sibling-compatible)**. Per-03 admits `{primary-cfa, primary-penman, primary-kieso}`.

- DEC-5: `lint_cards.py` modularity. **RESOLVED — Path A (refactor `_lint_fm006_dispatch.py`)** per user override at Round 0, **clarified at Round 1.5 (2026-05-20) to interpretation (a) "Generalise admit-set check"** per user direct confirmation. Restructure the dispatch helper to GENERALISE the per-NN admit-set check itself (currently inline in lint_cards.py + build_manifest.py per-NN branches): hoist the per-NN admit-set lookup into the dispatch helper so future per-NN extensions only require editing the dispatch helper. This is the most aggressive refactor option; Round 1.5 reviewer flagged it as risky because it touches per-NN branches across all 10 verticals + breaks the previous AC-3 v15 SYNTACTIC diff-zero on lint_cards.py + build_manifest.py + _lint_fm006_dispatch.py. AC-3 has been relaxed to a SEMANTIC invariant (admit-set values + coupling rules preserved; literal text + helper structure permitted to refactor) at Round 1.5 to accommodate this. Risk mitigation: pre-refactor pytest baseline (all ~103 existing fixtures pass at HEAD `023c312`) + post-refactor zero-regression gate (all fixtures still pass; admit-set values byte-identical via inspection). The refactor lands as its own M2 sub-commit before per-03 changes are added.

- DEC-6: Mid-merge + final reviewer model. **RESOLVED — Hybrid: Opus routine + Codex final sign-off** per user override. Use Opus general-purpose sub-agents for Round 1, Round 2, etc. mid-round reviews; reserve `humanize:ask-codex` for the final cross-vertical sign-off only (task-codex-final). Conservative Codex budget use.

- DEC-7: Supporting-dormant orphan policy. **RESOLVED — Path A (admit as ordinary supporting rows; drop "supporting-dormant" annotation)** per Codex recommendation (consulted at Round 0). Robinson / White / Schilit / Stickney admitted to matrix as `primary_or_supporting: supporting`, `quotable: yes`, no annotation. AC-19 at v16 closure accepts the 4 supporting-orphan rows because AC-19's hard coverage rule applies only to imported primary rows, not supporting. Rationale (Codex, paraphrased): v15's 13 cards spanned 9 chapters across broader FI territory so supporting citations to Veronesi / Fabozzi / Duffie+Singleton fit naturally; v16's 5 cards are narrowly anchored on Kieso Ch.16 issuer-side compound-instrument accounting, so forcing Robinson / White / Schilit / Stickney into Supporting citations would risk thin or fabricated citations that weaken the "every fact cited" discipline. The simpler truth — they are quotable supporting sources, just not materially cited by v16 — is preferred over inventing a "supporting-dormant" source-state concept.

- DEC-8: `SUBCORPUS_03_PRIMARIES` frozenset creation. **RESOLVED — Path A (create the frozenset)**. Adds `SUBCORPUS_03_PRIMARIES = frozenset({CFA_COMBINED_PDF, PENMAN_PDF, KIESO_PDF})` to `lint_cards.py` + `build_manifest.py` matching the per-06/07/08 pattern. Lands during M2 alongside the per-03 admit-set extension. ~3 extra lines.

- DEC-10: PDF-filename canonicalisation policy. **RESOLVED — Path A (rename master PDFs to canonical scheme)**. Master-side PDFs in `03_Financial_Reporting_Analysis/` are renamed during M1 task-04a to canonical filenames (`Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf`, `Robinson_Henry_Pirie_Broihahn_2020_International_FSA_4ed.pdf`, `White_Sondhi_Fried_2003_Analysis_and_Use_of_Financial_Statements_3ed.pdf`, `Schilit_Perler_2018_Financial_Shenanigans_4ed.pdf`, `Stickney_Brown_Wahlen_2013_FRA_and_Valuation_8ed.pdf`) before matrix-row insertion. SHA256 of file contents unchanged by rename; matches the established convention used across all closed verticals (01/02/05/06/07/08/09/11/17). DEC-10 numbering (skipping DEC-9) avoids collision with sibling-plan DEC-9 which the master inherits via master-DEC-7.

## Execution Context

This plan is being executed via the established RLCR-like pattern using **Opus general-purpose sub-agents** (via the Agent tool) in place of Codex (per DEC-6). The plan file is session-locked during active loop iteration; closure ledger lands in STATUS.md per the v14 QM lesson (consistent location across all four prior plans + v12 BF mid-state).

## Implementation Notes

### Code Style Requirements

- Implementation code and comments must NOT contain plan-specific terminology such as `AC-`, `Milestone`, `Step`, `Phase`, or similar workflow markers (lesson from v14 QM Round 1 + v15 Round 2 explicit terminology cleanup).
- Use descriptive, domain-appropriate naming in code: e.g., `STANCE_ADMIT_SET_03`, `PER_03_FM006_BRANCH`, `KIESO_PDF`, `FRA_COMPOUND_REQUIRED_PREDICATES`. Avoid plan-workflow identifiers.
- Commit messages MAY reference the sibling's originating v14-03-Kieso round (DEC-3 attribution requirement) but master commit messages should focus on the change itself, not the plan's internal phase labels.
- Test fixture names should describe the scenario tested (e.g., `test_per_03_admits_primary_kieso_when_paired_with_kieso_row`), not the plan AC they cover.
- **Citation-inheritance discipline (lesson from v14 QM Round 3 + v15 Round 9)**: when any card's `Primary raw source:` page span is changed, **also** update: (a) the role-map row, (b) the `_chapter_overviews.md` overview-paragraph `**Source:**` marker that propagates into the volume, (c) any volume-draft paragraph that inherits the same citation. A single grep `pp.<OLD-N-M>` outside `.humanize/` should return zero hits after the fix.
- **Kieso TOC verification (lesson from v15 Round 9)**: before any card-set lint, pdftotext-extract Kieso's actual TOC and verify that every chapter label cited in sibling card frontmatter / body / role-map / chapter-overviews exists in the book. Reviewer-verified TOC: Kieso 4ed Ch.14 = Long-Term Liabilities; **Ch.15 = Equity**; **Ch.16 = Dilutive Securities and Earnings per Share** (this is the issuer-side CB compound-instrument anchor that sibling cards cite); **Ch.17 = Investments (Debt + Equity Investments)**. Systematic chapter-label miscoding (the v15 Round 9 [P1]) must be caught at M0/M1, not after card-set landing.

### Lessons Learned From v14 QM + v15 FI + v12 BF Batch 0 (applied in v16 design)

1. **AC-3 invariant scope**: extends to cover ALL prior closures + in-progress mid-states (v16 must preserve v13a/v13b CB AND v14 QM AND v15 FI AND v12 BF Batch 0).
2. **Plan file session-locked during RLCR loop**: AC-18 closure ledger pre-routed to STATUS.md.
3. **Citation-inheritance**: AC-10 spot-check must include in-range excerpts; tightening citations is in-scope for this round.
4. **Source-PDF TOC verification at M0**: prevent v15-Round-9-style systematic chapter-label miscoding by pdftotext-extracting Kieso's TOC and verifying all sibling card citations BEFORE M3 card lint.
5. **README/STATUS per-vertical counts**: must reconcile to manifest output (lesson from v14 QM Round 3 P3 fix + v15 Round 7c [P1] INDEX/README/SKILL stale-count drift).
6. **No plan terminology in code**: AC-* / Milestone / Phase references stripped from validator additions.
7. **Validator under 2000 lines**: DEC-5 check at M2 (expected: no refactor needed; ~10-line extension).
8. **Dispatch-table extension pattern**: new per-NN stance added to `_STANCE_PDF_SINGLE` via 1 dict entry (NOT 7-line elif branch).
9. **Both-validators-fixtures discipline (v15 Round 7a [P1])**: every new stance gets both `test_fm006_per_vertical_stance.py` fixtures AND `test_build_manifest_per_vertical.py` manifest mirrors. Lint-only is rejected.
10. **Supporting-dormant matrix-row pattern (sibling DEC-9)**: admit matrix rows without accepted-card citations under explicit annotation; this is a sanctioned AC-19 path-B exception. Document the exception in `_source_role_map.md` + STATUS.md AC-19 coverage table.
11. **3-way framework merge with new chapter**: per-03 framework files require careful merge because master has v6 closure (Chapters 1-6 in `_chapter_overviews.md`) that sibling lacks the post-Round-29 hygiene state of, AND sibling has Chapter 7 additions. Output: master Chapters 1-6 byte-identical + sibling Chapter 7 appended.
12. **Asymmetric wiring fix**: if v16 imports cards that cross-link to 06 / 08 cards, also add back-links in those 06 / 08 cards (queued items hygiene pattern from v14 QM post-merge commit + v15 Round 5 [P1] backing-card terminator fix).
13. **DEC-2 default preserve-master**: sibling forked from a state that lacks master's v13a/v13b AND v14 QM AND v15 FI AND v12 BF Batch 0 work; preserve-master is the strong default across 01 / 06 / 08 / 10 / 11.
