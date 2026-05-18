# CFA Quick-Read Series Plan v5 — Subcorpus 03 (Financial Reporting & Analysis)

## Goal Description

Author Subcorpus 03 (Financial Reporting & Analysis) as the sixth Codex-verified-complete vertical of the CFA Quick-Read Series, mirroring the proven 06 / 07 / 08 / 09 / 05 single-vertical pipeline that v4 closed at Round 33. Deliver 19-24 cards under `.claude/knowledge/03_financial_reporting_analysis/`, a specialty SKILL, INDEX promotion to "Six Codex-verified-complete verticals", an FRA volume outline + draft, and a Codex AGREE/COMPLETE final cross-vertical review. The vertical anchors on `03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf` (769 pages, audit-GOOD at 2406.0 chars/page; SHA256 `70f51ee693949a6810f3f42960ae162505723040267bbf4ab1f7d7720d673522`) as the primary depth anchor for analytical/quality/extension cards, with `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.2 Readings 15-19 + Vol.3 Readings 20-26 as the supporting anchor for L1-core cards.

The vertical's central pedagogical objective is to fully resolve the post-hoc deferral debt that 05 Equity left for FRA (4 explicit `future-03` references in `eq-fcfe-fcff-decomposition.md`, `eq-share-count-and-per-share-effects.md`, `eq-sum-of-parts-valuation.md`, `eq-industry-and-sector-factor-models.md`) and to advance the CFA L1 study corpus on its largest exam-weight vertical (13-17%). Cross-subcorpus boundary discipline (extending v4 DEC-12) places M&A consolidation depth and dividend-policy mechanics against future-04 (Corporate Finance), behavioral earnings-management forensics against future-10 (Behavioral Finance), audit and internal-controls automation against future-14 (Microstructure & Trading), GIPS performance attribution against future-15 (Performance & Attribution), regulatory accounting depth (bank/insurance) against future-13 (Wealth & Institutional). 03 retains accrual accounting foundations, statement articulation, ratio decomposition, earnings-quality assessment, accounting-information informativeness for security selection, and the standards-vs-analysis bridge that connects to 05 Equity's valuation pipeline.

A new piece of cross-vertical infrastructure lands inside this plan: per-Codex-Round-32-review-fix learnings (BL-20260505-restore-not-substitute-on-plan-drift Layers 1-9 plus the Round-30/31/32/33 elaborations) are applied PROACTIVELY at composition time, not retroactively as Codex-flagged remediation rounds. AC-71 mandates the per-paragraph terminal-source-marker / active-claim alignment audit (Layer 9) as a draft-authoring gate, not a draft-revision rescue.

Critical rules from CLAUDE.md and v0/v1/v2/v3/v4 carry forward unchanged: no worked numerical examples (NUM-001 / NUM-002 enforced; the 03 style guide adds explicit prohibition of cash-flow-statement plug-ins like "Net Income $50M + D&A $10M − ΔNWC $5M = CFO $55M", inventory plug-ins like "FIFO COGS $100 vs LIFO COGS $120", ratio computation like "ROE = $5M / $50M = 10%", and tax-rate plug-ins like "$100K pre-tax × (1 − 25%) = $75K"); EPUB blacklist (DEC-2, EPUB-001/002/003); PDF + page citations on every paragraph; ASCII diagrams only; topic-first directory layout; symbolic formulas like `CFO = NI + D&A − ΔNWC` are allowed but assigning numbers and computing the result is forbidden.

## Acceptance Criteria

Seventeen acceptance criteria pick up where v4 closed at AC-66. Each criterion includes positive and negative deterministic tests authored at the same depth as v4's AC-50..AC-66.

- **AC-67**: Source-matrix authorization for subcorpus 03.
  - Positive Tests:
    - Penman row added (`format: PDF`, `audit_rating: GOOD`, `citation_method: pp.<N-M>`, `quotable: yes`, `primary_or_supporting: primary`, `cfa_relevance_hint: core,extension`, `source_sha256: 70f51ee6…d673522`, `subcorpora` cell containing `03`).
    - CFA combined-PDF row's `subcorpora` cell extended from `05,06,07,08,09` to `03,05,06,07,08,09` (single combined-PDF row covers Vol.2 + Vol.3 FRA spans; do NOT invent a separate Vol.3 row).
    - `python3 scripts/kb/check_source_matrix.py` exits 0.
    - `ALLOWED_SOURCE_STANCE` in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` includes `primary-penman`. The legacy `primary-cfa` stance (used by 06/07/09 CFA-core cards) is preserved unchanged; whether 03 cards may declare `primary-cfa` is governed by the source-stance policy resolved in DEC-2 below.
    - 4 new pytest fixtures: matrix CITE-012 probe; `primary-penman` positive linter; `primary-penman` positive manifest; unknown-stance negative pair (FM005 still fires).
  - Negative Tests:
    - A 03 card citing a non-Penman PDF as Primary with `primary-penman` triggers FM006.
    - A 03 card whose Primary path is in the matrix but `subcorpora` cell omits `03` triggers manifest CITE-012.
    - A corrupted Penman SHA triggers `--retraction-check` exit 1 with `trigger: sha-mismatch`.

- **AC-68**: Source-role map at `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` declaring the per-card source-stance policy.
  - Positive Tests:
    - Map enumerates every planned `fra-*` card with `CFA Relevance` ∈ {core, extension} and the source-stance value resolved by DEC-2 (default `primary-penman` for all 03 cards; hybrid `primary-cfa` for standards-only cards if DEC-2 selects the hybrid path).
    - CFA reading-table covers the actual on-disk Vol.2 + Vol.3 FRA spans extracted via `pdftotext -layout`. Per the v4 Round-5 reading-table-extraction precedent, the role-map MUST contain a compact reference table of the form below (page spans filled in via `pdftotext -layout` extraction during AC-68 authoring, NOT pre-asserted in this plan):

      | CFA L1 Reading | Vol | Topic | Page span (extracted) |
      |---|---|---|---|
      | R15 | 2 | Introduction to FRA | Vol.2/pp.<P-Q> |
      | R16 | 2 | Financial Reporting Standards (IFRS/GAAP) | Vol.2/pp.<P-Q> |
      | R17 | 2 | Understanding Income Statements | Vol.2/pp.<P-Q> |
      | R18 | 2 | Understanding Balance Sheets | Vol.2/pp.<P-Q> |
      | R19 | 2 | Understanding Cash Flow Statements | Vol.2/pp.<P-Q> |
      | R20 | 3 | Financial Analysis Techniques | Vol.3/pp.<P-Q> |
      | R21 | 3 | Inventories | Vol.3/pp.<P-Q> |
      | R22 | 3 | Long-Lived Assets | Vol.3/pp.<P-Q> |
      | R23 | 3 | Income Taxes | Vol.3/pp.<P-Q> |
      | R24 | 3 | Non-Current Liabilities | Vol.3/pp.<P-Q> |
      | R25 | 3 | (continuation) | Vol.3/pp.<P-Q> |
      | R26 | 3 | Financial Reporting Quality / Applications | Vol.3/pp.<P-Q> |

      The Vol/Reading split between Vol.2 and Vol.3 is verified during AC-68 authoring against the on-disk combined-PDF; if the actual Vol/Reading boundary differs from the table above, AC-68 corrects the table.
    - Penman chapter spans extracted via `pdftotext -layout` and cited per `Penman (2013) Ch.N pp.<N-M>` form (Penman 5ed publication year is 2013 per CFA exam rotation; verify on first PDF read of the title page).
    - Per-03-subcorpus FM006 branch in both validators: REJECTS any 03 card whose `Source Stance` is not in the policy set resolved by DEC-2; RESERVES `primary-cochrane` / `primary-pedersen` / `primary-damodaran` / legacy stances.
    - 3 new negative pytest fixtures: 03 card with `primary-cochrane` rejected; 03 card with `primary-damodaran` (reserved for 05) rejected; 03 card with `practitioner` (legacy) rejected.
  - Negative Tests:
    - 03 standards card declaring a stance NOT in the DEC-2 policy set triggers FM006 with exit 1.
    - 03 card citing CFA combined PDF as Primary with `primary-penman` triggers FM006 (Penman is the Primary anchor; CFA is supporting).

- **AC-69**: Dependency-graph skeleton at `.claude/knowledge/03_financial_reporting_analysis/_dependency_order.md` with 19-24 planned slots and explicit boundary notes against existing-05, existing-09, future-04, future-10, future-11, future-12, future-13, future-14, future-15, future-16.
  - Positive Tests:
    - 19-24 `- card: <name>.md (planned)` entries; every prerequisite resolves to `none` or another card in the same file (DEP-003 closure).
    - First-batch graph-form; remaining batches prose-table form per v4 precedent.
    - Boundary-notes section enumerates: 05 (cited for valuation pipeline; 03 stays at accounting-information depth, not valuation re-derivation); 09 (cited for portfolio-context use-cases of accounting metrics); 04 (M&A consolidation depth, dividend-policy mechanics, capital-structure choice — 03 covers ONLY the accounting/measurement view, not the policy view); 10 (behavioral earnings-management forensics, anchoring biases on accounting numbers); 11 (regulatory capital ratio depth); 12 (alternative-investment fund accounting); 13 (bank/insurance regulatory accounting depth); 14 (audit / internal-controls automation, real-time accounting tooling); 15 (GIPS performance attribution); 16 (ESG accounting / sustainability reporting standards).
    - `python3 scripts/kb/lint_cards.py --check-deps` exits 0; planted cycle fires DEP-001/002; missing-prereq fires DEP-005.
  - Negative Tests:
    - A planted cycle in the planned graph fires DEP-001.
    - A `(planned)` card whose declared prerequisite is not in the graph fires DEP-002.

- **AC-70**: Diagram primitives at `.claude/knowledge/03_financial_reporting_analysis/_diagram_primitives.md` with 5-7 unique-named ≤80-column ASCII primitives.
  - Positive Tests:
    - Required canonical primitives: `t-account`, `accrual-to-cash-bridge`, `statement-articulation-map`, `ratio-decomposition-tree`, `reporting-quality-ladder`.
    - Names unique across 06/07/08/09/05/03 registries; each ≤80 columns wide.
    - `--check-primitives` exits 0; no specific numeric ranges; duplicate or 90-col primitive rejected.
  - Negative Tests:
    - A primitive with name colliding with `valuation-waterfall` (05) or `dcf-bridge` (05) is rejected.
    - A primitive exceeding 80 columns fires PRIM-002.

- **AC-71**: Style guide at `.claude/knowledge/03_financial_reporting_analysis/_style_guide.md` declaring `Extends: ../_style_guide_common.md` and 5+ named rules.
  - Positive Tests:
    - Required rules: SYMBOLIC-FORMULAS-ONLY, PROHIBITED-PATTERNS, SOURCE-ROLE-POLICY (per DEC-2), BOUNDARY-DISCIPLINE (10-vertical routing per AC-69), STANDARDS-VS-ANALYSIS (per DEC-3 — clarifies that Batch 4 is the accounting-information-bridge to security selection, not a re-authorship of 05 Equity's valuation cards).
    - PROHIBITED-PATTERNS forbids: cash-flow-statement plug-ins, inventory FIFO/LIFO plug-ins, ratio computations, tax-rate plug-ins, and any worked example with concrete dollar/share/percentage numbers.
    - SOURCE-ROLE-POLICY mandates the source-stance value resolved by DEC-2 for every 03 card.
    - LAYER-9-AUDIT rule mandates per-paragraph terminal-source-marker / active-claim alignment check at draft-authoring time, not draft-revision time (per BL-20260505 Round-26/27/30/31 generalizations).
    - `--check-style-guide` exits 0; missing `Extends:` fires STYLE-002; rule without rationale fires STYLE-003.
  - Negative Tests:
    - A 03 card declaring `Source Stance: primary-cochrane` is rejected by the style guide's SOURCE-ROLE-POLICY check (linter STYLE + manifest FM006).
    - A 03 card containing the literal string `Net Income $50M` is rejected by NUM-001 / NUM-002 plus the style guide's PROHIBITED-PATTERNS (defense-in-depth).

- **AC-72**: First batch of 6-7 dependency-clean `fra-*` foundation cards under `.claude/knowledge/03_financial_reporting_analysis/`.
  - Positive Tests:
    - Cards anchor on Penman's foundation chapters (likely Ch.1-5: financial statements, accrual accounting, statement articulation, double-entry mechanics) plus CFA Vol.2 Reading 15 (Introduction to FRA) + Reading 16 (Financial Reporting Standards).
    - `deliverable-ready: true`, `CFA Relevance: core`, `Source Stance` per DEC-2, Primary path matches Penman PDF.
    - Sections: `## Intuition`, `## Definition`, `## Mathematical Reasoning`, `## See Also`, `## Escalate to Raw When`. Every non-heading paragraph ends with `**Source:**` (DENS-001) or transitive backing-card link.
    - Symbolic formulas only; ASCII diagrams ≤80 cols; no plan-routing labels (`rg '\bAC-[0-9]+|\bBatch [0-9]+|task[0-9]+|Milestone|Phase'` returns 0 matches).
    - First-batch dependency-clean: every prerequisite resolves to `none` or another first-batch member.
    - Lint default + `--strict` + `--check-deps` + `--check-primitives` + `--check-style-guide` + `--check-skills` exit 0.
  - Negative Tests:
    - A card with worked-arithmetic example fires NUM-001 with exit 1.
    - A card with broken backing-card link fires DENS-002.

- **AC-73**: First-batch Codex calibration with verdict AGREE_WITH_CHANGES_APPLIED (or AGREE/COMPLETE).
  - Positive Tests:
    - Calibration artifact at `.humanize/rlcr/<v5-loop-id>/round-N-codex-calibration.md`.
    - REQUIRED_CHANGES (if any) applied directly by Codex; full deterministic gate stack post-calibration exits 0.
    - Round-N-summary documents the Codex verdict + per-card change count.
  - Negative Tests:
    - Verdict DISAGREE without an applied REQUIRED_CHANGES round triggers a remediation round before AC-74 starts.

- **AC-74**: Standards / mechanics batch (5-6 CFA-core cards anchored on CFA Vol.2 R16 (Financial Reporting Standards / IFRS-vs-GAAP framework) + CFA Vol.3 Readings 21-25 (inventories, long-lived assets, income taxes, liabilities) + Penman analysis chapters).
  - Positive Tests:
    - Cards cover: IFRS vs US GAAP framework comparison; inventory cost methods (FIFO, LIFO, average-cost) at intuition + symbolic depth; long-lived asset capitalization vs expensing + depreciation/amortization mechanics; income-tax accounting (deferred-tax assets/liabilities, effective vs statutory rate, valuation allowance); non-current liabilities (lease accounting, bond accounting, contingent liabilities).
    - Each card declares `CFA Relevance: core` and the DEC-2-resolved source-stance.
    - Standards-vs-analysis discipline observed: cards explain accounting MEASUREMENT and DISCLOSURE, not capital-structure POLICY (which is future-04).
    - Lint stack exits 0 across the second batch; cumulative card count 12-13.
  - Negative Tests:
    - A card on "optimal capital structure" or "WACC choice" fires the future-04 boundary check (style guide BOUNDARY-DISCIPLINE).

- **AC-75**: Analysis / quality batch (4-5 CFA-core cards anchored on Penman's analysis chapters Ch.8-13 + CFA Vol.3 Readings 22+26).
  - Positive Tests:
    - Cards cover: ratio decomposition (DuPont 3-step + 5-step extended); earnings-quality framework (sustainable vs transitory earnings, accrual accounting and earnings management signals); reporting-quality assessment (per Penman's Ch.13 framework: high quality, low quality, fraud); financial-statement-aggregation effects (one-time items, restatements, off-balance-sheet) at L1 depth.
    - Each card declares `CFA Relevance: core` and the DEC-2-resolved stance.
    - Analytical-not-policy discipline: cards explain DIAGNOSTIC analysis (what does the ratio say?), not DECISION-making (whether to invest). Decision wraps to 05 Equity's valuation pipeline.
    - Cumulative card count 16-18.
  - Negative Tests:
    - A card duplicating 05's `eq-multiples-dispersion.md` content fires the existing-05 boundary check.
    - A card duplicating 09's `pm-tracking-error-and-active-risk.md` content fires the existing-09 boundary check.

- **AC-76**: Penman extension batch (4-6 extension cards anchored on Penman Ch.14-19 — earnings-based valuation, accounting-information for security selection).
  - Positive Tests:
    - Cards declare `CFA Relevance: extension` and `Source Stance: primary-penman`.
    - Topics per DEC-3 resolution: accounting-information informativeness for security selection; the accrual-anomaly bridge to factor-scoring (cited from 05's `eq-value-and-momentum-factor-scoring.md`); residual-earnings valuation as the accounting-anchored complement to DCF (citing 05's `eq-dcf-mechanics.md` as upstream); reporting-quality and analyst-forecast revisions as inputs to valuation.
    - Cards cite 05 Equity cards as Repo touchpoints; do NOT re-derive valuation mechanics.
    - Cumulative card count 19-24 (reflecting batch totals 6-7 + 5-6 + 4-5 + 4-6 = 19-24).
  - Negative Tests:
    - A card re-deriving `eq-pe-and-relative-valuation.md` content fires the existing-05 boundary check.
    - A card on real-options or distressed-equity valuation fires the future-04 / future-12 boundary check.

- **AC-77**: Full deterministic-gate stack closure on the 19-24-card 03 surface and aggregate manifest (~133-138 cards total).
  - Positive Tests:
    - 13 deterministic gates exit 0: `lint_cards.py` default + `--strict` + `--check-deps` + `--check-primitives` + `--check-style-guide` + `--check-skills` + `--check-outline-topological` (PM and equity outlines preserved as regression); `build_manifest.py --quiet --retraction-check`; `check_source_matrix.py`; `check_rule_registry.py`; `pytest scripts/kb/tests/ tools/tests/ -q`; bespoke runners (`test_lint_cards.py`, `test_build_manifest.py`, `test_check_deps_primitives.py`).
    - Aggregate-manifest non-index card count = `114 + N` where N = AC-72/74/75/76 card sum; N ∈ [19, 24].
    - DENS-001 negative-fixture reproduction: synthesize an unmarked-paragraph card, lint with `--strict`, observe exit 1; remove fixture; on-disk surface unchanged.
    - 6 carry-forward audits clean: plan-routing-label leak, stale-reference, word-form numeric threshold, future-N boundary correctness, low-vol Ch.6 source-fidelity, Layer-9 paragraph/source alignment on the FRA card surface.
  - Negative Tests:
    - A planted DENS-001 violation in any 03 card fires `--strict` exit 1.

- **AC-78**: Specialty SKILL `.claude/skills/understanding-financial-reporting-analysis/SKILL.md` listing all 19-24 03 cards.
  - Positive Tests:
    - 6-section structure (overview, Cards in dependency-batch order, Boundary discipline, Style and rule references, Source matrix, Cite consulted files); all 03 cards listed by relative path in 4 dependency-order batches.
    - Boundary-routing section covers 04 / 05 / 06 / 07 / 08 / 09 / 10 / 11 / 12 / 13 / 14 / 15 / 16; 03-specific triggers (FRA, financial reporting, accrual accounting, IFRS, GAAP, inventory methods, depreciation, deferred tax, ratio analysis, earnings quality, reporting quality, residual earnings, accounting information).
    - SKILL-001 false-positive trap avoided by referencing 05/09 cards via bare card names (e.g. `eq-fcfe-fcff-decomposition.md`, `pm-tracking-error-and-active-risk.md`) rather than full paths.
    - `lint_cards.py --check-skills` exits 0; full deterministic gate stack remains green.
    - No plan-routing labels: `rg '\bAC-[0-9]+|\bBatch [0-9]+|task[0-9]+|Milestone|Phase' .claude/skills/understanding-financial-reporting-analysis/SKILL.md` returns 0 matches.
  - Negative Tests:
    - A SKILL referencing a non-existent 03 card fires SKILL-002.
    - A SKILL containing a plan-routing label fires the broadened-scope audit.

- **AC-79**: Meta-router upgrade + INDEX 03 row promotion + Skills→subcorpus map row.
  - Positive Tests:
    - `.claude/skills/navigating-cfa-kb/SKILL.md` 03 row in the "17 topic subcorpora" table promoted from minimal description to full curriculum-core-plus-extension description (mirror 06/07/08/09/05 promoted rows); 03 trigger-keyword set expanded to ~30 terms.
    - "How to pick one" section's bullet for FRA rewritten with explicit precedence against 04 / 05 / 09 / 10 / 11 / 13 / 14 / 15 / 16.
    - `.claude/knowledge/INDEX.md` 03 row promoted from `empty / 0` to `complete / N` where N ∈ [19, 24]; total-authored bumped from `114` to `114 + N`.
    - INDEX `Skills → subcorpus map` table extended with 1 new row for `understanding-financial-reporting-analysis/` enumerating all 03 cards.
    - INDEX `## Status` block stays in pre-promotion phrasing until AC-83 closes (per v4 line 137 precedent).
  - Negative Tests:
    - A premature five→six-vertical Status block promotion before AC-83 fires the AC-79 audit.

- **AC-80**: Volume outline at `volumes/cfa-quick-read-fra-volume-outline.md` with 6-8 chapters covering all 19-24 cards.
  - Positive Tests:
    - Every leaf section maps to ≥1 backing card via `[Backing card](path)` link; every 03 card appears as the backing card for ≥1 leaf.
    - Topological order respects `_dependency_order.md` (foundations → standards → analysis → extension).
    - `python3 scripts/kb/lint_cards.py --check-outline volumes/cfa-quick-read-fra-volume-outline.md` exits 0.
    - `python3 scripts/kb/lint_cards.py --check-outline-topological volumes/cfa-quick-read-fra-volume-outline.md` exits 0.
    - Plan-routing-label audit on the new outline returns 0 matches (only the inherited `AC-17` outline-gate-mechanism reference is permitted, mirroring the 09 outline template precedent).
  - Negative Tests:
    - A misordered card-leaf placement (a card before its prerequisite) fires OUTLINE-003.
    - A card not appearing in any outline leaf fires OUTLINE-001.

- **AC-81**: Volume draft at `volumes/fra-volume-draft.md` at 80-110 KB / 6-8 chapters.
  - Positive Tests:
    - Draft size 80-110 KB (DEC-9 carryover from v3).
    - Every paragraph carries `**Source:**` evidence or `[Backing card](path#section)` with transitive resolution per DENS-001.
    - Symbolic formulas only; no NUM-001 / NUM-002.
    - The draft's section order matches the AC-80 outline order (consistency check).
    - Layer-9 audit: every paragraph's terminal source marker covers the paragraph's full active claim (per BL-20260505 Round-26/27 lessons).
    - `lint_cards.py --check-document volumes/fra-volume-draft.md --strict` exits 0.
    - `check_volume_citations.py volumes/fra-volume-draft.md` exits 0.
  - Negative Tests:
    - A paragraph with worked-example arithmetic fires NUM-001 (DOC-strict) with exit 1.
    - A backing-card link to a card outside `.claude/knowledge/03_financial_reporting_analysis/` (without explicit cross-vertical Repo-touchpoint declaration) fires the relevant diagnostic.

- **AC-82**: Final cross-vertical Codex review focused on 03 boundaries with 04 / 05 / 06 / 07 / 08 / 09 / 10 / 11 / 12 / 13 / 14 / 15 / 16; verdict AGREE/COMPLETE-equivalent.
  - Positive Tests:
    - Review artifact at `.humanize/rlcr/<v5-loop-id>/round-N-codex-final-review.md` records verdict AGREE/COMPLETE or AGREE_WITH_CHANGES_APPLIED with all REQUIRED_CHANGES applied directly by Codex.
    - The review explicitly checks: future-03 deferral closure (the 4 references in 05 are now resolved); boundary discipline against 04 (capital-structure / dividend / M&A policy depth excluded), 10 (behavioral earnings-management forensics excluded), 14 (audit / internal-controls automation excluded), 15 (GIPS attribution excluded), 13 (bank/insurance regulatory accounting excluded).
    - **Per-card future-03 verification** (per Codex Round-2 review): Codex inspects each of the 4 named 05 cards individually (`eq-fcfe-fcff-decomposition.md`, `eq-share-count-and-per-share-effects.md`, `eq-sum-of-parts-valuation.md`, `eq-industry-and-sector-factor-models.md`) and confirms that the FRA cards landing in v5 fully resolve the topic each future-03 reference defers. The review-artifact's Section A maps each future-03 reference to the resolving FRA card by basename.
    - All AC-67..AC-81 are recorded as closed at review time. AC-83 (manifest scaling smoke test) runs AFTER AC-82 closes.
  - Negative Tests:
    - Codex flags an unresolved future-03 reference in 05 → status reverts and a remediation round is queued.

- **AC-83**: Manifest scaling smoke test at `114 + N` cards (N ∈ [19, 24]); query set extended with `accrual`, `inventory`, `deferred tax`, `cash flow statement`, `financial reporting quality`, `Penman`, `IFRS`, `GAAP`, `ratio analysis`, `earnings quality`; median latencies <50 ms.
  - Positive Tests:
    - `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS` is set to the minimum-floor value 133 (= 114 existing + 19 lower-band-FRA-card-count) and includes the new query terms; the script accepts the actual aggregate manifest count, which is `114 + N` where N is the actual on-disk 03 card count post-Batch-4. The 133 floor blocks any manifest publication below the lower-band-FRA contract; the actual count drives the smoke-test pass message.
    - All queries return their expected subcorpus hits with the encoding "03 required" for the FRA-specific terms (`accrual`, `inventory`, `deferred tax`, `cash flow statement`, `financial reporting quality`, `Penman`, `ratio analysis`, `earnings quality`) and "03 required, 05 allowed" for the cross-vertical accounting-information bridge terms (`IFRS`, `GAAP` may also hit 05 via Damodaran cross-references, but 03 must be in hits).
    - Median latencies <50 ms per query; max <200 ms per DEC-14.
    - INDEX Status block promoted from "Five" to "Six Codex-verified-complete verticals" only after the smoke test passes.
  - Negative Tests:
    - A query like `Penman` returning zero hits indicates indexing failure and triggers exit 1.
    - A `cash flow statement` query that returns 05-only hits (no 03 hits) triggers exit 1 (indicates 03 batch did not index correctly).

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

The plan is fully realized when subcorpus 03 contains 19-24 deliverable-ready cards (15-19 CFA-core + 3-5 Penman-anchored extension cards) under `.claude/knowledge/03_financial_reporting_analysis/`, every card is dependency-clean and Codex-calibrated, the specialty SKILL `understanding-financial-reporting-analysis/SKILL.md` enumerates all 19-24 cards, the meta-router `navigating-cfa-kb/SKILL.md` and `.claude/knowledge/INDEX.md` are promoted to "Six Codex-verified-complete verticals", an FRA volume outline (6-8 chapters covering all 19-24 cards) and an FRA volume draft (~80-110 KB, paragraph-level citation evidence, symbolic formulas only) exist and pass both `--check-outline` and `--check-outline-topological`, the final cross-vertical Codex review returns AGREE/COMPLETE on boundaries against 04 / 05 / 06 / 07 / 08 / 09 / 10 / 11 / 12 / 13 / 14 / 15 / 16 with all 4 future-03 deferral references in 05 verified resolved, the manifest-scaling smoke test passes at 133-138 cards with median latencies <50 ms, and the full deterministic gate stack including the bespoke runners and pytest exits 0; no additional ACs accumulate beyond AC-67..AC-83.

### Lower Bound (Minimum Acceptable Scope)

The plan is minimally satisfied when subcorpus 03 contains 19 deliverable-ready cards anchored on Penman + CFA Vol.2/Vol.3 with at least 4 future-03 references in 05 resolved, the specialty SKILL exists and lists all 19 cards, the volume outline + draft exist and pass deterministic gates, and the final cross-vertical Codex review returns AGREE/COMPLETE-equivalent on 03 boundaries. Manifest scaling smoke test passes at the new floor (`MIN_CARDS = 114 + 19 = 133`).

### Allowed Choices

- Can use: Penman 5ed (audit-GOOD, on disk) as primary anchor; CFA L1 Vol.2 R15-R19 + Vol.3 R20-R26 as supporting anchor; the v4 plan template structure (M0..M4 milestones; 4-batch card topology); the existing diagram-primitive registry pattern; the Layer-9 paragraph/source-alignment audit pattern from BL-20260505.
- Cannot use: any non-on-disk source (no web sourcing in v5; defer to a sourcing-sprint plan if needed); the `primary-cochrane` / `primary-pedersen` / `primary-damodaran` source stances (reserved for 09 / 05); EPUB sources (DEC-2 EPUB-blacklist); worked numerical examples (Critical Rule 1; NUM-001 / NUM-002).

> **Note on Deterministic Designs**: The card-prefix decision is fixed: `fra-*` (NOT `fi-*` which already denotes 06 Fixed Income). The primary-anchor decision is fixed: Penman 5ed. The supporting-anchor decision is fixed: CFA Vol.2 R15-R19 + Vol.3 R20-R26. The smoke-test floor is fixed: `MIN_CARDS = 114 + N`. The Status-block promotion is fixed: gated on AC-83. The remaining choices (source-stance policy, batch-4 scope, card-count band, 04 sourcing inclusion, exam-cycle alignment) are surfaced as Pending User Decisions DEC-1..DEC-5 below.

## Feasibility Hints and Suggestions

### Conceptual Approach

Mirror the v4 Equity plan's pipeline structure, substituting Penman for Damodaran throughout:

```
M0: Source-matrix authorization + source-role map (AC-67 + AC-68)
    └─ Codex Round 0 / Round 1: validate FRA scope boundaries
       and Penman/CFA reading-map BEFORE card authoring starts
       (per Codex Round-32-review's "source-role-proof gate" lesson)

M1: Planning artifacts (AC-69 + AC-70 + AC-71)
    ├─ Dependency graph (19-24 planned slots, 10-vertical boundary notes)
    ├─ Diagram primitives (5-7 FRA-specific ASCII shapes)
    └─ Style guide (7+ rules; Layer-9 audit mandated as composition-time gate)

M2: Card authoring (AC-72..AC-76)
    ├─ Batch 1 (foundations, 6-7 cards) → AC-73 calibration
    ├─ Batch 2 (standards, 5-6 cards)
    ├─ Batch 3 (analysis/quality, 4-5 cards)
    └─ Batch 4 (extension, 3-5 cards) → DEC-3-resolved scope

M3: Deliverable surface promotion (AC-77..AC-81)
    ├─ Full deterministic gate stack closure (AC-77)
    ├─ Specialty SKILL (AC-78)
    ├─ Meta-router + INDEX promotion (AC-79; row only, status block deferred)
    ├─ Volume outline (AC-80)
    └─ Volume draft (AC-81; Layer-9 audit at composition time)

M4: Final review and scaling (AC-82 + AC-83)
    ├─ Final cross-vertical Codex review (AC-82)
    └─ Manifest scaling smoke test + Status block promotion (AC-83)
```

### Relevant References

- `plans/cfa-quick-read-kb-plan-v4.md` - primary structural template; substitute Penman for Damodaran, FRA for Equity.
- `.claude/knowledge/05_equity/_dependency_order.md` / `_source_role_map.md` / `_diagram_primitives.md` / `_style_guide.md` - exact templates to clone.
- `scripts/kb/lint_cards.py` ALLOWED_SOURCE_STANCE constant + DAMODARAN_PDF constant + FM006 per-05 branch - extension points for `primary-penman` enforcement.
- `scripts/kb/build_manifest.py` ALLOWED_SOURCE_STANCE + FM006 mirror - second extension site.
- `_corpus_planning/05_source_matrix.md` 05-row pattern - clone for Penman.
- `.humanize/bitlesson.md` BL-20260505-restore-not-substitute-on-plan-drift Layers 1-9 + Round-26/27/30/31/32/33 elaborations - proactive audit checklist for 03 authoring.
- `volumes/equity-volume-draft.md` - structural template for FRA volume draft (~84 KB / 6 chapters / 24 per-card subsections).
- `scripts/kb/smoke_manifest_scaling.py` - extend with FRA query block per AC-83 (`accrual`, `inventory`, `deferred tax`, etc.).

## Dependencies and Sequence

### Milestones

1. **M0 — Source authorization** (AC-67, AC-68): Penman row + CFA combined-PDF row extension; per-03 FM006 branch; source-role map with Penman chapter spans + CFA Vol.2/Vol.3 reading spans extracted via `pdftotext -layout`.
2. **M1 — Planning artifacts** (AC-69, AC-70, AC-71): dependency graph; diagram primitives; style guide (with Layer-9 audit mandate).
3. **M2 — Card authoring** (AC-72, AC-73, AC-74, AC-75, AC-76): four dependency-clean batches with Codex calibration after Batch 1.
4. **M3 — Deliverable promotion** (AC-77, AC-78, AC-79, AC-80, AC-81): gate-stack closure; specialty SKILL; meta-router + INDEX row promotion; volume outline; volume draft.
5. **M4 — Final review and scaling** (AC-82, AC-83): final cross-vertical Codex review; manifest scaling smoke test extended with FRA query block; INDEX Status-block promotion to "Six Codex-verified-complete verticals".

### Dependency relations

- AC-67 precedes AC-68 (matrix row exists before role-map references it).
- AC-68 precedes AC-69 (role-map proves card list before dependency graph).
- AC-69 precedes AC-72 (graph exists before cards).
- AC-72 precedes AC-73 (cards exist before calibration).
- AC-73 precedes AC-74 (calibrated foundations precede standards batch).
- AC-74 precedes AC-75 (standards precede analysis).
- AC-75 precedes AC-76 (analysis precedes extension).
- AC-76 precedes AC-77 (full surface exists before gate-stack closure).
- AC-77 precedes AC-78 (gates green before SKILL).
- AC-78 precedes AC-79 (SKILL exists before meta-router promotion).
- AC-80 depends on AC-79 (outline references promoted SKILL).
- AC-80 precedes AC-81 (outline before draft).
- AC-81 precedes AC-82 (draft exists at review time).
- AC-82 precedes AC-83 (review AGREE/COMPLETE before smoke test).
- AC-83 unlocks the Status-block promotion (per AC-79 deferral).

### Pending-User-Decision (DEC) gates

The five DECs gate specific ACs and must be resolved at the points identified below (not just "before AC-72"). v5 cannot proceed past each gate until the corresponding DEC is resolved:

- **DEC-1 (exam-cycle alignment)** gates **AC-68** (the source-role map cites the CFA combined PDF version; the choice between CFA 2022 and CFA 2026 alignment must be settled before the role-map page spans are extracted).
- **DEC-2 (source-stance policy)** gates **AC-68** (the role-map's per-card stance column is filled per DEC-2; either all-`primary-penman` or hybrid `primary-cfa`/`primary-penman`).
- **DEC-3 (Batch 4 scope)** gates **AC-71** (style guide's STANDARDS-VS-ANALYSIS rule encodes the bridge framing) and **AC-76** (Batch 4 cards are authored to the bridge scope).
- **DEC-4 (card-count band)** gates **AC-69** (dependency graph plants the card slot count: 19-24 per the Claude-recommended band, or 22-26 per the Codex-flagged broader band).
- **DEC-5 (04 sourcing in v5)** is non-blocking if `defer` is selected (the recommended position); it gates AC-69's boundary-notes section only if `include` is selected (then a sourcing AC is inserted before AC-72).

## Task Breakdown

| Task ID | Description | Target AC | Tag (`coding`/`analyze`) | Depends On |
|---------|-------------|-----------|---------------------------|------------|
| task67 | Add Penman row to source matrix; extend CFA combined-PDF row's `subcorpora` to include `03`; add `primary-penman` to ALLOWED_SOURCE_STANCE in lint_cards.py + build_manifest.py; add per-03 FM006 branch to both validators; add 4 pytest fixtures (positive linter, positive manifest, FM005 negative, CITE-012 negative). | AC-67 | coding | - |
| task68 | Author `_source_role_map.md` for 03; extract Penman TOC via `pdftotext -layout`; extract CFA Vol.2 R15-R19 + Vol.3 R20-R26 page spans; declare per-card source-stance policy resolved by DEC-2; add 3 negative pytest fixtures. | AC-68 | coding | task67 |
| task69 | Author `_dependency_order.md` for 03 with 19-24 planned slots; first batch in graph form; 10-vertical boundary-notes section; verify `--check-deps` exits 0. | AC-69 | coding | task68 |
| task70 | Author `_diagram_primitives.md` with 5-7 FRA-specific primitives; verify `--check-primitives` exits 0; verify uniqueness against 06/07/08/09/05 registries. | AC-70 | coding | task68 |
| task71 | Author `_style_guide.md` extending common; declare 7+ rules including LAYER-9-AUDIT mandate; verify `--check-style-guide` exits 0. | AC-71 | coding | task68 |
| task72 | Author Batch 1 (6-7 foundation cards); cards declare DEC-2-resolved stance; lint stack exits 0. | AC-72 | coding | task69, task70, task71 |
| task73 | Invoke Codex via `humanize:ask-codex` for first-batch calibration; apply REQUIRED_CHANGES if any; verify gate stack post-calibration. | AC-73 | analyze | task72 |
| task74 | Author Batch 2 (5-6 standards cards); IFRS/GAAP, inventory, depreciation, income-tax, liabilities; lint exits 0. | AC-74 | coding | task73 |
| task75 | Author Batch 3 (4-5 analysis/quality cards); ratio decomposition, earnings quality, reporting quality; lint exits 0. | AC-75 | coding | task74 |
| task76 | Author Batch 4 (3-5 extension cards) per DEC-3 scope; cards cite 05 cards as Repo touchpoints; do NOT re-derive valuation. | AC-76 | coding | task75 |
| task77 | Run full deterministic gate stack on the post-Batch-4 surface; resolve any failures; produce gate-stack closure artifact. | AC-77 | coding | task76 |
| task78 | Author `understanding-financial-reporting-analysis/SKILL.md`; enumerate all 19-24 cards in 4 batches; 10-vertical boundary routing; verify `--check-skills` exits 0; broadened-scope plan-routing-label audit returns 0 matches. | AC-78 | coding | task77 |
| task79 | Promote 03 row in `navigating-cfa-kb/SKILL.md`; extend "How to pick one" routing; promote INDEX 03 row from `empty / 0` to `complete / N`; bump total-authored count; add `understanding-financial-reporting-analysis/` to INDEX Skills→subcorpus map. Status block stays pre-promotion. | AC-79 | coding | task78 |
| task80 | Author `volumes/cfa-quick-read-fra-volume-outline.md`; 6-8 chapters; every leaf maps to backing card; topological order respects `_dependency_order.md`; verify both `--check-outline` and `--check-outline-topological` exit 0. | AC-80 | coding | task79 |
| task81 | Author `volumes/fra-volume-draft.md`; 80-110 KB; 6-8 chapters / per-card subsections in outline order; Layer-9 audit at composition time; verify `--check-document --strict` and `check_volume_citations.py` exit 0. | AC-81 | coding | task80 |
| task82 | Invoke Codex via `humanize:ask-codex` for AC-82 final cross-vertical review; verify future-03 deferral closure (4 refs in 05); 13-vertical boundary discipline check; capture review artifact. | AC-82 | analyze | task81 |
| task83 | Extend `scripts/kb/smoke_manifest_scaling.py`: `MIN_CARDS = 114 + N`; QUERY_SPEC extended with 10 FRA terms; query-kind taxonomy adds `fra_required`; output labels updated to AC-83; verify smoke exits 0. Promote INDEX Status block to "Six Codex-verified-complete verticals". | AC-83 | coding | task82 |

## Claude-Codex Deliberation

### Agreements

- Single-vertical FRA pipeline matches v4 Equity proven shape (M0..M4 milestones; 4-batch card topology with first-batch Codex calibration; SKILL → meta-router → INDEX row → outline → draft → final review → smoke test).
- Penman is audit-GOOD (2406.0 cpp, 769 pages, SHA256 70f51ee6…d673522) and on-disk; primary-anchor authorization is mechanical.
- The 4 future-03 references in 05 (in `eq-fcfe-fcff-decomposition.md`, `eq-share-count-and-per-share-effects.md`, `eq-sum-of-parts-valuation.md`, `eq-industry-and-sector-factor-models.md`) are the canonical post-hoc deferral debt that AC-82 must verify resolved.
- Card prefix is `fra-*` (not `fi-*`, which denotes 06 Fixed Income).
- Source-matrix update is a single combined-PDF row extension (not a separate Vol.3 row); v4's pattern of extending the existing CFA combined-PDF row's `subcorpora` cell is the correct pattern.
- `MIN_CARDS = 114 + N` (where N is the actual 03 card count) is the AC-83 floor; FRA-specific query block extends `smoke_manifest_scaling.py`'s QUERY_SPEC with at least 10 new terms.
- Layer-9 audit (per-paragraph terminal-source-marker / active-claim alignment) MUST run at composition time, not as a Codex-flagged remediation round (per BL-20260505 Round-26/27/30/31/32/33 generalizations).
- Source-role-proof gate (AC-68) precedes card authoring (AC-72); per Codex's Round-32 critique, "AC-67/AC-68 should force real TOC/page extraction before card topology freezes."

### Resolved Disagreements

- **CFA reading scope (Codex first-pass corrected the draft)**: Draft proposed CFA Vol.3 R20-R26 only as the supporting anchor. Codex first-pass surfaced that FRA spans Vol.2 R15-R19 (introduction, standards, income statement, balance sheet, cash flow statement) AND Vol.3 R20-R26 (analysis techniques, inventories, long-lived assets, taxes, liabilities, reporting quality, applications). **Resolution**: AC-68 reading-table covers R15-R26 across both volumes; the draft section's "R20-R26" wording is corrected at the plan level.
- **Premature M0-shared enum addition**: Draft's synthesis note proposed adding `primary-shleifer` and `primary-mcneil` to ALLOWED_SOURCE_STANCE in v5's M0 to amortize across v6/v7. Codex first-pass flagged this as risky ("globally accepted but semantically unenforced stances"). **Resolution**: v5 M0 adds ONLY `primary-penman`; deferred the multi-vertical enum lift to a future cross-vertical infrastructure plan that ALSO authors the source constants, role maps, and FM006 branches in lockstep.
- **Source-matrix row count**: Draft proposed "Penman row + CFA Vol.3 rows" (plural). Codex first-pass corrected: the combined-CFA-PDF is one row whose `subcorpora` cell is extended; AC-67 is precise on this (extend `05,06,07,08,09` to `03,05,06,07,08,09`).
- **04 Corporate Finance sourcing in v5**: Draft synthesis suggested incorporating one 04 sourcing decision parallel to AC-67. Codex first-pass flagged this as not guaranteed executable inside RLCR (network-restricted, no approval path). **Resolution**: 04 sourcing is recorded as a non-blocking side issue / next-plan priority in the goal-tracker, NOT as an AC in v5. v6 picks up the 04 sourcing as its M0 Round-0 task if/when an approved 04 anchor is on-disk.
- **Vertical-sequencing flag in AC-82**: Draft synthesis suggested AC-82 explicitly flag the post-FRA queue (10 → 04 → 11). **Resolution**: AC-82's review-prompt template includes a non-binding "next-vertical sequencing recommendation" item but does NOT block plan closure on it; the actual sequencing is decided in v6's gen-idea phase.

### Convergence Status

- **Final Status**: `converged` after two Codex review passes. Round 1 (Phase 3 first-pass) surfaced 6 CORE_RISKS + 5 QUESTIONS_FOR_USER + the candidate AC numbering (AC-67..AC-83); Claude incorporated all 5 substantive disagreements into the plan v1 (CFA reading scope correction; premature enum addition deferral; matrix row count fix; 04 sourcing deferred; vertical-sequencing flag added as non-binding). Round 2 (Phase 5 second-pass) returned AGREE on the v1 plan structure but flagged 4 REQUIRED_CHANGES (DEC gating granularity at the AC level; AC-74 source-span widening to include CFA Vol.2 R16 for IFRS/GAAP framework; card-count arithmetic 19-24 reachable by widening Batch 4 to 4-6; convergence-status wording deferred until corrections applied) plus 3 OPTIONAL_IMPROVEMENTS (AC-83 minimum-floor wording; AC-68 compact reading-table; AC-82 explicit per-card future-03 verification). All 4 REQUIRED_CHANGES and the 3 OPTIONAL_IMPROVEMENTS have been applied in this plan version. The 5 Pending User Decisions (DEC-1..DEC-5) are surfaced with explicit AC-level gates (per the Dependencies and Sequence section) so the user can resolve each at the appropriate point in the v5 timeline.

## Pending User Decisions

- **DEC-1**: CFA exam-cycle alignment.
  - Claude Position: anchor on the on-disk CFA 2022 L1 combined PDF; this is the only audited CFA source in the matrix and matches the v4 vertical anchoring.
  - Codex Position: N/A - open question; depends on user's exam-cycle target (CFA 2022 vs CFA 2026 syllabus).
  - Tradeoff Summary: anchoring on CFA 2022 means citation discipline matches the existing 06/07/09/05 cards verbatim; if the user's actual exam is 2026, the syllabus may have shifted and any 2026-specific topics would need fresh sourcing in a future plan. The Penman primary anchor is curriculum-cycle-stable (5ed is from 2013 and is a textbook reference, not a CFA-specific syllabus document).
  - Decision Status: `PENDING`

- **DEC-2**: Source-stance policy for 03 cards.
  - Claude Position: hybrid - `primary-penman` for analytical and extension cards (Batches 3-4); `primary-cfa` for CFA-curriculum-anchored standards/mechanics cards (Batches 1-2 standards-heavy cards). This mirrors v3 Subcorpus 09's pattern (CFA-primary for L1-core, Cochrane/Pedersen-primary for extensions) more than v4 Subcorpus 05's all-Damodaran pattern.
  - Codex Position: hybrid is the more defensible policy; standards-heavy CFA-core material on IFRS/GAAP/taxes/leases/consolidation is more naturally primary-cfa than primary-penman. Forcing all-primary-penman risks source-fidelity defects on standards content where Penman is illustrative rather than authoritative.
  - Tradeoff Summary: hybrid policy adds complexity to FM006 enforcement (per-card stance check rather than blanket primary-penman) but better matches the source-content reality. All-primary-penman policy is simpler but forces every standards card to claim Penman as primary even when the card's core content is CFA-defined. Recommend hybrid.
  - Decision Status: `PENDING`

- **DEC-3**: Batch 4 extension scope.
  - Claude Position: accounting-information-bridge to security selection ONLY; do NOT re-author 05 Equity's valuation cards. Topics: residual-earnings valuation as the accounting-anchored complement to DCF; accrual-anomaly bridge to factor scoring; reporting-quality and analyst-forecast revisions as inputs to valuation. Cards cite 05 cards as Repo touchpoints; do NOT re-derive `eq-pe-and-relative-valuation`, `eq-pb-and-multiples-taxonomy`, etc.
  - Codex Position: agree on the bridge framing; the alternative ("re-teach valuation") was explicitly flagged as overlap risk with 05.
  - Tradeoff Summary: bridge framing keeps 03 distinct from 05 and resolves 4 future-03 refs cleanly. Re-teach framing would inflate card count beyond the 19-24 band and create cross-vertical content conflict.
  - Decision Status: `PENDING` - recommend approval of the bridge framing.

- **DEC-4**: Card-count band.
  - Claude Position: 19-24 cards (15-19 CFA-core + 3-5 extension). The lower bound (19) is defensible if CFA-core scope is tighter than 05 (no Damodaran-equivalent breadth); the upper bound (24) matches 05's surface size.
  - Codex Position: consider 22-26 given CFA R15-R26 breadth (12 readings vs 05's 3 Vol.4 readings). FRA's standards taxonomy + analysis layer + reporting-quality framework can each demand 4-6 cards.
  - Tradeoff Summary: tighter band (19-24) keeps the volume draft within the 80-110 KB target and matches v4's RLCR round count. Wider band (22-26) covers more CFA reading detail but inflates the round count toward v4's 33-round upper bound. Recommend 19-24 as the immutable AC-69 contract; if Round-N audit reveals unexpected readings density, escalate via Plan Evolution Log to 22-26.
  - Decision Status: `PENDING`

- **DEC-5**: 04 Corporate Finance sourcing decision in v5.
  - Claude Position: defer 04 sourcing to v6 / a separate sourcing-sprint plan. v5 records 04 as the next sourcing priority in the goal-tracker but does NOT add a sourcing AC.
  - Codex Position: 04 sourcing is not guaranteed executable inside RLCR (network-restricted; no approval path). Including it as an AC risks v5 plan-closure ambiguity if the source acquisition is blocked.
  - Tradeoff Summary: deferring keeps v5 scope tight and predictable. Including would be a force-multiplier IF the user can supply an approved 04 anchor PDF on-disk before v5 starts; if not, the sourcing AC blocks plan closure. Recommend defer.
  - Decision Status: `PENDING`

## Implementation Notes

### Code Style Requirements

- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Phase", "Step", "Batch", "task<N>", or similar workflow markers (per Round-9 v4 BitLesson + Round-21 broadened scope to all surface artifacts including SKILLs, INDEX rows, volume outlines, volume drafts; Round-33 extension to cross-vertical SKILL prose during vertical-status promotions).
- These terms are for plan documentation only, not for the resulting codebase.
- Use descriptive, domain-appropriate naming in code instead (e.g., `fra-cash-flow-statement-mechanics` not `task74-batch-2-card-3`).
- The Round-9 plan-routing-label audit `rg '\bAC-[0-9]+|\bBatch [0-9]+|task[0-9]+|Milestone|Phase'` MUST return 0 matches against `.claude/knowledge/03_financial_reporting_analysis/`, the new SKILL, the new outline, and the new volume draft before each gate-stack run.
- Future-N boundary labels must use the correct existing-N / future-N convention: 05, 06, 07, 08, 09 are existing-N (on disk and complete); 04, 10, 11, 12, 13, 14, 15, 16 are future-N. The existing-vs-future labeling must be re-checked when authoring per Round-13/Round-16/Round-17 BitLesson generalizations.

### Layer-9 audit at composition time

Per BL-20260505-restore-not-substitute-on-plan-drift Round-26/27 generalizations: when authoring volume-draft prose that paraphrases card content, the per-paragraph terminal `**Source:**` marker must cite the specific chapter span supporting the active claim, NOT a default chapter span pulled from the section's structural template. The Layer-9 audit runs at AC-81 draft-authoring time, not as a Codex-flagged Round-N+1 remediation. Round-27 elaboration: when a paragraph's active claim spans multiple chapters, use the canonical multi-chapter form `**Sources:** Author (Year) Ch.N pp.<P-Q> + Ch.M pp.<R-S>.`. Round-30 elaboration: directional checks on signed claims (∂r/∂CF, ∂r/∂P) must verify both partial derivatives. Round-31 elaboration: ranking-derived score formulas need (a)/(b) parallelism check for sign consistency.

### Round-32-review-style fixes happen proactively, not reactively

The v4 Round-32 review surfaced 3 patterns (skip-list scope; cross-vertical SKILL staleness; shared-primitive correctness) that must run as composition-time audits in v5:
1. When adding a per-line skip-list to a validator, write the predicate at the sub-unit granularity, not parent-unit granularity.
2. When the FRA vertical promotes status (AC-79 INDEX row + AC-83 status-block promotion), sweep the existing 06/07/08/09/05 SKILLs for stale "FRA in progress" cross-references. (None expected; they all currently say "FRA empty / 0".)
3. When authoring `_diagram_primitives.md`, write each primitive's body in claim-neutral language; if a primitive needs claim-level specifics, split it.

### Out of scope (deferred to future plans)

- Subcorpus 04 (Corporate Finance) sourcing + authoring - deferred to v6 or a dedicated sourcing-sprint plan; recorded in goal-tracker as next sourcing priority. v5 documents the 34 future-04 deferral references in 05+09 as a future-plan input.
- Subcorpus 10 (Behavioral Finance) authoring - deferred to v6 or v7; on-disk anchors (Shleifer + Gennaioli, audit-GOOD) ready when the user is ready.
- Subcorpus 11 (Risk Management) authoring - deferred similarly; on-disk anchor (McNeil) ready.
- Subcorpus 17 (Cross-cutting / synthesis cards) authoring - deferred until ≥2 finished verticals produce a synthesis card-pair candidate.
- Subcorpus 12 / 13 / 14 / 15 / 16 sourcing - deferred to the long-term roadmap.

## Output File Convention

This plan is the main output file: `plans/cfa-quick-read-kb-plan-v5.md`.

### Translated Language Variant

Per the merged humanize config (`alternative_plan_language=""`, gen_plan_mode=`discussion`), no translated variant is generated.

--- Original Design Draft Start ---

# Subcorpus 03 FRA Quick-Read Vertical Anchored On Penman

## Original Idea

The CFA Quick-Read Series project just completed v4 (subcorpus 05 Equity, anchored on Damodaran Investment Valuation 4ed) in Round 33. Five verticals are Codex-verified-complete: 08 (Convertible Bonds, AC-1..13 of original plan), 06 (Fixed Income & Credit, AC-20..27 of v2), 07 (Derivatives & Volatility, AC-28..31 of v2), 09 (Portfolio Management & Asset Pricing, AC-34..49 of v3), 05 (Equity, AC-50..66 of v4). Each closed via the proven single-vertical 22-33-round RLCR pipeline (audit + matrix + dependency graph + diagram primitives + style guide + 4 dependency-clean batches of 5-7 cards each + Codex calibration + specialty SKILL + INDEX promotion + volume outline + volume draft + final cross-vertical Codex review + manifest scaling smoke test).

Twelve verticals remain pending. The strategic question for v5 is which vertical(s) to tackle next.

Key signals to weigh:

(1) CFA L1 exam weight by topic area (current curriculum):
- 03 Financial Reporting & Analysis: 13-17% (largest non-ethics slice)
- 02 Economics: 8-12%
- 04 Corporate Finance: 8-12%
- 01 Quantitative Methods: 8-12%
- 12 Alternative Investments: 5-8%
- 10 Behavioral Finance: not separate, embedded in 09 PM
- 11 Risk Management: not separate, embedded in 09 PM
- 13 / 14 / 15 / 16 / 17: L3 / specialty — minimal L1 weight

(2) On-disk PDF anchor readiness (already audited or audit-eligible):
- 02 Economics: Mas-Colell+Whinston+Green Microeconomic Theory (graduate); Romer Advanced Macroeconomics 5ed (graduate); Cochrane Fiscal Theory of the Price Level; Hart-Mas-Colell Simple Adaptive Strategies. Note: these are graduate-level, NOT CFA L1 anchors.
- 03 FRA: Penman Financial Statement Analysis and Security Valuation 5ed. Curriculum-aligned (financial statement analysis textbook).
- 10 Behavioral Finance: Shleifer Inefficient Markets 2000; Gennaioli+Shleifer A Crisis of Beliefs.
- 11 Risk Management: McNeil+Frey+Embrechts Quantitative Risk Management (graduate).

(3) Deferral-debt resolution from existing 5 verticals (count of future-N references in 06+07+08+09+05 cards/planning/reference docs):
- future-01 Quantitative Methods: 63 refs (largest debt; econometric / Fama-MacBeth / continuous-time / IC-estimation deferred from 05 extension cards + Cochrane derivations from 09)
- future-13 Wealth & Institutional: 38 refs (LLTTU constraints + investor types deferred from 09)
- future-04 Corporate Finance: 34 refs (M&A / dividend policy / LBO / buyback mechanics deferred from 05 + 09)
- future-10 Behavioral Finance: 31 refs (behavioral overlays deferred from 09 + 05)
- future-15 Performance & Attribution: 26 refs (GIPS / attribution deferred from 09)
- future-11 Risk Management: 21 refs (portfolio risk decomposition / VaR / stress / sector exposure budgeting deferred from 09 + 05; counterparty risk depth from 06+08)
- future-14 Microstructure & Trading: 16 refs (tax-arbitrage / equity-execution spreads deferred from 05)
- future-12 Alternative Investments: 8 refs
- future-03 FRA: 5 refs (low — 05 mostly avoided FRA depth)
- future-02 Economics: 1 ref

(4) v4 lessons captured in BL-20260505-restore-not-substitute-on-plan-drift (9 audit layers + Codex Round-29..32 review-fix patterns). The methodology has stabilized; v5 should reuse the proven pipeline rather than re-invent.

(5) The original methodology note in STATUS.md (now stale: refers to subcorpus 08 as the only complete vertical) also surfaced a "two-vertical-parallel" option (running 03 Penman + 10 Shleifer in parallel under one v5 plan with two AC tracks AC-67..AC-83 for 03 + AC-67..AC-83 for 10, sharing M0 source-matrix infrastructure). v4 deferred this option in favor of the single-vertical pipeline.

Brainstorm 3-5 strategic candidates for the v5 plan. For each, provide:
- Vertical(s) targeted
- Anchor source(s) (must already be on disk, audit-GOOD; otherwise flag the sourcing gap as a blocker)
- Estimated card count + RLCR round count (use v4's 24 cards / 33 rounds as the baseline)
- Which future-N deferral debts the vertical resolves
- Risks (sourcing gap, methodology stretch, calendar / context-budget tax of two parallel tracks)
- Strategic recommendation rank

Then recommend ONE candidate as the v5 mainline with rationale grounded in (a) CFA L1 exam-weight payoff for the candidate (the user is a CFA L1 candidate per persistent memory) AND (b) deferral-debt resolution AND (c) anchor-PDF readiness. Flag any blocking sourcing gaps that v5 would need to resolve before authoring can begin.

## Primary Direction: FRA Single-Vertical (Curriculum-Payoff)

### Rationale

Pursues subcorpus 03 (Financial Reporting & Analysis) alone, anchored on Penman + CFA Vol.3, because it offers the largest CFA L1 exam-weight payoff (13-17%) among ready-to-author verticals — the strongest curriculum-aligned single-vertical choice for the user's L1 exam preparation.

### Approach Summary

Author Subcorpus 03 (Financial Reporting & Analysis) as a single-vertical continuation following the proven 05→06→07→08→09 pipeline under a new plan (AC-67..AC-83 or similar, continuing the established numbering).

**Primary Anchor**: Penman _Financial Statement Analysis and Security Valuation_ (5ed, 769 pages, 10.1 MB on disk). Introduces a new source-stance value: `primary-penman` (for all 03 cards, core and extension alike) mirroring the `primary-damodaran` pattern from v4 Equity.

**Supporting Anchor**: CFA L1 Vol.3 (Financial Reporting Standards section, Readings 20–26 covering cash flow, inventories, long-lived assets, income taxes, liabilities, equity, and consolidation).

**Card Structure** (estimated AC-67..AC-83): Four dependency-clean batches mirroring v4 Equity's topology:

- **Batch 1 (6–7 CFA-core)**: Foundations — financial statement objectives, accrual vs. cash accounting, income statement, balance sheet, cash flow statement, double-entry mechanics.
- **Batch 2 (5–6 CFA-core)**: Standards depth — IFRS vs. US GAAP, inventory methods, long-lived asset depreciation, income-tax accounting, liability recognition.
- **Batch 3 (4–5 CFA-core)**: Analysis mechanics — ratio decomposition, quality-of-earnings, earnings sustainability, accrual management detection.
- **Batch 4 (4–5 extension, Penman-anchored)**: Valuation anchoring — connecting accrual accounting to DCF, earnings-based valuation mechanics (P/E anchoring, dividend smoothing), accounting-information informativeness for security selection.

**Estimated Deliverables**:

- 19–23 cards (split 15–18 CFA-core + 4–5 extension).
- `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` (similar to v4 Equity AC-51).
- `.claude/knowledge/03_financial_reporting_analysis/_dependency_order.md` with 19–23 planned slots (similar to v4 AC-52).
- `.claude/knowledge/03_financial_reporting_analysis/_diagram_primitives.md` (e.g., accrual-vs-cash cashflow ladder, financial-statement-linkage flow).
- `.claude/knowledge/03_financial_reporting_analysis/_style_guide.md` extending `_style_guide_common.md` (enforce Penman-primary sourcing; defer detailed internal-control auditing to future-14 microstructure; defer earnings management forensics to future-10 behavioral).
- 4 dependency-clean card batches with Codex calibration after first batch (similar to v4 AC-56, AC-57, AC-58, AC-59).
- Specialty SKILL `understanding-fra/SKILL.md` and meta-router upgrade (similar to v4 AC-61, AC-62).
- Volume outline + draft (similar to v4 AC-63, AC-64) covering 6–8 chapters.
- Final cross-vertical Codex review verifying future-03 deferral closure (v5 AC-65 analog; currently 4 future-03 references documented in eq-fcfe-fcff-decomposition, eq-share-count-and-per-share-effects, eq-sum-of-parts-valuation, eq-industry-and-sector-factor-models).
- Manifest-scaling smoke test at ~137–140 cards aggregate (114 existing + 23 new FRA).

**Linter + Manifest Extensions**:

- Extend `ALLOWED_SOURCE_STANCE` in `scripts/kb/lint_cards.py` to include `primary-penman`.
- Extend FM006 branch with per-03 validation (analogous to per-05 primary-damodaran enforcement at lines 470–480).
- Add `PENMAN_PDF` constant: `"03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"`.
- Extend `build_manifest.py` source-role mirror (analogous to v4 AC-50).
- Extend `_source_matrix.md` with Penman row + CFA Vol.3 rows (AC-67 analog to v4 AC-50).

**RLCR Estimate**: 15–18 rounds at deliverable cadence; expect +5–10 rounds of Codex review-fix tail comparable to v4's Round-25..33 source-fidelity / sign / boundary-condition rounds. Total wall-clock band: 20–28 rounds.

### Objective Evidence

- **Concrete repo paths with prior patterns**:
  - `.claude/knowledge/05_equity/_dependency_order.md`, `_source_role_map.md`, `_diagram_primitives.md`, `_style_guide.md` (AC-51..AC-54 v4 precedent) are the exact template to replicate for 03 FRA.
  - `scripts/kb/lint_cards.py` lines 167–170 (DAMODARAN_PDF constant) and lines 470–480 (FM006 per-05 branch) show the exact extension points for adding `primary-penman` enforcement.
  - `scripts/kb/build_manifest.py` lines 332–460 (FM006 mirror in manifest builder) is the second extension site.
  - `_corpus_planning/05_source_matrix.md` structure (path, format, edition, audit_rating, quotable, primary/supporting, SHA256, subcorpora columns) is directly reusable; Penman audit entry already planned per STATUS.md roadmap.
- **Anchor PDF on-disk readiness**:
  - `/home/jakeshea/CFA_reading/03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf`: 769 pages, 10.1 MB, confirmed present on disk.
  - Penman TOC confirms Part 1 (Financial Statements: Ch.2–7 covering income statement, cash flow, accrual accounting, book-value valuation, earnings valuation); Part 2 (Financial Statement Analysis: Ch.8–13 covering ratio analysis, earnings quality, financial-condition assessment); Part 3 (Forecasting & Valuation: Ch.14–18 covering valuation models, pricing multiples, business-strategy analysis); Part 4 (Accounting Analysis & Valuation: Ch.17–18); Part 5 (Risk & Return: Ch.19).
  - CFA L1 Vol.3 readings (Readings 20–26) present in `/home/jakeshea/CFA_reading/CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` (confirmed: 21M total, contains Vol.3 FRA section with cash-flow, inventories, long-lived assets, income-tax, liabilities, equity, consolidation, financial-statement analysis topics).
- **Deferral-debt quantification**:
  - Grep confirms exactly **4 explicit future-03 references** across the five complete verticals (all in 05 Equity): `eq-fcfe-fcff-decomposition.md` (working-capital and capex forecasting); `eq-share-count-and-per-share-effects.md` (employee stock-option compensation expense and grant-date accounting); `eq-sum-of-parts-valuation.md` (segment-reporting standards + minority-interest consolidation depth); `eq-industry-and-sector-factor-models.md` (bank-and-insurance regulatory accounting).
  - This is smaller than future-05 (33 refs in 09) but meaningful given 05's multi-step financial-forecast pipeline and consolidation-method sensitivity.
- **Methodological precedent (v4 plan structure)**:
  - v4 plan (`plans/cfa-quick-read-kb-plan-v4.md`) defines AC-50..AC-66 for a single-vertical 22–24 card delivery across M0 (source matrix + role map), M1 (dependency graph + primitives + style guide), M2 (four batches with Codex calibration), M3 (SKILL + INDEX + outline + draft + final review), M4 (smoke test + closure).
  - The 03 FRA case follows the identical pipeline: substitute Penman for Damodaran, rename card prefix to `fra-*` (or `fi-*` if FRA ≡ Finance), add per-03 FM006 validation branch, and execute AC-67..AC-83 (or AC-70..AC-86 if infrastructure-debt rounds insert at AC-67..AC-69).
- **Linter gate-tool reusability**:
  - `scripts/kb/lint_cards.py` already contains all required checker functions: `_check_frontmatter` (FM006 enforcement), `_check_citation_density` (DENS-001/DENS-002), `_check_body_sections` (required sections: Intuition, Definition, Mathematical Reasoning, See Also, Escalate to Raw When), `check_skills`, `check_deps`, `check_outline`, `check_document`.
  - No new diagnostic codes required (FM006 branch is subcorpus-agnostic once `primary-penman` is added to ALLOWED_SOURCE_STANCE).
  - Fixture-test surface scales linearly; estimated 8–12 new test cases for per-03 FM006 validation (mirror of per-05 tests).
- **Card-count analogy**:
  - Penman: 769 pp, 10.1 MB (smaller than Damodaran 1356 pp but denser in pedagogical structure per Penman's valuation-focused chapters 14–18).
  - v4 Equity: 1356 pp Damodaran → 24 cards (19 CFA-core + 5 extension) at ~56.5 pp/card.
  - FRA estimate: 769 pp Penman → ~13–14 cards anchored directly on Penman; +5–9 CFA Vol.3 core cards (if Vol.3 sections are treated as co-anchor); total 18–23 cards in band, with lower bound (18) defensible if CFA-core scope is tighter than 05 and extension is lighter.
- **Existing 4 future-03 deferrals + post-hoc closure pattern**:
  - All 4 documented future-03 refs live in v4-complete 05 Equity cards, confirming that FRA authoring *closes deferral debt in an already-shipped vertical* (unlike 05 Equity, which closed 33 future-05 refs in 09 before 05 itself shipped).
  - This creates a **post-hoc deferral-closure pattern** (novel vs. v4's pre-emptive closure model), but the pattern is established and low-risk.
- **Exam-weight signal (from v4 plan candidate discussion)**:
  - CFA L1 curriculum structure (Vol.3 dedicated to FRA alone, vs. Vol.4 covering only Corporate Finance + Equity) signals institutional weight. FRA carries 13–17% exam weight per typical L1 breakdowns.

### Known Risks

- **Penman scope ambiguity**: Chapters 1, 6–7 (Introduction, Accrual-vs-Cash Accounting, Valuation intro) risk double-coverage with CFA Vol.3; Chapters 19+ (Risk, Return, Portfolio) risk boundary-creep into 09 Portfolio Management territory. **Mitigation**: Explicit `Out of scope:` deferral markers in card frontmatter; BOUNDARY-DISCIPLINE in `_style_guide.md` (analogous to v4 equity deferral of M&A/dividend-policy to 04, tax/execution to 14).
- **CFA Vol.3 multi-anchor complexity**: Six readings (20–26) span diverse topics (cash flow, inventory, depreciation, tax, liabilities, equity, consolidation). Risk: cards drift into standards-encyclopedia sprawl vs. security-analysis focus. **Mitigation**: CFA Vol.3 as *supporting* anchor only (primary is Penman); restrict CFA core scope to L1 exam-weight topics (4–6 cards max); defer standards-implementation depth to future rounds.
- **FM006 linter extension**: Adding `primary-penman` to ALLOWED_SOURCE_STANCE and per-03 FM006 branch introduces 8–12 new test cases. Risk: linter regression on existing 05/06/07/08/09 cards if enum-expansion or FM006 logic changes are buggy. **Mitigation**: Fixture tests mirror v4 per-05 pattern exactly; regression-test entire linter suite (existing fixtures + 8–12 new) before AC-67 mainline closes.
- **Deferral-closure audit burden**: v4's future-05 closure involved Codex explicitly walking 33 references across 10 cards. FRA's 4 future-03 refs are lightweight but require explicit Codex sign-off. Risk: Codex review drifts to scope expansion (e.g., "why not also audit future-04 references in 05?" deferred Corporate Finance items). **Mitigation**: Pre-define closure scope in v5 plan frontmatter; lock the AC-65-analog cross-vertical review to 05-only future-03 verification.
- **Volume draft citation evidence**: FRA's multi-reading anchor (Penman + 6 CFA Vol.3 readings) creates citation-density risk. Each paragraph must carry `**Source:** <path>` marker or anchored link. Risk: draft assembly time exceeds v4 precedent. **Mitigation**: Pre-author a citation-mapping spreadsheet (card → CFA reading + Penman chapter); use templated `check_volume_citations.py` validation (reusable from v4).
- **RLCR round compression vs. inflation**: Penman is 43% smaller than Damodaran by page count (769 vs. 1356), suggesting −2 to −4 round compression vs. v4's 33 rounds. However, CFA Vol.3's cross-topic complexity and deferral-closure overhead may inflate. Confidence in 20–28 round band is `medium` vs. v4's `high`. **Mitigation**: Run AC-67 (source-matrix + role-map) as a proof-of-concept; if role-map authoring reveals unexpected complexity, escalate to Codex Round 0 for guidance before AC-68 (dependency graph) begins.

## Alternative Directions Considered

### Alt-1: Behavioral Single-Vertical (Debt-Resolution)
- Gist: Pursue subcorpus 10 (Behavioral Finance) alone as an extension-only vertical anchored on Shleifer 2000 *Inefficient Markets* (225 pp, audit-GOOD at 1831.8 cpp) + Gennaioli/Shleifer *A Crisis of Beliefs* (265 pp, audit-GOOD at 1499.0 cpp). Resolves the highest cross-vertical deferral debt among on-disk-ready candidates: 29 future-10 references concentrated in 09 (10 refs in IPS / risk-tolerance / market-efficiency cards) and 05 (19 refs in factor-scoring / payout / cyclicality / multiples-dispersion cards). Estimated 18-22 cards across 4 batches (foundations / mechanisms / limits-to-arbitrage / extensions); ~25-32 RLCR rounds.
- Objective Evidence:
  - Both anchors confirmed on disk and audit-GOOD per `tools/audit_pdf_quality.py` thresholds; Shleifer (1831.8 cpp) and Gennaioli (1499.0 cpp) both clear the 1500-cpp bar.
  - 29 future-10 references quantified across 5 verticals' cards.
  - Extension-card pattern proven by 09's Cochrane/Pedersen batch (5 extension cards, primary-cochrane / primary-pedersen Source Stance) and 05's Damodaran-anchored extension batch.
  - Empty placeholder at `.claude/knowledge/10_behavioral_finance/` ready for authoring.
- Why not primary: Extension-only verticals are untested in this repo (05-09 all contain CFA-core scaffolding); behavioral finance has no L1-curriculum equivalent and would be entirely Shleifer-anchored, making first-batch Codex calibration variance higher than the curriculum-anchored FRA path. Also, the user is a CFA L1 candidate, and L1 doesn't carry behavioral finance as a separate exam slice — the 13-17% FRA payoff dominates the 31-deferral-debt resolution payoff for L1 study.

### Alt-2: Two-Vertical Parallel (FRA + Behavioral)
- Gist: Run subcorpus 03 (Penman) and subcorpus 10 (Shleifer + Gennaioli) under a single v5 plan with two independent AC chains sharing M0 source-matrix and validator infrastructure. M0 (Rounds 0-2, shared): source-matrix rows for all three new PDFs + ALLOWED_SOURCE_STANCE enum additions (primary-penman + primary-shleifer) + FM006 per-03 and per-10 branches. M1+ (Rounds 3+): parallel tracks author dependency graphs, batches, and final cross-vertical reviews independently. Plan closure when both Track-03 and Track-10 close their final ACs. Estimated 30-50 rounds total.
- Objective Evidence:
  - Validators (`lint_cards.py`, `build_manifest.py`, `check_volume_citations.py`) are confirmed subcorpus-agnostic: `check_deps` iterates over all `_dependency_order.md` files via `knowledge_root.rglob()`; `check_outline_topological` groups cards by subcorpus and loops over each independently; `_scan_cards` walks all subcorpora recursively without per-vertical branching.
  - Source matrix already supports multi-vertical authorization via `subcorpora` cell on each row.
  - Both PDF sets on disk and ready (Penman 9.7 MB, Shleifer + Gennaioli 5.1 MB combined).
- Why not primary: The exploring agent itself recommended deferring this option in favor of sequential FRA-then-Behavioral. Concrete blockers: (a) RLCR loop infrastructure has single-mainline architecture (single Target AC per round, single Ultimate Goal in goal-tracker IMMUTABLE section); (b) manifest publishing is shared / atomic (no per-track staging); (c) goal-tracker MUTABLE Active Tasks table assumes one Target AC column per row; (d) no existing precedent in v2/v3/v4 for shared AC ranges or two-track plan closure semantics. Process risk (20-30%) outweighs the calendar savings (10-15 rounds).

### Alt-3: Risk-Management Single-Vertical (Cross-Specialty Bridge)
- Gist: Pursue subcorpus 11 (Risk Management) alone, anchored on McNeil/Frey/Embrechts *Quantitative Risk Management* (721 pp, on disk). 11 sits downstream of all 4 derivatives/credit/PM verticals: 06+07+08+09 all defer portfolio risk decomposition / VaR / expected shortfall / sector exposure budgeting / counterparty depth / stress to future-11. Resolves 20 future-11 references plus the implicit counterparty-depth boundary against 06's Crepey-anchored cards (DEC-12 placement). Four batches across risk fundamentals, credit-risk machinery for portfolio context, operational/market risk decomposition, and Basel/copula extension; 22-24 cards.
- Objective Evidence:
  - McNeil 721 pp on disk at `11_Risk_Management/`; size suggests ≥1500 cpp audit-GOOD threshold met.
  - 20 future-11 references quantified (6 in 05; 14 in 09's tracking-error / systematic-vs-idiosyncratic-risk / efficient-markets / return-and-risk-fundamentals cards plus planning docs).
  - DEC-12 RESOLVED placement of Crepey in 06 (not 11) confirmed by `_dependency_order.md:79` in 06.
  - Extension-vertical pattern matches the v3 Cochrane/Pedersen primary-anchor stances (`primary-mcneil` would be the analogous addition).
- Why not primary: Risk Management is L1-embedded in 09 (the user's idea body explicitly notes this), so 11 is extension-only with the same untested-design risk as Alt-1 Behavioral, while carrying lower deferral-debt resolution (20 vs 29 refs). Counterparty-boundary discipline against 06's Crepey content adds an additional Codex-review risk that the FRA path avoids (FRA has clean future-04 / future-10 / future-14 boundaries with no DEC-12-style conflicts).

### Alt-4: Sourcing-Sprint + Infrastructure (Pre-Vertical Pause)
- Gist: Pause vertical authoring entirely. Spend v5 on (a) sourcing CFA-L1-aligned anchor PDFs for the 7 no-on-disk verticals (01, 04, 12, 13, 14, 15, 16) so v6/v7/v8 can launch immediately, and (b) cross-vertical infrastructure improvements: extending `tools/audit_pdf_quality.py` for batch audit + retraction integration; lifting per-subcorpus style-guide rules into `_style_guide_common.md`; designing the synthesis-card framework for 17_cross_cutting/. Pure planning/sourcing/infra plan; zero new study cards. Estimated 8-12 rounds (no card authoring overhead).
- Objective Evidence:
  - Existing `_corpus_planning/05_source_matrix.md` has a "Next Verticals Readiness" hook (lines 55-57) explicitly naming the 7 unsourced verticals.
  - `tools/audit_pdf_quality.py` (429 LOC) is already designed for batch re-runs per STATUS.md "quarterly re-run cadence" note.
  - `_style_guide_common.md` (147 lines, 9 RULE-* IDs) already exists; extension would be additive.
  - 17_cross_cutting/ is an empty placeholder waiting for the bottom-up trigger ("write only when ≥2 finished verticals produce a synthesis card" per STATUS.md:164 — already met by 5 verticals).
- Why not primary: The exploring agent self-critically noted that this direction "delivers no new cards, no volume drafts, no Codex-verified content in the user's study corpus — only enabling infrastructure" and recommended deferring it to v6+ if the user's CFA L1 exam timeline is <8 weeks. The user is a CFA L1 candidate per persistent memory; the FRA exam-weight payoff (13-17%) is the strongest single-plan curriculum advance and dominates the infrastructure-first sequencing.

## Synthesis Notes

The four alternatives each contribute folded-in elements to the FRA primary if the user redirects:

(1) **From Alt-2 (Two-Parallel)**: even keeping the FRA single-vertical primary, lift the M0 shared-infrastructure idea — the linter/manifest extension for `primary-penman` is mechanical (mirror per-05 lines 167-170 + 470-480) and could be authored as a 2-3 round AC-67 mini-batch that simultaneously adds enum slots for `primary-shleifer` and `primary-mcneil` so v6 / v7 launch faster. This costs ~1 round in v5 but saves ~3 rounds total across the next two plans.

(2) **From Alt-1 (Behavioral)**: when the FRA plan reaches the AC-65-analog cross-vertical Codex review, explicitly flag the post-FRA queue as 10 (Behavioral) → 04 (Corporate Finance, blocked on sourcing) → 11 (Risk Management) so the RLCR Plan Evolution Log captures the next-3-vertical sequencing decision. This converts the "Behavioral has 31 deferrals" signal into a v6 commitment without delaying v5.

(3) **From Alt-3 (Risk Management)**: borrow the boundary-discipline pattern — FRA's `_style_guide.md` should explicitly enumerate routes against future-04 (M&A / dividend-policy depth), future-10 (earnings-management forensics), future-14 (audit / internal-controls automation), future-15 (GIPS performance attribution). The Risk Management direction's careful counterparty-vs-portfolio-aggregation boundary work is a model for FRA's standards-vs-analysis boundary.

(4) **From Alt-4 (Sourcing-Sprint)**: incorporate one sourcing-decision into v5: source the 04 Corporate Finance anchor PDF (no on-disk anchor today; 34 future-04 references across 05+09 make this the highest unblocked-debt opportunity). This is a single sourcing decision (e.g., Berk & DeMarzo Corporate Finance, Brealey-Myers, or a CFA-aligned alternative) that could be made parallel to the FRA AC-67 source-matrix work without adding RLCR rounds. Once 04's anchor is on disk, v6 (Behavioral) and v7 (Corporate Finance) both unblock from sourcing.

**Recommended next step**: invoke `/humanize:gen-plan --input <this draft path> --output plans/cfa-quick-read-kb-plan-v5.md` to crystallize the FRA primary into a structured AC-67..AC-83 plan with the Round-0 source-matrix work defined and the four-batch card topology spelled out. Use the v4 plan as the structural template, substituting Penman for Damodaran throughout.

--- Original Design Draft End ---
