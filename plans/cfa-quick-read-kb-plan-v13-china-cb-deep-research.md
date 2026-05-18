# CFA Quick-Read KB Plan v13a + v13b — Chinese Convertible Bonds Deep Research (08-Extension, Phased Per Resolved DEC-2)

## Goal Description

Extend the closed 24-card `08_convertible_bonds` vertical with a deep Chinese-market sub-vertical that covers (a) the 4 on-disk Chinese-CB files, (b) the compiled-but-not-yet-fetched acquisition queue in `20_Chinese_Convertible_Bonds_Research/_candidate_anchors.md`, and (c) additional books that the RLCR loop's Codex/Gemini discovery round may nominate. Cards remain tagged `convertible_bonds` (topic code `08`) per `_corpus_planning/02_recommended_books.md` line 32 — `20_Chinese_Convertible_Bonds_Research/` is the source-acquisition / research folder, NOT a new canonical `topic_area` enum value. The deliverable closes 9 conspicuous gaps in the 08 vertical (distressed CB workouts, CSRC filing / disclosure timing, share-pledge-triggered conversion, HKEX offshore comparison, T+0 + short-borrow arbitrage, post-2014 default case studies, 强赎博弈, 不赎回承诺, 下修博弈) while honoring every Critical Rule in `CLAUDE.md` (no worked numerics; every fact has PDF+page citation; ASCII-only diagrams; repo-wide EPUB-blacklist DEC-2 in `CLAUDE.md`; archive informs inventory only) and the v11 closure precedent for cross-vertical co-authoring into 11 (risk-management) and 06 (fixed-income) where content genuinely belongs there. The plan emits its own delta-table artifact at `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` (transient, deleted at full closure) governing every card amendment and addition, and culminates in a GT-AC-7 cross-vertical Codex review mirroring v11 Round 9.

## Phased Execution Cadence (per resolved plan-local DEC-2)

This plan covers two sequential phases with independent closure gates. Each phase is its own RLCR-loop run:

- **v13a — Source activation + card authoring (M0 → M3).** Audits the two unaudited Chinese-CB PDFs, runs RLCR Discovery Round 0, authors the `_phase_0_delta_list.md` artifact, activates source-matrix rows, extends per-08 FM006 stance vocabulary (inventory-exact), authors card Batches 5–9 under `.claude/knowledge/08_convertible_bonds/`. v13a closure (AC-13.1) is an INTERIM GT-AC-7 verdict on card-authoring discipline; the delta-list artifact is NOT yet deleted at v13a closure (it carries over into v13b).
- **v13b — Cross-vertical co-author + volume regeneration + final closure (M4 → M6).** Author parallel cards in subcorpus 11 (post-2014 default-cohort risk-attribution) and / or 06 (subordinated-convertible recovery) per Section-A `target_subcorpus` rows; expand `volumes/cb-volume-draft.md` Chapter 6; update `_chapter_overviews.md`; rebuild HTML deterministically; bump `MIN_CARDS` + Chinese-CB required-predicate bundle. v13b closure (AC-13.2) is the FINAL GT-AC-7 cross-vertical review; delete `_phase_0_delta_list.md`; update `STATUS.md`.

This plan file documents both phases. A separate v13b plan file may be generated via `/humanize:gen-plan` once v13a closes if the user prefers a clean file split; otherwise v13b executes against this same plan file's M4–M6 section.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: Topology decision recorded and canonical-policy-compliant.
  - Positive Tests (expected to PASS):
    - The final plan and the `_phase_0_delta_list.md` artifact explicitly cite `_corpus_planning/02_recommended_books.md` line 32 to confirm 20_Chinese_Convertible_Bonds_Research/ is an acquisition / research folder under topic code 08.
    - `grep '^| 20 ' _corpus_planning/02_recommended_books.md` returns nothing (no row 20 in the canonical `topic_area` enum).
    - Every new card's frontmatter `topic_area:` equals `convertible_bonds` (08).
  - Negative Tests (expected to FAIL):
    - Adding `20: chinese_convertible_bonds` to the canonical enum is rejected as a scope violation.
    - Bumping `schema_version` on any of the 219 closed-vertical cards is rejected as a scope violation.
    - Authoring any new card under `.claude/knowledge/20_chinese_convertible_bonds/` (a non-existent directory) is rejected.

- AC-2: PDF audit gate for newly-on-disk Chinese PDFs (repo-wide EPUB-blacklist DEC-2 in `CLAUDE.md` + Stage-B canary).
  - Positive Tests:
    - `tools/audit_pdf_quality.py` reports `OK` or `GOOD` on both `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书"三线—复式"策略(第3版) (安道全).pdf` and `Convertible_Bonds/targeted_books_Chinese/饕餮海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` before any matrix row references them.
    - Stage-B pagination-stability check (re-audit + SHA256 + ±1-page chapter-anchor stability) is performed for the 攻守 PDF specifically (EPUB-derived) and passes.
    - The Maitland 2022 EPUB and 攻守 EPUB (matrix row 209) remain `quotable: no` regardless of any new acquisition.
  - Negative Tests:
    - Promoting either new PDF's matrix row to `quotable: yes` before its Stage-A verdict is recorded fires `CITE-004` on any dependent card.
    - A 攻守 PDF re-conversion that produces a different SHA256 or shifts chapter anchors by >1 page is rejected; the 攻守 branch defers to a follow-on plan.
    - Inline-citing any `.epub` path in any card body or matrix `Primary` / `Supporting` cell fires `EPUB-001/002/003` lint errors.

- AC-3: Source-matrix activation for new Chinese-CB sources (citation gate).
  - Positive Tests:
    - Every newly-quotable source has its own row in `_corpus_planning/05_source_matrix.md` with populated `path`, `source_sha256`, `audit_rating`, `quotable`, `primary_or_supporting`, `subcorpora`, and `citation_method` columns BEFORE any card cites it.
    - For sources shared with other verticals (e.g., 安道全 2014 row 208 cited from both an existing 08 card and a new 08 card targeting cross-vertical content), the `subcorpora:` cell already reflects every required vertical or is extended to do so following the pattern of rows 210 / 214 / 217 / 222.
    - `python scripts/kb/check_source_matrix.py` exits 0.
  - Negative Tests:
    - A new card with `Primary raw source:` pointing at a path absent from the matrix fires `CITE-002`.
    - A new card citing a source whose matrix row carries `quotable: no` fires `CITE-003`.
    - A multi-vertical source whose `subcorpora:` cell omits 08 fires `CITE-012` on any 08 card citing it.

- AC-4: Phase 0 delta-classification artifact governs all card work.
  - Positive Tests:
    - `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` exists as a transient planning artifact with three sections — Section A `existing_card_actions:` (exactly 24 rows, one per current card; columns `card_basename`, `action ∈ {NO_CHANGE, CROSS_LINK_ADD, UPGRADE_PRIMARY, ADD_SUPPORTING}`, `new_primary_pdf`, `new_pp_range`, `target_subcorpus`, `justification`), Section B `new_cards_proposed:` (one row per new card; columns `basename`, `topic`, `primary_pdf`, `primary_pp_range`, `proposed_source_stance`, `target_subcorpus`, `justification`), Section C `discovered_in_rlcr:` (one row per RLCR-nominated source accepted post-Round-0).
    - Every existing-card amendment maps to a Section-A row with `action ≠ NO_CHANGE`.
    - Every new card maps to a Section-B or Section-C row.
    - The artifact is deleted at the GT-AC-7 closure gate per the v11 closure-cleanup precedent.
  - Negative Tests:
    - Amending an existing card without a Section-A row is rejected at code-review time.
    - Authoring a new card without a Section-B or Section-C row is rejected at code-review time.
    - A Section-A `UPGRADE_PRIMARY` row that references a matrix row with `quotable: no` blocks the corresponding card edit until the row is promoted via AC-2 + AC-3.

- AC-5: RLCR new-book discovery lane (first-class workflow component).
  - AC-5.1: Round 0 discovery consultation.
    - Positive: A single Round-0 invocation runs `/humanize:ask-codex` AND `/humanize:ask-gemini` in parallel with a structured nomination prompt naming the 9 conspicuous gaps from the draft; both outputs land in `.humanize/discovery_rounds/chinese-cb-books-round-0-codex-<date>.md` and `.humanize/discovery_rounds/chinese-cb-books-round-0-gemini-<date>.md`.
    - Negative: A Round-0 invocation that contacts only one of {Codex, Gemini} blocks Section-C population until the missing consultation runs.
  - AC-5.2: Net-new nomination capture.
    - Positive: At least three (3) net-new books beyond `20_Chinese_Convertible_Bonds_Research/_candidate_anchors.md` are nominated by the Round-0 discovery and recorded in Section C with `nomination_source ∈ {codex, gemini, both}`.
    - Negative: A nomination cited in any new card before passing AC-2 + AC-3 is rejected at lint time.
  - AC-5.3: Subsequent-round re-nomination.
    - Positive: RLCR rounds N≥1 may re-invoke discovery to nominate sources surfaced during card authoring (e.g., references found inside an audited PDF); each such nomination lands in `.humanize/discovery_rounds/chinese-cb-books-round-<N>-...md` and enters Section C.
    - Negative: A Section-C row whose nominated PDF cannot be acquired by the end of the round it was nominated in is moved to a `future-08-china` deferral list with a one-line rationale; it is not re-litigated in subsequent rounds unless the user explicitly requests so.

- AC-6: Cross-agent archival resilience preflight (per-round).
  - Positive Tests:
    - At the start of each RLCR round N≥1, an automated preflight scans (a) `/home/jakeshea/CFA_reading/deferred_books/` directory listing, (b) `/home/jakeshea/CFA_reading/.archive/` directory listing, and (c) `_corpus_planning/02_recommended_books.md` defer-marker section (currently lines 32-33) for every book currently named in Sections A/B/C of `_phase_0_delta_list.md` or in `20_Chinese_Convertible_Bonds_Research/_candidate_anchors.md`.
    - Any book moved between rounds is dropped from the active set, marked `DEFERRED` in `_phase_0_delta_list.md`, and noted in a one-line audit-log entry inside the artifact; the round proceeds without re-litigating the deferral.
  - Negative Tests:
    - A new card authored in round N references a book that the round-start preflight found in `deferred_books/`.
    - The preflight is skipped entirely (e.g., a round-0 invocation lacks the audit-log entries the preflight emits).

- AC-7: New cards authored under `.claude/knowledge/08_convertible_bonds/` with existing 08 schema.
  - Positive Tests:
    - New cards use the `cb-*` basename convention and live in `.claude/knowledge/08_convertible_bonds/`.
    - Every new card's frontmatter carries `Use when`, `Primary raw source`, `Supporting sources`, `Repo touchpoints`, `Out of scope`, `Version family`, and a FM006 stance.
    - Every new card is placed in a dependency-clean batch in `.claude/knowledge/08_convertible_bonds/_dependency_order.md` after the existing Batches 0–4.
    - `python scripts/kb/lint_cards.py` + `python scripts/kb/lint_cards.py --check-deps` exit 0.
  - Negative Tests:
    - A new card under a `ccb-*` or `ccn-*` namespace (peer-subcorpus convention) is rejected.
    - A new card under `.claude/knowledge/20_chinese_convertible_bonds/` (non-existent directory) is rejected.
    - A new card whose `Primary raw source:` PDF is unaudited fires CITE-004.
    - A new card lacking a `_dependency_order.md` row fires DEP-001/002/003 per the existing DEP-* family.

- AC-8: Per-08 FM006 stance vocabulary extension (inventory-exact).
  - Positive Tests:
    - Every new stance value admitted to the per-08 branch in `scripts/kb/lint_cards.py` is cited by ≥1 new card.
    - The per-08 branch in `scripts/kb/build_manifest.py` mirrors the admission set exactly (defense-in-depth).
    - `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` is updated in lockstep.
    - Per-08 admission set is finalized AFTER all card-authoring batches land (inventory-exact ratification step).
  - Negative Tests:
    - A stance admitted in `lint_cards.py` but no card cites it fires the FM006-COUPLING constraint.
    - A card cites a stance that the per-08 branch does not admit, FM006 lint fires.
    - The set of stances admitted by `lint_cards.py` differs from the set admitted by `build_manifest.py` — defense-in-depth fails.

- AC-9: Cross-vertical scope discipline (target_subcorpus column). The plan honors three crisp rules: (a) deferred folders (`04`, `12`, `13`, `14`, `15`, `16`, `18`, `19`) are never valid targets — they are in `deferred_books/` per the 2026-05-18 pivot and yield no new cards and no cross-links; (b) folders with `_candidate_anchors.md`-only defer markers (`02`, `10`) accept cross-link reuse of existing cards only — no new card authoring in those subcorpora; (c) subcorpus `11` accepts new card authoring under this plan when the content is plan-driven risk-management material (e.g., post-2014 CB default cohort risk-attribution) — the in-place defer marker on `11` is scoped to `_candidate_anchors.md` expansion only, which is a separate workflow.
  - Positive Tests:
    - Every Section-A / Section-B / Section-C row carries a `target_subcorpus` cell with value in `{08, 06, 09, 11, 08+06, 08+09, 08+11, 11+06, 08+11+06}`.
    - Rows with `target_subcorpus ≠ 08` and target `∈ {06, 09, 11, combos}` trigger parallel card authoring in the target vertical following the v11 AC-20 Phase A/B precedent (cross-link via `[[card-name]]` syntax with EDGE-002 validation).
    - Cross-link target cards exist on disk before the source card's `Repo touchpoints:` references them.
  - Negative Tests:
    - A `target_subcorpus` value containing any of `{04, 12, 13, 14, 15, 16, 18, 19}` is rejected by code review.
    - A `target_subcorpus` value containing `02` or `10` with intent to author a NEW card in that subcorpus is rejected by code review.
    - A `[[card-name]]` cross-link to a non-existent card fires EDGE-002.

- AC-10: Volume + HTML artifact regeneration.
  - Positive Tests:
    - `volumes/cb-volume-draft.md` Chapter 6 ("Chinese-Market Practice") is expanded with new sub-sections covering the 9 enumerated gaps (Section 6.4 distressed-CB activated; new Section 6.5+ subsections for game theory / share-pledge / disclosure / cross-market comparison / T+0 arbitrage as the source coverage permits).
    - `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` `CHAPTER_OVERVIEW_MAP_V1` JSON block is updated to list every new card in its topical chapter, preserving the existing `allow_duplicate_card_coverage: true` semantics.
    - `python scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md` exits 0.
    - `python3 scripts/kb/build_html_volumes.py --volume volumes/cb-volume-draft.md --subcorpus 08_convertible_bonds --strict` exits 0; two successive clean builds produce byte-identical SHA256s on `.claude/dist_volumes/cb-book.html` and `volume_manifest.json`.
  - Negative Tests:
    - A new card lacks a chapter assignment in `_chapter_overviews.md` — `TRANS-002-EXPLICIT-MAP` fires.
    - The HTML build emits any `<script>`, `on*=` attribute, `javascript:` / `data:` / protocol-relative URL, remote `href`, `<svg>`, `<canvas>`, `<iframe>`, `<form>`, `<input>`, `<button>`, `<math>`, or duplicate `id` — the post-render invariant scanner fails the build.

- AC-11: Manifest scaling smoke test.
  - Positive Tests:
    - `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS` is bumped from `214` to `214 + |new-card-count|` only AFTER the final card-authoring batch lands.
    - A Chinese-CB required-predicate query bundle (target 8–10 FTS5 predicates drawn from terms actually present in audited Chinese-CB cards — e.g., `下修`, `强赎`, `转股价格`, `转债违约`, `CSRC`, plus `A-share` and 2–4 additional English terms tied to specific card bodies) holds the existing 50 ms median / 200 ms hard SLA.
    - `python scripts/kb/build_manifest.py --retraction-check` exits 0 and produces a manifest whose `cards` table row-count matches the post-authoring inventory.
  - Negative Tests:
    - Bumping `MIN_CARDS` before the final batch lands rejects intermediate manifests.
    - Any required predicate exceeds the 200 ms hard threshold — the smoke test exits non-zero.
    - The CJK tokenization behavior of any Chinese-only predicate cannot be empirically demonstrated to satisfy the SLA — that predicate is omitted from the required bundle.

- AC-12: Diagrams, citation density, and stylistic discipline.
  - Positive Tests:
    - Every new card carries at least one ASCII diagram (pipe-markdown table, monospace box/arrow flowchart, payoff diagram, or decision tree) and zero image references.
    - Every distilled fact in every new card body ends with a `**Source:**` citation in the form `<book> §<chapter> pp.<N-M>` resolving to a `quotable: yes` matrix row.
    - Each new card carries 6–12 citations spanning 1–3 primary sources + 2–5 supporting sources, matching the 08-vertical norm.
    - Worked numerical examples (plug-and-chug arithmetic) are absent; mathematical reasoning is expressed via symbolic identities, inequalities, asymptotic statements, and payoff diagrams.
  - Negative Tests:
    - A card with any image reference (`![...](...)`, `<img>`, or non-ASCII figure marker) fires DIAG-001.
    - A paragraph without a `**Source:**` citation fires the existing density gate.
    - A card containing computation like "given price = 95.50, coupon = 4%, n = 10, the YTM is …" is rejected as a Critical-Rule-1 violation.

- AC-13: GT-AC-7 closure gate (cross-vertical Codex review). Per resolved plan-local DEC-2, this AC is split into a v13a interim closure (AC-13.1) and a v13b final closure (AC-13.2).
  - AC-13.1: v13a interim GT-AC-7-a (M0–M3 closure).
    - Positive Tests:
      - A `/humanize:ask-codex` prompt named "GT-AC-7-a (v13a interim)" is issued with a card-authoring-discipline review template scoped to M0–M3 deliverables; Codex verdict is `AGREE` or `AGREE_WITH_CHANGES_APPLIED`.
      - Card-authoring gates pass: `python scripts/kb/lint_cards.py`, `--check-deps`, `--check-skills`, `--check-style-guide`, `--check-primitives`, `python scripts/kb/check_source_matrix.py`, `python scripts/kb/build_manifest.py --retraction-check`, `pytest scripts/kb/tests/ tools/tests/`.
      - SCOPE-001/002/003 pass for the expanded 08 vertical (no cross-vertical 11 / 06 cards required yet at v13a closure).
      - `STATUS.md` carries an interim v13a entry noting the card count, audit verdicts, RLCR-discovered books, and the resolved DECs.
      - `_phase_0_delta_list.md` remains in place (carries over to v13b); Section-A / Section-B / Section-C rows reflect the M0–M3 outcomes.
    - Negative Tests:
      - Volume / HTML gates are NOT a v13a blocker (they apply to v13b).
      - Cross-vertical 11 / 06 co-authoring is NOT a v13a blocker.
      - Any card-authoring gate exits non-zero — v13a closure is blocked.
  - AC-13.2: v13b final GT-AC-7-b (M4–M6 closure).
    - Positive Tests:
      - A `/humanize:ask-codex` prompt named "GT-AC-7-b (v13b final)" is issued with the structured cross-vertical review template from `plans/cfa-quick-read-kb-plan-v11.md` AC-20 Phase A/B; Codex verdict is `AGREE` or `AGREE_WITH_CHANGES_APPLIED`.
      - All gate scripts (including volume gates) pass: `python scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md`, `python scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md`, deterministic HTML rebuild byte-identical on two consecutive builds.
      - SCOPE-001/002/003 pass for the expanded 08 vertical AND for any 11 / 06 cards added under AC-9.
      - `STATUS.md` is updated with the v13b final closure section noting the 08-extension topology decision, the cross-vertical co-author summary, and the final new-card count.
      - `_phase_0_delta_list.md` is deleted at v13b closure per the transient-artifact convention.
    - Negative Tests:
      - Any gate script exits non-zero — v13b closure is blocked.
      - Codex verdict contains `REQUIRED_CHANGES` — a remediation round is launched before closure.
      - Any `[[card-name]]` cross-link or `Repo touchpoints:` reference resolves to a deleted, renamed, or non-existent card — EDGE-002 fires.

## Path Boundaries

Path boundaries define the acceptable range of implementation quality and choices.

### Upper Bound (Maximum Acceptable Scope)

The implementation delivers ~15+ net-new `cb-*` cards under `.claude/knowledge/08_convertible_bonds/` sourced from a combined set of (a) the on-disk 安道全 2014 2nd ed. + 安道全 2023 3rd ed. + 攻守 PDF (post-audit), (b) at least one of the four CSRC / SSE / SZSE / CSDC regulatory PDFs (post-acquisition + audit), (c) at least one sell-side annual Chinese-CB research bundle from CICC / CITIC / Huatai / GF / Guotai Junan / Haitong / Industrial Securities (post-acquisition + audit, used as `supporting-only` per the convergence-resolved Agreement on sell-side report status), and (d) at least one CNKI dissertation on 可转债定价 (post-acquisition + audit). Cross-vertical cards are added to subcorpus 11 (operational + credit risk from CB events post-2014, default cohort attribution, restructuring under CSRC bankruptcy code) and to subcorpus 06 (FI credit migration of CB issuers, subordinated-convertible recovery rates) where the content genuinely belongs there. Chapter 6 in `volumes/cb-volume-draft.md` is fully expanded with 5–7 sub-sections covering distressed CB (6.4), strong-call game theory (6.5), downward-conversion game theory (6.6), CSRC disclosure timing + share-pledge triggers (6.7), HKEX offshore comparison (6.8 — per resolved DEC-1, included as conditional Batch 9), T+0 + short-borrow arbitrage (6.9). The HTML book rebuilds deterministically. All validators pass. The GT-AC-7 closure verdicts (v13a interim AC-13.1 + v13b final AC-13.2) are both `AGREE` or `AGREE_WITH_CHANGES_APPLIED`.

### Lower Bound (Minimum Acceptable Scope)

The implementation delivers ~5+ net-new `cb-*` cards under `.claude/knowledge/08_convertible_bonds/` sourced from 安道全 2014 2nd ed. (already row 208, `quotable: yes`) plus any of {安道全 2023 3rd ed., 攻守 PDF} that survives Stage-A audit (and Stage-B pagination-stability for 攻守 PDF). Cross-vertical cards are added to subcorpora 11 and 06 only where the existing target card already exists (cross-link only, no new authoring in 11 / 06). Chapter 6 receives the Section 6.4 activation (distressed-CB practice) and at least one additional sub-section. The HTML book rebuilds deterministically. All validators pass. The GT-AC-7 closure verdicts are `AGREE` or `AGREE_WITH_CHANGES_APPLIED`.

> **Note on Card-Count Metrics (per resolved Phase-6 confirmation)**: The ≥15 / ≥5 card-count thresholds in Upper / Lower Bounds are **optimization trends**, not hard requirements. Closure may still pass with fewer cards if source coverage is the binding constraint and the cards that do land are high-quality and well-cited. The GT-AC-7 closure does NOT block on a numeric card-count floor; it blocks on validator pass + Codex verdict.

### Allowed Choices

Can use:
- Existing tooling: `tools/audit_pdf_quality.py`, `scripts/kb/lint_cards.py`, `scripts/kb/build_manifest.py`, `scripts/kb/check_source_matrix.py`, `scripts/kb/check_volume_citations.py`, `scripts/kb/build_html_volumes.py`, `scripts/kb/smoke_manifest_scaling.py`.
- Existing skills: `humanize:ask-codex`, `humanize:ask-gemini` (for RLCR discovery + GT-AC-7 closure review).
- ASCII diagrams: pipe-markdown tables, monospace box/arrow flowcharts, payoff diagrams, decision trees, T-accounts.
- Existing per-08 FM006 stance vocabulary plus inventory-exact extensions for stances actually cited by new cards.
- Card-authoring targets restricted to `08` (primary), with selective parallel authoring in `06`, `09`, or `11` only when justified by Section-A / Section-B `target_subcorpus`. Multi-vertical source-matrix rows (the `subcorpora:` cell on a row in `_corpus_planning/05_source_matrix.md`) may list any subset of `{01, 03, 05, 06, 07, 08, 09, 11, 17}` to authorize CITATION reuse across closed verticals — but multi-vertical `subcorpora:` authorization does NOT imply card-authoring in those verticals (citation authorization and authoring-target are independent). Subcorpora `02` and `10` may appear in a `subcorpora:` cell for existing cited PDFs but receive no new card authoring under this plan. Subcorpora `04`, `12`, `13`, `14`, `15`, `16`, `18`, `19` are excluded from BOTH `subcorpora:` extension AND card authoring (they are deferred per `deferred_books/`).
- `[[card-name]]` cross-link syntax with EDGE-002 target-existence validation.
- Cross-vertical co-authoring into `06` (FI credit) and `11` (risk-management) per the v11 Round 9 AC-20 Phase A/B precedent.

Cannot use:
- New `topic_area` enum entries — the canonical 17 stay; `20: chinese_convertible_bonds` is explicitly NOT introduced per `_corpus_planning/02_recommended_books.md` line 32.
- `schema_version` bumps on existing cards.
- New lint diagnostic families or new tools beyond audit re-runs (anti-scope from the draft).
- Worked numerical examples (Critical Rule 1).
- Image-format diagrams (Critical Rule 3).
- EPUB citations of any kind, including the Maitland 2022 EPUB and the 攻守 EPUB (Critical Rule 4 in `CLAUDE.md` / repo-wide EPUB-blacklist DEC-2 in `CLAUDE.md`).
- Cards under any deferred subcorpus directory (`04`, `12`, `13`, `14`, `15`, `16`, `18`, `19`) per `deferred_books/README.md`.
- New `_candidate_anchors.md` expansion for in-place-defer subcorpora (`02`, `10`, `11`) per the in-place defer markers — cross-link reuse of existing cards is allowed, new authoring in 11 is allowed only where it discharges genuine cross-vertical content (e.g., post-2014 default cohort risk-attribution).
- Paraphrase of math beyond source rigor (Critical Rule 6).
- Direct copying of any content from `.archive/pre-canonical-scaffolding-20260503/` into active cards (Critical Rule 7).

> **Note on Deterministic Designs**: The topology decision (08-extension with 20_*/ as acquisition folder, not peer subcorpus 20) is fixed per `_corpus_planning/02_recommended_books.md` line 32 and is non-negotiable inside this plan. The card-namespace (`cb-*` under `.claude/knowledge/08_convertible_bonds/`) is likewise fixed. The choice space is open only for (i) which specific gaps to close in this round, (ii) which RLCR-nominated books to acquire, and (iii) how to partition cross-vertical content between 08 and 11/06.

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

Sequential milestone cascade with strict gates:

1. **M0 — Source acquisition gate + RLCR Discovery Round 0.**
   - Run `tools/audit_pdf_quality.py` on `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书"三线—复式"策略(第3版) (安道全).pdf` and `Convertible_Bonds/targeted_books_Chinese/饕餮海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf`. Add Stage-B pagination-stability re-audit for the 攻守 PDF (record SHA256 + chapter anchors on two successive extractions; require ≤±1-page anchor drift).
   - Invoke `/humanize:ask-codex` and `/humanize:ask-gemini` in parallel for Discovery Round 0; structured nomination prompt asks for academic theses, sell-side research, regulatory PDFs, microstructure papers, and HKEX offshore CB primers; both outputs land in `.humanize/discovery_rounds/`.
   - Run the cross-agent archival preflight: read `deferred_books/` directory listing, read `_corpus_planning/02_recommended_books.md` lines 32–33, read `.archive/` directory listing.

2. **M1 — Phase 0 delta-classification.**
   - Author `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` with Section A (24 rows; mostly `NO_CHANGE` with selective `CROSS_LINK_ADD` to bridge new China cards from existing China-primary cards), Section B (one row per new card; estimated 5–15 cards depending on source-coverage outcomes), Section C (one row per Round-0 net-new nomination; estimated 3–10 rows).
   - Submit the merged delta-list to Codex for arbitration on (i) supersession vs churn for 安道全 2014 → 2023 page-range assignments, (ii) cross-vertical routing for distressed / default / regulatory content, (iii) duplication detection between proposed Section-B cards and existing 24 cards.

3. **M2 — Source-matrix activation + per-08 stance vocabulary extension.**
   - Add new rows to `_corpus_planning/05_source_matrix.md` for every audited PDF in Section B / C. For shared sources (e.g., 安道全 2014 row 208 if it is now cited from a new 11-target card per Section-A row), extend `subcorpora:` cell using the row-210 / 214 / 217 / 222 multi-vertical pattern.
   - Update `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` and the per-08 branches in `scripts/kb/lint_cards.py` + `scripts/kb/build_manifest.py` to admit new stances cited by Section B / C cards (inventory-exact).

4. **M3 — Card authoring batches under topic 08.**
   - Batch 5: Chinese-CB regulatory mechanics (CSRC filing + disclosure timing, SSE / SZSE listing rules, CSDC settlement specifics).
   - Batch 6: Distressed CB workouts + post-2014 default cohort case studies (蓝盾 / 鸿达 / 搜特 转债 where audited issuer-PDF sources permit per DEC-2 in Pending User Decisions).
   - Batch 7: Strong-call game theory (强赎博弈) + non-call commitments (不赎回承诺) + downward-conversion game theory (下修博弈).
   - Batch 8: T+0 settlement + short-borrow availability + CB-arbitrage gamma scalping.
   - Batch 9 (conditional on DEC-1): HKEX offshore Chinese-issuer CB comparison.

5. **M4 — Cross-vertical parallel authoring (where Section-A `target_subcorpus` ≠ 08).**
   - In subcorpus 11: post-2014 CB-default risk-attribution cards (e.g., `rm-chinese-cb-default-cohort-attribution`), with `[[cb-china-distressed-workouts]]` back-link.
   - In subcorpus 06: subordinated-convertible recovery-rate cards (e.g., `fi-chinese-cb-recovery`), with `[[cb-china-distressed-workouts]]` back-link.

6. **M5 — Volume + HTML regeneration.**
   - Expand Chapter 6 in `volumes/cb-volume-draft.md` with new sub-sections per batches 5–9.
   - Update `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` `CHAPTER_OVERVIEW_MAP_V1` JSON block.
   - Rebuild `.claude/dist_volumes/cb-book.html` deterministically (byte-identical on two consecutive clean builds).
   - Bump `MIN_CARDS` in `scripts/kb/smoke_manifest_scaling.py` to `214 + |new-card-count|`; add Chinese-CB required-predicate bundle.

7. **M6 — GT-AC-7 closure gate.**
   - Issue final cross-vertical Codex review prompt mirroring v11 Round 9.
   - On `AGREE` or `AGREE_WITH_CHANGES_APPLIED`, delete `_phase_0_delta_list.md`, update `STATUS.md` with v13 closure section, mark version family `v13` complete.

### Relevant References

- `_corpus_planning/02_recommended_books.md` (line 32, line 33) — canonical topology + deferral policy.
- `_corpus_planning/05_source_matrix.md` rows 208, 209 — current Chinese source registry; rows 210, 214, 217, 222 — multi-vertical row precedent.
- `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` — per-08 FM006 enum.
- `_corpus_planning/add_on_book_list_2026-05-18.md` — 2026-05-18 CB-focus pivot rationale.
- `20_Chinese_Convertible_Bonds_Research/_candidate_anchors.md` — acquisition queue.
- `deferred_books/README.md` — deferred-folder inventory + scope of in-place defer markers (02, 10, 11).
- `.claude/knowledge/08_convertible_bonds/_source_role_map.md` — existing per-card source assignments (24 rows).
- `.claude/knowledge/08_convertible_bonds/_dependency_order.md` — current batches (0–4); new batches 5–9 extend here.
- `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` — `CHAPTER_OVERVIEW_MAP_V1` JSON block; Chapter 6 Section 6.4 currently `out_of_scope` and is activated by this plan.
- `volumes/cb-volume-draft.md` — current 08 volume draft (~36 KB).
- `tools/audit_pdf_quality.py` — Stage-A audit gate (429 LOC).
- `scripts/kb/lint_cards.py` — validator (per-08 FM006 branch at lines ~1302–1334; CITE-002/003/004; EDGE-002; SCOPE-001/002/003; DIAG-001; TRANS-002-EXPLICIT-MAP).
- `scripts/kb/build_manifest.py` — defense-in-depth + `_retraction_check()` retraction policy.
- `scripts/kb/smoke_manifest_scaling.py` — `MIN_CARDS = 214` gate; predicate bundle SLA.
- `scripts/kb/build_html_volumes.py` — HTML book builder.
- `humanize:ask-codex`, `humanize:ask-gemini` — discovery + closure-review agents.
- `plans/cfa-quick-read-kb-plan-v11.md` AC-20 Phase A/B — cross-vertical co-authoring precedent (5 substantive `future-11` deferrals rewritten with `rm-*` cross-links).
- `plans/cfa-quick-read-kb-plan-v10.md` — single-card cross-vertical deferral closure precedent (`ec-commodity-price-forecasting`).
- `.humanize/codex-cb-relevance-review/round-2-codex-output.md` — Codex CB-Relevance Round 2 ratification of the 2026-05-18 pivot.
- `.humanize/codex-add-on-book-review/round-1-prompt.md` through round 4 — prior book-nomination discovery rounds (template for AC-5).

## Dependencies and Sequence

### Milestones

1. **M0 — Source acquisition gate + RLCR Discovery Round 0**
   - Phase A: PDF audit (Stage A) for the two unaudited on-disk PDFs.
   - Phase B: Stage-B pagination-stability check for the 攻守 PDF.
   - Phase C: RLCR Discovery Round 0 — parallel `/humanize:ask-codex` + `/humanize:ask-gemini` consultations.
   - Phase D: Cross-agent archival preflight (read `deferred_books/`, `.archive/`, `_corpus_planning/02_recommended_books.md` defer markers).

2. **M1 — Phase 0 delta-classification**
   - Phase A: Read-only swarm authors Sections A / B / C of `_phase_0_delta_list.md`.
   - Phase B: Codex pressure-test arbitration round.

3. **M2 — Source-matrix activation + stance vocabulary**
   - Phase A: Add matrix rows for every newly-quotable source.
   - Phase B: Extend `subcorpora:` on shared rows where applicable.
   - Phase C: Update `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` + per-08 branches in lint + manifest (inventory-exact admission set).

4. **M3 — Card authoring batches 5–9**
   - Batch 5: Regulatory mechanics. Batch 6: Distressed + default cohort. Batch 7: Game theory. Batch 8: T+0 + arbitrage. Batch 9 (conditional): HKEX offshore.

5. **M4 — Cross-vertical parallel authoring**
   - Parallel cards in 11 (risk-management) and 06 (FI credit) per Section-A `target_subcorpus` rows; cross-link bridges using `[[card-name]]`.

6. **M5 — Volume + HTML regeneration**
   - Phase A: Update `volumes/cb-volume-draft.md` Chapter 6.
   - Phase B: Update `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md`.
   - Phase C: Rebuild HTML, verify byte-identical determinism.
   - Phase D: Bump `MIN_CARDS` + add Chinese-CB required-predicate bundle; run smoke test.

7. **M6 — GT-AC-7 closure gate**
   - Phase A: All deterministic gates pass.
   - Phase B: Final Codex cross-vertical review.
   - Phase C: Delete `_phase_0_delta_list.md`; update `STATUS.md` v13 closure section.

Strict dependency chain: M0 → M1 → M2 → M3 → M4 → M5 → M6. Within M3, batches run sequentially (each batch's cards must pass lint + manifest before the next batch begins). Within M4, parallel-vertical card authoring fans out per Section-A row but must complete before M5. The cross-agent archival preflight (AC-6) runs at the START of EVERY RLCR round, not just M0; it is a recurring gate.

## Task Breakdown

Each task includes exactly one routing tag (`coding` implemented by Claude; `analyze` executed via `/humanize:ask-codex`).

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task1 | Audit 安道全 2023 3ed PDF and 攻守 PDF via `tools/audit_pdf_quality.py`; record Stage-A verdicts. | AC-2 | coding | - |
| task2 | Stage-B pagination-stability check for 攻守 PDF (two re-conversions + SHA256 + ±1-page anchor drift). | AC-2 | coding | task1 |
| task3 | RLCR Discovery Round 0: parallel `/humanize:ask-codex` + `/humanize:ask-gemini` nominations; write `.humanize/discovery_rounds/chinese-cb-books-round-0-*.md`. | AC-5.1, AC-5.2 | analyze | - |
| task4 | Cross-agent archival preflight: scan `deferred_books/`, `.archive/`, defer-marker lines in `_corpus_planning/02_recommended_books.md`. | AC-6 | coding | - |
| task5 | Author `_phase_0_delta_list.md` Sections A/B/C; merge on-disk + RLCR-discovered sources against 24-card inventory. | AC-4, AC-9 | coding | task1, task2, task3, task4 |
| task6 | Codex pressure-test arbitration on delta-list (supersession, cross-vertical routing, duplication). | AC-4, AC-9 | analyze | task5 |
| task7 | Add new rows to `_corpus_planning/05_source_matrix.md` (one per audited source); extend `subcorpora:` on shared rows as needed. | AC-3 | coding | task1, task2, task6 |
| task8 | Update `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` + per-08 branches in `scripts/kb/lint_cards.py` + `scripts/kb/build_manifest.py` for new stances (inventory-exact). | AC-8 | coding | task7 |
| task9 | Batch 5: Regulatory-mechanics cards (CSRC filing + disclosure timing, SSE / SZSE listing rules, CSDC settlement). | AC-7, AC-12 | coding | task7, task8 |
| task10 | Batch 6: Distressed CB workouts + post-2014 default-cohort case studies (subject to the convergence-resolved Agreement on issuer-specific case studies — issuer naming allowed only when CNINFO / exchange PDFs pass Stage-A audit; otherwise cards stay at cohort / topic level). | AC-7, AC-12 | coding | task9 |
| task11 | Batch 7: Strong-call game theory (强赎博弈) + non-call commitments (不赎回承诺) + downward-conversion game theory (下修博弈). | AC-7, AC-12 | coding | task10 |
| task12 | Batch 8: T+0 settlement + short-borrow availability + CB-arbitrage gamma scalping. | AC-7, AC-12 | coding | task11 |
| task13 | Batch 9 (conditional on DEC-1; SKIPPED if user defers HKEX scope or if HKEX PDFs fail Stage-A audit): HKEX offshore Chinese-issuer CB comparison. Downstream task15 does not block on task13 — if task13 is skipped, task15 omits the offshore-comparison sub-section without blocking. | AC-7, AC-12 | coding | task12 |
| task14 | Cross-vertical parallel authoring in 11 (post-2014 default-cohort risk-attribution) and 06 (subordinated-convertible recovery) per Section-A rows. | AC-9 | coding | task11 |
| task15 | Update `volumes/cb-volume-draft.md` Chapter 6 with new sub-sections 6.4–6.9 (per batch results; the 6.8 offshore-comparison sub-section is omitted if task13 is skipped per DEC-1). | AC-10 | coding | task12, task14, optionally task13 |
| task16 | Update `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` `CHAPTER_OVERVIEW_MAP_V1` JSON block. | AC-10 | coding | task15 |
| task17 | Rebuild `.claude/dist_volumes/cb-book.html` via `scripts/kb/build_html_volumes.py --strict`; verify byte-identical determinism on second build. | AC-10 | coding | task16 |
| task18 | Bump `MIN_CARDS` in `scripts/kb/smoke_manifest_scaling.py`; add Chinese-CB required-predicate bundle; run smoke test. | AC-11 | coding | task17 |
| task19 | Recurring per-round cross-agent archival preflight (re-run at start of each RLCR round N≥1). | AC-6 | coding | task4 |
| task20a | v13a interim GT-AC-7-a Codex review (card-authoring discipline only; no volume / cross-vertical gates yet). | AC-13.1 | analyze | task13 (optional), task14 (optional), task19 |
| task21a | v13a interim closure: STATUS.md interim entry; `_phase_0_delta_list.md` retained for v13b carry-over; verify card-authoring gates pass. | AC-13.1 | coding | task20a |
| task22b | v13b cross-vertical co-authoring runs (re-trigger task14 if not run during v13a) plus volume + HTML regen (task15, task16, task17, task18). | AC-9, AC-10, AC-11 | coding | task21a |
| task23b | v13b final GT-AC-7-b Codex cross-vertical review using v11 Round 9 prompt template. | AC-13.2 | analyze | task22b |
| task24b | v13b final closure: delete `_phase_0_delta_list.md`; update STATUS.md final v13b closure section; verify all deterministic + volume + cross-vertical gates pass. | AC-13.2 | coding | task23b |
| task0 | Pre-RLCR preflight pass (per resolved plan-local DEC-3): re-scan `deferred_books/`, `.archive/`, and `_corpus_planning/02_recommended_books.md` defer markers immediately before `/humanize:start-rlcr-loop`; revise this plan file in place if any topology / scope-shift is detected. | AC-6 | coding | - (runs before all other tasks) |

## Claude-Codex Deliberation

### Agreements

- Honor the repo-wide EPUB-blacklist (DEC-2 in `CLAUDE.md`) absolutely: the Maitland 2022 EPUB and the 攻守 EPUB remain `quotable: no`. An EPUB-derived PDF is acceptable only after Stage-A audit + Stage-B pagination-stability.
- Audit-gated source activation: no citation is permitted before `OK` / `GOOD` Stage-A verdict; matrix row `quotable: yes` is the cite-time gate.
- Source-matrix row precedes any card citation (CITE-002 enforcement).
- A transient `_phase_0_delta_list.md` artifact (Sections A / B / C) governs every card amendment and addition; deleted at GT-AC-7 closure.
- RLCR new-book discovery is a first-class workflow component, not a sidecar; Round 0 invokes Codex AND Gemini in parallel.
- Cross-agent archival resilience preflight runs at the start of every RLCR round.
- Inventory-exact FM006 stance vocabulary extensions: a stance is admitted only after ≥1 card cites it.
- **Sell-side reports** (CICC / CITIC / Huatai / GF / Guotai Junan / Haitong / Industrial Securities) are used as `supporting-only` due to access + versioning + paywall risk; they never serve as Primary anchors. (Convergence-resolved consensus.)
- **Issuer-specific case-study cards** (蓝盾转债 / 鸿达转债 / 搜特转债, etc.) are allowed only when sourced from CNINFO / exchange-published prospectus PDFs that pass Stage-A audit with stable pagination; otherwise the cards stay at the cohort / topic level without naming specific issuers. Each issuer-specific card requires its own matrix row. (Convergence-resolved consensus.)
- **Batch-5 start gate**: Batch 5 may start once 安道全 2014 (row 208, already quotable) + (安道全 2023 3ed OR 攻守 PDF, whichever passes Stage-A + Stage-B audit) + ≥1 official regulatory PDF (CSRC OR SSE OR SZSE OR CSDC) all carry matrix rows with `quotable: yes`. (Convergence-resolved consensus; minimum source base.)
- Final GT-AC-7 Codex cross-vertical review is the closure gate, mirroring v11 Round 9.
- No new infrastructure (no new lint diagnostic families, no new tools beyond audit re-runs) — anti-scope is honored.

### Resolved Disagreements

- **Topology (peer subcorpus 20 vs 08-extension).** Initial draft Primary Direction proposed authoring a brand-new peer subcorpus `20_Chinese_Convertible_Bonds_Research/` with its own FM006 branch, role-map, chapter-overviews, volume draft, and SKILL router; the schema_version bump on all 219 cards was an explicit consequence. Codex flagged that `_corpus_planning/02_recommended_books.md` line 32 explicitly defines `20_Chinese_Convertible_Bonds_Research/` as "an acquisition / research folder under the active `08 convertible_bonds` specialty, NOT a new canonical `topic_area` enum value." Resolution: **08-extension topology adopted.** The `20_*/` folder is treated purely as a source-acquisition queue feeding new matrix rows; all new cards live under `.claude/knowledge/08_convertible_bonds/` with topic code `08`; no schema_version bump; no new FM006 branch; per-08 stance vocabulary is extended inventory-exactly. The draft's original Alt-2 (Delta-Patch The Existing 08 Vertical) becomes the operative organizing principle for this plan.
- **Card-count Upper Bound.** Initial draft suggested 25–30 cards; Codex argued for source-sufficiency gating before committing to a count. Resolution: Upper Bound ≥15, Lower Bound ≥5; actual count is gated by Stage-A audit outcomes + acquisition success on regulatory / dissertation / sell-side sources. A Lower-Bound-only outcome (5 cards from 安道全 alone) is acceptable per AC-7 + AC-13.
- **`eligibility_status` matrix column.** Initial draft assumed this column existed in `_corpus_planning/05_source_matrix.md` and could be queried for the cross-agent archival preflight. Codex confirmed the column does NOT exist (verified by row inspection). Resolution: AC-6 redefines the cross-agent preflight to read (a) `deferred_books/` directory listing, (b) `_corpus_planning/02_recommended_books.md` defer-marker section (lines 32–33), and (c) `.archive/` directory listing — no schema change to the matrix.
- **攻守 PDF acceptance.** Initial draft assumed the 攻守 EPUB-derived PDF could substitute for the blacklisted EPUB. Codex flagged pagination-stability risk. Resolution: AC-2 mandates Stage-B pagination-stability (two re-conversions + SHA256 + ±1-page chapter-anchor drift); failure defers the 攻守 branch to a follow-on plan with a clean publisher PDF; the EPUB stays blacklisted absolutely.
- **Cross-vertical scope split.** Initial draft kept all content under subcorpus 08 (initial Primary) OR all under peer-20 (later Primary). Codex's Q-1 + Q-2 surfaced the operational-risk + credit-migration content as a natural fit for 11 and 06. Resolution: AC-9 introduces a `target_subcorpus ∈ {08, 11, 06, 09, 08+11, 08+06, 08+09, 11+06, 08+11+06}` column on every delta-list row; rows targeting 11 / 06 trigger parallel authoring with `[[card-name]]` cross-link bridges per the v11 AC-20 Phase A/B precedent.

### Convergence Status

- Final Status: `converged` (after one Phase-3 first-pass Codex round + two Phase-5 convergence rounds. Round-1 Phase-5 surfaced 4 REQUIRED_CHANGES (DEC-2 ambiguity, DEC-3/DEC-4 not user decisions, AC-9 contorted 11-rule wording, Allowed Choices over-broad multi-vertical scope) — all addressed in revision. Round-2 Phase-5 surfaced 3 stale-reference cleanups (AC-2 / Allowed Choices DEC-2 disambiguation, Upper Bound DEC-4 reference, task10 DEC-2 reference) — all addressed in this final revision. No `REQUIRED_CHANGES` remain.

## Pending User Decisions

> **Note**: `DEC-N` identifiers in this section are PLAN-LOCAL to this v13a + v13b plan. They are distinct from repo-wide policy decisions referenced elsewhere (e.g., the EPUB-blacklist DEC-2 cited in `CLAUDE.md` and `plans/cfa-quick-read-kb-plan.md`). To avoid confusion, plan-local decisions are scoped to this plan only. All three plan-local DECs are RESOLVED in Phase 6 of plan generation.

- DEC-1: HKEX offshore Chinese-issuer CB scope.
  - Decision Status: **RESOLVED — Include as conditional Batch 9**.
  - User decision: HKEX offshore Chinese-issuer CB is included as conditional Batch 9 (task13) in the v13b scope, with the explicit skip semantics in task13's description (drop gracefully if HKEX Listing Rules and / or CSDC offshore-settlement PDFs fail Stage-A audit during M0; if dropped, task15 omits the 6.8 offshore-comparison sub-section and proceeds with the remaining Chapter 6 sub-sections).
  - Implementation: task13 in the Task Breakdown table is retained; Upper Bound references the 6.8 offshore sub-section as part of the Maximum Acceptable Scope.

- DEC-2: One-large-plan vs. split-plans cadence.
  - Decision Status: **RESOLVED — Split into v13a (M0–M3) and v13b (M4–M6)**.
  - User decision: This plan covers two sequential phases; v13a is the source-activation + card-authoring phase with its own interim GT-AC-7-a closure (AC-13.1); v13b is the cross-vertical + volume + HTML phase with the final GT-AC-7-b closure (AC-13.2). See the "Phased Execution Cadence" section near the top of this document.
  - Implementation: AC-13 is split into AC-13.1 (v13a interim) and AC-13.2 (v13b final). Task Breakdown adds task20a / task21a (v13a closure) and task22b / task23b / task24b (v13b closure). The `_phase_0_delta_list.md` artifact persists across v13a and is deleted only at v13b final closure.

- DEC-3: Cross-agent re-revision policy on `deferred_books/` snapshot finality.
  - Decision Status: **RESOLVED — Run an additional pre-RLCR preflight pass**.
  - User decision: Before invoking `/humanize:start-rlcr-loop`, an explicit preflight task (task0) re-scans `deferred_books/`, `.archive/`, and `_corpus_planning/02_recommended_books.md` defer markers; if any topology or scope-shift is detected since this plan was authored (2026-05-18 21:30), the plan is revised in place before RLCR-loop start. The user mid-conversation indicated another agent session has finished filtering irrelevant books; this preflight ensures the plan absorbs that final state.
  - Implementation: task0 is added at the top of the Task Breakdown table with no dependencies and runs before any other v13a task. The recurring per-round AC-6 preflight (task19) remains active for ongoing cross-agent moves during the RLCR loop itself.

> **Decisions consolidated to Agreements (resolved at convergence, not pending)**: Issuer-specific case studies (sourced only from CNINFO / exchange PDFs passing Stage-A audit), minimum source base before Batch-5 start (安道全 2014 + one of {安道全 2023, 攻守 PDF} + ≥1 official regulatory PDF), and sell-side reports as `supporting-only` are recorded under "Agreements" — they are operative rules of this plan, not user-level choices.

> **Card-count metric (resolved in Phase 6)**: The ≥15 / ≥5 thresholds in Upper / Lower Bound are **optimization trends**, NOT hard requirements. See the Path Boundaries note.

## Implementation Notes

### Code Style Requirements

- Card body Markdown and any supporting prose must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", "Batch", "DEC-", or similar workflow markers. These terms exist for this plan document only.
- New cards use descriptive domain naming (`cb-china-distressed-workouts`, `cb-china-strong-call-game-theory`, `cb-china-downward-conversion-game-theory`, `cb-china-csrc-disclosure-timing`, `cb-china-t-plus-zero-arbitrage`, etc.); the `cb-china-*` prefix mirrors the existing 3 China-primary cards' convention.
- All citations follow the existing 08-vertical pattern: `**Source:** <author/short-title> (<year>) §<chapter> pp.<N-M>` inline, with frontmatter `Primary raw source:` carrying the absolute `<path> pp.<N-M>` form.
- ASCII diagrams use Unicode box-drawing characters (`─│┌┐└┘├┤┬┴┼`) or plain ASCII (`-|+`) per the existing 08 conventions; no images, SVGs, or PNG references.
- Cross-links use `[[card-name]]` syntax exclusively; relative paths in `Repo touchpoints:` follow the existing per-card convention (e.g., `../11_risk_management/rm-chinese-cb-default-cohort-attribution.md`).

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

# Standalone Subcorpus 20 Authoring For Chinese Convertible Bonds Research

## Original Idea

Conduct a deep, thorough, complete, and comprehensive research vertical on **Chinese convertible bonds (Chinese-CB)**, covering every relevant book that is (a) currently present in the corpus, (b) on the compiled-but-not-yet-fetched list, or (c) discovered fresh during the RLCR loop. Produce a deliverable plan that anchors on the project's existing conventions (FM006 stance vocabulary, EPUB-blacklist DEC-2, source-matrix activation gates, TDD-style AC structure, ASCII-only diagrams, no worked numerics) and emits a coherent expanded Chinese-CB sub-vertical inside subcorpus 08.

Working directory: `/home/jakeshea/CFA_reading/`
Output target: a brand-new idea draft at `.humanize/ideas/chinese-convertible-bonds-deep-research-<timestamp>.md` that strictly supersedes the on-disk Phase 0 draft at `Convertible_Bonds/targeted_books_Chinese/.humanize/ideas/incorporate-two-newly-available-pdf-sour-20260518-153949.md` (the prior draft is good but too narrow — it only addresses the two on-disk PDFs).

## Confirmed current state (post-swarm verification, 2026-05-18)

**On-disk Chinese-CB files (4 total):**
1. `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` — 11 MB, audit `OK` (594.4 cpp), matrix row 208, `quotable: yes`, `primary-anduquan` stance, already cited by 3 existing cards (`cb-china-trading-mechanics`, `cb-china-call-redemption-rules`, `cb-china-downward-conversion`).
2. `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书"三线—复式"策略(第3版) (安道全).pdf` — 54 MB, 298 pp, 2023 3rd edition, **NOT yet in source matrix**, audit pending.
3. `Convertible_Bonds/targeted_books_Chinese/饕餮海 & 优美 & 定风波 - 攻守：可转债投资实用手册...epub` — 19 MB, matrix row 209, blacklisted per DEC-2 EPUB-blacklist (no stable page anchors).
4. `Convertible_Bonds/targeted_books_Chinese/饕餮海 & 优美 & 定风波 - 攻守：可转债投资实用手册...pdf` — 26 MB, 126 pp, EPUB-derived PDF, **NOT yet in source matrix**, audit + pagination-stability check pending.

**Existing 08 cards with China content (5 of 24):**
- 3 China-primary: `cb-china-trading-mechanics.md`, `cb-china-call-redemption-rules.md`, `cb-china-downward-conversion.md`
- 2 China-mentioned: `cb-conversion-feature-mechanics.md` (cites China downward-conversion as reset example), `cb-mandatory-and-exotic-structures.md` (cross-references 下修 as analogous reset)
- All 3 China-primary cards anchor on `primary-anduquan` (the 2014 2nd ed.)

**Conspicuously missing China-CB topics (gaps identified by 08 vertical inspection):**
- Distressed CB workout mechanics and restructuring law (Section 6.4 was deferred out-of-scope at v1 closure)
- Conversion-ratio protection clauses beyond downward revision (dividend protection, anti-dilution other than 下修)
- Share-pledge-triggered conversion mechanics (公司大股东股权质押引发的转股触发)
- CSRC regulatory filing + disclosure timing (新规, prospectus disclosure cadence)
- HK/Singapore cross-market comparison (offshore Chinese-issuer convertibles via HKEX)
- T+0 settlement + short-borrow availability impact on Chinese-CB arbitrage and gamma scalping
- 转债违约 (CB default) case studies post-2014 (e.g., 蓝盾转债, 鸿达转债, 搜特转债)
- 强赎博弈 (forced-redemption game theory) and 不赎回承诺 (no-call commitments)
- 下修博弈 (downward-conversion game theory across issuer/holder)

**To-be-fetched / not-yet-present (compiled list candidates):**
- Web-source leads in `_corpus_planning/nonquotable_web_source_leads_20260503.md`: `sse_convertible_rules_2022` (SSE/CSRC rule context), `sse_bond_market_overview` (exchange bond categories). These are **non-quotable** but inform scope.
- The Maitland 2022 EPUB (blacklisted, future-research only; not Chinese-market focused but referenced by archive).
- Plan `plans/cfa-quick-read-kb-plan-v12-08-pdf-refresh.md` is a deferred earlier scaffolding that is now SUPERSEDED — v12 got reassigned to Behavioral Finance, so the Chinese-CB refresh needs a new plan slot (suggest `v13-08-china-deep-research` or similar).

**Cross-agent context the user flagged:**
> "the current project is also being examined by other agents, and thus some of the compiled book list might be deferred and archived if other agents found them completely irrelevant"

The new idea draft MUST acknowledge that the list of "compiled-but-not-yet-present" books is fluid: the plan must include a check-the-archive step before treating any compiled-list book as live work, and must be resilient to mid-RLCR archival of any book by another agent.

## Required design dimensions for the idea draft

The Primary Direction must address (at minimum) all of these dimensions; the Alternatives should explore at least 4 of these as competing organizing principles:

1. **Source ladder**: a tiered priority among (a) on-disk Chinese PDFs awaiting audit, (b) compiled-but-not-fetched books from the planning docs, (c) RLCR-discovered new Chinese-CB books, (d) non-quotable web leads as scope-shaping context only.
2. **Discovery lane for new books**: an explicit RLCR-round mechanism where Codex/Gemini are asked to nominate additional Chinese-CB books not yet on the project's radar (e.g., academic theses from PBC School of Finance, Tsinghua PBCSF, CICC research, Wind/Choice institutional reports, market-microstructure papers on Shanghai/Shenzhen CB trading) — with clear quotability gating (anything nominated must pass PDF-quality audit and EPUB-blacklist before activation).
3. **Cross-agent archival resilience**: a "skip-if-archived" preflight that checks each candidate book's eligibility-status in `_corpus_planning/05_source_matrix.md` and `.archive/` at the start of each RLCR round, so that if another agent archives a book between rounds, the plan gracefully drops it without re-litigation.
4. **Phase 0 delta-classification** (carried over from the on-disk Phase 0 draft, lightly extended): the structured `_phase_0_delta_list.md` artifact for the two on-disk PDFs, but generalized to also accept rows from later-discovered books (Section C: `discovered_in_rlcr`).
5. **Per-08 FM006 stance vocabulary extensions**: inventory-exact pattern — after card authoring lands, ratify any new primary stance values (e.g. `primary-anduquan-3ed`, `primary-tao-tao-hai`, `primary-<rlcr-author>`) into the per-08 lint branch + manifest builder + stance-vocabulary doc.
6. **Cross-vertical scope split**: a `target_subcorpus ∈ {08, 11, 08+11, 06, 06+08}` column on delta-table rows for operational-risk / credit-migration / fixed-income content that may belong in subcorpus 11 or 06 rather than over-stuffing 08.
7. **Volume artifact**: regeneration of `volumes/cb-volume-draft.md` and the corresponding `volumes/dist_volumes/cb-book.html` to surface the expanded Chinese-CB sub-vertical with a new dedicated chapter (e.g., Chapter 6 expansion or a new Chapter 7 "Chinese-Market Deep Dive").
8. **GT-AC-7 closure gate**: final cross-vertical Codex review pattern reused from v11 Round 9.

## Hard constraints (non-negotiable)

- **Critical Rule 1** (no worked numerics) — body text may give symbolic identities, inequalities, asymptotic statements, payoff diagrams; no plug-and-chug computation.
- **Critical Rule 2** (every fact has PDF+page citation) — all distilled facts trace to a quotable source's page span; uncited paraphrase prohibited.
- **Critical Rule 3** (ASCII diagrams only) — no images; pipe-markdown tables and monospace box/arrow flowcharts.
- **Critical Rule 4** (only OK/GOOD PDFs are quotable; EPUBs entirely non-quotable per DEC-2). The Maitland EPUB and 攻守 EPUB stay blacklisted; only the new 攻守 PDF (if pagination-stable) can unlock that content.
- **Critical Rule 7** (archive informs inventory only) — `.archive/pre-canonical-scaffolding-20260503/` is consulted only as a checklist, never copied/rewritten.
- All new cards must follow the existing 08 card schema (`Use when`, `Primary raw source`, `Supporting sources`, `Repo touchpoints`, `Out of scope`, `Version family`, FM006 stance).
- Citation count: each card targets ~6-12 citations across 1-3 primary sources + 2-5 supporting sources.

## Anti-scope (what the idea draft should NOT include)

- Do not propose new infrastructure (no new lint diagnostic families beyond minimal extensions; no new tools beyond `tools/audit_pdf_quality.py` re-runs). Infrastructure builds are out-of-scope; this is a content-vertical task.
- Do not propose worked numerical examples (e.g., "compute strong-call trigger date given 130% × strike = X").
- Do not propose multilingual translation work beyond what's needed for citation hygiene (filenames and titles can stay CJK; card body text stays English).
- Do not propose CFA-curriculum-anchored content (R45/R46 etc.); this vertical is specialty depth beyond CFA L1, mirroring the existing 08 design.

## Handoff expectation

The idea draft, once approved, will feed `/humanize:gen-plan` which emits a TDD-style implementation plan at `plans/cfa-quick-read-kb-plan-v<N>-china-cb-deep-research.md`. The plan must include:
- Per-book ACs with positive + negative tests
- Source-matrix activation ACs gated by audit verdict
- RLCR-discovery lane AC with Codex/Gemini nomination contract
- Cross-agent archival resilience AC
- GT-AC-7 closure-gate AC

Please draft a repo-grounded idea brief with a Primary Direction + ≥5 Alternative Directions, each with Rationale / Approach Summary / Objective Evidence / Known Risks. The Synthesis Notes section must explain how alternatives compose into the Primary without conflict, and must explicitly carve out the RLCR new-book-discovery lane as a first-class workflow component, not an afterthought.

## Primary Direction: Standalone Subcorpus 20 Authoring

### Rationale

Author the Chinese-CB deep-research deliverable as a brand-new PEER subcorpus `20_Chinese_Convertible_Bonds_Research/` — matching the top-level directory another agent has just created and Codex has already ratified via the CB-Relevance Review (AGREE_WITH_CHANGES_APPLIED) — rather than extending the closed `.claude/knowledge/08_convertible_bonds/` vertical; this gives the research its own dependency order, role-map, FM006 stance branch, chapter overviews, and volume draft, isolating Chinese-market depth from 08's Western/quant-theoretic mechanics scope and reconciling the user's original "inside subcorpus 08" framing with the post-pivot on-disk reality.

### Approach Summary

Establish subcorpus 20 (Chinese Convertible Bonds Research) as a peer of the closed 08 vertical with its own infrastructure parallelism. The architecture extends, not breaks, the established per-vertical pipeline (audit → matrix → dependency-order → role-map → cards → chapter-overviews → volume-draft → SKILL-router → HTML build), parametrized for a new subcorpus number.

**Concrete design:**

1. **Directory + enum extension.** The newly-created `/home/jakeshea/CFA_reading/20_Chinese_Convertible_Bonds_Research/` already holds a concrete `_candidate_anchors.md` acquisition plan (9.9 KB) listing on-disk PDFs, sell-side annual CB strategy research from 7 institutions, exchange-rule PDFs (CSRC / SSE / SZSE / CSDC), academic dissertation pipelines (CNKI), and optional HKEX offshore CB rules. The canonical `topic_area` enum in `_corpus_planning/02_recommended_books.md` (line 31) explicitly contemplates such expansion: "A future expansion may split this enum further; any change requires bumping the `schema_version` on every card." Add `20: chinese_convertible_bonds` to the enum, bump `schema_version` on the 219 closed-vertical cards in one mechanical pass.

2. **Per-20 FM006 stance vocabulary.** Mirror the per-08 (lines 1302-1334), per-02 (1032-1078), per-11 (1079-1134), per-10 v12 (1135-1234) FM006 branches in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`. Per-20 admits (initially) `{primary-anduquan, primary-anduquan-3ed, primary-tao-tao-hai, primary-sell-side, primary-csrc, primary-cnki-dissertation, supporting-only}` — exact admission deferred to inventory-exact ratification post-Phase-1 (only stances cited by ≥1 card are admitted, mirroring the per-08 doctrine).

3. **Source-matrix rows for subcorpus 20.** Open a "Subcorpus 20 (Chinese Convertible Bonds)" section in `_corpus_planning/05_source_matrix.md` (currently 31 data rows). The 安道全 2014 2ed (row 208) is extended from `subcorpora: 08` to `subcorpora: 08, 20` (the dual-subcorpus pattern already used by the CFA combined PDF on rows 210 + 217 and by Crepey-Bielecki-Brigo on row 214). New rows are provisioned for: 安道全 2023 3ed (post-audit), 攻守 PDF (post-audit + pagination-stability gate), per-institution sell-side research bundles (post-acquisition), CSRC/SSE/SZSE/CSDC PDFs (post-acquisition), and CNKI dissertations (post-acquisition).

4. **Vertical-internal artifact set under `.claude/knowledge/20_chinese_convertible_bonds/`.** Mirror the closed-vertical artifact suite: `_dependency_order.md` (acyclic DAG, batches 0..K), `_source_role_map.md` (one row per card; columns Card / Stance / CFA Relevance / Primary anchor + span / Supporting anchors / Coverage verdict / Reason), `_style_guide.md` (ASCII discipline + Chinese-market editorial conventions), `_chapter_overviews.md` (CHAPTER_OVERVIEW_MAP_V1 JSON block, 4-6 chapters), and 25-30 card files following the `ccn-cb-<slug>.md` or `ccb-<slug>.md` naming convention (to be disambiguated from `cb-*.md` cards under 08).

5. **Volume draft + HTML build.** Author `volumes/cn-cb-volume-draft.md` (analog of `volumes/cb-volume-draft.md`) with 4-6 topical chapters: e.g., Chinese-Market Regulatory Mechanics, Market Microstructure & Arbitrage, Distressed CB Workout & Post-2014 Default Cohorts, Game Theory of 强赎 and 下修, Cross-Market Comparison (HKEX offshore). Run `scripts/kb/build_html_volumes.py --volume volumes/cn-cb-volume-draft.md --subcorpus 20_chinese_convertible_bonds --strict` to produce `cn-cb-book.html` in `.claude/dist_volumes/`.

6. **SKILL router.** Author `.claude/skills/understanding-chinese-convertible-bonds/SKILL.md` (analog of `understanding-convertible-bonds/SKILL.md`). The existing `understanding-convertible-bonds` SKILL is updated to route Chinese-market questions onward to the new router via an explicit cross-reference rather than ambiguous keyword overlap (`可转债` and `安道全` are removed from the 08 trigger keywords; A-share / CSRC / 下修 / 强赎 / 转债违约 / 攻守 / 三线-复式 are added to the 20 trigger keywords).

7. **Cross-link policy back to 08.** The 24 closed 08 cards remain unchanged. The 3 existing China-primary cards (`cb-china-trading-mechanics`, `cb-china-call-redemption-rules`, `cb-china-downward-conversion`) are reclassified via matrix-row scope-extension (their primary source 安道全 2014 2ed now carries `subcorpora: 08, 20`); their `Repo touchpoints:` and chapter-overview entries gain explicit `[[ccb-*]]` cross-links to the new 20 cards that deepen each topic (e.g., `cb-china-call-redemption-rules` cross-links to `ccb-strong-call-game-theory`). The 2 China-mentioned cards (`cb-conversion-feature-mechanics`, `cb-mandatory-and-exotic-structures`) likewise gain `[[ccb-*]]` cross-links. EDGE-002 target-existence validation catches any broken link.

8. **Manifest scaling + smoke test.** Bump `MIN_CARDS` in `scripts/kb/smoke_manifest_scaling.py` from 214 to `214 + |subcorpus-20-card-count|` (estimate 234-244). Add a Chinese-CB-required FTS5 predicate bundle (10 predicates: 可转债, 下修, 强赎, 转股价格, 投资价值, 转债违约, 不赎回承诺, 三线复式, CSRC, A-share) gated by the same median-50ms / hard-200ms SLA.

9. **Cross-agent archival resilience.** Each RLCR round begins with a preflight scan of `deferred_books/`, `.archive/`, and `_corpus_planning/05_source_matrix.md` `eligibility_status` cell (where applicable) for every candidate book currently in `_candidate_anchors.md` or freshly-nominated. Any book moved to `deferred_books/` by another agent between rounds is gracefully dropped from the active set, with the role-map row marked `DEFERRED` and a one-line audit-log entry; the round proceeds without re-litigation.

10. **GT-AC-7 closure gate.** Final cross-vertical Codex review mirrors the v11 Round 9 pattern: closure AC requires Codex sign-off on (a) per-20 role-map ↔ card-set symmetry (SCOPE-001/002/003), (b) per-20 FM006 enum admissions match cited stances exactly, (c) 08↔20 cross-link integrity (EDGE-002), (d) manifest MIN_CARDS bump + smoke-test latency hold, (e) volume HTML rebuilds byte-identical from clean state, (f) no unresolved deferrals to 06 / 11 / 18 / 19 remain.

**Affected components:**
- New: `.claude/knowledge/20_chinese_convertible_bonds/` (full vertical artifact set) + `volumes/cn-cb-volume-draft.md` + `.claude/skills/understanding-chinese-convertible-bonds/SKILL.md` + `_corpus_planning/09_subcorpus_20_stance_vocabulary.md`.
- Extended: `_corpus_planning/02_recommended_books.md` (enum), `_corpus_planning/05_source_matrix.md` (new Subcorpus 20 section + dual-subcorpus extension on row 208), `scripts/kb/lint_cards.py` + `scripts/kb/build_manifest.py` (per-20 FM006 branch), `scripts/kb/smoke_manifest_scaling.py` (MIN_CARDS + predicates), `CLAUDE.md` topic-area table, top-level `README.md`, the 5 existing 08 cards with China content (cross-link addition only — bodies unchanged).
- Untouched: the closed 24 cards' authored content, the 24 cards' Primary raw source citations, the 10 other closed verticals.

### Objective Evidence

- `/home/jakeshea/CFA_reading/20_Chinese_Convertible_Bonds_Research/_candidate_anchors.md` exists (9.9 KB, created 2026-05-18 21:23 by another agent post-Codex review) enumerating 4 acquisition actions across sell-side research (CICC, CITIC, Huatai, GF, Guotai Junan, Haitong, Industrial Securities), exchange rules (CSRC, SSE, SZSE, CSDC), offshore CB (HKEX), and academic dissertations (CNKI search strategy).
- `/home/jakeshea/CFA_reading/deferred_books/README.md` lines 42-46: "`20_Chinese_Convertible_Bonds_Research/` — NEW top-level folder for the Chinese CB research pack (sell-side annual CB reports, CSRC / SSE / SZSE rules, CSDC settlement docs, HKEX listing rules, 安道全 3e 2023 update check, academic dissertations on 可转债定价)." — explicit documentation that 20 is a peer, not deferred.
- `/home/jakeshea/CFA_reading/_corpus_planning/add_on_book_list_2026-05-18.md` lines 3, 18-39: documents the 2026-05-18 CB-focus pivot with a 3-agent + 2-Codex review process; line 38: "**20 Chinese Convertible Bonds Research** | **NEW (post-pivot)** | **NEW** top-level."
- `.humanize/codex-cb-relevance-review/round-2-codex-output.md` (cited in `_candidate_anchors.md` line 5): "Codex review verdict: AGREE_WITH_CHANGES_APPLIED (CB-Relevance Round 2, 2026-05-18)" — agent consensus on subcorpus-20-as-peer.
- `_corpus_planning/02_recommended_books.md` line 31: "A future expansion may split this enum further; any change requires bumping the `schema_version` on every card." — enum extension from 17 to 20 is explicitly contemplated by the project's own planning policy.
- `_corpus_planning/05_source_matrix.md` rows 210 (CFA combined PDF), 214 (Crepey-Bielecki-Brigo), 217 (CFA notes OCR), 222 (Hart+Mas-Colell): all carry multi-subcorpus values in `subcorpora:` — the dual-subcorpus extension pattern for row 208 (安道全 2014) is a direct precedent reuse, not a schema break.
- `scripts/kb/lint_cards.py` lines 1032-1078 (per-02), 1079-1134 (per-11), 1135-1234 (per-10 v12), 1302-1334 (per-08): four reference implementations of per-subcorpus FM006 branches at ~30-60 LOC each. Per-20 branch follows the same template with no new code patterns.
- `scripts/kb/build_manifest.py` (736 LOC): mirrors lint_cards.py per-subcorpus branches for defense-in-depth — per-20 extension is parallel additions in two files, no API surface change.
- `scripts/kb/smoke_manifest_scaling.py` lines 96-97: `MIN_CARDS = 214` with required-predicate bundles; the file history (66→114→136→151→167→192→214) confirms bump-per-closure is routine.
- `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` lines 42-46 + 347-359: Chapter 6 ("Chinese-Market Practice") with Section 6.4 (Onshore Distressed-CB Practice) explicitly marked out-of-scope at v1 closure — direct evidence that 08 acknowledged but deferred the gaps the new subcorpus 20 will close.
- `STATUS.md` (full file): documents 10 closed verticals (01, 02, 03, 05, 06, 07, 08, 09, 11, 17 = 219 cards) all following the identical per-vertical pipeline (matrix → dependency-order → role-map → style-guide → cards → chapter-overviews → volume → SKILL → manifest), proving the pipeline is subcorpus-agnostic and replicable for a new 20.
- `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` (8.5 KB): documents the per-08 FM006 vocabulary finalization at closure — direct template for `_corpus_planning/09_subcorpus_20_stance_vocabulary.md`.
- `.claude/skills/understanding-convertible-bonds/SKILL.md`: existing specialty router; trigger keywords currently include `可转债` and `安道全` — these will be migrated to the new `understanding-chinese-convertible-bonds` router to disambiguate routing.
- `Convertible_Bonds/targeted_books_Chinese/` on-disk inventory (4 files): 安道全 2014 2ed PDF (audit OK), 安道全 2023 3ed PDF (audit pending), 攻守 EPUB (DEC-2 blacklisted), 攻守 PDF (audit + pagination-stability pending) — already-physical source pool for subcorpus 20.
- `.humanize/codex-add-on-book-review/round-1-prompt.md` through `round-4-*.md`: four prior Codex rounds (May 2026) executing book-nomination discovery for empty verticals — direct precedent for the RLCR discovery lane carved out below.
- `rm-portfolio-xva-aggregation.md` (subcorpus 11): cross-links to `fi-counterparty-risk-cva` (06) and `pm-tracking-error-and-active-risk` (09) — proven `[[card-name]]` cross-link syntax for 20↔08 bridges.

### Known Risks

- **Enum + schema_version bump on 219 existing cards.** Adding `20: chinese_convertible_bonds` to the canonical enum requires incrementing `schema_version` on every card already in the 10 closed verticals. Operationally straightforward (mechanical sed-pass), but blocks any user with local card modifications until they re-sync. Mitigation: gen-plan AC pairs the bump with a single-commit batch update + immediate manifest rebuild.
- **Matrix row authority conflict on 安道全 2014 row 208.** The 3 existing 08 China-primary cards cite row 208 with `subcorpora: 08`. Extending to `subcorpora: 08, 20` is unambiguous (it admits both verticals), but a 20 card that wants to cite 安道全 2014 must declare `primary-anduquan` stance, which is currently in the per-08 FM006 branch only. Mitigation: the per-20 FM006 branch admits `primary-anduquan` from inception, mirroring the multi-vertical admission pattern of `primary-cfa` across 8 verticals.
- **FTS5 MIN_CARDS staging.** Bumping `MIN_CARDS = 214` → `234` rejects any manifest snapshot with 215-233 cards during authoring. Mitigation: gen-plan AC orders card-authoring batches so the bump fires only after the final batch lands, OR temporarily admits a `--allow-staging` flag scoped to the active plan; the gate is restored at closure.
- **Deferred-books / repo-root visual confusion.** With `deferred_books/` (8 deferred subdirs: 04, 12-16, 18, 19) alongside the live `20_Chinese_Convertible_Bonds_Research/` at the repo root, future agents or readers may mistakenly equate "new top-level directory" with "deferred". Mitigation: the gen-plan AC explicitly updates `CLAUDE.md` topic-area table to include row 20 with display name "Chinese Convertible Bonds Research" and a one-line scope note, and `README.md`'s status banner to mention v13 (or whichever version-family) closure of subcorpus 20.
- **FM006 stance namespace pollution into other verticals.** Admitting `primary-anduquan-3ed`, `primary-csrc`, `primary-sell-side`, etc., to the global `ALLOWED_SOURCE_STANCE` set could allow these stances on cards from unrelated verticals if the per-subcorpus branches are misconfigured. Mitigation: the per-20 branch is the only branch admitting these stances; the per-08 / per-11 / per-06 branches are unchanged. Defense-in-depth in `build_manifest.py` mirrors the same per-subcorpus admission.
- **Skills routing ambiguity between 08 and 20.** The existing `understanding-convertible-bonds` and the new `understanding-chinese-convertible-bonds` will compete on keywords like `convertible`, `CB`, `parity`, `下修`. Mitigation: the 08 SKILL trigger-keyword list is pruned to remove `可转债` and `安道全` (these route to 20); the 20 SKILL trigger-keyword list adds A-share-specific terms (CSRC, A-share, 强赎博弈, 下修博弈, 三线复式) plus the Chinese-author names (安道全, 饕餮海).
- **Source acquisition uncertainty for new Chinese sources.** Sell-side reports (CICC, CITIC) are subscriber-only; CSRC PDFs may have version-drift on official URLs; CNKI dissertation downloads require institutional credentials. Mitigation: gen-plan AC scopes the v1 closure to "PDFs that pass audit by end-of-round" + defers unacquirable sources to a `future-20` deferral list with explicit re-litigation criteria.

## Alternative Directions Considered

### Alt-1: Source-Tier Cascade (Audit-Gated)

- Gist: Organize the entire research workflow strictly by source-quality tier — drive each candidate book through audit-gated promotion (Tier 1: on-disk OK/GOOD PDFs immediately cite-ready; Tier 2: audit-pending PDFs blocked until verdict; Tier 3: RLCR-nominated sources require Stage A + B audits; Tier 4: non-quotable web leads remain scope-shaping context only). The `tools/audit_pdf_quality.py` verdict drives matrix-row `quotable: yes` activation, with `build_manifest.py:_retraction_check()` (lines 1232-1288) auto-detecting rating downgrades and marking dependent cards `deliverable_ready: false`. CITE-003 (quotable:no → ERROR) and CITE-004 (rating not OK/GOOD → ERROR) gate citation activation at lint time.
- Objective Evidence:
  - `tools/audit_pdf_quality.py` (429 LOC) with `AuditResult` dataclass, verdict enum (SCAN < 50 cpp / POOR < 200 / OK < 800 / GOOD ≥ 800 / ERR / FORMAT_NOT_AUDITABLE), already tested on 12 PDFs/EPUBs in current matrix
  - `_corpus_planning/05_source_matrix.md`: 31 rows with audit_rating + quotable + primary_or_supporting + subcorpora + source_sha256 columns; row 208 (安道全 2014) = `OK 594.4 cpp` quotable, row 209 (攻守 EPUB) = `FORMAT_NOT_AUDITABLE` blacklisted
  - `scripts/kb/lint_cards.py` lines 1368-1396: CITE-003/004 enforcement
  - `scripts/kb/build_manifest.py` lines 1232-1288: `_retraction_check()` production-ready, exit-1 on retraction fire
  - `plans/cfa-quick-read-kb-plan-v10.md` AC-0 + v11 AC-1: source-matrix activation as the first AC in prior verticals
- Why not primary: Source-tier cascade is a cross-cutting concern (it gates every direction), not a competing organizing principle — the Primary subsumes it as Phase 0 Step 1, and Alt-1 collapses into the Primary's audit-gate sub-mechanism without re-architecting anything.

### Alt-2: Delta-Patch The Existing 08 Vertical

- Gist: Treat the closed 24-card 08 vertical as the baseline and emit only the minimal `_phase_0_delta_list.md`-style patch (Section A `existing_card_actions:` with `{NO_CHANGE, UPGRADE_PRIMARY, ADD_SUPPORTING, RETIRE}` enum + Section B `new_cards_proposed:` for genuinely-new topics) needed to incorporate new books. No card is touched and no new card is authored unless it appears in the delta-table. The Chinese-CB depth lands inside 08 (Section 6.4 activation + new Section 6.5+ subsections), preventing a brand-new subcorpus from being created and avoiding the enum + schema_version bump.
- Objective Evidence:
  - `Convertible_Bonds/targeted_books_Chinese/.humanize/ideas/incorporate-two-newly-available-pdf-sour-20260518-153949.md`: pre-existing Phase 0 draft documents the exact Section A / Section B schema
  - `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` lines 42-46 + 347-359: Chapter 6 "Chinese-Market Practice" with Section 6.4 out-of-scope marker — direct slot for activation
  - `scripts/kb/lint_cards.py` SCOPE-001/002/003: role-map ↔ card-set symmetry gates already enforce delta-patch discipline
  - `_corpus_planning/07_subcorpus_08_stance_vocabulary.md`: 7-element per-08 FM006 enum + inventory-exact doctrine
  - v11 Round 9 AC-20 Phase A/B precedent in STATUS.md: 5 substantive content-card future-11 deferrals rewritten with rm-* cross-links following Codex arbitration — direct precedent for delta-classification-before-authoring
- Why not primary: Contradicts the on-disk reality — `20_Chinese_Convertible_Bonds_Research/` exists by Codex-ratified agent consensus (CB-Relevance Review AGREE_WITH_CHANGES_APPLIED), the `_candidate_anchors.md` already enumerates a 30+ card-equivalent acquisition pool, and over-stuffing 08 with 25-30 new cards would defeat the 08 vertical's Western/quant-theoretic mechanics focus.

### Alt-3: Topic-Gap-Driven Backward Authoring

- Gist: Start from the 9 explicitly-enumerated conspicuous Chinese-CB topic gaps (distressed CB workouts, conversion-ratio protection beyond 下修, share-pledge-triggered conversion, CSRC filing/disclosure timing, HK/SG offshore comparison, T+0 + short-borrow on arbitrage, post-2014 default case studies, 强赎博弈 game theory, 下修博弈 game theory) and design the card-set FIRST as a topic dependency graph, then identify which books (existing on-disk, to-be-fetched, RLCR-discovered) cover each card. Books are means to topics, not ends — this organizes the work by content need rather than by source supply.
- Objective Evidence:
  - `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` Section 6.4 out-of-scope marker confirms the gap inventory is real
  - `.claude/knowledge/02_economics/_source_role_map.md` lines 68-70: "Coverage verdict" + "Reason" columns documenting per-topic source-adequacy — direct template for gap-driven role-map design
  - v10 Economics precedent: `ec-commodity-price-forecasting` was authored specifically to close a `future-02` deferral from 05 equity, proving topic-gap-driven authoring can introduce single cards in one vertical to discharge cross-vertical deferrals
  - v10 Economics idea draft documents "micro and macro are textbook-disjoint" topic-FIRST decomposition — established pattern for topic-cluster batches
  - `scripts/kb/lint_cards.py` DEP-* family: dependency-edge validation enforces topic-graph-first design
- Why not primary: Excellent content-design discipline, but it is a sub-mechanism of how cards are authored — it does not answer the WHERE-do-cards-live question (08 extension vs. peer subcorpus 20) which the on-disk evidence already settles. Folds cleanly into the Primary as the content-design phase of subcorpus 20 authoring.

### Alt-4: RLCR Discovery-First Nomination

- Gist: Front-load Codex/Gemini new-book nomination as the FIRST workflow phase (M0) — produce the universe of relevant Chinese-CB sources (academic theses from PBC School of Finance / Tsinghua PBCSF, CICC / Huatai / Industrial Securities sell-side research, CSRC / SSE / SZSE / CSDC regulatory PDFs, market-microstructure papers on Shanghai/Shenzhen CB trading) BEFORE any audit or card authoring. Nominations land in a timestamped `.humanize/discovery_rounds/chinese-cb-books-round-<N>-codex-<date>.md` artifact; the audit/triage/cite cascade then runs on the combined "existing + nominated" universe. Discovery is a first-class workflow component, not a sidecar reaction.
- Objective Evidence:
  - `.humanize/codex-add-on-book-review/` (4 prior Codex rounds, May 2026): completed book-nomination discovery for empty verticals with the exact same shape (nominations → candidate_anchors structure → disposition table)
  - `20_Chinese_Convertible_Bonds_Research/_candidate_anchors.md` (9.9 KB): already-populated output of one such round; serves as the discovery-output template
  - `.claude/memory/snapshot/workflow_humanize.md`: RLCR workflow with gen-idea / gen-plan / start-rlcr-loop sequence — M0 nomination fits cleanly as a pre-RLCR phase or as Round 0
  - `_corpus_planning/nonquotable_web_source_leads_20260503.md` (15.7 KB): structured lead inventory by category with Lead ID / Topic / URL — template for nomination-stage capture
  - `humanize:ask-codex` + `humanize:ask-gemini` skills available; Gemini's web-research adds fresh discovery for post-2024 sources
  - v11 Round 9 plan documents AC-1 "M0 source-policy lock and matrix preflight" — pre-RLCR M0 cadence is established
- Why not primary: It is a phase of the workflow, not the destination architecture. Folds into the Primary as M0 (Discovery Round 0) of subcorpus 20 authoring, AND is carved out as a FIRST-CLASS workflow component in the Synthesis (per the user's explicit ask).

### Alt-5: Cross-Vertical Co-Author (08+11+06)

- Gist: Assume from day one that Chinese-CB research will produce content spanning multiple subcorpora — 08 (CB mechanics), 11 (operational/credit-risk from CB events post-2014, default cohorts, restructuring under CSRC rules), 06 (FI credit migration of CB issuers, recovery rates on subordinated convertibles) — and plan tri- or tetra-vertical card authoring with explicit `target_subcorpus ∈ {08, 11, 06, 08+11, 08+06, 11+06, 08+11+06}` per delta-row + extensive `[[cross-link]]` use. Prevents over-stuffing any single vertical and surfaces cross-vertical scope decisions as first-class delta-table attributes.
- Objective Evidence:
  - v11 Round 9 AC-20 Phase A/B (STATUS.md lines 237-238): 5 substantive content-card `future-11` deferrals from 05 equity rewritten with concrete `rm-*` cross-links following Codex arbitration; ~30 infrastructure references rewritten across `_style_guide.md` / `_dependency_order.md` / `_source_role_map.md` / SKILL files
  - `_corpus_planning/05_source_matrix.md` rows 210 / 214 / 217 / 222: multi-subcorpus rows already in the matrix
  - `.claude/knowledge/11_risk_management/rm-portfolio-xva-aggregation.md`: cross-links to 06 (`fi-counterparty-risk-cva`) and 09 (`pm-tracking-error-and-active-risk`) — proven `[[card-name]]` cross-link syntax
  - `scripts/kb/lint_cards.py` EDGE-002: target-existence validation on cross-links
  - v10 Economics: `ec-commodity-price-forecasting` cross-vertical deferral closure precedent
- Why not primary: It is a delta-table column / cross-link policy, not a top-level architecture choice. Folds into the Primary as the `target_subcorpus` column on subcorpus 20's delta-rows (admitting `{20, 20+08, 20+11, 20+06, 20+11+06}`) plus the cross-link policy already documented in the Primary's design step 7.

## Synthesis Notes

The five alternatives compose into the Primary without conflict, each occupying a distinct phase or layer of the subcorpus 20 authoring workflow. **Alt-4 (RLCR Discovery-First Nomination) is carved out as a first-class workflow component, not an afterthought**: it runs as Discovery Round M0 BEFORE any card-authoring round begins, using `humanize:ask-codex` + `humanize:ask-gemini` to nominate (a) academic dissertations from PBC School of Finance / Tsinghua PBCSF / CNKI, (b) sell-side annual Chinese-CB strategy research from the 7 institutions enumerated in `_candidate_anchors.md`, (c) exchange/regulator primary PDFs (CSRC / SSE / SZSE / CSDC / HKEX), and (d) market-microstructure papers on SSE/SZSE CB trading published 2020-2026; each nomination lands in a timestamped `.humanize/discovery_rounds/chinese-cb-books-round-<N>-<codex|gemini>-<date>.md` artifact, then enters the audit gate (Alt-1) for tier promotion. The plan AC explicitly opens this lane for **additional book recommendations beyond the currently-compiled list**, so the RLCR loop can surface and ratify books that no human or earlier agent has yet identified. **Alt-1 (Source-Tier Cascade)** becomes the audit-gate sub-mechanism inside the Primary's Phase 0 Step 1: every nominated or on-disk book passes Stage A (`tools/audit_pdf_quality.py`) and, where applicable, Stage B (pagination-stability for EPUB-derived PDFs) before its matrix row is marked `quotable: yes` and `subcorpora: 20` (or `08, 20` for shared sources). **Alt-2 (Delta-Patch The Existing 08 Vertical)** is preserved in mirror-image form: the Primary still emits a delta-list, but its Section A `existing_card_actions:` rows describe 08↔20 CROSS-LINK additions to the 5 existing 08 cards with China content (not body-text amendments), while Section B `new_cards_proposed:` rows enumerate the 25-30 new `ccb-*` cards in subcorpus 20; Section C `discovered_in_rlcr:` accepts later-discovered books from M0. **Alt-3 (Topic-Gap-Driven Backward Authoring)** is the content-design phase of subcorpus 20: the 9 enumerated gaps become the seed for the per-20 `_dependency_order.md` (chapter-by-chapter card decomposition), with backward-source-discovery driving "which book covers gap X" queries inside the Codex pressure-test step. **Alt-5 (Cross-Vertical Co-Author)** is encoded as the `target_subcorpus` column on Section B / Section C delta-rows, admitting `{20, 20+08, 20+11, 20+06, 20+11+06}`; any row with `target_subcorpus ≠ 20` triggers parallel card authoring in the secondary subcorpus using the v11 AC-20 Phase A/B cross-link pattern, and any operational-risk or credit-migration content that genuinely belongs in 11 lands in 11 (not 20) with a `[[ccb-*]]` cross-link back. The **cross-agent archival resilience** dimension surfaces in every RLCR round's preflight: each round begins by re-scanning `deferred_books/`, `.archive/`, and the source-matrix `eligibility_status` (where set) for every book in the active set; any book moved between rounds is gracefully dropped from Section A / B / C rather than re-litigated, with an audit-log entry. The **GT-AC-7 closure gate** runs at the very end as the cross-vertical Codex review (matching the v11 Round 9 pattern), verifying SCOPE / EDGE / CITE / FM006-COUPLING / TRANS-001/002 integrity across 08 ↔ 11 ↔ 06 ↔ 20 plus byte-identical HTML rebuild. The Primary therefore inherits the discipline of every alternative without forcing a choice between them — the only architectural decision is WHERE the new cards live (subcorpus 20 peer vs. 08 extension), and the on-disk Codex-ratified evidence makes 20 the right answer.

--- Original Design Draft End ---
