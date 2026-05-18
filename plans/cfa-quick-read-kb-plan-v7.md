# CFA Quick-Read KB Plan v7 — Quantitative Methods Vertical Closure (Subcorpus 01)

## Goal Description

Author the seventh Codex-verified-complete vertical of the CFA Level 1 quick-read series: subcorpus 01_quantitative_methods. Follow the proven 08 prototype methodology with two adaptations established by 03's closure (post-Option-D backing-card-link pattern + `_source_role_map.md` source-role discipline). Target outcome: 8–12 new deliverable-ready cards (atop the existing prototype `qm-multiple-linear-regression-foundations.md`) under a hard candidate-universe cap of 13 cards (1 prototype + 12 dependency-order siblings), bringing subcorpus 01 to 9–13 total cards and the aggregate manifest to 147–151 cards (139 measured baseline + 8–12 new), anchored on `notes/CFA_note_2.ocr.pdf` (primary) and `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.1 (supporting). Closure includes a standalone 3-chapter QM volume outline + draft with TRANS-001 backing-card-link coverage and H3-count consistency, a new `understanding-quantitative-methods` skill router, full 15-gate stack green, INDEX.md promotion to 7 closed verticals, and a bounded cross-link pass that ADDS new `Repo touchpoints:` entries to the two already-named 05 cards (which today reference future-01 only in `Out of scope:` prose).

## Baseline state (verified at plan generation)

- `.claude/knowledge/01_quantitative_methods/_dependency_order.md` declares only 1 card on disk (`qm-multiple-linear-regression-foundations.md`). Its narrative section lists 12 sibling basenames (`qm-anova-table.md`, `qm-goodness-of-fit-r2-adj-r2.md`, `qm-aic-bic-model-selection.md`, `qm-regression-hypothesis-tests.md`, `qm-regression-assumption-violations.md`, `qm-influence-analysis-leverage.md`, `qm-time-series-foundations.md`, `qm-arch-conditional-heteroskedasticity.md`, `qm-penalized-regression-lasso.md`, `qm-decision-trees-and-roots.md`, `qm-projection-and-dimensionality-reduction.md`, `qm-structured-data-ml.md`) as DEP-004-deferred candidates. Total planned candidate universe = 13 cards (prototype + 12 candidates), hard-capped per user decision. The DAG must be expanded card-by-card in lockstep with each card's authoring commit.
- Prototype card uses `Source Stance: primary-cfa-notes`, citing `notes/CFA_note_2.ocr.pdf pp.1-2` (primary) + Vol.1/pp.300-360 (supporting). Body inline citations use the wording `CFA_note_2 notes pp.N-M` rather than the full PDF path; AC-2 + AC-4 normalize this during Batch 0.
- `scripts/kb/smoke_manifest_scaling.py` sets `MIN_CARDS = 136`. Current FTS5 manifest holds 139 cards (the QM prototype is already indexed); post-closure target is 147 (lower bound: 8 new) to 151 (upper bound: 12 new).
- `.claude/knowledge/INDEX.md` line 13 still tags 01 as `empty | 0` with a stale Glasserman reference; the closure must rewrite that row to show the actual closed-card count (9–13) and the actual sources.
- `_corpus_planning/05_source_matrix.md` row 168 authorizes CFA L1 Vol.1 (subcorpora 01,03,05,06,07,08,09) and row 175 authorizes `notes/CFA_note_2.ocr.pdf` (GOOD 1683.2 cpp, subcorpora 01,02,03,04,05,06,07,09,11,12,17). No new source-matrix rows required.
- 05 cards `eq-equity-cost-of-capital-estimation.md` and `eq-fama-french-construction-at-security-level.md` reference future-01 in their `Out of scope:` prose (e.g., "Fama-MacBeth regression machinery (deferred to future-01 Quantitative Methods)") and in body prose, but they do NOT currently list any 01 path in `Repo touchpoints:`. AC-13 ADDS new `Repo touchpoints:` entries; it does not "retain" existing ones.
- The 01 prototype card itself declares `Repo touchpoints:` to those two 05 cards (forward direction) and `edges: applies_to:.claude/knowledge/05_equity/...`.

## Acceptance Criteria

- **AC-1**: Pre-authoring source-span audit + per-card source-role map authored with evidence-level rigor.
  - Positive Tests (expected to PASS):
    - `_source_role_map.md` exists at `.claude/knowledge/01_quantitative_methods/_source_role_map.md` with 13 rows — the prototype plus the 12 sibling candidates from the dependency-order narrative. Each row records: (a) card basename, (b) exact `notes/CFA_note_2.ocr.pdf` page span (e.g., `pp.4-6`) — not a broad band, (c) the topic-taxonomy topic label or verbatim OCR header from `_cfa_note_2_topic_taxonomy.json` matching that span, (d) CFA Vol.1 page span if verifiable (e.g., `Vol.1/pp.315-322`) or the literal sentinel `Vol.1 SUPPORTING NOT VERIFIED`, (e) coverage verdict ∈ {`sufficient`, `thin-defer`, `collapse-into:<other-card>`}, (f) source-stance ∈ {`primary-cfa-notes`, `primary-cfa`}, (g) one-sentence reason stating whether the source PROVES, ASSERTS, or DECOMPOSES the card's core formulas/claims.
    - Example row schema (rendered as a markdown table or YAML-equivalent block): `card: qm-arch-conditional-heteroskedasticity | primary_span: pp.12-14 | topic_label: "ARCH / GARCH conditional variance" | vol1_span: Vol.1 SUPPORTING NOT VERIFIED | verdict: sufficient | stance: primary-cfa-notes | reason: notes ASSERT the conditional-variance recursion without proof; card states the recursion and labels the gap`.
    - Cards marked `thin-defer` are removed from Batch 2 scope and from `_dependency_order.md`. Cards marked `collapse-into:<other-card>` (e.g., `qm-projection-and-dimensionality-reduction → collapse-into: qm-structured-data-ml`) are not authored as separate files; their material is folded into the target card and noted in the target card's `Out of scope:` field.
  - Negative Tests (expected to FAIL):
    - A row whose `primary_span` is a broad band (e.g., `pp.1-10`) without a specific topic-label-matched narrower span is rejected at review.
    - A row with `verdict: sufficient` AND `vol1_span: Vol.1 SUPPORTING NOT VERIFIED` AND `stance: primary-cfa` is rejected (the stance contradicts the audit).
    - A card body whose `Primary raw source:` page span does not match its `_source_role_map.md` row is rejected.

- **AC-2**: 01 style guide authored extending the common guide.
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/01_quantitative_methods/_style_guide.md` exists, declares `Extends: ../_style_guide_common.md`, and codifies (a) symbolic-only mathematical reasoning policy (state estimator forms, derive unbiasedness conditions, do not solve numerically), (b) source-proves-vs-asserts policy (every formula block in the Mathematical Reasoning section carries an explicit `(source PROVES)` / `(source ASSERTS)` / `(source DECOMPOSES)` marker keyed to the `_source_role_map.md` row), (c) body-citation convention requiring the full PDF path `notes/CFA_note_2.ocr.pdf pp.<N-M>` in every `**Source:**` marker (no `CFA_note_2 notes` short alias), (d) the per-paragraph CITE-* citation-marker rule.
    - The file passes `scripts/kb/lint_cards.py --check-style-guide`.
  - Negative Tests (expected to FAIL):
    - A card body paragraph whose `**Source:**` marker uses the short alias `CFA_note_2 notes pp.N-M` is flagged at Codex calibration (Batch 0 normalizes the prototype's citations to the full-path form).
    - A Mathematical Reasoning block stating a result the source only asserts but without the `(source ASSERTS)` marker is flagged.

- **AC-3**: `_diagram_primitives.md` authored with 7 canonical QM primitives BEFORE Batch-0 card drafting.
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/01_quantitative_methods/_diagram_primitives.md` declares 7 primitives — `regression-scatter-and-fit`, `residual-vs-fitted-plot`, `anova-decomposition-box`, `hypothesis-test-tail-regions`, `influence-leverage-plot`, `time-series-autocorrelation-decay`, `model-selection-penalty-curve` — each with the canonical registry header `<!-- primitive: <name> -->` (NO `source:` suffix in the registry file).
    - Card instantiations across Batches 0/1/2 use the instantiation form `<!-- primitive: <name> source: _diagram_primitives.md -->` (with the `source:` suffix).
    - PRIM-001 (≤80 col), PRIM-002 (SHA256 drift), PRIM-005 (no name collision across subcorpora), PRIM-006 (no banned language) all pass for the file.
    - Each primitive is instantiated by at least one authored card; in particular, `model-selection-penalty-curve` is mandatorily instantiated by `qm-aic-bic-model-selection.md` (always authored in Batch 0).
  - Negative Tests (expected to FAIL):
    - A registry primitive that includes `source: _diagram_primitives.md` in its header is rejected (header form belongs to instantiations).
    - A primitive containing a worked numeric example (e.g., `β=0.5, R²=0.42`) is rejected by NUM-001/NUM-002 surfaces.
    - A primitive line >80 columns is rejected by PRIM-001.
    - The registry file declaring fewer than 7 primitives is rejected.

- **AC-4**: Batch 0 — 4 foundational regression cards authored, DAG-incremented, and Codex-calibrated.
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/01_quantitative_methods/qm-anova-table.md`, `qm-goodness-of-fit-r2-adj-r2.md`, `qm-aic-bic-model-selection.md`, and `qm-regression-hypothesis-tests.md` exist with `deliverable-ready: true`, instantiate at least one primitive each from AC-3 (with `qm-aic-bic-model-selection.md` instantiating `model-selection-penalty-curve` per AC-3), cite spans matching their `_source_role_map.md` rows, normalize body-citation phrasing to the full-path form (AC-2), pass the full lint stack (FM, CITE, EPUB, NUM, SEC, DENS, SKILL, EDGE, DEP, PRIM, STYLE).
    - A Codex calibration request returns AGREE or AGREE_WITH_CHANGES_APPLIED on tone/style/citation density before any Batch-1 authoring begins.
    - `_dependency_order.md` is updated in the same commit batch as each card's authoring (DEP-005 symmetry maintained throughout).
    - The prototype card's body citations are normalized to full-path form in the same Batch-0 commits.
  - Negative Tests (expected to FAIL):
    - A Batch-0 card with worked numerical examples (e.g., "If SST = 100 and SSR = 60 then R² = 0.6") is rejected by NUM-001 / NUM-002 / style review.
    - A card whose Mathematical Reasoning section paraphrases an OLS derivation the source only asserts (without `(source ASSERTS)` marker) is rejected at Codex calibration.
    - Authoring Batch 1 before the Batch-0 calibration verdict is rendered violates the gating order.
    - A commit landing a Batch-0 card file without updating `_dependency_order.md` in the same commit batch is rejected by DEP-005 on the next `--check-deps` run.

- **AC-5**: Batch 1 — 4 inference and diagnostics cards authored and DAG-incremented.
  - Positive Tests (expected to PASS):
    - `qm-regression-assumption-violations.md`, `qm-influence-analysis-leverage.md`, `qm-time-series-foundations.md`, and `qm-arch-conditional-heteroskedasticity.md` exist with `deliverable-ready: true`, pass the lint stack, declare their stance per the AC-1 source-role map, instantiate ≥1 primitive each, and update `_dependency_order.md` in lockstep with each card landing.
    - Codex calibration verdict on Batch 1 reaches AGREE or AGREE_WITH_CHANGES_APPLIED before Batch-2 authoring begins.
  - Negative Tests (expected to FAIL):
    - A card whose declared stance contradicts its AC-1 source-role-map row is rejected by review.
    - A Batch-1 card omitting the `Out of scope:` field that defers downstream extensions is flagged.
    - A card commit landing without a paired `_dependency_order.md` update fails DEP-005 on the next lint run.

- **AC-6**: Batch 2 — up to 4 extension cards authored OR explicit scope reduction documented.
  - Positive Tests (expected to PASS):
    - Any Batch-2 card landed (subset of `qm-penalized-regression-lasso.md`, `qm-decision-trees-and-roots.md`, `qm-projection-and-dimensionality-reduction.md`, `qm-structured-data-ml.md`) has its AC-1 source-role-map row showing `verdict: sufficient` AND the card body cites the row's verified primary span.
    - A scope-reduction memo at the head of `_dependency_order.md` documents which Batch-2 candidates are deferred (because AC-1 audit recorded `verdict: thin-defer`) and which are folded via `collapse-into:` (e.g., `qm-projection-and-dimensionality-reduction.md` may collapse into `qm-structured-data-ml.md`); the DAG declares only the cards that exist on disk.
    - `_dependency_order.md` is updated in lockstep with each authored Batch-2 card.
  - Negative Tests (expected to FAIL):
    - A Batch-2 card whose AC-1 row is `verdict: thin-defer` but was authored anyway is rejected at review.
    - A Batch-2 card that cites a page range outside the source-role map's verified span is rejected.
    - Declaring a card in `_dependency_order.md` whose file does not exist on disk is rejected by DEP-004.
    - Authoring both `qm-projection-and-dimensionality-reduction.md` and `qm-structured-data-ml.md` when AC-1 row records `collapse-into:` is rejected (one of them violates the collapse rule).

- **AC-7**: `_dependency_order.md` reaches final declared state with prerequisite edges covering every authored card.
  - Positive Tests (expected to PASS):
    - Every `qm-*.md` file on disk has a corresponding `- card: <name>.md` declaration.
    - Every prerequisite edge points to a card that exists.
    - The DAG is acyclic (`scripts/kb/lint_cards.py --check-deps` exits 0); DEP-001..005 all green.
    - The scope-reduction memo (if any) lives at the top of the file documenting any deferred or collapsed Batch-2 candidates.
  - Negative Tests (expected to FAIL):
    - A declared card whose file does not exist is rejected by DEP-004.
    - An undeclared card file (orphan) is rejected by DEP-005.
    - A prerequisite cycle is rejected by DEP-001.

- **AC-8**: `understanding-quantitative-methods` skill router authored.
  - Positive Tests (expected to PASS):
    - `.claude/skills/understanding-quantitative-methods/SKILL.md` exists with trigger keywords covering regression, ANOVA, R²/adjusted R², AIC/BIC, hypothesis tests, heteroskedasticity, autocorrelation, multicollinearity, influence/leverage, AR(1), ARCH, LASSO, decision trees, ML/structured-data (subset matching which Batch-2 cards landed).
    - The router lists every authored 01 card with one-line descriptions, cross-references downstream skills `understanding-equity-valuation` and `understanding-portfolio-management-and-asset-pricing`, and passes `scripts/kb/lint_cards.py --check-skills`.
  - Negative Tests (expected to FAIL):
    - A SKILL.md missing a card listed in `_dependency_order.md` is rejected by `--check-skills`.
    - A SKILL.md listing a card that is NOT in `_dependency_order.md` is rejected.
    - An empty trigger keyword set is flagged.

- **AC-9**: Standalone QM volume — outline + draft + `_chapter_overviews.md` with backing-card-link coverage and shape consistency.
  - Positive Tests (expected to PASS):
    - `volumes/cfa-quick-read-quantitative-methods-volume-outline.md` exists with 3 chapters locked per DEC-2 (Regression Foundations / Inference and Model Fit / Diagnostics and Extensions); the outline passes `scripts/kb/lint_cards.py --check-outline volumes/cfa-quick-read-quantitative-methods-volume-outline.md` and `--check-outline-topological volumes/cfa-quick-read-quantitative-methods-volume-outline.md` (DAG-consistent chapter slicing).
    - `volumes/qm-volume-draft.md` exists with 3 chapters whose H3 subsection count equals the authored 01 card count (9–13 depending on Batch-2 outcome) and follows the `_dependency_order.md` chapter slicing 1:1.
    - `.claude/knowledge/01_quantitative_methods/_chapter_overviews.md` exists with 3 per-chapter sections covering every authored 01 card 1:1 by topic-paragraph correspondence (TRANS-001 per-card identity coverage).
    - Each chapter lead in the draft cites `[Backing card](../.claude/knowledge/01_quantitative_methods/_chapter_overviews.md#chapter-N-overview)`.
    - `scripts/kb/lint_cards.py --check-document volumes/qm-volume-draft.md --strict` passes (TRANS-001 green, no `[UNCITED — verify]` warnings).
    - `scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md` passes.
  - Negative Tests (expected to FAIL):
    - A chapter lead missing a backing-card link is rejected by TRANS-001.
    - A `_chapter_overviews.md` section omitting an authored 01 card basename triggers TRANS-001 per-card identity coverage failure.
    - An H3 subsection count that does not equal the authored 01 card count is rejected at review.
    - An outline structure inconsistent with `_dependency_order.md` is rejected by `--check-outline-topological`.
    - \>11 chapters in the draft triggers VOL-002.
    - Any `[UNCITED — verify]` warning blocks the `--strict` gate.

- **AC-10**: Manifest smoke-test extended to measured post-closure card count with QM-required predicates.
  - Positive Tests (expected to PASS):
    - `scripts/kb/smoke_manifest_scaling.py` is updated so `MIN_CARDS` equals the measured non-index manifest card count after AC-9 closure (target 147 at lower bound, 151 at upper bound; the value is hard-coded from the actual measurement, not narrative).
    - The script includes ≥6 QM-required FTS5 query predicates tested against the actual FTS5 tokenization. Recommended predicates (each must return at least one 01 card hit): `multiple regression`, `ANOVA`, `adjusted R2` (note: `R2` not `R²` due to FTS5 superscript handling), `heteroskedasticity`, `autocorrelation`, `influence leverage`, `model selection`, `time series stationarity`.
    - Each predicate's query text is validated against FTS5 tokenization (predicates that fail to tokenize, e.g., bare `R²`, are rewritten with the FTS5-safe alternate spelling); smoke test exit 0.
  - Negative Tests (expected to FAIL):
    - A predicate that fails to tokenize (returns zero hits because FTS5 cannot index the symbol) is flagged before `MIN_CARDS` is raised.
    - A predicate that returns zero 01 hits despite a relevant card existing is flagged for query-text revision.
    - `MIN_CARDS` hard-coded to a narrative value (e.g., 150) without matching the measured count is rejected.

- **AC-11**: The 15-gate deterministic closure stack is green on the full corpus.
  - The 15 gates are exactly: (1) `python scripts/kb/lint_cards.py`, (2) `python scripts/kb/lint_cards.py --check-deps`, (3) `python scripts/kb/lint_cards.py --check-skills`, (4) `python scripts/kb/lint_cards.py --check-style-guide`, (5) `python scripts/kb/lint_cards.py --check-primitives`, (6) `python scripts/kb/lint_cards.py --check-outline volumes/cfa-quick-read-quantitative-methods-volume-outline.md`, (7) `python scripts/kb/lint_cards.py --check-outline-topological volumes/cfa-quick-read-quantitative-methods-volume-outline.md`, (8) `python scripts/kb/check_source_matrix.py`, (9) `python scripts/kb/check_rule_registry.py`, (10) `python scripts/kb/build_manifest.py --retraction-check`, (11) `python scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md`, (12) `python scripts/kb/lint_cards.py --check-document volumes/qm-volume-draft.md --strict`, (13) `python scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md` (regression-prevention spot-check on the prototype CB volume), (14) `python scripts/kb/smoke_manifest_scaling.py`, (15) `pytest scripts/kb/tests/ tools/tests/`.
  - Positive Tests (expected to PASS):
    - Each of the 15 commands above exits 0.
    - pytest reports all green (no failures, no errors).
  - Negative Tests (expected to FAIL):
    - Any gate exiting non-zero blocks closure verdict.
    - Any pytest failure blocks closure verdict.

- **AC-12**: INDEX.md updated to reflect 01 as the seventh closed vertical.
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/INDEX.md` row for `01_quantitative_methods/` shows `**complete**` status with the authored card count (9–13 total cards in the subcorpus depending on Batch-2 outcome; lower bound 9 = 1 prototype + 8 new, upper bound 13 = 1 prototype + 12 new).
    - The stale `Glasserman_2003_Monte_Carlo_Methods.pdf (advanced)` reference in the 01 row is replaced with the actual sources (`notes/CFA_note_2.ocr.pdf`; CFA L1 Vol.1).
    - The `## Status` header is promoted to "Seven Codex-verified-complete verticals".
  - Negative Tests (expected to FAIL):
    - An INDEX row still tagging 01 as "empty" after AC-9 closure is rejected.
    - The `## Status` header text mismatching the actual closed-vertical count (7) is rejected.

- **AC-13**: Bounded cross-vertical light pass on named 05 cards (in scope per DEC-3 resolution).
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/05_equity/eq-equity-cost-of-capital-estimation.md` and `eq-fama-french-construction-at-security-level.md` each gain new entries in their `Repo touchpoints:` list pointing to the specific 01 card(s) whose Mathematical Reasoning anchors the future-01 deferral language in their `Out of scope:` (e.g., new touchpoint `.claude/knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md` for both, plus `qm-regression-assumption-violations.md` and `qm-influence-analysis-leverage.md` where the deferral concerns regression-estimation depth).
    - Optional minor `Out of scope:` prose tightening on the same 2 cards is permitted to replace the literal phrase "future-01 Quantitative Methods" with the specific 01 card basename(s) now extant.
    - No edits to `Supporting sources:` of any 05 card (that field is PDF-only — `.md` paths are schema-invalid there).
    - No broader 05/06/09 edits.
    - The post-AC-12 aggregate manifest (147–151 cards) re-builds successfully after these edits; `--check-deps` symmetry holds for the new touchpoints (each touchpoint target exists on disk).
  - Negative Tests (expected to FAIL):
    - An attempt to add a `.md` card basename to `Supporting sources:` of any 05 card is rejected (schema violation).
    - An edit to any 05/06/09 card outside the two named 05 cards is rejected (scope creep).
    - Any retroactive change to closed-card body text beyond the optional `Out of scope:` phrase-tightening is rejected.
    - A new `Repo touchpoints:` entry pointing to a 01 card that does not exist on disk is rejected by `--check-deps`.

- **AC-14**: Final cross-vertical Codex AGREE/COMPLETE review.
  - Positive Tests (expected to PASS):
    - A single `humanize:ask-codex` review request scoped to "all authored 01 cards (8–12 new plus the normalized prototype), the 2 edited 05 cards, the new QM volume outline + draft, the new SKILL.md, and the smoke-test changes" returns AGREE or AGREE_WITH_CHANGES_APPLIED.
    - Any required changes are applied and re-reviewed until verdict is AGREE.
    - The 15-gate stack (AC-11) re-passes after final changes.
  - Negative Tests (expected to FAIL):
    - A Codex review verdict of REQUIRED_CHANGES with un-applied changes does not close the gate.
    - Targeted findings outside the named review scope are explicitly out of scope for this AC (scope creep guard).

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

The implementation authors all 12 new cards (Batches 0 + 1 + 2 with the full Batch-2 set of 4 extension cards: LASSO + decision-trees + projection/dim-reduction + structured-ML), bringing subcorpus 01 to 13 total cards and the aggregate manifest to 151. It includes a 3-chapter standalone QM volume with backing-card-link discipline (`_chapter_overviews.md` plus a volume draft with TRANS-001 coverage and H3-count == card-count consistency), 7 diagram primitives in `_diagram_primitives.md`, the full `_source_role_map.md` (13 rows) plus `_style_guide.md`, expanded `_dependency_order.md`, an `understanding-quantitative-methods` SKILL.md with rich routing surface, manifest smoke-test extended to MIN_CARDS = 151 with 8 QM predicates, INDEX.md promoted to "Seven Codex-verified-complete verticals" with 01 listing 13 cards, the bounded cross-link pass adding `Repo touchpoints:` entries to both named 05 cards (AC-13 in scope per DEC-3), and a final cross-vertical Codex review verdict of AGREE or AGREE_WITH_CHANGES_APPLIED.

### Lower Bound (Minimum Acceptable Scope)

The implementation authors 8 new cards (Batches 0 + 1 only; all 4 Batch-2 candidates are marked `thin-defer` or `collapse-into:` in AC-1's audit and deferred to a follow-on plan via the scope-reduction memo), bringing subcorpus 01 to 9 total cards and the aggregate manifest to 147. It includes a 3-chapter QM volume (chapter 3 covers diagnostics only, no extensions) with `_chapter_overviews.md` + backing-card-link coverage + H3-count == card-count consistency, 7 diagram primitives actively instantiated in `_diagram_primitives.md` (every primitive — including `model-selection-penalty-curve` mandatorily used by Batch-0's `qm-aic-bic-model-selection.md` — has at least one instantiation), the full `_source_role_map.md` (13 rows, up to 4 marked `thin-defer` or `collapse-into:`) plus `_style_guide.md`, expanded `_dependency_order.md` (declares 9 cards, scope-reduction memo at top) and SKILL.md, manifest smoke-test extended to MIN_CARDS = 147, INDEX.md updated with `9 cards` count, the bounded cross-link pass on both named 05 cards (AC-13 in scope per DEC-3 — it is only 2 cards of `Repo touchpoints:` additions; cheap insurance), and the final Codex review verdict of AGREE or AGREE_WITH_CHANGES_APPLIED.

### Allowed Choices

- Can use: stdlib-only Python tooling (per CLAUDE.md); pure-CFA source stance (`primary-cfa-notes` for cards anchored on notes pp.1-20, `primary-cfa` allowed if and only if a card's AC-1 source-role-map row records a verified Vol.1 page span); per-batch Codex calibration cadence (no AGREE verdict → no next batch); Batch 2 scope-reduction memo when AC-1 audit records `thin-defer` or `collapse-into:`; bounded 05 cross-link pass on the two pre-named cards via `Repo touchpoints:` additions plus optional minor `Out of scope:` phrase tightening; outline chapter slicing aligned with `_dependency_order.md`.
- Cannot use: new PDF dependencies (no Hastie+Tibshirani or Wasserman audit in this plan); worked numerical examples in cards or volume draft; EPUB citations (DEC-2); pandoc / PyYAML / networkx / graphviz / pydot / JavaScript frameworks / remote network / CDN assets (per CLAUDE.md); retroactive edits to closed-vertical cards beyond the two named 05 cards; edits to `Supporting sources:` of any 05/06/09 card to add `.md` paths (PDF-only schema); new linter diagnostic families (DERIV-* deferred to a separate tooling-only plan); embedded foundations chapters inside 05/09 volumes (the alternative direction is parked); volume chapter counts other than 3 (DEC-2 locks this); narrative-only MIN_CARDS values not matching the measured manifest count; card counts exceeding the 13-card candidate universe cap (DEC-1 locks this hard bound).

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

1. AC-1 (source-span audit + role map) lands first; it is gating for everything downstream. Use the topic taxonomy JSON (`_cfa_note_2_topic_taxonomy.json`) and chapter ledger (`_cfa_note_2_chapter_ledger.md`) to cross-walk each of the 12 candidate basenames to a narrow `notes/CFA_note_2.ocr.pdf` page span (e.g., `pp.4-6` not `pp.1-10`) and an attempted CFA Vol.1 span. Cards whose Vol.1 span cannot be verified record `Vol.1 SUPPORTING NOT VERIFIED` and become `primary-cfa-notes` (no Vol.1 supporting citation in body). Cards whose primary span cannot be tightened to a specific topic (within the broad pp.1-10 / pp.11-20 ledger bands) are flagged `thin-defer` or `collapse-into:<other-card>`.
2. AC-2 and AC-3 (style guide + diagram primitives) land before any Batch-0 authoring. The primitives library anchors the visual stance early and prevents PRIM-002 drift across batches. Note the registry-vs-instantiation header form distinction: registry primitives use `<!-- primitive: <name> -->`; card instantiations use `<!-- primitive: <name> source: _diagram_primitives.md -->`.
3. Batches 0–2 use the established `/humanize:ask-codex` calibration cadence: each batch ends with a Codex review request, and the next batch begins only after the verdict is AGREE or AGREE_WITH_CHANGES_APPLIED with changes applied. `_dependency_order.md` updates ride in the same commit batch as each card's authoring, never lagging.
4. AC-9 (volume + chapter overviews + outline) lands AFTER all cards are in the manifest; the `_chapter_overviews.md` per-card identity coverage check (TRANS-001) requires the cards to exist first; `--check-outline-topological` further requires the outline chapter slicing to match `_dependency_order.md`.
5. AC-13 (bounded cross-link pass) lands only after AC-12, so the 05 edits' new `Repo touchpoints:` entries point to manifested 01 card basenames. DEC-3 has been resolved to "execute now"; the cross-link pass is unconditional in this plan.
6. AC-14 (final Codex review) is the single closure gate; any REQUIRED_CHANGES from it loop back into AC-3..AC-9 as targeted fixes, then re-run the 15-gate stack.

### Relevant References

- `.claude/knowledge/08_convertible_bonds/` — methodology prototype (DAG, style guide, diagram primitives, batch sequencing, SKILL.md).
- `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` + `volumes/fra-volume-draft.md` — post-Option-D backing-card-link pattern + TRANS-001 reference.
- `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` + `_style_guide.md` — source-stance discipline reference (01 uses a single-source-family variant of this pattern).
- `.claude/knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md` — symbolic-reasoning template; the body-citation phrasing (e.g., `CFA_note_2 notes pp.1-2`) is normalized to full-path citations during AC-4 Batch-0.
- `notes/CFA_note_2.ocr.pdf`; `.claude/knowledge/_cfa_note_2_chapter_ledger.md`; `.claude/knowledge/_cfa_note_2_topic_taxonomy.json` — primary source + topic-taxonomy / page-span maps.
- `_corpus_planning/05_source_matrix.md` rows 168 + 175 — source authorization (no edits required).
- `scripts/kb/lint_cards.py` (49 codes / 12 families) + `scripts/kb/smoke_manifest_scaling.py` + `scripts/kb/check_volume_citations.py` + `scripts/kb/check_source_matrix.py` + `scripts/kb/check_rule_registry.py` + `scripts/kb/build_manifest.py` — gate stack to exercise.
- `.claude/knowledge/INDEX.md` line 13 — stale row to rewrite.
- `.claude/knowledge/05_equity/eq-equity-cost-of-capital-estimation.md` + `eq-fama-french-construction-at-security-level.md` — `Out of scope:` prose references future-01; AC-13 adds `Repo touchpoints:` and optionally tightens prose.

## Dependencies and Sequence

### Milestones

1. **Milestone 1 — Pre-Authoring Foundations (gates everything downstream)**
   - Phase A (AC-1): Author `_source_role_map.md` with per-card narrow page-span audit + topic-label evidence + coverage verdict + source-proves/asserts reason; flag `thin-defer` and `collapse-into:` candidates.
   - Phase B (AC-2): Author `_style_guide.md` (symbolic-only, source-proves-vs-asserts, full-path body citation).
   - Phase C (AC-3): Author `_diagram_primitives.md` with 7 canonical primitives.

2. **Milestone 2 — Batch 0 Foundational Cards (with DAG lockstep)**
   - Phase A (AC-4 authoring + AC-7 incremental): Author 4 cards (`qm-anova-table`, `qm-goodness-of-fit-r2-adj-r2`, `qm-aic-bic-model-selection`, `qm-regression-hypothesis-tests`); update `_dependency_order.md` in lockstep with each card; normalize prototype's body citations to full-path form.
   - Phase B (AC-4 calibration): Codex calibration on Batch 0; apply changes if any.

3. **Milestone 3 — Batch 1 Inference and Diagnostics Cards (with DAG lockstep)**
   - Phase A (AC-5 authoring + AC-7 incremental): Author 4 cards (`qm-regression-assumption-violations`, `qm-influence-analysis-leverage`, `qm-time-series-foundations`, `qm-arch-conditional-heteroskedasticity`); update `_dependency_order.md` in lockstep.
   - Phase B (AC-5 calibration): Codex calibration on Batch 1.

4. **Milestone 4 — Batch 2 Extension Cards or Scope Reduction (with DAG lockstep)**
   - Phase A (AC-6 authoring or memo + AC-7 incremental): Author up to 4 cards per AC-1 `verdict: sufficient` rows OR write the scope-reduction memo at the head of `_dependency_order.md`; update `_dependency_order.md` to its final state.

5. **Milestone 5 — Skill, Volume, Manifest Closure**
   - Phase A (AC-8): Author `understanding-quantitative-methods` SKILL.md.
   - Phase B (AC-9): Author `_chapter_overviews.md` + volume outline + volume draft.
   - Phase C (AC-10): Extend `smoke_manifest_scaling.py` MIN_CARDS to the measured post-closure count + add 6–8 tokenization-validated predicates.
   - Phase D (AC-11): Run the 15-gate stack; remediate failures.
   - Phase E (AC-12): Update INDEX.md row + status header.

6. **Milestone 6 — Cross-Link Pass + Final Review**
   - Phase A (AC-13): Bounded cross-link pass on the two named 05 cards via `Repo touchpoints:` additions.
   - Phase B (AC-14): Final cross-vertical Codex AGREE/COMPLETE review; apply changes; re-run gates.

Dependencies: Milestone 1 gates Milestones 2–4 (foundational artifacts must exist before card authoring). Milestone 2 gates Milestone 3 (Batch-0 calibration must verdict AGREE before Batch 1). Milestone 3 gates Milestone 4. Milestones 2–4 gate Milestone 5 (volume + manifest closure requires all cards present). Milestone 5 gates Milestone 6 (cross-link edits must reference manifested cards).

## Task Breakdown

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task1 | Pre-authoring source-span audit: cross-walk 12 candidate basenames (plus prototype) to narrow `notes/CFA_note_2.ocr.pdf` page spans + attempt CFA Vol.1 span verification + emit per-card verdicts via topic taxonomy JSON | AC-1 | analyze | - |
| task2 | Author `_source_role_map.md` (13 rows: card / primary_span / topic_label / vol1_span / verdict / stance / source-proves-vs-asserts reason) | AC-1 | coding | task1 |
| task3 | Author `_style_guide.md` (extends common, symbolic-only, source-proves-vs-asserts marker policy, full-path body-citation policy) | AC-2 | coding | task1 |
| task4 | Author `_diagram_primitives.md` with 7 canonical QM primitives in registry header form `<!-- primitive: <name> -->` | AC-3 | coding | task3 |
| task5 | Author Batch-0 cards (qm-anova-table, qm-goodness-of-fit-r2-adj-r2, qm-aic-bic-model-selection, qm-regression-hypothesis-tests) and update `_dependency_order.md` in lockstep with each card; normalize prototype body citations to full-path form | AC-4, AC-7 | coding | task2, task3, task4 |
| task6 | Codex calibration review on Batch 0 (tone/style/citation density/primitive reuse/source-proves-vs-asserts markers) | AC-4 | analyze | task5 |
| task7 | Author Batch-1 cards (qm-regression-assumption-violations, qm-influence-analysis-leverage, qm-time-series-foundations, qm-arch-conditional-heteroskedasticity) and update `_dependency_order.md` in lockstep | AC-5, AC-7 | coding | task6 |
| task8 | Codex calibration review on Batch 1 | AC-5 | analyze | task7 |
| task9 | Author Batch-2 cards (up to 4 per AC-1 `verdict: sufficient` rows; honoring `collapse-into:` directives) OR write scope-reduction memo; update `_dependency_order.md` to final state | AC-6, AC-7 | coding | task8 |
| task10 | Author `understanding-quantitative-methods` SKILL.md | AC-8 | coding | task9 |
| task11 | Author `_chapter_overviews.md` + volume outline (chapter slicing aligned with `_dependency_order.md`) + volume draft (H3 subsection count == authored 01 card count, 3 chapters with backing-card-link discipline) | AC-9 | coding | task9, task10 |
| task12 | Extend `smoke_manifest_scaling.py` (MIN_CARDS = measured post-closure count + 6–8 tokenization-validated QM predicates) | AC-10 | coding | task11 |
| task13 | Run the 15-gate deterministic stack; remediate any failures | AC-11 | coding | task11, task12 |
| task14 | Update `.claude/knowledge/INDEX.md` (01 row + ## Status header) | AC-12 | coding | task13 |
| task15 | Bounded cross-link pass on the 2 named 05 cards via `Repo touchpoints:` additions; optional minor `Out of scope:` prose tightening | AC-13 | coding | task14 |
| task16 | Final cross-vertical Codex AGREE/COMPLETE review on 01 closure surface (all authored 01 cards including normalized prototype + edited 05 cards + new volume outline+draft + SKILL.md + smoke-test changes) | AC-14 | analyze | task15 |
| task17 | Apply any AC-14 changes; re-run the 15-gate stack | AC-14 | coding | task16 |

## Claude-Codex Deliberation

### Agreements

- The 13-card candidate universe (1 prototype + 12 dependency-order siblings) is the planning anchor and hard cap (DEC-1 resolved as Hard bound). AC-1 audit can shrink the actually-authored count within the 8–12 new-card range but cannot exceed it.
- `_source_role_map.md` is a worthwhile addition even though global lint does not require it (defends against citation-discipline drift).
- 3-chapter QM volume (Foundations / Inference and Fit / Diagnostics and Extensions) is the natural partition; chapter count locked at 3 (DEC-2 resolved).
- Batch 0 should be 4 cards (foundational regression) before any inference/ML work to lock notation + citation style early.
- `MIN_CARDS` must be measured (current 139 + 8–12 new = 147–151), not hard-coded from narrative.
- `_dependency_order.md` must expand in lockstep with each card commit (DEP-005), not lag the batch.
- The light cross-link pass should be bounded to the two already-named 05 cards in this plan; broader retroactive 05/09 edits are out of scope.
- Body citations standardize on the full path `notes/CFA_note_2.ocr.pdf pp.<N-M>` (DEC-4 resolved); prototype citations are normalized during Batch 0.
- Cross-card references in AC-13 use `Repo touchpoints:` (not `Supporting sources:`, which is PDF-only by schema).

### Resolved Disagreements

- **Source-stance uniformity (Codex round-0 challenge)**: Resolved by adopting `primary-cfa-notes` as the default and `primary-cfa` only on a per-card basis where AC-1 audit verifies a Vol.1 page span. The decision lives in `_source_role_map.md` (AC-1), not in the plan body.
- **DERIV-* linter family (mentioned in draft as Alt-3)**: Resolved out of scope for v7; the symbolic-first authoring stance lives in `_style_guide.md` (human-review enforcement). Tooling promotion deferred to a separate plan.
- **138 vs 139 manifest baseline**: Resolved in favor of measured count (139). Post-closure target = 147–151.
- **AC-1 evidence rigor (Codex round-1 challenge)**: Resolved by strengthening AC-1 to require per-row topic-label evidence, narrow primary_span, explicit verdict ∈ {`sufficient`, `thin-defer`, `collapse-into:<other-card>`}, and source-proves-vs-asserts reason.
- **Diagram-primitive header convention (Codex round-1 challenge)**: Resolved by codifying the registry-vs-instantiation distinction: registry primitives use `<!-- primitive: <name> -->`; card instantiations use `<!-- primitive: <name> source: _diagram_primitives.md -->`.
- **DAG timing (Codex round-1 challenge)**: Resolved by merging `_dependency_order.md` updates into each card-authoring task in lockstep (task5/task7/task9 each include the DAG update), maintaining DEP-005 symmetry continuously.
- **Count language (Codex round-1 challenge)**: Resolved by normalizing all count references; review scope = "all authored 01 cards including the normalized prototype".
- **AC-13 scope contradiction (Codex round-1 challenge)**: Resolved by stating AC-13 is in scope by default; DEC-3 (now resolved) decides between executing now vs deferring.
- **13/15-gate stack enumeration (Codex round-1 + round-2 OPTIONAL_IMPROVEMENTs)**: Resolved by listing the exact 15 gate commands (after adding `--check-outline` and `--check-outline-topological`).
- **Card-count cardinality (Codex round-2 challenge)**: Resolved by adopting the 13-card candidate universe (1 prototype + 12 dependency-order siblings) including `qm-projection-and-dimensionality-reduction.md` as a Batch-2 candidate that may collapse into `qm-structured-data-ml.md` per AC-1 audit.
- **AC-13 schema fix (Codex round-2 challenge)**: Resolved by using `Repo touchpoints:` (not `Supporting sources:` which is PDF-only), and acknowledging the 05 cards do NOT currently have 01 in their `Repo touchpoints:` — AC-13 ADDS new entries rather than retaining existing ones.
- **H3-count consistency (Codex round-2 OPTIONAL_IMPROVEMENT)**: Resolved by requiring AC-9 H3 subsection count to equal the authored 01 card count, with chapter slicing aligned to `_dependency_order.md`.
- **task16 dependency ambiguity (Codex round-2 OPTIONAL_IMPROVEMENT)**: Resolved by DEC-3 = execute (AC-13 in scope); task16 cleanly depends on task15.
- **Lower-bound primitive count (Codex round-3 challenge)**: Resolved by correcting the lower-bound wording from "6 primitives actively instantiated" to "7 primitives actively instantiated" since `model-selection-penalty-curve` is mandatorily instantiated by `qm-aic-bic-model-selection.md` (always authored in Batch 0).
- **DEC-1 (card-count bounds)**: Resolved by user as Hard bound (8–12 new cards, 13-card candidate universe cap).
- **DEC-3 (cross-link pass timing)**: Resolved by user as Execute now (AC-13 in scope).

### Convergence Status

- Final Status: **partially_converged**
- Rounds executed: 3 (the hard cap per the gen-plan termination rule).
- Round 1 and Round 2 REQUIRED_CHANGES were fully addressed in v2 and v3 respectively. Round 3 returned a single residual REQUIRED_CHANGE — a wording correction of "6 primitives instantiated" → "7 primitives instantiated" in the lower bound (aligning text with its own controlling AC-3 mandate that `model-selection-penalty-curve` be instantiated by the Batch-0 AIC/BIC card). That correction is applied in the final plan content above; no design change.
- All Codex-flagged design issues across the three rounds are resolved. The two user-decision questions (DEC-1 and DEC-3) are resolved per Phase 6 outcomes. No PENDING decisions remain.

## Pending User Decisions

None. DEC-1 (card-count bounds) and DEC-3 (cross-link pass timing) have been resolved during Phase 6.

## Implementation Notes

### Code Style Requirements
- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", or similar workflow markers.
- These terms are for plan documentation only, not for the resulting codebase or card content.
- Use descriptive, domain-appropriate naming in code and prose (card frontmatter, body text, volume draft sections).
- Card bodies must cite sources using the conventions defined in `_style_guide.md` (full PDF path + page span), not plan-language references.


--- Original Design Draft Start ---

# Quantitative Methods Vertical Closure Via 08 Prototype Replication

## Original Idea

Brainstorm the next concrete deliverable for subcorpus 01_quantitative_methods — the seventh vertical closure for the CFA Level 1 quick-read series at /home/jakeshea/CFA_reading.

Project state to anchor the swarm:
- Six verticals already Codex-verified AGREE/COMPLETE (138 cards aggregate manifest): 03_financial_reporting_analysis (24), 05_equity (24), 06_fixed_income_and_credit (22), 07_derivatives_and_volatility (20), 08_convertible_bonds (24, methodology prototype), 09_portfolio_management_and_asset_pricing (24).
- Reusable closure recipe is mature: audit PDFs → populate `_corpus_planning/05_source_matrix.md` → author `_dependency_order.md` → author `_diagram_primitives.md` → author `_style_guide.md` → author cards in batches of 5–8 with Codex calibration between batches → promote to `.claude/skills/understanding-<topic>/SKILL.md` → run `scripts/kb/build_manifest.py --retraction-check` → outline + draft volume under `volumes/` → final cross-vertical Codex AGREE/COMPLETE review.
- Critical rules: CR1 forbids worked numerical examples; CR2 requires PDF+page citations on every distilled fact; CR3 mandates ASCII diagrams; CR4 blacklists EPUBs; CR6 forbids paraphrasing math beyond source rigor.

Existing 01 scaffolding (untracked):
- `.claude/knowledge/01_quantitative_methods/_dependency_order.md` — a 12-card DAG skeleton already exists.
- `.claude/knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md` — one prototype card, deliverable-ready: true, already drafted.
- Primary source `notes/CFA_note_2.ocr.pdf` (GOOD, 1683.2 cpp) covers pp.1-20 for QM (multiple regression, ANOVA, R²/adjusted R², AIC/BIC, hypothesis tests, regression assumption violations, influence analysis).
- Authored aux artifacts: `_cfa_note_2_chapter_ledger.md` (chapter→subcorpus→basenames map) and `_cfa_note_2_topic_taxonomy.json` (88 topics with verbatim OCR excerpts + page anchors).
- Supporting source: `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` (Vol.1 quantitative readings, already matrix-authorized).

Open design questions the brainstorm should pressure-test:
1. Target card count and granularity: 12 cards from the existing DAG, or 14–16 with extensions (e.g., logistic regression, time-series stationarity, ML primer)?
2. Source stance: pure-CFA primary (mirrors 06/07/08), or hybrid (e.g., add Hastie+Tibshirani for regression theory) like 03/05/09's hybrid stance?
3. Volume draft strategy: does 01 warrant a standalone quick-read volume, or should it be a "foundations chapter" inside the 05/09 volumes given regression's role as their prerequisite?
4. CR1 tension: QM is the most math-heavy topic; how do we honor "reasoning rigor without worked arithmetic"? (e.g., derive bias-variance decomposition symbolically, state OLS estimator without solving numerical examples).
5. Backing-card-link pattern: should 01 adopt the 03-style `_chapter_overviews.md` from the start (cheap insurance for TRANS-001 coverage)?
6. Round-budget estimate based on 03/05's defect history (03 took 21 rounds with drift events, 05 hit 8 REQUIRED_CHANGES in first batch).
7. Cross-vertical regression dependency: prep work so 05/09/11 can later cite QM cards via `Supporting sources:` once 01 is published.

Constraints the idea draft must respect:
- No new PDF dependencies that aren't already in `_corpus_planning/05_source_matrix.md` (or propose explicit audit step if introducing one).
- No worked numerical examples.
- ASCII diagrams only.
- Adopt the post-Option-D backing-card-link pattern if extending into a volume draft.
- Use the FTS5 manifest scaling smoke-test with extended MIN_CARDS threshold (138 → 150+).

Deliverable expected from the swarm: a single repo-grounded idea draft markdown under `_ideation/` (or wherever gen-idea writes) describing the chosen scope, source stance, card list, dependency order, diagram-primitives outline, style-guide stance, batch plan, and gate-tooling extensions — ready to feed into /humanize:gen-plan.

## Primary Direction: Tight Mirror — 08 Prototype Replication

### Rationale

Replicate the proven 08 methodology exactly: 12 cards from the existing DAG skeleton, pure-CFA source stance (CFA_note_2.ocr.pdf primary + CFA_Program_Curriculum Vol.1 supporting), standalone volume under `volumes/`, no methodology innovations. Treat QM as just another vertical and minimize round-budget risk.

### Approach Summary

Treat the 12-card quantitative-methods vertical as a one-to-one mirror of 08's closure structure.

1. **Authoring scope**: Populate the 12-card DAG skeleton already declared in `.claude/knowledge/01_quantitative_methods/_dependency_order.md` with cards distilled from `notes/CFA_note_2.ocr.pdf` pp.1-20 (regression, ANOVA, R², AIC/BIC, hypothesis tests, assumption violations, influence analysis) and `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.1 pp.300-360 as supporting reference. The existing prototype `qm-multiple-linear-regression-foundations.md` (`deliverable-ready: true`) anchors Batch 0.

2. **Source stance**: Pure-CFA primary (notes PDF + CFA Vol.1), no hybrid depth references. Leverage the CFA L1 curriculum scope to enforce CR1 (no worked examples) by stating symbolic derivations (OLS normal equations, unbiasedness under Gauss-Markov, variance formula) without numerical instantiation. The prototype card's `b̂ = (Xᵀ X)⁻¹ Xᵀ Y` formulation establishes the symbolic-only stance template.

3. **Style infrastructure**: Author `_style_guide.md` (extending `_style_guide_common.md`) and `_diagram_primitives.md` during Round 0 calibration, mirroring 08's exemplars. QM-specific additions: OLS matrix-notation warning (parallel to 08's BSM-assumption warning), regression-diagnostic ASCII diagram primitives (normal Q-Q plot, residual-vs-fitted plot, influence plot, ANOVA F-distribution sketch). Target 5–6 primitives matching every other closed vertical's norm.

4. **Volume and skill**: Author a standalone volume outline at `volumes/cfa-quick-read-quantitative-methods-volume-outline.md` with 2–4 chapters backed by the 12 cards, matching 08's structure (08 used 6 chapters for 24 cards; QM's half-scope warrants 3 chapters: Foundations / Modeling / Diagnostics). Create `.claude/skills/understanding-quantitative-methods/SKILL.md` (~100 lines) with trigger keywords (regression, ANOVA, hypothesis test, interaction, heteroskedasticity, autocorrelation, influence, AIC/BIC) and cross-references to downstream 05 (Equity) and 09 (Portfolio Management) skills.

5. **Batch-authoring plan**: Two-batch closure — Batch 0 (5–6 cards: regression foundations, ANOVA, goodness-of-fit, model selection, hypothesis-test foundations) → Codex calibration gate → Batch 1 (6 cards: assumption violations, influence analysis, time-series foundations, ARCH, LASSO, decision-trees/ML primer). Final cross-vertical Codex review against the full 150-card manifest (138 current + 12 new).

6. **Gate tooling extensions**:
   - Extend `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS` from 138 to 150 and add 4–6 QM-required query predicates (`regression`, `ANOVA`, `heteroskedasticity`, `hypothesis test`, `influence`).
   - Re-run the 13-gate deterministic stack (manifest build, dependency lint, style-guide lint, citation lint, document lint, volume citation lint, smoke test, count-threshold) before AC closure.
   - Promote `.claude/knowledge/INDEX.md` `## Status` block to "Seven Codex-verified-complete verticals" (add 01 to the roster).

7. **Cross-vertical integration (light)**: Once 01 is published, promote the pre-existing `Repo touchpoints:` references in `.claude/knowledge/05_equity/eq-equity-cost-of-capital-estimation.md` and `eq-fama-french-construction-at-security-level.md` from supporting-only declarations to first-class backing-card links. No retroactive edits to other 138 cards in this plan (deferred to a separate cross-vertical backfill plan if desired later — see Alt-4).

**Affected components**:
- `.claude/knowledge/01_quantitative_methods/`: author 11 additional cards + `_style_guide.md` + `_diagram_primitives.md`.
- `volumes/cfa-quick-read-quantitative-methods-volume-outline.md`: new 150–200 line outline.
- `volumes/qm-volume-draft.md`: new volume draft after AC closure.
- `.claude/skills/understanding-quantitative-methods/SKILL.md`: new ~100-line skill router.
- `scripts/kb/smoke_manifest_scaling.py`: extend `MIN_CARDS` to 150, add 4–6 QM query predicates.
- `.claude/knowledge/INDEX.md`: add 01 to status roster once closure completes.
- `_corpus_planning/05_source_matrix.md`: no new rows (notes PDF already registered for 01 per row 175; CFA L1 Vol.1 already authorized per row 168).

### Objective Evidence

- Existing 01 scaffolding ready: `.claude/knowledge/01_quantitative_methods/_dependency_order.md` declares a 12-card DAG skeleton (lines 23–26); `qm-multiple-linear-regression-foundations.md` is a 151-line prototype card with `deliverable-ready: true`, frontmatter cites `notes/CFA_note_2.ocr.pdf pp.1-2` primary + CFA Vol.1 supporting, OLS estimator stated symbolically at line 98 (`b̂ = (Xᵀ X)⁻¹ Xᵀ Y`).
- 08 prototype as a 1:1 replicable template: `.claude/knowledge/08_convertible_bonds/` ships 24 cards authored in 4 round batches (Round 0: 6, Round 2: 7, Round 3: 7, Round 4: 4); `_dependency_order.md` (121 lines) shows explicit batch sequencing; `_style_guide.md` (88 lines) extends the common guide; `_diagram_primitives.md` (142 lines) declares 6 reusable ASCII primitives with `<!-- primitive: -->` headers for PRIM-002 drift detection.
- Source-matrix authorization complete: `_corpus_planning/05_source_matrix.md` row 168 (`CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf`, subcorpora 01,03,05,06,07,08,09) and row 175 (`notes/CFA_note_2.ocr.pdf`, GOOD 1683.2 cpp, subcorpora 01,02,03,04,05,06,07,09,11,12,17, SHA256 verified). No new audit step required.
- Chapter-ledger coverage matches scope: `.claude/knowledge/_cfa_note_2_chapter_ledger.md` lines 34–35 map QM content across pp.1–20 to 12 planned basenames spanning regression / ANOVA / model selection / hypothesis tests / assumption violations / influence / time-series / ARCH / LASSO / decision-trees / dimensionality reduction / structured ML — fits the 12-card target without scope creep.
- Gate stack is mature and stable: `scripts/kb/lint_cards.py` enforces 49 diagnostic codes across 12 families (FM, CITE, EPUB, NUM, SEC, DENS, SKILL, EDGE, DEP, PRIM, STYLE, OUTLINE, TRANS); `build_manifest.py` mirrors CITE-* invariants for defense-in-depth; `smoke_manifest_scaling.py` already extends `MIN_CARDS` programmatically (currently 136/138).
- Skill-routing precedent: 7 skill routers exist (`navigating-cfa-kb`, `understanding-convertible-bonds`, `understanding-derivatives-and-volatility`, `understanding-equity-valuation`, `understanding-financial-reporting-analysis`, `understanding-fixed-income-and-credit`, `understanding-portfolio-management-and-asset-pricing`). 01 will add the eighth.
- Cross-vertical touchpoint pre-wiring: 05 cards `eq-equity-cost-of-capital-estimation.md` and `eq-fama-french-construction-at-security-level.md` already declare `Repo touchpoints:` to non-existent 01 cards; once 01 publishes, those become live cross-links without retroactive editing.
- Round-budget anchored to 08 history: 08 (24 cards) reached AGREE/COMPLETE in Round 4 with no noted drift escalations. Scaled to QM (12 cards ≈ 50% of 08 scope), a 2–4 round estimate is conservative (Batch 0 calibration + Batch 1 + 1–2 refinement/cross-vertical rounds). 03 and 05's higher round counts (21 / 28) reflect their hybrid-source stance complexity, not the methodology baseline.
- Effort envelope from precedent pacing: 08's per-card pace ~4 hours (specialist depth) and CFA-core verticals ~2 hours per card; 12 CFA-core QM cards × ~2 hours + Batch calibration + volume assembly ≈ 60–80 hours wallclock for authoring (excluding Codex review latency).

### Known Risks

- **CR1 friction in QM**: regression, ANOVA, and model selection are inherently quantitative; the no-worked-examples rule is easier in derivatives (08) than in statistical testing where every textbook example pairs a test statistic with a numerical p-value. Mitigation: leverage the prototype card's symbolic approach (state normal equations, derive unbiasedness condition) and pre-calibrate Batch 0 with Codex to lock the style early.
- **Source-stance thinness**: CFA L1 Vol.1 quantitative readings span ~60 pages — relatively thin for a 12-card vertical. CFA_note_2.ocr.pdf pp.1–20 partially compensates but is OCR-derivative. Mitigation: CFA Vol.1 is sufficient for L1 scope by design; if Batch-0 Codex calibration flags thin-sourcing, escalate to user for a source-matrix extension (Alt-1 hybrid stance becomes the fallback).
- **Dependency-order correctness untested**: the 12-card DAG skeleton declares cards that don't exist yet; if the chapter-ledger mapping is wrong, the dependency ordering will be wrong. Mitigation: dry-run the chapter-ledger against the topic-taxonomy JSON before authoring; the linter's DEP-004 catches missing-file errors at first lint run.
- **Manifest scaling at 150 cards**: the smoke test will extend from 136 → 150 MIN_CARDS; latency performance has not been tested at +12 cards. Mitigation: FTS5 SQLite is O(log n) for phrase queries; 12 cards (~9% growth) is unlikely to breach the 200ms DEC-14 investigation threshold, but a dry-run of the extended smoke test should precede AC closure.
- **Volume chapter-count decision risk**: QM's 12 cards may fit 2–4 chapters; chapter count affects outline size and Codex review latency. Mitigation: decide chapter count before authoring (default to 3: Foundations / Modeling / Diagnostics); use 08's 6-chapter outline as reference (not a binding constraint; 03's 4-chapter structure is precedent for tighter coverage).
- **Cross-vertical link latency**: once 01 ships, 05's existing `Repo touchpoints:` references become live; the manifest rebuild may reindex differently and the cross-vertical Codex review may surface targeted findings on 05 cards. Mitigation: verify 05/09 cards' touchpoint links are already in supporting-only status before 01 closure; the cross-vertical review is bounded (no scope creep) per the AC-82 precedent from v6 plan.
- **Round-budget optimism**: the 2–4 round estimate assumes 08-level cleanliness, but the 12 QM cards introduce new math-heavy authoring patterns (ANOVA decomposition, time-series stationarity, AR(1) decay) that Codex may flag for style consistency. Mitigation: pre-author the `_diagram_primitives.md` library before Batch 0 to anchor the visual stance early; treat Round 0 calibration as a hard gate (no Batch 1 authoring until Codex AGREE on Batch 0 stance).

## Alternative Directions Considered

### Alt-1: Hybrid Theory-Anchored Expansion
- Gist: Add an audited theory-anchor PDF (e.g., Hastie & Tibshirani's *Elements of Statistical Learning* or Wasserman's *All of Statistics*) to the source matrix with `subcorpora: 01` and a `primary` role; mirror 03/09's hybrid-source policy by adding a per-01-subcorpus FM006 branch in `scripts/kb/lint_cards.py` (lines 602–688 pattern). Expand the DAG to 14–16 cards by adding logistic regression, time-series stationarity, and an ML primer. Author a `_source_role_map.md` (paralleling 03's 25–73 line file) with per-card (primary, stance, relevance) assignments separating CFA-core cards from theory-anchor extension cards.
- Objective Evidence:
  - 03 hybrid policy precedent in `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` lines 25–73 (`primary-penman` / `primary-cfa` / `primary-cfa-notes` vocabulary).
  - 09 hybrid policy precedent in `.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` lines 14–33 (`primary-cfa` / `primary-cochrane` / `primary-pedersen`).
  - Per-subcorpus FM006 branches at `scripts/kb/lint_cards.py` lines 602–688 (existing); 01 branch costs ~40 LOC to add.
  - Source matrix structure at `_corpus_planning/05_source_matrix.md` lines 100–174 (row schema for new theory-anchor entries).
  - PDF audit pipeline at `tools/audit_pdf_quality.py` (429 LOC); Penman 5ed (2406 cpp), Damodaran 4ed (1640 cpp), Cochrane 2005 (1575 cpp) all rated GOOD — theory PDFs likely score similarly.
  - 03/05 first-batch defect history (~8 REQUIRED_CHANGES each) suggests hybrid stance complexity adds ~10–15% rework probability in Batch 1.
- Why not primary: introduces a sourcing/audit prerequisite (theory PDF not yet on disk) and per-01 FM006 linter branch (40 LOC of new production code) — both add risk vs. the Tight-Mirror's zero-net-new dependencies.

### Alt-2: Foundations Chapter Embedded
- Gist: Skip the standalone QM volume entirely. Author the 12 cards under `.claude/knowledge/01_quantitative_methods/` and a new `_chapter_overviews.md` (paralleling 03's pattern), but surface them as embedded "Quantitative Foundations" mini-chapters inside `volumes/equity-volume-draft.md` (a Chapter 0 or Appendix A on regression foundations for valuation) and `volumes/pm-volume-draft.md` (a Chapter 0 or Appendix B on factor estimation foundations). Each mini-chapter lead cites `[Backing card](.../01_quantitative_methods/_chapter_overviews.md#chapter-N-overview)` via the post-Option-D pattern; TRANS-001 validates coverage.
- Objective Evidence:
  - Backing-card-link infrastructure proven in `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` and `volumes/fra-volume-draft.md` (5+ documented links).
  - TRANS-001 linter coverage at `scripts/kb/lint_cards.py` line 2410+ (one-level backing-card transitivity check, four failure modes).
  - 05 and 09 volume drafts already defer to future-01: `volumes/equity-volume-draft.md` lines 57, 82, 429–432, 1020–1021 contain "deferred to future-01 Quantitative Methods" markers; the 05 card `eq-equity-cost-of-capital-estimation.md` line 10 declares this in `Out of scope:`.
  - `scripts/kb/check_volume_citations.py` line 210 sets `VOLUME_CHAPTER_THRESHOLD = 12`; 05 and 09 each have 6 chapters today, so adding one mini-chapter each (or an appendix H2 that isn't counted as `## Chapter N`) stays well under the threshold.
- Why not primary: halves volume-draft cost but bypasses the "vertical closure" semantics — INDEX.md would still list 01 as deliverable, but the absence of a `volumes/qm-volume-draft.md` breaks the methodology-prototype symmetry that 6 prior closures established.

### Alt-3: Symbolic-First Authoring with New Linter Codes
- Gist: Treat 01 as the proving ground for a new authoring stance — math-heavy cards must carry symbolic derivations (OLS normal-equation derivation, ANOVA SS decomposition, bias-variance identity, sampling-distribution central-limit argument) rather than numerical examples — and extend `scripts/kb/lint_cards.py` with a new `DERIV-*` diagnostic family (DERIV-001 minimum derivation-line density per math-heavy card, DERIV-002 no bare numerical examples inside derivation blocks). Register `RULE-DERIV-DENSITY` and `RULE-DERIV-NO-BARE-NUMERALS` in `_corpus_planning/06_rule_registry.md`. The family graduates into 07 (derivatives) and 11 (risk management) later.
- Objective Evidence:
  - Linter diagnostic architecture proven at `scripts/kb/lint_cards.py` (2700+ LOC, 49 codes across 12 families with `@dataclass Diagnostic` at line 325).
  - Existing formula/prose detection: `_is_formula_only()` at line 1004 with `_FORMULA_ONLY_RE` at line 984; `_PROSE_STOP_WORDS_RE` at line 990; `REQUIRED_SECTIONS` at line 242 includes `"## Mathematical Reasoning"`.
  - Rule-registry pattern at `_corpus_planning/06_rule_registry.md` with machine-checkable rule IDs and enforcement type (`automatic` vs `human-review-only`).
  - CR6 explicitly flagged as `human-review-only` in `_style_guide_common.md` lines 24–39 — the DERIV-* family promotes part of CR6 to automatic.
  - Estimated cost: ~150–200 LOC in lint_cards.py for the check function + ~50 LOC fixtures + ~20 LOC rule-registry entries + ~30 LOC style-guide doc.
- Why not primary: introduces a new production linter family that has never been exercised in a closure round; the DERIV-* false-positive rate is unknown and would couple 01's content authoring with new-tooling debugging. Tight Mirror lets the symbolic stance live in the style-guide (human-review-only) without taking on tooling risk.

### Alt-4: Cross-Vertical Backfill Pass
- Gist: Author the 12 QM cards as a normal vertical, then within the same plan execute a deliberate backfill: scan every closed-vertical card under 05/06/09 (and the in-progress 11 scaffolding) for inline regression / hypothesis / time-series mentions and "deferred to future-01" markers, retroactively add `Supporting sources:` references to the new QM cards (and inline `[Backing card]` links where existing paragraphs paraphrase QM material), then trigger a cross-vertical Codex review on the diff. Optionally author `.claude/knowledge/01_quantitative_methods/_supporting_cards_map.md` enumerating which closed cards reference which QM concepts. Maximizes leverage of the new vertical for already-shipped closures.
- Objective Evidence:
  - At least 8 cards in 05 and 09 already carry explicit "deferred to future-01" markers (e.g., `eq-fama-french-construction-at-security-level.md`, `eq-equity-cost-of-capital-estimation.md`, `pm-return-and-risk-fundamentals.md`, `pm-beta-and-factor-exposure.md`).
  - 26 distinct closed-card basenames across 05/09 contain regression / hypothesis / correlation / OLS / autocorrelation / stationarity terms (grep-verified).
  - Backing-card transitivity infrastructure (TRANS-001) ready to validate cross-vertical anchors at `scripts/kb/lint_cards.py` line 2410+.
  - Cross-vertical Codex review precedent: plan v6 AC-82 explicitly scopes review to "full 138-card visibility with targeted findings on named adjacent cards", repeatable per vertical closure.
- Why not primary: backfill expands the surface area beyond the 12 new cards (up to 26 retroactive edits + a 150-card cross-vertical Codex review on a wider diff), risking scope creep and longer round budget. Tight Mirror defers backfill to a follow-on plan after 01 ships cleanly.

### Alt-5: Diagram-First Pedagogy
- Gist: Author a doubled `_diagram_primitives.md` library (12–15 ASCII primitives — regression scatter+fit, residual plot, hypothesis-test tail regions, ANOVA F-distribution sketch, ROC curve, Type I/II error square, time-series stationarity intuition, AR(1) decay, autocorrelogram, influence/leverage plot, bias-variance trade-off) BEFORE drafting any QM card. Reorganize the dependency graph around diagram families so each card is anchored on one or more primitives. Treat QM as a "visual-intuition first" vertical that offsets the no-numerics constraint with stronger geometric mental models.
- Objective Evidence:
  - All 6 closed verticals ship a `_diagram_primitives.md` library: 03 (6 primitives), 05 (5), 06 (5), 07 (5), 08 (6), 09 (6) — established pattern.
  - Linter PRIM-001..006 infrastructure at `scripts/kb/lint_cards.py` line 1728 already enforces 80-col width, SHA256 drift, banned-language detection, primitive-collision detection across subcorpora.
  - `_style_guide_common.md` prescribes "One to two ASCII diagrams per card. Every diagram line must be at most 80 columns. Decision trees, T-accounts, parity overlays, payoff curves, and cash-flow ladders are first-class diagrams." — diagram-first stance fits the guide.
  - Diagram-first card precedent: `.claude/knowledge/03_financial_reporting_analysis/fra-balance-sheet-foundations.md` lines 41–58 open with intuition → ASCII diagram → prose.
- Why not primary: 12–15 primitives is 2× any existing vertical's library size; Codex first-batch calibration is likely to recommend consolidation to 8–10 primitives, making the "doubled" claim brittle. Tight Mirror keeps the primitive count at 5–6 (the proven norm) and adds incremental primitives only if Batch 0 review flags gaps.

## Synthesis Notes

The Tight Mirror primary owes its low risk to the maturity of the 08 prototype recipe, but several elements from the alternatives should fold in opportunistically as cheap insurance without inflating scope. From **Alt-2 (Foundations Chapter Embedded)**, adopt the `_chapter_overviews.md` backing-card-link pattern from the start of 01's authoring (Round 0) — even with a standalone QM volume, the auxiliary file is cheap to author and pre-arms cross-vertical reuse should 05/09 later want to embed QM mini-chapters retroactively. From **Alt-4 (Cross-Vertical Backfill Pass)**, treat the existing `Repo touchpoints:` references in 05's two regression-adjacent cards as a *lightweight* backfill: a single AC at the end of the plan that promotes those touchpoints to first-class backing-card links, deferring the full 26-card retroactive scan to a separate follow-on plan. From **Alt-5 (Diagram-First Pedagogy)**, pre-author 6–7 primitives (slightly above the 5–6 norm, well below the 12–15 doubled ambition) so QM's math density has visual scaffolding without committing to the "doubled" library claim Codex will likely consolidate. From **Alt-3 (Symbolic-First Authoring)**, adopt the *stance* in 01's `_style_guide.md` (human-review-only enforcement of symbolic-derivation density, mirroring CR6's current human-review framing) but defer the `DERIV-*` linter family to a separate tooling-only plan after 01 closes — the family then graduates into 07/11 with 01 as its first proving ground. **Alt-1 (Hybrid Theory-Anchored Expansion)** stays a strict v2 option: if Tight Mirror closes cleanly and the user later wants regression depth beyond CFA L1 scope, a follow-on plan adds the theory-anchor PDF audit + per-01 FM006 branch + 4 extension cards.

--- Original Design Draft End ---
