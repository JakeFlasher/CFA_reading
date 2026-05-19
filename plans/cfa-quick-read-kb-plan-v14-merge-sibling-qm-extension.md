# v14 QM Extension Merge: Sibling-Authored Cards Into Master

## Goal Description

Bring master `/home/jakeshea/CFA_reading` to functional equivalence with sibling `/home/jakeshea/CFA_reading_01_addons` v14 QM extension by importing the 4 new quantitative-methods cards, 7 source-matrix rows, per-01 FM006 7-value stance vocabulary, ~15 paired test fixtures, per-01 framework-file growth (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, SKILL.md), and the 524-line `volumes/qm-volume-draft.md` with Option-D backing-card-link pattern. Closure includes a single-commit MIN_CARDS bump (231 → 235), updated INDEX/STATUS/README, and full gate-stack validation including `check_volume_citations.py`.

The merge is **one-way**: sibling content flows into master. Master's v13a/v13b Chinese-CB closure (10 cb-china-* cards under `08_convertible_bonds/`, the cross-vertical companions `fi-chinese-cb-recovery.md` under `06_fixed_income_and_credit/` and `rm-chinese-cb-default-cohort-attribution.md` under `11_risk_management/`, 8 Chinese-CB PDFs under `20_Chinese_Convertible_Bonds_Research/`, the per-08 13-value FM006 admit-set in both validators, and the cb-required FTS5 predicate set in `smoke_manifest_scaling.py`) is preserved as authoritative with a hard SHA256-checksum diff-zero invariant.

Provenance is preserved via filesystem copy from the sibling tree with commit messages referencing the originating sibling v14 Round N and Codex verdict (per DEC-3). Sibling-modified files outside `01_quantitative_methods/` are triaged individually (per DEC-2). The plan admits 7 stance values in per-01 FM006 (per DEC-4 sibling-compatibility) under explicit least-privilege coupling: each admitted stance maps to a GOOD-quotable matrix row.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: Live baseline capture and dirty-worktree protection complete before any edit
  - Positive Tests:
    - Plan ledger records current `MIN_CARDS` literal from `scripts/kb/smoke_manifest_scaling.py`, current data-row count of `_corpus_planning/05_source_matrix.md`, current deliverable-ready card count from `python scripts/kb/build_manifest.py --retraction-check`, current per-01 FM006 admit-set from `lint_cards.py` and `build_manifest.py`, and the SHA256 fingerprint of `.claude/retracted_cards.json` (or its absence).
    - `git status --short` and `git diff --stat` outputs captured into the plan ledger before subsequent work begins.
    - If uncommitted user changes touch any file in the merge target set, the work is paused and the user is asked to stash or commit before subsequent work begins.
  - Negative Tests:
    - The plan references stale `MIN_CARDS = 214` (CLAUDE.md status line) instead of the actual `231` from disk.
    - Subsequent work proceeds while uncommitted user changes overlap with target files.
    - Baseline state is captured after edits, not before.

- AC-2: Pre-merge 4-bucket inventory of every sibling-master differing file
  - Positive Tests:
    - `diff -rq /home/jakeshea/CFA_reading /home/jakeshea/CFA_reading_01_addons` output is captured and every differing file is classified into one of `{import, ignore, manually-review, preserve-master-authoritative}` with rationale.
    - Inventory includes additions, deletions, and modifications across `.claude/knowledge/`, `_corpus_planning/`, `scripts/kb/`, `volumes/`, `.claude/skills/`, source-PDF directories, and root-level docs (STATUS.md, README.md, INDEX.md).
    - The inventory ledger is appended to the plan before subsequent work begins.
  - Negative Tests:
    - Any sibling-modified file is left unclassified before bulk-copy.
    - Inventory limits itself to the 4 named QM cards without enumerating overlapping framework files, scripts, and metadata.

- AC-3: Master v13a/v13b Chinese-CB closure preserved as hard invariant
  - Positive Tests:
    - Pre-merge SHA256 captured for: every `cb-china-*.md` card under `.claude/knowledge/08_convertible_bonds/`, `fi-chinese-cb-recovery.md` under `06_fixed_income_and_credit/`, `rm-chinese-cb-default-cohort-attribution.md` under `11_risk_management/`, every Chinese-CB PDF under `20_Chinese_Convertible_Bonds_Research/`, and every v13a/v13b plan file under `plans/`.
    - Post-merge SHA256 of the same paths is byte-identical to the pre-merge baseline.
    - The per-08 FM006 admit-set literal text in `lint_cards.py` and `build_manifest.py` is unchanged outside the per-01 stance branch (path-scoped diff).
    - The `cb_required` FTS5 predicate set in `smoke_manifest_scaling.py` is unchanged.
  - Negative Tests:
    - Any master-side Chinese-CB card, companion, PDF, plan file, per-08 stance entry, or cb-required predicate is deleted, modified, or downgraded.
    - The per-08 admit-set shrinks below 13 values.

- AC-4: Source matrix admission before card import; SCAN-pending row guarded
  - Positive Tests:
    - 7 new rows added to `_corpus_planning/05_source_matrix.md`: ESL, Tsay TSA 3e, Tsay Multivariate, Wooldridge Intro 8e, Greene 8e Global Edition, ISLP — each marked `audit_rating: GOOD`, `quotable: yes`, `primary_or_supporting: primary` (Greene / Tsay-TSA / ESL / ISLP) or `supporting-only` (Tsay-Multivariate), `subcorpora: 01`, with re-audited SHA256 matching disk.
    - The 7th row Wooldridge Cross/Panel 2e is added with `audit_rating: SCAN`, `quotable: no`, `primary_or_supporting: supporting-only`, and a REPLACE-PENDING comment.
    - `python scripts/kb/check_source_matrix.py` exits 0 after row admission.
  - Negative Tests:
    - Any QM card lands before its primary source is matrix-registered.
    - Wooldridge Cross/Panel 2e is marked `quotable: yes` or `primary_or_supporting: primary`.
    - Re-audit produces a SHA256 different from the on-disk PDF (corruption signal).

- AC-5: Per-01 FM006 stance vocabulary extended to 7 values with least-privilege coupling
  - Positive Tests:
    - `lint_cards.py` per-01 FM006 branch admits exactly `{primary-cfa, primary-cfa-notes, primary-esl, primary-tsay, primary-wooldridge, primary-greene, primary-isl}`.
    - `build_manifest.py` per-01 FM006 mirror admits exactly the same set.
    - `.claude/knowledge/01_quantitative_methods/_source_role_map.md` documents the 7-value vocabulary in its stance-vocabulary block.
    - Least-privilege coupling: each admitted stance has exactly one GOOD-quotable matrix row pair — primary-esl ↔ ESLII; primary-tsay ↔ Tsay TSA 3e; primary-wooldridge ↔ Wooldridge Intro 8e (NOT Wooldridge Cross/Panel 2e); primary-greene ↔ Greene 8e Global Edition; primary-isl ↔ ISLP Python 2023.
  - Negative Tests:
    - The admit-sets diverge across the three sites (lint, manifest, role map).
    - A card declaring `Source Stance: primary-wooldridge` cites Wooldridge Cross/Panel 2e as `Primary raw source:`.
    - An admitted stance lacks a paired GOOD-quotable matrix row.

- AC-6: FM006 lint↔manifest synchronization tested with paired per-01 fixtures and cross-vertical regression
  - Positive Tests:
    - `scripts/kb/tests/test_fm006_per_vertical_stance.py` contains ≥15 per-01 fixtures, with paired positive (admit) and negative (reject) cases for each of the 5 new stances, mirroring the sibling's v14 fixture set.
    - Cross-vertical negative fixtures: a per-08 stance (e.g., primary-csrc, primary-sse-szse, primary-hkex) on a 01 card is rejected by both validators; a per-01 stance (e.g., primary-esl) on a 08 card is rejected by both validators; admitting per-01 stances leaves the per-08 admit-set unchanged (regression check).
    - `pytest scripts/kb/tests/` exits 0.
  - Negative Tests:
    - A stance passes `lint_cards.py` but fails `build_manifest.py`, or vice versa.
    - A per-08 stance is silently admitted in per-01.

- AC-7: Four named QM cards imported intact
  - Positive Tests:
    - The files `qm-cb-arb-factor-construction.md`, `qm-signal-validation-oos-discipline.md`, `qm-volatility-model-garch-multivariate.md`, and `qm-panel-cb-factor-inference.md` are present in `.claude/knowledge/01_quantitative_methods/` with full YAML frontmatter (`Use when`, `Primary raw source`, `Supporting sources`, `Repo touchpoints`, `Out of scope`, `Version family`, `CFA Relevance`, `Source Stance`, `Node type`, `deliverable-ready: true`).
    - The 5-section body structure (Intuition / Definition / Mathematical Reasoning / See Also / Escalate to Raw When) is intact on every card.
    - `python scripts/kb/lint_cards.py` exits 0 for each.
  - Negative Tests:
    - Any of the four cards is missing, truncated, or carries an unaccepted stance value.
    - Frontmatter `deliverable-ready` is missing or `false`.

- AC-8: Critical Rule 1 enforcement on imported QM content
  - Positive Tests:
    - `python scripts/kb/lint_cards.py` runs NUM-001 and NUM-002 active on the 4 imported cards and exits 0.
    - Manual spot-check confirms no worked numerical examples (no plug-and-chug arithmetic, no fitted coefficient values, no specific σ_t² figures, no K-fold error numbers from real datasets).
  - Negative Tests:
    - Any card contains a worked example such as `σ_t² = 0.05 + 0.1·ε_{t-1}² + 0.85·σ_{t-1}²` with explicit numeric coefficients computed from data.
    - A GARCH or panel-inference card walks through an iteration trace with specific numeric values.

- AC-9: EPUB blacklist compliance
  - Positive Tests:
    - No `.epub` path appears in `Primary raw source:` or `Supporting sources:` frontmatter of any imported card.
    - No inline `*.epub` citation appears in any imported card body.
    - `python scripts/kb/lint_cards.py` runs EPUB-001, EPUB-002, EPUB-003 active and exits 0.
  - Negative Tests:
    - Any imported card cites Maitland 2022 EPUB or 攻守 EPUB or any other `.epub` path.

- AC-10: Citation integrity (syntactic + semantic)
  - Positive Tests:
    - Every `Primary raw source:` path exists on disk under `/home/jakeshea/CFA_reading/01_Quantitative_Methods/` with SHA256 matching the matrix row.
    - Page ranges fall within the source PDF's page count (`pdfinfo` verified).
    - Every non-heading, non-formula, non-See-Also, non-Escalate paragraph in each imported card carries a `**Source:**` citation per DENS-001.
    - At least one substantive claim per card section (Intuition, Definition, Mathematical Reasoning) is cross-checked against a 1–2-sentence excerpt from the cited PDF page via `pdftotext`; spot-check log appended to closure notes.
  - Negative Tests:
    - A cited page is beyond the source PDF's page count.
    - A paragraph lacks a Source: citation.
    - A spot-check claim does not appear (in paraphrase or quotation) on the cited page.

- AC-11: Per-01 framework files coherent and SCOPE-symmetric
  - Positive Tests:
    - `.claude/knowledge/01_quantitative_methods/_source_role_map.md` enumerates 17 cards (13 base + 4 v14) with one row per card matching `.claude/knowledge/01_quantitative_methods/*.md`.
    - `_dependency_order.md` includes the 4 new cards in a valid topological order; `python scripts/kb/lint_cards.py --check-deps` exits 0.
    - `_chapter_overviews.md` includes per-chapter mention of each new card.
    - `.claude/skills/understanding-quantitative-methods/SKILL.md` enumerates all 17 cards.
    - SCOPE-001 / SCOPE-002 / SCOPE-003 diagnostics exit 0 for subcorpus 01.
  - Negative Tests:
    - A card is in the manifest but missing from `_source_role_map.md`.
    - A new card is missing from `_dependency_order.md` or the DAG is non-topological.
    - SKILL.md enumerates a removed card or omits a present one.

- AC-12: Volume draft imported and validated (per DEC-1 = KB + volume)
  - Positive Tests:
    - `volumes/qm-volume-draft.md` is present, byte-identical to (or semantically equivalent to) the sibling's 524-line draft with Option-D backing-card-link pattern at the end of each section.
    - `python scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md` exits 0.
    - `python scripts/kb/lint_cards.py --check-document volumes/qm-volume-draft.md` exits 0.
    - Each `[Backing card](...)` link resolves to a real per-section anchor under `.claude/knowledge/01_quantitative_methods/`.
  - Negative Tests:
    - A `[Backing card]` link resolves to a non-existent card or anchor.
    - The volume draft contains worked numerical examples (Critical Rule 1 violation).
    - The volume draft is missing or empty.

- AC-13: Manifest rebuild with zero unintended retractions
  - Positive Tests:
    - `python scripts/kb/build_manifest.py --retraction-check` exits 0 after all 4 cards land.
    - Aggregate card count = `baseline_master_count + 4` (no off-by-one).
    - The 4 new cards appear with `deliverable_ready: true` in the manifest.
    - `.claude/retracted_cards.json` is unchanged from the AC-1 baseline (no new retraction events).
  - Negative Tests:
    - Any pre-existing master card flips to `deliverable_ready: false`.
    - The manifest gains fewer than 4 new cards (some QM cards silently dropped).
    - New retraction events appear in `.claude/retracted_cards.json`.

- AC-14: Smoke floor reconciled in single end-of-merge commit
  - Positive Tests:
    - `MIN_CARDS` is updated from the baseline value (231) to baseline + 4 (235) in `scripts/kb/smoke_manifest_scaling.py` in a single commit after the 4 cards land.
    - `python scripts/kb/smoke_manifest_scaling.py` exits 0 with the new floor.
    - The existing required-predicate sets (`shared`, `equity_required`, `cross_vertical_05_required`, `fra_required`, `cross_vertical_03_required`, `qm_required`, `ethics_required`, `economics_required`, `risk_required`, `cb_required`) are unchanged in shape.
  - Negative Tests:
    - The floor is bumped before all 4 cards land (partial-merge gate failure).
    - The floor is left stale at 231 after closure.
    - Any required-predicate set is altered or removed.

- AC-15: Full gate stack passes at closure
  - Positive Tests:
    - All of the following exit 0:
      - `python scripts/kb/lint_cards.py`
      - `python scripts/kb/lint_cards.py --check-deps`
      - `python scripts/kb/lint_cards.py --check-skills`
      - `python scripts/kb/lint_cards.py --check-style-guide`
      - `python scripts/kb/lint_cards.py --check-primitives`
      - `python scripts/kb/check_source_matrix.py`
      - `python scripts/kb/build_manifest.py --retraction-check`
      - `python scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md`
      - `python scripts/kb/lint_cards.py --check-document volumes/qm-volume-draft.md`
      - `python scripts/kb/smoke_manifest_scaling.py`
      - `pytest scripts/kb/tests/ tools/tests/`
  - Negative Tests:
    - Any one gate fails or returns a non-zero exit code.
    - A single gate is skipped from the closure run.

- AC-16: Sibling-modified non-QM files triaged individually (per DEC-2 = individual review)
  - Positive Tests:
    - Every sibling-modified file outside `.claude/knowledge/01_quantitative_methods/` is enumerated in the plan ledger with one of: `import` (with justification), `ignore` (with justification), `preserve-master-authoritative` (with diff evidence), or `merge-by-hand` (with side-by-side patch).
    - The triage explicitly covers: 02 economics ec-* edits, 08 convertible-bonds cb-* touch-ups, scripts/kb/* deltas outside the per-01 FM006 expansion, INDEX.md, STATUS.md, README.md, `_corpus_planning/` files.
  - Negative Tests:
    - Sibling 02 economics edits silently overwrite master's Review Round 17–21 work.
    - Sibling scripts/kb/lint_cards.py changes outside the per-01 FM006 branch silently land.
    - Any sibling-modified non-QM file is left unclassified at closure.

- AC-17: Transient artifact exclusion broadened
  - Positive Tests:
    - The sibling-side files NOT imported into master include: `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md`, `.humanize/rlcr/*` outputs from sibling, `.humanize/skill/*` outputs from sibling, sibling STATUS.md sections referencing v13b round-N that master has already closed, sibling-side generated HTML under `.claude/dist*/`, sibling-side `kb_manifest.sqlite` / `kb_manifest.json`, sibling-side phase-ledger files.
    - If master carries its own `_phase_0_delta_list.md`, it remains in place pending master v13b closure ceremony.
  - Negative Tests:
    - Sibling's `_phase_0_delta_list.md` lands as a transient anchor in master.
    - Sibling's `.humanize/rlcr/2026-05-19_01-07-22/` outputs are copied into master.
    - Sibling generated HTML overwrites master `.claude/dist/`.

- AC-18: Closure audit evidence ledger
  - Positive Tests:
    - Closure notes (in the plan or in STATUS.md) record: list of accepted files (with paths), list of rejected files (with reasons), matrix row delta (before/after counts), card count delta (231 → 235), test commands run with exit codes, and a no-downgrade diff proof (the AC-3 pre/post SHA256 checksum table).
    - Closure notes include the row-to-card coverage table (matrix row × cited-by-primary × cited-by-supporting × stance linked).
  - Negative Tests:
    - Closure says "passed" without file-level evidence.
    - The closure ledger omits any of the above sections.

- AC-19: Stance / row orphan policy (per DEC-4 = 7-value path-B exception)
  - Positive Tests:
    - Per-01 FM006 admit-set is `{primary-cfa, primary-cfa-notes, primary-esl, primary-tsay, primary-wooldridge, primary-greene, primary-isl}` (7 values).
    - Stances primary-wooldridge and primary-isl are admitted even though no current accepted card declares them, under all of the following exception clauses:
      - (a) Each has a paired GOOD-quotable matrix row (Wooldridge Intro 8e GOOD; ISLP GOOD).
      - (b) Each has paired positive / negative test fixtures in `test_fm006_per_vertical_stance.py`.
      - (c) Closure notes record an explicit "stance reserved for future per-01 card" rationale for each unused stance.
    - Every per-01 imported quotable matrix row has at least one citation (primary or supporting) from an accepted card.
  - Negative Tests:
    - An admitted per-01 stance lacks a paired GOOD-quotable matrix row.
    - An admitted per-01 stance lacks a paired test fixture.
    - A per-01 imported quotable matrix row has zero accepted-card citations.
    - A rejected card leaves orphan rows / stances / fixtures / framework references behind at closure.

## Path Boundaries

Path boundaries define the acceptable range of implementation quality and choices.

### Upper Bound (Maximum Acceptable Scope)

The merge imports all 4 sibling v14 QM cards into `.claude/knowledge/01_quantitative_methods/`, adds 7 source-matrix rows (6 GOOD-quotable + 1 SCAN-pending non-quotable), extends per-01 FM006 to the 7-value sibling-compatibility set with least-privilege stance↔row coupling, adds 15 paired test fixtures plus cross-vertical regression fixtures, grows the per-01 framework files (`_source_role_map.md` ~+149 lines, `_dependency_order.md` ~+13 lines, `_chapter_overviews.md` ~+50 lines, SKILL.md updated to 17 cards), imports the 524-line `volumes/qm-volume-draft.md` with Option-D backing-card-link pattern and validates it via `check_volume_citations.py`, bumps `MIN_CARDS` 231→235 in a single end-of-merge commit, updates STATUS.md / README.md / INDEX.md to promote subcorpus 01 from v7-closed to v7+v14-closed, runs the full gate stack including pytest, captures a closure audit ledger with pre/post SHA256 diff evidence proving master's v13a/v13b CB closure is unchanged, and commits each milestone as a logical checkpoint with messages referencing the originating sibling v14 Round N and Codex verdict.

### Lower Bound (Minimum Acceptable Scope)

The merge imports the 4 sibling QM cards, adds the 6 GOOD-quotable matrix rows plus the 1 SCAN-pending non-quotable row, extends per-01 FM006 to the 7-value set with least-privilege coupling, adds at least 15 paired test fixtures plus cross-vertical regression, updates the per-01 framework files for coherent SCOPE-001 / 002 / 003 symmetry, imports the volume draft and validates it via `check_volume_citations.py`, bumps `MIN_CARDS` 231→235 in a single commit, passes the full gate stack at closure, and produces the closure audit ledger with the SHA256 diff-zero proof for master's v13a/v13b CB closure.

The upper and lower bounds converge at the AC level (all 19 ACs must be satisfied for closure). They differ only in the surrounding-doc surface (README.md / STATUS.md / INDEX.md polish): upper bound includes promotional copy updates explaining the new 17-card subcorpus state; lower bound updates the status lines only.

### Allowed Choices

- Provenance method is **fixed per DEC-3**: filesystem copy from `/home/jakeshea/CFA_reading_01_addons` via `cp` / `rsync`, with commit messages referencing sibling v14 Round N + Codex verdict. Git cherry-pick and manual re-author are explicitly NOT allowed for this merge.
- Non-QM triage policy is **fixed per DEC-2**: every sibling-modified file outside `01_quantitative_methods/` is individually reviewed and classified. Blanket-ignore is NOT allowed.
- Deliverable scope is **fixed per DEC-1**: KB + volume (full). KB-only or KB+manifest-only narrowing is NOT allowed.
- Stance-vocabulary breadth is **fixed per DEC-4**: 7-value sibling-compatible admit-set with AC-19 path-B exception. 3-value strict least-privilege is NOT allowed.
- Can use: existing gate stack (`lint_cards.py`, `build_manifest.py`, `check_source_matrix.py`, `check_volume_citations.py`, `smoke_manifest_scaling.py`, `audit_pdf_quality.py`); pytest harness; standard Python stdlib; `diff -rq`, `cp`, `rsync` for file movement; `sha256sum`, `pdfinfo`, `pdftotext` for evidence capture.
- Cannot use: pandoc, PyYAML, networkx, graphviz, pydot, JavaScript frameworks, remote network calls, CDN-loaded assets (per project rules in CLAUDE.md). Cannot bypass any of the 9 deterministic gates. Cannot weaken Critical Rule 1 NUM-001 / NUM-002 patterns or DEC-2 EPUB blacklist regex. Cannot modify per-08 / per-02 / per-03 / per-05 / per-06 / per-07 / per-09 / per-11 / per-17 FM006 branches (only per-01 changes are in scope).

> **Note on Deterministic Designs**: This plan reflects a highly deterministic merge driven by four resolved user decisions (DEC-1 through DEC-4) and one specific evidence-grounded sibling-source pull. Upper and lower bounds converge at the AC level; the only allowed-choice latitude is in the surrounding-doc polish surface.

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

The merge runs as a 7-milestone sequence, with each milestone gated by a subset of the 19 ACs. The general shape is: baseline → matrix → stance support → cards → manifest → volume + non-QM triage → final gates + closure.

```
sibling /CFA_reading_01_addons      master /CFA_reading
        ┌──────────────┐                   ┌──────────────┐
        │ 4 v14 QM     │                   │ baseline:    │
        │ cards + 7    │                   │ 231 cards,   │
        │ matrix rows  │   filesystem      │ 42 matrix    │
        │ + per-01     │   copy with       │ rows, per-01 │
        │ FM006 7-val  │── attribution ──▶ │ FM006 2-val  │
        │ + 15 fixtures│                   │ + v13a/v13b  │
        │ + 524-line   │                   │ CB closure   │
        │ volume draft │                   │ (preserved)  │
        └──────────────┘                   └──────────────┘
                                                   │
                                                   ▼
                            ┌──────────────────────────────────────┐
                            │ M0  Baseline + Decisions + Inventory │
                            ├──────────────────────────────────────┤
                            │ M1  Source matrix admission          │
                            │      (7 rows + check_source_matrix)  │
                            ├──────────────────────────────────────┤
                            │ M2  Per-01 FM006 expansion           │
                            │      (lint + manifest + role_map +   │
                            │       15 paired test fixtures)       │
                            ├──────────────────────────────────────┤
                            │ M3  Card import (4 cards + per-01    │
                            │      framework files coherent)       │
                            ├──────────────────────────────────────┤
                            │ M4  Manifest rebuild + MIN_CARDS     │
                            │      bump 231 → 235 single commit    │
                            ├──────────────────────────────────────┤
                            │ M5  Volume import + non-QM triage    │
                            │      (qm-volume-draft + DEC-2 review)│
                            ├──────────────────────────────────────┤
                            │ M6  Final gates + closure ledger     │
                            │      (full gate stack + SHA256 diff  │
                            │       proof + STATUS/README/INDEX)   │
                            └──────────────────────────────────────┘
```

The ordering reflects the source-matrix-first principle Codex flagged: PDFs and matrix rows must be admitted before stance support, and stance support must be in place before cards can land cleanly. The volume import is deferred to M5 so the cards are stable references for the `[Backing card]` links. Non-QM triage runs in M5 (not M6) so any sibling fixes worth importing land before the final gate stack runs.

### Relevant References

- `/home/jakeshea/CFA_reading/scripts/kb/lint_cards.py` — 2,160 LOC; 49 diagnostic codes; per-subcorpus FM006 branches.
- `/home/jakeshea/CFA_reading/scripts/kb/build_manifest.py` — 1,724 LOC; `_validate_rows()` mirrors lint invariants; `--retraction-check` flag.
- `/home/jakeshea/CFA_reading/scripts/kb/check_source_matrix.py` — 240 LOC; 10-column matrix schema validation.
- `/home/jakeshea/CFA_reading/scripts/kb/check_volume_citations.py` — volume-draft citation density validation; AC-12 dependency.
- `/home/jakeshea/CFA_reading/scripts/kb/smoke_manifest_scaling.py` — `MIN_CARDS=231` baseline; 10 required-predicate sets across verticals.
- `/home/jakeshea/CFA_reading/scripts/kb/tests/test_fm006_per_vertical_stance.py` — 42 base fixtures; AC-6 extends with ~15 per-01 + cross-vertical regression.
- `/home/jakeshea/CFA_reading/tools/audit_pdf_quality.py` — text-density audit; AC-4 dependency.
- `/home/jakeshea/CFA_reading/_corpus_planning/05_source_matrix.md` — 42-row baseline; AC-4 adds 7 rows.
- `/home/jakeshea/CFA_reading_01_addons/.claude/knowledge/01_quantitative_methods/` — sibling-authored card source for AC-7.
- `/home/jakeshea/CFA_reading_01_addons/volumes/qm-volume-draft.md` — 524-line sibling volume for AC-12.
- `/home/jakeshea/CFA_reading_01_addons/plans/cfa-quick-read-kb-plan-v14-01-qm-cb-arb-synthesis-capstone.md` — sibling's v14 plan with 16 ACs and 10 RLCR rounds; reference template.
- `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v11.md` — canonical RLCR plan shape; M0–M5 phase template.

## Dependencies and Sequence

### Milestones

1. M0: Baseline + Decisions + Inventory (AC-1, AC-2)
   - Capture `MIN_CARDS`, matrix row count, deliverable-ready count, retracted_cards state, per-01 admit-set, and `git status --short` + `git diff --stat` into the plan ledger.
   - Record DEC-1 / DEC-2 / DEC-3 / DEC-4 resolutions (already supplied by the user; see Pending User Decisions section).
   - Run `diff -rq` between master and sibling; classify every differing file into the 4 buckets; append the inventory ledger to the plan.

2. M1: Source matrix admission (AC-4)
   - Re-run `tools/audit_pdf_quality.py` on the 7 QM source PDFs already on disk in `01_Quantitative_Methods/`; verify SHA256 matches and audit_rating per sibling matrix (6 GOOD + 1 SCAN).
   - Insert 7 new rows into `_corpus_planning/05_source_matrix.md` with Wooldridge Cross/Panel 2e marked `quotable: no` + REPLACE-PENDING.
   - Run `python scripts/kb/check_source_matrix.py` to gate.

3. M2: Per-01 FM006 expansion (AC-5, AC-6)
   - Edit `scripts/kb/lint_cards.py` to extend the per-01 FM006 admit-set to 7 values; add the 5 new stances to ALLOWED_SOURCE_STANCE.
   - Edit `scripts/kb/build_manifest.py` to mirror the per-01 FM006 branch.
   - Edit `.claude/knowledge/01_quantitative_methods/_source_role_map.md` to document the 7-value vocabulary with stance↔row pairing notes.
   - Copy or author ~15 paired test fixtures into `scripts/kb/tests/test_fm006_per_vertical_stance.py` (positive admit + negative reject per stance + FM006-COUPLING mismatch tests + cross-vertical regression).
   - Run `pytest scripts/kb/tests/test_fm006_per_vertical_stance.py` to gate.

4. M3: Card import (AC-7, AC-8, AC-9, AC-10, AC-11)
   - Filesystem-copy the 4 sibling QM cards into `.claude/knowledge/01_quantitative_methods/` preserving filenames.
   - Update `.claude/knowledge/01_quantitative_methods/_source_role_map.md` (per-card rows for the 4 new cards), `_dependency_order.md` (DAG entries), `_chapter_overviews.md` (chapter mentions), and `.claude/skills/understanding-quantitative-methods/SKILL.md` (17-card enumeration).
   - Run `python scripts/kb/lint_cards.py`, `--check-deps`, `--check-skills`, `--check-style-guide`, `--check-primitives` to gate; do semantic citation spot-checks per AC-10.

5. M4: Manifest rebuild + MIN_CARDS bump (AC-13, AC-14)
   - Run `python scripts/kb/build_manifest.py --retraction-check`; verify 4 cards added, zero retractions, aggregate count = 235.
   - In a single commit, edit `scripts/kb/smoke_manifest_scaling.py` to bump `MIN_CARDS` 231→235.
   - Run `python scripts/kb/smoke_manifest_scaling.py` to gate.

6. M5: Volume import + non-QM triage (AC-12, AC-16, AC-17)
   - Filesystem-copy `volumes/qm-volume-draft.md` from sibling into master.
   - Run `python scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md` and `--check-document` to gate.
   - Execute the individual-review triage of sibling-modified non-QM files per DEC-2; apply imports / preserves / merges as classified in the M0 inventory.
   - Verify no transient sibling artifacts (per AC-17 exclusion list) have leaked into master.

7. M6: Final gates + closure ledger (AC-3, AC-15, AC-18, AC-19)
   - Compute post-merge SHA256 of all v13a/v13b CB paths; compare to AC-1 baseline; produce diff-zero proof.
   - Run the full gate stack (all 11 gate commands listed in AC-15).
   - Produce the row-to-card coverage table; verify AC-19 path-B exception clauses for primary-wooldridge and primary-isl.
   - Update STATUS.md / README.md / INDEX.md with the closure notes; append the closure audit ledger to the plan.

### Inter-milestone dependencies

- M0 must complete before M1 (baseline + decisions feed all downstream work).
- M1 must complete before M2 (matrix rows must exist before stance↔row coupling can be tested).
- M2 must complete before M3 (cards declare stances; stances must be admitted first).
- M3 must complete before M4 (manifest counts the cards).
- M4 must complete before M5 (manifest stability is prerequisite for volume citation checks).
- M5 must complete before M6 (volume + non-QM triage land before the final gate sweep).
- AC-3 SHA256 diff proof is captured at M0 (baseline) and verified at M6 (post-merge).
- AC-19 closure rationale for primary-wooldridge and primary-isl is recorded at M6.

## Task Breakdown

Each task carries exactly one routing tag:
- `coding`: implemented by Claude
- `analyze`: executed via Codex (`/humanize:ask-codex`)

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task-01 | Capture live baseline (MIN_CARDS, matrix row count, deliverable-ready, per-01 admit-set, retraction log SHA, git status, git diff) into plan ledger | AC-1 | coding | - |
| task-02 | Run `diff -rq` between master and sibling; classify every differing file into {import, ignore, manually-review, preserve-master-authoritative}; append inventory ledger | AC-2 | coding | task-01 |
| task-03 | Capture pre-merge SHA256 baseline for all v13a/v13b CB paths (10 cb-china-* + 2 companions + 8 Chinese PDFs + plan files) into plan ledger | AC-3 | coding | task-01 |
| task-04 | Re-audit 7 QM source PDFs via `tools/audit_pdf_quality.py`; confirm SHA256 matches disk and audit_rating matches sibling | AC-4 | coding | task-02 |
| task-05 | Insert 7 new rows into `_corpus_planning/05_source_matrix.md` (6 GOOD-quotable + 1 SCAN-pending) | AC-4 | coding | task-04 |
| task-06 | Run `python scripts/kb/check_source_matrix.py`; iterate until exit 0 | AC-4 | coding | task-05 |
| task-07 | Edit `scripts/kb/lint_cards.py` per-01 FM006 branch to admit 7 stances; extend ALLOWED_SOURCE_STANCE with 5 new values | AC-5 | coding | task-06 |
| task-08 | Edit `scripts/kb/build_manifest.py` per-01 FM006 mirror to match lint admit-set | AC-5 | coding | task-07 |
| task-09 | Edit `.claude/knowledge/01_quantitative_methods/_source_role_map.md` to document the 7-value vocabulary with stance↔row pairings | AC-5 | coding | task-08 |
| task-10 | Copy / author 15 paired per-01 test fixtures + cross-vertical regression fixtures into `scripts/kb/tests/test_fm006_per_vertical_stance.py` | AC-6 | coding | task-09 |
| task-11 | Run `pytest scripts/kb/tests/test_fm006_per_vertical_stance.py`; iterate until exit 0 | AC-6 | coding | task-10 |
| task-12 | Filesystem-copy 4 sibling QM cards into `.claude/knowledge/01_quantitative_methods/` | AC-7 | coding | task-11 |
| task-13 | Update per-01 `_source_role_map.md` (per-card rows for 4 new cards), `_dependency_order.md` (DAG entries), `_chapter_overviews.md` (chapter mentions) | AC-11 | coding | task-12 |
| task-14 | Update `.claude/skills/understanding-quantitative-methods/SKILL.md` to enumerate 17 cards | AC-11 | coding | task-13 |
| task-15 | Run `python scripts/kb/lint_cards.py` plus `--check-deps`, `--check-skills`, `--check-style-guide`, `--check-primitives`; iterate until all exit 0 | AC-7, AC-8, AC-9, AC-11 | coding | task-14 |
| task-16 | Perform claim-level semantic spot-check of imported cards against source PDFs via `pdftotext`; record evidence in closure log | AC-10 | coding | task-15 |
| task-codex-mid | Mid-merge Codex calibration round reviewing card-import quality before manifest rebuild | AC-7, AC-10 | analyze | task-16 |
| task-17 | Run `python scripts/kb/build_manifest.py --retraction-check`; verify 4 cards added, zero retractions, aggregate count = 235 | AC-13 | coding | task-codex-mid |
| task-18 | Edit `scripts/kb/smoke_manifest_scaling.py` to bump `MIN_CARDS` 231→235 in a single commit | AC-14 | coding | task-17 |
| task-19 | Run `python scripts/kb/smoke_manifest_scaling.py`; iterate until exit 0 | AC-14 | coding | task-18 |
| task-20 | Filesystem-copy `volumes/qm-volume-draft.md` from sibling | AC-12 | coding | task-19 |
| task-21 | Run `python scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md` plus `lint_cards.py --check-document volumes/qm-volume-draft.md`; iterate until both exit 0 | AC-12 | coding | task-20 |
| task-22 | Execute individual-review triage of sibling-modified non-QM files per M0 inventory classifications | AC-16 | coding | task-21 |
| task-23 | Verify no transient sibling artifacts (per AC-17 exclusion list) have leaked into master | AC-17 | coding | task-22 |
| task-24 | Compute post-merge SHA256 of all v13a/v13b CB paths from task-03 baseline; produce diff-zero proof table | AC-3 | coding | task-23 |
| task-25 | Run the full closure gate stack (11 gate commands listed in AC-15); iterate until all exit 0 | AC-15 | coding | task-24 |
| task-26 | Produce the row-to-card coverage table; verify AC-19 path-B exception clauses for primary-wooldridge and primary-isl | AC-19 | coding | task-25 |
| task-27 | Update `STATUS.md`, `README.md`, `INDEX.md` with closure notes promoting 01 from v7-closed to v7+v14-closed | AC-18 | coding | task-26 |
| task-28 | Append closure audit ledger (accepted files, rejected files, matrix row delta, card count delta, test commands run, diff-zero proof, row-to-card coverage table) to the plan | AC-18 | coding | task-27 |
| task-codex-final | Final cross-vertical Codex sign-off reviewing closure ledger + v13a/v13b preservation proof | AC-3, AC-18 | analyze | task-28 |

## Claude-Codex Deliberation

### Agreements

- 19 ACs cover Codex's 16 first-pass candidates plus 3 additions (AC-1 dirty-worktree, AC-17 transient exclusion, AC-19 orphan policy).
- M0–M6 ordering (baseline → inventory → matrix → stance → cards → manifest → volume + non-QM → final gates) reflects the source-matrix-first principle.
- Master v13a/v13b Chinese CB closure must be treated as authoritative (the sibling is not a superset).
- Dual-validator FM006 mirroring is kept; centralized stance registry is deferred to a future plan.
- Volume import disposition uses `check_volume_citations.py` validation per AC-12.
- The Wooldridge Cross/Panel 2e SCAN-pending row must remain `quotable: no` / `supporting-only` and is guarded by AC-4 + AC-5 negative tests.

### Resolved Disagreements

- **Lower-bound MIN_CARDS deferral**: Codex Round 1 flagged that the v1 plan's "lower bound" allowing deferral of the MIN_CARDS bump created a stale-floor risk. Resolved by tightening the lower bound to require the 231→235 bump in a single commit after all 4 cards land (AC-14). The lower and upper bounds now converge at the AC level.
- **User-decision phase placement**: Codex Round 1 flagged that DEC-1 / DEC-2 / DEC-3 were postponed to a later phase while the milestones already depended on them. Resolved by moving decision resolution to M0 (Baseline + Decisions + Inventory); all 4 decisions are now resolved before M1 begins.
- **AC-3 enforceability**: Codex Round 1 flagged that "diff-zero" was too vague when `lint_cards.py` and `build_manifest.py` legitimately change for per-01. Resolved by scoping AC-3 to (a) SHA256 of card / companion / PDF / plan files, and (b) the per-08 stance branch literal text in the validators (path-scoped, not whole-file).
- **AC-10 semantic depth**: Codex Round 1 flagged AC-10 as too syntactic. Resolved by adding a claim-level semantic spot-check requirement against cited PDF pages via `pdftotext`.
- **Wooldridge Cross/Panel 2e stance coupling**: Codex Round 1 flagged that primary-wooldridge must map to a GOOD-quotable row, not the SCAN-pending Wooldridge Cross/Panel 2e. Resolved via the least-privilege coupling clause in AC-5 (primary-wooldridge ↔ Wooldridge Intro 8e).
- **AC-19 vs 7-value stance breadth contradiction**: Codex Round 2 flagged that AC-19 ("closure rejects unused admitted stances") contradicted the 7-value sibling-compatibility policy. Resolved via Codex's path-B exception clause: unused stances are allowed only when (a) paired GOOD-quotable matrix row exists, (b) paired test fixtures exist, (c) closure notes record explicit "reserved for future" rationale per unused stance.
- **AC-19 wording precision**: Codex Round 3 suggested clarifying "per-01 imported quotable matrix row" instead of generic "quotable matrix row" in AC-19 path-B negative. Applied to the AC-19 wording in this plan.

### Convergence Status

- Final Status: `converged`
- Rounds executed: 3 (max allowed by the workflow). Round 3 verdict: AGREE / CONVERGED, REQUIRED_CHANGES empty, no high-impact DISAGREE remaining.

## Pending User Decisions

All 4 user decisions are now RESOLVED (no PENDING items remain). They are recorded here for traceability.

- DEC-1: Deliverable scope
  - Claude Position: KB + volume (full), to match sibling intent and 10 RLCR rounds of validated work.
  - Codex Position: Open question; flagged that AC-12 depends on this choice.
  - Tradeoff Summary: KB-only is the fastest closure but defers the volume; KB+volume runs `check_volume_citations.py` and updates user-facing docs.
  - Decision Status: **RESOLVED — KB + volume (full)**.

- DEC-2: Sibling-modified non-QM file triage policy
  - Claude Position: Individual review, to avoid silently losing legitimate sibling fixes.
  - Codex Position: Open question; flagged that blanket-ignore creates the risk of dropping sibling fixes outside QM.
  - Tradeoff Summary: Individual review costs time but produces an explicit ledger; blanket-ignore is fast but silently discards sibling work.
  - Decision Status: **RESOLVED — Individual review**.

- DEC-3: Provenance preservation method
  - Claude Position: Filesystem copy with sibling-attribution commit messages, given the 25-file conflict surface.
  - Codex Position: Open question; flagged that cherry-pick preserves audit trail but produces high conflict density.
  - Tradeoff Summary: Cherry-pick keeps the git audit trail at the cost of 25 manual conflict resolutions in shared files (02 economics + scripts/kb/* + INDEX.md); manual re-author loses sibling's 10 RLCR rounds of refined prose; filesystem copy is the cleanest fit for one-way pull with attribution-only-in-commit-message.
  - Decision Status: **RESOLVED — Filesystem copy + attribution**.

- DEC-4: Stance-vocabulary breadth
  - Claude Position: 7-value sibling-compatible with AC-19 path-B exception (least-privilege coupling).
  - Codex Position: Round 1 preferred strict least-privilege (3-value); Round 2 accepted 7-value with explicit path-B controls.
  - Tradeoff Summary: 3-value is strictest; 7-value preserves sibling's 10 RLCR rounds of paired test fixtures and reserves stances for future per-01 cards under documented rationale.
  - Decision Status: **RESOLVED — 7-value sibling-compatible** (AC-19 path-B applies).

## Implementation Notes

### Code Style Requirements

- Implementation code and comments must NOT contain plan-specific terminology such as `AC-`, `Milestone`, `Step`, `Phase`, or similar workflow markers. These terms exist for plan documentation only, not for the resulting codebase.
- Use descriptive, domain-appropriate naming in code: e.g., `STANCE_ADMIT_SET_01`, `PER_01_FM006_BRANCH`, `MIN_CARDS_FLOOR`, `RETRACTION_BASELINE_SHA`. Avoid `ac_19_orphan_check` or `milestone_3_handler` style identifiers.
- Commit messages may reference the sibling's originating v14 Round N and Codex verdict (per DEC-3 attribution requirement), but the master commit messages should focus on the change itself, not the plan's internal phase labels.
- Test fixture names should describe the scenario tested (e.g., `test_per_01_admits_primary_esl_when_paired_with_eslii_row`), not the plan AC they cover.

--- Original Design Draft Start ---

# Validator-Gated Merge Of Sibling Repo Knowledge Cards

## Original Idea

Merge knowledge-card work from sibling repo ../CFA_reading_01_addons (a different claude-session/branch using the humanize harness) that has been distilling newly-fetched books into knowledge cards. Need to figure out: (1) which books and cards were produced over there, (2) how they slot into the existing 17-area subcorpus layout under .claude/knowledge/, (3) what merge/integration strategy avoids conflicts with the 10 Codex-verified-complete verticals already closed here (01, 02, 03, 05, 06, 07, 08, 09, 11, 17), and (4) how to reconcile per-subcorpus _source_role_map.md files, the FTS5 manifest (currently MIN_CARDS=214 with combined econ + risk required predicates), the EPUB blacklist (DEC-2), the no-worked-calculations rule (Critical Rule 1), and the source-eligibility matrix in _corpus_planning/05_source_matrix.md. Use Codex to brainstorm the integration strategy before we lock down a plan.

## Primary Direction: Validator-Gated Batch Import

### Rationale

Pivots on the existing `scripts/kb/` gate stack (lint_cards.py with 41+ diagnostic codes, build_manifest.py with retraction check, check_source_matrix.py, check_volume_citations.py) as the merge oracle: bulk-copy candidate cards then iterate validator failures until clean. Lets the project's own quality bar — the very gates that closed the 10 Codex-verified verticals — drive what gets in.

### Approach Summary

Implement a validator-gated batch import pipeline that uses the existing lint + manifest + source-matrix gate stack as the merge oracle. Bulk-copy foreign cards from `../CFA_reading_01_addons` into `.claude/knowledge/<NN>_*/` directories, then iterate validator failures until clean (exit 0 from lint, build_manifest, and check_source_matrix).

Core mechanism:

1. **Pre-flight inventory**: enumerate foreign cards by subcorpus directory; cross-check against the canonical 17-area layout. Exploration shows the sibling is asymmetric to master — sibling has a v14 QM extension master lacks (4 new cards: qm-cb-arb-factor-construction, qm-signal-validation-oos-discipline, qm-volatility-model-garch-multivariate, qm-panel-cb-factor-inference; 6–7 new PDFs: ESL 2e, Tsay TSA 3e, Tsay Multivariate, Wooldridge Intro 8e, Greene 8e, ISLP, Wooldridge Cross/Panel; per-01 FM006 stance expansion from 2-value to 7-value), while master has v13a/v13b Chinese CB extension the sibling lacks (10 cb-china-* cards + 2 cross-vertical companions + 8 new PDFs + per-08 stance expansion). The merge is therefore primarily one-way pull of sibling's v14 QM work into master while preserving master's v13a/v13b CB closure.
2. **Copy phase**: bulk-copy candidate cards to target `.claude/knowledge/<NN>_*/` directories (respecting existing per-subcorpus file structure and naming conventions). Stage source PDFs into `01_Quantitative_Methods/` (and any other affected source dirs) before card-level work begins.
3. **Linter gate**: run `scripts/kb/lint_cards.py` on foreign cards; collect all FM-*, CITE-*, EPUB-*, NUM-*, SEC-*, DENS-*, SKILL-*, EDGE-*, DEP-*, PRIM-*, STYLE-*, OUTLINE-*, TRANS-* diagnostics.
4. **Manifest gate**: run `scripts/kb/build_manifest.py --retraction-check`; the validator mirrors linter FM006 + CITE-* branches in defense-in-depth and the retraction check flags SHA / audit / presence mismatches.
5. **Source matrix gate**: run `scripts/kb/check_source_matrix.py` to validate `_corpus_planning/05_source_matrix.md` rows for quotable-yes files, subcorpora enum, hex-format SHA256, and EPUB-blacklist invariants.
6. **Iteration**: fix cards in-place (revise frontmatter, citations, body structure, stance↔primary coupling) until all three validators exit 0.
7. **Per-subcorpus merge**: once cards pass validators for their target subcorpus, reconcile per-subcorpus `_source_role_map.md`, `_dependency_order.md`, `_diagram_primitives.md`, and `_style_guide.md` files using the 10 closed-vertical files as structural templates. For 01, this requires adding the per-01 FM006 v7+ stance branch (`primary-esl`, `primary-tsay`, `primary-wooldridge`, `primary-greene`, `primary-isl`) to both validators.
8. **FTS5 manifest scaling**: re-run `scripts/kb/smoke_manifest_scaling.py` to verify MIN_CARDS floor (currently 214 with 10 econ + 10 risk required predicates) and bump it as cards land, plus add a qm-required predicate set if the v14 QM extension introduces new index-worthy vocabulary (e.g., factor-construction, signal-validation, panel inference).

Affected components:

- `/home/jakeshea/CFA_reading/.claude/knowledge/01_quantitative_methods/` — 4 new v14 cards + auxiliary file updates (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`)
- `/home/jakeshea/CFA_reading/_corpus_planning/05_source_matrix.md` — 6–7 new GOOD/SCAN-rated PDF rows for 01 sources
- `/home/jakeshea/CFA_reading/01_Quantitative_Methods/` — new source PDFs staged here
- `scripts/kb/lint_cards.py` — per-01 FM006 v7+ stance branch + ALLOWED_SOURCE_STANCE registry extension
- `scripts/kb/build_manifest.py` — mirror per-01 FM006 v7+ branch in `_validate_rows()`; bump `MIN_CARDS` floor; potentially add qm-required FTS5 predicates
- `scripts/kb/smoke_manifest_scaling.py` — predicate-set update if new vocabulary justifies it
- `scripts/kb/tests/test_fm006_per_vertical_stance.py` — extended fixture for the 7-value per-01 vocabulary
- `.claude/skills/understanding-quantitative-methods/SKILL.md` — enumerate the new 4 v14 cards
- `volumes/qm-volume-draft.md` (likely new) — sibling drafted one (~161 lines per Alt-1 evidence); import or rebuild per master conventions
- `STATUS.md`, `README.md`, `INDEX.md` — closure notes promoting 01 from v7-closed to v7+v14-closed

### Objective Evidence

- `/home/jakeshea/CFA_reading/scripts/kb/lint_cards.py` — 2,160 LOC; 49 diagnostic codes across 12 categories (FM, CITE, EPUB, NUM, SEC, DENS, SKILL, EDGE, FM007, DEP, PRIM, STYLE, OUTLINE, TRANS) per the documented header.
- Per-subcorpus FM006 branches already exist for 06, 07, 08, 02, 03, 05, 11 with explicit per-subcorpus admit-sets (e.g., 06: CFA_COMBINED, Hull, Lando, Brigo, Crepey; 08: 15-element frozen set; 11: McNeil, CFA, CFA-notes).
- `/home/jakeshea/CFA_reading/scripts/kb/build_manifest.py` — 1,724 LOC; `_validate_rows()` mirrors every CITE-* and FM006 invariant from the linter before publishing to SQLite/JSON manifests. Retraction check fires on SHA256 mismatch, missing source file, audit_rating downgrade; affected cards marked `deliverable_ready=false` and events logged to `.claude/retracted_cards.json`. Atomic two-phase commit via `.tmp` files.
- `/home/jakeshea/CFA_reading/scripts/kb/check_source_matrix.py` — 240 LOC; rejects 6 violation categories including missing quotable-yes files, empty source_sha256, invalid hex strings, subcorpus enum violations.
- `/home/jakeshea/CFA_reading/scripts/kb/tests/` — 27 test files including `test_fm006_per_vertical_stance.py` (300+ lines, 42+ fixtures) and `test_build_manifest_per_vertical.py` (per-vertical manifest mirror fixtures: v4 Damodaran, v5 Penman, v11 McNeil, v7 CFA-notes, SHA-mismatch retraction per vertical).
- Per-subcorpus `_source_role_map.md` files exist in all 10 closed verticals (`01_quantitative_methods/`, `02_economics/`, `03_financial_reporting_analysis/`, `05_equity/`, `06_fixed_income_and_credit/`, `07_derivatives_and_volatility/`, `08_convertible_bonds/`, `09_portfolio_management_and_asset_pricing/`, `11_risk_management/`, `17_cross_cutting/`) and serve as structural templates.
- EPUB-blacklist (DEC-2) is enforced in lint_cards.py via regex patterns for Maitland 2022 and 攻守 EPUB plus a generic `.epub` path rejection; mirrored in build_manifest.py for defense-in-depth.
- Critical Rule 1 (no worked numerical examples) is enforced by NUM-001 / NUM-002 patterns in lint_cards.py with PROHIBITED_NUMERIC_* regex set.
- Total gate-stack LOC ≈ 4,100 (lint_cards.py 2,160 + build_manifest.py 1,724 + check_source_matrix.py 240 + helpers); 27 test files with ≈50 KB of fixtures cover nominal paths + defensive retraction + atomic failure modes.
- Per CLAUDE.md the smoke-test floor is currently `MIN_CARDS = 214` with 10 econ + 10 risk required FTS5 predicates plus the older required-kind sets.

### Known Risks

- **Source matrix row conflicts**: sibling's v14 QM PDFs may overlap master's matrix in 0 rows or differ on page-span / SHA256. Mitigation: pre-merge audit of foreign matrix rows; stage new rows in `05_source_matrix.md` with `quotable: yes` populated by `tools/audit_pdf_quality.py`; resolve SHA mismatches before card landing.
- **Per-subcorpus FM006 stance vocabulary mismatch**: sibling's v14 cards declare stances (`primary-esl`, `primary-tsay`, etc.) not yet admitted in master's per-01 FM006 branch. Mitigation: extend the per-01 FM006 branch in both validators with the 5 new stances first, add fixture cases to `test_fm006_per_vertical_stance.py`, then land cards.
- **Retraction on import**: foreign cards may cite sources whose SHA256 or audit_rating drift between the two trees. Mitigation: run `tools/audit_pdf_quality.py` on all foreign sources during pre-flight; update matrix SHA256 / audit_rating; allow `--retraction-check` runs during iteration with explicit acknowledgement of which rows changed.
- **Dependency graph / outline topology conflicts**: foreign cards may declare dependencies on absent cards or appear out of topological order in `_dependency_order.md`, violating OUTLINE-003. Mitigation: defer dependency-graph merges until card bodies are stable; use the 10 closed verticals' `_dependency_order.md` files as DAG templates.
- **MIN_CARDS floor breach mid-merge**: an intermediate state with sibling's v14 QM partially landed but master's v13a/v13b CB still in place could exceed or undershoot the floor depending on commit ordering. Mitigation: stage the floor bump to the post-merge total in a single commit; do not commit partial merges that fail the smoke test.
- **Cross-vertical companion asymmetry between repos**: master's v13a `fi-chinese-cb-recovery` (06) and `rm-chinese-cb-default-cohort-attribution` (11) cross-link to 08 cb-china-* cards; the sibling lacks both ends of these links. Mitigation: confirm sibling does NOT delete master-side companions during the merge — this is a one-way pull, not a bidirectional sync. Treat master's v13a/v13b state as authoritative.
- **Codex feedback not consulted before lock-down**: the user explicitly asked for Codex brainstorming. Mitigation: at the `/humanize:gen-plan` step, route the integration strategy through `humanize:ask-codex` for a second-pair-of-eyes review before RLCR rounds start (this is the natural place for that consultation; see Alt-5 and Synthesis Notes).

## Alternative Directions Considered

### Alt-1: Git Cherry-Pick By Commit

- Gist: Treat the sibling as a remote branch in the same git history. Use git porcelain (`git fetch addons` from the local filesystem path, then `git log` diff, then `git cherry-pick` per integration unit) to bring specific commits over. Exploration shows a clean two-way divergence: common merge-base at `41971ef` (v13a Round 2), master 21 commits ahead, sibling 11 commits ahead, 25 files touched by both. Sibling commits are per-card cohesive (e.g., `6d9ab58` "register 7 new PDFs in source matrix" touches one file; commit `3a08850` "close AC-3 repair + AC-4 pilot card" touches 6 files in a coherent v14 QM authoring unit). Granularity supports selective cherry-pick at the action/card/round scope.
- Objective Evidence:
  - Common merge-base: `git merge-base` over the two HEADs returns `41971ef` (per exploration); master HEAD `28e9045`, sibling HEAD `06bbc29`.
  - Sibling's 11 commits focus on subcorpus 01 v14 QM CB-arb synthesis (4 cards, 6 PDFs, 7-value FM006 vocabulary) plus minor 02 / 08 touch-ups; master's 21 commits focus on v13a/v13b Chinese CB closure (10 cards, 8 PDFs, 13-value per-08 vocabulary) plus Rounds 17–21 review-driven refactors.
  - 25 files overlap between the two branches' changed-file sets (≈51% of sibling delta is conflict-prone); chiefly `scripts/kb/{build_manifest.py, lint_cards.py, smoke_manifest_scaling.py}`, `_corpus_planning/05_source_matrix.md`, 15 `02_economics/ec-*.md` cards, 08 CB cards, INDEX.md.
  - `scripts/kb/smoke_manifest_scaling.py` has divergent `MIN_CARDS` (master at 231 per exploration; sibling at 224 — though CLAUDE.md status line reads 214; precise reconciliation required during cherry-pick).
  - Commit-message schema is consistent ("v14 Round N", "AC-N closure", `Co-Authored-By:` footer) supporting clean audit trail preservation.
- Why not primary: cherry-pick preserves git audit trail but does NOT validate semantic correctness (the gates in D3 do that). It also requires resolving 25 file-level conflicts manually, with the 15-card `02_economics/` cluster being a known high-conflict zone where both branches did non-trivial edits. D3 sidesteps this by treating cards as atoms and letting validators decide acceptance.

### Alt-2: Filesystem Diff Plus Selective Copy

- Gist: Treat the two working copies as filesystem trees rather than git histories. Use `diff -rq` / `rsync -n` to enumerate added/changed files, then copy through a per-file review gate. Exploration produced the most concrete inventory of any direction: 5 new cards in sibling (4 v14 QM + 1 transient `_phase_0_delta_list.md`), 11 deleted/missing in sibling (10 master-side `cb-china-*` cards + 1 `rm-chinese-cb-default-cohort-attribution` + 1 `fi-chinese-cb-recovery`), modified metadata files showing sibling is at a pre-Round-15 snapshot for 08 (`_source_role_map.md` 89 lines vs master's 308), divergent validator scripts missing the per-01 v7+ and per-08 v13a/v13b stance branches, and 8 missing Chinese-CB research PDFs under `20_Chinese_Convertible_Bonds_Research/`.
- Objective Evidence:
  - `diff -rq /home/jakeshea/CFA_reading /home/jakeshea/CFA_reading_01_addons` enumerates the exact file deltas; the inventory above came from running it during exploration.
  - 5 new sibling cards: `qm-cb-arb-factor-construction.md` (ESL 2e), `qm-panel-cb-factor-inference.md` (Greene, Wooldridge), `qm-signal-validation-oos-discipline.md` (ISL), `qm-volatility-model-garch-multivariate.md` (Tsay), plus transient `_phase_0_delta_list.md`.
  - 11 master-only cards (`cb-china-csdc-settlement-mechanics`, `cb-china-default-cohort-attribution`, `cb-china-distressed-workouts`, `cb-china-downward-reset-signaling`, `cb-china-exchange-price-limit-suitability-rules`, `cb-china-hkex-offshore-cb-comparison`, `cb-china-no-call-commitments`, `cb-china-strong-call-game-theory`, `cb-china-t-plus-zero-arbitrage`, plus 1 more cb-china-* card, plus `fi-chinese-cb-recovery`, plus `rm-chinese-cb-default-cohort-attribution`).
  - Source-matrix delta: sibling missing 8 Chinese-CB rows + missing 6 QM extension rows = 14 missing matrix rows total.
  - Sibling stance vocabulary file `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` is at v1 (6 stances) vs master's post-v13a/v13b (13 stances including `primary-sse-szse`, `primary-sjtu-antai`, `primary-hkex`, etc.).
- Why not primary: filesystem-diff gives the inventory but does not enforce semantic invariants (FM006 stance↔primary coupling, citation density, EPUB blacklist). It is best used as the *enumeration tool* feeding D3's validator-gated pipeline rather than as a standalone integration mechanism.

### Alt-3: Source-Matrix-First Reconciliation

- Gist: Invert the usual ordering — reconcile `_corpus_planning/05_source_matrix.md` and the `deferred_books/` registry first, then accept cards whose `Primary raw source:` cites an admitted row. Treats the source-eligibility matrix as the root of trust, since the no-worked-calculations rule and EPUB blacklist both attach to PDF rows, not to cards.
- Objective Evidence:
  - `_corpus_planning/05_source_matrix.md` carries 31+ data rows per CLAUDE.md, with schema `path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora`.
  - Sibling matrix has 41 rows vs master's 42; the divergence is asymmetric (sibling missing 8 Chinese-CB rows the master has, master missing 6–7 QM extension rows the sibling has).
  - `tools/audit_pdf_quality.py` (429 LOC) and `check_source_matrix.py` (240 LOC) already provide the matrix validation surface (SHA256, audit_rating, quotable enum, subcorpora enum); reuse is trivial.
  - `deferred_books/` topology is identical between the two repos (8 indefinitely-deferred topic folders + 3 in-place expansion markers), so deferred-books reconciliation is a no-op.
- Why not primary: matrix-first is a *prerequisite ordering* within D3 rather than an alternative to it. D3 already runs the source-matrix gate as one of its three validators; matrix-first emphasizes doing matrix updates before card copy, which D3's Step 2 already implicitly requires (PDFs in the source dir, matrix rows admitted, then card copy in Step 3). Folded into D3 as the natural ordering.

### Alt-4: RLCR-Loop Staged Integration

- Gist: Frame the entire merge as a fresh humanize plan + RLCR rounds (Claude+Codex), batched per subcorpus. Reuse the workflow already proven to take 10 verticals to closure rather than inventing a new merge mechanism. Each merge plan would target 15+ ACs mirroring the v11 Risk Management structure (M0 preflight → M1–M2 card landing + Codex calibration → M3–M4 closure → M5 final cross-vertical Codex review).
- Objective Evidence:
  - `.humanize/rlcr/` contains 9 complete RLCR round directories (2026-05-07 through 2026-05-18) documenting 18–22 rounds per plan.
  - `plans/cfa-quick-read-kb-plan-v11.md` (v11 Risk Management) documents the canonical AC-15+ plan shape with 4 batches, 20 ACs, 5 Codex calibration rounds, M0–M5 phase sequence — a directly reusable template.
  - `plans/cfa-quick-read-kb-plan-v13-china-cb-deep-research.md` shows the split-plan strategy (v13a M0–M3 → interim AC-13.1 → v13b M4–M6 → final AC-13.2), useful if the merge proves too large for a single plan.
  - Sibling already drafted `plans/cfa-quick-read-kb-plan-v14-01-qm-cb-arb-synthesis-capstone.md` — a candidate input that could be adapted for the master-side merge plan.
  - Per-subcorpus framework structure (`_source_role_map.md`, `_dependency_order.md`, `_diagram_primitives.md`, `_style_guide.md`, `_chapter_overviews.md`, `.claude/skills/understanding-<topic>/SKILL.md`, plus per-subcorpus FM006 branches in both validators) is uniform across all 10 closed verticals and serves as the template.
- Why not primary: RLCR-staging is the *workflow shape* the user has already chosen by running `gen-idea → gen-plan → start-rlcr-loop`, not an alternative *mechanism*. The plan that `gen-plan` produces will be an RLCR plan regardless. D3 sits inside that RLCR plan as the per-round mechanism. So Alt-4 is the orchestrational container for D3, not a competitor.

### Alt-5: Codex-Led Semantic-Diff Orchestration

- Gist: Honor the user's explicit "brainstorm with Codex" framing by routing the divergence analysis through `humanize:ask-codex` *first* to get an independent semantic diff (what the sibling achieved at the concept level, not the file level) and a recommended integration ordering; then Claude executes. Trades latency for a second pair of eyes before any merge.
- Objective Evidence:
  - `.humanize/codex-add-on-book-review/round-{1,2,3,4}-{prompt,codex-output}.md` — Codex has been used in this repo to independently review add-on book lists for empty verticals and closed-vertical gaps with `AGREE` / `AGREE_WITH_CHANGES` / `REQUIRED_CHANGES` verdicts and structured A/B/C/D/E sections.
  - `.humanize/discovery_rounds/chinese-cb-books-round-{0,2,17,18}-codex-*.md` — Codex has reviewed source eligibility and cross-vertical closure via the GT-AC-7 template; verdicts like `AGREE_WITH_CHANGES_APPLIED` with detailed fix ledgers.
  - `.humanize/rlcr/2026-05-18_22-06-48/round-18-review-{prompt,result}.md` — Codex round-N review pattern (REQUIRED_CHANGES → fix → re-review → AGREE → closure) is the canonical end-of-round shape.
  - Skill `humanize:ask-codex` is available and listed in the skill router as "Consult Codex as an independent expert".
- Why not primary: Codex consultation is best deployed as the *pre-flight step* feeding D3, not as the integration mechanism itself — Codex makes recommendations but Claude still has to execute them through the validator gates. Folded into D3's `Step 1 pre-flight inventory` and into the `gen-plan` step (Codex review of the draft plan before RLCR rounds start).

## Synthesis Notes

The six directions are not strictly competitive — they decompose naturally into layers around a single integration pipeline. **D3 (validator-gated)** is the *mechanism* (what makes a card admissible). **D5 (RLCR-staged)** is the *orchestration shape* (one or more humanize plans with AC ledgers and Codex sign-off; the user has already chosen this by invoking the workflow). **D4 (source-matrix-first)** is the *ordering* within each plan (PDFs and matrix rows before cards). **D2 (filesystem diff)** is the *enumeration tool* that produces the input inventory to D3. **D1 (git cherry-pick)** is the *audit-trail option* — useful if we want sibling commit messages and Codex round labels preserved in master's git log rather than re-authored in fresh commits. **D6 (Codex-led semantic-diff)** is the *pre-flight review step* that the user explicitly asked for; route the integration strategy through `humanize:ask-codex` once the gen-plan draft exists.

A surprising finding from exploration that should shape the plan: the sibling repo is asymmetric to master, not a strict superset. Sibling has a v14 QM extension master lacks (4 new cards, 6–7 new PDFs, per-01 FM006 v7+ expansion to 7 stances) while master has a v13a/v13b Chinese CB extension sibling lacks (10 cb-china-* cards + 2 cross-vertical companions + 8 new PDFs + per-08 v13a/v13b stance expansion to 13 stances). The merge is therefore primarily a **one-way pull of sibling's v14 QM work into master** that must preserve master's v13a/v13b CB closure as authoritative. Any RLCR plan should explicitly state this asymmetry and forbid backporting master's v13a/v13b deletions from the sibling.

If a different primary were chosen, the most useful folds would be: under D5 as primary, D3 becomes the per-round acceptance mechanism and D6 becomes the per-round Codex review; under D6 as primary, D3 becomes Codex's recommended mechanism and D5 becomes Codex's recommended orchestration. The substantive content is the same in each framing — only the entry point changes.

--- Original Design Draft End ---

---

## Round 0 Closure Audit Ledger (AC-18)

Appended during Round 1 per Codex's Round 0 review feedback. This ledger consolidates accepted/preserved/rejected files, matrix and card-count deltas, retraction state, gate-command exit codes, the AC-3 no-downgrade proof pointer, and the AC-19 row-to-card coverage table required by AC-18. Base commit: `81a0028e581384d756bbfe8d4ba7fe3d86a86cba`. Round 0 merge commit: `f6f4548` (`v14 Round 0: merge sibling QM extension into master`).

### Accepted files (imported or modified from sibling `../CFA_reading_01_addons` into master)

| Class | Path | Action | Disposition |
|-------|------|--------|-------------|
| QM card (new) | `.claude/knowledge/01_quantitative_methods/qm-cb-arb-factor-construction.md` | imported | filesystem copy from sibling (DEC-3) |
| QM card (new) | `.claude/knowledge/01_quantitative_methods/qm-signal-validation-oos-discipline.md` | imported | filesystem copy from sibling (DEC-3) |
| QM card (new) | `.claude/knowledge/01_quantitative_methods/qm-volatility-model-garch-multivariate.md` | imported | filesystem copy from sibling (DEC-3) |
| QM card (new) | `.claude/knowledge/01_quantitative_methods/qm-panel-cb-factor-inference.md` | imported | filesystem copy from sibling (DEC-3) |
| Per-01 framework | `.claude/knowledge/01_quantitative_methods/_source_role_map.md` | modified | appended v7+ extension section (159 → 308 lines) |
| Per-01 framework | `.claude/knowledge/01_quantitative_methods/_dependency_order.md` | modified | DAG entries for 4 new cards |
| Per-01 framework | `.claude/knowledge/01_quantitative_methods/_chapter_overviews.md` | modified | chapter mentions for 4 new cards |
| Per-01 framework | `.claude/knowledge/01_quantitative_methods/_diagram_primitives.md` | modified | v14 primitives added; sibling content imported |
| Per-01 framework | `.claude/knowledge/01_quantitative_methods/_style_guide.md` | modified | per-card source-budget + CB-arb grounding rules |
| Per-01 skill router | `.claude/skills/understanding-quantitative-methods/SKILL.md` | modified | enumerated 13 → 17 cards |
| Source matrix | `_corpus_planning/05_source_matrix.md` | modified | 7 new rows for QM PDFs (row count 43 → 50; Tsay Multivariate downgraded from sibling's `primary` to `supporting` per AC-5 least-privilege) |
| Validator | `scripts/kb/lint_cards.py` | modified | per-01 FM006 admit-set 2 → 7; ALLOWED_SOURCE_STANCE +5 stances; 6 PDF constants; FM006-COUPLING dispatch tables `_STANCE_PDF_SINGLE` + `_STANCE_PDF_DUAL`; Round 1 plan-terminology cleanup |
| Validator | `scripts/kb/build_manifest.py` | modified | mirror of lint admit-set 2 → 7; ALLOWED_SOURCE_STANCE +5; PDF constants; per-stance coupling branches; Round 1 plan-terminology cleanup |
| Smoke test | `scripts/kb/smoke_manifest_scaling.py` | modified | `MIN_CARDS = 231 → 235` |
| Tests | `scripts/kb/tests/test_fm006_per_vertical_stance.py` | modified | strict superset from sibling (701 → 905 lines, 15+ paired per-01 fixtures + cross-vertical regression) |
| Volume | `volumes/qm-volume-draft.md` | modified | sibling's Chapter 4 "CB-Arb Synthesis" appended to master's Chapters 1-3 (363 → 524 lines) |
| Volume outline | `volumes/cfa-quick-read-quantitative-methods-volume-outline.md` | modified | sibling's v14 outline |
| Cross-vertical | `.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-multifactor-asset-pricing-intuition.md` | modified | added one `Repo touchpoints:` entry pointing to `qm-cb-arb-factor-construction.md` |
| Docs | `STATUS.md` | modified | v14 milestone block; 01 row updated 13 → 17; gate output lines refreshed (231 → 235 / `MIN_CARDS=235`) |
| Docs | `README.md` | modified | status block (219 → 235; 01 from 13 → 17; v14 closure language) |
| Docs | `.claude/knowledge/INDEX.md` | modified | 01 row + total card count (219 → 235) |

### Preserved-master-authoritative / ignored / not-imported (sibling-modified non-QM files; DEC-2 individual review)

The M0 inventory classified 173 differing entries across 4 buckets. The table below covers every sibling-modified non-QM class outside `.claude/knowledge/01_quantitative_methods/`; full per-file ledger is in `.humanize/rlcr/2026-05-19_12-50-12/m0-evidence-ledger.md`.

| Class | Coverage | Disposition | Reason |
|-------|----------|-------------|--------|
| 02 economics card edits | 15 ec-*.md files differ between repos | **preserve-master-authoritative** | Master is post-Review-Round-17–21; sibling is pre-v13a snapshot. AC-3 SHA256 invariant verifies master content unchanged. |
| 02 economics framework | `_diagram_primitives.md`, `_style_guide.md` | **preserve-master-authoritative** | Same as above. |
| 08 cb-* card edits (non-Chinese) | `cb-arbitrage-strategy`, `cb-conversion-feature-mechanics`, `cb-credit-spread-machinery`, `cb-default-and-recovery`, `cb-greeks-delta-gamma-vega`, `cb-mandatory-and-exotic-structures`, `cb-relative-value-screens`, `cb-volatility-surface` | **preserve-master-authoritative** | Master is v13a/v13b authoritative; sibling is pre-v13a snapshot. |
| 08 cb-china-* card edits | `cb-china-call-redemption-rules`, `cb-china-csrc-disclosure-timing`, `cb-china-downward-conversion`, `cb-china-trading-mechanics` | **preserve-master-authoritative** | Master's post-v13a versions are authoritative; AC-3 invariant. |
| 08 framework | `_chapter_overviews.md`, `_dependency_order.md`, `_source_role_map.md` | **preserve-master-authoritative** | Master has v13a/v13b expanded vocabulary; sibling is pre-Round-15 snapshot. |
| 06 framework | `_chapter_overviews.md`, `_dependency_order.md`, `_source_role_map.md` | **preserve-master-authoritative** | Master is post-v13a (cross-vertical Chinese-CB companion landed); sibling is pre-v13a. |
| 11 framework + cards | `_chapter_overviews.md`, `_dependency_order.md`, `_source_role_map.md`, `rm-backtesting-investment-strategies.md` | **preserve-master-authoritative** | Master has v13a cross-vertical companion `rm-chinese-cb-default-cohort-attribution.md`; sibling lacks it. |
| Skill routers | `understanding-convertible-bonds/SKILL.md`, `understanding-fixed-income-and-credit/SKILL.md`, `understanding-risk-management/SKILL.md` | **preserve-master-authoritative** | Master enumerates v13a/v13b cross-vertical companion cards; sibling routers list fewer cards. |
| Test files | `scripts/kb/tests/test_build_html_volumes.py`, `test_build_manifest.py`, `test_trans_002_explicit_map.py` | **preserve-master-authoritative** | Master is post-v13a; sibling pre-v13a. |
| Plans | `plans/cfa-quick-read-kb-plan-v14-01-qm-cb-arb-synthesis-capstone.md` (sibling-only) | **ignore** | Sibling's own plan file; master tracks its merge plan at `plans/cfa-quick-read-kb-plan-v14-merge-sibling-qm-extension.md`. |
| Transient artifact | `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` (sibling-only) | **not imported (AC-17 exclusion)** | Sibling's pre-Round-15 transient planning ledger; AC-17 forbids import. |
| Transient artifacts | `.humanize/rlcr/2026-05-19_01-07-22/*` (sibling-only) | **not imported (AC-17 exclusion)** | Sibling's RLCR loop outputs. |
| Transient artifacts | `.humanize/skill/2026-05-19_*` (sibling-only) | **not imported (AC-17 exclusion)** | Sibling's Codex consult outputs. |
| Source PDFs | `03_Financial_Reporting_Analysis/` 5 PDFs (master-only) | **preserve-master-authoritative** | Master-only acquisitions; preserve. |
| Source PDFs | `06_Fixed_Income_and_Credit/...Fabozzi handbook.crdownload` (sibling-only partial) | **ignore** | Sibling has incomplete `.crdownload`; master has the completed PDF. |
| Source PDFs | `20_Chinese_Convertible_Bonds_Research/` (master-only subtrees) | **preserve-master-authoritative** | All 9 Chinese-CB source PDFs are master-only; AC-3 invariant verifies SHA256 unchanged. |
| `.gitignore` | sibling-modified | **import-after-review (single line)** | Sibling adds one entry; review confirmed it does not affect this round's work surface. |

### Quantitative deltas

| Metric | Pre-merge | Post-merge | Delta |
|--------|-----------|-----------|-------|
| `_corpus_planning/05_source_matrix.md` data rows | 43 | 50 | +7 |
| Aggregate manifest cards | 231 | 235 | +4 |
| Per-01 cards | 13 | 17 | +4 |
| Per-01 FM006 admit-set size | 2 | 7 | +5 |
| `MIN_CARDS` floor in `smoke_manifest_scaling.py` | 231 | 235 | +4 |
| `.claude/retracted_cards.json` SHA256 | `4f53cda1...` (content `[]`) | `4f53cda1...` (content `[]`) | **unchanged** |
| `.claude/retracted_cards.json` new retraction events | 0 | 0 | **no new retractions** |
| `lint_cards.py` line count | 2160 (pre-merge baseline) | 1998 (post Round 1 cleanup) | -162 (net; Round 0 +135 then Round 1 refactor & terminology cleanup -297) |

### Gate commands and exit codes (Round 1 final re-run; AC-15 closure)

All commands run from repo root `/home/jakeshea/CFA_reading`.

```
python3 scripts/kb/lint_cards.py                                                      # exit 0
python3 scripts/kb/lint_cards.py --check-deps                                         # exit 0
python3 scripts/kb/lint_cards.py --check-skills                                       # exit 0
python3 scripts/kb/lint_cards.py --check-style-guide                                  # exit 0
python3 scripts/kb/lint_cards.py --check-primitives                                   # exit 0
python3 scripts/kb/check_source_matrix.py                                             # exit 0
python3 scripts/kb/build_manifest.py --retraction-check                               # exit 0 (235 cards; 17 in 01; zero retractions)
python3 scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md               # exit 0
python3 scripts/kb/lint_cards.py --check-document volumes/qm-volume-draft.md          # exit 0
python3 scripts/kb/smoke_manifest_scaling.py                                          # exit 0 (MIN_CARDS=235; required predicate sets unchanged)
pytest scripts/kb/tests/ tools/tests/                                                 # 137 passed
```

### AC-3 no-downgrade SHA256 diff-zero proof

Pre-merge baseline captured in `.humanize/rlcr/2026-05-19_12-50-12/m0-evidence-ledger.md` (§ "Bucket D1/D2/D3"). Post-merge SHA256 recomputed at end of M6 (Round 0) and re-verified during Round 1 closure; `diff <(M0 baseline SHA256 sorted) <(post-merge SHA256 sorted)` for all v13a/v13b CB paths (13 `cb-china-*.md` cards + `fi-chinese-cb-recovery.md` + `rm-chinese-cb-default-cohort-attribution.md` + 9 Chinese-CB PDFs + `plans/cfa-quick-read-kb-plan-v13-china-cb-deep-research.md`) exits **0**. Zero deletions / zero modifications. The per-08 FM006 admit-set literal text in both validators is path-scoped-unchanged outside the per-01 stance branch. The `cb_required` predicate set in `smoke_manifest_scaling.py` is unchanged in shape.

### AC-19 row-to-card coverage table (path-B exception evidence)

| Matrix row | Cited by (Primary) | Cited by (Supporting) | Stance linked | Stance used by accepted card |
|------------|---------------------|-------------------------|---------------|------------------------------|
| `01_Quantitative_Methods/ESLII_print12_toc.pdf` | qm-cb-arb-factor-construction, qm-signal-validation-oos-discipline | — | primary-esl | YES (Cards 1 + 2) |
| `01_Quantitative_Methods/Analysis of Financial Time Series.pdf` (Tsay TSA 3e) | qm-volatility-model-garch-multivariate | — | primary-tsay | YES (Card 3) |
| `01_Quantitative_Methods/Multivariate Time Series Analysis (Ruey S. Tsay).pdf` | — (supporting-only row) | qm-volatility-model-garch-multivariate | — (no `primary-tsay-multivariate` per least-privilege) | n/a (supporting-only) |
| `01_Quantitative_Methods/Introductory Econometrics A Modern Approach, 8e (Wooldridge).pdf` | — | qm-cb-arb-factor-construction, qm-panel-cb-factor-inference | primary-wooldridge | NO — RESERVED for future per-01 card (path-B exception (a)+(b)+(c) satisfied) |
| `01_Quantitative_Methods/William H. Greene - Econometric Analysis Global Edition (2019).pdf` | qm-panel-cb-factor-inference | qm-cb-arb-factor-construction | primary-greene | YES (Card 4) |
| `01_Quantitative_Methods/ISLP_website.pdf` | — | qm-signal-validation-oos-discipline | primary-isl | NO — RESERVED for future per-01 card (path-B exception (a)+(b)+(c) satisfied) |
| `01_Quantitative_Methods/Econometric Analysis of Cross Section and Panel Data, 2ed (Wooldridge).pdf` | — (`quotable: no` SCAN) | — | — (REPLACE-PENDING) | n/a (non-quotable; guarded by AC-4 negative test) |

AC-19 path-B exception clauses for primary-wooldridge and primary-isl:
- (a) Paired GOOD-quotable matrix row: ✓ (Wooldridge Intro 8e GOOD; ISLP GOOD).
- (b) Paired positive/negative test fixtures: ✓ (admit + cross-subcorpus reject + FM006-COUPLING wrong-primary in `scripts/kb/tests/test_fm006_per_vertical_stance.py`).
- (c) Closure notes record "stance reserved for future per-01 card" rationale: ✓ (this row in this table).

### AC-10 semantic spot-check pointer

The 12-row semantic spot-check ledger (4 cards × 3 sections, with `pdftotext` excerpts and verdicts) lives at `.humanize/rlcr/2026-05-19_12-50-12/ac10-semantic-spot-check.md`. Summary: 9/12 verdicts are SUPPORTED (byte-aligned excerpts on cited pages); 3/12 are SUPPORTED-with-citation-precision-note (Card 4's three claims are substantively supported by Greene Ch.11 but cited page range pp.343-417 covers Ch.9-10 + first 5 pages of Ch.11 only; tightening to pp.413-470 is logged as a non-blocking follow-up).

### Round 0 → Round 1 Codex deliberation summary

- Round 0 Codex verdict: `ADVANCED` (not COMPLETE). Two mainline gaps + one blocking side issue.
- Round 1 addressed:
  - **AC-10**: added `ac10-semantic-spot-check.md` with 12 verified rows.
  - **AC-18**: appended this closure ledger to the plan (above).
  - **Blocking side issue (plan-terminology cleanup)**: removed `v14` / `AC-5` references from validator code/comments at the lines Codex flagged in `lint_cards.py` (248, 359, 507, 921-936) and `build_manifest.py` (187, 353, 791-794, 1069-1092); replaced with durable domain wording (`per AC-5` → `under the per-01 least-privilege stance policy`; `v14 plan's AC-5 audit-stance invariant` → `per-01 source-role-map stance policy`). Historical `AC-` references outside the v14 diff (v4 / v5 / v10 / v11 plan-vocabulary comments) left intact per Codex's explicit guidance.
- Round 1 closure verification: full 11-gate stack still exits 0; pytest 137/137 still PASS; `lint_cards.py` line count now 1998 (under 2000-line modularity limit).

### Convergence Status

- Round 0 (M0–M6): all 19 ACs satisfied at the file level; Codex Round 0 verdict `ADVANCED`.
- Round 1 (this round): closes AC-10 / AC-18 evidence gaps + plan-terminology blocker.
- Next: Codex Round 1 exit-review.
