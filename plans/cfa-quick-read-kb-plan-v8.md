# CFA Quick-Read KB Plan v8 — Ethics & Professional Standards Vertical Closure (Subcorpus 17)

## Goal Description

Author the eighth Codex-verified-complete vertical of the CFA Level 1 quick-read series: subcorpus 17 (Ethics & Professional Standards). Follow the proven v7 prototype methodology adapted for prose-heavy ethics content. Target a hard 16-card upper bound (user-locked at DEC-2) — 5 cards in Batch 0 + 6 in Batch 1 + 5 in Batch 2 — anchored primarily on CFA L1 2022 Vol.6 Readings 56-60 (Vol.6, NOT Vol.1; this was a critical correction from candidate plan v1 where Codex verified the combined PDF's TOC places Ethics in Vol.6 Study Session 19 starting around printed Vol.6 p.255) with secondary anchors on the 3 ethics-mapped notes from `notes/CFA_note_2.ocr.pdf` pp.115-117 (used as supporting case-application cards, not normative authority). Schema decision (DEC-1, locked): broaden `17_cross_cutting` semantics to admit Ethics + Cross-Cutting synthesis without renaming the directory. Closure includes a standalone 4-chapter ethics volume + `understanding-ethics-and-professional-standards` skill router + TRANS-001 backing-card-link coverage + new 17 FM006 linter branch (admits `primary-cfa` + `primary-cfa-notes` only) + extension of CFA L1 combined-PDF matrix row to authorize subcorpus 17 + two-stage doc-drift repair (preflight stage promotes README/STATUS from "six verticals / 138 cards" to "seven verticals / 151 cards"; final-close stage promotes to "eight verticals / 167 cards") + INDEX.md promotion to eight closed verticals + full 15-gate stack green + final cross-vertical Codex AGREE/COMPLETE review against the post-closure 167-card manifest. GIPS scope (DEC-4, locked): Reading 59 claim-compliance basics only; attribution and composite-construction depth remain deferred to future-15 (Performance & Attribution). PDF currency (DEC-3, locked): cite the matrix-registered 2022 combined PDF as the sole quotable anchor; the volume preamble carries an explicit drift note that the 2026 CFA L1 syllabus may update minor Standards points and that exam-takers should verify against CFA Institute's current Code & Standards Handbook. Basename prefix (DEC-7, locked): `cc-*` for all 16 cards, preserving compatibility with `scripts/kb/build_html_volumes.py` filename-prefix recognition and the existing `_cfa_note_2_chapter_ledger.md` mapping.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-0: Preflight cleanup, schema decision commit, matrix authorization extension, two-stage doc-repair stage-1, and new 17 FM006 linter branch land in a single preflight commit before any card authoring begins.
  - Positive Tests (expected to PASS):
    - `_corpus_planning/05_source_matrix.md` line 168's `subcorpora` cell for the `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` row reads `01, 03, 05, 06, 07, 08, 09, 17` (was `01, 03, 05, 06, 07, 08, 09`); `scripts/kb/check_source_matrix.py` exits 0.
    - `README.md` lines 8 and 11 read "seven Codex-verified-complete verticals" and "151 cards in the aggregate FTS5 manifest" (preflight stage-1; final stage-2 in AC-13 updates to "eight" / "167 cards").
    - `STATUS.md` lines 4, 10, and 173 are updated to "seven" / "151 cards" in stage-1.
    - `CLAUDE.md` topic-enum row 17 reads `cross_cutting` with semantic scope clarified to "Ethics & Professional Standards + cross-cutting synthesis cards" (or equivalent broadened language); `_corpus_planning/02_recommended_books.md` row 17 mirrors the broadened semantics; `.claude/knowledge/INDEX.md` "multi-topic synthesis cards only" prose is replaced.
    - `scripts/kb/lint_cards.py` has a new per-17 FM006 branch inserted after the per-01 branch (after line 743 of the v7 baseline) admitting `{primary-cfa, primary-cfa-notes}` and rejecting legacy stances `{theoretical, practitioner, mixed}`, v3 stances `{primary-cochrane, primary-pedersen, supporting-only}`, v4 stance `{primary-damodaran}`, v5 stance `{primary-penman}`. `scripts/kb/build_manifest.py` mirrors the same branch (defense-in-depth, paralleling its existing per-subcorpus enforcement).
    - `scripts/kb/tests/test_lint_cards.py` has new 17 FM006 fixtures covering admission of `primary-cfa` / `primary-cfa-notes` and rejection of every other stance.
    - No `cc-*` card file exists under `.claude/knowledge/17_cross_cutting/` before this commit lands.
  - Negative Tests (expected to FAIL):
    - A 17 card with `Source Stance: practitioner` (or any non-admissible value) is rejected by `scripts/kb/lint_cards.py --check-frontmatter` with diagnostic code FM006.
    - A trial 17 card citing `Vol.6/pp.255-284` against the CFA L1 combined PDF row is rejected by `CITE-012` if the matrix row's `subcorpora` cell does not include `17`.
    - A commit landing a `cc-*` card under `.claude/knowledge/17_cross_cutting/` without the matrix extension having landed first is rejected at review (preflight-before-content gating).

- AC-1: Vol.6 ethics source-span audit + per-card `_source_role_map.md` with exact printed page ranges.
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/17_cross_cutting/_source_role_map.md` opens with a Reading-level span table for Vol.6: Reading 56 pp.255-284, Reading 57 pp.285-304, Reading 58 pp.305-490, Reading 59 pp.491-498, Reading 60 pp.499-532 (empirically re-verified via `pdftotext` against the combined PDF; if printed Vol.6 page numbers do not map cleanly to Readings, the row also records the combined-PDF internal offset and running-header evidence as fallback per Codex's Round 1 protocol).
    - The map has 16 per-card rows (one per planned `cc-*` basename) recording: basename, primary Vol.6 span narrower than its Reading band (e.g., `Vol.6/pp.291-298` for `cc-standard-i-c-misrepresentation`), notes span if any (e.g., `notes/CFA_note_2.ocr.pdf pp.115-116` for `cc-material-info-and-dissemination-delay`), Source Stance ∈ {`primary-cfa`, `primary-cfa-notes`}, source-marker ∈ {`REQUIRES`, `RECOMMENDS`, `PERMITS`, `PROHIBITS`, `APPLIES`, `ASSERTS`}, coverage verdict ∈ {`sufficient`, `thin-defer`, `collapse-into:<other>`}, and a one-sentence reason.
    - Every normative Standards card (Batches 0-2, excluding the 1 case card) has `Source Stance: primary-cfa` and a `Primary raw source:` Vol.6/pp.* span; the 1 notes-anchored case card (`cc-material-info-and-dissemination-delay`) has `Source Stance: primary-cfa-notes` with a `Supporting sources:` Vol.6/pp.* span back to the governing Standard II.A.
  - Negative Tests (expected to FAIL):
    - A row whose primary span is a broad Reading band (e.g., `Vol.6/pp.255-284` for `cc-standard-i-a-b-knowledge-of-law-and-independence`) without per-card narrowing is rejected at review unless DEC-2 explicit-accept is recorded inline.
    - A normative Standards card declaring `Source Stance: primary-cfa-notes` (treating handwritten notes as the controlling authority) is rejected.
    - A row missing the source-marker is rejected.
    - A trial card citing Vol.1 ethics (the original draft's mistaken anchor) is rejected by mapping the cite-span against the matrix-confirmed Vol.6 location.

- AC-2: 17 style guide authored extending the common guide.
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/17_cross_cutting/_style_guide.md` exists, declares `Extends: ../_style_guide_common.md`, and codifies: (a) Standards-vs-guidance-vs-recommended-procedure distinction (one card cannot blur normative requirement + CFA guidance + recommended procedure unless the distinction is diagrammed); (b) case-answer discipline (state violated Standard, why conduct triggers it, why adjacent Standards are not the controlling issue); (c) OCR/Chinese-fragment provenance rule (handwritten note fragments are secondary memory aids; they may anchor case-application cards as `primary-cfa-notes` only when the card is explicitly application-flavored, never for Standards doctrine); (d) ethics source-marker convention (`REQUIRES`, `RECOMMENDS`, `PERMITS`, `PROHIBITS`, `APPLIES`, with `ASSERTS` reserved for non-normative background); (e) full-path body citation phrasing.
    - `scripts/kb/lint_cards.py --check-style-guide` exits 0 against the new guide.
  - Negative Tests (expected to FAIL):
    - A card body that quotes CFA-recommended-procedure language as though it were a mandatory Standard is flagged.
    - A card stating "the source PROVES that …" for an ethics doctrine claim is rejected at Codex calibration; the math-flavored `PROVES`/`ASSERTS`/`APPLIES` set introduced by candidate plan v1 was explicitly rejected by Codex Round 1.

- AC-3: `_diagram_primitives.md` with 6 ethics primitives authored before Batch-0 card drafting.
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/17_cross_cutting/_diagram_primitives.md` declares 6 primitives: `ethics-standards-hierarchy`, `ethics-applicability-decision-gate`, `ethics-conflict-of-interest-flow`, `ethics-material-nonpublic-info-gate`, `ethics-gips-compliance-flow`, `ethics-action-response-tree`. Each registry header is `<!-- primitive: <name> -->` (no `source:` suffix in the registry file).
    - PRIM-001 (≤80 columns), PRIM-002 (SHA256 drift), PRIM-005 (no name collision across subcorpora — none of the 6 names appear in other subcorpora's primitive registries), PRIM-006 (no banned language) all pass.
    - At least 4 of the 6 primitives are instantiated in card bodies across Batches 0-2 using the form `<!-- primitive: <name> source: _diagram_primitives.md -->`; `ethics-material-nonpublic-info-gate` is mandatorily instantiated by `cc-standard-ii-a-material-nonpublic`; `ethics-gips-compliance-flow` is mandatorily instantiated by `cc-gips-claim-compliance-basics`.
  - Negative Tests (expected to FAIL):
    - A primitive whose registry line exceeds 80 columns is rejected by PRIM-001.
    - A primitive name that collides with any name in 06/07/08/09/05/03/01's `_diagram_primitives.md` is rejected by PRIM-005.
    - A primitive containing a worked numeric example (e.g., a GIPS return computation) is rejected by NUM-001 / NUM-002 surfaces (Critical Rule 1).
    - The registry file with fewer than 6 primitives is rejected.

- AC-4: Batch 0 (Foundations) — 5 cards authored, DAG-incremented, and Codex-calibrated.
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/17_cross_cutting/cc-ethics-and-trust.md`, `cc-code-of-ethics.md`, `cc-standard-i-a-b-knowledge-of-law-and-independence.md`, `cc-standard-i-c-misrepresentation.md`, `cc-standard-i-d-misconduct.md` exist with `deliverable_ready: true`, instantiate at least one primitive each from AC-3, cite spans matching their `_source_role_map.md` rows, and pass the full lint stack (FM, CITE, EPUB, NUM, SEC, DENS, SKILL, EDGE, DEP, PRIM, STYLE).
    - A Codex calibration request returns AGREE or AGREE_WITH_CHANGES_APPLIED on tone, ethics-marker discipline (REQUIRES/RECOMMENDS/PERMITS/PROHIBITS/APPLIES), and citation density before any Batch-1 authoring begins.
    - `_dependency_order.md` is updated in the same commit batch as each card's authoring (DEP-005 symmetry maintained throughout).
  - Negative Tests (expected to FAIL):
    - A Batch-0 card with worked numerical examples is rejected by NUM-001 / NUM-002.
    - A Batch-0 card paraphrasing CFA-recommended-procedure language as a mandatory rule is rejected by the AC-2 style-guide check.
    - Authoring Batch 1 before the Batch-0 calibration verdict is rendered violates the gating order.
    - A commit landing a Batch-0 card without updating `_dependency_order.md` in the same commit batch fails DEP-005 on the next `--check-deps` run.

- AC-5: Batch 1 (Standards II-IV with Standard III split) — 6 cards authored and DAG-incremented.
  - Positive Tests (expected to PASS):
    - `cc-standard-ii-a-material-nonpublic.md`, `cc-standard-ii-b-market-manipulation.md`, `cc-standard-iii-a-b-loyalty-prudence-and-fair-dealing.md`, `cc-standard-iii-c-d-e-suitability-performance-confidentiality.md`, `cc-standard-iv-a-loyalty-to-employer.md`, `cc-standard-iv-b-c-additional-comp-and-responsibilities.md` exist with `deliverable_ready: true`, pass the lint stack, declare `Source Stance: primary-cfa` per the AC-1 map, instantiate ≥1 primitive each, and update `_dependency_order.md` in lockstep with each card landing.
    - Codex calibration reaches AGREE or AGREE_WITH_CHANGES_APPLIED on Batch 1 before Batch-2 authoring begins.
    - `cc-standard-iii-a-b-loyalty-prudence-and-fair-dealing.md` covers Standard III.A (Loyalty, Prudence, and Care) + Standard III.B (Fair Dealing); `cc-standard-iii-c-d-e-suitability-performance-confidentiality.md` covers Standard III.C (Suitability) + Standard III.D (Performance Presentation) + Standard III.E (Preservation of Confidentiality).
    - `cc-standard-iv-b-c-additional-comp-and-responsibilities.md` covers Standard IV.B (Additional Compensation Arrangements) + Standard IV.C (Responsibilities of Supervisors), with the two sub-standards visually distinguished in the diagram or table per Codex Round 2 guidance.
  - Negative Tests (expected to FAIL):
    - A card whose declared stance contradicts its AC-1 source-role-map row is rejected by review.
    - A consolidated card that blurs the IV.B and IV.C distinction without an explicit table or hierarchy primitive is flagged at Codex calibration.
    - A card commit landing without a paired `_dependency_order.md` update fails DEP-005.

- AC-6: Batch 2 (Standards V-VII + GIPS basics + 1 notes-anchored application case card) — 5 cards authored and DAG-incremented.
  - Positive Tests (expected to PASS):
    - `cc-standard-v-investment-analysis-diligence.md` (consolidating Standard V.A Diligence and Reasonable Basis + V.B Communication with Clients and Prospective Clients + V.C Record Retention), `cc-standard-vi-conflicts-of-interest.md` (consolidating Standard VI.A Disclosure of Conflicts + VI.B Priority of Transactions + VI.C Referral Fees), `cc-standard-vii-responsibilities-as-cfa-institute-member-or-candidate.md` (whose card title and frontmatter use the exact CFA label "Responsibilities as a CFA Institute Member or CFA Candidate", per Codex Round 1 correction; the original draft / candidate v1 label "Issuer Reflection" was wrong), `cc-gips-claim-compliance-basics.md` (Reading 59 only; the body explicitly scopes "claim-compliance basics" and defers attribution / composite construction depth to future-15 per DEC-4), and `cc-material-info-and-dissemination-delay.md` (Ghosh fact pattern from `notes/CFA_note_2.ocr.pdf` pp.115-116; declared `Source Stance: primary-cfa-notes` with a `Supporting sources:` Vol.6/pp.* span back to Standard II.A; framed as a case-application card, not a Standard re-statement) all exist with `deliverable_ready: true` and pass the lint stack.
    - `cc-gips-claim-compliance-basics.md`'s `Out of scope:` field explicitly names "attribution methodology (future-15)", "composite construction depth (future-15)", and "performance presentation worked-number drill (CR1)".
  - Negative Tests (expected to FAIL):
    - `cc-gips-claim-compliance-basics.md` containing a worked GIPS return computation is rejected by NUM-001 (CR1).
    - `cc-standard-vii-responsibilities-as-cfa-institute-member-or-candidate.md` whose title or frontmatter still uses "Issuer Reflection" (candidate v1's mislabel) is rejected at review.
    - `cc-material-info-and-dissemination-delay.md` declaring `Source Stance: primary-cfa` (treating notes as the controlling authority) is rejected.
    - A Batch-2 commit pushing the authored card count above 16 (e.g., adding `cc-pension-trustee-advisory-ethics.md` as a 17th card) is rejected: the binding 16-card cap requires that any additional notes case card displace a Standards card via consolidation, not add above the cap.

- AC-7: `_dependency_order.md` reaches final declared state covering every authored card.
  - Positive Tests (expected to PASS):
    - Every `cc-*.md` file on disk has a corresponding `- card: <name>.md` declaration in `.claude/knowledge/17_cross_cutting/_dependency_order.md`.
    - Every prerequisite edge points to a card that exists.
    - The DAG is acyclic (`scripts/kb/lint_cards.py --check-deps` exits 0); DEP-001..005 all green.
    - The DAG records the batch ordering as ranges (Batch 0 = 5 cards, Batch 1 = 6 cards, Batch 2 = 5 cards) with the foundation-before-Standards ordering documented.
  - Negative Tests (expected to FAIL):
    - A declared card whose file does not exist is rejected by DEP-004.
    - An undeclared card file (orphan) is rejected by DEP-005.
    - A prerequisite cycle is rejected by DEP-001.

- AC-8: `understanding-ethics-and-professional-standards` skill router authored.
  - Positive Tests (expected to PASS):
    - `.claude/skills/understanding-ethics-and-professional-standards/SKILL.md` exists with trigger keywords covering: ethics, standards, fiduciary, conflict, materiality, GIPS, compliance, loyalty, suitability, misrepresentation, nonpublic, fair dealing, confidentiality, integrity, Code of Ethics, professional standards, CFA Institute Member, candidate responsibilities.
    - The router lists every authored 17 card with a one-line description, cross-references downstream skills `navigating-cfa-kb` (meta-router), `understanding-portfolio-management-and-asset-pricing` (for fiduciary / IPS / performance-ratio cross-links), and `understanding-equity-valuation` (for valuation-diligence cross-links).
    - `scripts/kb/lint_cards.py --check-skills` exits 0.
  - Negative Tests (expected to FAIL):
    - A SKILL.md missing a card listed in `_dependency_order.md` is rejected by `--check-skills` with SKILL-001.
    - A SKILL.md listing a card that is not in `_dependency_order.md` is rejected with SKILL-002.

- AC-9: Standalone ethics volume — outline + draft + `_chapter_overviews.md` with backing-card-link coverage and 16-card H3 consistency.
  - Positive Tests (expected to PASS):
    - `volumes/cfa-quick-read-ethics-volume-outline.md` exists with 4 chapters: Chapter 1 "Ethics & Trust + Code of Ethics" (2 cards), Chapter 2 "Standard I (Professionalism) and Standard II (Integrity of Capital Markets)" (5 cards), Chapter 3 "Standard III (Duties to Clients) and Standard IV (Duties to Employers)" (4 cards), Chapter 4 "Standards V-VII + GIPS Basics + Application Cases" (5 cards). H3 count per chapter = 2/5/4/5 = 16; the outline passes `scripts/kb/lint_cards.py --check-outline` and `--check-outline-topological`.
    - `volumes/ethics-volume-draft.md` exists with 4 chapters whose H3 subsection count equals 16 (matches authored card count) and follows the `_dependency_order.md` chapter slicing 1:1; each chapter lead carries a `[Backing card](../.claude/knowledge/17_cross_cutting/_chapter_overviews.md#chapter-N-overview)` link.
    - The volume preamble carries the DEC-3 drift note: "Anchored on CFA L1 2022 curriculum (Vol.6 Readings 56-60); CFA Institute's 2026 syllabus may apply minor Standards updates — verify against the current Code of Ethics and Standards of Professional Conduct Handbook before exam."
    - `.claude/knowledge/17_cross_cutting/_chapter_overviews.md` exists with 4 per-chapter sections covering every authored 17 card 1:1 by topic-paragraph correspondence (TRANS-001 per-card identity coverage).
    - `scripts/kb/lint_cards.py --check-document volumes/ethics-volume-draft.md --strict` passes (TRANS-001 green, no `[UNCITED — verify]` warnings).
    - `scripts/kb/check_volume_citations.py volumes/ethics-volume-draft.md` exits 0.
  - Negative Tests (expected to FAIL):
    - A chapter lead missing a backing-card link is rejected by TRANS-001.
    - A `_chapter_overviews.md` section omitting an authored 17 card basename triggers TRANS-001 per-card identity coverage failure.
    - An H3 subsection count that does not equal 16 (or whichever DEC-2-locked card-count is in effect) is rejected at review.
    - `>11` chapters in the draft triggers `VOL-002`.
    - Any `[UNCITED — verify]` warning blocks the `--strict` gate.
    - A volume draft missing the DEC-3 drift note in its preamble is flagged at Codex final review.

- AC-10: Manifest scaling smoke test extended to the measured post-closure card count with ethics-required predicates.
  - Positive Tests (expected to PASS):
    - `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS` is updated from 151 to 167 (151 baseline + 16 new ethics cards). The new value is recorded from actual non-index manifest count, not narrative.
    - The script adds ≥10 ethics-required FTS5 query predicates tested against the actual FTS5 tokenization, each returning at least one 17 card hit: `ethics`, `standards`, `fiduciary`, `GIPS`, `conflict`, `materiality`, `loyalty`, `integrity`, `confidentiality`, `suitability`, `misrepresentation`, `nonpublic`, `fair dealing`. Median latency stays below the DEC-14 50 ms target; hard investigation threshold remains 200 ms.
  - Negative Tests (expected to FAIL):
    - A predicate returning zero hits across all subcorpora is rejected (FTS5 tokenization mismatch).
    - A predicate's median latency >= 200 ms triggers the hard investigation gate.
    - `MIN_CARDS` set to a narrative round number (e.g., 165 or 170) rather than the measured count is rejected.

- AC-11: 15-gate deterministic stack is green at closure.
  - Positive Tests (expected to PASS):
    - `scripts/kb/lint_cards.py` (FM, CITE, EPUB, NUM, SEC, DENS, SKILL, EDGE, DEP, PRIM, STYLE, OUTLINE, TRANS families including the new 17 FM006 branch and TRANS-001 coverage) exits 0.
    - `scripts/kb/build_manifest.py --retraction-check` exits 0; no retraction triggers for the 7 previously-closed subcorpora.
    - `scripts/kb/check_volume_citations.py volumes/ethics-volume-draft.md` exits 0.
    - `scripts/kb/check_source_matrix.py` exits 0.
    - `scripts/kb/smoke_manifest_scaling.py` exits 0 at MIN_CARDS=167.
    - All pytest entry points pass (including new 17 FM006 fixtures and any updated TRANS-001 fixtures).
  - Negative Tests (expected to FAIL):
    - Any single gate exiting non-zero blocks AC-11 closure.
    - A retraction trigger on a 7-previously-closed subcorpus (e.g., SHA mismatch on Damodaran or Penman PDF) blocks closure and surfaces as a regression independent of the ethics work.

- AC-12: `.claude/knowledge/INDEX.md` promotion to eight Codex-verified-complete verticals.
  - Positive Tests (expected to PASS):
    - The INDEX.md status block reads "**Eight Codex-verified-complete verticals**" with subcorpus 17 promoted from `empty | 0` to `complete | 16` and its primary anchor sources listed (`CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6 Readings 56-60 + `notes/CFA_note_2.ocr.pdf` pp.115-117).
    - The card-count total updates from 151 to 167; the Skills row adds `understanding-ethics-and-professional-standards`.
  - Negative Tests (expected to FAIL):
    - INDEX.md still listing 17 as `empty | 0` after closure is rejected.
    - A status-block claim of "Seven Codex-verified-complete verticals" after AC-9 lands is rejected.

- AC-13: Two-stage doc refresh stage-2 — README.md / STATUS.md / CLAUDE.md updated to reflect the post-closure eight-vertical / 167-card state.
  - Positive Tests (expected to PASS):
    - `README.md` lines 8 and 11 read "eight Codex-verified-complete verticals" and "167 cards in the aggregate FTS5 manifest" (was "seven" / "151" after AC-0 stage-1).
    - `STATUS.md` lines 4, 10, and 173 mirror the eight / 167 update; the "What is done" section gains a 17 Ethics paragraph; the "What is not done" section explicitly logs the deferred follow-on plans named in this v8 plan's Synthesis (L1-Coverage-Backfill as plan v9; Risk-Management-Vertical as plan v10; Aggregate-HTML-Book-Bundle as deferred infrastructure plan; broader-PDF-matrix-registration as separate cleanup plan).
    - `CLAUDE.md` "Current state" header block is updated to the eight-vertical state and a brief Ethics methodology note is added (Vol.6 anchor + 17_cross_cutting broadened semantics + cc-* basename convention).
  - Negative Tests (expected to FAIL):
    - Any of README / STATUS / CLAUDE still showing "seven / 151" or "six / 138" after AC-9 closure is rejected.
    - STATUS.md "What is not done" missing the named follow-on plan inventory is flagged at the final cross-vertical review.

- AC-14: Final cross-vertical Codex AGREE/COMPLETE review against the full 167-card manifest.
  - Positive Tests (expected to PASS):
    - A `/humanize:ask-codex` invocation with full 167-card manifest visibility (the request prompt cites the AC-9 outline + draft + `_chapter_overviews.md`, the AC-1 `_source_role_map.md`, the AC-7 `_dependency_order.md`, the AC-8 skill, the AC-10 smoke-test extension, and the AC-13 doc refresh) returns AGREE/COMPLETE or AGREE_WITH_CHANGES_APPLIED with all required changes applied.
    - Scoped findings address: (a) the 16 newly-authored 17 cards, (b) bounded cross-link integrity from 17 to the 09 fiduciary/IPS/performance-ratio cards (Standard III.A loyalty ↔ pm-investment-policy-statement; Standard III.D performance ↔ pm-performance-ratios-definitions; Standard V.A diligence ↔ eq-equity-cost-of-capital-estimation), (c) confirmation that GIPS Reading 59 basics in 17 do not collide with future-15's deferred attribution / composite work, (d) confirmation that the notes-anchored case card does not violate the AC-2 OCR provenance rule.
  - Negative Tests (expected to FAIL):
    - A Codex verdict of DISAGREE on any 17 card without an applied REQUIRED_CHANGE is rejected.
    - A scoped finding on a 7-previously-closed subcorpus (e.g., a regression in 09 caused by 17's new cross-links) surfaced but unaddressed blocks AC-14 closure.

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

The implementation delivers 16 deliverable-ready ethics cards under `.claude/knowledge/17_cross_cutting/` (5 in Batch 0 covering Ethics & Trust + Code + Standard I.A-D; 6 in Batch 1 covering Standard II.A-B + Standard III split into two cards III.A-B and III.C-E + Standard IV.A + Standard IV.B-C consolidated; 5 in Batch 2 covering Standard V + Standard VI + Standard VII with the exact CFA-mandated label + GIPS Reading 59 claim-compliance basics + 1 notes-anchored Ghosh-fact-pattern application case card). It ships the standalone 4-chapter ethics volume (outline + draft + `_chapter_overviews.md` with TRANS-001 coverage and 2/5/4/5 = 16 H3 distribution) under `volumes/`, the `understanding-ethics-and-professional-standards` skill router, the 6-primitive `_diagram_primitives.md` library, the per-card `_source_role_map.md`, the `_dependency_order.md` DAG, the per-17 FM006 linter and manifest-builder branch, the matrix authorization extension for the CFA L1 combined PDF, the two-stage doc-drift repair (preflight 6→7/138→151; final 7→8/151→167), and the INDEX promotion to eight closed verticals. `MIN_CARDS` reaches 167. The final cross-vertical Codex review records AGREE/COMPLETE with at most a small set of OPTIONAL_IMPROVEMENTS.

### Lower Bound (Minimum Acceptable Scope)

The implementation delivers 12 deliverable-ready ethics cards if AC-1 source-span audit verdicts `thin-defer` on three of the planned cards (e.g., further consolidating I.A+B+C+D into 2 cards, III into 1 consolidated card, dropping the notes-anchored case card to defer to a follow-on plan). It ships a 3-chapter ethics volume (e.g., Chapter 1 Foundations + Code [2 cards]; Chapter 2 Standards I-IV [7 cards]; Chapter 3 Standards V-VII + GIPS [3 cards]; H3 distribution adjusts to sum to 12). All gate-stack artifacts (skill router, primitives, source-role map, dependency order, FM006 branch, matrix extension, doc-drift repair stage-1, INDEX promotion, smoke test at `MIN_CARDS = 163`) remain mandatory. The final cross-vertical Codex review still records AGREE or AGREE_WITH_CHANGES_APPLIED. Any reduction below 12 cards is rejected as insufficient closure of the highest-exam-weight CFA L1 topic.

### Allowed Choices

- Can use: standalone 4-chapter ethics volume (default per DEC-6); `cc-*` basename prefix (locked per DEC-7); CFA 2022 combined PDF as the sole quotable anchor with explicit drift preamble (locked per DEC-3); per-17 FM006 stance vocabulary `{primary-cfa, primary-cfa-notes}` (mirror of subcorpus 01's vocabulary); broadened `17_cross_cutting` semantics without directory rename (locked per DEC-1); GIPS Reading 59 claim-compliance basics in 17 (locked per DEC-4); ethics source markers `{REQUIRES, RECOMMENDS, PERMITS, PROHIBITS, APPLIES, ASSERTS}` (locked per Codex Round 1); fallback evidence protocol (combined-PDF internal offset + running-header) when printed Vol.6 page numbers do not map cleanly to Readings; per-batch Codex calibration cadence (Batch 0 → calibration → Batch 1 → calibration → Batch 2 → final review); bounded cross-vertical Repo touchpoints to existing 09 fiduciary / IPS / performance-ratio cards and existing 05 equity-cost-of-capital cards where Standards naturally bridge.
- Cannot use: a schema migration to add `00_ethics` or rename `17` to `17_ethics_and_cross_cutting` (DEC-1 locked); `eth-*` basename prefix (DEC-7 locked — would require an additional tooling AC against `scripts/kb/build_html_volumes.py` prefix recognition); attribution / composite-construction depth (deferred to future-15 per DEC-4); worked numerical GIPS performance calculations (Critical Rule 1); Vol.1 ethics page anchors (matrix-confirmed Vol.6 location overrides the original draft's mistaken Vol.1 assumption); EPUB citations (DEC-2 EPUB-blacklist); the math-flavored source markers `{PROVES, ASSERTS, APPLIES}` from candidate plan v1 (replaced by the ethics-specific marker set per Codex Round 1); a notes-anchored card declared `Source Stance: primary-cfa` (notes cannot anchor Standards doctrine — only application cases); adding cards above the 16-card cap (notes case cards must displace Standards consolidations, not add).

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

The closure proceeds in five milestones following the v7 prototype with ethics-specific adaptations:

1. **Preflight (AC-0)**: A single commit that lands matrix extension + doc-drift stage-1 + per-17 FM006 branch + new test fixtures + `CLAUDE.md` / `02_recommended_books.md` / `INDEX.md` semantic-broadening text. Verifies the gate stack still passes on the 151-card baseline before any 17 card lands.

2. **Foundations (AC-1, AC-2, AC-3)**: Vol.6 ethics source-span audit + per-card `_source_role_map.md` (with empirical re-verification of Reading 56-60 page ranges via `pdftotext` against the combined PDF; Codex Round 1 verified Vol.6 anchors at R56 p.255 / R57 p.285 / R58 p.305 / R59 p.491 / R60 p.499 but AC-1 demands narrower per-card spans). Author the 17 style guide with the Standards-vs-guidance distinction, case-answer discipline, OCR provenance rule, and ethics source-marker set. Author the `_diagram_primitives.md` registry with 6 ethics primitives before any card draft.

3. **Card authoring with calibration gates (AC-4, AC-5, AC-6, AC-7)**: Batch 0 (5 cards) → Codex calibration → Batch 1 (6 cards including Standard III split) → Codex calibration → Batch 2 (5 cards including GIPS Reading 59 basics + 1 notes-anchored Ghosh case). Update `_dependency_order.md` in lockstep with every card landing (DEP-005 symmetry). Each batch terminates with Codex AGREE or AGREE_WITH_CHANGES_APPLIED before the next starts.

4. **Distribution surface (AC-8, AC-9)**: Author `understanding-ethics-and-professional-standards` skill router with broad triggers. Assemble the 4-chapter standalone ethics volume (2/5/4/5 H3 = 16) with `_chapter_overviews.md` backing-card-link coverage; volume preamble carries the DEC-3 currency-drift note.

5. **Closure (AC-10, AC-11, AC-12, AC-13, AC-14)**: Extend `smoke_manifest_scaling.py` to `MIN_CARDS = 167` with ≥10 ethics-required FTS5 predicates. Run the full 15-gate stack green. Promote `INDEX.md` to eight closed verticals. Apply doc-drift stage-2 (README / STATUS / CLAUDE → eight / 167). Final cross-vertical Codex review against the full 167-card manifest with scoped findings on the 16 ethics cards + bounded cross-links + GIPS boundary + OCR provenance.

A notes-anchored case card is included in Batch 2 as a single Ghosh-pattern application example; the second notes case card (`cc-pension-trustee-advisory-ethics`) is intentionally deferred to a follow-on plan to honor the 16-card cap. If AC-1 source-span audit verdicts `thin-defer` on a Standards card, the notes case card may be retained and a Standards card consolidated to reach 12-16 cards — but the cap remains binding.

### Relevant References

- `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v7.md` — most recent closure plan; 14-AC structure with 4-batch sequential gating, the immediate template for v8.
- `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v6.md` — FRA closure plan with TRANS-001 introduction and post-Option-D backing-card-link pattern; AC-9's `_chapter_overviews.md` requirement traces here.
- `/home/jakeshea/CFA_reading/_corpus_planning/05_source_matrix.md` — line 168 (CFA L1 row to extend) and line 175 (notes PDF row, already authorizes 17).
- `/home/jakeshea/CFA_reading/scripts/kb/lint_cards.py` — per-subcorpus FM006 branches (09 lines 603-638, 05 lines 639-669, 03 lines 670-706, 01 lines 707-743); insertion point for new 17 branch is after line 743. TRANS-001 lives at lines 2463-2594. SKILL-001 / SKILL-002 at lines 1631-1639.
- `/home/jakeshea/CFA_reading/scripts/kb/build_manifest.py` — mirrors per-subcorpus stance branches at lines 542-651 for defense-in-depth.
- `/home/jakeshea/CFA_reading/scripts/kb/smoke_manifest_scaling.py` — `MIN_CARDS = 151` (line 98) baseline; update to 167 in AC-10.
- `/home/jakeshea/CFA_reading/.claude/knowledge/INDEX.md` — line 29 (17 row to promote) and lines 12-41 (status text).
- `/home/jakeshea/CFA_reading/.claude/knowledge/_cfa_note_2_chapter_ledger.md` line 51 — 3 ledger-mapped `cc-*` basenames (1 to be used as the Batch-2 case card; 2 deferred to follow-on).
- `/home/jakeshea/CFA_reading/.claude/knowledge/_cfa_note_2_topic_taxonomy.json` — OCR'd topic labels for pp.115-117 (Ghosh material-info case, pension-trustee case, personal-employer obligations).
- `/home/jakeshea/CFA_reading/.claude/knowledge/01_quantitative_methods/_source_role_map.md` — closest precedent for the 17 source-role-map structure (primary-cfa-notes stance + Reading-level span table pattern).
- `/home/jakeshea/CFA_reading/.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` — closest precedent for the 17 `_chapter_overviews.md` shape (4 chapters, per-card identity coverage, TRANS-001-compliant).
- `/home/jakeshea/CFA_reading/.claude/knowledge/08_convertible_bonds/_diagram_primitives.md` — primitive registry-vs-instantiation header convention; 6 primitives at 80-column constraint.
- `/home/jakeshea/CFA_reading/volumes/qm-volume-draft.md` — closest precedent for the 17 ethics volume draft shape (3-chapter standalone with backing-card links; ethics will use 4 chapters).
- `/home/jakeshea/CFA_reading/README.md` lines 8, 11 + `/home/jakeshea/CFA_reading/STATUS.md` lines 4, 10, 173 — exact doc-drift locations to fix at AC-0 (stage-1: → seven/151) and AC-13 (stage-2: → eight/167).
- `/home/jakeshea/CFA_reading/CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` — combined PDF; Vol.6 Study Session 19 contains Readings 56-60 ethics (matrix preamble + Codex Round 1 verification).

## Dependencies and Sequence

### Milestones

1. **Preflight cleanup and authorization (AC-0)**: A single commit lands the matrix extension, doc-drift stage-1, schema-broadening text in CLAUDE / 02_recommended_books / INDEX, the per-17 FM006 branch in lint_cards.py + build_manifest.py, and the new FM006 test fixtures. The gate stack passes on the 151-card baseline immediately after this commit; no 17 content yet exists.
2. **Foundations land before any card body (AC-1, AC-2, AC-3)**:
   - Step A: Author `_source_role_map.md` with the Reading-level Vol.6 span table empirically re-verified, then per-card rows for all 16 planned `cc-*` basenames.
   - Step B: Author `_style_guide.md` codifying the ethics source-marker set + case-answer discipline + OCR provenance rule.
   - Step C: Author `_diagram_primitives.md` with 6 ethics primitives in registry form.
3. **Card authoring with calibration-gated batches (AC-4 → AC-5 → AC-6, with AC-7 incrementing throughout)**:
   - Step A: Batch 0 (5 cards) lands; `_dependency_order.md` updates per card.
   - Step B: Codex calibration on Batch 0; if AGREE_WITH_CHANGES_APPLIED, apply changes before Batch 1.
   - Step C: Batch 1 (6 cards) lands.
   - Step D: Codex calibration on Batch 1.
   - Step E: Batch 2 (5 cards) lands.
   - Step F: `_dependency_order.md` reaches final state; DEP-001..005 all green.
4. **Distribution surface (AC-8, AC-9)**:
   - Step A: Author `understanding-ethics-and-professional-standards` skill router.
   - Step B: Author the standalone 4-chapter ethics volume outline.
   - Step C: Author the volume draft with backing-card links + DEC-3 drift preamble.
   - Step D: Author `_chapter_overviews.md` with TRANS-001 per-card identity coverage.
5. **Closure (AC-10, AC-11, AC-12, AC-13, AC-14)**:
   - Step A: Extend `smoke_manifest_scaling.py` to `MIN_CARDS = 167` with ≥10 ethics predicates.
   - Step B: Run full 15-gate stack; resolve any FAIL to PASS.
   - Step C: Promote `.claude/knowledge/INDEX.md` to eight closed verticals.
   - Step D: Apply doc-drift stage-2 (README / STATUS / CLAUDE → eight / 167).
   - Step E: Submit a full-manifest Codex review request; iterate REQUIRED_CHANGES until AGREE/COMPLETE.

Milestone 2 blocks Milestone 3 (foundations must land before card authoring). Milestone 3's batch ordering is strictly sequential with calibration gates. Milestone 4 follows Milestone 3 (skill + volume need the card roster). Milestone 5 follows Milestone 4 (smoke test + INDEX + doc stage-2 + final Codex review depend on the volume draft and skill router being complete).

## Task Breakdown

Each task carries exactly one routing tag: `coding` (Claude-implemented edits) or `analyze` (Codex consultation via `/humanize:ask-codex`).

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task1 | Preflight commit: extend matrix line-168 row to include 17; update README + STATUS + CLAUDE doc-drift stage-1 (six→seven, 138→151); broaden 17 semantics in CLAUDE + 02_recommended_books + INDEX; insert per-17 FM006 branch in lint_cards.py + build_manifest.py; add 17 FM006 test fixtures | AC-0 | coding | - |
| task2 | Run full 15-gate stack against the 151-card baseline post-preflight; verify no regressions; archive a snapshot of the green stack output | AC-0 | coding | task1 |
| task3 | Author `.claude/knowledge/17_cross_cutting/_source_role_map.md`: Reading-level Vol.6 span table empirically re-verified via `pdftotext` + per-card rows for all 16 planned `cc-*` basenames with stance + source-marker + verdict | AC-1 | coding | task2 |
| task4 | Author `.claude/knowledge/17_cross_cutting/_style_guide.md` extending the common guide with the 5-element ethics-specific stance | AC-2 | coding | task2 |
| task5 | Author `.claude/knowledge/17_cross_cutting/_diagram_primitives.md` with 6 primitives in registry form (no `source:` suffix on registry headers) | AC-3 | coding | task2 |
| task6 | Author Batch 0 (5 cards): cc-ethics-and-trust, cc-code-of-ethics, cc-standard-i-a-b, cc-standard-i-c, cc-standard-i-d; update `_dependency_order.md` per card | AC-4, AC-7 | coding | task3, task4, task5 |
| task7 | Codex calibration request on Batch 0 (style, tone, source-marker discipline, citation density); apply AGREE_WITH_CHANGES_APPLIED corrections | AC-4 | analyze | task6 |
| task8 | Author Batch 1 (6 cards): cc-standard-ii-a, cc-standard-ii-b, cc-standard-iii-a-b, cc-standard-iii-c-d-e, cc-standard-iv-a, cc-standard-iv-b-c; update `_dependency_order.md` per card | AC-5, AC-7 | coding | task7 |
| task9 | Codex calibration request on Batch 1 (Standard III split coherence, IV.B/C distinction discipline); apply corrections | AC-5 | analyze | task8 |
| task10 | Author Batch 2 (5 cards): cc-standard-v, cc-standard-vi, cc-standard-vii (exact CFA label), cc-gips-claim-compliance-basics (R59 only with explicit Out-of-scope), cc-material-info-and-dissemination-delay (Ghosh case, primary-cfa-notes stance with Vol.6 supporting); update `_dependency_order.md` per card | AC-6, AC-7 | coding | task9 |
| task11 | Final lint on `_dependency_order.md`: DEP-001..005 green; orphan and missing-file checks pass | AC-7 | coding | task10 |
| task12 | Author `.claude/skills/understanding-ethics-and-professional-standards/SKILL.md` with triggers + card roster + cross-references | AC-8 | coding | task11 |
| task13 | Author `volumes/cfa-quick-read-ethics-volume-outline.md` (4 chapters with 2/5/4/5 H3 distribution) | AC-9 | coding | task11 |
| task14 | Author `volumes/ethics-volume-draft.md` (full draft with backing-card links + DEC-3 drift preamble) | AC-9 | coding | task13 |
| task15 | Author `.claude/knowledge/17_cross_cutting/_chapter_overviews.md` with TRANS-001 per-card identity coverage for all 16 cards | AC-9 | coding | task14 |
| task16 | Extend `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS` to 167; add ≥10 ethics FTS5 predicates; verify median latencies stay below the DEC-14 50 ms target | AC-10 | coding | task15 |
| task17 | Run full 15-gate stack (lint, manifest, volume citations, source matrix, smoke test, pytest); resolve any FAIL to PASS | AC-11 | coding | task16 |
| task18 | Promote `.claude/knowledge/INDEX.md` status block to eight Codex-verified-complete verticals; update 17 row; update card-count total to 167 | AC-12 | coding | task17 |
| task19 | Apply doc-drift stage-2: README (seven→eight, 151→167), STATUS (same plus "What is done" Ethics paragraph and "What is not done" follow-on-plan inventory), CLAUDE (Current State header + Ethics methodology note) | AC-13 | coding | task18 |
| task20 | Submit a full-manifest Codex review request (167 cards, scoped findings on 16 ethics cards + bounded cross-links to 09 fiduciary/IPS/performance-ratio cards + GIPS boundary + OCR provenance); iterate REQUIRED_CHANGES until AGREE/COMPLETE or AGREE_WITH_CHANGES_APPLIED | AC-14 | analyze | task19 |
| task21 | Apply Codex final-review changes (if any); re-run the 15-gate stack; record the closure verdict and snapshot the green stack output | AC-14 | coding | task20 |

## Claude-Codex Deliberation

### Agreements

- Vol.6 is the right primary anchor for ethics (matrix preamble + Codex Round 1 page-anchor verification: R56 p.255, R57 p.285, R58 p.305, R59 p.491, R60 p.499). The original draft's "Vol.1 Readings 1-6" anchor was wrong and is corrected.
- DEC-1 default of "broaden 17_cross_cutting" is sound: no rename, no schema migration.
- The CFA L1 combined-PDF matrix-row extension to include 17 is required and lands at AC-0.
- A per-17 FM006 branch is the right gate shape, mirrored in both `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`.
- The standalone 4-chapter ethics volume + `_chapter_overviews.md` + TRANS-001 backing-card coverage match the closed-vertical pattern (DEC-6 locked default).
- The ethics style guide must codify the Standards-vs-guidance-vs-recommended-procedure distinction; the case-answer discipline; the OCR-Chinese-fragment provenance rule; the ethics source-marker set; and the full-path body-citation convention.
- Notes pp.115-117 (`notes/CFA_note_2.ocr.pdf`) are appropriate secondary case-application anchors but cannot replace Vol.6 for normative Standards doctrine.
- The 14-AC structure mirrors v7 (the immediate closure-plan template) with ethics-specific adaptations.

### Resolved Disagreements

- Topic: Source anchor location. Claude position (original draft): Vol.1 Readings 1-6, citing the standard CFA L1 syllabus ordering. Codex position (Round 1, verified empirically): Vol.6 Study Session 19, starting around printed Vol.6 p.255. Resolution: Codex correct; the 2022 combined PDF places ethics in Vol.6. Plan corrected. Rationale: the matrix-registered 2022 PDF is the sole quotable anchor; its actual page layout governs.
- Topic: Source markers for ethics. Claude position (candidate v1): `source-PROVES`, `source-ASSERTS`, `source-APPLIES` (mirroring the math-flavored 01 QM marker set). Codex position (Round 1): math-flavored markers are inappropriate for ethics; obligations are normative, not proof-bearing. Resolution: replace with `REQUIRES`, `RECOMMENDS`, `PERMITS`, `PROHIBITS`, `APPLIES`, with `ASSERTS` reserved for non-normative background. Plan corrected at AC-1 and AC-2. Rationale: avoids miscategorizing CFA-recommended-procedure language as Standards-equivalent doctrine.
- Topic: Standard VII label. Claude position (candidate v1): "Issuer Reflection". Codex position (Round 1): the CFA-mandated label is "Responsibilities as a CFA Institute Member or CFA Candidate". Resolution: Codex correct; plan corrected at AC-6. Rationale: the wrong label would have produced a card the linter accepts but exam-takers cannot use.
- Topic: GIPS scope. Claude position (candidate v1): GIPS in 17 with possible attribution / composite-construction depth. Codex position (Round 1): only Reading 59 claim-compliance basics belong in 17; attribution / composite construction depth remains deferred to future-15 (Performance & Attribution), where 03/05/09 docs already defer it. Resolution: GIPS scope locked at Reading 59 basics only (DEC-4 locked); AC-6 enforces an explicit Out-of-scope field. Rationale: preserves the existing future-15 deferral commitments in 03/05/09 docs.
- Topic: Basename prefix. Claude position (candidate v1): keep DEC-7 open (default `eth-*` for discoverability). Codex position (Round 1): lock `cc-*` because `scripts/kb/build_html_volumes.py` recognizes `cc-` prefix but not `eth-`; switching would force a tooling AC. Resolution: `cc-*` locked at planning time (DEC-7 locked). Rationale: cheaper to lock than to add tooling work mid-flight.
- Topic: Lower-bound card count. Claude position (candidate v1): 10 cards. Codex position (Round 1): too low for "vertical closure" claiming full Standards I-VII + GIPS; raise to 12. Resolution: lower bound 12 (final lower bound matches Path Boundaries). Rationale: prevents a thin closure that under-covers Standards.
- Topic: MIN_CARDS arithmetic. Claude position (candidate v1): `MIN_CARDS = 161..167`. Codex position (Round 1): 151 baseline + 12-16 new = 163..167; 161 arithmetic was wrong. Resolution: corrected at AC-10. Rationale: the smoke-test value must derive from the actual baseline plus actual new count, not narrative.
- Topic: AC-9 chapter / H3 allocation. Claude position (candidate v2): 3/5/4/2 = 14 with `standards-overview-h3` Chapter-1 addition. Codex position (Round 3): 3/5/4/2 sums to 14 only if `standards-overview-h3` is counted; but the locked batch plan has 14 cards without it, so the chapter slicing must match the batch ordering 1:1. Codex's Round 3 correction allocated 2/5/4/3 = 14 for the 14-card case; the user then chose DEC-2 = 16 cards, which yields 2/5/4/5 = 16 (Chapter 4 grows from 3 to 5 to absorb GIPS basics + 1 notes case card). Resolution: 2/5/4/5 = 16 at AC-9 under DEC-2 = 16. Rationale: H3 count must equal authored card count; chapter slicing follows the dependency order.
- Topic: Two-stage doc repair. Claude position (candidate v1): single doc repair at AC-0. Codex position (Round 1): the existing drift is 6→7 (because v7 is already complete); the v8 closure adds 7→8. Two-stage repair is correct: stage-1 at AC-0 (six→seven, 138→151) and stage-2 at AC-13 (seven→eight, 151→167). Resolution: AC-0 and AC-13 both repair docs, each at the appropriate stage. Rationale: stage-1 fixes pre-existing drift; stage-2 reflects the new closure.
- Topic: Batch arithmetic binding. Claude position (candidate v1): batch counts as ranges (4-5 cards). Codex position (Round 2): ranges enable drift above the 16-card cap if notes case cards are added without displacing Standards cards. Resolution: batch counts now fixed at 5/6/5 = 16 with notes case cards displacing Standards consolidations, never adding above the cap. Rationale: binding arithmetic prevents accidental scope creep mid-closure.

### Convergence Status

- Final Status: `converged`
- Rounds executed: 3 (max). Round 1 surfaced 9 REQUIRED_CHANGES (all applied to v2). Round 2 surfaced 4 REQUIRED_CHANGES (all applied to v3). Round 3 surfaced 1 mechanical chapter-allocation arithmetic fix (applied with the user's DEC-2 = 16 choice to give 2/5/4/5 = 16). No remaining REQUIRED_CHANGES, no high-impact DISAGREE, no opposite opinions outstanding. The user-locked DECs (2 / 3 / 6) and Codex-locked DECs (1 / 4 / 5 / 7) collectively close every open question raised by Codex's Round 1 QUESTIONS_FOR_USER.

## Pending User Decisions

All 7 decisions are resolved at planning time. No pending items remain; the items below are recorded for traceability.

- DEC-1: Subcorpus schema choice (broaden 17 vs rename 17 vs add 00).
  - Claude Position: broaden 17 semantics (cheapest path, no migration).
  - Codex Position: agree; broaden 17 (Round 1).
  - Tradeoff Summary: rename or 00-slot creates lasting semantic debt and tooling churn vs. keeps the canonical 17-topic enum intact at the cost of mixing ethics with future cross-cutting synthesis cards in one bucket.
  - Decision Status: RESOLVED — broaden 17_cross_cutting semantics; no directory rename, no schema migration. Both parties agreed.
- DEC-2: Card count target.
  - Claude Position: default 14 cards (Batch 0 = 5, Batch 1 = 5, Batch 2 = 4).
  - Codex Position: 14 cards if GIPS is only claim-compliance basics; 16 if 1-2 notes-driven case cards are added.
  - Tradeoff Summary: 12 cards under-covers Standards; 14 cards is balanced; 16 cards is the maximum with Standard III split + 1 notes case card; above 16 violates the cap.
  - Decision Status: RESOLVED — 16 cards (user chose upper bound; user-locked DEC-2 = 16). Batch allocation 5/6/5; chapter allocation 2/5/4/5.
- DEC-3: 2022 PDF currency vs 2026 syllabus.
  - Claude Position: anchor to 2022 PDF (the only matrix-registered Vol.6 source); document drift in volume preamble.
  - Codex Position: 2022 anchor with explicit drift preamble is acceptable.
  - Tradeoff Summary: a 2026 PDF audit would add an AC and a sourcing prerequisite; the 2022 anchor is exam-relevant enough for most Standards because the Code and Standards rarely change materially between syllabus cycles.
  - Decision Status: RESOLVED — 2022 anchor + drift preamble (user chose default; user-locked DEC-3).
- DEC-4: GIPS scope.
  - Claude Position: Reading 59 claim-compliance basics in 17; attribution / composite construction in future-15.
  - Codex Position: agree; explicit boundary required (Round 1).
  - Tradeoff Summary: full GIPS in 17 would collide with existing 03/05/09 deferrals to future-15; basics-only preserves the existing deferral commitments.
  - Decision Status: RESOLVED — Reading 59 basics in 17; depth deferred to future-15. AC-6's negative tests enforce the boundary. Codex-locked DEC-4.
- DEC-5: Notes-cards status (required deliverables vs optional supporting).
  - Claude Position: supporting case-application cards only, not normative authority.
  - Codex Position: agree (Round 1).
  - Tradeoff Summary: required notes cards risk treating handwritten fragments as normative; supporting status preserves Vol.6 as the doctrine source.
  - Decision Status: RESOLVED — notes are supporting case-application cards; 1 notes case card (`cc-material-info-and-dissemination-delay`, Ghosh fact pattern) included in Batch 2; the other 2 ledger-mapped notes cards (`cc-pension-trustee-advisory-ethics`, `cc-personal-employer-obligations`) deferred to a follow-on plan to honor the 16-card cap. Codex-locked DEC-5.
- DEC-6: Standalone volume vs cross-cutting umbrella.
  - Claude Position: standalone ethics volume (mirrors all 7 closed verticals).
  - Codex Position: agree.
  - Tradeoff Summary: standalone matches the prior-closure pattern; umbrella would defer the volume work but break symmetry.
  - Decision Status: RESOLVED — standalone 4-chapter ethics volume. User-locked DEC-6.
- DEC-7: Basename prefix (cc-* vs eth-*).
  - Claude Position (candidate v1): default eth-* for discoverability.
  - Codex Position (Round 1): lock cc-* because `scripts/kb/build_html_volumes.py` recognizes cc- prefix; eth-* would require an additional tooling AC.
  - Tradeoff Summary: discoverability (eth-*) vs tooling cost + ledger continuity (cc-*).
  - Decision Status: RESOLVED — cc-* (Codex-locked DEC-7 for tooling reason).

## Implementation Notes

### Code Style Requirements

- Implementation code, card body content, and comments must not contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", "Batch", or similar workflow markers. These terms are for plan documentation only, not for the resulting codebase or card bodies.
- Use descriptive, domain-appropriate naming in code (e.g., `EthicsStanceSet`, `validate_seventeen_stance`, `vol6_reading_range`) and in card bodies (e.g., "Standard III.A requires …", "the Code of Ethics asserts …").
- Card bodies cite sources using `_style_guide.md` conventions (full PDF path + page span per AC-2.1), not plan language. Body source markers use the ethics set (`REQUIRES`, `RECOMMENDS`, `PERMITS`, `PROHIBITS`, `APPLIES`, `ASSERTS`), not generic verbs.
- Volume draft chapter leads use neutral CFA-curriculum-mapped language; the volume preamble carries the DEC-3 drift note in plain prose.

### Conceptual Approach Summary

The closure replicates the v7 prototype (Q-Methods vertical) with five ethics-specific adaptations: Vol.6 (not Vol.1) source anchor; ethics-specific source markers; Standards-vs-guidance discipline in the style guide; case-application stance reserved for notes-anchored cards; binding 16-card cap with batch arithmetic that forbids drift above the cap.

### Relevant References (re-stated for working sessions)

- v7 plan structure (14 ACs, 4-batch sequential gating) at `plans/cfa-quick-read-kb-plan-v7.md`.
- v6 TRANS-001 + `_chapter_overviews.md` pattern at `plans/cfa-quick-read-kb-plan-v6.md`.
- Source-role-map precedent at `.claude/knowledge/01_quantitative_methods/_source_role_map.md`.
- Linter FM006 branch precedents at `scripts/kb/lint_cards.py` lines 603-743.
- Manifest builder mirror at `scripts/kb/build_manifest.py` lines 542-651.
- Smoke test driver at `scripts/kb/smoke_manifest_scaling.py` (`MIN_CARDS = 151` → 167 at AC-10).
- Doc-drift exact locations: `README.md` lines 8, 11; `STATUS.md` lines 4, 10, 173; `CLAUDE.md` Current State header.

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

# Ethics And Professional Standards As CFA L1 Eighth Vertical

## Original Idea

Brainstorm the next concrete deliverable for the CFA_reading repo (a personal CFA Level 1 study corpus + quick-read book factory). Deep-research findings + independent Codex verification have been completed; the swarm should pressure-test the right next move.

REPOSITORY STATE (verified 2026-05-17):
- 7 of 17 verticals Codex-verified AGREE/COMPLETE: 01 Quant Methods (13 cards, just closed via plan v7), 03 FRA (24), 05 Equity (24), 06 Fixed Income (22), 07 Derivatives (20), 08 Convertible Bonds (24, specialty drill + interactive HTML book), 09 PM (24). 151 cards in FTS5 manifest.
- 10 of 17 verticals empty: 02 Economics, 04 Corporate Finance, 10 Behavioral Finance, 11 Risk Management, 12 Alt Investments, 13 Wealth & Institutional, 14 Microstructure & Trading, 15 Performance & Attribution, 16 ESG, 17 Cross-cutting (Ethics).
- Reusable methodology mature: 49-code linter, 15-gate stack, FTS5 manifest, post-Option-D backing-card-link pattern, _chapter_overviews.md aux files, smoke_manifest_scaling.py, 8 skill routers, subcorpus-agnostic.

THREE COMPETING DIRECTIONS the swarm must pressure-test:

DIRECTION A — Ethics vertical first (highest CFA L1 exam weight).
- CFA L1 assigns 15-20% weight to Ethics & Professional Standards (Vol.1 Readings 1-6), the single largest L1 topic weight. Zero ethics cards exist anywhere.
- Architectural question: ethics naturally maps to 17_cross_cutting per the chapter ledger, but 17 was originally scoped for 'synthesis cards spanning multiple topical areas', not standalone ethics. Either (a) author under 17 and broaden its semantics, (b) add a new 00_ethics slot (schema migration), or (c) name a new ethics-specific subcorpus.
- Anchor sources: CFA L1 Vol.1 (matrix-authorized) + notes/CFA_note_2.ocr.pdf pp.115-117 (3 ethics-mapped notes cards from the chapter ledger — Ghosh material non-public information case, pension-fund-trustee advisory ethics, personal-employer obligations). Plus standard CFA Standards I-VII guidance, GIPS, ethics application.
- Estimated card count: 18-24 cards (parallel to 03/05/09 hybrid stance scope).
- Risk: ethics content style is prose-heavy, not formula-heavy — the existing diagram-primitives infrastructure may need adaptation (decision-tree primitives for Standards-applicability flowcharts; conflict-of-interest decision trees).

DIRECTION B — Coverage-backfill round across 01/05/09 (closure-integrity repair).
- Codex independently flagged that 'closed' verticals are closed relative to plans, not relative to current CFA L1 outlines:
  * 01 Quant Methods: 13 authored cards are concentrated in regression / ML / time-series from personal notes. Missing official L1 QM material: rates and returns, time-value-of-money, statistical measures and probability trees, portfolio math, simulation, sampling / estimation, hypothesis testing on means and variances, big data. Estimated 8-12 backfill cards.
  * 05 Equity: 24 cards strong on valuation / factors / multiples; missing market structure, order types, margin, primary vs secondary markets, quote / order / brokered markets, index construction methodology, rebalancing / reconstitution, Porter / PESTLE. CFA classifies these under Equity in Vol.4. If deferred to subcorpus 14 (Microstructure), creates exam-mapping risk. Estimated 6-10 backfill cards.
  * 09 PM: behavioral biases and intro-to-risk-management are official PM subtopics in Vol.6 but split into empty 10 / 11. Estimated 4-6 backfill cards.
- Anchor sources: CFA L1 combined PDF (matrix-authorized) + Damodaran (already 05 anchor) + Cochrane/Pedersen (already 09 anchors).
- Risk: violates the 'complete one vertical at a time' methodology — reopens 3 already-closed verticals. Manifest re-indexing may surface new cross-vertical findings. INDEX.md and STATUS.md status rows must be re-stated.

DIRECTION C — Notes-anchoring patch round (cheaper, bounded).
- The auxiliary ledger '.claude/knowledge/_cfa_note_2_chapter_ledger.md' maps 35 personal-notes-derived card basenames in 03/05/06/07/09 that are NOT YET AUTHORED. Many overlap semantically with existing cards (e.g., 'eq-dividend-discount-valuation' vs existing 'eq-dividend-discount-models'; 'deriv-theta-time-decay-notes' vs existing 'deriv-vega-and-theta'); the gap is 'notes-anchoring', not 35 new concepts.
- Estimated scope: 6-10 new cards across 03/05/06/07/09 covering personal-exam-prep-priority topics that don't overlap with existing cards (e.g., fi-vnd-minus-cva-fair-value, fi-ratchet-bond-mechanics, deriv-fra-pricing-notes, pm-fundamental-law-of-active-management IR=IC×√BR, fra-ifrs-vs-us-gaap-employer-contributions).
- Risk: blurs the 'vertical closure' semantics. Each new card requires a per-card source-role-map update, retroactive _dependency_order.md edits, and a Codex cross-vertical review across the affected closed verticals.

CROSS-CUTTING FINDINGS the swarm should weigh:

1. Documentation drift: README.md and parts of STATUS.md still claim 'six verticals / 138 cards' while INDEX.md and the SQLite manifest correctly show 'seven verticals / 151 cards'. A pre-flight doc refresh is cheap (one commit).

2. Unregistered PDFs: 11 on-disk PDFs are not matrix-registered (5 in 02_Economics including Mas-Colell + Romer + Cochrane FTPL; 2 in 10_Behavioral_Finance Shleifer + Gennaioli; 1 in 11_Risk_Management McNeil QRM; CFA_2022_Level_III; CFA_2023_Level_II; the raw notes/CFA_note_2.pdf scan). Registering all of them is independent prerequisite work — most are graduate-level theory anchors not yet needed for L1 closure.

3. Aggregate HTML / print bundle / search UI: 7 volume drafts now exist under volumes/. The 08 interactive HTML book is a proven pattern. An aggregate book bundle could ship as a deferred infrastructure plan after 1-2 more verticals close.

4. CFA L2/L3 PDFs are on disk but never used. The repo is scoped to CFA L1 (DEC-3 from the original plan), but L2/L3 could be matrix-registered as adjacent supporting sources for advanced cards in 06/07/09. Currently out of scope.

CONSTRAINTS:
- No new PDF dependencies that aren't already in _corpus_planning/05_source_matrix.md (or propose explicit audit step).
- No worked numerical examples (Critical Rule 1).
- ASCII diagrams only (Critical Rule 3).
- Adopt post-Option-D backing-card-link pattern if extending into a volume draft.
- FTS5 manifest smoke-test must extend MIN_CARDS to new measured count.

OPEN DESIGN QUESTIONS:
1. Which direction (A / B / C / hybrid) maximizes value for a CFA L1 candidate writing quick-read books?
2. If Direction A: is '17_cross_cutting' the right home for Ethics, or does the repo need a schema migration to introduce an Ethics-specific slot?
3. If Direction B: how to handle the methodology-precedent violation? Re-label as 'vertical re-verification rounds' rather than re-opening?
4. If Direction C: should the notes-backfill be batched as one plan or split into per-subcorpus mini-plans?
5. Round-budget estimate: 03 (21 rounds with drift), 05 (29 rounds), 09 (7 rounds), 01 v7 (1 round) — what's a realistic budget for the chosen direction?
6. Pre-flight cleanup: should the documentation drift + matrix registration of obvious-next sources (McNeil for 11, Shleifer for 10) be folded into the same plan or a separate cleanup plan?

DELIVERABLE EXPECTED:
A repo-grounded idea draft markdown describing the chosen Primary Direction + 4-5 explicitly-considered alternatives, with objective evidence for each (line-numbered file references), explicit risks, and a synthesis-notes section. The draft must be ready to feed into /humanize:gen-plan for the next vertical's structured plan.

## Primary Direction: Ethics-Standalone-Vertical

### Rationale

Author the Ethics & Professional Standards vertical immediately, sized to CFA L1's 15-20% topic weighting (single largest L1 weight). Resolve the architectural question of whether ethics belongs in 17_cross_cutting (broaden semantics), needs a new 00_ethics slot (schema migration), or warrants renaming 17 to "ethics_and_cross_cutting". Anchor on CFA L1 Vol.1 Readings 1-6 (matrix-authorized) plus the 3 ethics-mapped notes from notes/CFA_note_2.ocr.pdf pp.115-117. Adapt the diagram-primitives infrastructure for prose-heavy content (decision trees for Standards-applicability flowcharts, conflict-of-interest decision flows, GIPS compliance gates).

### Approach Summary

Author a full Ethics & Professional Standards vertical (subcorpus 17_cross_cutting, potentially renamed to `00_ethics` or `17_ethics_and_cross_cutting` depending on architectural resolution). The vertical will contain 9-13 distilled cards targeting CFA L1 Readings 1–6 (Vol.1 pp.1–80, estimated 15–20% topic weight). Anchor primary sources on CFA L1 Vol.1/pp.1-80 and `notes/CFA_note_2.ocr.pdf` pp.115-117, which already document three baseline ethics topics: (1) subordinating personal obligations to employer (Standard IV.A Loyalty), (2) material non-public information dissemination (Standard II.A, Ghosh fact pattern), and (3) pension-trustee advisory ethics. Adapt the diagram-primitives infrastructure (established by 08 convertible_bonds) to create ethics-specific ASCII primitives: decision-tree flowcharts for Standards applicability, conflict-of-interest gates, GIPS compliance flow logic, and Code-of-Conduct hierarchies. Author a standalone 17 volume draft, `_chapter_overviews.md`, `_dependency_order.md`, `_source_role_map.md`, and a new `understanding-ethics-and-professional-standards` skill router (or `navigating-ethics` per KB router naming). Resolve the schema question (rename 17 vs. slot 00 vs. broaden 17 semantics) before card authoring; extend the CFA L1 combined-PDF matrix row from `01, 03, 05, 06, 07, 08, 09` to include `17` to authorize Vol.1/pp.1–80 citations. Deliver 9–13 cards (1-3 prototype + 6–10 dependency-order batch) with post-Option-D backing-card-link coverage and full 15-gate lint stack pass.

### Objective Evidence

- `/home/jakeshea/CFA_reading/.claude/knowledge/_cfa_note_2_chapter_ledger.md` line 51: confirms 3 ethics card basenames (cc-personal-employer-obligations, cc-material-info-and-dissemination-delay, cc-pension-trustee-advisory-ethics) mapped to pp.115–117 of the GOOD-audited notes PDF (1683.2 cpp) and currently assigned to `17_cross_cutting`.
- `/home/jakeshea/CFA_reading/.claude/knowledge/_cfa_note_2_topic_taxonomy.json`: contains full topic taxonomy for ethics chapter (pp.115–117) with three topic labels and fact patterns for all three baseline cards.
- `/home/jakeshea/CFA_reading/_corpus_planning/05_source_matrix.md` line 175: `notes/CFA_note_2.ocr.pdf` authorized for subcorpora `01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 17` (17 IS already authorized for this source). Line 168 shows CFA L1 combined PDF currently authorized for `01, 03, 05, 06, 07, 08, 09` — **17 NOT YET AUTHORIZED** for Vol.1/pp.1–80; Vol.6/pp.1–150 (Ethics readings) not cited by any existing card.
- `/home/jakeshea/CFA_reading/.claude/knowledge/17_cross_cutting/`: directory exists but is empty (0 bytes, verified 2026-05-05 02:46).
- `/home/jakeshea/CFA_reading/CLAUDE.md` lines 114–137: canonical 17-topic enum mirrors `02_recommended_books.md`; 17 is defined as "Cross-cutting (spans multiple topical areas)" with no schema-migration guidance recorded.
- `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v7.md` lines 1–150: establishes pattern for closure plans (01 Quantitative Methods vertical, 13 cards, post-Option-D backing-card-link pattern with `_chapter_overviews.md`, `_source_role_map.md`, `_dependency_order.md`, per-subcorpus style guide, diagram primitives, skill router, AC gate stack, INDEX promotion). This template is immediately reusable for 17.
- `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v6.md`: demonstrates AC-83B (new deterministic TRANS-001 coverage check for `_chapter_overviews.md`) landing successfully in 03 FRA closure; the pattern is proven and extensible to any future vertical.
- `/home/jakeshea/CFA_reading/.claude/knowledge/08_convertible_bonds/_diagram_primitives.md` lines 1–142: 6 canonical ASCII diagram primitives (call-payoff, put-payoff, parity-and-floor, conversion-decision, cb-cashflow-ladder, cb-t-account) all within 80-column constraint. Ethics will require different primitives (decision trees, compliance gates); the infrastructure is proven in 08 and 03.
- `/home/jakeshea/CFA_reading/.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` lines 1–60: exemplifies hybrid source-role vocabulary; 09 adopts v3 stances (`primary-cfa`, `primary-cochrane`, `primary-pedersen`, `supporting-only`); 05 and 03 have their own per-subcorpus FM006 stance-vocabulary branches in `/home/jakeshea/CFA_reading/scripts/kb/lint_cards.py` lines 603–699. Ethics will likely adopt `primary-cfa` / `primary-cfa-notes` stances (following the 01 model).
- `/home/jakeshea/CFA_reading/scripts/kb/lint_cards.py` lines 603–699: per-subcorpus FM006 branch pattern (09, 05, 03 all have enforced stance-vocabulary contracts). Adding 17 will require a new FM006 branch if custom stances are adopted; otherwise the global LEGACY stances (`theoretical`, `practitioner`, `mixed`) remain admissible globally for 06/07/08 and can default for 17.
- `.claude/knowledge/INDEX.md` currently lists 01 as 7th completed vertical post-v7; 17 is listed as `empty | 0`; INDEX will require a single-line row update on closure (mirroring AC-12 pattern from v7 plan).
- All 8 existing skill routers (under `/home/jakeshea/CFA_reading/.claude/skills/*/SKILL.md`) follow identical YAML-frontmatter + card-roster + trigger-keyword schema; creating a `understanding-ethics-and-professional-standards/SKILL.md` is a straightforward port of the template.
- CFA L1 Vol.1 coverage: `_corpus_planning/05_source_matrix.md` line 129 states "Vol.1 | Quantitative Methods; Economics" but CFA curriculum authority designates Vol.1 Readings 1–6 as Ethics & Professional Standards. The Vol.6 row at line 134 mentions "Ethics" only in passing ("Alternative Investments; Portfolio Management; Ethics") without page specifics. The matrix preamble needs an Ethics-page-span clarification at AC-0.

### Known Risks

- **Schema rename blockage**: The decision to rename 17 to 00, leave it as 17, or broaden 17's semantic scope must be resolved before card authoring. Renaming 17→00 requires updates to 6 locations: `CLAUDE.md` topic enum, `02_recommended_books.md`, `_cfa_note_2_chapter_ledger.md` (if the intent changes), `INDEX.md`, `lint_cards.py` path parsing, and all future-reference prose in existing cards. The current `_cfa_note_2_chapter_ledger.md` already pre-commits to `17_cross_cutting` assignment; undoing that assignment after skeleton cards exist triggers DEP-005 drift. Mitigation: resolve at AC-0 as a documented DEC decision; default to "broaden 17 semantics" (cheapest path) unless the user objects.
- **Vol.1/Vol.6 page ambiguity for ethics**: The CFA L1 combined PDF matrix row does not currently authorize 17 for any volume. Vol.1 contains Ethics Readings 1–6 (estimated pp.1–80 in the publisher-printed volume page numbers), and Vol.6 contains ethics application + GIPS. The AC-2.1 convention requires `Vol.<N>/pp.<P-Q>` citations; a trial cite to `Vol.1/pp.1–80` will fail lint until the matrix row's `subcorpora` cell is extended from `01, 03, 05, 06, 07, 08, 09` to include `17`. Mitigation: extend the matrix row at AC-0 in a single commit before any card lands.
- **Prose-heavy content and primitives fit**: Convertible bonds (08) and derivatives (07) are highly mathematical; ethics is doctrine-and-case-law heavy. ASCII decision trees and flowcharts (e.g., "Is this information material AND non-public?") are feasible but require a different primitive taxonomy than 08's payoff diagrams or 03's T-accounts. The 7-primitive deck in 01 (regression scatter, residual plots, ANOVA boxes, hypothesis-test tails, influence plots, autocorrelation decay, model-selection curves) is quantitative. Ethics primitives will likely be 4–6 items: Standards hierarchy tree, conflict-of-interest decision gate, GIPS compliance checklist, Code-of-Conduct breach flowchart. These are proven in concept but untested in the linter (PRIM-001 80-column rule and PRIM-002 hash drift checks will apply; the novelty is content, not infrastructure). Mitigation: pre-author 4–6 ethics primitives in Round 0 calibration before Batch 1 card drafting.
- **Minimal handwritten source surface**: Only 3 cards are pre-mapped by the chapter ledger (pp.115–117 from notes, an estimated 3–4 pages of handwritten study notes). Expanding to 9–13 cards will require anchoring secondary material on Vol.1 pp.1–80 (ethics readings 1–6), which must be audited in real-time during AC-1 source-role mapping. If Vol.1 coverage of specific Standards (e.g., Standard V.A on Investment Suitability) is thin or missing, planned cards may collapse into multi-topic composites or defer to future-extension status (AC-1 verdict: `thin-defer`). Mitigation: pre-audit Vol.1 ethics page span at AC-0 before Batch 1; declare `thin-defer` verdicts upfront and reduce card count if needed.
- **Cross-vertical link sparsity**: Unlike 01 (which links to 05 Equity cost-of-capital cards) or 03 (FRA links to 05 share-count cards), ethics may not have dense forward or backward references within the 151-card manifest. Post-closure `Repo touchpoints:` edges may be sparse, potentially flagged as "is this card truly critical?" during Codex review. Mitigation: identify natural cross-refs upfront (e.g., GIPS↔09 PM performance ratios; Standard III.D Performance Presentation↔09; Standard IV.B Additional Compensation↔05 share-based comp; Standard V.A Diligence↔05 valuation diligence).

## Alternative Directions Considered

### Alt-1: L1-Coverage-Backfill
- Gist: Repair closure-integrity gaps Codex flagged in already-closed verticals (01 Quant Methods missing TVM/sampling/hypothesis-on-means/big-data, 8-12 backfill cards; 05 Equity missing market-structure/index-construction/Porter-PESTLE, 6-10 backfill cards; 09 PM missing behavioral-biases-intro/intro-to-risk-management, 4-6 backfill cards) via a re-verification pattern that adds new cards to existing verticals without retraction. The 15-gate stack is subcorpus-agnostic and the manifest builder's `--retraction-check` only triggers on source changes, not card-count increases, so adding cards to closed subcorpora is mechanically permitted.
- Objective Evidence:
  - `/home/jakeshea/CFA_reading/.claude/knowledge/01_quantitative_methods/_chapter_overviews.md` documents only 13 cards across 3 chapters (regression / inference / extensions) — no TVM, rates of return, sampling, or big-data coverage detected.
  - `/home/jakeshea/CFA_reading/.claude/knowledge/05_equity/` listing shows no card named `eq-market-structure*`, `eq-order-type*`, `eq-index-construction*`, or `eq-porter*`; `/home/jakeshea/CFA_reading/volumes/equity-volume-draft.md` shows zero grep matches for these keywords.
  - `/home/jakeshea/CFA_reading/.claude/knowledge/09_portfolio_management_and_asset_pricing/` shows no `pm-behavioral-bias*` or `pm-intro-to-risk-management*` card; volume draft uses extensive `future-10` and `future-11` deferral language.
  - `/home/jakeshea/CFA_reading/scripts/kb/build_manifest.py` lines 723–1091 implement `--retraction-check` that triggers on SHA mismatch / missing source / audit-rating downgrade, NOT on card-count increases — confirming that adding cards to closed subcorpora does not trigger retraction.
  - `/home/jakeshea/CFA_reading/STATUS.md` line 138 "closed end-to-end" semantically means "closed relative to the plan", not "immutable"; v6 (FRA) → v7 (QM) transition demonstrates the methodology already allows adding new subcorpora to a closed roster.
  - `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v7.md` AC-13 contemplates "bounded cross-vertical light pass" which adds new `Repo touchpoints:` entries to 05 equity cards retroactively — backfill machinery within the same closure loop.
  - All required matrix rows already authorize backfill (CFA L1 combined PDF row 167 for 01/05/09; Damodaran row 164 for 05; Cochrane row 176 and Pedersen row 177 for 09). No new matrix work.
- Why not primary: Directly addresses the Codex-flagged closure-integrity issue (highest analytical priority) but lacks the exam-weight magnitude of Ethics (15-20% vs. ~5-8% incremental coverage in 01/05/09 backfill); also slightly novel methodology (post-closure additions, untested in this codebase under the "vertical-re-verification" framing).

### Alt-2: Risk-Management-Vertical
- Gist: Open the 11_risk_management vertical as the 8th closure with a hybrid stance (primary-cfa for L1-core VaR/backtesting; primary-mcneil for extensions like delta-gamma-vega P&L decomposition). McNeil-Frey-Embrechts QRM is on-disk (audit-pending via `tools/audit_pdf_quality.py`); Crepey-Bielecki-Brigo is already matrix-registered for 06 and its counterparty-risk/CVA content extends naturally to 11. Target: 18-22 cards mirroring the v3 PM-vertical AC-34..AC-49 plan structure 1:1.
- Objective Evidence:
  - `/home/jakeshea/CFA_reading/11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf` confirmed on-disk, 8.3 MB, audit-ready.
  - `/home/jakeshea/CFA_reading/_corpus_planning/05_source_matrix.md` McNeil row NOT yet registered; Crepey row currently `subcorpora: 06` only (line 172), ready for extension to `06, 11` per DEC-12 precedent.
  - `/home/jakeshea/CFA_reading/.claude/knowledge/11_risk_management/` exists but empty.
  - `/home/jakeshea/CFA_reading/.claude/knowledge/_cfa_note_2_chapter_ledger.md` pp.81-88 lists exactly 5 pre-mapped basenames (rm-value-at-risk-notes; rm-delta-gamma-vega-pl-decomposition; rm-backtesting-investment-strategies; rm-real-rate-policy-rate-notes; rm-value-added-active-return).
  - `/home/jakeshea/CFA_reading/.claude/knowledge/06_fixed_income_and_credit/fi-counterparty-risk-cva.md` provides direct cross-reference pattern; `deriv-greeks-overview.md`, `deriv-delta-and-hedging.md`, `deriv-vega-and-theta.md`, `deriv-mc-greek-estimation.md` in 07 establish cross-refs for rm-delta-gamma-vega-pl-decomposition.
  - `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v3.md` (PM vertical hybrid stance) is the closest precedent for hybrid `primary-cfa` + `primary-mcneil` SOURCE-ROLE-POLICY.
- Why not primary: Clean new vertical with proven methodology, but Risk Management is NOT a standalone CFA L1 exam topic (it's a subtopic within Portfolio Management 8-12% weight); contributes less exam-prep value than Ethics' 15-20% direct weight. Should be vertical 9 or later, with Ethics ahead.

### Alt-3: Pre-Flight-Cleanup-Foundation
- Gist: A bounded three-part cleanup before the next content vertical: (a) repair the documentation drift in `README.md` and `STATUS.md` (one commit, 138→151, six→seven); (b) run `tools/audit_pdf_quality.py` against the 11 unregistered PDFs and add matrix rows for the OK/GOOD-audited ones; (c) author a "syllabus-realignment audit" markdown under `_corpus_planning/` that grids the 17-topic enum against the current CFA L1 outline and documents Codex's closure-integrity findings. Ships 3 audit artifacts + matrix rows + doc fixes with zero new cards.
- Objective Evidence:
  - `/home/jakeshea/CFA_reading/README.md` lines 8, 11 and `/home/jakeshea/CFA_reading/STATUS.md` lines 4, 7, 76 contain hardcoded "six verticals" / "138 cards" claims contradicted by `/home/jakeshea/CFA_reading/.claude/knowledge/INDEX.md` lines 12-41 ("seven" / "151 cards").
  - 11 unregistered PDFs confirmed on-disk: 5 in `02_Economics/`, 2 in `10_Behavioral_Finance/`, 1 in `11_Risk_Management/` (McNeil), 2 in `CFA_Program_Curriculum/` (CFA_2022_Level_III, CFA_2023_Level_II), plus `notes/CFA_note_2.pdf` original scan.
  - `/home/jakeshea/CFA_reading/tools/audit_pdf_quality.py` (429 LOC) is deterministic and CLI-driven.
  - `/home/jakeshea/CFA_reading/scripts/kb/build_manifest.py` line 663 accepts matrix rows whether or not cards cite them (no "orphaned source" validation) — registering PDFs without authoring cards is mechanically safe.
  - `/home/jakeshea/CFA_reading/scripts/kb/check_source_matrix.py` (137 LOC, 5 unit tests) validates matrix-row schema atomically.
  - `/home/jakeshea/CFA_reading/_corpus_planning/04_pdf_quality_audit.md` documents established audit workflow.
- Why not primary: Provides zero new exam-relevant content; its value is foundational not direct. The doc-drift and matrix-registration tasks are cheap enough to fold into Ethics-vertical AC-0 as preflight (see Synthesis Notes), so they don't need a standalone plan.

### Alt-4: Aggregate-HTML-Book-Bundle
- Gist: Generalize the proven `scripts/kb/build_html_volumes.py` single-volume builder (~1924 LOC, currently parameterized but invoked only for CB) into a multi-volume orchestrator that emits per-volume HTMLs for all 7 closed verticals plus a top-level `.claude/dist_volumes/INDEX.html` aggregator with full-corpus search-via-dedup, cross-subcorpus reverse-index, and zero-JS rendering. Estimated +400-500 LOC glue against ~3000 LOC foundation.
- Objective Evidence:
  - `/home/jakeshea/CFA_reading/scripts/kb/build_html_volumes.py` lines 1069-1713 — `_render_volume(volume_ast, explicit_map, ...)` returns (html, manifest, warnings); already fully parameterized.
  - `/home/jakeshea/CFA_reading/scripts/kb/_volume_resolver.py` `CardSection` dataclass is subcorpus-agnostic.
  - `/home/jakeshea/CFA_reading/volumes/` contains all 7 volume drafts (cb, fi, equity, fra, qm, pm, derivatives) plus 7 outlines.
  - `/home/jakeshea/CFA_reading/.claude/dist_volumes/cb-book.html` (175K) + manifest is the deterministic single-volume artifact ready to scale.
  - `/home/jakeshea/CFA_reading/scripts/kb/tests/test_build_html_volumes.py` provides 36 test cases as expansion-baseline.
  - Manifest `cross_references[]` schema (lines 1694-1712) is reusable for multi-volume cross-link dedup with no resolver changes.
- Why not primary: Infrastructure deliverable with no new exam content; should ship AFTER 1-2 more content verticals close to amortize the per-volume `_chapter_overviews.md` work (6 of 7 closed verticals don't have overviews yet, which the multi-volume orchestrator depends on).

### Alt-5: Notes-Anchoring-Patch
- Gist: Author 6-10 personal-notes-anchored cards across 03/05/06/07/09 that surface topics from the user's handwritten study notes lacking any card today. Anchor on `notes/CFA_note_2.ocr.pdf` (already matrix-authorized via row 175 for 11 subcorpora). Examples: fi-vnd-minus-cva-fair-value (06 pp.44-49), fi-ratchet-bond-mechanics (06 pp.31-43), pm-fundamental-law-of-active-management IR=IC×√BR (09 pp.89), fra-ifrs-vs-us-gaap-employer-contributions (03 pp.68-75), eq-residual-income-valuation (05 pp.21-30).
- Objective Evidence:
  - `/home/jakeshea/CFA_reading/.claude/knowledge/_cfa_note_2_chapter_ledger.md` maps 87 basenames across 19 chapters; 35 of these are in already-closed verticals 03/05/06/07/09 and not yet authored.
  - `/home/jakeshea/CFA_reading/_corpus_planning/05_source_matrix.md` row 175 authorizes notes PDF for `01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 17` — note `08` and `07` for derivatives is authorized, but the matrix specifically lists 07 (not 08); deriv-* notes for 07 are mechanically permitted.
  - `/home/jakeshea/CFA_reading/.claude/knowledge/05_equity/_source_role_map.md` lines 46-53 list `primary-cfa-notes` as admissible per v4 AC-51.
  - `/home/jakeshea/CFA_reading/.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` lines 49-55 list `primary-cfa-notes` per v5 AC-68.
  - 06 and 07 lack per-subcorpus FM006 branches for `primary-cfa-notes` — adding them requires ~35-50 LOC each mirror of 03/05.
  - 7/7 example basenames confirmed as non-overlapping (verified via `find` + `ls` filename pattern check).
- Why not primary: Smaller bounded scope (6-10 cards vs. Ethics' 9-13) and lower exam-weight value (notes are a personal-priority subset, not a 15-20% topic-weight gap); the notes patches also blur "vertical closure" semantics where each new card requires retroactive `_source_role_map.md` + `_dependency_order.md` edits.

## Synthesis Notes

Elements from the alternatives fold cleanly into the Ethics primary as cheap insurance without inflating its scope. From Alt-3 (Pre-Flight-Cleanup-Foundation), adopt the doc-drift repair (README.md + STATUS.md updates from "six verticals/138 cards" to "seven verticals/151 cards") and the matrix-row authorization extension (CFA L1 combined PDF subcorpora cell `01, 03, 05, 06, 07, 08, 09` → `01, 03, 05, 06, 07, 08, 09, 17`) as AC-0 prerequisites of the Ethics plan, executing in a single pre-flight commit before AC-1 source-role mapping; defer the broader 11-PDF matrix registration and the syllabus-realignment audit to a separate cleanup plan. From Alt-5 (Notes-Anchoring-Patch), pre-author the 3 ledger-mapped notes-cards (cc-personal-employer-obligations, cc-material-info-and-dissemination-delay, cc-pension-trustee-advisory-ethics) as the Batch-1 skeleton that anchors Vol.1 cards on a known-good source surface; rename the chapter-ledger-suggested `cc-*` basenames to the resolved subcorpus prefix per the AC-0 schema decision. From Alt-1 (L1-Coverage-Backfill), treat the Codex closure-integrity finding as a follow-on plan v9 to land after Ethics closes — log it now in `STATUS.md` "What is not done" as a named future plan to preserve the analytical signal. From Alt-2 (Risk-Management-Vertical), defer to vertical 9 or later; once Ethics closes, the Risk-Management v3-mirror plan is shovel-ready (McNeil audit + Crepey extension + 5 pre-mapped notes). From Alt-4 (Aggregate-HTML-Book-Bundle), defer to a post-vertical-9 infrastructure plan when all 8 closed verticals carry `_chapter_overviews.md` (currently only CB and FRA and QM do; Ethics will add a 4th). The Ethics primary's AC-0 should explicitly declare the schema decision (recommended default: broaden 17_cross_cutting semantics to "Ethics & Cross-Cutting Synthesis" without renaming the directory, allowing both ethics cards and future cross-cutting synthesis cards to live in 17 — cheapest path that preserves existing chapter-ledger assignment).

--- Original Design Draft End ---
