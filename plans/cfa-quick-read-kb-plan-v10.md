# CFA Quick-Read KB Plan v10 — Subcorpus 02 Economics Vertical (Tri-Anchor FRA-Mirror Hybrid)

## Goal Description

Author the `.claude/knowledge/02_economics/` vertical end-to-end as the 9th Codex-verified-complete vertical of the CFA Quick-Read Series, mirroring the v5 FRA bi-anchor hybrid methodology extended to a **tri-anchor design**: per-02 FM006 stance branch admits `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` (no `supporting-only` per Codex AGREE on FRA-pattern parity). Deliverables span 25-28 cards across 4 dependency-clean batches (Micro / Macro / L1-Core / Cross-Cutting), per resolved user decisions (DEC-4 adds 3 utility-theory bridge cards in Batch 0; DEC-6 adds `ec-commodity-price-forecasting.md` in Batch 2). Other deliverables: per-02 FM006 stance branch in `scripts/kb/lint_cards.py` + `scripts/kb/build_manifest.py`, source-role map at per-card depth, dependency-order graph, 5-7 diagram primitives, style guide extending the common guide, SKILL.md router at `.claude/skills/understanding-economics/`, volume outline at `volumes/cfa-quick-read-economics-volume-outline.md`, volume draft at `volumes/economics-volume-draft.md`, chapter-overviews at `.claude/knowledge/02_economics/_chapter_overviews.md` with TRANS-001 backing-card-link coverage, source-matrix extension (CFA L1 combined-PDF row's `subcorpora` cell), role-map activation in `_ROLE_MAP_ACTIVATED_SUBCORPORA`, INDEX.md / STATUS.md (per resolved DEC-1, supersedes prior v10=Risk-Mgmt naming; v11=Risk-Mgmt subcorpus 11, v12=Behavioral subcorpus 10) / README.md / CLAUDE.md updates promoting 02 to closed, FTS5 manifest scaling smoke test extended with `MIN_CARDS = 192` and econ-required predicates. Closure verified by Codex final cross-vertical review verdict AGREE/COMPLETE.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-0: Source matrix + role-map activation preflight
  - Positive Tests (expected to PASS):
    - `_corpus_planning/05_source_matrix.md` row for `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` lists `02` in its `subcorpora` cell (extended from `01, 03, 05, 06, 07, 08, 09, 17` to `01, 02, 03, 05, 06, 07, 08, 09, 17`)
    - `_ROLE_MAP_ACTIVATED_SUBCORPORA` in `scripts/kb/lint_cards.py` lists `"02_economics": "ec"` (the `ec-` prefix matches the names already declared in `.claude/knowledge/_cfa_note_2_chapter_ledger.md` Chapters 9-10)
    - `python scripts/kb/check_source_matrix.py` exits 0 against the extended matrix
  - Negative Tests (expected to FAIL):
    - A draft 02 card declaring `Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.1/pp.300-340` is rejected by CITE-012 if the matrix row's `subcorpora` cell still omits `02`
    - A draft 02 card on disk is rejected by SCOPE-001 if `_ROLE_MAP_ACTIVATED_SUBCORPORA` does not include `02_economics`

- AC-1: Per-02 FM006 stance branch in both validators
  - Positive Tests:
    - `scripts/kb/lint_cards.py` admits exactly `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` on cards under `.claude/knowledge/02_economics/`
    - `scripts/kb/build_manifest.py` mirrors the same per-02 vocabulary as defense-in-depth
    - Global `ALLOWED_SOURCE_STANCE` extended to include `primary-mwg` and `primary-romer` (going from 15 to 17 values)
    - At least 10 pytest fixtures in `scripts/kb/tests/test_lint_cards_fixtures/` cover positive admission of all 4 stances (4 fixtures) and negative rejection of (a) `supporting-only` on 02, (b) `primary-penman` on 02, (c) `primary-damodaran` on 02, (d) `primary-cochrane` on 02, (e) legacy `theoretical` on 02, (f) `primary-mwg` declared with Romer PDF as `Primary raw source:` (≥ 6 negative fixtures)
  - Negative Tests:
    - 02 card declaring `Source Stance: supporting-only` fails FM006 with explicit message naming the 4 admissible values
    - 02 card declaring `Source Stance: primary-mwg` with `Primary raw source: 02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.1-30` fails source-role coupling

- AC-2: CFA L1 Vol.1-2 economics reading-table extracted via `pdftotext -layout` (closure-integrity precondition; verified by Codex review check, not by an automated script)
  - Positive Tests:
    - `.claude/knowledge/02_economics/_source_role_map.md` includes a "CFA L1 Vol.1-2 Economics Reading-Table" section listing reading numbers + titles + verified `Vol.<N>/pp.<P-Q>` spans, extracted from `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` table of contents via `pdftotext -layout`
    - The reading table covers at least 7 distinct CFA L1 economics readings (acceptance floor; the draft's "40-55 LOS" estimate is treated as ballpark, not contractual; actual count is whatever pdftotext yields)
    - Each `primary-cfa` row in the source-role map cites a Vol.1 or Vol.2 page span falling within an extracted reading
    - A Codex review check on the source-role map confirms that the reading-table spans correspond to actual economics readings in the CFA TOC (manual cross-check; not a lint-enforceable test, so labeled a Codex review check rather than a deterministic test)
  - Negative Tests (Codex review checks):
    - A `primary-cfa` 02 card citing a broad-band span like `Vol.1/pp.1-700` (unverified) is rejected by Codex review
    - A `primary-cfa` 02 card citing a span outside the extracted economics-reading boundaries is rejected by Codex review

- AC-3: Per-02 source-role map at per-card depth (mirrors v5 FRA's 24-card table)
  - Positive Tests:
    - `.claude/knowledge/02_economics/_source_role_map.md` exists and contains: (a) per-02 stance vocabulary preamble (admitted: `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}`; rejected: all others including legacy and other-subcorpus stances), (b) CFA L1 Vol.1-2 economics reading-table (per AC-2), (c) MWG chapter index (chapter → topic mapping for cards using `primary-mwg`), (d) Romer chapter index (chapter → topic mapping for cards using `primary-romer`), (e) per-card row table with columns: Card | Stance | CFA Relevance | Primary anchor + span | Supporting anchors + spans | Coverage verdict | Reason
    - Every card on disk under `.claude/knowledge/02_economics/` matches exactly one row in the per-card table (SCOPE-001 closure)
    - Every per-card row references a card filename that exists on disk (SCOPE-002 closure)
    - No duplicate card-row keys (SCOPE-003 closure)
  - Negative Tests:
    - A new card on disk without a row in the per-card table fires SCOPE-001
    - A per-card row whose card filename is missing on disk fires SCOPE-002
    - Two rows with the same card key fire SCOPE-003

- AC-4: Per-02 dependency-order graph with 4 dependency-clean batches
  - Positive Tests:
    - `.claude/knowledge/02_economics/_dependency_order.md` declares 25-28 cards in 4 batches (per resolved DEC-4 + DEC-6): Micro foundations (Batch 0, 11-13 cards, including 3+ utility-theory bridge cards per resolved DEC-4), Macro foundations (Batch 1, 8-10 cards), L1-Core (Batch 2, 5-7 cards, including `ec-commodity-price-forecasting` per resolved DEC-6), Cross-Cutting (Batch 3, 0-2 cards)
    - If Batch 3 is empty under the lower-bound (0 cards), `_dependency_order.md` declares the batch explicitly empty with a deferral-rationale paragraph naming the deferred topics (FTPL / Hart+MasColell extension) and the deferral target (future plan or matrix-row-upgrade plan)
    - All Batch 0 cards declare `prerequisite: none` (DEP-003 first-batch closure)
    - The DAG is acyclic (DEP-001) and bidirectionally consistent with the on-disk card set (DEP-004/DEP-005)
    - Cross-batch prerequisite edges are unidirectional (later batches may depend on earlier batches; never reverse)
  - Negative Tests:
    - Adding a back-edge from Batch 2 → Batch 0 fires DEP-001 (cycle)
    - Declaring a prerequisite to a card not on disk fires DEP-004
    - A card on disk not declared in any batch fires DEP-005
    - An empty Batch 3 without a deferral-rationale paragraph in `_dependency_order.md` is rejected by Codex review

- AC-5: Per-02 diagram-primitives library (5-7 ASCII primitives, ≤80 columns each, no naming collision with the 46 existing primitives across 01/03/05/06/07/08/09/17)
  - Positive Tests:
    - `.claude/knowledge/02_economics/_diagram_primitives.md` declares 5-7 primitives, each with a stable name, a multi-line ASCII block, instantiation comments, and a whitespace-normalized SHA256 hash
    - Reserved candidate names (all verified zero-collision): `supply-demand-equilibrium`, `indifference-and-budget`, `solow-accumulation-steady-state`, `phillips-curve-inflation-unemployment`, `aggregate-supply-aggregate-demand`, `exchange-rate-parity-framework`, optional `game-payoff-matrix` (only if Batch 3 retains a game-theory card)
    - PRIM-005 lint passes (no duplicate names within the 02 file and across cross-vertical registries); PRIM-006 lint passes (no external rendering languages)
  - Negative Tests:
    - A primitive named `t-account` is rejected (03 reserved); `cb-t-account` likewise (08 reserved); any other registered name from the 46-primitive inventory is rejected
    - A primitive line exceeding 80 columns fails RULE-ASCII-WIDTH
    - A primitive referencing `mermaid`, `plantuml`, `graphviz`, `dot`, `d2`, `kroki`, `vega`, or `vegalite` fails PRIM-006

- AC-6: Per-02 style guide extending `_style_guide_common.md` (rules: SYMBOLIC-FORMULAS-ONLY, PROHIBITED-PATTERNS, SOURCE-ROLE-POLICY, BOUNDARY-DISCIPLINE, DIAGRAM-INTERPRETATION; BOUNDARY-DISCIPLINE is verified by Codex review check)
  - Positive Tests:
    - `.claude/knowledge/02_economics/_style_guide.md` exists and references `_style_guide_common.md` plus declares 5+ per-02 rules
    - SYMBOLIC-FORMULAS-ONLY allows algebraic forms (e.g., utility `u(x, y) = x^α · y^(1−α)` symbolic) but prohibits worked numerical plug-ins (e.g., utility plug-in `u(50, 50) = 50`)
    - PROHIBITED-PATTERNS enumerates: utility-function numeric evaluation, production-function plug-in, equilibrium-price solve, monetary-policy rate simulation, fiscal-multiplier numeric trace, exchange-rate parity numeric example, Solow-steady-state numeric solve
    - SOURCE-ROLE-POLICY constrains primary stances to the 4 admitted by per-02 FM006
    - BOUNDARY-DISCIPLINE documents deferral routing vs 03 FRA / 04 future / 05 Equity / 06 FI / 07 Deriv / 09 PM / 10 future / 17 Ethics
    - DIAGRAM-INTERPRETATION rules require supply-demand to show structural relationships (no fixed equilibrium values); Solow to show accumulation trajectory (no numeric convergence rate); etc.
  - Negative Tests:
    - A 02 card with a worked numerical example fails NUM-001 (shared) plus per-02 SYMBOLIC-FORMULAS-ONLY
    - A 02 card whose `Source Stance` is outside the 4-admitted set fails per-02 SOURCE-ROLE-POLICY
    - A 02 card duplicating mechanics already in `eq-equity-cost-of-capital-estimation.md` (05) or `pm-capm-and-sml.md` (09) is rejected by Codex BOUNDARY-DISCIPLINE review

- AC-7: Card slate (25-28 cards per resolved DEC-4 + DEC-6) authored across 4 batches with per-batch Codex calibration
  - Positive Tests:
    - 25 cards (lower bound) to 28 cards (upper bound) exist under `.claude/knowledge/02_economics/`, named `ec-*.md` per the ledger naming convention (Chapters 9-10 already define 11 such names; resolved DEC-4 adds 3+ bridge cards in Batch 0; resolved DEC-6 adds `ec-commodity-price-forecasting` in Batch 2; the remaining names emerge from MWG/Romer/CFA-core batch authoring)
    - Each card carries mandatory frontmatter: `Use when`, `Primary raw source`, `Supporting sources`, `Repo touchpoints`, `Out of scope`, `Version family`, `CFA Relevance`, `Source Stance`
    - Each card body conforms to RULE-RIGOR-DENSITY (single intuition / single rigorous definition / single math section); RULE-CARD-LENGTH (90-180 lines, hard stop 220); RULE-CITE-TAIL (every non-heading, non-formula paragraph ends with `**Source:**`); RULE-NUM-NO-WORKED-EXAMPLE / RULE-NUM-NO-MULTILINE-ARITHMETIC
    - Each batch ends with a Codex calibration round returning AGREE or AGREE_WITH_CHANGES_APPLIED
  - Negative Tests:
    - Fewer than 25 cards fails AC-7 lower-bound
    - A card missing any mandatory frontmatter field fails FM linter codes
    - A card body with a worked numerical example fails NUM-001
    - A batch with a Codex calibration verdict of DISAGREE blocks progression to the next batch
    - Batch 0 with fewer than 3 utility-theory bridge cards fails resolved DEC-4
    - Absence of `ec-commodity-price-forecasting.md` in Batch 2 fails resolved DEC-6

- AC-7.1: Notes-ledger `ec-*` alias closure
  - Positive Tests:
    - Every `ec-*` card basename declared in `.claude/knowledge/_cfa_note_2_chapter_ledger.md` Chapters 9-10 (11 names total: `ec-currency-exchange-rate-mechanics`, `ec-bid-offer-spread`, `ec-covered-interest-rate-parity`, `ec-absolute-and-relative-ppp`, `ec-capital-flows-and-fx`, `ec-mundell-fleming-monetary-and-fiscal`, `ec-marginal-product-of-capital`, `ec-production-function-inputs`, `ec-classical-malthus-growth-model`, `ec-solow-growth-model`, `ec-absolute-and-conditional-convergence`) is one of: (a) authored under the same basename, (b) explicitly collapsed into a named authored card with the collapse documented in `_source_role_map.md` "Coverage verdict" column as `collapse-into:<other-card>`, or (c) marked `deferred` in the role-map with a deferral target
    - The resolved DEC-6 card `ec-commodity-price-forecasting.md` exists under Batch 2 (L1-Core) and the original deferral text in `.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md` is rewritten to point at this card (verified by Codex review check)
  - Negative Tests:
    - A notes-ledger `ec-*` name with no authored card, no `collapse-into:` mapping, and no `deferred` flag is rejected by Codex review (orphan-alias risk)
    - A new `ec-*` card on disk whose basename is NOT in the ledger AND NOT in the v10 source-role-map per-card table fires SCOPE-001

- AC-8: SKILL.md router for understanding-economics
  - Positive Tests:
    - `.claude/skills/understanding-economics/SKILL.md` exists with: meta-routing trigger keywords (40+ econ-pedagogy terms: demand, supply, elasticity, consumer, firm, producer, equilibrium, perfect competition, monopoly, externality, welfare, aggregate demand, aggregate supply, business cycle, monetary policy, fiscal policy, multiplier, exchange rate, currency, parity, Solow, Ramsey, RBC, NK, Phillips, etc.), full enumeration of all 25-28 `ec-*` cards with one-line descriptions, boundary notes vs adjacent subcorpora
    - `--check-skills` lint mode passes (SKILL-001/002 verified)
    - The meta-router `.claude/skills/navigating-cfa-kb/SKILL.md` is updated to route economics-tagged prompts to `understanding-economics`
  - Negative Tests:
    - A card on disk not listed in `understanding-economics/SKILL.md` fires SKILL-001
    - A skill-listed card not on disk fires SKILL-002

- AC-9: Volume outline + draft + chapter-overviews
  - Positive Tests:
    - `volumes/cfa-quick-read-economics-volume-outline.md` declares 4 chapters (Microeconomic Foundations, Macroeconomic Foundations, L1-Core Economics, Cross-Cutting Extensions); every leaf section maps to ≥1 backing `ec-*` card
    - `volumes/economics-volume-draft.md` assembles a 4-chapter draft (~50-90 KB); every non-heading paragraph carries a `**Source:**` marker or anchored relative-path link; chapter leads end with `[Backing card](.../_chapter_overviews.md#chapter-N-overview)` per the post-Option-D pattern used in 03/08/17
    - `.claude/knowledge/02_economics/_chapter_overviews.md` exists with 4 per-chapter sections; every authored card basename appears in exactly one section's topic paragraph (TRANS-001 backing-card-link transitivity)
    - `python scripts/kb/check_volume_citations.py` passes with 0 unsourced paragraphs
    - `python scripts/kb/lint_cards.py --check-document volumes/economics-volume-draft.md` passes
  - Negative Tests:
    - A chapter leaf section in the outline without any backing card fails the outline-check
    - A volume-draft paragraph without `**Source:**` fails DENS-001
    - A card basename missing from `_chapter_overviews.md` fails TRANS-001

- AC-10: FTS5 manifest extension to `MIN_CARDS = 192` with 10 econ-required predicates
  - Positive Tests:
    - `scripts/kb/smoke_manifest_scaling.py` is extended with `MIN_CARDS = 192` (exact: 167 baseline + 25 lower-bound per resolved DEC-4 + DEC-6 = 192)
    - 10 econ-required FTS5 predicates returning at least one 02 card hit each: `elasticity`, `aggregate demand`, `aggregate supply`, `monetary policy`, `fiscal policy`, `exchange rate`, `Solow`, `Phillips`, `business cycle`, `comparative advantage`
    - Smoke test reports actual card count (not just MIN_CARDS) and median + max latency per predicate
    - Latency target: median < 50 ms per predicate (DEC-14 target). Latency pass threshold: median < 200 ms per predicate (hard ceiling; ≥ 200 ms fails AC-10)
    - `python scripts/kb/build_manifest.py --retraction-check` exits clean against the 192+-card aggregate
  - Negative Tests:
    - Manifest with fewer than 192 cards fails AC-10
    - Any econ-required predicate returning zero 02 hits fails AC-10
    - Median latency ≥ 200 ms for any predicate fails AC-10

- AC-11: Boundary discipline + closure of active future-02 references (verified by Codex review check + grep)
  - Positive Tests:
    - The 1 active `future-02 Economics` reference in `.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md` (commodity-price forecasting deferral) is resolved per resolved DEC-6: `ec-commodity-price-forecasting.md` is authored in Batch 2, and the 05 deferral text is rewritten to point at this new card
    - The 4 cost-of-capital cards in 05 (`eq-equity-cost-of-capital-estimation.md`, `eq-implied-cost-of-capital-foundations.md`, `eq-implied-cost-of-capital-from-market-prices.md`, `eq-discount-rate-and-required-return-foundations.md`) and 4 CAPM cards in 09 (`pm-capm-and-sml.md`, `pm-capital-market-line.md`, `pm-beta-and-factor-exposure.md`, `pm-stochastic-discount-factor-intuition.md`) are documented in 02's BOUNDARY-DISCIPLINE section as "duplication-prohibited zones"; any 02 card touching these topics must use a microeconomic-foundations / utility-theory framing distinct from the 05/09 mechanics
    - A `grep -r "future-02" /home/jakeshea/CFA_reading/.claude/knowledge/` finds zero unresolved references unaccounted for in the role-map
  - Negative Tests (Codex review checks):
    - A 02 card duplicating 05 or 09 mechanics is rejected by Codex BOUNDARY-DISCIPLINE review
    - A new `future-02` reference appearing in any card body without a corresponding role-map deferral entry is rejected by Codex review

- AC-12: STATUS.md / INDEX.md / README.md / CLAUDE.md updates promoting 02 to closed and clarifying roadmap order (verified by Codex review check)
  - Positive Tests:
    - `STATUS.md` "Roadmap" section updated to record v10 = Economics (subcorpus 02), explicitly superseding the previous v10=Risk-Mgmt nomination; v11 + v12 + future order documented per DEC-1 resolution
    - `.claude/knowledge/INDEX.md` `02_economics/` row updated from `empty / 0` to `complete / <N>` (where N is the authored count, in [22, 26]) with primary anchors listed
    - `README.md` repository-layout block shows 02 as complete
    - `CLAUDE.md` "Current state" sentence updates to "nine Codex-verified-complete verticals"
    - Stale STATUS.md prose corrected in the same edit pass: (a) `MIN_CARDS = 136` outdated prose replaced with current value; (b) v9 Round-count prose updated to reflect actual close round; (c) `build_html_volumes.py ~1100 LOC` outdated prose replaced with actual current LOC; (d) any other prose claiming a state that no longer matches the repo
  - Negative Tests (Codex review checks):
    - STATUS.md still claiming v10 = Risk Management after closure is rejected by Codex review
    - INDEX.md still marking 02 as empty after closure is rejected by Codex review
    - CLAUDE.md still claiming "eight Codex-verified-complete verticals" after closure is rejected by Codex review

- AC-13: Final cross-vertical Codex review (process gate, not a deterministic lint check; convergence-style criterion)
  - Positive Tests:
    - All 41+ linter diagnostic codes pass clean against the 192+-card aggregate (deterministic)
    - All pytest suites pass (`lint_cards`, `build_manifest`, `check_volume_citations`, `check_source_matrix`, `smoke_manifest_scaling`) (deterministic)
    - A final Codex review prompted with the full v10 deliverable manifest (25-28 cards + role map + dependency-order + diagram primitives + style guide + SKILL + volume outline + volume draft + chapter overviews + matrix extension + STATUS/INDEX/README/CLAUDE updates) returns AGREE or AGREE_WITH_CHANGES_APPLIED with all required changes landed (process gate)
  - Negative Tests:
    - Any failing pytest blocks AC-13 close (deterministic)
    - Any lint ERROR blocks AC-13 close (deterministic)
    - A DISAGREE verdict from final Codex review blocks AC-13 close (process gate)

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

The implementation includes 28 cards across the 4 batches (per resolved DEC-4 + DEC-6 expansion of the original 22-26 range): 13 cards under `primary-mwg` (10 micro-foundation + 3 utility-theory bridge cards: `ec-utility-and-choice-under-uncertainty.md`, `ec-rental-rate-of-capital-microeconomic-foundation.md`, `ec-risk-aversion-utility-derivation.md` — anchored on MWG Micro chapters, explicit boundary discipline vs 05/09), 10 macro-foundation cards under `primary-romer`, 3 L1-core cards under `primary-cfa` + `primary-cfa-notes` (incorporating 7-8 of the 11 notes-ledger Chapter 9-10 topics by collapse, plus `ec-commodity-price-forecasting.md` per resolved DEC-6), and 2 cross-cutting cards under `primary-mwg` (game-theory & adaptive strategies anchored on MWG Micro chapter on game theory — NOT Hart+MasColell which is matrix-`supporting`). All preflight gates (matrix-cell + role-map activation + per-02 FM006 + 10+ pytest fixtures), all artifacts (source-role map / dependency-order / diagram-primitives / style guide / SKILL / volume outline / volume draft / chapter overviews), all closure docs (STATUS / INDEX / README / CLAUDE updates plus the stale-prose corrections), and a final cross-vertical Codex review returning AGREE/COMPLETE. Game-theory or FTPL extension cards using Cochrane FTPL or Hart+MasColell as Primary are deferred to a future plan (would require matrix-row upgrades from `supporting` to `primary` for those rows; out-of-scope here).

### Lower Bound (Minimum Acceptable Scope)

The implementation includes 25 cards across the 4 batches (per resolved DEC-4 + DEC-6 expansion): 11 cards under `primary-mwg` (8 micro-foundation + 3 utility-theory bridge cards per resolved DEC-4), 8 macro-foundation cards under `primary-romer`, 5-6 L1-core + notes cards under `primary-cfa` + `primary-cfa-notes` (covering Demand/Supply elasticity, AS-AD, Monetary/Fiscal Policy mechanics, Currency Exchange Rates at L1 depth, plus 2-3 densest collapsed groupings from notes pp.90-99 Chapters 9-10, plus `ec-commodity-price-forecasting.md` per resolved DEC-6), and 0-1 cross-cutting cards under `primary-mwg`. All AC-0 through AC-13 satisfied. Cross-cutting Batch 3 may be empty (0 cards) under the lower bound; AC-4 requires the empty Batch 3 to be explicitly declared in `_dependency_order.md` with a deferral-rationale paragraph naming the deferred topics. STATUS / INDEX / README updated to reflect 02 closure; CLAUDE.md "Current state" sentence updated to "nine Codex-verified-complete verticals".

### Allowed Choices

- Can use:
  - Per-02 FM006 stance vocabulary `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` (4 values, FRA-pattern; matches Codex AGREE per Phase 3)
  - CFA L1 combined PDF + MWG Microeconomic Theory + Romer Advanced Macroeconomics 5ed + Cochrane FTPL (supporting) + MWG GE (supporting) + Hart+MasColell (supporting) + notes/CFA_note_2.ocr.pdf as the cite-scope corpus
  - ASCII-only diagrams ≤80 columns; pipe-markdown tables; symbolic algebra; named results from MWG/Romer/CFA without re-proving them
  - Per-batch Codex calibration via `/humanize:ask-codex`; per-vertical final review via Codex
  - TRANS-001 (legacy section-overview) chapter-overviews schema; TRANS-002 (explicit map) is allowed if the builder is parameterized for it during AC-9
- Cannot use:
  - `supporting-only` stance on 02 cards (excluded per Codex AGREE — preserves FRA-pattern parity and avoids semantic drift)
  - Cochrane FTPL / MWG GE / Hart+MasColell as `Primary raw source:` for any 02 card under v10 (matrix rows are `supporting`; upgrade is a future-plan scope expansion, not v10)
  - Worked numerical examples; image diagrams; EPUB citations (DEC-2 binding); pandoc / PyYAML / networkx / graphviz / JavaScript frameworks / CDN-loaded assets
  - Any stance value outside the 4-admitted set (legacy `theoretical` / `practitioner` / `mixed`, other-subcorpus `primary-penman` / `primary-damodaran` / `primary-cochrane` / `primary-pedersen` / `primary-hull` / etc., or `supporting-only`)

> **Note on Deterministic Designs**: The draft fixes several elements deterministically (Critical Rules 1-7 binding; per-02 FM006 vocabulary fixed at the 4 admitted values per Codex AGREE; matrix extension target cell fixed; diagram primitives bounded to 5-7 per closed-vertical precedent). Within those constraints, latitude exists on exact card slate, exact MWG/Romer chapter mapping, and the choice of TRANS-001 vs TRANS-002 chapter-overviews schema.

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

Preflight closure-integrity gates land first (AC-0..AC-1), then content artifacts in dependency order (AC-2 reading-table → AC-3 source-role map → AC-4 dependency-order graph → AC-5 diagram primitives → AC-6 style guide), then card slate in 4 batches with per-batch Codex calibration (AC-7), then closure infrastructure (AC-8..AC-10), then boundary + closure-doc updates (AC-11..AC-12), then final Codex review (AC-13).

The cards' content follows the v5 FRA "anchor → topic" partition: every card's stance is determined by which textbook the topic is canonically authored in, not by topic depth. Micro topics (consumer / firm / equilibrium / welfare / market structure / externalities) anchor on MWG; macro topics (Solow / Ramsey / RBC / NK / fiscal / monetary / exchange-rate / business-cycle) anchor on Romer; L1-flavored mechanics (elasticity / AS-AD / monetary-fiscal mechanics / currency parity) anchor on CFA; notes-ledger topics (Chapters 9-10 pp.90-99) anchor on `primary-cfa-notes` if no fuller CFA Vol.1-2 reading covers the same content, otherwise upgrade to `primary-cfa`.

Card naming follows the `ec-*` prefix already declared in `.claude/knowledge/_cfa_note_2_chapter_ledger.md` rows for Chapters 9-10. The remaining 11-15 cards in Batches 0-1 (Micro, Macro) take parallel `ec-<topic>.md` names (e.g., `ec-consumer-utility-and-demand.md`, `ec-firm-profit-maximization.md`, `ec-solow-growth-model.md` — note this latter name may collapse with the notes-ledger `ec-solow-growth-model` Chapter 10 row if the Romer treatment subsumes the notes treatment).

The FM006 branch extension in `lint_cards.py` and `build_manifest.py` follows the per-03 FRA branch as the literal template: copy the 03 branch's structure (admitted-set guard + PDF-path coupling), substitute the 4-stance set, add 2 new PDF path constants (`MWG_PDF`, `ROMER_PDF`), and wire to the per-stance Primary-source admission. Per-card stance enforcement (matching the role-map row to the card frontmatter) is currently NOT in FM006 architecture; this plan does not introduce new enforcement architecture — instead it relies on per-subcorpus FM006 vocabulary admission + AC-3's SCOPE-001/002/003 coverage symmetry + manual review of the per-card role-map table during AC-13 final review. (If per-card stance enforcement is desired later, a future plan can add a SCOPE-004 or FM007 diagnostic; out-of-scope here per Codex's flagged technical-gap.)

### Relevant References

- `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v5.md` — v5 FRA bi-anchor hybrid (template for tri-anchor extension)
- `/home/jakeshea/CFA_reading/.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` — per-03 source-role map (template; 279 lines)
- `/home/jakeshea/CFA_reading/.claude/knowledge/03_financial_reporting_analysis/_style_guide.md` — per-03 style guide (template; 145 lines)
- `/home/jakeshea/CFA_reading/scripts/kb/lint_cards.py` — line 172 `ALLOWED_SOURCE_STANCE`; lines 822-858 per-03 FM006 branch (insertion template); lines 2187-2196 `_ROLE_MAP_ACTIVATED_SUBCORPORA`; lines 2240-2245 SCOPE-001/002/003
- `/home/jakeshea/CFA_reading/scripts/kb/build_manifest.py` — lines 750-776 per-03 FM006 mirror
- `/home/jakeshea/CFA_reading/_corpus_planning/05_source_matrix.md` — line 168 CFA L1 row; rows 176-180 economics anchors (MWG / Romer / Cochrane FTPL / MWG GE / Hart+MasColell)
- `/home/jakeshea/CFA_reading/.claude/knowledge/_cfa_note_2_chapter_ledger.md` — rows for Chapter 9 (pp.90-94) + Chapter 10 (pp.95-99) — 11 pre-named `ec-*` cards
- `/home/jakeshea/CFA_reading/.claude/knowledge/_style_guide_common.md` — shared style rules (RULE-RIGOR-DENSITY, RULE-NUM-NO-WORKED-EXAMPLE, etc.)
- `/home/jakeshea/CFA_reading/volumes/fra-volume-draft.md` — v5 FRA volume-draft template
- `/home/jakeshea/CFA_reading/.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md` — sole active `future-02` deferral reference
- `/home/jakeshea/CFA_reading/.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` — TRANS-001 schema template

## Dependencies and Sequence

### Milestones

1. **M0 — Preflight closure-integrity gates land (AC-0..AC-1).**
   - Phase A: matrix-cell extension (`_corpus_planning/05_source_matrix.md` row 168 `subcorpora` cell + new role-map activation entry in `_ROLE_MAP_ACTIVATED_SUBCORPORA`)
   - Phase B: per-02 FM006 stance branch in `scripts/kb/lint_cards.py` + `scripts/kb/build_manifest.py` + 6+ pytest fixtures
   - Phase C: Codex Round-0 calibration on the tri-anchor stance design + matrix extension; verdict must be AGREE or AGREE_WITH_CHANGES_APPLIED before content authoring starts (fallback: if Codex DISAGREES on tri-anchor, revert to D2 CFA-LOS-First single-primary design — see Synthesis Notes in the draft)

2. **M1 — Content scaffolding lands (AC-2..AC-6).**
   - Phase A: CFA L1 Vol.1-2 economics reading-table extracted via `pdftotext -layout` and recorded in `_source_role_map.md`
   - Phase B: full per-card source-role map authored with stance + anchor + supporting + coverage verdict for all 25-28 planned cards (Codex Round-1 calibration on slate before card authoring)
   - Phase C: dependency-order graph + diagram-primitives library + style guide all authored; lint clean

3. **M2 — Card slate authored in dependency-clean batches (AC-7).**
   - Batch 0 (Micro foundations, 8-10 cards) + Codex calibration
   - Batch 1 (Macro foundations, 8-10 cards) + Codex calibration
   - Batch 2 (L1-core + notes-anchored, 4-6 cards) + Codex calibration
   - Batch 3 (Cross-cutting extension, 0-2 cards, MWG-anchored game-theory only if scope permits) + Codex calibration

4. **M3 — Closure infrastructure lands (AC-8..AC-10).**
   - Phase A: SKILL.md router + meta-router update
   - Phase B: volume outline + volume draft + chapter-overviews
   - Phase C: FTS5 manifest rebuild with MIN_CARDS = 192 + 10 econ-required predicates + latency profiling

5. **M4 — Boundary + closure-doc updates (AC-11..AC-12).**
   - Phase A: resolve or document the 1 active `future-02` reference in `eq-cyclicality-and-cycle-adjustment.md`
   - Phase B: STATUS.md / INDEX.md / README.md / CLAUDE.md updates promoting 02 to closed; also patch the stale-prose inconsistencies (MIN_CARDS, v9 Round count, build-script LOC) flagged by Codex first-pass

6. **M5 — Final cross-vertical Codex review (AC-13).**
   - Codex returns AGREE/COMPLETE or AGREE_WITH_CHANGES_APPLIED with required changes landed

Dependencies: M0 blocks M1 (preflight gates must clear before content lands). M1 blocks M2 (scaffolding must exist before card authoring). M2 blocks M3 (cards must exist before SKILL / volume / manifest reference them). M3 blocks M4 (closure infrastructure must exist before STATUS marks 02 closed). M4 blocks M5 (closure docs must be live before final review). Within each milestone, Phase A blocks Phase B blocks Phase C unless explicitly noted.

## Task Breakdown

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task0a | Extend `_corpus_planning/05_source_matrix.md` row 168 subcorpora cell with `02` | AC-0 | coding | - |
| task0b | Add `"02_economics": "ec"` to `_ROLE_MAP_ACTIVATED_SUBCORPORA` in `scripts/kb/lint_cards.py` | AC-0 | coding | task0a |
| task0c | Run `python scripts/kb/check_source_matrix.py` + full lint + manifest dry-run to verify preflight stability | AC-0 | coding | task0b |
| task1a | Extend global `ALLOWED_SOURCE_STANCE` in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` with `primary-mwg`, `primary-romer` (15 → 17 values) | AC-1 | coding | task0c |
| task1b | Add per-02 FM006 stance branch in `scripts/kb/lint_cards.py` (admitting `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` only) | AC-1 | coding | task1a |
| task1c | Mirror per-02 FM006 in `scripts/kb/build_manifest.py` | AC-1 | coding | task1b |
| task1d | Add `MWG_PDF`, `ROMER_PDF` path constants in both validators | AC-1 | coding | task1c |
| task1e | Add at least 10 pytest fixtures: 4 positive (each of the 4 admitted stances) + 6+ negative (`supporting-only`, `primary-penman`, `primary-damodaran`, `primary-cochrane`, legacy stances, stance-PDF mismatch) | AC-1 | coding | task1d |
| task1f | Codex Round-0 calibration on tri-anchor design + matrix extension; verdict must be AGREE or AGREE_WITH_CHANGES_APPLIED | AC-1 | analyze | task1e |
| task2a | Extract CFA L1 Vol.1-2 economics reading-table via `pdftotext -layout`; verify reading numbers, titles, page spans | AC-2 | coding | task1f |
| task2b | Verify against ledger and historical notes — confirm coverage of monetary/fiscal/exchange-rate/aggregate-output/cycle/elasticity/demand-supply topics | AC-2 | analyze | task2a |
| task3a | Author `.claude/knowledge/02_economics/_source_role_map.md` per-card row table (stub all 25-28 card names + stances + anchors + coverage verdicts) | AC-3 | coding | task2b |
| task3b | Codex Round-1 calibration on the card slate before card authoring; surface any role-map misallocations | AC-3 | analyze | task3a |
| task4a | Author `.claude/knowledge/02_economics/_dependency_order.md` declaring 25-28 cards in 4 batches with explicit prerequisites | AC-4 | coding | task3b |
| task5a | Author `.claude/knowledge/02_economics/_diagram_primitives.md` with 5-7 primitives (supply-demand-equilibrium, indifference-and-budget, solow-accumulation-steady-state, phillips-curve-inflation-unemployment, aggregate-supply-aggregate-demand, exchange-rate-parity-framework, optional game-payoff-matrix) | AC-5 | coding | task4a |
| task6a | Author `.claude/knowledge/02_economics/_style_guide.md` extending common guide with SYMBOLIC-FORMULAS-ONLY + PROHIBITED-PATTERNS + SOURCE-ROLE-POLICY + BOUNDARY-DISCIPLINE + DIAGRAM-INTERPRETATION | AC-6 | coding | task5a |
| task7a | Author Batch 0 Micro foundation cards (11-13 `ec-*` cards, `primary-mwg`): 8-10 pure micro foundations (consumer / firm / equilibrium / welfare / externalities / market-structure) PLUS 3 utility-theory bridge cards per resolved DEC-4 (`ec-utility-and-choice-under-uncertainty.md`, `ec-rental-rate-of-capital-microeconomic-foundation.md`, `ec-risk-aversion-utility-derivation.md`) | AC-7 | coding | task6a |
| task7b | Codex calibration on Batch 0 | AC-7 | analyze | task7a |
| task7c | Author Batch 1 Macro foundation cards (8-10 `ec-*` cards, `primary-romer`) | AC-7 | coding | task7b |
| task7d | Codex calibration on Batch 1 | AC-7 | analyze | task7c |
| task7e | Author Batch 2 L1-Core cards (5-7 `ec-*` cards, `primary-cfa` + `primary-cfa-notes`) including `ec-commodity-price-forecasting.md` per resolved DEC-6 | AC-7 | coding | task7d |
| task7f | Codex calibration on Batch 2 | AC-7 | analyze | task7e |
| task7g | Author Batch 3 Cross-Cutting cards (0-2 `ec-*` cards, `primary-mwg` for game-theory; FTPL deferred per resolved DEC-3); if 0 cards, declare empty batch with deferral-rationale paragraph in `_dependency_order.md` per AC-4 | AC-7 | coding | task7f |
| task7h | Codex calibration on Batch 3 | AC-7 | analyze | task7g |
| task8a | Author `.claude/skills/understanding-economics/SKILL.md` with full card enumeration + meta-routing keywords + boundary notes | AC-8 | coding | task7h |
| task8b | Update meta-router `.claude/skills/navigating-cfa-kb/SKILL.md` to route econ-tagged prompts | AC-8 | coding | task8a |
| task9a | Author `volumes/cfa-quick-read-economics-volume-outline.md` (4 chapters, leaf-to-card map) | AC-9 | coding | task8b |
| task9b | Author `volumes/economics-volume-draft.md` (4-chapter draft, every paragraph cited) | AC-9 | coding | task9a |
| task9c | Author `.claude/knowledge/02_economics/_chapter_overviews.md` with TRANS-001 backing-card coverage for all authored cards | AC-9 | coding | task9b |
| task10a | Extend `scripts/kb/smoke_manifest_scaling.py` with `MIN_CARDS = 192` + 10 econ-required predicates (elasticity, aggregate demand, aggregate supply, monetary policy, fiscal policy, exchange rate, Solow, Phillips, business cycle, comparative advantage) | AC-10 | coding | task9c |
| task10b | Rebuild manifest atomically + retraction-check + run smoke test | AC-10 | coding | task10a |
| task11a | Resolve the 1 active `future-02` reference in `.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md` per resolved DEC-6: rewrite the 05 deferral text to point at the newly-authored `ec-commodity-price-forecasting.md` (Batch 2 card) | AC-11 | coding | task10b |
| task11b | Document boundary discipline in `_style_guide.md` BOUNDARY-DISCIPLINE section against 03/04/05/06/07/09/10/17 with explicit listing of the 8 cost-of-capital/CAPM duplication-prohibited cards in 05 and 09 | AC-11 | coding | task11a |
| task12a | Update STATUS.md "Roadmap" section: v10 = Economics (02), reorder v11/v12; correct stale prose (`MIN_CARDS = 136` → current; `v9 Round 2` → current Round; `~1100 LOC` build_html_volumes → 1924 LOC actual) | AC-12 | coding | task11b |
| task12b | Update `.claude/knowledge/INDEX.md` 02 row from `empty / 0` to `complete / <N>` with primary anchors listed | AC-12 | coding | task12a |
| task12c | Update `README.md` repository-layout block + `CLAUDE.md` "Current state" sentence to "nine Codex-verified-complete verticals" | AC-12 | coding | task12b |
| task13a | Final cross-vertical Codex review of the full v10 deliverable manifest | AC-13 | analyze | task12c |
| task13b | Apply any AGREE_WITH_CHANGES_APPLIED required changes from Codex final review; re-verify all gates pass | AC-13 | coding | task13a |

## Claude-Codex Deliberation

### Agreements

- v10 = Economics (subcorpus 02) is the highest-ROI next vertical per the user's pre-`gen-plan` choice, validated by both Claude's deep-research and Codex's first-pass analysis (largest L1 footprint among empty subcorpora; 5 registered primary/supporting anchors all GOOD-audited; matrix infrastructure ready except 1 cell extension).
- FRA-mirror tri-anchor design is the natural pattern fit (extends v5 FRA's bi-anchor `{primary-penman, primary-cfa, primary-cfa-notes}` to a 4-stance `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` without semantic invention).
- `supporting-only` should be excluded from per-02 vocabulary (matches v5 FRA's exclusion of `supporting-only` from 03; reduces validator complexity and avoids the per-09/06/07/08 semantic-drift risk Codex flagged).
- Card prefix is `ec-*` (matches the names already declared in `.claude/knowledge/_cfa_note_2_chapter_ledger.md` Chapters 9-10).
- `MIN_CARDS = 192` (exact, not "192+"; 167 baseline + 25 lower-bound per resolved DEC-4 + DEC-6).
- Per-card stance enforcement is NOT in current FM006 architecture; v10 does not introduce new enforcement code — instead relies on AC-3 SCOPE-001/002/003 symmetry + per-subcorpus FM006 admission + AC-13 manual review of the per-card role-map table.
- Cochrane FTPL / MWG GE / Hart+MasColell are matrix `supporting`; v10 does NOT upgrade these to `primary`. Cards in Batch 3 cross-cutting are limited to MWG-Micro-anchored content (game-theory chapter in MWG, if present); FTPL-primary cards are deferred to a future plan.
- v10 IS Economics (subcorpus 02); STATUS.md roadmap rewritten per resolved DEC-1.
- 3+ utility-theory bridge cards in Batch 0 per resolved DEC-4 (cross-vertical-heavy framing; explicit boundary discipline vs 05/09).
- Card-count range is 25-28 per resolved DEC-5 (expanded from original 22-26 to absorb DEC-4 + DEC-6 additions).
- `ec-commodity-price-forecasting.md` authored in Batch 2 per resolved DEC-6; 05's deferral text rewritten to point at this card.

### Resolved Disagreements

- **Stance vocabulary** (Claude vs Codex, convergence round 1): Claude's draft proposed `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes, supporting-only}` (5 values, calling it "4-primary"). Codex flagged the count error and recommended dropping `supporting-only` for FRA-pattern parity. **Resolution**: 4-stance set `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` without `supporting-only` (per Codex; matches v5 FRA precedent exactly).
- **Cochrane FTPL / Hart+MasColell extension cards** (Claude vs Codex, convergence round 1): Claude's draft included these as Batch 3 primary anchors. Codex flagged that these rows are matrix `supporting`, not `primary`, so cards cannot legally use them as `Primary raw source:`. **Resolution**: Batch 3 limited to MWG-anchored game-theory only; FTPL and Hart+MasColell-primary cards deferred to a future plan (upper-bound matrix upgrade is out-of-scope for v10).
- **`MIN_CARDS` exactness** (Claude vs Codex, convergence round 1): Claude's draft said "MIN_CARDS = 189+". Codex required exact value. **Resolution**: After DEC-4 + DEC-6 user resolutions expanded the floor to 25 cards, AC-10 states "exact: 167 baseline + 25 lower-bound = 192".
- **Per-card stance enforcement** (Claude vs Codex, convergence round 1): Codex flagged that FM006 doesn't enforce "this exact card must use this stance" — only per-subcorpus vocabulary admission + PDF-path coupling. **Resolution**: v10 does NOT introduce new enforcement architecture; per-card discipline relies on SCOPE-001/002/003 coverage symmetry + manual review during AC-13.
- **AC determinism labels** (Codex round 1): AC-2/AC-6/AC-11/AC-12/AC-13 negative tests are not always operationally falsifiable by lint scripts. **Resolution**: those negative tests are explicitly labeled "Codex review check" rather than presented as deterministic lint failures.
- **Batch 3 cardinality contradiction** (Codex round 1): AC-4 said 2-3 cards, lower bound said may be empty, task table said 0-2 — inconsistent. **Resolution**: standardized to 0-2 cards with an explicit empty-batch declaration requirement in `_dependency_order.md` if 0.
- **AC-1 fixture count** (Codex round 1): "6+ fixtures" was inconsistent with 4 admitted stances plus 6 negative cases. **Resolution**: "at least 10 fixtures" (4 positive + 6+ negative).
- **DEC-1 v10 lineage rewrite** (user-decision, Phase 6): User chose YES — this plan supersedes STATUS.md's prior ordering. **Resolution**: AC-12 records v10 = Economics, v11 = Risk-Mgmt (subcorpus 11), v12 = Behavioral (subcorpus 10).
- **DEC-4 bridge cards scope** (user-decision, Phase 6): User chose "3+ bridge cards (cross-vertical heavy)". **Resolution**: Batch 0 expanded to 11-13 cards (8-10 pure micro + 3 utility-theory bridge cards: `ec-utility-and-choice-under-uncertainty.md`, `ec-rental-rate-of-capital-microeconomic-foundation.md`, `ec-risk-aversion-utility-derivation.md`). Boundary discipline vs 05 WACC mechanics and 09 portfolio-optimization is enforced via AC-6 BOUNDARY-DISCIPLINE Codex review.
- **DEC-5 card-count target** (user-decision, Phase 6): User chose "Open within 22-26 range". With DEC-4 (+3 bridge) and DEC-6 (+1 commodity) absorbed, the effective range becomes 25-28 (floor 25 = 22 + 3 from DEC-4; ceiling 28 = 26 + 2 from DEC-4 + DEC-6). **Resolution**: AC-7 floor 25, ceiling 28; final count emerges from per-batch Codex calibration within this range.
- **DEC-6 commodity-price-forecasting** (user-decision, Phase 6): User chose "Resolve now — author ec-commodity-price-forecasting.md in Batch 2". **Resolution**: AC-11 path (a) is committed; task7e and task11a updated; `ec-commodity-price-forecasting.md` added to Batch 2.

### Convergence Status

- Final Status: `converged`. Phase 5 ran 1 convergence round; all REQUIRED_CHANGES applied in v1.1 (stance-vocab clarifications + AC-1 fixture count + AC-4 Batch 3 cardinality + AC-7.1 ec-* alias closure + AC-10 latency wording + AC-13 process-gate labeling + AC-2/AC-6/AC-11/AC-12 Codex-review-check labels + DEC-2/DEC-3 promotion to Resolved Disagreements). Phase 6 resolved all 4 UNRESOLVED user decisions (DEC-1, DEC-4, DEC-5, DEC-6) with their resolutions recorded in Resolved Disagreements and reflected in AC-4/AC-7/AC-10/AC-11 + task table + path boundaries. No PENDING items remain; the plan is ready for RLCR loop execution.

## Pending User Decisions

All Phase-6 user decisions have been resolved during gen-plan and are recorded in the Resolved Disagreements section. No PENDING items remain at plan-commit time.

## Implementation Notes

### Code Style Requirements

- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", or similar workflow markers
- These terms are for plan documentation only, not for the resulting codebase
- Use descriptive, domain-appropriate naming in code instead

--- Original Design Draft Start ---

# Tri-Anchor FRA-Mirror Hybrid For The Economics Vertical

## Original Idea

v10 Economics vertical (subcorpus 02). Author the .claude/knowledge/02_economics/ vertical end-to-end, mirroring the methodology that produced the 8 closed verticals (08 CB, 06 FI, 07 Deriv, 09 PM, 05 Equity, 03 FRA, 01 QM, 17 Ethics).

CONTEXT — this is the largest empty L1 subcorpus by curriculum footprint (~40-55 LOS spanning Vol.1 last third + Vol.2 first third: Demand/Supply, Firm/Consumer, Markets, Aggregate Output, Business Cycles, Monetary/Fiscal Policy, International Trade, Currency Exchange Rates). The matrix already registers 5 primary/supporting anchors on disk:
- 02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf (primary, GOOD 2588 cpp)
- 02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf (primary, GOOD 2029 cpp)
- 02_Economics/Cochrane_Fiscal_Theory_of_the_Price_Level.pdf (supporting, GOOD 2398 cpp)
- 02_Economics/MasColell_General_Equilibrium_and_Game_Theory.pdf (supporting, GOOD 1967 cpp)
- 02_Economics/Hart_MasColell_Simple_Adaptive_Strategies_Regret_Matching.pdf (supporting, GOOD 1515 cpp; shared with 10)
- CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf (primary, currently subcorpora cell does NOT yet include 02 — needs AC-1-style extension)
- notes/CFA_note_2.ocr.pdf (primary-notes, subcorpora cell already includes 02)

METHODOLOGY RE-USE — the v5 FRA bi-anchor hybrid is the natural template: per-card stance FM006 branch admitting {primary-cfa, primary-mwg, primary-romer, primary-cfa-notes, supporting-only}. Distinct from v3 PM (single CFA+extension), v4 Equity (single Damodaran anchor), v7 QM (single notes anchor), v8 Ethics (doctrinal vocabulary). Probably the closest precedent: v5 FRA's primary-cfa/primary-penman split — apply that pattern across micro/macro/CFA-core/notes domains.

BALLPARK — 22-26 cards across 4 dependency-clean batches:
- Micro batch (8-10 cards anchored on MWG): consumer theory, firm theory, equilibrium, market structure, welfare, externalities
- Macro batch (8-10 cards anchored on Romer): Solow, Ramsey, RBC, NK monetary, fiscal multipliers, exchange-rate parity, business cycles
- L1-core batch (4-6 cards anchored on CFA L1 Vol.1-2 economics readings): elasticity, aggregate supply/demand, monetary/fiscal-policy mechanics, currency exchange rates at L1-LOS depth
- Cross-cutting / extension batch (2-3 cards): game-theory & adaptive strategies anchor (MasColell GE + Hart+MasColell), FTPL framing (Cochrane FTPL)

PRE-REQUISITES — preflight matrix-cell extension (add `02` to CFA L1 combined PDF row's subcorpora cell), per-02 FM006 stance branch in lint_cards.py + build_manifest.py, dependency_order graph, diagram_primitives library, style_guide derived from Codex calibration, source_role_map at full per-card depth, then card authoring in batches with Codex review per batch.

DELIVERABLES — all of: 22-26 cards under .claude/knowledge/02_economics/; SKILL.md at .claude/skills/understanding-economics/; volume outline at volumes/cfa-quick-read-economics-volume-outline.md; volume draft at volumes/economics-volume-draft.md; updated INDEX.md/STATUS.md; FTS5 manifest extended (MIN_CARDS = 189+); manifest scaling smoke test extended with econ-required predicates.

CONSTRAINTS — Critical Rules 1-7 enforced (no worked numerical calculations; every fact has PDF+page citation; ASCII diagrams only; only GOOD-rated PDFs quotable; topic-first directory layout; no math beyond source's rigor; pre-canonical archive informs inventory only). EPUB-blacklist still binding. Per-02 source-role map must constrain which anchor plays primary on which card.

The brainstorm should explore: ideal card slate decomposition; how to handle the unique three-way primary stance (CFA / MWG / Romer); whether to include game-theory and FTPL extension cards or defer them; potential cross-vertical synthesis with 09 (CAPM context), 04 (cost-of-capital context), 10 (game-theory anchor shared); ASCII-diagram primitives needed (supply-demand, IS-LM, AS-AD, Phillips curve, Solow diagram, etc.); methodology adaptations from v5 FRA hybrid to a tri-anchor world.

End-state goal: a structured idea document at .humanize/ideas/ that gen-plan can later consume to produce the full RLCR plan.

## Primary Direction: FRA-Mirror Tri-Anchor Hybrid

### Rationale

Mirror the v5 FRA bi-anchor hybrid exactly, extended to three primaries because micro and macro are textbook-disjoint. Per-card stance branch admits `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes, supporting-only}` — analogous to v5's `{primary-cfa, primary-penman, supporting-only}` but with the textbook anchor split into orthogonal micro/macro halves. Each card declares exactly one primary stance; the source-role map enforces which stance is admissible per topic. 4 dependency-clean batches matching the original idea's micro/macro/L1-core/extension decomposition.

### Approach Summary

Extend the per-subcorpus FM006 enforcement infrastructure (proven in v5 FRA, v4 Equity, v3 Portfolio Management, v7 QM, v8 Ethics) to support a **tri-anchor vocabulary** for subcorpus 02 Economics. The pattern mirrors v5 FRA's bi-anchor hybrid (`{primary-cfa, primary-penman, primary-cfa-notes}` admissible on 03) by decomposing the textbook anchor layer into three orthogonal primaries rather than two:

- `primary-cfa` — cards anchored on CFA L1 Vol.1-2 Economics readings (~40-55 LOS spanning microeconomics, macroeconomics, markets, business cycles, monetary/fiscal policy, international trade, currency exchange rates)
- `primary-mwg` — cards anchored on Mas-Colell+Whinston+Green *Microeconomic Theory* (consumer theory, firm theory, equilibrium, market structure, welfare, externalities)
- `primary-romer` — cards anchored on Romer *Advanced Macroeconomics* 5ed (Solow, Ramsey, RBC, NK monetary, fiscal multipliers, exchange-rate parity, business cycles)
- `primary-cfa-notes` — optional fallback for cards anchored on `notes/CFA_note_2.ocr.pdf` economics chapters (per notes pp.90-99: currency/CIRP/PPP/Mundell-Fleming + MPK/production-function/Solow growth/convergence)

Card composition enforces **exactly one** of the four primaries per card; the source-role map declares which primary is admissible on each topic. This differs from v5 FRA's *per-card choice between two* primaries because micro and macro are **textbook-disjoint**: a Solow-growth card cannot sensibly anchor on consumer-indifference curves (MWG domain), and a consumer-utility card cannot sensibly anchor on monetary-policy reaction functions (Romer domain).

**Concrete mechanisms**:

1. **`scripts/kb/lint_cards.py`**: Add 3 PDF path constants (`MWG_PDF`, `ROMER_PDF`, and extend `CFA_COMBINED_PDF` for Vol.1-2 Econ span); add 2 new stance values (`primary-mwg`, `primary-romer`); add per-02 FM006 branch enforcing `Source Stance ∈ {primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` with PDF-matching logic parallel to the v5 per-03 branch (~80 LOC insertion adjacent to per-01 and per-17 branches).

2. **`scripts/kb/build_manifest.py`**: Mirror the lint per-02 branch in the manifest validator (defense-in-depth; ~60 LOC addition).

3. **`.claude/knowledge/02_economics/_source_role_map.md`** (new): 22-26 row table mapping each planned `econ-*` card to its primary stance + CFA L1 Reading span + supporting-anchor list. Mirrors v5 FRA's row structure: `Card Name | Stance | Anchor Span | CFA Relevance | Reason`. Includes CFA Vol.1-2 reading-table extracted via `pdftotext -layout` and per-chapter MWG/Romer index tables.

4. **`.claude/knowledge/02_economics/_diagram_primitives.md`** (new): 5-7 ASCII diagrams (supply-demand-equilibrium, indifference-and-budget, solow-accumulation-steady-state, phillips-curve-inflation-unemployment, aggregate-supply-aggregate-demand, optional game-payoff-matrix). Each ≤80 columns; all named distinctly across the 01-09/17 registries (verified zero-collision).

5. **`.claude/knowledge/02_economics/_style_guide.md`** (new): Extends `_style_guide_common.md` with 5+ rules: SYMBOLIC-FORMULAS-ONLY (algebra allowed; micro/macro numerical plug-ins forbidden), PROHIBITED-PATTERNS (no utility-function numeric evaluations, production-function plug-ins, equilibrium-price solves, monetary-policy rate simulations), SOURCE-ROLE-POLICY (tri-anchor constraint per source-role map), BOUNDARY-DISCIPLINE (vs 03/04/05/06/07/08/09/10/17 with explicit deferral rows for industrial-organization-beyond-perfect-competition → future-04, behavioral overlays → future-10, financial-sector macro → future-06), DIAGRAM-INTERPRETATION (supply-demand shows quantity/price structure not specific equilibria; Solow shows capital-accumulation trajectory not numeric convergence rates).

6. **`.claude/knowledge/02_economics/_dependency_order.md`** (new): 22-26 cards in 4 dependency-clean batches matching the idea body's decomposition (Micro foundations → Macro foundations → L1-core layer → Cross-cutting extensions). DEP-001..005 cycle/closure invariants satisfied; cross-batch edges only flow forward (Batch 2 cards may depend on Batch 0/1 foundations).

7. **`.claude/skills/understanding-economics/SKILL.md`** (new): 22-26 cards listed by batch; meta-routing section with ~40 trigger keywords (demand, supply, consumer, firm, equilibrium, business cycle, monetary policy, fiscal policy, exchange rate, etc.); boundary notes vs 03/04/05/06/07/08/09/10/17.

8. **`volumes/cfa-quick-read-economics-volume-outline.md`** + **`volumes/economics-volume-draft.md`**: 4-chapter volume (Microeconomic Foundations, Macroeconomic Foundations, L1-Core Economics, Cross-Cutting Extensions) with TRANS-001 backing-card coverage via `.claude/knowledge/02_economics/_chapter_overviews.md`.

9. **Source matrix extension** (`_corpus_planning/05_source_matrix.md`): One-line edit extending CFA L1 combined-PDF row's `subcorpora` cell from `01, 03, 05, 06, 07, 08, 09, 17` to `01, 02, 03, 05, 06, 07, 08, 09, 17`. MWG, Romer, Cochrane FTPL, MWG GE, Hart+MasColell rows already authorize 02.

10. **`pytest` fixtures**: 6-8 new fixtures in `test_lint_cards.py` + `test_build_manifest.py`: 3 positive (one per stance: mwg, romer, cfa), 3 negative (`primary-mwg` card citing Romer PDF; `primary-cfa` card on 02 declaring v3 `primary-cochrane` stance; legacy `theoretical` stance rejection on 02).

11. **Preflight order**: matrix-cell extension → per-02 FM006 stance branch in both validators → 6-8 fixtures → AC-0 Codex calibration on tri-anchor design → role-map + dependency-order + diagram-primitives + style-guide author → Batch 0 cards + Codex calibration → Batches 1, 2, 3 in dependency order each with Codex calibration → SKILL.md → volume outline + draft + chapter-overviews → INDEX.md / STATUS.md / README.md update → manifest rebuild (MIN_CARDS = 189+) + smoke-test extension with econ-required predicates → final cross-vertical Codex review.

### Objective Evidence

- **Lint infrastructure precedent**: v5 FRA per-03 FM006 branch (lines 822-858 in `/home/jakeshea/CFA_reading/scripts/kb/lint_cards.py`) enforces 3-element stance set `{primary-penman, primary-cfa, primary-cfa-notes}` with PDF-matching per stance. Extending to 4 primaries (adding `primary-mwg` and `primary-romer`) requires parallel logic ~80 LOC insertion point at line 859 (after per-01 branch, before per-17 branch).
- **Manifest mirror pattern**: v5 FRA per-03 branch in `build_manifest.py` (lines 750-776) mirrors lint logic for defense-in-depth. Tri-anchor extension adds ~60 LOC at line 777 (after per-01 branch, before per-17 branch).
- **Stance vocabulary registry**: Global `ALLOWED_SOURCE_STANCE` in both `lint_cards.py` (line 172) and `build_manifest.py` (line 95) already includes `primary-penman` (added v5), `primary-damodaran` (added v4), and historical per-06/07/08 primary-* stances. Adding `primary-mwg` and `primary-romer` requires 2-line additions to both registries.
- **PDF path constants**: MasColell+Whinston+Green PDF exists in source matrix row 176: `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf` (GOOD 2588.5 cpp); Romer row 177: `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf` (GOOD 2029.0 cpp). Both have `quotable: yes`, `primary_or_supporting: primary`, and `subcorpora: 02` authorized. Add constants (`MWG_PDF`, `ROMER_PDF`) alongside existing `DAMODARAN_PDF` / `PENMAN_PDF` / `HULL_PDF` patterns (line 280-340 region in `lint_cards.py`).
- **Diagram-primitives precedent**: 01 has 7 primitives, 03 has 6, 05 has 5, 06 has 5, 07 has 5, 08 has 6, 09 has 6, 17 has 1. Adding 02 with 5-7 primitives avoids collision (supply-demand, IS-LM, AS-AD, Phillips curve, Solow, labor-supply, loanable-funds, exchange-rate-parity are all unused in any registered primitives across 01/03/05/06/07/08/09/17).
- **Style-guide structure**: FRA's `/home/jakeshea/CFA_reading/.claude/knowledge/03_financial_reporting_analysis/_style_guide.md` (145 lines) defines 7+ rules (SYMBOLIC-FORMULAS-ONLY, PROHIBITED-PATTERNS, SOURCE-ROLE-POLICY, BOUNDARY-DISCIPLINE, etc.). Economics would mirror at ~150-200 lines.
- **Source-role-map precedent**: FRA's `/home/jakeshea/CFA_reading/.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` (279 lines) enumerates 24 cards + CFA reading-table + Penman chapter index + per-03 stance vocabulary documentation. Economics would mirror at ~300-350 lines for 22-26 cards with CFA Vol.1-2 + MWG + Romer + Cochrane FTPL reading/chapter spans extracted via `pdftotext -layout` (matching v5 AC-68 rigor).
- **Dependency-graph precedent**: FRA `_dependency_order.md` declares 24 cards in 4 batches. Economics mirrors: 4 dependency-clean batches (micro foundations 8-10 + macro foundations 8-10 + L1-core 4-6 + extension 2-3 = 22-28 total). 06 (22 cards), 07 (20 cards), 09 (24 cards), 05 (24 cards) all confirm DEP-001..005 enforcement is mature.
- **Pytest fixture expansion**: FRA v5 AC-67 added 4 new pytest fixtures to `test_lint_cards.py` for `primary-penman` + matrix CITE-012 + unknown-stance. Economics would add 6-8 fixtures parallel to FRA's pattern: 3 positive (one per stance value: mwg, romer, cfa), 3 negative (stance-PDF mismatch, cross-subcorpus stance conflict, legacy-stance rejection). Total fixture count in `test_lint_cards.py`: currently ~65 test helper functions; adding 6-8 economics-specific helpers is a ~10-12% increment.
- **CFA L1 volume authorization**: Economics readings are Vol.1 last third + Vol.2 first third per matrix AC-2.1 (`_corpus_planning/05_source_matrix.md` lines 110-137). The combined-PDF row already authorizes subcorpus 01 for Vol.1; extending to 02 requires only the source-matrix row's `subcorpora` cell edit (line 168: change `01, 03, 05, 06, 07, 08, 09, 17` to `01, 02, 03, 05, 06, 07, 08, 09, 17`).
- **Existing directory skeleton**: `.claude/knowledge/02_economics/` exists but is empty. Ready for 5 infrastructure files + 22-26 card files; zero merge conflicts with existing infrastructure.
- **Cross-reference audit**: No existing cards reference "future-02" as a hard dependency. FRA plan (v5) notes "future-02 Economics" as a deferral target but spot-check shows the reference is in plan prose only, not deployed card body-text. Tri-anchor design does NOT create internal blocking: all 22-26 cards can be authored in dependency-clean batches because micro and macro foundations are orthogonal (consumer theory ≠ business cycles ≠ monetary policy).
- **Hart+MasColell dual-listing**: matrix row 180 carries `subcorpora: 02, 10` — the only on-disk row with explicit cross-listing. This pre-authorizes 02 game-theory extension cards to cite Hart+MasColell while 10 Behavioral Finance separately cites it. No matrix surgery required for the extension batch.

### Known Risks

- **Textbook-mismatch temptation**: Risk that a card author attempts to anchor a monetary-policy topic on MWG (a graduate microeconomic-theory text) because "the source matrix authorizes MWG for 02". *Mitigation*: the per-02 FM006 branch enforces the source-role map's per-card stance assignment; a card declaring `primary-mwg` while addressing "central bank interest-rate policy" would fail FM006 during linting if the role-map row declares that card should use `primary-romer`. The policy is embedded in the role-map, not inferred from PDF title.
- **Lint code bifurcation**: Adding a 4-stance per-subcorpus vocabulary (02) alongside 3-stance (03), 2-stance (05/01/17), and multi-stance (06/07/08/09) vocabularies increases the per-subcorpus FM006 branches from 8 distinct blocks to 9. The linter already mirrors in `build_manifest.py`, so defense-in-depth is maintained, but maintainability burden (if a future FM006 rule changes, 9 sites must be updated in concert) grows by ~12%. *Mitigation*: a future refactoring could extract per-subcorpus vocabulary lists into a shared dictionary, but is beyond this direction's scope.
- **Diagram-primitive naming collision risk (low)**: Economics requires supply-demand, IS-LM, AS-AD, Phillips curve, Solow diagram. Grep of all 8 existing `_diagram_primitives.md` files confirms 0 naming collisions; safe to proceed.
- **Policy constraint brittleness**: The tri-anchor design's strength (orthogonal primaries) is also a weakness: if a future card needs to cite BOTH a micro concept (e.g., firm's profit maximization) AND a macro concept (e.g., aggregate output supply), the single-primary-per-card constraint forces a choice. *Mitigation*: the source-role map's "Reason" column documents why each card uses a specific primary; boundary-spanning cards can be split into two cards or one anchor can be promoted to Supporting (akin to the v5 DEC-3 "Re-teach valuation" decision that allowed 03 Batch-4 cards to cite 05 Equity as supporting context).
- **Style-guide PROHIBITED-PATTERNS definition**: Risk that "micro/macro numerical plug-ins" are poorly scoped during style-guide authoring. Example: the rule must prohibit "utility function `u(x, y) = x^0.5 · y^0.5`; suppose consumer has income $100; choose x=50, y=50 to maximize u" (worked example) but ALLOW "utility function `u(x, y) = x^α · y^(1−α)`; elasticity of substitution `σ = 1 / (1 − α)` for `α ∈ [0, 1]`" (symbolic formula). The shared `_style_guide_common.md` covers symbolic-vs-numeric distinction via NUM-001/NUM-002; per-02 style guide must inherit and specialize with concrete economics examples. *Mitigation*: Codex Round 0 calibration on the style-guide rule text before Batch 0 cards land.
- **CFA L1 Vol.1-2 economics reading-count uncertainty**: The idea body estimates "40-55 LOS spanning Vol.1 last third + Vol.2 first third (R13..R21)" but the repo has not verified exact reading count, page spans, or LOS-per-reading granularity. *Mitigation*: AC-0 preflight `pdftotext -layout` extraction of CFA Vol.1-2 econ reading boundaries; if reading count surprises, the L1-core batch size may need to shift (4-6 → 3-8).
- **Tri-primary FM006 novelty**: This is the first 4-stance per-subcorpus vocabulary (v5 FRA had 3; v3 PM had 4 but with mutual-exclusion via CFA Relevance hint). Risk of Codex pushback on the design. *Mitigation*: AC-0 explicit Codex-opinion request on the tri-primary stance design before Batch 0 authoring starts; if Codex rejects, fall back to D2 CFA-LOS-First (single primary-cfa with MWG/Romer as supporting).

## Alternative Directions Considered

### Alt-1: CFA-LOS-First, Anchor-Indexed-Per-LOS

- Gist: Drive the entire 02 vertical's card slate by CFA L1 reading sequence (R13..R21 spanning Vol.1 Q3-Q4 + Vol.2 Q1-Q2). Every card maps to a specific L1 LOS and declares `Primary raw source: CFA L1 combined-PDF`. MWG, Romer, Cochrane FTPL appear ONLY in `Supporting sources:` where a specific LOS demands theoretical depth. The textbook anchors are subordinated to the LOS sequence — no "MWG batch" or "Romer batch", just LOS-by-LOS cards with anchor selection driven per-LOS. Mirrors v8 Ethics (Vol.6 R56-R60 reading-anchored sequence) extended to a larger reading set; per-02 FM006 admits `{primary-cfa, primary-cfa-notes}` only, narrowing the matrix-level permissive set.
- Objective Evidence:
  - v8 Ethics LOS-sequence precedent at `/home/jakeshea/CFA_reading/plans/cfa-quick-read-kb-plan-v8.md` (AC-1) anchored on CFA L1 Vol.6 Readings 56-60 → 16 cards across 3 batches (5+6+5) with per-card `_source_role_map.md` containing reading-level page-span audit table
  - v7 QM `LOS:` frontmatter field at `/home/jakeshea/CFA_reading/.claude/knowledge/01_quantitative_methods/_source_role_map.md` enforces RULE-01-VOL1-NARROW-OR-LOS as fallback when narrow CFA spans are unavailable
  - 17 FM006 branch at `scripts/kb/lint_cards.py` lines ~770-790 admits only `{primary-cfa, primary-cfa-notes}`; this branch is the smallest per-subcorpus FM006 implementation and would directly templatize for the 02 LOS-first design
  - Economics anchors in matrix rows 176-180 (MWG, Romer, Cochrane FTPL, MWG GE, Hart+MasColell) are all GOOD-audited and quotable; their `primary_or_supporting: primary` cells would be narrowed by the 02 source-role map to supporting-only role on every card under this direction
- Why not primary: Subordinates two registered `primary` anchors (MWG, Romer) to supporting-only via the source-role map, wasting their depth on the 22-26 card slate; produces a thinner, more exam-drill-flavored vertical that under-utilizes the textbook corpus on disk. The tri-anchor approach is closer to the project's "intuition + rigor" goal stated in CLAUDE.md.

### Alt-2: Theory-Tier Stratification (Foundational → Intermediate → Advanced)

- Gist: Stratify the 22-26 cards by theoretical depth, NOT by micro-vs-macro. Batch 1 = foundational mechanisms (consumer demand, perfect competition, AS-AD, Phillips curve, basic monetary policy) — CFA-primary. Batch 2 = intermediate (game theory, monopolistic competition, IS-LM, Solow exogenous growth, sticky prices) — MWG/Romer primary depending on micro vs macro. Batch 3 = advanced (Ramsey, RBC, NK DSGE, FTPL) — Romer/Cochrane primary. Creates a learning ladder; dependency_order graph encodes the ladder explicitly; each batch's calibration round becomes a pedagogical checkpoint.
- Objective Evidence:
  - No closed vertical uses theory-tier batching; 06/07/09/05/03 all use domain-based or chapter-order batching (06 uses bond anatomy → embedded options → credit machinery; 07 uses derivative type → pricing → Greeks → vol surfaces; 09 uses return/risk fundamentals → mean-variance geometry → factor models → extensions; 05 uses Damodaran chapter order; 03 uses analytical purpose)
  - DEP-001..005 cycle/closure invariants in `scripts/kb/lint_cards.py` enforce DAG validity but do not constrain batching axis; theory-tier batches would satisfy DEP-003 first-batch closure if Batch 1 cards have `prerequisite: none`
  - `_diagram_primitives.md` libraries (e.g., 06's 5 primitives at `/home/jakeshea/CFA_reading/.claude/knowledge/06_fixed_income_and_credit/_diagram_primitives.md`) show no theme-based primitive grouping; economics could group supply-demand + AS-AD into a Foundational tier and IS-LM + Solow into Intermediate; orthogonal to existing patterns
  - PM volume outline at `volumes/cfa-quick-read-pm-volume-outline.md` organizes 6 chapters by domain progression, not depth tiers; a theory-tier outline for 02 would be novel and require Codex validation
- Why not primary: Introduces a novel batching axis with no closed-vertical precedent; tier definitions (foundational vs intermediate vs advanced) require Codex calibration that may not converge cleanly; cross-domain dependency edges (foundational micro → intermediate macro) create complex DAG topology that risks DEP-002/DEP-003 violations during batch authoring.

### Alt-3: Notes-First Hybrid (v7 QM Precedent)

- Gist: Lead with `notes/CFA_note_2.ocr.pdf` chapters covering economics; identify which OCR pages map to econ content; build a notes-anchored mini-vertical (~10 cards from notes pp.90-99), then add MWG/Romer/Cochrane extension cards (4-8) on top. CFA L1 plays supporting throughout. Per-02 FM006 stance branch admits `{primary-cfa-notes, primary-mwg, primary-romer, primary-cfa, supporting-only}` with stance priority biased toward `primary-cfa-notes`. Sacrifices breadth for shippability — a smaller vertical (~14-18 cards) with the notes as the consistent backbone.
- Objective Evidence:
  - `_cfa_note_2_chapter_ledger.md` rows 9-10 register TWO economics chapters: Chapter 9 pp.90-94 (6 topics: currency exchange rates, bid-offer spread, CIRP, absolute+relative PPP, capital flows, Mundell-Fleming) and Chapter 10 pp.95-99 (5 topics: MPK/rental price, production-function specification, classical Malthus, Solow growth, absolute+conditional convergence) → 10 distinct topics on notes pp.90-99 → baseline notes-only batch of 10 cards by v7 precedent
  - v7 QM closure at `plans/cfa-quick-read-kb-plan-v7.md` delivered 13 cards in Round 0 from notes pp.1-20 (10 ledger topics → 13 cards via batch-internal collapsing/dependencies); economics has 10 ledger topics on pp.90-99 → ~10-13 notes-anchored cards
  - Matrix row 175 (`notes/CFA_note_2.ocr.pdf`) already carries `subcorpora: 01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 17` — 02 is already authorized; no matrix-cell extension needed for notes-anchored cards
  - v7 plan size (~465 lines for 13 cards) vs v5 FRA plan size (~615 lines for 24 cards) suggests a 14-18-card notes-first 02 plan would be ~500-650 lines, smaller than the full tri-anchor approach
- Why not primary: Caps total card-count at ~14-18 (below the 22-26 idea-body target) and under-utilizes MWG/Romer (registered as `primary` in matrix); produces a smaller, faster-to-ship vertical but with proportionally less curriculum coverage. The user's explicit "v10 = 02 full vertical" choice over the L1-Coverage-Backfill option indicates a preference for breadth over speed.

### Alt-4: Macro-First Staged Build (v10a/v10b Split)

- Gist: Scope down v10 to macro-only — Romer + Cochrane FTPL + CFA macro readings. Defer micro (MWG) to v11. Cards reduced from 22-26 to ~12-14 in a single round; faster Codex iteration; per-02 FM006 admits `{primary-cfa, primary-romer, primary-cfa-notes, supporting-only}` (excludes MWG; Cochrane FTPL reserved for supporting-only). Defers all Mas-Colell micro content (consumer/firm/equilibrium/welfare/externalities) to v10b. 02 remains partially-closed for one extra round but ships faster; the tri-primary stance vocabulary is deferred to v10b.
- Objective Evidence:
  - v2 plan precedent at `plans/cfa-quick-read-kb-plan-v2.md` covered TWO verticals (06 + 07) in a single continuation cycle (06 closed Round 14; 07 closed Round 21); single-plan multi-vertical pattern is established
  - v3 PM source-role map at `/home/jakeshea/CFA_reading/.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` lines 161-201 documents explicit Cochrane Pt.II→future-01, Pt.III→future-06, Pt.IV→future-09-extension boundary-deferral pattern — reusable for v10a's deferral of MWG → v10b
  - v7 QM (1 round, 13 cards) and v8 Ethics (1 round, 16 cards) demonstrate single-anchor verticals close fast; a 12-14 card macro-only tri-anchor (CFA + Romer + notes) v10a likely closes in 4-7 rounds; v3 PM's tri-anchor closed in 7 rounds with 24 cards
  - Matrix Hart+MasColell row 180 cross-listed `02, 10` — deferring v10a's micro/game-theory batch means Hart+MasColell stays uncited by 02 until v10b, but v12 Behavioral can still cite it independently
- Why not primary: Splits 02 into two plans, contradicting the user's explicit choice of "v10 = 02 Economics vertical" (which signaled preference for full closure as v10, not a half-vertical). Also adds plan-level coordination complexity (v10a/v10b naming collides with the STATUS.md's named "v10 = Risk-Mgmt" slot; would force renaming to v11a/v11b or similar).

### Alt-5: Cross-Vertical Synthesis-Driven (Dual-Anchor Cards)

- Gist: Author the 02 vertical jointly with closure-integrity backfill for 01, 09, 04, 10. Specifically include cards that intentionally serve TWO subcorpora via `Repo touchpoints:` cross-links: 02⇔01 probability/distribution from MWG + notes; 02⇔09 CAPM derivation from utility theory (MWG ch.6) cross-linking to 09 SDF card; 02⇔04 cost-of-capital from Romer Ch.10 capital markets (opens 04 vertical's first material); 02⇔10 behavioral overlays on rational-agent models using Hart+MasColell shared row; 02⇔17 market-integrity ethics anchored in microeconomic information-asymmetry. Maximizes cross-vertical lock-in (Codex's noted highest-value criterion).
- Objective Evidence:
  - Cross-vertical `Repo touchpoints:` precedent: `cb-credit-spread-machinery.md` cites `fi-credit-spread-machinery.md` and `fi-default-models-and-recovery.md` from 06; `cb-greeks-delta-gamma-vega.md` cites 07 Greeks cards; `eq-fama-french-construction-at-security-level.md` (05) cites 09 multifactor and anomalies cards
  - Linter CITE-012 at `scripts/kb/lint_cards.py` lines 1066-1074 validates `Primary raw source:` against matrix subcorpora cell, but NOT `Repo touchpoints:`; cross-subcorpus citations in Repo touchpoints are permitted without matrix extension
  - Hart+MasColell row 180 (`subcorpora: 02, 10`) is the only matrix row with explicit dual-listing — confirms design intent for cross-vertical authoring
  - SCOPE-001/002/003 diagnostics (`lint_cards.py` lines 2238-2335) enforce role-map↔card-set symmetry WITHIN a single subcorpus; cross-subcorpus Repo touchpoints do not trigger SCOPE diagnostics
- Why not primary: Largest implementation surface (full 22-26 card vertical + cross-vertical synthesis design + potential manifest-perf regression at 189+ cards) and introduces non-trivial plan-time risk (cost-of-capital boundary between 02 and 04 needs Codex calibration mid-plan; CAPM-derivation card framing between 02 micro utility-theory and 09 portfolio-optimization needs early resolution). The primary direction is simpler and the cross-vertical synthesis elements can be folded in as a Batch 3 enhancement without restructuring the whole plan.

## Synthesis Notes

The primary direction (D1 FRA-Mirror Tri-Anchor Hybrid) supplies the structural backbone — 4 dependency-clean batches, tri-primary FM006 vocabulary, source-role map enforcement — and three of the alternatives layer cleanly on top without restructuring the plan: (a) **D4 Notes-First** elements fold in by routing Chapter 9-10 of `notes/CFA_note_2.ocr.pdf` (currency/CIRP/PPP/Mundell-Fleming + MPK/production-function/Solow growth/convergence) through the `primary-cfa-notes` stance branch in 1-2 cards under the L1-core batch, recovering D4's anchor backbone without sacrificing the textbook depth; (b) **D5 Macro-First** elements fold in by treating Batch 1 (Macro foundations) as the priority-ordered batch — author and close it first before Batch 0 (Micro foundations) to ship a macro-complete slice early without committing to a full v10a/v10b split; (c) **D6 Cross-Vertical Synthesis** elements fold in as a deliberate Batch 3 design choice — specifically the game-theory card under Hart+MasColell (cross-link to future-10), one Solow-growth card with Repo touchpoints to 09's CAPM context, and one capital-rental-rate card with Repo touchpoints to future-04 cost-of-capital — adding cross-vertical lock-in without restructuring the role-map. Two alternatives do NOT fold in: **D2 CFA-LOS-First** is mutually exclusive with the tri-anchor design (subordinates MWG/Romer to supporting-only) and is the natural fallback if Codex rejects the tri-primary FM006 at AC-0; **D3 Theory-Tier Stratification** is novel batching that cannot coexist with D1's micro/macro/L1-core/extension batching without duplicating dependency-order edges. If at AC-0 Codex pushes back on the tri-anchor stance design, the recommended fallback sequence is D1 → D2 (single primary-cfa with MWG/Romer as supporting throughout) → D5 (macro-only slice, deferring micro to v11).

--- Original Design Draft End ---
