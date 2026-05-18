# CFA Quick-Read Series — Plan v4 — Subcorpus 05 (Equity)

## Goal Description

Author subcorpus 05 (Equity) as the fifth Codex-verified-complete vertical of the CFA Quick-Read Series, mirroring the proven 06 / 07 / 08 / 09 single-vertical pipeline that v3 closed at commits `0507d7e..36db360`. Deliver 22-24 cards (target 24 per DEC-15 carryover from v3) under `.claude/knowledge/05_equity/`, a specialty SKILL, INDEX promotion, an equity volume outline + draft, and a Codex AGREE/COMPLETE final cross-vertical review. The vertical anchors on `05_Equity/Damodaran_Investment_Valuation_4ed.pdf` (1356 pages, audit-GOOD at 1639.6 chars/page; SHA256 `0d68f0e02293970c2e104bb7662becbd8f04d322382b572b358cb1c5944b8869`) as the sole primary anchor for both CFA-core and extension cards, with `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.4 Equity readings as the supporting anchor for L1-core cards.

The vertical's central pedagogical objective is to specialize the multifactor pricing extension that 09 delivered (Cochrane-anchored) into the security-level factor implementation that 09 deferred 33 times across 10 cards (`pm-multifactor-asset-pricing-intuition.md`, `pm-anomalies-and-cross-sectional-pricing.md`, `pm-factor-models-intuition.md`, `pm-beta-and-factor-exposure.md`, `pm-active-vs-passive-decision.md`, `pm-active-management-and-alpha.md`, `pm-market-efficiency-core.md`, `pm-capital-market-line.md`, `pm-diversification-and-correlation.md`, `pm-capm-and-sml.md`). Cross-subcorpus boundary discipline (extending v3 DEC-12) places M&A / spinoff / LBO / dividend-policy depth references against future-04 (Corporate Finance), tax-arbitrage / equity-execution spreads against future-14 (Microstructure), behavioral overlays against future-10 (Behavioral Finance — already deferred via 09), and continuous-time pricing / Fama-MacBeth regression machinery against future-01 (Quantitative Methods). 05 retains valuation foundations (intrinsic value, dividend models, growth, multiples), valuation methodology (DCF mechanics, comparable analysis, sum-of-parts, terminal value, FCFE/FCFF), measurement (free-cash-flow decomposition, multiples dispersion, cyclicality), and the security-level factor / scoring / implied-cost-of-capital extension that closes the future-05 debt.

A new piece of cross-vertical infrastructure lands inside this plan: the Round-14 BitLesson `BL-20260505-volume-topological-order` proposed `--check-outline-topological` flag in `scripts/kb/lint_cards.py`. v4 sequences this flag's authoring AS AC-55 — between 05's M1 (dependency graph) and M3 (volume outline) — so the new check has a real DAG to validate against and protects 05's outline from a Round-13-style topological defect during draft authoring.

Critical rules from CLAUDE.md and v0/v1/v2/v3 carry forward unchanged: no worked numerical examples (NUM-001 / NUM-002 enforced; the 05 style guide adds explicit prohibition of DCF spreadsheet-style worked examples, multiples plug-ins like "P/E 12.3 × $4.50 = $55.35 implied price," and comparable-company merger arithmetic); EPUB blacklist (DEC-2, EPUB-001/002/003); PDF + page citations on every paragraph; ASCII diagrams only; topic-first directory layout; symbolic formulas like `P_0 = D_1 / (k - g)` are allowed but assigning numbers and computing the result is forbidden.

## Acceptance Criteria

Seventeen acceptance criteria pick up where v3 closed at AC-49. Each criterion includes positive and negative deterministic tests authored at the same depth as v3's AC-34..AC-49.

- AC-50: Source-matrix authorization for subcorpus 05.
  - Positive Tests (expected to PASS):
    - `_corpus_planning/05_source_matrix.md` contains a row for `05_Equity/Damodaran_Investment_Valuation_4ed.pdf` with `format: PDF`, `audit_rating: GOOD (≥1500.0 cpp)`, `citation_method: pp.<N-M>`, `quotable: yes`, `primary_or_supporting: primary`, `cfa_relevance_hint: core` (or `core,extension` if extension reuse), `source_sha256: 0d68f0e02293970c2e104bb7662becbd8f04d322382b572b358cb1c5944b8869`, and `subcorpora` cell containing `05`.
    - The CFA combined-PDF row's `subcorpora` cell is extended from `06,07,08,09` to `05,06,07,08,09`.
    - `python3 scripts/kb/check_source_matrix.py` exits 0.
    - `ALLOWED_SOURCE_STANCE` in both `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` includes `primary-damodaran` (alongside `primary-cfa` / `primary-cochrane` / `primary-pedersen` / `supporting-only` and the legacy `theoretical` / `practitioner` / `mixed` set).
    - 4 new pytest fixtures (mirroring v3 Round 2): a transient probe with `Source Stance: primary-damodaran` lints clean (positive linter), is accepted by the manifest builder (positive manifest), and an unknown stance still triggers FM005 (negative pair).
  - Negative Tests (expected to FAIL):
    - A 05 card citing a non-Damodaran PDF (e.g. Penman or Calamos) as Primary raw source with `Source Stance: primary-damodaran` triggers a new FM006 branch (or the per-05-subcorpus FM006 branch authored in AC-51) with exit 1.
    - A 05 card whose Primary raw source path is in the matrix but whose `subcorpora` cell does not include `05` triggers manifest CITE-012 with exit 1.
    - The Damodaran row's `source_sha256` reset to a corrupted value triggers `build_manifest.py --quiet --retraction-check` exit 1 with `retracted_cards.json` recording `trigger: sha-mismatch`.

- AC-51: Source-role map at `.claude/knowledge/05_equity/_source_role_map.md` declaring Damodaran as `primary-damodaran` for every 05 card; CFA Vol.4 appears in the role map's "supporting" role (NOT as a `Source Stance: supporting-only` value on any 05 card — every 05 card declares `Source Stance: primary-damodaran`).
  - Positive Tests:
    - The map enumerates every planned `eq-*` card with `CFA Relevance` ∈ {`core`, `extension`} and `Source Stance` = `primary-damodaran` (no card declares any other stance under v4).
    - The map's CFA Vol.4 page-span citations are extracted from the on-disk PDF and conform to `Vol.4/pp.<N-M>` format (DENS-001-style placeholder discipline if the exact reading boundaries are not yet confirmed).
    - A new per-05-subcorpus FM006 branch in both validators rejects any 05 card whose `Source Stance` is anything other than `primary-damodaran` (the v4 source-role map forbids legacy stances `theoretical` / `practitioner` / `mixed` AND the v3 primary-* stances `primary-cfa` / `primary-cochrane` / `primary-pedersen` AND the meta-tag `supporting-only` on 05 cards).
    - 3 new negative pytest fixtures (mirror pair in each validator suite): a 05 card with `Source Stance: primary-cochrane` is rejected; a 05 card with `Source Stance: supporting-only` is rejected (this catches the v3-Round-9/10 supporting-only bypass class on 05); a 05 card with `Source Stance: practitioner` (legacy) is rejected.
  - Negative Tests:
    - A 05 core card whose Primary raw source is the CFA combined PDF (instead of Damodaran) with `Source Stance: primary-damodaran` triggers FM006 with exit 1.
    - A 05 extension card without `CFA Relevance: extension` declaration triggers FM004 / FM005 as appropriate.

- AC-52: Dependency-graph skeleton at `.claude/knowledge/05_equity/_dependency_order.md` with 22-24 planned slots and explicit boundary notes against 04 / 09 / 10 / 11 / 14 / 15 / 01.
  - Positive Tests:
    - The file contains 22-24 `- card: <name>.md` entries; every prerequisite resolves to `none` or another card in the same file (DEP-003 closure).
    - First-batch (5-7 cards) is graph-form; remaining batches may be prose-table form per v3 precedent.
    - Boundary-notes section enumerates ALL of: future-04 (M&A / spinoffs / LBOs / dividend-policy depth / buyback mechanics), future-09 (multifactor pricing intuition and CAPM/SML — already authored upstream; 05 cites 09 cards rather than re-deriving), future-10 (behavioral overlays — already deferred via 09), future-11 (portfolio risk decomposition, sector exposure budgeting, stress / VaR, risk reporting — 05 covers ONLY security-level industry/sector classification and factor construction), future-14 (tax-arbitrage / equity-execution spreads), future-01 (Fama-MacBeth regression / continuous-time econometrics), future-15 (performance attribution / GIPS).
    - `python3 scripts/kb/lint_cards.py --check-deps` exits 0.
  - Negative Tests:
    - A planted cycle in the graph fires DEP-001 / DEP-002 with exit 1.
    - A graph entry with a `prerequisite:` pointing at a card that is not on disk and not in the same file fires DEP-005 with exit 1.

- AC-53: Diagram primitives at `.claude/knowledge/05_equity/_diagram_primitives.md` with 5-7 unique-named ≤80-column ASCII primitives.
  - Positive Tests:
    - The file declares 5-7 primitives, names unique across 06/07/08/09/05 registries, each ≤80 columns wide.
    - Required primitives (canonical naming): `valuation-waterfall` (DDM/DCF stages → terminal value → present value), `dcf-bridge` (FCFE/FCFF → equity / enterprise value reconciliation), `multiples-map` (P/E, EV/EBITDA, P/B taxonomy), `factor-score-grid` (value / momentum / quality / low-vol / size scoring lattice), `implied-cost-of-capital-loop` (market price → reverse-DCF → implied k).
    - `python3 scripts/kb/lint_cards.py --check-primitives` exits 0.
    - No primitive contains specific numeric ranges (per Round-3 / Round-4 v3 precedent on `(3-5%)` removal).
  - Negative Tests:
    - A primitive named `factor-exposure-ladder` (already in 09 registry) is rejected as duplicate.
    - A primitive with a 90-column-wide ASCII line is rejected as exceeding the column budget.

- AC-54: Style guide at `.claude/knowledge/05_equity/_style_guide.md` declaring `Extends: ../_style_guide_common.md` and 05-specific rules.
  - Positive Tests:
    - The file declares `Extends: ../_style_guide_common.md` and documents at least 5 named rules: SYMBOLIC-FORMULAS-ONLY, PROHIBITED-PATTERNS, SOURCE-ROLE-POLICY, BOUNDARY-DISCIPLINE, DIAGRAM-INTERPRETATION.
    - PROHIBITED-PATTERNS explicitly forbids: DCF worked examples ("FCF $50M / (k-g) = $1B"), multiples plug-ins ("P/E 12.3 × $4.50 = $55.35"), comparable-company merger arithmetic, dividend-discount numeric instantiation, terminal-value point estimates.
    - SOURCE-ROLE-POLICY mandates `Source Stance: primary-damodaran` for every 05 card.
    - BOUNDARY-DISCIPLINE explicitly enumerates routes to 04 / 09 / 10 / 11 / 14 / 01 / 15. The 09 entry says "multifactor-pricing intuition and CAPM/SML are upstream in 09; 05 cites 09 cards rather than re-deriving." The 11 entry says "portfolio risk decomposition, sector exposure budgeting, stress / VaR, risk reporting belong in 11; 05 covers only security-level industry/sector classification and factor construction."
    - `python3 scripts/kb/lint_cards.py --check-style-guide` exits 0.
  - Negative Tests:
    - A style guide missing the `Extends:` directive fires STYLE-002 with exit 1.
    - A rule declaration without a rationale paragraph fires STYLE-003 with exit 1.

- AC-55: `--check-outline-topological` flag in `scripts/kb/lint_cards.py` validating volume-outline order against `_dependency_order.md` DAG. Lands AFTER AC-52 / AC-53 / AC-54 (so 05's DAG and primitives exist) and BEFORE AC-63 (so 05's volume outline is gated by the new check at AC-63).
  - Positive Tests:
    - The flag is wired into argparse with help text describing the topological contract.
    - When invoked on `volumes/cfa-quick-read-pm-volume-outline.md` (post-Round-14 layout), exits 0 — this is the regression test against the Round-13/Round-14 defect class.
    - The new check reuses `check_deps`'s DAG-parsing helper and `check_outline`'s leaf-walking helper without copy-pasting; if a refactor extracts shared helpers, both checks call the same helpers.
    - 2 new pytest fixtures: positive (a synthetic outline respecting the DAG order passes) and negative (a synthetic outline placing a card before its declared prerequisite fails with diagnostic OUTLINE-003 naming the violating card and the prerequisite that appears later).
  - Negative Tests:
    - A synthetic outline placing a card before its declared prerequisite fires OUTLINE-003 with exit 1.
    - An outline whose target subcorpus has no `_dependency_order.md` (e.g., 03 FRA before authoring) fires a controlled error rather than a traceback (per BL-20260504 controlled-error-contract Round-17 generalization).
  - Note: the equity-outline AC-63 invocation of `--check-outline-topological` is a positive test of AC-63, not of AC-55 (AC-55's positive tests are the synthetic fixture pair plus the post-Round-14 PM-outline regression test).

- AC-56: First batch of 5-7 dependency-clean `eq-*` valuation foundation cards under `.claude/knowledge/05_equity/`.
  - Positive Tests:
    - 5-7 cards exist with `deliverable-ready: true`, `CFA Relevance: core`, `Source Stance: primary-damodaran`, Primary raw source `05_Equity/Damodaran_Investment_Valuation_4ed.pdf pp.<N-M>` and Supporting source `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.4/pp.<P-Q>`.
    - Each card has the standard structure: `## Intuition` (custom diagram or primitive instantiation), `## Definition`, `## Mathematical Reasoning`, `## See Also`, `## Escalate to Raw When`. Every non-heading paragraph ends with a `**Source:**` marker (DENS-001).
    - Symbolic formulas only; no NUM-001 / NUM-002. ASCII diagrams ≤80 cols.
    - First-batch dependency-clean: every prerequisite resolves to `none` or another first-batch member.
    - Lint default + `--strict` + `--check-deps` + `--check-primitives` + `--check-style-guide` + `--check-skills` exit 0.
  - Negative Tests:
    - A card with `Source Stance: primary-cfa` fires the AC-51 per-05 FM006 branch.
    - A card with a worked example "P/E = 15 × EPS = $4 → $60" fires NUM-001.

- AC-57: First-batch Codex calibration with verdict AGREE_WITH_CHANGES_APPLIED.
  - Positive Tests:
    - Calibration artifact at `.humanize/rlcr/<v4-loop-id>/round-N-codex-calibration.md` records verdict AGREE_WITH_CHANGES_APPLIED.
    - REQUIRED_CHANGES applied directly by Codex; full deterministic gate stack post-calibration exits 0.
  - Negative Tests:
    - DISAGREE verdict triggers a remediation round before AC-58 starts.

- AC-58: Remaining CFA-core batches (batches 2 + 3) reaching 17-19 CFA-core cards total.
  - Positive Tests:
    - Cumulative card count after batch 3 is 17-19 with `CFA Relevance: core` and `Source Stance: primary-damodaran`.
    - Cards span valuation methodology (DCF mechanics, FCFE/FCFF, terminal value, comparable analysis, sum-of-parts) and measurement (multiples dispersion, cyclicality, free-cash-flow decomposition).
    - Lint default + strict + deps + primitives + style + skills exit 0.
  - Negative Tests:
    - A card crossing into 04 territory (e.g., LBO mechanics) fires the BOUNDARY-DISCIPLINE rule and is rejected at review.

- AC-59: Damodaran-anchored extension batch authoring 4-5 cards with `CFA Relevance: extension`; total card count reaches 23-24 (19 CFA-core + 4-5 extension).
  - Positive Tests:
    - 4-5 cards with `CFA Relevance: extension` and `Source Stance: primary-damodaran`. Topics: security-level Fama-French construction (long high-B/M minus low-B/M etc.), value / momentum / quality / low-vol / size scoring at security level, implied cost-of-capital from market prices, industry / sector factor models distinct from FF academic factors (also covers equity-style classification context).
    - Total count reaches 23-24; closure aligns with 09's 24-card target.
  - Negative Tests:
    - A 05 extension card with content that would belong in future-01 (Fama-MacBeth regression econometrics) is rejected at review and content is moved to "Escalate to Raw When".

- AC-60: Full deterministic-gate stack passes on the 22-24 card 05 surface and the 112-114 card aggregate manifest.
  - Positive Tests:
    - `lint_cards.py` default + `--strict` + `--check-deps` + `--check-primitives` + `--check-style-guide` + `--check-skills` exit 0.
    - `build_manifest.py --quiet --retraction-check` exits 0.
    - `check_source_matrix.py` exits 0.
    - `python3 -m pytest scripts/kb/tests/ tools/tests/ -q` exits 0 (test count includes new AC-50 / AC-51 / AC-55 fixtures plus existing v3 surface).
    - The bespoke runners `python3 scripts/kb/tests/test_lint_cards.py` and `python3 scripts/kb/tests/test_build_manifest.py` exit 0 with all FM006 + new tests passing.
  - Negative Tests:
    - A retroactive card edit that violates DENS-001 (e.g., paragraph without `**Source:**` marker) flips the gate to exit 1.

- AC-61: Specialty SKILL at `.claude/skills/understanding-equity-valuation/SKILL.md` listing every 05 card by relative path.
  - Positive Tests:
    - The SKILL declares 05-specific triggers, source scope, and boundary discipline.
    - `## Cards (read in this order...)` section enumerates all 22-24 `eq-*.md` cards by relative path across the four batches.
    - Boundary-routing section against 04 / 06 / 07 / 08 / 09 / 10 / 11 / 14 / 15 / 01.
    - `lint_cards.py --check-skills` exits 0.
  - Negative Tests:
    - A SKILL missing a card from the 05 directory fires a SKILL-* diagnostic.

- AC-62: Meta-router promotion at `.claude/skills/navigating-cfa-kb/SKILL.md`; `INDEX.md` 05 row promoted from `empty / 0` to `complete / 22-24`; total-authored bumps from 90 to 112-114; Status block rewrites to "Five Codex-verified-complete verticals".
  - Positive Tests:
    - INDEX 05 row is `complete / <N>` where N ∈ {22,23,24} matches the on-disk card count.
    - Total-authored is the sum of 06+07+08+09+05 card counts.
    - Status block is updated only AFTER **AC-66** (manifest-scaling smoke test) closes successfully — AC-66 is the last gate of v4 plan closure. Until AC-66 closes, INDEX shows "Round-N-landed deliverable surface" framing per Round-7-of-v3 precedent (i.e., row `complete / <N>` is set after AC-65, but the "Codex-verified-complete" status block remains in pre-promotion phrasing until AC-66 passes).
    - Meta-router 05 row routes to the AC-61 specialty skill with explicit precedence.
    - Skills map gained the `understanding-equity-valuation/` row.
  - Negative Tests:
    - INDEX claiming "Codex-verified-complete" before AC-66 closure fires the v3-Round-7 status-overclaim audit pattern.

- AC-63: Equity volume outline at `volumes/cfa-quick-read-equity-volume-outline.md` with 6-8 chapters covering all 22-24 cards in leaves; passes both `--check-outline` AND the new `--check-outline-topological` (AC-55).
  - Positive Tests:
    - The outline declares 6-8 chapters; every leaf has a backing-card link to a 05 card; every 05 card appears in exactly one leaf (no orphans, no exemptions).
    - Each card's leaf appears AFTER the leaves containing its declared prerequisites (topological gate).
    - `lint_cards.py --check-outline volumes/cfa-quick-read-equity-volume-outline.md` exits 0.
    - `lint_cards.py --check-outline-topological volumes/cfa-quick-read-equity-volume-outline.md` exits 0.
  - Negative Tests:
    - A leaf placing the security-level factor extension card before the L1-core CAPM-foundation card fires OUTLINE-003 with exit 1.
    - A leaf with no backing card link and no `[appendix-only]` flag fires the existing `--check-outline` orphan diagnostic.

- AC-64: Equity volume draft at `volumes/equity-volume-draft.md` ~80-110 KB / 6-8 chapters; passes `check_volume_citations.py` and `--check-document --strict`.
  - Positive Tests:
    - Draft size 80-110 KB (DEC-9 carryover from v3).
    - Every paragraph carries `**Source:**` evidence or `[Backing card](path#section)` with transitive resolution per DENS-001.
    - Symbolic formulas only; no NUM-001 / NUM-002.
    - The draft's section order matches the AC-63 outline order (consistency check).
    - `lint_cards.py --check-document volumes/equity-volume-draft.md --strict` exits 0.
    - `check_volume_citations.py volumes/equity-volume-draft.md` exits 0.
  - Negative Tests:
    - A paragraph with worked-example arithmetic ("DCF: FCF=$50M / k-g=10% → $1B") fires NUM-001 (DOC-strict) with exit 1.
    - A backing-card link to a card outside `.claude/knowledge/05_equity/` (without explicit cross-vertical Repo-touchpoint declaration) fires the relevant diagnostic.

- AC-65: Final cross-vertical Codex review focused on 05 boundaries with 04 / 06 / 07 / 08 / 09 / 10 / 11 / 14 / 15 / 01; verdict AGREE/COMPLETE-equivalent.
  - Positive Tests:
    - Review artifact at `.humanize/rlcr/<v4-loop-id>/round-N-codex-final-review.md` records verdict AGREE/COMPLETE or AGREE_WITH_CHANGES_APPLIED with all REQUIRED_CHANGES applied directly by Codex.
    - The review explicitly checks: future-05 deferral closure (the 33 references in 09 are now resolved), boundary discipline against 04 (M&A / dividend policy), 10 (behavioral overlays), 11 (portfolio risk decomposition vs. 05 security-level factor construction), 14 (tax / execution), 01 (econometric machinery).
    - All AC-50..AC-64 are recorded as closed at review time. (AC-66 is the manifest scaling smoke test that runs AFTER AC-65 closes, completing the v4 plan; it is not within AC-65's verification scope.)
  - Negative Tests:
    - Codex flags an unresolved future-05 reference in 09 → status reverts and a remediation round is queued.

- AC-66: Manifest scaling smoke test at ~112-114 cards; query set extended with `equity`, `valuation`, `DCF`, `multiples`, `dividend discount`, `Fama-French`, `value factor`, `momentum factor`, `implied cost of capital`, `Damodaran`; median latencies <50 ms.
  - Positive Tests:
    - `scripts/kb/smoke_manifest_scaling.py` requires `MIN_CARDS = 112` (or higher per actual count) and includes the new query terms.
    - All queries return their expected subcorpus hits with the encoding "05 required, 09 allowed" for cross-vertical terms (`Fama-French`, `value factor`, `momentum factor` MUST hit 05 and MAY hit 09 — both is correct, 05-only is correct, 09-only fails). 05-only terms (`DCF`, `multiples`, `dividend discount`, `implied cost of capital`, `Damodaran`) MUST hit 05.
    - Median latencies <50 ms; max <200 ms per DEC-14.
  - Negative Tests:
    - A query like `Damodaran` returning zero hits indicates indexing failure and triggers exit 1.
    - A `Fama-French` query that returns 09-only hits (no 05 hits) triggers exit 1 (indicates 05 extension batch did not index correctly).

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

The plan is fully realized when subcorpus 05 contains 24 deliverable-ready cards (19 CFA-core + 5 Damodaran-anchored extension cards) under `.claude/knowledge/05_equity/`, every card is dependency-clean and Codex-calibrated, the specialty SKILL `understanding-equity-valuation/SKILL.md` enumerates all 24 cards, the meta-router `navigating-cfa-kb/SKILL.md` and `.claude/knowledge/INDEX.md` are promoted to "five Codex-verified-complete verticals", an equity volume outline (6-8 chapters covering all 24 cards) and an equity volume draft (~88-100 KB, paragraph-level citation evidence, symbolic formulas only) exist and pass both `--check-outline` and the new `--check-outline-topological` flag, the final cross-vertical Codex review returns AGREE/COMPLETE on boundaries against 04 / 06 / 07 / 08 / 09 / 10 / 11 / 14 / 15 / 01 with all 33 future-05 deferral references in 09 verified resolved, the manifest-scaling smoke test passes at 114 cards with median latencies <50 ms, and the new `--check-outline-topological` flag is implemented with positive + negative pytest fixtures, reuses (not copy-pastes) the existing `check_deps` DAG parser and `check_outline` leaf walker, and is mandatory on the PM volume outline (regression-protecting Round-14's manual fix). The full deterministic gate stack including the bespoke runners and pytest exits 0; no additional ACs accumulate beyond AC-50..AC-66.

### Lower Bound (Minimum Acceptable Scope)

The plan is minimally satisfied when subcorpus 05 contains 22 deliverable-ready cards (17 CFA-core + 5 extension or 18 CFA-core + 4 extension), `_source_role_map.md` declares Damodaran as `primary-damodaran` for every 05 card with CFA Vol.4 supporting on the L1-core subset, both validators accept `primary-damodaran` and reject any 05 card declaring a different stance, the specialty SKILL exists and lists all cards, INDEX 05 row reads `complete / 22`, total-authored bumps to 112, the equity volume outline + draft exist and pass `--check-outline`, `--check-outline-topological`, and `--check-document --strict`, the new topological-check flag passes its 2 pytest fixtures AND its mandatory PM-outline regression test (per Round-14 closure protection), the final Codex review returns AGREE_WITH_CHANGES_APPLIED with at most 5 REQUIRED_CHANGES applied directly, and the manifest smoke test passes at 112 cards. Lower-bound explicitly accepts 22 cards (vs. upper-bound 24) and 4 extension cards (vs. upper-bound 5) but does NOT accept skipping any AC-50..AC-66 and does NOT accept skipping the PM-outline regression test in AC-55.

### Allowed Choices

- **Can use:**
  - The existing v3 plan template structure (AC-34..AC-49 mapping pattern) for AC-50..AC-66 numbering.
  - Damodaran chapters 1-30 as primary anchor for any 05 card (the audit confirms full extractability).
  - CFA Vol.4 Equity readings as supporting anchor for L1-core cards.
  - Existing diagram primitives from 09 (e.g., `factor-exposure-ladder`) ONLY when the 05 primitive registry explicitly cross-references and the registry-uniqueness check still passes.
  - The Round-14 BitLesson's proposed reuse of `check_deps` DAG parsing helper and `check_outline` leaf walker for the new topological check (refactor into shared helpers if both checks need them).
- **Cannot use:**
  - Any anchor other than Damodaran for 05 Primary raw source. Penman, Mas-Colell, Romer, Calamos, Hull, etc. are NOT authorized for 05.
  - Worked numerical examples in any card or volume paragraph (NUM-001 / NUM-002 enforced).
  - Multi-anchor primary stance enum extension beyond `primary-damodaran` for 05 (no `primary-aswath`, `primary-cfa-vol4`, etc.).
  - Behavioral / tax-arbitrage / M&A / continuous-time-econometric content in 05 cards (BOUNDARY-DISCIPLINE).
  - Parallel multi-vertical authoring within v4 (idea draft Alt-5 explicitly rejected).
  - New gate tooling beyond the AC-55 topological-check flag (the rest of v3's gate stack is reused unchanged).

> **Note on Deterministic Designs**: The draft and v3 precedent narrow most choices. The card count (target 24, band 22-24), source-stance (primary-damodaran only), card prefix (`eq-*`), volume size band (80-110 KB), gate-tooling reuse, AC numbering, and milestone structure are all fixed. The remaining genuinely-open choice is the depth of Fama-French implementation in extension cards (signals + ranking only, vs. signals + ranking + regression-estimation workflow) — see Pending User Decisions.

## Feasibility Hints and Suggestions

### Conceptual Approach

The plan replays the v3 mainline pipeline with substituted anchors and one infrastructure interleave:

```
M0  source-matrix authorization (AC-50)
    + source-role map (AC-51)
M1  dependency graph (AC-52)
    + diagram primitives (AC-53)
    + style guide (AC-54)
INF tooling interleave: --check-outline-topological flag (AC-55)
    [reuses check_deps + check_outline; lands here so it has 05's DAG to validate but lands before 05's outline]
M2  first batch + Codex calibration (AC-56 + AC-57)
    remaining CFA-core batches (AC-58)
    extension batch (AC-59)
    full gate closure (AC-60)
M3  specialty SKILL (AC-61)
    meta-router + INDEX promotion (AC-62)
    volume outline (AC-63)
    volume draft (AC-64)
M4  final cross-vertical Codex review (AC-65)
    manifest scaling smoke test (AC-66)
```

The four-batch card structure within M2 mirrors v3's 09 closure:

```
Batch 1 (5-7 cards, AC-56): valuation foundations [dependency-clean]
  - eq-intrinsic-value
  - eq-discount-rate-and-required-return-foundations
  - eq-dividend-discount-models
  - eq-payout-policy-and-growth  [valuation-input only; dividend-policy depth deferred to future-04]
  - eq-pe-and-relative-valuation
  - eq-pb-and-multiples-taxonomy
  - eq-equity-risk-premium-intuition

Batch 2 (6 cards, AC-58 part 1): valuation methodology
  - eq-dcf-mechanics
  - eq-fcfe-fcff-decomposition
  - eq-terminal-value-and-sensitivity
  - eq-comparable-company-analysis
  - eq-sum-of-parts-valuation
  - eq-cyclicality-and-cycle-adjustment

Batch 3 (6 cards, AC-58 part 2): measurement and L1-process
  - eq-implied-cost-of-capital-foundations  [moved from batch 1; depends on DDM + DCF mechanics]
  - eq-multiples-dispersion
  - eq-cross-sectional-multiples-distribution
  - eq-equity-cost-of-capital-estimation
  - eq-private-vs-public-equity-valuation-l1
  - eq-share-count-and-per-share-effects  [valuation-input only; buyback / dividend policy mechanics deferred to future-04]
  [Note: equity-style-classification moved into batch 4 extension batch as part of factor-score-grid context, since style is the empirical projection of the value/momentum/quality lattice.]

Batch 4 extension (4-5 cards, AC-59): security-level factor implementation
  - eq-fama-french-construction-at-security-level
  - eq-value-and-momentum-factor-scoring
  - eq-quality-and-low-vol-factor-scoring
  - eq-implied-cost-of-capital-from-market-prices
  - eq-industry-and-sector-factor-models  [optional 5th; also covers equity-style classification context]
```

The new `--check-outline-topological` flag's mechanism:

```
def check_outline_topological(outline_path, repo_root):
    leaves = _split_outline_leaves(outline_path)            # reuse from check_outline
    cards_by_position = {leaf.card: i for i, leaf in enumerate(leaves)}
    target_subcorpus = _infer_outline_subcorpus(leaves)
    dep_graph = _parse_dependency_order(target_subcorpus)   # reuse from check_deps
    diags = []
    for card, prereqs in dep_graph.items():
        if card not in cards_by_position:
            continue  # card not in this outline; defer to --check-outline
        for prereq in prereqs:
            if prereq not in cards_by_position:
                continue  # cross-subcorpus prereq; defer to boundary discipline
            if cards_by_position[prereq] > cards_by_position[card]:
                diags.append(Diagnostic(
                    "ERROR", outline_path, leaves[cards_by_position[card]].line,
                    "OUTLINE-003",
                    f"card `{card}` appears at outline position {cards_by_position[card]+1} "
                    f"but prerequisite `{prereq}` appears at later position {cards_by_position[prereq]+1}"
                ))
    return diags
```

### Relevant References

- `plans/cfa-quick-read-kb-plan-v3.md` — proven 16-AC template that v4 mirrors with substituted anchors
- `.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md` — source-role-map structure model for AC-51
- `.claude/knowledge/09_portfolio_management_and_asset_pricing/_dependency_order.md` — dependency-graph format for AC-52
- `.claude/knowledge/09_portfolio_management_and_asset_pricing/_diagram_primitives.md` — primitive-registry format for AC-53
- `.claude/knowledge/09_portfolio_management_and_asset_pricing/_style_guide.md` — style-guide structure for AC-54
- `scripts/kb/lint_cards.py` lines 115-130 (ALLOWED_SOURCE_STANCE) — AC-50 enum extension target
- `scripts/kb/lint_cards.py` lines 339-470 (`_check_frontmatter` FM006 chain) — AC-51 per-05 branch insertion target
- `scripts/kb/lint_cards.py` lines 1253-1326 (`check_deps`) — AC-55 DAG-parsing source
- `scripts/kb/lint_cards.py` lines 1615-1724 (`check_outline`) — AC-55 leaf-walking source
- `scripts/kb/build_manifest.py` lines 65-90 + 332-460 — AC-50 manifest-mirror enum + FM006 mirror
- `scripts/kb/tests/test_lint_cards.py` and `test_build_manifest.py` — fixture pattern for AC-50 / AC-51 / AC-55 tests
- `.humanize/bitlesson.md` lines 88-99 (`BL-20260505-volume-topological-order`) — AC-55 design rationale
- `volumes/cfa-quick-read-pm-volume-outline.md` and `volumes/pm-volume-draft.md` — AC-63 / AC-64 structural templates
- `_corpus_planning/05_source_matrix.md` — AC-50 extension target

## Dependencies and Sequence

### Milestones

1. **M0 — Source authorization and role mapping** (AC-50, AC-51)
   - Phase A: Add Damodaran row + extend CFA combined-PDF subcorpora cell + extend `ALLOWED_SOURCE_STANCE` enum + author the 4-fixture pytest pair (matrix probe + enum-acceptance pair + unknown-stance rejection mirror).
   - Phase B: Author `_source_role_map.md` declaring `primary-damodaran` for all 05 cards + add per-05-subcorpus FM006 branch in both validators + 1 negative pytest pair (bypass case).
2. **M1 — Planning artifacts** (AC-52, AC-53, AC-54)
   - Phase A: Author `_dependency_order.md` with 22-24 planned slots (first batch in graph form; remaining batches in prose-table form per v3 precedent).
   - Phase B: Author `_diagram_primitives.md` with 5-7 unique-named primitives (registry-unique across 06/07/08/09/05).
   - Phase C: Author `_style_guide.md` with `Extends: ../_style_guide_common.md` and 5+ named rules.
3. **INF — Topological-check tooling interleave** (AC-55)
   - Single phase: implement `--check-outline-topological` flag in `scripts/kb/lint_cards.py` with 2 pytest fixtures (positive + negative). Refactor `check_deps` DAG parser and `check_outline` leaf walker into reusable helpers if needed. Validate against the post-Round-14 PM outline as a regression test. Lands AFTER M1 (so 05's DAG exists) and BEFORE M3 (so 05's outline is gated).
4. **M2 — Card authoring** (AC-56, AC-57, AC-58, AC-59, AC-60)
   - Phase A: Author first batch (5-7 cards) and run Codex calibration (AC-57). Apply REQUIRED_CHANGES.
   - Phase B: Author batch 2 + batch 3 reaching 17-19 CFA-core cards.
   - Phase C: Author batch 4 extension reaching 22-24 total cards.
   - Phase D: Full deterministic-gate-stack closure (AC-60).
5. **M3 — Skill, INDEX, and volume deliverables** (AC-61, AC-62, AC-63, AC-64)
   - Phase A: Specialty SKILL.
   - Phase B: Meta-router and INDEX row update at task62b (row set to `complete / <N>`; total-authored bumped). Status-block "Codex-verified-complete" promotion is deferred to task66 (post-smoke-test).
   - Phase C: Volume outline (gated by AC-55 topological check).
   - Phase D: Volume draft.
6. **M4 — Final review and scaling** (AC-65, AC-66)
   - Phase A: Final cross-vertical Codex review with explicit verification of all 33 future-05 deferral references in 09.
   - Phase B: Manifest scaling smoke test extended with 05-aware queries.

Dependencies (relative, not temporal):
- AC-51 depends on AC-50 (cannot declare `primary-damodaran` before the enum accepts it).
- AC-52 / AC-53 / AC-54 depend on AC-51 (style guide and dependency graph reference the source-role map).
- AC-55 depends on AC-52 (the new flag needs a real DAG to validate).
- AC-56..AC-60 depend on AC-51..AC-54 (cards need source roles, dep graph, primitives, style guide).
- AC-57 depends on AC-56.
- AC-58 / AC-59 depend on AC-57.
- AC-60 depends on AC-58 + AC-59.
- AC-61 depends on AC-60.
- AC-62 depends on AC-61 (router promotion mirrors SKILL existence).
- AC-63 depends on AC-55 + AC-60 (outline is gated by topological check; cards must exist).
- AC-64 depends on AC-63 (draft inherits outline order).
- AC-65 depends on AC-64.
- AC-66 depends on AC-65.

## Task Breakdown

| Task ID | Description | Target AC | Tag (`coding`/`analyze`) | Depends On |
|---------|-------------|-----------|----------------------------|------------|
| task50a | Add Damodaran row + extend CFA combined-PDF `subcorpora` cell to include 05 in `_corpus_planning/05_source_matrix.md` | AC-50 | coding | - |
| task50b | Extend `ALLOWED_SOURCE_STANCE` in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` to include `primary-damodaran`; add module-level `DAMODARAN_PDF` constant | AC-50 | coding | task50a |
| task50c | Add 4 pytest fixtures (matrix CITE-012 probe; primary-damodaran positive linter; primary-damodaran positive manifest; unknown-stance negative pair) | AC-50 | coding | task50b |
| task51a | Author `.claude/knowledge/05_equity/_source_role_map.md` declaring all 22-24 planned `eq-*` cards with `Source Stance: primary-damodaran` and CFA Vol.4 page-span supporting citations | AC-51 | coding | task50c |
| task51b | Add per-05-subcorpus FM006 branch in both validators rejecting non-`primary-damodaran` stances on 05 cards; add 1 negative pytest fixture in each validator suite | AC-51 | coding | task51a |
| task52 | Author `.claude/knowledge/05_equity/_dependency_order.md` with 22-24 planned slots (first batch graph-form, rest prose-table) and explicit boundary notes against 04/09/10/11/14/15/01 | AC-52 | coding | task51b |
| task53 | Author `.claude/knowledge/05_equity/_diagram_primitives.md` with 5-7 unique-named ≤80-col primitives (`valuation-waterfall`, `dcf-bridge`, `multiples-map`, `factor-score-grid`, `implied-cost-of-capital-loop`); ensure registry-uniqueness | AC-53 | coding | task52 |
| task54 | Author `.claude/knowledge/05_equity/_style_guide.md` with `Extends: ../_style_guide_common.md`, SYMBOLIC-FORMULAS-ONLY / PROHIBITED-PATTERNS / SOURCE-ROLE-POLICY / BOUNDARY-DISCIPLINE / DIAGRAM-INTERPRETATION rules | AC-54 | coding | task53 |
| task55a | Implement `--check-outline-topological` flag in `scripts/kb/lint_cards.py`, reusing `check_deps` DAG parser and `check_outline` leaf walker (refactor to shared helpers if needed) | AC-55 | coding | task52 |
| task55b | Add 2 pytest fixtures for `--check-outline-topological` (positive: outline respects DAG; negative: card before prerequisite fires OUTLINE-003) | AC-55 | coding | task55a |
| task55c | Add a regression-test invocation of `--check-outline-topological` against the post-Round-14 PM volume outline (must exit 0) | AC-55 | coding | task55b |
| task56 | Author 5-7 first-batch CFA-core `eq-*` valuation foundation cards (intrinsic value, discount-rate-and-required-return-foundations, DDM, payout-and-growth, P/E, P/B, equity-risk-premium-intuition) under `.claude/knowledge/05_equity/`. eq-implied-cost-of-capital-foundations is moved to batch 3 because it depends on DDM + DCF mechanics. | AC-56 | coding | task51b, task54 |
| task57 | First-batch Codex calibration: invoke `/humanize:ask-codex` for AGREE/AGREE_WITH_CHANGES_APPLIED verdict; apply REQUIRED_CHANGES | AC-57 | analyze | task56 |
| task58a | Author batch 2: 6 cards (DCF mechanics, FCFE/FCFF, terminal value, comparable analysis, sum-of-parts, cyclicality) | AC-58 | coding | task57 |
| task58b | Author batch 3: 6 cards (implied-cost-foundations [moved from batch 1], multiples dispersion, cross-sectional, equity-cost-of-capital, private-vs-public, eq-share-count-and-per-share-effects [valuation-input only; buyback mechanics deferred to future-04]). Note: equity-style-classification moved to batch 4 extension. | AC-58 | coding | task58a |
| task59 | Author batch 4 extension: 4-5 Damodaran-anchored cards (FF construction, value/momentum scoring, quality/low-vol scoring, implied-cost-from-prices, optional industry/sector factors) | AC-59 | coding | task58b |
| task60 | Run full deterministic-gate stack: lint default + strict + deps + primitives + style + skills, build_manifest --quiet --retraction-check, check_source_matrix, pytest, bespoke runners — all exit 0 | AC-60 | coding | task59 |
| task61 | Author `.claude/skills/understanding-equity-valuation/SKILL.md` listing all 22-24 cards with boundary-routing | AC-61 | coding | task60 |
| task62a | Update `.claude/skills/navigating-cfa-kb/SKILL.md` 05 row + Skills map row | AC-62 | coding | task61 |
| task62b | Update `.claude/knowledge/INDEX.md` 05 row to `complete / <N>` and bump total-authored count (Status block "Codex-verified-complete" promotion deferred until AFTER task66 closes successfully) | AC-62 | coding | task62a |
| task63 | Author `volumes/cfa-quick-read-equity-volume-outline.md` with 6-8 chapters covering all 22-24 cards; verify both `--check-outline` and `--check-outline-topological` exit 0 | AC-63 | coding | task55c, task60, task62b |
| task64 | Author `volumes/equity-volume-draft.md` ~80-110 KB with paragraph-level citation evidence; verify `--check-document --strict` and `check_volume_citations.py` exit 0 | AC-64 | coding | task63 |
| task65 | Final cross-vertical Codex review focused on 04/06/07/08/09/10/11/14/15/01 boundaries; verify all 33 future-05 references in 09 are resolved; capture artifact at `.humanize/rlcr/<v4-loop-id>/round-N-codex-final-review.md`. Status-block promotion to "Five Codex-verified-complete verticals" is deferred to task66 (post-smoke-test). | AC-65 | analyze | task64 |
| task66 | Extend `scripts/kb/smoke_manifest_scaling.py` with 05 queries (equity, valuation, DCF, multiples, dividend discount, Fama-French, value factor, momentum factor, implied cost of capital, Damodaran); bump MIN_CARDS to 112+; verify median <50 ms. After smoke test passes, promote INDEX `Status` block to "Five Codex-verified-complete verticals". | AC-66 | coding | task65 |

## Claude-Codex Deliberation

### Agreements

- 05 Equity is the strongest single next pick: 33 future-05 references in 09 cards demand security-level factor implementation; Damodaran is on disk and audit-GOOD; pedagogy reuse from 09 is direct.
- `primary-damodaran` is the right stance for 05: a single primary anchor avoids the multi-anchor enum explosion that 02 Economics would impose; CFA Vol.4 stays as supporting only.
- The `--check-outline-topological` flag should land mid-plan (AC-55) between M1 (dependency graph exists) and M3 (volume outline is gated), not as an append-only AC-66 or as a separate v3.5 plan. This matches both the user's stated preference and Codex's recommendation.
- No multi-vertical parallel work; v4 is single-vertical (05) per the user's caveat in the draft and Codex's "ALTERNATIVE_DIRECTIONS Avoid multi-anchor expansion."
- AC-numbering picks up at AC-50; v4 carries 17 ACs (AC-50..AC-66).
- Boundary discipline: 04 (M&A / dividend / LBO), 10 (behavioral), 14 (tax / execution), 01 (econometrics), 15 (attribution / GIPS).
- The validator-extension work (enum + per-05 FM006 branch) is folded into AC-50 / AC-51 sub-criteria rather than a standalone AC, mirroring v3 Round 2's pattern.

### Resolved Disagreements

- **future-05 reference count (9 vs 10)**: Claude's draft said "9 future-05 deferral source cards." Codex grep confirmed 10 distinct 09 cards (including `pm-capm-and-sml.md`). RESOLVED: plan adopts Codex's count of 10 cards / 33 cumulative references.
- **Topological-check AC numbering**: Claude initially considered AC-66 (append-only). Codex recommended AC-55 (in execution order). RESOLVED: plan adopts AC-55 in execution order so the AC chain matches the dependency sequence.
- **Validator-extension scope**: Codex queried whether to make `primary-damodaran` enum extension a sub-AC or merge into AC-50. RESOLVED: the enum extension is a sub-criterion of AC-50 (matrix authorization, since matrix and validators must agree), with the per-05 FM006 branch as a sub-criterion of AC-51 (source-role map authoring).
- **AC-55 sequencing typo (Round-1 review)**: original plan said AC-55 lands "BEFORE AC-64" and required the equity-outline to pass `--check-outline-topological` as part of AC-55's positive tests. Codex Round-1 review caught two issues: (a) the outline AC is AC-63 not AC-64; (b) the equity-outline cannot exist when AC-55 is being verified. RESOLVED: AC-55 lands BEFORE AC-63; AC-55's positive tests use only synthetic fixtures + the post-Round-14 PM-outline regression test; AC-63 separately invokes `--check-outline-topological` as part of its own positive test.
- **AC-65/AC-66 sequencing contradiction (Round-1 review)**: original plan required AC-65 to verify "all AC-50..AC-66 closed" but AC-66 depends on AC-65. RESOLVED: AC-65 verifies AC-50..AC-64 closure only; AC-66 is the post-AC-65 manifest scaling smoke test that completes v4.
- **AC-56 first-batch dependency-cleanliness (Round-1 review)**: `eq-implied-cost-of-capital-foundations` depends on DDM + DCF mechanics (batch 2), violating first-batch-cleanliness. RESOLVED: moved to batch 3; replaced in batch 1 with `eq-discount-rate-and-required-return-foundations` (a cleaner first-batch root).
- **AC-58 batch-3 buyback mechanics (Round-1 review)**: `eq-share-issuance-and-buybacks-l1` conflicts with AC-52's deferral of buyback mechanics to future-04. RESOLVED: renamed to `eq-share-count-and-per-share-effects` and scoped to valuation-input only; buyback mechanics explicitly deferred to future-04.
- **AC-51 supporting-only bypass risk (Round-1 review)**: original AC-51 only added a `primary-cochrane` bypass fixture; v3 Rounds 9-10 history shows `supporting-only` is a recurring loophole. RESOLVED: AC-51 negative-test set extended to 3 fixtures (primary-cochrane, supporting-only, legacy practitioner) — all rejected on 05 cards.
- **AC-52 / AC-54 boundary explicitness (Round-1 review)**: 09 (upstream PM/factor-pricing) and 11 (portfolio risk decomposition) boundaries were implied but not enumerated. RESOLVED: BOUNDARY-DISCIPLINE now explicitly enumerates 09 and 11 with the 11 boundary clarification "05 covers security-level industry/sector classification and factor construction; 11 covers portfolio risk contribution and sector stress/risk reporting."
- **AC-66 cross-vertical query expectations (Round-1 review)**: query-hit assertions did not anticipate that `Fama-French` etc. correctly hit both 05 and 09. RESOLVED: AC-66 encodes "05 required, 09 allowed" for cross-vertical terms; added `Damodaran` as an explicit 05-only smoke query.

### Convergence Status

- Round 0 (Codex first-pass analysis): Codex returned 6 CORE_RISKS, 8 MISSING_REQUIREMENTS, 7 TECHNICAL_GAPS, 5 ALTERNATIVE_DIRECTIONS, 5 QUESTIONS_FOR_USER, 17 CANDIDATE_CRITERIA. Claude absorbed all into plan v1.
- Round 1 (Codex reasonability review of plan v1): Codex returned 6 AGREE / 4 DISAGREE / 7 REQUIRED_CHANGES / 4 OPTIONAL_IMPROVEMENTS / 1 UNRESOLVED. All 7 REQUIRED_CHANGES applied; all 4 OPTIONAL_IMPROVEMENTS applied. UNRESOLVED maps to existing DEC-1.
- Round 2 (Codex re-review of post-Round-1 plan): Codex returned 7 AGREE / 3 DISAGREE / 3 REQUIRED_CHANGES / 2 OPTIONAL_IMPROVEMENTS / 1 UNRESOLVED. The 3 REQUIRED_CHANGES (card-count arithmetic in batch 3, INDEX promotion sequencing inconsistency, missing Damodaran in task66) all applied. 1 OPTIONAL_IMPROVEMENT (`eq-payout-policy-and-growth` valuation-input-only scoping) applied. The other OPTIONAL_IMPROVEMENT (relabel original-design-draft appendix as non-normative) is non-blocking and a draft-format property; treating as deferred. UNRESOLVED maps to existing DEC-1.
- Round 3 (Codex final convergence check): Codex returned 1 AGREE / 1 DISAGREE / 2 REQUIRED_CHANGES / 1 OPTIONAL_IMPROVEMENT / 1 UNRESOLVED. The 2 REQUIRED_CHANGES (AC-59 cardinality `4-6`→`4-5` and Milestones residual "post-AC-65" status-block phrasing) both applied. UNRESOLVED maps to existing DEC-1.
- Final Status: **converged**. All Codex-flagged REQUIRED_CHANGES across 3 rounds are applied. The single carry-over is DEC-1 (Fama-French regression-estimation depth) which is documented as PENDING with a clear default; this is a substantive content decision, not a plan-coherence defect. Max convergence rounds (3) reached with the only residual being a single user-facing decision.

## Pending User Decisions

- DEC-1: Depth of Fama-French implementation in extension cards.
  - Claude Position: Signals + ranking + scoring intuition only; defer Fama-MacBeth regression-estimation workflow and continuous-time econometrics to future-01 (Quantitative Methods).
  - Codex Position: N/A - open question (Codex's QUESTIONS_FOR_USER #5 raised this without a recommendation).
  - Tradeoff Summary: Including regression-estimation expands extension scope by 1-2 cards and requires a second extension-anchor (since Damodaran covers signal construction more than regression-estimation methodology) — risks scope creep and may demand sourcing a quant-equity textbook. Excluding it keeps 05 tight at 22-24 cards but leaves Fama-MacBeth machinery as a future-01 deferral. Recommendation: exclude from 05 (signals + ranking only); add explicit `Out of scope: Fama-MacBeth regression / continuous-time econometrics — deferred to future-01` clauses in the relevant `eq-*` cards.
  - Decision Status: PENDING

## Implementation Notes

### Code Style Requirements

- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", or similar workflow markers.
- These terms are for plan documentation only, not for the resulting codebase or knowledge cards.
- Use descriptive, domain-appropriate naming in code (e.g., `_check_outline_topological_order`, `OUTLINE_003_DIAGNOSTIC`) rather than `task55a_handler` or similar.
- Card frontmatter and body prose must not reference the plan's task IDs or AC labels.
- The `--check-outline-topological` flag's diagnostic message must name the violating card and the prerequisite that appears later, not the AC that gates the check.

## Output File Convention

This template is used to produce the main output file (`plans/cfa-quick-read-kb-plan-v4.md`).

### Translated Language Variant

`alternative_plan_language` resolved to empty in the merged Humanize config; no translated variant is generated for this plan.

--- Original Design Draft Start ---

# Subcorpus 05 Equity Closes 09 Future-05 Deferral

## Original Idea

Subcorpus 09 (Portfolio Management & Asset Pricing) just shipped as the fourth Codex-verified-complete vertical of the CFA Quick-Read Series (Rounds 0-15 of the v3 plan; commits 0507d7e..36db360 plus the Round-14 BitLesson on volume-topological-order). 13 topics remain unauthored. Pick the next subcorpus to author. The complete option space (with source readiness and effort estimates) is below; brainstorm with me and converge on a single recommendation.

CURRENT STATE
- Complete (4 verticals, 90 cards): 06 Fixed Income & Credit (22), 07 Derivatives & Volatility (20), 08 Convertible Bonds (24), 09 Portfolio Management & Asset Pricing (24).
- Empty (13 topics): 01 Quantitative Methods, 02 Economics, 03 Financial Reporting & Analysis, 04 Corporate Finance, 05 Equity, 10 Behavioral Finance, 11 Risk Management, 12 Alternative Investments, 13 Wealth & Institutional, 14 Microstructure & Trading, 15 Performance & Attribution, 16 ESG, 17 Cross-cutting.

SOURCE READINESS (on-disk PDFs already in or ready for source-matrix):
- READY (sources on disk): 02 Economics (Mas-Colell 108 MB, Romer, Hart, Cochrane Fiscal, Mas-Colell General Equilibrium), 03 FRA (Penman 10 MB), 05 Equity (Damodaran 30 MB), 10 Behavioral (Shleifer 2.4 MB, Gennaioli 2.8 MB), 11 Risk Mgmt (McNeil/Frey/Embrechts 8.7 MB; Crepey/Bielecki/Brigo shared with 06).
- PARTIAL: 01 Quant Methods (Glasserman on-disk but advanced; needs intro-level anchor).
- NEEDS SOURCING: 04 Corporate Finance, 12 Alt, 13 Wealth, 14 Microstructure, 15 Attribution, 16 ESG.

V3 PLAN'S DEFERRED FUTURE-XX TAGS (09 deferred these to specific other subcorpora):
- future-05 (equity factor implementation) -> 05 Equity
- future-11 (VaR / stress / generic risk metrics) -> 11 Risk Management
- future-13 (private wealth IPS detail) -> 13 Wealth & Institutional
- future-15 (performance attribution / GIPS) -> 15 Performance & Attribution

EFFORT ESTIMATES (one full vertical = 09 profile = ~15 rounds: 4 mainline batches + 5-6 review-fix cycles + finalize):
- 12-15 rounds: 10 Behavioral Finance (narrower scope, two anchors).
- 15-18 rounds: 02 Economics, 03 FRA, 05 Equity, 11 Risk Management.
- 18-22 rounds: 01 Quant Methods (advanced anchor + missing intro), 04 Corporate Finance (sourcing delay).
- 20-30+ rounds: 12, 13, 14, 15, 16 (full research/sourcing).

QUEUED INFRASTRUCTURE DEBT (orthogonal to picking the next subcorpus):
1. --check-outline-topological automation -- Round-14 BitLesson BL-20260505-volume-topological-order proposes a flag that parses _dependency_order.md, builds the prerequisite DAG, and rejects any volume outline whose card order violates topology. Would catch the kind of defect Codex Round-13 caught manually. Effort: 1-2 rounds.
2. Per-subcorpus style-guide consolidation lift -- when >=3 verticals shipped, factor common rules into _style_guide_common.md. STATUS.md flagged. Not blocking but tidying. Effort: 1-2 rounds.
3. Quarterly PDF audit cron (STATUS.md notes file-rot detection). Effort: 1 round.

DIMENSIONS TO BRAINSTORM
- Strategic ordering: should the next vertical be a foundational L1-core topic (02/03/05) that anchors everything, or a future-XX-resolving topic (05/11/13/15) that closes 09's deferrals first?
- Pedagogy reuse: 09 produced a multifactor pricing extension that 05 will specialize. Does authoring 05 next maximize reuse?
- Risk: source size (Mas-Colell 108 MB) vs scope clarity (10 Behavioral is narrower); which risk profile fits the next round best?
- Infrastructure interleave: should Round-14 BitLesson's --check-outline-topological automation land BEFORE the next vertical (so it catches defects during authoring rather than at review) -- or AFTER (so we ship the topic first and tooling improves later)?
- Parallelism: can multiple shorter verticals run in parallel (e.g. 03 FRA + 10 Behavioral) under one continuation plan, or does each vertical need its own focused plan?

ASK CODEX
- Among 02 / 03 / 05 / 10 / 11, what's the strongest single next pick (with reasoning)?
- Should infrastructure debt #1 (--check-outline-topological) be sequenced BEFORE the next subcorpus authoring (catches the next round's defects during draft) or AFTER (ships topic first, tooling later)?
- Are there reasons to prefer a future-XX-resolving subcorpus (5, 11, 13, 15) over an unconstrained one (02, 03, 10)? E.g., would the deferral-debt accumulate awkwardly if 05/11 wait until subcorpora 5+?
- Output preference: I'm looking for ONE concrete next step (subcorpus + plan version vN+1 = v4) plus one optional infrastructure-debt round to interleave. Avoid scope creep into multi-subcorpus parallel plans unless the case is genuinely strong.

## Primary Direction: Pedagogy-Reuse via 05 Equity

### Rationale

09 produced a multifactor pricing extension (Cochrane-anchored) that 05's future-05 factor implementation (Fama-French, industry-factor models) will specialize. Author 05 next to maximize intellectual reuse and close 09's future-05 deferral, which is by far the largest deferral debt accumulated in 09's deliverable surface.

### Approach Summary

Author Subcorpus 05 (Equity) as the fifth complete vertical following the proven 06→07→08→09 single-vertical pipeline under a new continuation plan v4 (AC-50..AC-65 picking up where AC-49 closed). Anchor on `Damodaran_Investment_Valuation_4ed.pdf` (1356 pages, audit-GOOD at 1639.6 chars/page — higher density than Hull, comparable to Cochrane's 1575.4) as the primary depth anchor, with CFA L1 Vol.4 Equity readings as the L1-core foundation. Deliver 22-24 cards split into four dependency-clean batches mirroring 09's topology:

- **Batch 1 (7 cards)**: CFA L1 core fundamentals — intrinsic value, dividend models, payout policy, growth models, P/E and other multiples, PEG ratio, relative valuation.
- **Batch 2 (6 cards)**: Process / methodology — comparable-company analysis, sum-of-parts, DCF mechanics, valuation adjustments.
- **Batch 3 (6 cards)**: Measurement / extensions — free-cash-flow decomposition, terminal-value sensitivity, multiples dispersion, cyclicality.
- **Batch 4 (5 cards, extension)**: Damodaran-anchored security-level factor implementation — multifactor equity-risk estimation, Fama-French construction at the security level, value / momentum / quality / size / low-vol factor scores, implied cost-of-capital from market prices. These cards directly specialize 09's `pm-multifactor-asset-pricing-intuition.md`, `pm-anomalies-and-cross-sectional-pricing.md`, and `pm-factor-models-intuition.md`.

Reuse all M0 cross-vertical infrastructure unchanged: shared `_style_guide_common.md`, source-matrix structure, linter gates, manifest builder, outline-coverage validation, manifest-scaling smoke test. Add zero new diagnostic codes. Style-guide inheritance: `_style_guide.md` extends common guide with 05-specific rules (SYMBOLIC-FORMULAS-ONLY for valuation multiples; PROHIBITED-PATTERNS for DCF worked examples; BOUNDARY-DISCIPLINE deferring buyback mechanics to 04, dividend-policy depth to 04, and tax-arbitrage spreads to 14). Diagram primitives: reuse `factor-exposure-ladder` from 09; introduce `valuation-waterfall` (DDM → terminal value → present value) and `comparable-multiples-sensitivity`.

Effort estimate: 15-18 rounds (M0 source-matrix + role map; M1 dependency / primitives / style guide; M2 four batches with Codex calibration after the first; M3 SKILL + INDEX promotion; M4 outline + draft + final review). Plan v4 is mechanically derivable from v3 (substitute Damodaran for Cochrane / Pedersen, rename card prefix to `eq-*`).

### Objective Evidence

- 33 cumulative future-05 references across 10 distinct 09 cards: `pm-multifactor-asset-pricing-intuition.md` (Cochrane extension), `pm-anomalies-and-cross-sectional-pricing.md` (Pedersen extension; 5 occurrences), `pm-factor-models-intuition.md`, `pm-beta-and-factor-exposure.md`, `pm-active-vs-passive-decision.md`, `pm-active-management-and-alpha.md`, `pm-market-efficiency-core.md`, `pm-capital-market-line.md`, `pm-diversification-and-correlation.md`. By far the largest deferral debt in 09's deliverable surface (vs. 9 future-10, 4 future-11, ~3 future-13/15).
- Damodaran primary anchor on disk: `/home/jakeshea/CFA_reading/05_Equity/Damodaran_Investment_Valuation_4ed.pdf` — 1356 pages, audit-GOOD at 1639.6 chars/page (single-anchor depth; no multi-anchor enum explosion).
- CFA Vol.4 Equity already authorized in `_corpus_planning/05_source_matrix.md`: combined-PDF row's `subcorpora` cell is the precedent for AC-34-style extension from `06,07,08,09` to `06,07,08,09,05`.
- Empty target directory ready: `.claude/knowledge/05_equity/`.
- Architectural template proven 4×: 06 (22 cards), 07 (20 cards), 08 (24 cards), 09 (24 cards) all used the same four-batch dependency-clean structure; 05 estimate of 22-24 cards lands inside that band.
- Card-count reasoning by analogy: Damodaran depth (1356 pp) is 26% larger than 09's combined Cochrane (553) + Pedersen (369) anchors, suggesting card count comparable to or slightly above 09.
- Plan v3 explicit deferral: `plans/cfa-quick-read-kb-plan-v3.md` notes "a subsequent plan covers verticals 05, 02, 03 etc." — v4 framework is anticipated.
- Cross-link discipline already exercised: 09's `pm-beta-and-factor-exposure.md` and `pm-capm-and-sml.md` already point at 06 (`fi-credit-spread-machinery.md`, `fi-duration-and-convexity.md`) and 07 (`deriv-greeks-overview.md`, `deriv-delta-and-hedging.md`); 05's cards will replicate the cross-vertical Repo touchpoints pattern.

### Known Risks

- Boundary temptation: Damodaran chapters 20+ cover M&A, spinoffs, leveraged buyouts that legally belong in 04 Corporate Finance. Mitigation: BOUNDARY-DISCIPLINE in `_style_guide.md` per 09's precedent; explicit defer markers in `_dependency_order.md` and `Out of scope:` frontmatter.
- Multiples-vs-DCF tension: Damodaran covers both. Risk of cards drifting into worked spreadsheet examples (forbidden by NUM-001 / NUM-002). Mitigation: symbolic formulas only — multiples as ratios without numeric instantiation.
- Fama-French implementation depth: the jump from 09 theory (high-B/M = value) to 05 practice (Fama-MacBeth cross-sectional regression, factor orthogonalization) is significant. Risk: insufficient depth vs. encyclopedic sprawl. Mitigation: anchor extension cards on Damodaran chapters 12-14; reference Cochrane Pt.II only in "Escalate to Raw When".
- v4 plan does not yet exist: this idea must be turned into a v4 plan via `/humanize:gen-plan` before any AC-50+ task can run. Mechanical from v3 template but a mandatory prep step.
- Latent 09 infrastructure bugs: 05 is the first vertical to reuse the full 09 stack (style guide + diagram registry + skill routing + FM006 chain) without modification. If any latent defect exists in 09's tooling, it surfaces during 05 authoring.

## Alternative Directions Considered

### Alt-1: Boundary-Disambiguation via 11 Risk Management

- Gist: Author 11 next, anchored on McNeil/Frey/Embrechts QRM (721 pp, on disk) plus an extension of Crepey/Bielecki/Brigo's `subcorpora` cell from `06` to `06, 11`. Closes 09's future-11 deferrals (4 explicit references) and pins the 06↔11 boundary (06 retains single-counterparty CVA/DVA; 11 adds portfolio-level aggregation, coherent risk measures, VaR / expected-shortfall, stress testing). 18-24 cards in 15-18 rounds.
- Objective Evidence:
  - 4 explicit future-11 deferrals in 09 cards: `pm-return-and-risk-fundamentals.md`, `pm-systematic-vs-idiosyncratic-risk.md`, `pm-tracking-error-and-active-risk.md`, `pm-efficient-markets-and-anomalies.md` (limits-to-arbitrage tail).
  - 06 boundary precedent in `_style_guide.md` (DEC-12 RESOLVED): "cede portfolio-level / regulatory / governance framing to 11."
  - QRM source on disk: `/home/jakeshea/CFA_reading/11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf` (8.3 MB, 721 pp).
  - Crepey row in `_corpus_planning/05_source_matrix.md` ready for `subcorpora` extension (analogous to AC-34 CFA Vol.6 extension).
- Why not primary: 11's deferral debt (4 future-11 references) is much smaller than 05's (33 future-05 references); the pedagogy-reuse argument for 05 is stronger. QRM also carries reframing risk (academic rigor vs. L1 practitioner depth) that Damodaran does not.

### Alt-2: Confidence-Compound via 10 Behavioral Finance

- Gist: Pick the narrowest scope (Shleifer + Gennaioli, ~490 pp combined, ~5 MB total) to validate the post-09 round profile and refresh the v3→v4 plan template with a tighter cycle (12-15 rounds vs. 15-18) before tackling a heavier topic. Closes 9 future-10 deferrals from 09. 14-18 cards.
- Objective Evidence:
  - 9 explicit future-10 deferral statements in 09 cards: `pm-risk-tolerance-and-objectives.md`, `pm-investment-policy-statement.md`, `pm-market-efficiency-core.md`, `pm-efficient-markets-and-anomalies.md`, `pm-multifactor-asset-pricing-intuition.md`, `pm-investor-types.md`, `pm-anomalies-and-cross-sectional-pricing.md`.
  - Two on-disk PDFs: `Shleifer_2000_Inefficient_Markets.pdf` (2.3 MB, 225 pp) and `Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf` (2.8 MB, 265 pp).
  - 45% lighter source footprint than 09 (490 pp vs. 922 pp).
- Why not primary: 10's deferral debt (9 future-10 references) is meaningful but smaller than 05's (33 future-05 references). Velocity gain (3-6 fewer rounds) doesn't outweigh the pedagogy-reuse loss from leaving 09's freshest extension content idle while authoring an unrelated topic. 10 makes a strong "pick after 05" candidate.

### Alt-3: L1-Bedrock via 02 Economics

- Gist: Author 02 first as the L1 vocabulary substrate (utility, equilibrium, business cycles, monetary / fiscal) that 04 / 05 / 13 all borrow from. Multi-anchor depth (Mas-Colell + Romer + Hart + Cochrane Fiscal + Mas-Colell General Equilibrium) extends the source-role policy from 09's 4 stance values to 6+. 18-24 cards.
- Objective Evidence:
  - 5 PDFs on disk at `/home/jakeshea/CFA_reading/02_Economics/` (126 MB total).
  - Mas-Colell at 104 MB flagged as audit-timeout risk per BL-20260504 Round-17 lesson; current `audit_pdf_quality.py` timeout = 60 s/command.
  - Round-17 escape converts timeout to ERR row (no traceback) — soft mitigation, not a fix.
- Why not primary: No direct deferrals from 09 (zero future-02 references). Five-anchor enum extension doubles FM006 test surface (linter rule scaling cost). Mas-Colell timeout risk is real (104 MB vs. 13 MB next-largest 09 source). Confidence is `medium` rather than `high`. The L1-bedrock argument is theoretical; nothing in the existing 4 verticals has actually re-defined econ terms ad hoc, so the pre-empt-duplication motive is speculative.

### Alt-4: Tooling-First Interleave

- Gist: Spend 1-2 rounds first on the Round-14 BitLesson's proposed `--check-outline-topological` flag in `scripts/kb/lint_cards.py`. Reuses existing DAG-parsing logic from `--check-deps` (102 LOC at lines 1253-1326) and outline-walking logic from `--check-outline` (110 LOC at lines 1615-1724); estimated ~80-120 new LOC plus pos/neg test fixtures. Pays compound interest across 5-13 future verticals.
- Objective Evidence:
  - BL-20260505-volume-topological-order at `.humanize/bitlesson.md` lines 88-99 explicitly proposes the flag and its mechanism.
  - DAG-parsing precedent in `scripts/kb/lint_cards.py:1253-1326` (`check_deps`).
  - Outline-walking precedent in `scripts/kb/lint_cards.py:1615-1724` (`check_outline`).
  - Concrete trigger case from Round 14: `pm-systematic-vs-idiosyncratic-risk.md` at §1.4 before its prerequisite `pm-beta-and-factor-exposure.md` at §2.4 — the exact defect a topological check would catch.
- Why not primary: This is an interleave candidate, not a subcorpus pick — it does not satisfy the user's "ONE concrete next step (subcorpus + plan v4)" output preference on its own. Folded into the Synthesis Notes as the recommended 1-round interleave between 05's M1 (dependency graph) and M3 (volume outline).

### Alt-5: Parallel-Twin Sprint via 03 FRA + 10 Behavioral

- Gist: Run 03 (Penman, ~10 MB) and 10 (Shleifer + Gennaioli, ~5 MB) simultaneously under one v4 plan with two AC tracks (AC-50..AC-65 for 03, AC-60..AC-75 for 10, with AC-50..AC-59 as M0 shared infrastructure). Compresses calendar time at the cost of context-switching tax across rounds.
- Objective Evidence:
  - Source matrix and gates are subcorpus-agnostic — no tooling change required.
  - Both PDFs on disk (Penman 10 MB, Shleifer + Gennaioli 5 MB combined).
  - exploratory, no concrete precedent — v2 / v3 plans were strictly single-vertical; RLCR loop infrastructure has single-mainline architecture; goal tracker has one "Ultimate Goal" / one "Target AC" column per round.
- Why not primary: The user's prompt explicitly warns "avoid scope creep into multi-subcorpus parallel plans unless the case is genuinely strong" and the case here is `low` confidence with no precedent. Process / governance ambiguity (which track's closure blocks plan closure?) is a genuine risk. The conservative single-vertical alternative (sequence 05 then 10) accepts modest calendar slowdown for the proven pattern.

## Synthesis Notes

The strongest single recommendation is **05 Equity as the fifth vertical under a new continuation plan v4**, with **the Round-14 `--check-outline-topological` flag (Alt-4) interleaved as a 1-round insertion between v4's M1 (dependency graph + diagram primitives + style guide) and M3 (volume outline + draft)**. This sequencing has the topological check land *after* 05's `_dependency_order.md` is authored (so it has a real DAG to validate against) but *before* 05's volume outline is committed (so the check protects the outline from the kind of Round-13-style defect Codex caught manually in 09).

Elements from the alternatives that could fold back if the user prefers a different primary:

- **From Alt-1 (11 Risk Management)**: if the user prefers boundary-disambiguation over pedagogy-reuse, swap 05 for 11. Same plan-v4 mechanics; the future-11 deferrals are smaller (4 vs. 33) but the 06↔11 boundary clarification would prevent ambiguity when subsequent verticals reference both.
- **From Alt-2 (10 Behavioral)**: if the user prefers velocity over depth, swap 05 for 10. 12-15 rounds vs. 15-18; refreshes the v3→v4 plan template under a tighter cycle. After 10 closes, 05 becomes the natural sixth vertical with the topological-check tooling already battle-tested.
- **From Alt-3 (02 Economics)**: keep on the queue as the post-05 candidate for L1-bedrock substrate — but only after running a Mas-Colell audit dry-run to confirm the 104 MB file extracts within the 60 s timeout. If audit ERRs, escalate to an infra-debt round to add streaming-parse fallback to `tools/audit_pdf_quality.py`.
- **From Alt-4 (Tooling-First)**: this is the recommended interleave; if the user prefers tooling-first, run it as a standalone v3.5 maintenance plan (1-2 rounds) before v4 begins.
- **From Alt-5 (Parallel-Twin)**: explicitly rejected for v4 per the user's caveat. Reconsider only if 5+ single-vertical plans land successfully and the calendar pressure justifies process risk.

The `/humanize:gen-plan` step that follows should consume this draft and emit a v4 plan file with: (a) AC-50..AC-65 covering the 05 vertical's M0-M4 milestones, (b) AC-66 covering the `--check-outline-topological` interleave as a single-round infra task, (c) explicit cross-references to the 9 future-05 deferral source cards in 09 so the v4 plan's mainline contract closes the documented debt.

--- Original Design Draft End ---
