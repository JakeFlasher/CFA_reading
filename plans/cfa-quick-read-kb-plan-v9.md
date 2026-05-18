# CFA Quick-Read KB Plan v9 — Preflight Closure-Integrity, Matrix-Cleanup, Role-Map Authoring, And FM006-Stance Migration

## Goal Description

Bundle four pre-vertical-authoring fixes into a single v9 plan, executed across a 3-round RLCR loop, to prepare the repo for the queued v10 Risk-Management vertical and Aggregate-HTML-Book-Bundle infrastructure follow-ons:

1. **Matrix-registration cleanup.** Register the 11 on-disk-but-unregistered PDFs in `_corpus_planning/05_source_matrix.md`, taking the matrix from 20 data rows to **31 rows** (corrected from the draft's earlier "22" miscount). The CFA 2023 Level II and CFA 2022 Level III combined PDFs are registered as `quotable: yes`, `primary_or_supporting: supporting`, with `subcorpora: 13, 15, 16` only (the verticals where L2/L3 is natural curriculum context); no current L1 card may cite them. The raw iOS-scan `notes/CFA_note_2.pdf` (SCAN 0.4 cpp) is registered as `quotable: no`, `primary_or_supporting: n/a` with explicit rationale.

2. **Role-map authoring at full per-card depth for 06 / 07 / 08 + role-map extension for 09.** Subcorpora 06 (22 cards), 07 (20 cards), and 08 (24 cards) currently have NO `_source_role_map.md` file (verified by directory listing). Author new role maps for all three at full per-card depth — primary anchor + supporting anchors + page spans + per-card stance + CFA Relevance + coverage verdict — mirroring the existing 01 / 03 / 05 / 09 / 17 role-map shape. Extend the existing 09 role map with explicit boundary-deferral notes for Cochrane Pt.II → future-01 QM, Cochrane Pt.III → future-06 FI, Cochrane Pt.IV → future-09-extension, Pedersen Pt.III → future-13-wealth-or-future-09-extension, Pedersen Pt.IV → future-13 or future-09-extension.

3. **FM006 per-subcorpus stance-enforcement migration for 06 / 07 / 08.** The user has chosen *enforced* vocabulary semantics: add per-06, per-07, per-08 FM006 branches in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` admitting per-subcorpus narrowed stance sets (e.g., 06 admits `{primary-cfa, primary-hull, primary-lando, primary-brigo, primary-crepey, supporting-only}`); migrate all 66 closed cards' `Source Stance:` lines from legacy `{theoretical, practitioner, mixed}` vocabulary to the new per-subcorpus vocabulary; then remove `{theoretical, practitioner, mixed}` from the global `ALLOWED_SOURCE_STANCE` set. The `supporting-only` stance semantics are extended to be subcorpus-aware (preserving 09's CFA-combined-PDF-required semantics and adding 06/07/08-specific semantics where the primary may be the subcorpus's local primary anchor).

4. **SCOPE-001 / SCOPE-002 / SCOPE-003 lint diagnostics.** Add a `BOUNDARY` / `SCOPE` diagnostic family to `scripts/kb/lint_cards.py` mechanically enforcing role-map ↔ card-set symmetry across the 8 closed verticals: SCOPE-001 (every closed-vertical card has a role-map row), SCOPE-002 (every role-map row references an existing card), SCOPE-003 (no duplicate card key within one role map). The diagnostic family ships behind a new `--check-role-maps` mode and is also activated by default whole-repo lint runs; path-specific lint runs opt out unless the flag is explicit. Register the new codes in `_corpus_planning/06_rule_registry.md`.

5. **Doc-drift repair.** STATUS.md (5 stale spans: lines 78, 83-86, 143-152, 154-156, 226), README.md (matrix-row count + role-map completeness), CLAUDE.md (current-state paragraph), and `.claude/knowledge/INDEX.md` (state lines) all updated to reflect post-v9 state.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: Matrix has exactly 31 data rows after v9, including the 11 new PDFs with correct SHA256 + audit_rating + quotable + primary_or_supporting + subcorpora cells.
  - Positive Tests (expected to PASS):
    - Counting data rows in `_corpus_planning/05_source_matrix.md` (lines beginning with `` | ` ``) returns 31.
    - `python scripts/kb/check_source_matrix.py --root .` exits 0.
    - Each of the 10 substantive new rows has `audit_rating` ∈ `{GOOD, OK}` and a `source_sha256` cell matching `sha256sum <path>` for the on-disk file.
    - The `CFA_Program_Curriculum/CFA_2023_Level_II_Volumes_1-6.pdf` row has `quotable: yes`, `primary_or_supporting: supporting`, `subcorpora: 13, 15, 16` only.
    - The `CFA_Program_Curriculum/CFA_2022_Level_III_Volumes_1-6.pdf` row has `quotable: yes`, `primary_or_supporting: supporting`, `subcorpora: 13, 15, 16` only.
    - The `notes/CFA_note_2.pdf` row has `quotable: no`, `primary_or_supporting: n/a` with a rationale cell or note recording "raw iOS scan; SCAN 0.4 cpp; use `notes/CFA_note_2.ocr.pdf`".
  - Negative Tests (expected to FAIL):
    - A synthetic test card under `.claude/knowledge/02_economics/` declaring `Primary raw source: CFA_Program_Curriculum/CFA_2023_Level_II_Volumes_1-6.pdf Vol.X/pp.Y-Z` causes `python scripts/kb/lint_cards.py` to emit `CITE-012` (subcorpus 02 not in row's `subcorpora` cell).
    - A synthetic test card under any subcorpus citing `notes/CFA_note_2.pdf` causes the linter to emit `CITE-003` (non-quotable row).
    - A matrix row with an invalid `audit_rating` value (e.g., `FOO`) causes `check_source_matrix.py` to exit non-zero.
    - A matrix row with a `source_sha256` cell not matching the on-disk SHA causes `python scripts/kb/build_manifest.py --quiet --retraction-check` to exit non-zero.

- AC-2: `supporting-only` stance validator is refactored to be subcorpus-aware, preserving 09's existing semantics and enabling 06 / 07 / 08-specific semantics, as a prerequisite for the per-vertical atomic migrations.
  - Positive Tests (expected to PASS):
    - In both `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`, the global `supporting-only` validator dispatches to a subcorpus-aware predicate. 09 cards declaring `Source Stance: supporting-only` continue to require `Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` (existing 09 semantics preserved).
    - 06 / 07 / 08 cards declaring `Source Stance: supporting-only` are permitted to have a primary source matching any of their per-subcorpus admissible primary-source paths (defined by the per-vertical FM006 branch).
    - Existing 09 cards pass all gates unchanged.
  - Negative Tests (expected to FAIL):
    - A synthetic 09 card with `Source Stance: supporting-only` and `Primary raw source:` pointing to Cochrane or Pedersen triggers FM006-09.
    - A synthetic 06 card with `Source Stance: supporting-only` and `Primary raw source:` pointing to an out-of-06 PDF (e.g., Damodaran) triggers FM006-06.

- AC-3: Subcorpus 06 atomic migration unit (role-map + FM006-06 branch + 22-card `Source Stance:` migration + stance→primary-source map + fixtures) lands as one coordinated commit checkpoint.
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/06_fixed_income_and_credit/_source_role_map.md` exists with: header preamble; source-stance vocabulary section declaring the admissible set `{primary-cfa, primary-hull, primary-lando, primary-brigo, primary-crepey, supporting-only}` plus the stance→primary-source path map; CFA L1 Vol.5 reading scope index covering R41-R46; chapter indices for Hull, Lando, Brigo+Mercurio, Crepey+Bielecki+Brigo; a per-card table with one row per `fi-*.md` card (22 rows total), each row recording basename + primary anchor path + primary span + supporting anchors + stance + CFA Relevance + coverage verdict (`sufficient`, `thin-defer`, `collapse-into:<other>`); a boundary-deferral section recording Hull §30-37 routes (energy/weather/insurance → out-of-L1; real options → future-04; advanced rate-model material → future-11).
    - `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` each contain a new per-06 FM006 branch admitting the 06 vocabulary and rejecting all other stances (legacy `{theoretical, practitioner, mixed}` as well as cross-subcorpus stances `{primary-cochrane, primary-pedersen, primary-damodaran, primary-penman, primary-cfa-notes}`). The branch additionally checks that each new stance maps to its expected `Primary raw source:` PDF path.
    - All 22 `fi-*.md` cards declare a `Source Stance:` value within the 06 vocabulary. `grep -h '^Source Stance:' .claude/knowledge/06_fixed_income_and_credit/*.md | sort | uniq -c` shows zero `theoretical`, zero `practitioner`, zero `mixed` matches.
    - All 22 06 cards retain `deliverable_ready: true` after migration.
    - 8-10 new fixtures under `scripts/kb/tests/lint_cards_fixtures/` cover: positive admission of each 06 stance; negative rejection of each legacy stance on a 06 card; negative rejection of each cross-subcorpus stance on a 06 card.
  - Negative Tests (expected to FAIL):
    - A 06 card declaring `Source Stance: theoretical` causes the linter to emit FM006-06.
    - A 06 card declaring `Source Stance: primary-hull` but with `Primary raw source:` pointing to Lando or another non-Hull PDF causes the per-06 FM006 branch to emit a stance↔primary-source-mismatch diagnostic.
    - A 06 card declaring `Source Stance: primary-cochrane` (an extension stance reserved for 09) is rejected by FM006-06.

- AC-4: Subcorpus 07 atomic migration unit (role-map + FM006-07 + 20-card migration + stance→primary-source map + fixtures).
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/07_derivatives_and_volatility/_source_role_map.md` exists with: header preamble; vocabulary section declaring `{primary-cfa, primary-hull, primary-glasserman, supporting-only}` + stance→primary-source map; CFA L1 Vol.5 reading-scope index covering R45-R46; chapter indices for Hull and Glasserman; a 20-row per-card table covering all `deriv-*.md` cards; a boundary-deferral section recording Hull §30 (advanced rate models → future-11), Hull §32-37 (credit derivatives → 06, energy/weather/insurance → out-of-L1, real options → future-04), and Glasserman Ch.9+ (quasi-Monte Carlo / rare-event simulation → future-11).
    - Per-07 FM006 branch admits the 07 vocabulary and verifies each stance→primary-source mapping. Rejects legacy and cross-subcorpus stances.
    - All 20 `deriv-*.md` cards declare a `Source Stance:` value within the 07 vocabulary.
    - 6-8 new fixtures cover admission and rejection paths analogous to AC-3.
  - Negative Tests (expected to FAIL):
    - A 07 card declaring `Source Stance: practitioner` triggers FM006-07.
    - A 07 card declaring `Source Stance: primary-glasserman` but with `Primary raw source:` pointing to Hull triggers the stance↔primary-source mismatch within FM006-07.

- AC-5: Subcorpus 08 atomic migration unit (vocabulary-finalization artifact as hard blocker + role-map + FM006-08 + 24-card migration + stance→primary-source map + fixtures).
  - Positive Tests (expected to PASS):
    - A vocabulary-finalization artifact (committed before any 08 enum/code work; recorded in the v9 plan's `## Pending User Decisions` resolution log) declares the exact admissible 08 stance set with one bullet per stance and the matching primary-source path. The exact set is finalized by an inventory pass over the 24 `cb-*.md` cards' existing `Primary raw source:` values, but is expected to fall within `{primary-cfa, primary-calamos, primary-despiegeleer, primary-koziol, primary-philips, primary-thorpkassouf, primary-zubulake, primary-hull, primary-lando, primary-glasserman, primary-anduquan, supporting-only}` (the exact subset committed once the inventory completes).
    - `.claude/knowledge/08_convertible_bonds/_source_role_map.md` exists with: header preamble; vocabulary section listing the finalized stance set + stance→primary-source map; CFA L1 Vol.5 reading-scope index for the CB-relevant subset; chapter indices for each declared primary anchor; 24-row per-card table; boundary-deferral section recording 安道全 Chinese-market scope, Lando Pt.II+ deferrals, and any other un-cited primary-anchor chapter spans.
    - Per-08 FM006 branch admits the finalized vocabulary, verifies stance→primary-source mapping, and rejects legacy / cross-subcorpus stances.
    - All 24 `cb-*.md` cards declare a `Source Stance:` value within the finalized 08 vocabulary.
    - 12-16 new fixtures cover admission and rejection paths across the rich 08 stance space.
  - Negative Tests (expected to FAIL):
    - A 08 card declaring `Source Stance: mixed` triggers FM006-08.
    - A 08 card declaring `Source Stance: primary-damodaran` (a 05 stance) is rejected.
    - A 08 card whose declared stance does not match its `Primary raw source:` PDF path triggers stance↔primary-source mismatch under FM006-08.

- AC-6: Existing 09 role map is extended with explicit Cochrane / Pedersen boundary-deferral text; no changes to 09 card frontmatter or body.
  - Positive Tests (expected to PASS):
    - `.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` contains a new boundary-deferral section enumerating: Cochrane Pt.II (econometric estimation / GMM, Ch.10-15) → future-01 QM; Cochrane Pt.III (term structure of asset pricing, Ch.18-20) → future-06 FI; Cochrane Pt.IV (equity premium and open topics, Ch.21+) → future-09-extension; Pedersen Pt.III (asset allocation, Ch.10-12 or per the book's actual Pt.III scope) → future-13-wealth-or-future-09-extension; Pedersen Pt.IV (macro / global strategies) → future-13 or future-09-extension.
    - All 24 existing 09 cards remain `deliverable_ready: true` with unchanged frontmatter and body.
    - SCOPE-001 / SCOPE-002 / SCOPE-003 (once AC-9 lands) pass cleanly against the extended 09 role map.
  - Negative Tests (expected to FAIL):
    - A synthetic deletion of an existing 09 role-map per-card row (while the corresponding 09 card file still exists) triggers SCOPE-001 (card→map: card exists, map row missing).
    - A synthetic insertion of a role-map row referencing a non-existent `pm-foo.md` card triggers SCOPE-002 (map→card: map row dangling).

- AC-7: Fixture migration in `scripts/kb/tests/lint_cards_fixtures/**`. Legacy-stance fixtures (`practitioner` / `theoretical` / `mixed`) used by unrelated tests are migrated to valid current vocabulary BEFORE legacy stance removal lands, so unrelated allowed/ignored fixtures continue to pass.
  - Positive Tests (expected to PASS):
    - `grep -rE '^Source Stance: (theoretical|practitioner|mixed)' scripts/kb/tests/lint_cards_fixtures/` returns ONLY fixtures that are explicit FM006-rejection negative tests (e.g., new fixtures asserting that a 06 card with `Source Stance: theoretical` is rejected by FM006-06). Generic / unrelated fixtures use a current admissible stance (e.g., `primary-cfa`) with a matching `Primary raw source:` cell.
    - `pytest scripts/kb/tests/ -q` passes against the migrated fixtures.
  - Negative Tests (expected to FAIL):
    - A retained legacy-stance fixture intended as a generic CITE-001 fixture (not an FM006-rejection fixture) causes FM005 / FM006 noise after legacy removal lands; the migration step removes such collisions.

- AC-8: Legacy stance vocabulary `{theoretical, practitioner, mixed}` is removed from the global `ALLOWED_SOURCE_STANCE` set in both `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`, after AC-3 / AC-4 / AC-5 / AC-7 land.
  - Positive Tests (expected to PASS):
    - The literal tokens `"theoretical"`, `"practitioner"`, `"mixed"` no longer appear inside the `ALLOWED_SOURCE_STANCE = {...}` set literal in either validator.
    - `python scripts/kb/lint_cards.py --strict` exits 0 over the full repo (no legacy stance values remain on any card).
    - `python scripts/kb/build_manifest.py --quiet --retraction-check` exits 0.
  - Negative Tests (expected to FAIL):
    - A synthetic card declaring `Source Stance: theoretical` causes FM005 (unknown stance), regardless of subcorpus.

- AC-9: SCOPE-001, SCOPE-002, SCOPE-003 diagnostics implemented in `scripts/kb/lint_cards.py`; `--check-role-maps` mode is added; parser scope is restricted to backticked `*.md` card-filename rows; activated for 01 / 03 / 05 / 06 / 07 / 08 / 09 / 17.
  - Positive Tests (expected to PASS):
    - `python scripts/kb/lint_cards.py --check-role-maps` exits 0 against the live post-v9 repo.
    - `python scripts/kb/lint_cards.py` (default whole-repo mode, no flags) runs the SCOPE checks automatically and exits 0.
    - `python scripts/kb/lint_cards.py path/to/single-card.md` (path-specific synthetic linter test) does NOT run SCOPE checks unless `--check-role-maps` is explicitly passed.
    - When `--check-role-maps` is explicit on a path-specific run, paths outside `.claude/knowledge/<NN>_*/` are ignored (no false positives from temp fixture paths).
    - The SCOPE parser only ingests tables in `_source_role_map.md` files whose first column contains a backticked `*.md` filename; tables with non-card first columns (e.g., 09's `Reading | Title | Page span | …` or boundary-deferral tables like `Pt.II | future-01 QM | …`) are skipped.
    - `_corpus_planning/06_rule_registry.md` contains rows for SCOPE-001, SCOPE-002, and SCOPE-003, each linked to the literal diagnostic-code token in `scripts/kb/lint_cards.py` (so `python scripts/kb/check_rule_registry.py` passes).
    - 10+ pytest fixtures exercise: clean closed subcorpus; missing role-map file for an activated subcorpus; card missing from role map (SCOPE-001); role-map row dangling to a nonexistent card (SCOPE-002); duplicate card key within a single role map (SCOPE-003); auxiliary-file basename in subcorpus directory ignored (`_dependency_order.md`, `_diagram_primitives.md`, `_style_guide.md`, `_chapter_overviews.md`, `README.md`, `INDEX.md`); path-specific temp-fixture tree unaffected by SCOPE; 06 / 07 / 08 included in the SCOPE activation set.
  - Negative Tests (expected to FAIL):
    - Deleting a row for any one of the 167 closed cards from its subcorpus role map triggers SCOPE-001.
    - Inserting a role-map row referencing a non-existent card triggers SCOPE-002.
    - Inserting two role-map rows with identical card-key column values triggers SCOPE-003.
    - A `_source_role_map.md` file missing entirely from an activated closed-vertical subcorpus directory triggers SCOPE-001 with a "missing role map file" variant message (or a sibling `SCOPE-004` if the implementation chooses to separate it; the AC permits either, but a fixture asserts the specific failure mode).

- AC-10: STATUS.md, README.md, CLAUDE.md, and `.claude/knowledge/INDEX.md` state surfaces are repaired in lockstep so all four reflect post-v9 reality.
  - Positive Tests (expected to PASS):
    - `STATUS.md` line corresponding to the prior "15 of 17 topic areas have no authored cards" sentence reads "9 of 17 topic areas remain empty" (or the equivalent precise phrasing) with the 9 empty subcorpora `(02, 04, 10, 11, 12, 13, 14, 15, 16)` enumerated.
    - `STATUS.md` paragraph at lines 83-86 ("matrix covers only the convertible-bond cite-scope corpus + theoretical anchors") is replaced with a description of the post-v9 31-row matrix.
    - `STATUS.md` "Near-term (next 2-3 RLCR loops)" section (formerly lines 141-152) no longer lists 06 / 07 / 05 as next-vertical candidates; instead it lists 11 / 02 / 10 as Tier-1 candidates per the gap-analysis readiness ranking, with v10 explicitly named for 11 Risk Management.
    - `STATUS.md` "Medium-term (subcorpora with on-disk PDFs but no matrix rows)" section is refreshed to reflect that matrix rows now exist for 02 / 10 / 11.
    - `STATUS.md` line 226 ("`_style_guide.md` is currently per-subcorpus (08 only). Once a second vertical lands, lift…") is marked DONE / removed, since the common style guide is already live across all 8 closed verticals.
    - `README.md` Status block reflects 31 matrix rows + role-map completeness across the 8 closed verticals.
    - `CLAUDE.md` current-state paragraph reflects post-v9 state.
    - `.claude/knowledge/INDEX.md` Status block reflects role-map completeness and 167 cards (count unchanged from v8).
    - `grep -nE "15 of 17 topic areas|covers only the convertible-bond cite-scope" STATUS.md` returns no matches.
  - Negative Tests (expected to FAIL):
    - A residual stale phrase from the list above (e.g., "Subcorpus 06 (Fixed Income & Credit): most natural next vertical" as a near-term recommendation) causes the closure review to flag drift and re-open AC-10.

- AC-11: Full deterministic gate stack passes end-to-end over the post-v9 patched surface; manifest scaling smoke test re-runs at `MIN_CARDS = 167`; Codex final cross-vertical review returns AGREE/COMPLETE (or AGREE_WITH_CHANGES_APPLIED with all REQUIRED_CHANGES applied directly by Codex).
  - Positive Tests (expected to PASS):
    - `python scripts/kb/lint_cards.py --strict` exits 0.
    - `python scripts/kb/lint_cards.py --check-deps` exits 0.
    - `python scripts/kb/lint_cards.py --check-skills` exits 0.
    - `python scripts/kb/lint_cards.py --check-style-guide` exits 0.
    - `python scripts/kb/lint_cards.py --check-primitives` exits 0.
    - `python scripts/kb/lint_cards.py --check-outline-topological` exits 0.
    - `python scripts/kb/lint_cards.py --check-role-maps` exits 0 (the new mode).
    - `python scripts/kb/check_source_matrix.py` exits 0.
    - `python scripts/kb/build_manifest.py --quiet --retraction-check` exits 0.
    - `python scripts/kb/check_rule_registry.py` exits 0 (the SCOPE rows are registered).
    - For each volume draft under `volumes/` corresponding to a closed vertical (`cb-volume-draft.md`, `fi-volume-draft.md`, `derivatives-volume-draft.md`, `equity-volume-draft.md`, `fra-volume-draft.md`, `pm-volume-draft.md`, `qm-volume-draft.md`, `ethics-volume-draft.md`): `python scripts/kb/check_volume_citations.py <path>` exits 0 and `python scripts/kb/lint_cards.py --check-document <path>` exits 0.
    - `python scripts/kb/smoke_manifest_scaling.py` (MIN_CARDS = 167) exits 0.
    - `pytest scripts/kb/tests/ tools/tests/ -q` exits 0 (no `PytestReturnNotNoneWarning`).
    - Codex final cross-vertical review against the post-v9 167-card / 31-matrix-row / 4-role-map / 3-SCOPE-diagnostic state returns AGREE/COMPLETE.
  - Negative Tests (expected to FAIL):
    - Any single gate above failing causes v9 closure to be re-opened.
    - A Codex final review verdict of DISAGREE causes the Round 2 RLCR loop to iterate.

## Path Boundaries

Path boundaries define the acceptable range of implementation quality and choices.

### Upper Bound (Maximum Acceptable Scope)
The v9 implementation lands all 11 acceptance criteria in a 3-round RLCR loop (Round 0 preflight + Round 1 content + Round 2 closure). All 11 PDFs registered (10 quotable + 1 non-quotable raw scan); 3 new fully-detailed `_source_role_map.md` files for 06 / 07 / 08 with complete 22 / 20 / 24-card per-card tables, full chapter indices for every primary anchor, and boundary-deferral sections; 1 extended 09 role map; per-06 / per-07 / per-08 FM006 branches added to both validators with stance→primary-source path verification; all 66 closed cards' `Source Stance:` lines migrated; `supporting-only` validator refactored to be subcorpus-aware; legacy `{theoretical, practitioner, mixed}` removed from global `ALLOWED_SOURCE_STANCE`; SCOPE-001 / SCOPE-002 / SCOPE-003 diagnostics with `--check-role-maps` mode and parser-scope restriction to backticked-`*.md` tables; 10+ SCOPE fixtures plus 30+ FM006-migration fixtures plus the fixture-migration repair; rule registry updated; all 4 doc-drift surfaces refreshed in lockstep; full 13-gate stack passes; Codex AGREE/COMPLETE on final review.

### Lower Bound (Minimum Acceptable Scope)
The v9 implementation registers the 11 matrix rows (AC-1); refactors `supporting-only` to be subcorpus-aware (AC-2); ships 3 new role maps for 06 / 07 / 08 at full per-card depth (AC-3 / AC-4 / AC-5); extends the 09 role map (AC-6); ships fixture migration (AC-7); removes legacy stance vocabulary (AC-8); ships SCOPE-001 (presence: every card has a role-map row) but defers SCOPE-002 / SCOPE-003 to a follow-on plan; ships the 4-surface doc-drift repair (AC-10); passes the full 13-gate stack (AC-11) with Codex verdict AGREE_WITH_CHANGES_APPLIED acceptable in place of AGREE/COMPLETE.

### Allowed Choices
- Can use: the existing `scripts/kb/lint_cards.py` Diagnostic dataclass and `_check_*` function pattern; the `scripts/kb/build_manifest.py` validation-mirror pattern; the existing `scripts/kb/tests/test_lint_cards.py` fixture-bucket pattern (temp-directory subprocess invocation); the FM006-branch pattern established by v3 / v4 / v5 / v7 / v8 (per-subcorpus stance-vocabulary admission); `_corpus_planning/06_rule_registry.md` for documenting new automatic diagnostics; the `Vol.<N>/pp.<P-Q>` citation convention for the CFA combined PDFs; the existing role-map shape demonstrated by `.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` (181 lines: header preamble + stance vocabulary + reading-scope index + chapter index + per-card table + boundary-deferral section).
- Cannot use: any new Python dependency beyond stdlib + the existing `markdown` library (which is already an optional dep for HTML rendering, not used here); any new manifest schema column or SQLite table change; any modification of existing card BODIES (only the `Source Stance:` line within each card's YAML frontmatter may change as part of the migration; bodies remain byte-identical); any modification of cards under `.claude/knowledge/01_quantitative_methods/`, `.../03_financial_reporting_analysis/`, `.../05_equity/`, `.../09_portfolio_management_and_asset_pricing/`, or `.../17_cross_cutting/` (only 06 / 07 / 08 card frontmatter is touched, and only the `Source Stance:` line within); any modification of volume drafts under `volumes/`; rewriting STATUS.md from scratch (line-precise edits only); per Critical Rule 1 of `CLAUDE.md`, no worked numerical examples may appear in role-map text or boundary-deferral prose; per Critical Rule 4, only OK/GOOD-rated PDFs may be `quotable: yes` (CFA L2 / L3 are GOOD-confirmed).

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

Round 0 begins with `tools/audit_pdf_quality.py` invocations against each of the 11 unregistered PDFs to capture fresh `audit_rating` / `source_sha256` / characters-per-page values. Those values populate the 11 new matrix rows. Codex reviews the matrix surface before Round 1 begins, because any matrix authorization error in Round 0 cascades into every downstream role-map citation.

Round 1 begins with the `supporting-only` validator refactor — a focused change to both `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` that introduces a subcorpus-aware dispatch. This refactor is a hard prerequisite for the per-vertical migrations, because the new per-06 / per-07 / per-08 FM006 branches admit `supporting-only` with non-CFA primaries (a semantic that the existing global `supporting-only` validator rejects).

Each per-vertical migration (AC-3 / AC-4 / AC-5) is described in the plan as an atomic-unit step, but the implementation may decompose internally into substeps within one logical commit / RLCR checkpoint: (a) add new stance values to `ALLOWED_SOURCE_STANCE` in both validators; (b) add the per-subcorpus FM006 branch with the stance→primary-source path map encoded as a dict; (c) edit the `Source Stance:` line in every card of that subcorpus to use the new vocabulary; (d) author the `_source_role_map.md` file; (e) add fixtures; (f) run the gate stack to verify zero residual diagnostics. The atomic-unit semantics mean substeps (a) through (f) land together in one RLCR-round checkpoint, not as separate iterations.

The 08 vertical's stance vocabulary is finalized inside an inventory pass before any 08 enum / code work begins. The finalized vocabulary is recorded as a resolution-log entry inside this plan's `## Pending User Decisions` section so reviewers can audit the precise spelling and stance→primary-source map.

Once all four role-map files exist (3 new + 1 extended) and all 66 cards are migrated, fixture migration (AC-7) repairs any legacy-stance fixtures in `scripts/kb/tests/lint_cards_fixtures/` that would break after legacy removal. Then AC-8 removes `{theoretical, practitioner, mixed}` from the global `ALLOWED_SOURCE_STANCE` set in both validators.

SCOPE-001 / SCOPE-002 / SCOPE-003 are implemented next, with the `--check-role-maps` activation mode. The parser is scoped to first-column-backticked-`*.md` rows only (skipping the reading-scope tables, chapter-index tables, and boundary-deferral tables). Activation is set up so default whole-repo lint runs the SCOPE checks automatically, while path-specific lint runs (used by some synthetic test fixtures) opt out unless `--check-role-maps` is explicitly passed. The auxiliary-file ignore list contains: `_*.md`, `README.md`, `INDEX.md`, `_chapter_overviews.md`, `_dependency_order.md`, `_diagram_primitives.md`, `_style_guide.md`.

Round 2 begins with the 4 doc-drift surfaces (STATUS.md, README.md, CLAUDE.md, INDEX.md) edited in lockstep. The full 13-gate stack runs once. The manifest scaling smoke test re-runs at MIN_CARDS = 167 (unchanged from v8 since no new cards land). Codex final cross-vertical review closes the loop with AGREE/COMPLETE.

### Relevant References
- `_corpus_planning/05_source_matrix.md` — 20-row matrix that grows to 31 rows.
- `tools/audit_pdf_quality.py` — re-run on each of the 11 PDFs.
- `scripts/kb/check_source_matrix.py` — validates SHA256 + existence + audit-rating cells.
- `scripts/kb/lint_cards.py` — per-subcorpus FM006 branches at lines 595-779 (existing precedent); `_check_chapter_overview_coverage()` at lines 2498-2680 (precedent for boundary-detection logic at the document level); CITE-011 banned-range at lines 271-275, 860-870 (for context — pp.602-615 ban, NOT pp.720-750); CITE-003 at line 814 (non-quotable diagnostic for AC-1 negative test).
- `scripts/kb/build_manifest.py` — `_validate_rows` mirror at line 116 area.
- `.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` — 181-line precedent for role-map structure (header + vocab + reading-scope index + chapter index + per-card table + boundary section).
- `.claude/knowledge/01_quantitative_methods/_source_role_map.md` — 159-line precedent.
- `.claude/knowledge/05_equity/_source_role_map.md` — 344-line precedent (deepest existing role map; reference for what "full per-card depth" looks like).
- `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` — 278-line precedent (hybrid stance pattern useful for 06's multi-anchor vocabulary).
- `.claude/knowledge/17_cross_cutting/_source_role_map.md` — 129-line precedent (narrow vocabulary pattern).
- `scripts/kb/tests/test_lint_cards.py` — 80+ existing fixture buckets; the FM006 / stance-migration / SCOPE fixtures follow the same temp-directory subprocess-invocation pattern.
- `scripts/kb/tests/test_trans_002_explicit_map.py` — 625-LOC test-first fixture precedent for a new diagnostic family (TRANS-002), parallel to the SCOPE family v9 introduces.
- `_corpus_planning/06_rule_registry.md` — machine-checkable rule registry; receives SCOPE-001 / SCOPE-002 / SCOPE-003 rows.
- `plans/cfa-quick-read-kb-plan-v8.md` — v8 plan as the most-recent precedent (16-card vertical closure with 2-round RLCR template; AC-0 preflight + AC-1..AC-14 content + closure).
- `plans/cfa-quick-read-kb-plan-v7.md` — v7 plan as the prototype for tight Round-0-prototype with notes-anchor pattern.

## Dependencies and Sequence

### Milestones

1. **Round 0 (Preflight): Matrix Cleanup + Codex Matrix Review.**
   - Phase 0A: Run `tools/audit_pdf_quality.py` against each of the 11 unregistered PDFs; capture `audit_rating`, `source_sha256`, `cpp`.
   - Phase 0B: Author 11 new rows in `_corpus_planning/05_source_matrix.md` with correct `subcorpora` cells (CFA L2 / L3 limited to `13, 15, 16`; `notes/CFA_note_2.pdf` non-quotable; the 9 substantive PDFs assigned to their proper subcorpora).
   - Phase 0C: Run `python scripts/kb/check_source_matrix.py` + `python scripts/kb/build_manifest.py --quiet --retraction-check` to verify matrix integrity.
   - Phase 0D: Codex review of the matrix surface and `subcorpora` authorization.

2. **Round 1 (Content): Validator Refactor + Per-Vertical Atomic Migrations + Role-Map Extension + Fixture Migration + Legacy Removal + SCOPE Diagnostics.**
   - Phase 1A: `supporting-only` subcorpus-aware validator refactor in both `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`. Existing 09 behavior preserved; per-06 / per-07 / per-08 hooks introduced.
   - Phase 1B: Subcorpus 06 atomic migration unit (FM006-06 branch + 22-card stance migration + role-map authoring + 8-10 fixtures), all landed as one RLCR-checkpoint commit. Gates run to verify zero residual diagnostics.
   - Phase 1C: Subcorpus 07 atomic migration unit (FM006-07 + 20-card migration + role-map + 6-8 fixtures).
   - Phase 1D: Subcorpus 08 atomic migration unit. Substep D.1 is the vocabulary-finalization inventory pass producing the hard-blocker artifact recorded in `## Pending User Decisions`. Substep D.2 is the atomic commit (FM006-08 + 24-card migration + role-map + 12-16 fixtures).
   - Phase 1E: Extend `.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` with Cochrane Pt.II / Pt.III / Pt.IV and Pedersen Pt.III / Pt.IV boundary-deferral text. No 09 card changes.
   - Phase 1F: Codex review of all 4 role-map surfaces + 3 new FM006 branches + the supporting-only refactor.
   - Phase 1G: Fixture migration in `scripts/kb/tests/lint_cards_fixtures/**` — migrate generic legacy-stance fixtures to current vocabulary; retain only intentional legacy-stance-rejection fixtures.
   - Phase 1H: Remove `{theoretical, practitioner, mixed}` from global `ALLOWED_SOURCE_STANCE` in both validators.
   - Phase 1I: Implement SCOPE-001 / SCOPE-002 / SCOPE-003 in `scripts/kb/lint_cards.py`; add `--check-role-maps` mode with the documented activation rules; restrict parser scope to first-column-backticked-`*.md` rows; ignore auxiliary files. 10+ fixtures.
   - Phase 1J: Update `_corpus_planning/06_rule_registry.md` with SCOPE-001 / SCOPE-002 / SCOPE-003 rows.

3. **Round 2 (Closure): Doc-Drift Repair + Full Gate Stack + Manifest Smoke Test + Codex Final Review.**
   - Phase 2A: Edit `STATUS.md` lines 78 / 83-86 / 143-152 / 154-156 / 226 in lockstep with the post-v9 state. Refresh near-term roadmap to name 11 / 02 / 10 as Tier-1 candidates with v10 → 11 Risk Management.
   - Phase 2B: Refresh `README.md` Status block to reflect 31 matrix rows + role-map completeness.
   - Phase 2C: Refresh `CLAUDE.md` current-state paragraph.
   - Phase 2D: Refresh `.claude/knowledge/INDEX.md` Status block.
   - Phase 2E: Run the full 13-gate stack listed in AC-11 Positive Tests.
   - Phase 2F: Re-run `python scripts/kb/smoke_manifest_scaling.py` at MIN_CARDS = 167.
   - Phase 2G: Codex final cross-vertical AGREE/COMPLETE review against the post-v9 state.

Dependencies: Round 1 depends on Round 0's Codex matrix review. Phase 1A is a prerequisite for Phases 1B / 1C / 1D. Phases 1B / 1C / 1D may be sequenced in any order (they are independent atomic units), but each must complete and pass gates before the next begins to avoid cross-vertical churn. Phase 1E (09 role-map extension) is independent of 1B / 1C / 1D and may run in parallel logical order. Phase 1G (fixture migration) is a prerequisite for Phase 1H (legacy removal). Phase 1I depends on Phases 1B–1E (SCOPE needs all 4 role maps in place to validate against). Round 2 depends on Round 1's Codex review.

## Task Breakdown

Each task includes exactly one routing tag: `coding` (implemented by Claude) or `analyze` (executed via Codex through `/humanize:ask-codex`).

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task1 | Run `tools/audit_pdf_quality.py` against each of the 11 unregistered PDFs; record audit_rating + SHA256 + cpp in a Round-0 evidence note | AC-1 | coding | - |
| task2 | Author 11 new matrix rows in `_corpus_planning/05_source_matrix.md` with correct subcorpora cells; CFA L2 / L3 limited to `13, 15, 16`; `notes/CFA_note_2.pdf` non-quotable | AC-1 | coding | task1 |
| task3 | Codex Round-0 review of matrix surface + subcorpora authorization | AC-1 | analyze | task2 |
| task4 | Refactor `supporting-only` validator in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` to be subcorpus-aware; preserve 09 semantics; introduce per-06 / per-07 / per-08 hooks | AC-2 | coding | task3 |
| task5 | Inventory existing 06 cards' `Primary raw source:` distribution; design per-06 stance vocabulary + stance→primary-source path map | AC-3 | coding | task4 |
| task6 | 06 atomic migration unit (single RLCR checkpoint): add 06 stances to `ALLOWED_SOURCE_STANCE`; add per-06 FM006 branch with stance↔primary-source verification; migrate 22 `fi-*.md` cards' `Source Stance:` lines; author `.claude/knowledge/06_fixed_income_and_credit/_source_role_map.md` | AC-3 | coding | task5 |
| task7 | Add 8-10 FM006-06 fixtures to `scripts/kb/tests/lint_cards_fixtures/` (positive admission + negative rejection of legacy + cross-subcorpus stances + supporting-only-06 semantics) | AC-3 | coding | task6 |
| task8 | Inventory existing 07 cards' `Primary raw source:` distribution; design per-07 stance vocabulary + stance→primary-source path map | AC-4 | coding | task4 |
| task9 | 07 atomic migration unit (single RLCR checkpoint): add 07 stances to `ALLOWED_SOURCE_STANCE`; add per-07 FM006 branch; migrate 20 `deriv-*.md` cards; author `.claude/knowledge/07_derivatives_and_volatility/_source_role_map.md` | AC-4 | coding | task8 |
| task10 | Add 6-8 FM006-07 fixtures | AC-4 | coding | task9 |
| task11 | Subcorpus 08 vocabulary finalization (HARD BLOCKER for task12): inventory all 24 `cb-*.md` cards' `Primary raw source:` values; produce the artifact (exact admissible stance set + per-stance primary-source path map + supporting-only-08 semantics), recorded as a resolution-log entry in this plan's `## Pending User Decisions` section. No 08 enum / code work begins until this artifact is recorded | AC-5 | analyze | task4 |
| task12 | 08 atomic migration unit (single RLCR checkpoint): add 08 stances to `ALLOWED_SOURCE_STANCE`; add per-08 FM006 branch; migrate 24 `cb-*.md` cards; author `.claude/knowledge/08_convertible_bonds/_source_role_map.md` | AC-5 | coding | task11 |
| task13 | Add 12-16 FM006-08 fixtures | AC-5 | coding | task12 |
| task14 | Extend `.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` with Cochrane Pt.II → future-01 QM / Pt.III → future-06 FI / Pt.IV → future-09-extension; Pedersen Pt.III → future-13 / Pt.IV → future-13 or future-09-extension boundary-deferral text. No 09 card changes | AC-6 | coding | task3 |
| task15 | Codex Round-1 review of all 4 role-map surfaces (3 new + 1 extended) + 3 new FM006 branches + supporting-only refactor | AC-3 AC-4 AC-5 AC-6 | analyze | task7, task10, task13, task14 |
| task16 | Fixture migration: scan `scripts/kb/tests/lint_cards_fixtures/**` for legacy-stance fixtures; migrate generic / unrelated fixtures to current admissible stances with matching `Primary raw source:` cells; retain only intentional legacy-stance-rejection fixtures | AC-7 | coding | task15 |
| task17 | Remove `{theoretical, practitioner, mixed}` from `ALLOWED_SOURCE_STANCE` in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` | AC-8 | coding | task16 |
| task18 | Implement SCOPE-001 (card→map) + SCOPE-002 (map→card) + SCOPE-003 (duplicate-row) in `scripts/kb/lint_cards.py`; add `--check-role-maps` mode; restrict parser scope to first-column-backticked-`*.md` rows; configure activation (default whole-repo runs SCOPE; path-specific opt-in unless flag explicit; path-specific role-map checks ignore non-`.claude/knowledge/<NN>_*/` paths); ignore auxiliary files | AC-9 | coding | task17 |
| task19 | Add 10+ SCOPE fixtures (clean closed subcorpus; missing role-map file; SCOPE-001 / SCOPE-002 / SCOPE-003 trigger fixtures; auxiliary-file ignored; path-specific temp fixture unaffected; 06 / 07 / 08 included in activation) | AC-9 | coding | task18 |
| task20 | Update `_corpus_planning/06_rule_registry.md` with SCOPE-001 / SCOPE-002 / SCOPE-003 rows (Source / Enforcement / Diagnostic Code / Rationale / Last Audit columns); ensure `python scripts/kb/check_rule_registry.py` passes | AC-9 | coding | task19 |
| task21 | Repair `STATUS.md` lines 78 / 83-86 / 143-152 / 154-156 / 226 in lockstep with post-v9 state | AC-10 | coding | task20 |
| task22 | Refresh `README.md` Status block for 31 matrix rows + role-map completeness | AC-10 | coding | task21 |
| task23 | Refresh `CLAUDE.md` current-state paragraph | AC-10 | coding | task21 |
| task24 | Refresh `.claude/knowledge/INDEX.md` Status block | AC-10 | coding | task21 |
| task25 | Run the full 13-gate stack listed in AC-11; verify zero diagnostics from any gate | AC-11 | coding | task22, task23, task24 |
| task26 | Re-run `python scripts/kb/smoke_manifest_scaling.py` at MIN_CARDS = 167; record latencies in a closure-evidence note | AC-11 | coding | task25 |
| task27 | Codex final cross-vertical review against the post-v9 state; require AGREE/COMPLETE (or AGREE_WITH_CHANGES_APPLIED with all REQUIRED_CHANGES applied directly by Codex) | AC-11 | analyze | task26 |

## Claude-Codex Deliberation

### Agreements

- The bundle's scope is coherent now that the 06 / 07 / 08 role maps are full card-by-card depth and SCOPE-001 / SCOPE-002 / SCOPE-003 are inside v9.
- The matrix grows from 20 data rows to 31 (not the draft's earlier "22" miscount).
- Keeping Hull §28 cited by 06 and Hull §31 cited by 07 is correct; only Hull §30 and §32-37 boundaries get deferral notes (the pp.602-615 CITE-011 banned range is narrower than the §28/§31 citations).
- Doc-drift repair must span multiple `STATUS.md` lines (78, 83-86, 143-152, 154-156, 226), not only line 226.
- The 3-round RLCR structure (Round 0 preflight + Round 1 content + Round 2 closure) mirrors v8's pattern and remains workable.
- `supporting-only` semantics must be subcorpus-aware to admit non-CFA primaries for 06 / 07 / 08 without disturbing 09's existing CFA-combined-PDF-required semantics.
- Each per-vertical migration is an atomic-unit step combining stance-enum addition, FM006 branch, card migration, role-map authoring, and fixtures inside one RLCR-round checkpoint.
- The 08 stance vocabulary is finalized inside an inventory artifact (task11) as a hard blocker before any 08 enum / code work begins.
- The SCOPE parser restricts to first-column-backticked-`*.md` rows only; reading-scope and boundary-deferral tables in role maps are not parsed by SCOPE.
- Default whole-repo lint runs `--check-role-maps`; path-specific lint runs opt out unless the flag is explicit.

### Resolved Disagreements

- **Matrix row count.** Claude's earlier draft mentioned "22 matrix rows" post-v9; Codex correctly identified the current data-row count as 20 and the post-v9 count as 31. Resolution: plan uses the verified 31.
- **Hull tail-chapter coverage.** Claude's draft initially claimed Hull §30-37 was entirely un-cited in 07; Codex pointed to existing 07 / 06 citations of Hull §31 / §28 in the pp.720+ range. Resolution: deferral text in 07's role map explicitly excludes §28 / §31 (which remain cited) and only defers §30 and §32-37; 07's existing citations are unchanged.
- **`supporting-only` subcorpus semantics.** Round-3 Codex review surfaced that the current global `supporting-only` validator imposes 09-specific constraints (CFA combined PDF required as primary) that would reject legitimate 06 / 07 / 08 cards. Resolution: AC-2 introduces a subcorpus-aware refactor as a hard prerequisite for AC-3 / AC-4 / AC-5.
- **AC-6 negative diagnostic expectation.** Claude's v3 candidate said the negative test (removing an existing 09 role-map row while the card persists) triggers SCOPE-002; Codex pointed out that scenario is card→map failure, not map→card. Resolution: AC-6 negative correctly cites SCOPE-001 (card→map) for that scenario; SCOPE-002 is reserved for map→card dangling rows.
- **Doc-drift surface scope.** Claude's draft restricted the doc-drift repair to STATUS.md line 226; Codex flagged multiple additional stale spans. Resolution: AC-10 enumerates 5 STATUS.md targets plus README.md / CLAUDE.md / INDEX.md.
- **Fixture-migration interaction with legacy removal.** Codex flagged that removing `{theoretical, practitioner, mixed}` from global `ALLOWED_SOURCE_STANCE` would break unrelated fixtures in `scripts/kb/tests/lint_cards_fixtures/`. Resolution: AC-7 + task16 introduce a fixture-migration step before AC-8's legacy removal.
- **Atomic ordering vs decomposed task list.** Codex flagged that the round-2 prose called for atomic per-vertical commits but the task list decomposed each into separately-dependent tasks. Resolution: the plan documents that the decomposed substeps within each AC-3 / AC-4 / AC-5 land together as one RLCR-round checkpoint (one logical commit), even though the task list enumerates substeps for clarity.

### Convergence Status

- Final Status: `converged` (REQUIRED_CHANGES from round 3 — `supporting-only` validator refactor, atomic-ordering clarification, task14 / task11 as 08-vocab hard blocker — are applied in this final plan v4; Codex's UNRESOLVED column after round 3 was "None after the above changes").

## Pending User Decisions

All pending user decisions from gen-plan Phase 6 have been resolved during the convergence loop. The decision log below records the resolutions for traceability; no items remain in `PENDING` state.

- DEC-1: Scope of new `_source_role_map.md` files for subcorpora 06 / 07 / 08.
  - Claude Position: Boundary-deferral addenda only (smallest scope; consistent with "small one-loop" framing).
  - Codex Position: Either full card-by-card or addenda-only; both are admissible; Codex flagged that calling the maps "complete" while authoring only addenda would mislead.
  - Tradeoff Summary: Full maps require reverse-engineering 66 cards (22 + 20 + 24) but produce durable per-card traceability matching the 01 / 03 / 05 / 09 / 17 precedent; addenda-only is smaller but creates an inconsistent role-map shape across the 8 closed verticals.
  - Decision Status: User chose "Full card-by-card reverse-engineered maps" (maximalist scope). The plan reflects this in AC-3 / AC-4 / AC-5.

- DEC-2: Quotability of the CFA Level II (2023) and Level III (2022) combined PDFs.
  - Claude Position: Register as future-support only with restricted subcorpora `13, 15, 16` (the verticals where L2 / L3 is natural curriculum context).
  - Codex Position: Same; recommended explicit DEC to anchor the policy.
  - Tradeoff Summary: Future-support registration preserves DEC-3's CFA L1 series cap while making L2 / L3 available for 13 / 15 / 16 when those subcorpora open; non-quotable registration tracks the PDFs in inventory only.
  - Decision Status: User chose "Register as future-support only with restricted subcorpora" (recommended option). The plan reflects this in AC-1.

- DEC-3: SCOPE diagnostic depth in v9.
  - Claude Position: Defer to a follow-on plan to keep v9 small.
  - Codex Position: Diagnostic-driven institutionalization is the right long-term fix; can be scoped to v9 if user accepts the larger surface.
  - Tradeoff Summary: Defer keeps v9 small; full completeness in v9 institutionalizes the audit immediately before subcorpus 11 Risk Management opens.
  - Decision Status: User chose "Add full role-map completeness diagnostic in v9" (maximalist option). The plan reflects this in AC-9 (SCOPE-001 / SCOPE-002 / SCOPE-003).

- DEC-4: 06 / 07 / 08 stance-vocabulary enforcement.
  - Claude Position: Documentation-only (smaller scope; cards stay locked).
  - Codex Position: If enforced, must update both validators' `ALLOWED_SOURCE_STANCE`, add per-subcorpus FM006 branches, and migrate ~66 closed cards' frontmatter.
  - Tradeoff Summary: Documentation-only is simpler but leaves the role-map vocabulary advisory; enforced vocabulary creates per-vertical narrowing consistent with the v3 / v4 / v5 / v7 / v8 pattern but expands v9 scope significantly (~30-40 new fixtures + 66 card edits + per-subcorpus FM006 branches in both validators).
  - Decision Status: User chose "Enforced vocabulary with per-subcorpus FM006 branches" (maximalist option). The plan reflects this in AC-2 (supporting-only refactor as prerequisite) and AC-3 / AC-4 / AC-5 (per-vertical atomic migrations).

- DEC-5: Subcorpus 08 finalized stance vocabulary.
  - Claude Position: Cannot be set until inventory pass over 24 `cb-*.md` cards is complete; tentative working set is `{primary-cfa, primary-calamos, primary-despiegeleer, primary-koziol, primary-philips, primary-thorpkassouf, primary-zubulake, primary-hull, primary-lando, primary-glasserman, primary-anduquan, supporting-only}`.
  - Codex Position: Acceptable to defer if task11 is a hard blocker recorded as an artifact before any 08 enum / code work begins.
  - Tradeoff Summary: Inventory before enum design avoids stance-name drift; deferral is bounded and recorded.
  - Decision Status: Resolved — task11 in this plan's task breakdown is the hard-blocker artifact for the 08 vocabulary. The exact set is finalized inside the v9 RLCR loop's Round 1 Phase 1D substep, recorded back into this DEC-5 entry, and approved by Codex before task12 begins. Tentative set above is the working baseline; finalized set will replace it during the loop.

## Implementation Notes

### Code Style Requirements
- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Phase", "Step", "Round", "task1", "DEC-", or similar workflow markers from this plan document.
- These terms are for plan documentation only, not for the resulting codebase.
- Use descriptive, domain-appropriate naming in code instead. For instance, the SCOPE diagnostic implementation may use a function name such as `_check_role_map_coverage()`, not `_check_ac9()`. The fixture filenames may include the diagnostic code (e.g., `test_scope_001_card_missing_from_map.py`) but not the AC number.
- The `_source_role_map.md` files document the per-card stance + anchor + span mapping; that documentation is the source-of-truth for cards' `Source Stance:` and `Primary raw source:` declarations, but the markdown files themselves should not reference AC numbers, task IDs, or this plan's section names.
- The new diagnostic codes (SCOPE-001 / SCOPE-002 / SCOPE-003) are first-class identifiers in the diagnostic system and SHOULD appear in code, registry, and rule documentation. They are not plan-progress markers; they are deterministic-gate codes.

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

# Atomic v9 Preflight Bundle For Matrix And Closure Integrity

## Original Idea

Brainstorm a single, well-scoped next-stage plan idea for the CFA_reading repo (working dir /home/jakeshea/CFA_reading) following Codex-recommended sequencing.

## Repo state recap (verified)
- Eight Codex-verified-complete verticals (167 cards): 01 QM, 03 FRA, 05 Equity, 06 Fixed Income, 07 Derivatives, 08 Convertible Bonds, 09 PM, 17 Ethics
- Nine empty subcorpora: 02 Econ, 04 CorpFin, 10 Behavioral, 11 RiskMgmt, 12 AltInv, 13 Wealth, 14 Microstructure, 15 Performance, 16 ESG
- STATUS.md already names 4 queued follow-on plans: v9 L1-Coverage-Backfill, v10 Risk-Management-Vertical, Aggregate-HTML-Book-Bundle, broader-PDF-matrix-registration cleanup

## Gap-analysis findings (Claude + Codex verified)
A. Matrix-registration cleanup: 11 on-disk-but-unregistered PDFs (5 in 02_Economics: Mas-Colell Micro/GE+GameTheory, Romer Advanced Macro 5ed, Cochrane Fiscal Theory, Hart-Mas-Colell Adaptive Strategies; 2 in 10_Behavioral_Finance: Shleifer 2000, Gennaioli-Shleifer; McNeil-Frey-Embrechts in 11_Risk_Management; CFA L2 2023 + L3 2022 combined PDFs; notes/CFA_note_2.pdf raw scan stays non-quotable). All 10 substantive PDFs audit GOOD.

B. 9-missing-subcorpus readiness ranking: 11 Risk Management (5/5), 02 Economics (5/5), 10 Behavioral Finance (5/5) are Tier-1 ready; 04 CorpFin (2/5) needs sourcing; 12/13/14/15/16 are deferred.

C. Closure-integrity gaps inside the 8 closed verticals:
  - 09 PM: Cochrane Pt.II–IV un-cited (MEDIUM, not HIGH per Codex correction — role map already indexes Pt.II-IV; defect is missing boundary deferral note linking Cochrane Pt.II → future-01 QM and Pt.III–IV → future-06 FI)
  - 09 PM: Pedersen Pt.III–IV un-cited (Pedersen has Pt.I–IV only, no Pt.V — earlier claim of "Pt.V" was wrong)
  - 07 Derivatives: Hull §30–37 mostly un-cited but NOT entirely (07 cites Hull §31 pp.720-750 in `deriv-risk-neutral-measure.md`; 06 cites Hull §28 pp.720-740 in `fi-hjm-forward-rate-framework.md`) — defect is missing explicit out-of-scope deferral notes in 07's `_style_guide.md` for credit derivatives (→ 06), energy/weather/insurance (out-of-L1), real options (→ future-04)
  - 05 Equity Damodaran Ch.25-33 / 03 FRA Penman page-gaps / 01 QM Vol.1 broad-band — all already cleanly deferred in role maps, no defect
  - STATUS.md line 226 stale: claims "_style_guide_common.md cross-cutting lift" pending; it's already live and all 8 closed verticals extend it

D. Infrastructure follow-ons (named but unscheduled): Aggregate-HTML-Book-Bundle, audit-quarterly cadence, three missing skill routers (understanding-economics, understanding-behavioral-finance, understanding-risk-management — only the 3rd is in scope for v10).

## Codex-recommended next-stage sequence (modified Plan B)
1. Matrix cleanup (small one-loop)
2. Closure-integrity patch (small one-loop): 09 Cochrane/Pedersen boundary notes + 07 Hull tail deferral notes + STATUS.md stale-text repair
3. HTML Book Bundle (medium-large; generalize 08's `cb-book.html` builder to all 8 closed verticals; uses existing `scripts/kb/build_html_volumes.py` + `_volume_resolver.py`)
4. v10 Risk Management (subcorpus 11; large; full vertical authoring on McNeil-Frey-Embrechts QRM with hybrid notes/CFA stance mirroring v7's pattern)
5. Then reprioritize 02 vs 10 afterwards

## Idea-draft request

Please brainstorm a SINGLE coherent plan-idea drafted to become the next gen-plan input. It should:
1. Combine items 1 + 2 (matrix cleanup + closure-integrity patch) into a single preflight bundle plan named something like "v9 Preflight Closure-Integrity & Matrix-Cleanup Patch" — because both are small one-loop fixes that share the same gating discipline (lint + manifest + retraction-check) and they share a common touchpoint (matrix rows are exactly what enable the new deferral notes to validly cite L2/L3 if needed).
2. Carve the HTML Book Bundle into its own plan-idea (v10 candidate) — because the bundle work has its own deliverables, generalizes existing scripts, and ships 8 volumes simultaneously without requiring any new card authoring.
3. Defer v10 Risk-Management-Vertical and the rest of the missing-subcorpus pipeline to a follow-on plan-idea (v11 candidate) — because the matrix cleanup in step 1 is a prerequisite for that authoring and HTML bundling can ship interim.

Anchor each idea to actual file paths in the repo (use the existing v1-v8 plan structure as template). Don't write tasks/AC yet — that comes from /humanize:gen-plan. Produce an idea-draft suitable for the user to review before going into gen-plan.

## Primary Direction: Atomic Single-Loop Monolith

### Rationale

Compress all matrix-row registrations + all closure-integrity boundary notes + STATUS.md stale-text repair into ONE RLCR round mirroring v7's tight Round-0 prototype, so the lint+manifest+retraction-check gate runs once over the entire patch surface instead of being amortized across multiple loops.

### Approach Summary

**Core Design:** Compress matrix-registration cleanup (11 unregistered PDFs across 02, 10, 11, and the CFA L2/L3 volumes) + closure-integrity boundary notes (un-cited source spans in 09 Cochrane Pt.II–IV / Pedersen Pt.III–IV, 07 Hull §30–37, and stale STATUS.md line 226) into a single RLCR loop contract that runs all three gate categories — linter gates, manifest-build gate, and pytest suite — **once over the entire patched surface** rather than amortized across separate loops.

**Mechanism:** Author a unified "v9 Preflight Closure-Integrity & Matrix-Cleanup Patch" plan structured in a tightly-coupled two-round RLCR loop mirroring the v8 ethics closure's Round-0 → Round-1 template:

- **Round 0 (Preflight + Content):** Matrix row registrations for all 11 unregistered PDFs are landed in `_corpus_planning/05_source_matrix.md` first, then closure-integrity boundary-deferral text is landed in per-subcorpus `_source_role_map.md` auxiliary files (extending the existing 09 / 05 / 03 / 01 / 17 role-map pattern; NEW role maps may be authored for 06 / 07 / 08 which currently lack them — see Synthesis Notes for why this matters). Codex verifies contract scope, lint gates all pass, retraction-check clean.
- **Round 1 (Closure):** `STATUS.md` / `CLAUDE.md` / `README.md` state refreshed in lockstep (including the stale "08 only" style-guide-reconciliation line at STATUS.md:226). Full 13-gate deterministic stack runs once. Manifest rebuilds atomically with `--retraction-check`. Pre-closure evidence chain written (matrix row SHA256 audit + lint + smoke test). Codex final AGREE/COMPLETE on the bundled patch.

**Affected Components:**
- `_corpus_planning/05_source_matrix.md`: 11 new rows (Economics 5 PDFs, Behavioral 2 PDFs, Risk Mgmt 1 PDF, CFA L2/L3 2 PDFs, `notes/CFA_note_2.pdf` raw scan row marked `quotable: no`).
- `.claude/knowledge/06_fixed_income_and_credit/_source_role_map.md` + `.claude/knowledge/07_derivatives_and_volatility/_source_role_map.md` + `.claude/knowledge/08_convertible_bonds/_source_role_map.md`: NEW role-map files (reverse-engineered from already-closed cards' frontmatter), recording each card's primary-anchor span + un-cited-source-section deferrals.
- `.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md`: extend existing role map with explicit Cochrane Pt.II→future-01 QM, Cochrane Pt.III-IV→future-06 FI, Pedersen Pt.III-IV→future-09-extension deferral notes.
- `scripts/kb/lint_cards.py`: optional new gate (e.g., `--check-matrix-completeness`) to enforce subcorpus authorization against matrix rows. Optional — can defer to a follow-on plan.
- `STATUS.md`, `CLAUDE.md`, `README.md`: synchronized state promotion from "eight verticals, 11 unregistered PDFs, role-map gap in 06/07/08" to "eight verticals, 22 matrix rows registered, role-maps complete across all 8 closed verticals".

### Objective Evidence

- Existing gate infrastructure (13-gate deterministic stack) documented at `.humanize/rlcr/2026-05-07_20-37-05/round-1-summary.md` lines 134–150: 7 linter modes (`--check-{deps,primitives,style-guide,skills,outline-topological,document,strict}`), 1 manifest-build (`--retraction-check`), 2 matrix/rule validators, 1 pytest suite. All gates are subcorpus-agnostic and reusable; v8 ethics loop executed all 13 gates twice.
- Single-plan multi-round RLCR precedent: `plans/cfa-quick-read-kb-plan-v8.md` folds the verification contract AND the AC closure contract into a tight two-round loop (Round 0 verifies AC-81R; Round 1 closes AC-82/AC-83). This mirrors the "tight Round-0 prototype" the user named as their target pattern.
- Atomic manifest-build machinery: `scripts/kb/build_manifest.py` lines 1–40 document the atomic SQLite + JSON + retraction-JSON pattern; the build never leaves a partial manifest at the canonical path. The retraction-check exits 1 on SHA mismatch, missing quotable source, or audit-rating downgrade — exactly the property needed to detect silent PDF corruption during matrix cleanup.
- Matrix row structure & validation: `_corpus_planning/05_source_matrix.md` lines 154–175 show the current 19-row matrix; `scripts/kb/check_source_matrix.py` (137 LOC, 5 unit tests) checks existence + SHA256 deterministically.
- Per-subcorpus auxiliary-file pattern: `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` and `.../_dependency_order.md` establish the precedent for per-subcorpus metadata files. The new `TRANS-001` diagnostic in `lint_cards.py` already enforces backing-card coverage against these files in strict-mode.
- Closure-integrity boundary-note precedent: `.claude/knowledge/09_portfolio_management_and_asset_pricing/_dependency_order.md` lines 162–200 document the "Cross-subcorpus boundary touchpoints" pattern — deferral of equity-factor work to future-05, CDS/CVA/XVA to existing-06, etc. This structure, once lifted into role-map files, becomes the v9 boundary-deferral home.
- Stale state documentation: `STATUS.md` line 226 mentions "Style-guide reconciliation" as pending; per Codex's verification, the common guide is already live and all 8 closed verticals extend it — the state line is stale.

### Known Risks

- **Matrix row SHA256 churn:** PDFs on disk may have drifted since the unregistered state (silent corruption, user replacement). The retraction-check gate catches mismatches but a cascade of new manual audit tasks could be triggered. *Mitigation:* re-run `tools/audit_pdf_quality.py` on all 11 PDFs before matrix row creation; record audit verdicts in the Round-0 evidence chain.
- **Boundary-note schema instability:** The per-subcorpus deferral pattern may not map cleanly to a single role-map schema if subcorpora have asymmetric closure structures (09 is complete with extension cards; 07 may have asymmetric uncited sections). *Mitigation:* draft the role-map structure as a linter-optional artifact in Round 0 (no REQUIRED_CHANGES blocker) so Round 1 can iterate if the schema does not fit all subcorpora.
- **Codex scope creep:** A single-loop patch bundling matrix + closure integrity could invite Codex to expand findings beyond the explicitly scoped surface (e.g., recommending new cards or re-auditing existing card citation density). *Mitigation:* sharpen the Round-0 contract to explicitly list the 11 matrix rows + the named role-map deferrals (Cochrane Pt.II-IV / Pedersen Pt.III-IV / Hull §30-37), declare all findings outside these items out-of-scope, and reference DEC-style scope discipline from the v8 plan.
- **13-gate orchestration brittleness:** Running all 13 gates once assumes they pass in sequence with no post-gate drift. If pytest fails after manifest build, the entire preflight fails and Round 0 repeats. *Mitigation:* use a pre-round "smoke check" (lint + manifest build only, no pytest) to validate the matrix rows before committing Round 0 to Codex review.

## Alternative Directions Considered

### Alt-1: Matrix-First Two-Stage Split

- Gist: Divide v9 into two sequential RLCR loops with independent retraction-check passes. Loop A registers the 11 matrix rows + repairs STATUS.md; Loop B authors closure-integrity boundary notes built atop Loop A's matrix. Hard prerequisite: matrix rows must exist before any deferral note can reference newly-registered L2/L3/McNeil pages. Each loop gets its own retraction-check, smaller surface area, and isolated Codex review.
- Objective Evidence:
  - `plans/cfa-quick-read-kb-plan-v2.md` documents the precedent "Cross-vertical infrastructure should land BEFORE any new card authoring" (AC-14..AC-19 closed before v3's AC-34+ card work).
  - `_corpus_planning/05_source_matrix.md` validation script `scripts/kb/check_source_matrix.py` (137 LOC) is the durable artifact Loop A produces.
  - `scripts/kb/lint_cards.py` CITE-012 enforces subcorpus authorization against matrix rows — the gate that makes Loop B's deferral-note citations valid only after Loop A lands.
- Why not primary: The user's brief framed v9 as "a single preflight bundle plan"; splitting into two RLCR loop directories under `.humanize/rlcr/` doubles plan-level coordination overhead without commensurate scope reduction. Matrix cleanup (11 rows) and boundary notes (~5 deferrals) are both small enough that one shared gate-stack invocation amortizes the audit cost; two loops pay the gate-invocation cost twice.

### Alt-2: Diagnostic-Driven Lint Extension

- Gist: Implement a `BOUNDARY-NNN` diagnostic family in `scripts/kb/lint_cards.py` that detects primary-anchor chapter ranges declared in `_source_role_map.md` whose chapter/section spans are not cited by any card in that subcorpus. The v9 deliverable becomes (a) the new diagnostic + 4–6 fixtures + (b) applying the diagnostic's emitted output as the boundary-deferral text. Future verticals self-audit pre-closure.
- Objective Evidence:
  - `scripts/kb/lint_cards.py` already implements `_check_chapter_overview_coverage()` at lines 2498–2680 — direct precedent for primary-anchor boundary detection at the document level; BOUNDARY-NNN generalizes it to the subcorpus level.
  - 41+ existing diagnostic codes spanning 12 categories (FM/CITE/EPUB/NUM/SEC/DENS/SKILL/DEP/PRIM/STYLE/OUTLINE/TRANS) prove the dataclass + diagnostic-emission pattern is established.
  - `scripts/kb/tests/test_trans_002_explicit_map.py` (625 LOC, 8 fixtures) demonstrates the test-first fixture pattern for new diagnostics.
- Why not primary: The diagnostic-first framing is the right INSTITUTIONAL fix but heavier than v9's small-surface charter. The audit findings are already concrete (Cochrane Pt.II-IV, Pedersen Pt.III-IV, Hull §30-37) and don't require automated detection to be repaired. Strong candidate for a v10-or-later follow-on that institutionalizes the audit before opening Risk Management.

### Alt-3: Frontmatter Schema Extension

- Gist: Introduce a new optional `Out of scope chapters:` (or `Anchor coverage:`) frontmatter field to per-card schema, letting boundary deferrals become first-class structured data the manifest can index. v9 deliverable becomes (a) schema field + new SCOPE-001 diagnostic + manifest column + (b) populating the field for affected 09/07 cards.
- Objective Evidence:
  - Existing `out_of_scope` text field is already parsed and persisted in both SQLite (`build_manifest.py:817–843`) and JSON manifests; 351 boundary-deferral references already use this unstructured prose form across the knowledge base.
  - FM006 per-subcorpus stance-vocabulary enforcement pattern (`lint_cards.py:595–779`) is the reusable structural-validation template; v8 added a per-17 FM006 branch as the most recent precedent.
  - Optional structured-field precedent: `Node type:` (lines 486–495) is optional, registry-validated, with FM007 diagnostic; `edges:` is optional structured-list, parsed and JSON-persisted.
- Why not primary: Schema churn is heavyweight for a preflight loop — adding a field requires touching `lint_cards.py`, `build_manifest.py`, the SQLite cards table, the JSON manifest, per-subcorpus FM006 branches, and a migration path. User's brief explicitly framed v9 as a small one-loop patch; schema extension expands scope into v3/v8-sized territory and re-opens stance-vocabulary debates.

### Alt-4: Role-Map Concentration

- Gist: Land ALL closure-integrity deferral text inside per-subcorpus `_source_role_map.md` files; create new role maps for 06 / 07 / 08 (which currently lack them); leave card frontmatter and per-topic style guides untouched; matrix rows are explicitly OUT of scope. Card files stay untouched — zero card-surface diff.
- Objective Evidence:
  - The narrowing-layer role-map pattern is documented in `_corpus_planning/05_source_matrix.md:206–216` ("matrix-level role records the maximum slot a source may fill, but the effective role for a given 09 card is constrained by the source-role map…").
  - Five complete verticals (01, 03, 05, 09, 17) carry `_source_role_map.md`; three closed verticals (06, 07, 08) do NOT — structural gap.
  - `.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` lines 161–173 already document boundary-deferral text as the rightful locus; `.claude/knowledge/06_fixed_income_and_credit/_dependency_order.md` lines 130–137 record deferral prose informally that should migrate to a role map.
- Why not primary: The role-map locus is correct (and SHOULD be folded into the primary's mechanism — see Synthesis Notes) but Direction 5 as proposed explicitly scopes OUT matrix-cleanup ("Matrix rows unchanged"), which is the other half of the user's v9 brief. The locus insight is the most important finding from the swarm and governs HOW the primary should structure its boundary-note auxiliary files.

### Alt-5: Audit-Document Deliverable

- Gist: Add a standalone closure-integrity-audit-methodology document at `_corpus_planning/07_closure_integrity_audit.md` recording (a) the audit method used to surface the 09/07 gaps, (b) repeatable checklists future verticals run before claiming closure, and (c) a per-vertical "uncovered chapter inventory". Actual repairs are derived from the audit document; future v10..v18 plans run the same checklist as a preflight AC.
- Objective Evidence:
  - `_corpus_planning/06_rule_registry.md` is the live precedent for "machine-checkable source of truth" companion documents.
  - `_corpus_planning/04_pdf_quality_audit.md` is the live precedent for tool-methodology companion documents (how to run, what ratings mean, when to re-run).
  - `_chapter_overviews.md` files in 08 / 01 / 03 / 17 already document chapter→card mappings with `CHAPTER_OVERVIEW_MAP_V1` JSON; the audit doc formalizes the inference logic at the cross-vertical level.
- Why not primary: The standalone audit document is a strong forward-looking deliverable but duplicates documentation that already exists piecewise in role maps + dependency-order docs + STATUS.md. The user's v9 brief explicitly scopes work to one preflight loop; a 300–400 line audit doc adds maintenance liability without immediate operational benefit. Stronger candidate as a v11+ infrastructure plan after multiple verticals have used (and stress-tested) the role-map pattern.

## Synthesis Notes

The primary direction (Atomic Single-Loop Monolith) bundles matrix-row cleanup and closure-integrity boundary notes into a single v9 plan with a two-round RLCR structure (Round 0 content + Round 1 closure), but its initial sketch was silent on the LOCUS of the boundary-note text. Alt-4 (Role-Map Concentration) provides the crucial missing answer and surfaces a structural finding the user's audit did not: subcorpora 06, 07, and 08 do NOT currently have `_source_role_map.md` files (verified by directory listing), while 01 / 03 / 05 / 09 / 17 do. This means the v9 plan should (a) extend the existing 09 role map with explicit Cochrane Pt.II-IV / Pedersen Pt.III-IV deferral text, (b) CREATE new role maps for 06 / 07 / 08 (reverse-engineered from the already-closed cards' frontmatter), and (c) treat `_source_role_map.md` as the canonical home for all boundary-deferral prose — not a new auxiliary file. The primary's placeholder `_citation_boundary_notes.md` filename should be retired in favor of `_source_role_map.md`. Alt-2 (BOUNDARY-NNN diagnostic) is the natural v10-or-later follow-on once the v9 manual repairs prove the pattern — the institutionalized lint check then locks in the discipline before subcorpus 11 Risk Management opens. Alt-1 (two-stage split) is over-structured for v9's surface; Alt-3 (schema extension) is too heavyweight; Alt-5 (standalone audit doc) duplicates role-map work. If the user prefers tighter scope, Alt-4-only (closure-integrity in role maps without matrix-cleanup) is a viable narrower v9 with the matrix-cleanup deferred to v10; if the user prefers broader scope, Alt-2 can be folded into v9 as a Round-1 deliverable that institutionalizes the check before Risk Management authoring begins.

--- Original Design Draft End ---
