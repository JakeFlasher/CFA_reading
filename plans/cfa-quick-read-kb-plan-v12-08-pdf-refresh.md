# <Plan Title>

## Goal Description
<Clear, direct description of what needs to be accomplished>

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: <First criterion>
  - Positive Tests (expected to PASS):
    - <Test case that should succeed when criterion is met>
    - <Another success case>
  - Negative Tests (expected to FAIL):
    - <Test case that should fail/be rejected when working correctly>
    - <Another failure/rejection case>
  - AC-1.1: <Sub-criterion if needed>
    - Positive: <...>
    - Negative: <...>
- AC-2: <Second criterion>
  - Positive Tests: <...>
  - Negative Tests: <...>
...

## Path Boundaries

Path boundaries define the acceptable range of implementation quality and choices.

### Upper Bound (Maximum Acceptable Scope)
<Affirmative description of the most comprehensive acceptable implementation>
<This represents completing the goal without over-engineering>
Example: "The implementation includes X, Y, and Z features with full test coverage"

### Lower Bound (Minimum Acceptable Scope)
<Affirmative description of the minimum viable implementation>
<This represents the least effort that still satisfies all acceptance criteria>
Example: "The implementation includes core feature X with basic validation"

### Allowed Choices
<Options that are acceptable for implementation decisions>
- Can use: <technologies, approaches, patterns that are allowed>
- Cannot use: <technologies, approaches, patterns that are prohibited>

> **Note on Deterministic Designs**: If the draft specifies a highly deterministic design with no choices (e.g., "must use JSON format", "must use algorithm X"), then the path boundaries should reflect this narrow constraint. In such cases, upper and lower bounds may converge to the same point, and "Allowed Choices" should explicitly state that the choice is fixed per the draft specification.

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach
<Text description, pseudocode, or diagrams showing ONE possible implementation path>

### Relevant References
<Code paths and concepts that might be useful>
- <path/to/relevant/component> - <brief description>

## Dependencies and Sequence

### Milestones
1. <Milestone 1>: <Description>
   - Phase A: <...>
   - Phase B: <...>
2. <Milestone 2>: <Description>
   - Step 1: <...>
   - Step 2: <...>

<Describe relative dependencies between components, not time estimates>

## Task Breakdown

Each task must include exactly one routing tag:
- `coding`: implemented by Claude
- `analyze`: executed via Codex (`/humanize:ask-codex`)

| Task ID | Description | Target AC | Tag (`coding`/`analyze`) | Depends On |
|---------|-------------|-----------|----------------------------|------------|
| task1 | <...> | AC-1 | coding | - |
| task2 | <...> | AC-2 | analyze | task1 |

## Claude-Codex Deliberation

### Agreements
- <Point both sides agree on>

### Resolved Disagreements
- <Topic>: Claude vs Codex summary, chosen resolution, and rationale

### Convergence Status
- Final Status: `converged` or `partially_converged`

## Pending User Decisions

- DEC-1: <Decision topic>
  - Claude Position: <...>
  - Codex Position: <...>
  - Tradeoff Summary: <...>
  - Decision Status: `PENDING` or `<User's final decision>`

## Implementation Notes

### Code Style Requirements
- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", or similar workflow markers
- These terms are for plan documentation only, not for the resulting codebase
- Use descriptive, domain-appropriate naming in code instead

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

# Diff-First Delta-Classification For Subcorpus 08 PDF Refresh

## Original Idea

Incorporate two newly-available PDF sources for the Chinese convertible-bonds sub-corpus (subcorpus 08, currently v1 Round 4 AGREE/COMPLETE with 24 cards) into the top-level knowledge base under `../../.claude/` and `../../volumes/`:

1. **NEW PDF #1** — `可转债投资魔法书"三线—复式"策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` in the current directory. This is the 2023 3rd edition of 安道全's *可转债投资魔法书* and should supersede / co-exist with the legacy 2014 2nd edition (`安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf`, also in this directory) which the current cards already cite. The 9-year gap likely introduces post-2014 market events (e.g. 2015 cohort defaults, 2020-2022 forced-redemption waves), updated three-line ("三线") and double-strategy ("复式") tactics, and revised industry segmentation. We need to decide whether the 3rd edition replaces, supplements, or partitions citation duties with the 2nd edition.

2. **NEW PDF #2** — `饕餮海 & 优美 & 定风波 - 攻守：可转债投资实用手册...epub` plus a newly available PDF-converted version of the same book in the current directory. The EPUB itself remains non-quotable per DEC-2 EPUB-blacklist (no stable page anchors). The new PDF version, if it has stable page numbers and passes `tools/audit_pdf_quality.py`, would unlock a previously-blacklisted classic Chinese-market handbook (饕餮海/优美/定风波, "snowball大V" practitioner tradition) for legitimate citation. The book covers: 基础知识 (fundamentals), 交易规则 (trading rules), 操作流程 (operation flow), 交易策略 (strategies), 实战 (live cases).

**The required deliverable workflow needs to address:**
- Step 1: PDF quality audit for both new PDFs (`tools/audit_pdf_quality.py`) to confirm OK/GOOD ratings before any citation is permitted. For the EPUB-derived PDF, also verify that page anchors are stable across rebuilds (since EPUB→PDF conversions sometimes have unstable pagination).
- Step 2: Thorough deep-read of both PDFs in parallel via sub-agents / agent-swarms to surface candidate facts, frameworks, and case studies not yet in the 24-card subcorpus 08, with care to (a) avoid duplicating already-covered material, (b) catch genuinely new post-2014 content in the 3rd edition, and (c) catch citation upgrades where existing cards currently rely on the legacy 2nd edition or on weaker secondary sources.
- Step 3: Codex consultation (via `/humanize:ask-codex`) to pressure-test which facts merit new cards vs. supporting-source additions to existing cards, and to identify any cross-vertical implications (e.g. risk management subcorpus 11 just closed; do the new books touch operational/credit risk that should rather flow into 11?).
- Step 4: Update the source-eligibility matrix (`_corpus_planning/05_source_matrix.md`) and any per-subcorpus `_source_role_map.md`. The EPUB row stays blacklisted per DEC-2; a new PDF row for the PDF-converted edition needs an audit verdict before activation.
- Step 5: Author / amend cards under `.claude/knowledge/08_convertible_bonds/`, refresh the aggregate FTS5 manifest (`scripts/kb/build_manifest.py`, currently MIN_CARDS=214), and update `volumes/` (cb-book.html and any per-chapter sections) consistently.
- Step 6: Run the standard validators (`scripts/kb/lint_cards.py`, manifest smoke test, HTML build) plus a final cross-vertical Codex review (the "GT-AC-7" pattern used in v11 Round 9) before declaring v12-08 or similar version closure.

Please draft a repo-grounded idea brief that enumerates the workflow above with concrete file paths, decision points, parallelization opportunities (swarm structure for Step 2), expected risks (pagination instability for the EPUB-derived PDF; superseded-edition citation conflicts in Step 5), and a clean handoff to `/humanize:gen-plan` once the workflow is approved.

Current working directory: `/home/jakeshea/CFA_reading/Convertible_Bonds/targeted_books_Chinese/`
Top-level KB to update: `../../.claude/` and `../../volumes/`
Current subcorpus 08 status: v1 Round 4 AGREE/COMPLETE, 24 cards anchored on DeSpiegeleer 2014 + Calamos 2003 + 安道全 2014 (2nd ed.) + practitioner sources.

## Primary Direction: Diff-First Against Closed 24

### Rationale

Frame the goal as a minimal patch to the v1 Round 4 AGREE/COMPLETE 24-card vertical — Codex+Claude first emit a delta-list (citation upgrades, supporting-source additions, brand-new cards) before any new card is authored, preventing scope creep and double-coverage.

### Approach Summary

**Design:** Insert a mandatory **Phase 0 "delta-classification" pass** that runs after the PDF audit gate (Step 1) and before any deep-read swarm work touches the existing 24 cards. The Phase 0 output is a structured **delta-list artifact** at `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` (planning-only, deleted at closure) with two sections:

Section A — `existing_card_actions:` a table whose rows correspond exactly to the 24 existing `cb-*.md` cards. Columns:
- `card_basename` — e.g. `cb-china-call-redemption-rules`
- `action` — enum `{NO_CHANGE, UPGRADE_PRIMARY, ADD_SUPPORTING, RETIRE}`
- `new_primary_pdf` — populated only on `UPGRADE_PRIMARY`; absolute repo path to the 2023 3rd edition or the 攻守 PDF
- `new_pp_range` — populated on `UPGRADE_PRIMARY` or `ADD_SUPPORTING`; page span in the new PDF
- `target_subcorpus` — defaults to `08`; allowed values `{08, 11, 08+11}` to flag cross-vertical material per Step 3 of the original idea
- `justification` — prose; cites Codex round number and verdict when the decision was non-trivial

Section B — `new_cards_proposed:` rows for topics the new PDFs cover that none of the 24 existing cards address. Columns: `basename`, `topic`, `primary_pdf`, `primary_pp_range`, `proposed_source_stance`, `target_subcorpus`, `justification`.

**Mechanism:**

1. **PDF audit + matrix dry-run.** Run `tools/audit_pdf_quality.py` on both new PDFs. For the 攻守 PDF specifically, run the audit twice (separated by a re-conversion if the audit tool reports any irregularity) and confirm SHA-256 stability of the PDF file before treating its page anchors as stable. Provisionally draft the two new source-matrix rows in `_corpus_planning/05_source_matrix.md` but do NOT mark `quotable: yes` until Phase 0 completes.
2. **Delta-table authoring (read-only swarm).** Launch two parallel `Explore`-style subagents:
   - Agent A reads the 安道全 2023 3rd-edition PDF cover-to-cover, indexing TOC + chapter headings + post-2014 case studies (2015 default cohort, 2020-2022 forced-redemption waves, 三线/复式 revised tactics).
   - Agent B reads the 攻守 PDF cover-to-cover, indexing 基础知识 / 交易规则 / 操作流程 / 交易策略 / 实战 sections.
   Each agent emits `{topic, pp_range, candidate_action, candidate_target_card_or_new_basename}` JSON without writing any card. A third agent (or Claude lead) merges the two streams against the 24-card inventory, producing the Section-A and Section-B drafts.
3. **Codex pressure-test (`/humanize:ask-codex`).** Submit the merged delta-table to Codex with explicit arbitration prompts: (a) for every `UPGRADE_PRIMARY` row, "is the 3rd edition citing genuinely superseding content or is this churn?"; (b) for every `target_subcorpus ∈ {11, 08+11}` row, "is this operational/credit-risk content that belongs in subcorpus 11 with a cross-link from 08, mirroring the v11 Round 9 AC-20 Phase A/B precedent?"; (c) for every `new_cards_proposed` row, "is this topic genuinely uncovered by the existing 24 cards, or does it fold into an existing card via `ADD_SUPPORTING`?". Codex's verdicts are committed back into the `justification` column.
4. **Artifact governance.** The delta-list becomes the *single source of truth* for Phase 1 onward. No `cb-*.md` card is touched unless it appears in Section A with `action ≠ NO_CHANGE`. No new card is authored unless it appears in Section B. No source-matrix row activation (`quotable: yes`) occurs unless ≥1 card references the new source via the delta-list. The `_phase_0_delta_list.md` artifact is deleted only after the final GT-AC-7 cross-vertical Codex review (Step 6 of the original idea) signs off on the closed vertical.

**Affected components:**
- `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` — new transient planning artifact (deleted at closure).
- `.claude/knowledge/08_convertible_bonds/_source_role_map.md` — updated post-Phase-0 with new chapter-index sections for each activated new PDF and per-card row additions reflecting Section-B new cards.
- `_corpus_planning/05_source_matrix.md` — two new rows (provisional after Step 1, activated after Phase 0 if Section-A/B references them).
- `scripts/kb/lint_cards.py` + `scripts/kb/build_manifest.py` — optional per-08 FM006 vocabulary extension (deferred to the post-closure cleanup; see Alt-4 for the institutional pattern).
- `volumes/cb-volume-draft.md` + `volumes/cfa-quick-read-cb-volume-outline.md` — updated to surface Section-B new cards in their topical chapters; the `volumes/dist_volumes/cb-book.html` rebuild is the last step before sign-off.

**Key decision point:** whether `primary-anduquan` (the existing per-08 stance) admits both the 2014 2ed and 2023 3ed under a single label, or splits into `primary-anduquan-2ed` and `primary-anduquan-3ed`. Recommendation: keep the single `primary-anduquan` stance during Phase 1 (let page-ranges in `_source_role_map.md` carry edition-discrimination), then ratify any split as a follow-on Tri-Anchor refresh (Alt-4) only if Codex review surfaces ≥3 cards whose 2014-vs-2023 citation choice is genuinely controversial.

**Handoff to `/humanize:gen-plan`:** Once Phase 0 completes and the delta-list is approved by the user, the gen-plan invocation translates Section-A actions into per-card AC-### entries (one AC per card-amendment or new-card-authoring task) and Section-B rows into batch authoring AC-### entries grouped by `proposed_source_stance`. The plan also enumerates: source-matrix row activations as a single AC; manifest MIN_CARDS bump from 214 to `214 + |Section-B|`; volume/outline updates; final GT-AC-7 Codex review as the closure AC.

### Objective Evidence

- `_corpus_planning/05_source_matrix.md` carries 31 data rows with `audit_rating`, `quotable`, `primary_or_supporting`, and `source_sha256` columns — the authoritative registry gating all citations and the natural locus for the two new PDF rows.
- `.claude/knowledge/08_convertible_bonds/_source_role_map.md` documents per-card Primary-anchor spans + Supporting-anchor spans + Coverage verdict (24 rows reverse-engineered from existing cards' frontmatter); the delta-list extends rather than supplants this structure.
- `tools/audit_pdf_quality.py` (429 LOC) is a mature Stage-A audit gate emitting SCAN/POOR/OK/GOOD verdicts via `pdftotext` density measurement; ready to re-use for both new PDFs.
- `scripts/kb/lint_cards.py` enforces per-subcorpus FM006 stance branches; per-08 admits `{primary-calamos, primary-despiegeleer, primary-anduquan, primary-hull, primary-lando, primary-glasserman, supporting-only}` — the Phase 0 delta-table's `proposed_source_stance` column draws from this enum (extension to new stances deferred to Alt-4).
- `scripts/kb/build_manifest.py` (736 LOC) mirrors lint_cards.py per-subcorpus stance branches for defense-in-depth and carries the AC-9.2 retraction policy (SHA256 mismatch / audit-rating downgrade → `deliverable_ready: false`).
- `v11 Round 9 AC-20 Phase A/B` precedent (STATUS.md): 5 substantive content-card `future-11` deferrals from subcorpus 05 (equity) were rewritten with concrete `rm-*` cross-links following Codex arbitration; ~30 infrastructure `future-11` references rewritten across `_style_guide.md` / `_dependency_order.md`. This IS the direct precedent for "delta-classification before authoring" — only the explicit table format is new.
- `v10 Round 6` precedent (STATUS.md): the `ec-commodity-price-forecasting` card was authored under v10 specifically to close the prior 05 equity `future-02 Economics` deferral via cross-link rewrite in `eq-cyclicality-and-cycle-adjustment.md` — proves that the delta-classification pattern can introduce new cards in one vertical to discharge deferrals from another.
- `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` documents the 7-element per-08 stance enum as a durable standalone record — the `proposed_source_stance` column in Section B references this exact vocabulary.
- SCOPE-001/002/003 diagnostics in `scripts/kb/_lint_misc_gates.py` enforce role-map ↔ card-set symmetry, automatically catching any Section-A or Section-B action that fails to update `_source_role_map.md` in lockstep.
- CITE-003 (`quotable: no` → ERROR) and CITE-004 (`audit_rating` not OK/GOOD → ERROR) in `scripts/kb/lint_cards.py` automatically gate citation activation; the delta-table's `UPGRADE_PRIMARY` action cannot land until the new source's matrix row reaches `quotable: yes`, which only happens once Phase 0 confirms ≥1 card references it.
- No prior delta-table artifact exists in the repo (verified by grep `*delta*` and `*upgrade*` — zero matches); the `_phase_0_delta_list.md` file is the one genuinely novel artifact, BUT its lifecycle (transient planning doc deleted at closure) and content (rows referencing existing card basenames + matrix rows) reuse established repo patterns end-to-end.
- The Codex GT-AC-7 final cross-vertical review pattern is documented across v10/v11 plans + STATUS.md as the closure gate; the delta-table is reviewable by Codex at two distinct points (Phase 0 Codex pressure-test + Step 6 final review), giving belt-and-suspenders coverage against scope creep.

### Known Risks

- **EPUB-to-PDF pagination instability** for the 攻守 PDF: re-running the conversion may produce different page anchors, invalidating any `pp.<N-M>` citations. Mitigation: in Step 1, audit the PDF twice (once on the as-delivered file, once after re-extraction via a deterministic tool) and require SHA-256 file-stability + ≤±1-page anchor stability before the matrix row is marked `quotable: yes`. If unstable, Section A and Section B simply omit any rows that would cite 攻守 and the 攻守 branch is deferred to a follow-on plan with a clean publisher PDF.
- **Citation supersession conflict** for 安道全 2014→2023: the 3 existing 08 cards that already cite the 2014 2ed (per `_source_role_map.md` table) may need their `Primary raw source:` upgraded to the 2023 3ed if Codex finds the new edition contradicts (not merely extends) the 2014 content. Risk: ambiguous border cases where 2014 and 2023 cover the same topic with different framing. Mitigation: the delta-table's `justification` column carries Codex's verdict per affected card, and the `target_subcorpus = 08` action `UPGRADE_PRIMARY` with explicit `new_pp_range` makes the choice auditable.
- **Cross-vertical scope creep** into subcorpus 11 (or 06/07): the new PDFs may contain operational-risk / credit-migration / regulatory-event content that genuinely belongs in 11. Risk: over-stuffing 08 if Codex is permissive. Mitigation: the `target_subcorpus ∈ {08, 11, 08+11}` column forces an explicit per-row choice; any row with `target_subcorpus ≠ 08` triggers parallel authoring in 11 with the established `[[card-name]]` cross-link syntax + EDGE-002 validation (Alt-3 codifies this).
- **Delta-table staleness during the RLCR loop**: if the loop spans multiple rounds and source-matrix rows shift between rounds (e.g. an audit-rating downgrade), the delta-table's `new_pp_range` references could become stale. Mitigation: the loop's first round always re-runs `tools/audit_pdf_quality.py` against the activated rows and rejects the round if any audit verdict changes.
- **MIN_CARDS gate re-scaling**: bumping `MIN_CARDS` from 214 to `214 + |Section-B|` (estimate 8–20 new cards) requires re-running `scripts/kb/smoke_manifest_scaling.py`; if any required-predicate query exceeds the 50ms median SLA or the 200ms hard threshold, the closure stalls. Mitigation: include a smoke-test run as an explicit AC in the gen-plan output.
- **Linter ↔ delta-table drift**: if a card is amended without the corresponding `_source_role_map.md` row update, SCOPE-001 fires; if the role-map carries a row for a card that doesn't exist, SCOPE-002 fires. Risk: easy to forget the role-map update under time pressure. Mitigation: the gen-plan output explicitly bundles "card amendment" + "role-map row update" into a single AC per row, not separate ACs.

## Alternative Directions Considered

### Alt-1: By-Source Serial Cascade

- Gist: Drive PDF #1 (安道全 2023 3rd ed.) through the full audit→read→matrix→cards→validate→closure pipeline FIRST and complete its own GT-AC-7 Codex review and version-family bump (e.g. v1-Round-5 continuation or a new v12-08 plan), THEN repeat the entire pipeline for PDF #2 (攻守 PDF). Two narrow plans/rounds instead of one wide one. PDF #2's pagination-stability risk cannot block or contaminate PDF #1.
- Objective Evidence:
  - STATUS.md documents the v5/v6 split on subcorpus 03 ("AC-67..AC-83 closed across continuation-plan v5 Rounds 0-21 plus the v6 closure loop") — established precedent for intra-vertical multi-round closure on a single subcorpus.
  - 10 closed verticals each carry their own version-family + round number (v1 Round 4 for 08, v10 Round 6 for 02, v11 Round 9 for 11), proving the per-vertical cadence.
  - `tools/audit_pdf_quality.py` is a completed gate (AC-1) with 12 PDFs/EPUBs already audited; runs independently per file.
  - `scripts/kb/smoke_manifest_scaling.py` MIN_CARDS scaffold is bumped per closure (history: 66→114→136→151→167→192→214), so serial bumps are routine.
- Why not primary: Pure sequencing — does not shape WHAT gets authored or how editions are reconciled; the Diff-First primary subsumes the substantive design questions (supersession, duplication, cross-vertical) while Alt-1 only answers "in what order do we touch the two files." Alt-1 also doubles the closure overhead (two Codex GT-AC-7 reviews instead of one).

### Alt-2: Edition-Aware Versioning Schema

- Gist: Introduce a new optional frontmatter field `Source edition lineage:` tracking which edition was authoritative AT card-author time, paired with a new `_corpus_planning/06_edition_lineage.md` registry mapping each source PDF to publication year + edition number + previously-cited editions, plus a new `EDITION-001` lint diagnostic that flags cards whose primary source has a registered superseding edition but no edition-decision declaration. Generalizes beyond 安道全 to future Calamos / DeSpiegeleer / Hull edition refreshes.
- Objective Evidence:
  - `_corpus_planning/05_source_matrix.md` already carries an `edition` column on every source row — natural data source for the lineage registry.
  - `Version family:` frontmatter is REQUIRED on every card and lists editions in prose; the new `Source edition lineage:` field formalizes the *decision rationale* alongside the version listing.
  - `lint_cards.py` has 49 diagnostic codes across 12 categories; a new `EDITION-###` family fits the convention. Diagnostic-add LOC is ~20-30 (per FM006 precedent at lines 1302-1334 for per-08).
  - Crepey row was extended from `subcorpora: 06` to `subcorpora: 06, 11` as an explicit scope-change event in v11 — precedent for tracking edition/scope deltas through the matrix.
  - The SQLite `cards` table (build_manifest.py lines 1298-1324) is extensible; adding `source_edition_lineage TEXT` is a one-line schema change.
- Why not primary: Higher implementation surface (~100-150 LOC + new registry + new diagnostic + retrofit of 219 existing cards with the new field), MEDIUM confidence on the field syntax (no prior art for card-level edition-decision metadata), and the primary's lighter-weight delta-table captures the same supersession decisions on this immediate 08 ingest without committing to a permanent schema change.

### Alt-3: Two-Vertical Co-Edit (08 + 11)

- Gist: Classify every candidate fact from the new PDFs into one of three buckets — `{08-only, 11-only, 08-and-11-with-cross-link}` — before card authoring. Operational-risk taxonomies for forced redemption / 下修博弈 / coupon-skip and credit-migration drivers for CB issuers (Chinese-market post-2014 events) likely belong in subcorpus 11 (just closed v11 Round 9) with cross-link from 08, not over-stuffed into 08. The same swarm read produces TWO card-set deltas (08-delta + 11-delta) validated together in one combined GT-AC-7 review.
- Objective Evidence:
  - Crepey-Bielecki-Brigo row in `_corpus_planning/05_source_matrix.md` is `subcorpora: 06, 11` (dual authorization), proving the matrix supports dual-vertical sourcing.
  - SCOPE-001/002/003 lint diagnostics enforce role-map ↔ card-set symmetry across all 10 closed verticals — automatically catches any 11-card authored without the matching `_source_role_map.md` row update.
  - `[[card-name]]` cross-link syntax + EDGE-002 target-existence validation are in production (`rm-portfolio-xva-aggregation.md` cross-links to 06 and 09 cards).
  - v11 Round 9 AC-20 Phase A/B rewrote 5 substantive content-card `future-11` deferrals from 05 equity with concrete `rm-*` cross-links — direct precedent for cross-vertical card-pair authoring.
  - Grep of existing `cb-*.md` files for `operational\|credit.*migration\|event.*risk` yields zero hits — operational-risk content is a genuine gap in 08 where the new PDFs are likely to add depth.
- Why not primary: Expands the swarm + Codex review surface to two closed verticals, doubling role-map updates and risking 11 regression. The primary's delta-table can include `target_subcorpus ∈ {08, 11, 08+11}` as a single column — capturing the cross-vertical decision without forcing parallel card authoring as the default workflow.

### Alt-4: Tri-Anchor CB Vertical Refresh

- Gist: Extend the per-08 FM006 stance vocabulary (currently 7 elements `{primary-calamos, primary-despiegeleer, primary-anduquan, primary-hull, primary-lando, primary-glasserman, supporting-only}`) by adding `primary-anduquan-3ed` and (post-audit) `primary-tao-tao-hai` (饕餮海 PDF), following the v10 per-02 tri-anchor and v11 per-11 bi-anchor patterns. Mirror in `build_manifest.py`, add 4-6 fixtures, extend `_source_role_map.md` and `_corpus_planning/07_subcorpus_08_stance_vocabulary.md`. Codifies the post-ingest stance architecture as a durable invariant.
- Objective Evidence:
  - `lint_cards.py:1302-1334` already implements the per-08 FM006 branch with 7 admissible values; the extension pattern is well-trodden.
  - `lint_cards.py:1032-1078` (per-02 tri-anchor), `:1079-1134` (per-11 bi-anchor), `:1135-1234` (per-10 v12 tetra-anchor with FM006-COUPLING strict startswith) provide four reference implementations.
  - 12 fixtures for per-02 + 17 fixtures for per-11 establish the test-coverage template.
  - `lint_cards.py:1357` Chinese-character regex `[\w./_\-一-鿿（）()\s&,]+\.pdf` already handles CJK filenames — no Unicode infrastructure work needed.
  - The "inventory-exact" rule for per-08 (only stances currently used by ≥1 card are admitted) means this work logically follows the primary's card authoring, not precedes it.
- Why not primary: Stance vocabulary is INVENTORY-EXACT — cards must cite a stance before it can be admitted into the FM006 branch — so this work is *sequenced AFTER* the primary's Phase 1 card authoring completes. Alt-4 is the natural post-closure architectural cleanup, not a competing primary; the primary's `proposed_source_stance` column in the delta-table already anticipates which new stances will need admission.

### Alt-5: Audit-First Canary Gate

- Gist: Two-stage audit gate. Stage A is the existing `tools/audit_pdf_quality.py` (text-density / SCAN/POOR/OK/GOOD verdict). Stage B is a NEW pagination-stability check that runs only for PDFs flagged `derived_from: epub` in a new source-matrix column. Stage B re-runs the EPUB→PDF conversion and verifies that chapter anchors land on the same page numbers across two runs; a fail marks the source-matrix row `quotable: no` and short-circuits the 攻守 branch, forcing fallback to 安道全-only ingest. New diagnostic `CITE-014: EPUB-derived PDF failed pagination-stability audit`.
- Objective Evidence:
  - `tools/audit_pdf_quality.py` (430 LOC) is a mature Stage A implementation emitting verdicts via `pdfinfo` + `pdftotext`, with timeout-safe subprocess calls and `AuditResult` dataclass output.
  - `_corpus_planning/05_source_matrix.md` has 10 columns; an 11th `derived_from` column is schema-compatible (existing validators ignore unknown columns).
  - The CFA_note_2 / CFA_note_2.ocr.pdf dual-row pattern (matrix lines 217 + 228) validates "raw + derived" source registration (raw is SCAN, derived is GOOD).
  - DEC-2 EPUB-blacklist enforcement via CITE-003 + EPUB-001..003 diagnostics is precedent for source-level rejection.
  - `scripts/kb/check_source_matrix.py` (139 LOC) parses the markdown table into row dicts; `EXPECTED_COLUMN_COUNT = 10` is the single integer to bump.
- Why not primary: Introduces a NEW tool (`tools/pagination_stability_check.py`) + schema extension with MEDIUM confidence on Stage B specifics (no prior pagination-stability code in the repo; conversion-tool availability unconfirmed). The primary's Phase 0 Step 1 already gates citation activation via the existing Stage A audit verdict, with Alt-5 cleanly deferrable as a pre-Phase-0 fail-fast preflight check (it fires before Phase 0 begins, not as the workflow's organizing principle).

## Synthesis Notes

The five alternatives fold into the Diff-First primary at distinct phases without conflict. **Alt-5 (Audit-First Canary)** runs *inside* Phase 0 Step 1 as the gate determining whether the 攻守 PDF enters the delta-table at all — a Stage B failure simply means Section A and Section B omit any rows that would cite 攻守, with no further workflow change. **Alt-1 (By-Source Serial Cascade)** describes how to *partition* the delta-table if it grows beyond a single RLCR-loop's comfortable scope: Section A and Section B can be split by `primary_pdf` and executed across two sequential plans (v12-08-A for 安道全, v12-08-B for 攻守), preserving fail-isolation. **Alt-3 (Two-Vertical Co-Edit)** is directly encoded in the delta-table as the `target_subcorpus ∈ {08, 11, 08+11}` column — making cross-vertical decisions explicit row attributes rather than a separate workflow, with the v11 AC-20 Phase A/B cross-link pattern reused verbatim for any `08+11` row. **Alt-4 (Tri-Anchor Refresh)** is the post-Phase-1 cleanup pass that ratifies any new stance values surfaced during card authoring (e.g. `primary-anduquan-3ed`, `primary-tao-tao-hai`) into the per-08 FM006 vocabulary, with `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` updated as the final ratification step before GT-AC-7 review. **Alt-2 (Edition-Aware Versioning Schema)** is a future-looking extension whose bootstrap data is exactly the delta-table's `justification` column: if the user wants supersession decisions to be discoverable for the *next* edition refresh (Calamos ed.2, DeSpiegeleer ed.2), the `Source edition lineage:` field and `EDITION-001` diagnostic can be added as a follow-on plan whose seed data comes from this Phase 0 artifact. The primary is therefore the minimum-viable spine; each alternative is a clean enrichment that does not require re-architecting the spine.

--- Original Design Draft End ---
