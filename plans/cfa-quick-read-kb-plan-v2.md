# CFA Quick-Read Series Continuation — Subcorpora 06 + 07 + Cross-Vertical Infrastructure

## Goal Description

Replicate the proven subcorpus-08 (Convertible Bonds) methodology across two
new topic areas — subcorpus 06 (Fixed Income & Credit) and subcorpus 07
(Derivatives & Volatility) — and lift the cross-vertical infrastructure
(shared style guide, multi-vertical source matrix, cross-subcorpus link gate,
outline-coverage gate, documented-rule audit) from per-topic to repo-wide.
Then audit subcorpus 08 for cross-link opportunities into 06/07 without
weakening its existing AC-13 closure, and profile manifest scaling at the
multi-vertical scale.

The starting point is a verified subcorpus-08 closure: 24 cards, outline,
volume draft, 9 deterministic gates passing, 41 diagnostic codes, 80-case
fixture suite, 6 pytest entry points. The methodology is mature; this plan
extends its reach.

The continuation deliberately stops at two new verticals plus shared
infrastructure. At the proven per-vertical rate (≈4 build rounds + ≈19
defensive RLCR rounds for subcorpus 08), three verticals would exceed a
single continuation cycle. A subsequent plan covers verticals 05, 02, 03 etc.

The methodology also inherits two BitLessons from subcorpus 08:
`BL-20260504-marker-resolution-check` (every marker check resolves its
target) and `BL-20260504-manifest-source-sha256-defect` (every gate enforces
the contract's universal quantifier; one layer cannot rely on another
running). These are reapplied — and extended where new patterns surface — in
every new gate-tooling round.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative
tests for deterministic verification. Numbering continues from the original
subcorpus-08 plan (AC-1..AC-13 are closed and remain closed).

### Cross-vertical infrastructure (must precede any new-vertical authoring)

- AC-14: `_corpus_planning/05_source_matrix.md` is restructured for
  multi-vertical use. The header is renamed, the preamble documents which
  rows belong to which subcorpora, and the matrix carries a new column
  `subcorpora` listing every subcorpus number that may cite the row.
  - Positive Tests:
    - `python scripts/kb/check_source_matrix.py` exits 0 with the
      restructured header.
    - Every row that subcorpus 08 cited carries `08` in `subcorpora` and
      every row from the original matrix is preserved with its current
      SHA256, audit_rating, quotable, and primary_or_supporting fields
      intact.
    - A row added for a 06-only PDF carries `06` in `subcorpora`; a row
      shared by 06 and 07 (e.g. Hull) carries both numbers.
  - Negative Tests:
    - A card under `08_convertible_bonds/` citing a row whose `subcorpora`
      omits `08` is rejected by `lint_cards.py` with a new diagnostic
      `CITE-012` ("subcorpus not authorized to cite this source").
    - A row whose `subcorpora` field is empty or contains values outside
      the 17-area enum is rejected by `check_source_matrix.py` with exit 1.

- AC-15: A shared style guide at
  `.claude/knowledge/_style_guide_common.md` carries the cross-cutting rules
  extracted from `08_convertible_bonds/_style_guide.md`. Per-topic style
  guides MUST extend the shared guide via an `Extends:` declaration in
  their preamble; per-topic content is restricted to topic-specific
  overrides and additions. Inheritance enforcement is **structured**: the
  shared guide assigns a stable `Rule ID:` to every cross-cutting rule
  (e.g. `RULE-CITE-TAIL`, `RULE-ASCII-ONLY`); per-topic guides declare
  overrides via an explicit `## Overrides` table mapping the shared rule
  ID to the override text and rationale. Free-form per-topic prose is
  preserved as additive content but is not subject to conflict checks.
  - Positive Tests:
    - `python scripts/kb/lint_cards.py --check-style-guide` exits 0 with
      the shared guide present and `08_convertible_bonds/_style_guide.md`
      declaring `Extends: ../_style_guide_common.md`.
    - Every shared `Rule ID:` either appears in a per-topic Overrides
      table with non-empty rationale, or is silently inherited
      (no-override default).
  - Negative Tests:
    - A per-topic style guide that omits the `Extends:` declaration is
      rejected by `--check-style-guide` with new diagnostic `STYLE-002`.
    - A per-topic Overrides table referencing a `Rule ID:` not declared
      in the shared guide is rejected with new diagnostic `STYLE-003`
      ("unknown shared rule ID in override").
    - A per-topic Overrides row whose rationale field is empty is
      rejected with `STYLE-003`.

- AC-16: `scripts/kb/check_volume_citations.py` resolves anchored
  relative-path links across subcorpus directories. A volume draft
  paragraph linking to `(./_card.md#section)` resolves within the draft's
  directory; a link to `(../.claude/knowledge/06_fixed_income_and_credit/<card>.md#section)`
  resolves to the target file in another subcorpus.
  - Positive Tests:
    - A regression fixture with a volume-draft paragraph linking to a
      cross-subcorpus card is accepted when the target file, heading anchor,
      and target-section `**Source:**` marker all resolve.
    - The existing subcorpus-08 volume draft continues to pass
      `check_volume_citations.py` and `lint_cards.py --check-document`.
  - Negative Tests:
    - A volume-draft paragraph linking to a non-existent cross-subcorpus
      card path is rejected with the same "lacks resolvable citation"
      diagnostic as same-directory links.
    - A cross-subcorpus link whose target heading does not exist is
      rejected.
    - A cross-subcorpus link whose target section lacks `**Source:**` is
      rejected (transitive-evidence rule from Round 9).

- AC-17: A new gate `lint_cards.py --check-outline <outline-path>`
  validates volume-outline coverage: every leaf section in the outline
  must map to at least one existing card by relative path, and every card
  in the outline's target subcorpus appears in at least one outline leaf
  OR is documented as appendix/reference-only.
  - Positive Tests:
    - Subcorpus 08's `volumes/cfa-quick-read-cb-volume-outline.md` passes
      `--check-outline` (every leaf maps to ≥1 card; every 08 card is
      reachable).
    - A new 06 outline whose leaves all map to authored 06 cards passes.
  - Negative Tests:
    - An outline leaf whose backing card path does not exist is rejected
      with new diagnostic `OUTLINE-001`.
    - A card in the target subcorpus not referenced by any outline leaf
      and not flagged appendix-only is rejected with new diagnostic
      `OUTLINE-002` ("orphan card relative to outline").

- AC-18: A documented-rule registry at `_corpus_planning/06_rule_registry.md`
  catalogs every project rule that has been promoted from prose to a
  machine-checkable contract. The registry is the **machine-checkable
  source of truth**; full prose coverage of `_style_guide_common.md` /
  per-topic guides / `SKILL.md` / `CLAUDE.md` remains a human-review
  responsibility (the registry only verifies its OWN consistency, not the
  prose's completeness). Each registry row records: stable rule ID
  (matching the `_style_guide_common.md` `Rule ID:` for shared rules),
  source-doc location (path + heading), enforcement status (`automatic`
  with diagnostic code, or `human-review-only` with rationale),
  last-audit round. After AC-18 closes, the registry is audited at every
  Codex AGREE/COMPLETE closure round and once per RLCR review-phase round;
  a review-phase audit may record "no rule changes" if no documented rule
  changed.
  - Positive Tests:
    - `python scripts/kb/check_rule_registry.py` exits 0 with a
      well-formed registry; every `automatic` row's diagnostic code
      exists in `lint_cards.py` (resolved by grepping
      `Diagnostic("ERROR", ..., "<code>"`).
    - Every shared rule with a `Rule ID:` in `_style_guide_common.md`
      has a corresponding registry row.
    - Re-running after Round 22's CITE-011 + PRIM-006 additions shows
      both codes already appear in the registry's history.
  - Negative Tests:
    - A registry row whose `automatic` enforcement names a diagnostic
      code not present in `lint_cards.py` is rejected.
    - A `Rule ID:` declared in `_style_guide_common.md` but missing from
      the registry is rejected (shared-rule coverage required; per-topic
      prose-only rules are NOT required in the registry).
    - A `human-review-only` row whose rationale field is empty is
      rejected.

- AC-19: Volume-length threshold codified. The threshold is 200 KB OR 12
  chapters. Threshold check is implemented in `check_volume_citations.py`
  as a warning at 80% of either limit and an error at 100% of either
  limit. These values are AC-19's hard contract.
  - Positive Tests:
    - Subcorpus 08's `volumes/cb-volume-draft.md` (≈120 KB / 6 chapters)
      passes the 200 KB / 12 chapter threshold check.
    - A draft sized at 80-99% of the chosen threshold passes with one
      warning.
  - Negative Tests:
    - A draft above the chosen size threshold is rejected with new
      diagnostic `VOL-001` ("volume exceeds size threshold; split
      required").
    - A draft above the chosen chapter threshold is rejected with new
      diagnostic `VOL-002` ("chapter count exceeds threshold").

### Subcorpus 06 — Fixed Income & Credit

- AC-20: Source-matrix rows added for every PDF subcorpus 06 will cite. At
  minimum: CFA L1 Vol.5 (already in matrix; `subcorpora` extended to add
  `06`), Hull (extend `subcorpora`), Lando (extend `subcorpora`),
  `Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf`, and
  `Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf`. Source-
  acquisition gate: if Codex calibration flags a coverage gap (e.g. L1-
  aligned bond pricing requires Tuckman/Fabozzi), the gap is recorded as
  source-acquisition debt and a `[UNCITED — verify]` placeholder is
  allowed during card drafting only. **Closure gate**: AC-23 (subcorpus 06 ≥22
  cards) and AC-26 (06 volume draft) cannot close while any
  `[UNCITED — verify]` token remains in any 06 card or in
  `volumes/fi-volume-draft.md`. The placeholder is a build-debt marker, not
  a permanent state. The linter emits a new `CITE-013` warning for every
  remaining placeholder; the warning becomes an ERROR at AC closure time.
  - Positive Tests:
    - `python scripts/kb/check_source_matrix.py` exits 0 with the new rows.
    - Each new row has a populated SHA256 (64 hex chars), an audit_rating
      from `tools/audit_pdf_quality.py`, and a `quotable: yes` value if
      the rating is `OK` or `GOOD`.
    - Every authored 06 card's `Primary raw source:` cites a row whose
      `subcorpora` includes `06`.
    - At AC-23 closure check, no 06 card contains `[UNCITED — verify]`.
  - Negative Tests:
    - A 06 card citing a row absent from the matrix is rejected by
      `lint_cards.py` with `CITE-002`.
    - A 06 card citing a row whose `subcorpora` excludes `06` is rejected
      with `CITE-012`.
    - A row whose audit_rating is `SCAN` or `POOR` is rejected if any
      card cites it as `Primary raw source:`.
    - A 06 card containing `[UNCITED — verify]` at AC-23 closure check
      time is rejected with `CITE-013` ERROR.

- AC-21: Subcorpus 06 dependency graph at
  `.claude/knowledge/06_fixed_income_and_credit/_dependency_order.md`
  exists and is acyclic; subcorpus 06 diagram primitives at
  `_diagram_primitives.md` exists with at minimum: yield-curve diagram,
  bond cash-flow ladder, duration-convexity tangent, credit-spread
  decomposition, default-recovery decision tree. Subcorpus 06 style guide
  at `_style_guide.md` extends `_style_guide_common.md` and documents
  topic-specific overrides.
  - Positive Tests:
    - `lint_cards.py --check-deps` exits 0 over `06_fixed_income_and_credit/`.
    - `lint_cards.py --check-primitives` exits 0 with the new primitives.
    - `lint_cards.py --check-style-guide` exits 0.
  - Negative Tests:
    - A cycle in the dependency graph is rejected.
    - A primitive whose body width exceeds 80 columns is rejected with
      PRIM-002.
    - A 06 style guide missing the `Extends:` declaration is rejected
      with STYLE-002.

- AC-22: Subcorpus 06 first batch (5-8 cards, dependency-clean) is
  authored and passes Codex calibration. Calibration-round REQUIRED_CHANGES
  are either applied or explicitly rejected with rationale before later
  batches begin.
  - Positive Tests:
    - First-batch cards pass `lint_cards.py` (all 41 codes), CFA Relevance
      enum, Source Stance enum, and the (extended) shared style guide.
    - Codex calibration round at
      `.humanize/rlcr/<round-id>/round-N-codex-calibration.md` returns a
      verdict that is either AGREE or AGREE-with-changes-applied.
    - At least one card carries `CFA Relevance: core` and one carries
      `CFA Relevance: extension`.
  - Negative Tests:
    - A first-batch card with future-card dependency (depends on an
      unauthored card later in the batch order) is rejected by
      `--check-deps`.
    - A first-batch card whose `Source Stance:` value is outside the
      enum is rejected by FM005.

- AC-23: Subcorpus 06 reaches ≥22 cards (band 22-26) across multiple
  batches. Card filenames use the `fi-` prefix (e.g.
  `fi-yield-curve-construction.md`); auxiliary files (`_*.md`,
  `README.md`) are excluded from the card count by the existing
  auxiliary-file convention. Every card is dependency-clean, lint-clean,
  and listed in `_dependency_order.md` and the specialty `SKILL.md`.
  Note: AC-24 (specialty SKILL.md authoring) is interleaved with AC-23
  authoring batches — a SKILL.md stub listing the first batch lands with
  AC-22 closure, and is incrementally extended as later batches author.
  - Positive Tests:
    - `find .claude/knowledge/06_fixed_income_and_credit/ -maxdepth 1
      -name 'fi-*.md' -type f | wc -l` reports between 22 and 26 cards.
    - `lint_cards.py --check-deps` and `--check-skills` exit 0.
    - `build_manifest.py --retraction-check` indexes all 06 cards.
    - No 06 card contains `[UNCITED — verify]` (AC-20 closure gate).
  - Negative Tests:
    - An on-disk 06 card not declared in `_dependency_order.md` is
      rejected by DEP-005.
    - An on-disk 06 card not listed in any specialty SKILL.md is
      rejected by SKILL-001.

- AC-24: Subcorpus 06 specialty skill at
  `.claude/skills/<06-skill-name>/SKILL.md` exists, follows the NVIDIA
  pattern, enumerates every 06 card by relative path, and is referenced
  from `.claude/skills/navigating-cfa-kb/SKILL.md` as one of the 17
  subcorpora AND from `.claude/knowledge/INDEX.md` as the topic-08-style
  inventory entry (Status / Cards columns updated to reflect the closed
  06 vertical). A SKILL.md stub may exist as early as AC-22 closure;
  AC-24 closes only when the SKILL.md is final (lists every authored
  card) and the meta-router + INDEX.md updates land.
  - Positive Tests:
    - `lint_cards.py --check-skills` exits 0 over the final SKILL.md.
    - The meta-router lists the new skill in its 17-subcorpus table.
    - `INDEX.md` shows subcorpus 06 with `Status: complete` and the
      authored card count.
  - Negative Tests:
    - A 06 card not appearing in the final SKILL.md card table is
      rejected by SKILL-001.
    - INDEX.md showing a `Status: empty` row for 06 at AC-24 closure
      time is rejected (human-review-only check; not a deterministic
      gate).

- AC-25: A volume outline at
  `volumes/cfa-quick-read-fi-volume-outline.md` maps every chapter and leaf
  section to one or more 06 cards by relative path. The outline passes
  the new `--check-outline` gate.
  - Positive Tests:
    - `lint_cards.py --check-outline volumes/cfa-quick-read-fi-volume-outline.md`
      exits 0.
    - Every leaf section names ≥1 backing 06 card by relative path OR is
      marked `appendix-only`.
  - Negative Tests:
    - An outline leaf with a non-existent backing-card path is rejected
      by OUTLINE-001.
    - A 06 card not referenced by any outline leaf and not flagged
      appendix-only is rejected by OUTLINE-002.

- AC-26: A volume draft at `volumes/fi-volume-draft.md` exists; every
  non-heading paragraph carries `**Source:**` or anchored relative-path
  link to a 06 card. Cross-subcorpus links (e.g. into 07 or 08) resolve
  per AC-16. The draft passes `check_volume_citations.py` and
  `lint_cards.py --check-document`.
  - Positive Tests:
    - Both gates exit 0 against the draft.
    - The draft size and chapter count are within the AC-19 threshold.
  - Negative Tests:
    - A non-heading paragraph without terminal citation evidence is
      rejected (DENS-001).
    - A worked numerical example in the draft is rejected (NUM-001 /
      NUM-002).

- AC-27: Codex final cross-vertical review of subcorpus 06 returns
  AGREE/COMPLETE. The reviewer evaluates outline-card alignment,
  source-role compliance, mathematical rigor matching the source's own
  rigor, AND the new dimension of cross-subcorpus boundary placement
  (claims that genuinely belong in 07 or 08 must not be locked into 06).
  Review also calibrates against subcorpus 08's closed Round 4
  AGREE/COMPLETE quality bar: the 06 cards and draft should match 08's
  evidence density, citation discipline, source-role clarity, and
  no-worked-example convention.
  Iteration target is ≤3 review rounds; if AGREE/COMPLETE is not reached
  by the third iteration, the loop pauses for a scope/source decision
  rather than failing closure outright (escalation trigger, not failure
  trigger).
  - Positive Tests:
    - At least one review iteration returns AGREE/COMPLETE.
    - Every REQUIRED_CHANGE from earlier iterations is applied or
      rejected with rationale.
  - Negative Tests:
    - A draft returned with REQUIRED_CHANGES is not eligible for AC
      closure until the changes are addressed and re-reviewed.
    - A scope/source escalation triggered after the third iteration
      blocks AC-27 closure until the user resolves the underlying issue
      (recorded as a new Pending Decision).

### Subcorpus 07 — Derivatives & Volatility

- AC-28: Source-matrix rows for 07 added or extended. At minimum: CFA L1
  Vol.5 (extend `subcorpora`), Hull (extend `subcorpora`),
  Glasserman (extend `subcorpora`). The row scope follows AC-20's source-
  acquisition gate.
  - Positive Tests / Negative Tests: same shape as AC-20.

- AC-29: Subcorpus 07 dependency graph, diagram primitives, and style
  guide exist and pass their respective gates. Primitives include at
  minimum: option payoff (call, put), forward / futures payoff, swap-
  cashflow ladder, vol-surface heatmap (ASCII), Greek-decomposition tree.
  - Positive / Negative Tests: same shape as AC-21.

- AC-30: Subcorpus 07 reaches ≥20 cards (band 20-24) across multiple
  batches with the same first-batch-then-calibration sequencing as 06.
  Card filenames use the `deriv-` prefix. First batch is authored
  (`task30`), Codex calibration follows (`task30a`), then remaining
  batches author (`task30b`). All cards lint-clean, dep-clean, listed in
  SKILL.md. AC-20-style placeholder closure gate applies to 07 cards.
  - Positive Tests:
    - `find .claude/knowledge/07_derivatives_and_volatility/ -maxdepth 1
      -name 'deriv-*.md' -type f | wc -l` reports 20-24.
    - `lint_cards.py --check-deps` and `--check-skills` exit 0.
    - `build_manifest.py --retraction-check` indexes all 07 cards.
    - First-batch Codex calibration verdict at
      `.humanize/rlcr/<round-id>/round-N-codex-calibration.md` is AGREE
      or AGREE-with-changes-applied before later batches commit.
    - No 07 card contains `[UNCITED — verify]` at AC-30 closure.
  - Negative Tests: same shape as AC-22 + AC-23.

- AC-31: Subcorpus 07 SKILL.md, volume outline at
  `volumes/cfa-quick-read-derivatives-volume-outline.md`, and volume draft
  at `volumes/derivatives-volume-draft.md` exist; both gates exit 0; final
  Codex review returns AGREE/COMPLETE (with the AC-27 escalation
  semantics for ≤3 iterations). INDEX.md is updated to mark subcorpus
  07 complete; the meta-router lists the 07 specialty skill.
  - Positive / Negative Tests: same shape as AC-24, AC-25, AC-26, AC-27.

### Subcorpus 08 cross-link review

- AC-32: The four named 08 cards
  (`cb-credit-spread-machinery.md`, `cb-default-and-recovery.md`,
  `cb-greeks-delta-gamma-vega.md`, `cb-volatility-surface.md`) MUST
  acquire `Repo touchpoints:` cross-links to their 06/07 generic
  counterparts. The remaining 20 08 cards are reviewed for optional
  cross-link opportunities; AC-32 closure does NOT require them to
  acquire links (audit-only). The minimum-viable scope is the four
  named cards plus a one-line "audit complete; no further updates
  required" entry in the goal-tracker for the remaining 20.
  - Positive Tests:
    - The four named cards each list ≥1 cross-link in
      `Repo touchpoints:` to a 06 or 07 card.
    - `volumes/cb-volume-draft.md` continues to pass `check_volume_citations.py`
      and `lint_cards.py --check-document`.
    - `lint_cards.py --check-deps`, `--check-skills`,
      `--check-style-guide`, `--check-primitives` all exit 0 against
      subcorpus 08.
    - `build_manifest.py --retraction-check` indexes all 24+ cards
      (08 unchanged in count) without retraction events.
  - Negative Tests:
    - A 08 card whose cross-link points to a non-existent 06/07 card is
      rejected (DEP-004 generalized to cross-subcorpus).
    - Removing content from a 08 card such that AC-13's volume-paragraph-
      backing breaks is rejected by `check_volume_citations.py`.

### Manifest scaling and infrastructure verification

- AC-33: Manifest scaling profiled at the post-continuation card count
  (24 + ≥22 + ≥20 = ≥66 cards). A scripted FTS5 smoke test queries shared
  terms (`duration`, `delta`, `credit spread`, `volatility`,
  `convertible`, `yield curve`) and the result distribution is recorded
  in `STATUS.md`. Build size and query latency (median over 5 runs) are
  recorded with development-machine context (CPU model, Python version,
  SQLite version). Latency semantics are: 50 ms median per query is the
  target; 200 ms median per query is the hard investigation threshold.
  - Positive Tests:
    - `build_manifest.py --retraction-check` exits 0 at ≥66 cards.
    - Each smoke-test query returns ≥1 hit from the expected subcorpus.
    - `STATUS.md` carries an updated scaling table including hardware
      context and median-of-5 latency per query.
  - Negative Tests:
    - A query for `duration` returning zero hits when 06 has authored
      duration-related cards indicates an indexing bug; AC-33 cannot
      close until corrected.
    - A median latency above 200 ms per query is a hard scaling
      regression that must be investigated before AC closure.

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

The continuation plan delivers: subcorpora 06 and 07 each with 20-26
cards, a volume outline, a volume draft, a specialty skill, and a Codex
AGREE/COMPLETE final review; all five new cross-vertical infrastructure
gates (multi-vertical matrix, shared style guide, cross-subcorpus links,
outline coverage, documented-rule audit) implemented and enforcing;
subcorpus 08 audited end-to-end for cross-link opportunities (not just
the four named cards) with `Repo touchpoints:` updated as appropriate;
manifest scaling profiled and recorded; the `STATUS.md` roadmap updated
to reflect the new state. Two new BitLessons captured if novel failure
modes surface during gate-tooling rounds.

### Lower Bound (Minimum Acceptable Scope)

The minimum that still satisfies all acceptance criteria: subcorpus 06
at exactly 22 cards (lower band) with outline + draft + AGREE/COMPLETE;
subcorpus 07 at exactly 20 cards (lower band) with outline + draft +
AGREE/COMPLETE; cross-vertical infrastructure gates (AC-14..AC-19)
implemented at the minimum surface needed to enforce the documented
rules (no over-engineering of registry tooling); the four named 08 cards
acquire required cross-links AND a one-line audit-complete entry covers
the remaining 20 (AC-32 audit-only closure); manifest scaling profiled
with a basic latency table.

### Allowed Choices

- Can use:
  - The proven gate-tooling pipeline at `scripts/kb/` and `tools/`.
  - Any new diagnostic codes (`CITE-012`, `STYLE-002`, `STYLE-003`,
    `OUTLINE-001`, `OUTLINE-002`, `VOL-001`, `VOL-002`) added under the
    existing category prefixes.
  - Cross-subcorpus card cross-references via `Repo touchpoints:` and
    anchored relative-path links.
  - Source-acquisition placeholder `[UNCITED — verify]` for facts whose
    L1-aligned source is not yet sourced (must be removed before AC
    closure for the affected vertical).
  - Splitting subcorpus 06 into 06-core (FI core) and 06-credit
    (credit / structured products) IF the dependency graph exceeds 28
    cards under one volume (per DEC-7).
- Cannot use:
  - Any change to the closed AC-1..AC-13 contract for subcorpus 08
    beyond `Repo touchpoints:` additions.
  - Removal of content from existing 08 cards (preserve self-
    containment).
  - Any new card/test/gate that doesn't tie to an AC in this plan.
  - Mocked tests for the gate-tooling layer (BitLesson: real fixtures
    catch regressions; mocks miss them).

## Feasibility Hints and Suggestions

### Conceptual Approach

Run cross-vertical infrastructure (AC-14..AC-19) FIRST, before any new
card authoring. This avoids "tear-up later" cost: every 06/07 card
authored against the new shared-style-guide / multi-vertical-matrix /
cross-link-gate is built right the first time.

Order within infrastructure: (a) AC-14 matrix restructure → (b) AC-15
shared style guide → (c) AC-18 documented-rule audit (to surface any
gaps the restructure exposed) → (d) AC-16 cross-subcorpus links → (e)
AC-17 outline-coverage gate → (f) AC-19 volume-length threshold.

Then 06 (AC-20..AC-27): sources first, graph + primitives + style next,
batches with calibration in between, outline + draft last, Codex review.

Then 07 (AC-28..AC-31): same protocol; reuses the now-stable
infrastructure.

Then 08 cross-link review (AC-32) and manifest scaling (AC-33) as the
closing pass.

### Relevant References

- `STATUS.md` — current progress + roadmap (start here).
- `.humanize/bitlesson.md` — failure-mode patterns from Rounds 0-23.
- `plans/cfa-quick-read-kb-plan.md` — original subcorpus-08 plan
  (references AC-1..AC-13 and the proven sequencing).
- `volumes/cfa-quick-read-cb-volume-outline.md` — outline template to
  mirror for 06 and 07 outlines.
- `volumes/cb-volume-draft.md` — volume-draft template (six chapters,
  every paragraph card-traced).
- `_corpus_planning/05_source_matrix.md` — current per-subcorpus-08
  matrix; restructure target for AC-14.
- `.claude/knowledge/08_convertible_bonds/_style_guide.md` — extraction
  source for AC-15.
- `.claude/knowledge/08_convertible_bonds/_dependency_order.md` —
  pattern for AC-21 / AC-29.
- `.claude/skills/understanding-convertible-bonds/SKILL.md` —
  template for AC-24 / AC-31.
- `scripts/kb/lint_cards.py` (1187 lines, 41 diagnostic codes) —
  extension point for `CITE-012`, `STYLE-002/003`, `OUTLINE-001/002`,
  `VOL-001/002`.
- `scripts/kb/build_manifest.py` (736 lines) — defense-in-depth mirror
  for any new CITE-* invariant.

## Dependencies and Sequence

### Milestones

1. **Cross-vertical infrastructure (M0)** — must close before any new
   card authoring.
   - Phase A: matrix restructure for multi-vertical (AC-14).
   - Phase B: shared style guide extraction (AC-15).
   - Phase C: documented-rule audit + registry (AC-18).
   - Phase D: cross-subcorpus link resolution + tests (AC-16).
   - Phase E: outline-coverage gate + tests (AC-17).
   - Phase F: volume-length threshold + tests (AC-19).
2. **Subcorpus 06 — Fixed Income & Credit (M1)** — depends on M0.
   - Phase A: source matrix rows + audit (AC-20).
   - Phase B: dependency graph + primitives + style guide (AC-21).
   - Phase C: first batch + Codex calibration (AC-22).
   - Phase D: subsequent batches to ≥22 cards (AC-23).
   - Phase E: SKILL.md + meta-router update (AC-24).
   - Phase F: volume outline (AC-25).
   - Phase G: volume draft (AC-26).
   - Phase H: final Codex AGREE/COMPLETE review (AC-27).
3. **Subcorpus 07 — Derivatives & Volatility (M2)** — depends on M0;
   may run concurrently with M1 only at the matrix-row + dependency-
   graph level. Card authoring serializes after M1's first batch
   completes (lessons learned propagate).
   - Phase A..H mirroring M1 (AC-28..AC-31).
4. **Subcorpus 08 cross-link review (M3)** — depends on M1 + M2.
   - Phase A: enumerate cross-link opportunities (M3a, AC-32).
   - Phase B: apply Repo-touchpoints updates to the four named cards.
   - Phase C: optional audit of remaining 20 cards.
   - Phase D: re-run all gates and `check_volume_citations.py`.
5. **Manifest scaling + STATUS.md update (M4)** — depends on M3.
   - Phase A: FTS5 smoke-test script (AC-33).
   - Phase B: query latency table.
   - Phase C: STATUS.md roadmap refresh.

### Critical-path note

M0 phases A-F can interleave but C (rule registry) needs A (matrix
restructure) for the matrix's documented rules. M1 cannot start until
M0 closes. M3 + M4 cannot start until both M1 and M2 close.

## Task Breakdown

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task14 | Restructure source matrix for multi-vertical use; add `subcorpora` column; preserve all 08 rows; update preamble | AC-14 | coding | - |
| task14a | Add `CITE-012` (subcorpus-not-authorized) diagnostic to lint_cards.py + manifest validator + fixtures | AC-14 | coding | task14 |
| task15 | Extract shared style guide to `.claude/knowledge/_style_guide_common.md`; add `Extends:` declaration to 08's per-topic guide | AC-15 | coding | - |
| task15a | Add STYLE-002 / STYLE-003 diagnostics + fixtures | AC-15 | coding | task15 |
| task16 | Extend `check_volume_citations.py` and `lint_cards.py` resolution helpers to support cross-subcorpus relative-path links; add fixtures | AC-16 | coding | task14 |
| task17 | Add `lint_cards.py --check-outline` mode; OUTLINE-001 / OUTLINE-002 diagnostics; fixtures | AC-17 | coding | - |
| task18 | Author `_corpus_planning/06_rule_registry.md` and `scripts/kb/check_rule_registry.py`; cross-walk every documented rule to a diagnostic code or human-review-only exception | AC-18 | coding | task14, task15 |
| task19 | Add VOL-001 / VOL-002 chapter+size threshold to `check_volume_citations.py`; fixtures for over- and under-threshold drafts | AC-19 | coding | - |
| task20 | Inventory 06 PDFs on disk; run audit_pdf_quality.py; add matrix rows; record source-acquisition gaps as Pending Decisions | AC-20 | coding | task14 |
| task20a | Codex review of 06 source coverage: confirm CFA L1 Vol.5 + on-disk anchors are sufficient, OR identify the specific Tuckman/Fabozzi gap | AC-20 | analyze | task20 |
| task21 | Author 06 dependency graph, diagram primitives, style guide (Extends shared) | AC-21 | coding | task15, task20 |
| task22 | Author 06 first batch (5-8 dependency-clean fi-* cards) | AC-22 | coding | task21 |
| task22a | Codex calibration of 06 first batch | AC-22 | analyze | task22 |
| task22b | Author 06 specialty SKILL.md stub listing first-batch cards | AC-24 | coding | task22a |
| task23 | Author 06 remaining batches to ≥22 cards (apply calibration changes) | AC-23 | coding | task22a, task22b |
| task23a | Verify no `[UNCITED — verify]` placeholders remain in 06 cards before closure | AC-20, AC-23 | coding | task23 |
| task24 | Finalize 06 SKILL.md (lists every card); update meta-router and INDEX.md | AC-24 | coding | task23a |
| task25 | Author 06 volume outline; verify --check-outline | AC-25 | coding | task23a |
| task26 | Assemble 06 volume draft; verify check_volume_citations + --check-document | AC-26 | coding | task25 |
| task27 | Final Codex cross-vertical review of 06 (iterate until AGREE/COMPLETE) | AC-27 | analyze | task26 |
| task28 | Inventory 07 PDFs; matrix rows; audit; source-acquisition Pending Decisions | AC-28 | coding | task14 |
| task28a | Codex review of 07 source coverage | AC-28 | analyze | task28 |
| task29 | Author 07 dependency graph, primitives, style guide | AC-29 | coding | task15, task28 |
| task30 | Author 07 first batch (5-8 dependency-clean deriv-* cards) | AC-30 | coding | task29 |
| task30a | Codex calibration of 07 first batch | AC-30 | analyze | task30 |
| task30b | Author 07 remaining batches to ≥20 cards (apply calibration changes) | AC-30 | coding | task30a |
| task30c | Verify no `[UNCITED — verify]` placeholders remain in 07 cards before closure | AC-28, AC-30 | coding | task30b |
| task31 | Author 07 SKILL.md (stub→final); update meta-router and INDEX.md | AC-31 | coding | task30c |
| task31b | Author 07 volume outline; verify --check-outline | AC-31 | coding | task31 |
| task31c | Assemble 07 volume draft; verify check_volume_citations + --check-document + VOL-001/002 thresholds | AC-31 | coding | task31b |
| task31a | Final Codex cross-vertical review of 07 (iterate until AGREE/COMPLETE or escalation) | AC-31 | analyze | task31c |
| task32 | Cross-link review of subcorpus 08: required updates to 4 named cards; optional audit of remaining 20 | AC-32 | coding | task27, task31a |
| task32a | Re-run all 9 gates against subcorpus 08; verify AC-13 still holds | AC-32 | coding | task32 |
| task33 | Manifest scaling smoke-test script + latency table; STATUS.md update | AC-33 | coding | task32a |

## Claude-Codex Deliberation

### Agreements

- The proven gate-first sequencing (matrix → graph → primitives → style
  guide → cards → SKILL → outline → draft → Codex review) is the
  required protocol for any new vertical.
- Cross-vertical infrastructure should land BEFORE any new card
  authoring to avoid retrofitting cost.
- Subcorpus 08's AC-13 closure is sacred; cross-link review must be
  additive (`Repo touchpoints:`), not subtractive (no content removal).
- Defense-in-depth (Round 17 manifest-mirrors-linter pattern) applies to
  every new CITE-* / STYLE-* / OUTLINE-* / VOL-* code added in this
  plan.
- Two new BitLessons (`BL-20260504-marker-resolution-check`,
  `BL-20260504-manifest-source-sha256-defect`) carry forward and inform
  every new gate-tooling round.

### Resolved Disagreements

- **Topic-area-vs-volume-split for 06**: Codex flagged risk that 06
  alone may exceed 28 cards. Resolution: keep 06 as one vertical IF
  dependency graph stays ≤28 cards; if it grows, allow split into
  06-core and 06-credit per DEC-7. Rationale: defer the binary decision
  until the graph is authored.
- **08-card retirement vs. additive cross-links**: Codex recommended
  preserving AC-13 closure by NOT retiring content from 08. Resolution:
  AC-32 mandates additive `Repo touchpoints:` only; content removal is
  prohibited.
- **72-card scaling profile**: Codex flagged it as premature. Resolution:
  raise the profile threshold to ≥66 cards (the actual post-
  continuation count) and revisit at 100+ cards in the next
  continuation plan.
- **Sub-corpus 17 status**: Codex asked about 17's role. Resolution: 17
  remains synthesis-only and is NOT a target of this plan; cards land
  in 17 only when ≥2 verticals produce a genuinely cross-cutting
  insight. Roadmap card-count math excludes 17 from the ordinary
  20-28-card-per-topic expectation per DEC-13.
- **AC-15 STYLE-003 detection**: Codex flagged that prose-only style
  guides cannot reliably detect "contradictory value." Resolution:
  introduce a structured `Rule ID:` schema in the shared guide and an
  `Overrides:` table in per-topic guides; STYLE-003 only checks
  override-table consistency.
- **AC-18 deterministic prose audit**: Codex flagged that full prose
  coverage cannot be deterministically audited. Resolution: registry
  is the machine-checkable source of truth; full prose coverage is
  human-review responsibility.
- **AC-27 / AC-31 hard 3-iteration cap**: Codex flagged this could
  fail closure on a real domain gap. Resolution: 3 iterations is an
  escalation trigger (pause for scope/source decision), not a failure
  trigger.
- **AC-33 latency 50 ms hard gate**: Codex flagged machine dependence.
  Resolution: 50 ms is a target, 200 ms is the hard investigation
  threshold per DEC-14.
- **Manifest defense-in-depth scope**: Codex flagged over-generalization.
  Resolution: only CITE-* / source / card-row invariants get manifest
  mirroring; STYLE / VOL / OUTLINE remain in their dedicated gates.
- **AC-23 vs AC-24 sequencing**: Codex flagged that --check-skills
  needs SKILL.md to exist. Resolution: SKILL.md stub at AC-22 closure
  (task22b); AC-24 closes only when SKILL.md is final + meta-router +
  INDEX.md are updated.
- **AC-30 sequencing**: Codex flagged that 07 lacked the same first-
  batch / calibration / remaining-batches split as 06. Resolution:
  task30 / task30a / task30b mirrors 06's structure.
- **AC-23 broken filename glob**: Codex flagged the `ls cb-*.md fi-*.md
  *.md` pattern was wrong. Resolution: use `find ... -name 'fi-*.md'`
  with the explicit `fi-` prefix; same convention for `deriv-*.md`.
- **AC-20 / AC-28 placeholder closure**: Codex flagged the
  `[UNCITED — verify]` policy lacked a deterministic end. Resolution:
  new `CITE-013` warning; warning becomes ERROR at AC-23 / AC-30
  closure; verification tasks (task23a / task30c) added.
- **AC-32 vs Lower Bound consistency**: Codex flagged the conflict.
  Resolution: AC-32 = four named cards (required) + audit-only entry
  for remaining 20 (no cross-link required); Lower Bound updated to
  match.
- **AC-15 Extends path typo**: Codex flagged double-`../`. Resolution:
  corrected to single `../`.

### Convergence Status

- Convergence Round 1 (Codex second-pass review): 11 REQUIRED_CHANGES
  surfaced; all 11 applied to the plan.
- Convergence Round 2 (Codex third-pass review): zero REQUIRED_CHANGES.
  Three OPTIONAL_IMPROVEMENTS surfaced (provisional-AC-33 marker,
  task25/task31 dependency tightening, original-draft archival
  marker); all three applied. **Codex confirmed convergence:
  no remaining blockers.**
- Final Status: `converged` — the plan structure and former user
  decisions are resolved. DEC-7..DEC-14 record the chosen values that
  govern implementation.
  Decisions DEC-7..DEC-11 carried forward from Codex first-pass /
  Round 1; DEC-12..DEC-14 added from Round 2.

## Resolved User Decisions

The eight decisions below are binding for this continuation plan. Each
entry records the chosen value, the repo-grounded rationale, and the AC or
roadmap text change required to make the choice operational. "No AC gate
change" means the decision is implemented through inventory, roadmap, task,
or review-scope text rather than through a new deterministic gate. These
choices deliberately prefer the evidence from the closed subcorpus 08 loop,
the on-disk source corpus, and the already planned diagnostics over
speculative future sourcing or subcorpus expansion. Where a choice creates
temporary build debt, the closure gates below make that debt explicit and
non-shippable. Where a choice affects roadmap arithmetic rather than
authoring behavior, inventory/status text is updated instead of adding a
false gate.

- DEC-7: Subcorpus 06 split policy.
  - Chosen Value: Keep subcorpus 06 as one vertical and one volume by
    default. Split into 06-core and 06-credit only if the authored
    dependency graph exceeds 28 cards under one volume.
  - Rationale: The repo evidence favors a graph-informed decision over a
    pre-split. Subcorpus 08 closed successfully at 24 cards, and the
    current continuation bands put 06 at 22-26 cards, which is inside the
    proven operating range. The on-disk 06 sources are broad but still
    coherent as one fixed-income-and-credit sequence: CFA L1 Vol.5,
    Hull, Lando, Brigo+Mercurio, and Crepey+Bielecki+Brigo can support a
    progression from yield curves and bond pricing into spreads, default,
    and counterparty credit extensions. Pre-committing to two 06 volumes
    would double outline, draft, specialty SKILL.md, and final-review
    overhead before the dependency graph proves that the surface actually
    exceeds the 08-tested volume shape. The plan also already carries
    VOL-001 / VOL-002 volume gates and AC-19's 200 KB / 12 chapter cap,
    so volume risk is monitored independently of the graph. The 28-card
    trigger gives an objective escape hatch that activates before the
    22-26 target turns into uncontrolled bloat.
  - AC / Text Edit Needed: AC-21 remains the decision point because the
    dependency graph is the first artifact that can reveal the true card
    count. The Allowed Choices text now references DEC-7 as resolved:
    splitting is allowed only if the graph exceeds 28 cards. No change is
    needed to AC-23's 22-26 authored-card band unless the split trigger
    fires; if it fires, AC-23 through AC-27 must be cloned into explicit
    06-core / 06-credit closure gates before authoring continues.
  - Decision Status: RESOLVED.

- DEC-8: Source acquisition for L1-aligned fixed-income anchor.
  - Chosen Value: Defer Tuckman/Fabozzi acquisition. Allow `[UNCITED —
    verify]` placeholders during 06 drafting for L1-aligned fixed-income
    facts not cleanly covered by the authorized sources, with zero
    placeholders permitted at AC-23 or AC-26 closure.
  - Rationale: The current repo already has enough 06-adjacent source
    coverage to begin authoring without blocking the loop: CFA L1 Vol.5,
    Hull, and Lando are already in the matrix inheritance set; Brigo+
    Mercurio and Crepey+Bielecki+Brigo are on disk; and the linter plan
    adds `CITE-012`/`CITE-013` to keep source authorization and
    placeholder debt visible. Tuckman and Fabozzi are explicitly not on
    disk, so making either a prerequisite would turn a bounded drafting
    task into a procurement blocker. The debt is still bounded because
    AC-20 already prevents closure of both the card set and the volume
    draft while any placeholder remains, and task23a separately verifies
    that the marker has been eliminated before 06 closes. This preserves
    momentum while keeping the AGREE/COMPLETE standard intact: a card may
    be drafted with an unresolved source marker, but no deliverable card
    or volume paragraph may ship with one.
  - AC / Text Edit Needed: AC-20 now treats missing Tuckman/Fabozzi
    coverage as source-acquisition debt rather than a new Pending
    Decision. Keep `CITE-013` as warning during drafting and ERROR at
    AC-23 / AC-26 closure. Add no pre-authoring acquisition task; keep
    task20a as a source-coverage review that identifies exact gaps.
  - Decision Status: RESOLVED.

- DEC-9: Volume-length threshold value.
  - Chosen Value: 200 KB OR 12 chapters, with warning at 80% of either
    threshold and error at 100% of either threshold.
  - Rationale: The repo's only completed volume draft, subcorpus 08, is
    about 120 KB across 6 chapters and closed at 24 cards. That gives a
    concrete quality baseline: a complete, source-backed vertical can fit
    comfortably below 200 KB and far below 12 chapters. The continuation
    expects 06 and 07 to land in similar card bands, so a 250 KB / 14
    chapter limit would mostly delay detection of volume sprawl rather
    than protect legitimate content. The tighter threshold also works
    with DEC-7: if 06's dependency graph or draft pressure genuinely
    exceeds the 08-tested shape, the plan should split earlier while the
    outline and SKILL.md cost is still manageable. Because warnings fire
    at 80%, a draft approaching 160 KB or 10 chapters gets attention
    before it reaches a hard failure, which is enough buffer for
    outline-level restructuring rather than late-stage prose surgery.
  - AC / Text Edit Needed: AC-19 now states the resolved hard contract:
    warning at 80%, error at 100%, threshold 200 KB OR 12 chapters. The
    provisional DEC-9 wording is removed.
  - Decision Status: RESOLVED.

- DEC-10: Documented-rule audit cadence (post-AC-18 closure).
  - Chosen Value: Audit the rule registry at every closure round and once
    per RLCR review-phase round after AC-18 closes; on-demand audits are
    still allowed.
  - Rationale: The subcorpus 08 history shows that most methodology
    hardening did not happen only at final closure: 23 subsequent
    defensive RLCR rounds produced concrete rule and diagnostic
    refinements, and the inherited BitLessons explicitly warn that gates
    must enforce their own universal quantifiers rather than relying on
    another layer. Waiting until AGREE/COMPLETE closure would allow a
    review-phase rule to drift for many rounds before it is registered,
    mapped to a diagnostic, or documented as human-review-only. A
    per-review-phase audit can be lightweight when nothing changed, but
    it forces every new documented rule to declare whether it is
    automatic or manual while the context is still fresh. The existing
    diagnostic spread already spans CITE, DEP, EPUB, FM, NUM, PRIM,
    STYLE, and SKILL families; that breadth makes a cadence decision more
    important, because new rule families such as OUTLINE and VOL should
    enter the registry as they are introduced, not only at the end.
  - AC / Text Edit Needed: AC-18 now states the cadence explicitly:
    every Codex AGREE/COMPLETE closure round plus once per RLCR
    review-phase round, with "no rule changes" allowed as the recorded
    outcome. No new diagnostic code is required.
  - Decision Status: RESOLVED.

- DEC-11: Codex final-review scope for 06 / 07.
  - Chosen Value: Use the AC-13 review scope, add cross-subcorpus
    boundary-placement review, and explicitly calibrate 06/07 against
    subcorpus 08's closed Round 4 AGREE/COMPLETE quality bar.
  - Rationale: Subcorpus 08 is the only completed vertical in the repo,
    so it is not merely precedent; it is the calibrated acceptance
    sample. It closed with 24 cards, a volume draft, 9 deterministic
    gates, and AGREE/COMPLETE review, then survived 23 defensive RLCR
    rounds without reopening AC-13. New verticals should therefore be
    judged against the observable qualities that made 08 durable:
    outline-card alignment, evidence density, source-role compliance,
    math rigor no stronger than the cited source, no worked numerical
    examples, and clean boundaries. The boundary check is especially
    important because 06, 07, 08, and 11 all share credit, optionality,
    volatility, and risk-management vocabulary. The four mandatory
    AC-32 cross-link targets in 08 (`cb-credit-spread-machinery`,
    `cb-default-and-recovery`, `cb-greeks-delta-gamma-vega`, and
    `cb-volatility-surface`) are concrete evidence that the new verticals
    will interact with the closed 08 corpus rather than stand alone.
  - AC / Text Edit Needed: AC-27 now names the 08 Round 4 quality bar and
    the properties to compare. AC-31 inherits that scope through its
    "same shape as AC-24, AC-25, AC-26, AC-27" wording, so no separate
    07 text is required unless AC-31 is later expanded into standalone
    bullets.
  - Decision Status: RESOLVED.

- DEC-12: Counterparty-risk / CDS / XVA boundary placement.
  - Chosen Value: Place Crepey+Bielecki+Brigo-anchored CDS,
    counterparty-risk, and XVA cards in subcorpus 06 as credit-extension
    content, with explicit touchpoints to 07 and 11 when derivative
    mechanics or enterprise risk framing are deferred.
  - Rationale: The plan does not author subcorpus 11, and 11 currently
    has no cards, so placing Crepey-centered material there would open a
    third vertical outside scope. Placing the same material in 07 would
    over-index on derivative form and split credit spreads, default,
    recovery, CDS, and counterparty credit across separate volumes before
    06 has even established its credit spine. Repo evidence points the
    other way: 06 is already titled Fixed Income & Credit, its source set
    includes Lando plus Crepey+Bielecki+Brigo, and 08 already needs 06
    counterparts for credit spread and default/recovery cards. The right
    boundary is content-specific: 06 owns the credit-extension intuition
    and source-backed CDS/XVA credit economics; 07 owns generic
    derivatives/Greek mechanics; 11 later owns portfolio-level,
    regulatory, and risk-governance framing. This also avoids weakening
    AC-32: 08's credit-spread and default/recovery cards can point to 06
    counterparts once those exist, while 08's Greeks and volatility
    cards can point to 07 counterparts without forcing a premature 11
    dependency.
  - AC / Text Edit Needed: AC-20 already authorizes Crepey+Bielecki+
    Brigo for 06. AC-27's boundary-placement review remains the guard:
    a 06 card may include CDS/XVA credit-extension content, but must use
    `Repo touchpoints:` / `Out of scope:` to defer pure derivative
    mechanics to 07 and risk-management governance to 11. No 11 authoring
    AC is added to this plan.
  - Decision Status: RESOLVED.

- DEC-13: Subcorpus 17 (cross-cutting) status in roadmap card-count
  math.
  - Chosen Value: Treat subcorpus 17 as synthesis-only and exclude it
    from the ordinary 20-28-card-per-topic roadmap math. Track it as an
    opportunistic 0-15-card synthesis area across the whole series.
  - Rationale: The repo's directory inventory already marks
    `17_cross_cutting/` as "(multi-topic synthesis cards only)", which is
    structurally different from the 16 ordinary CFA topic areas. A fixed
    20-28 target would force artificial cards into 17 before multiple
    completed verticals exist to synthesize. The previous `INDEX.md`
    sentence saying "17 topics × 20-28 each" was therefore misleading
    rather than informative. Exclusion matches the observed roadmap:
    subcorpus 08 is complete, 06 and 07 are next, and 17 should receive a
    card only when at least two verticals produce a genuinely
    cross-cutting insight worth preserving. The revised arithmetic still
    leaves room for synthesis: 16 ordinary topics at 20-28 cards produce
    about 320-448 ordinary cards, and the optional 0-15 card synthesis
    band gives an honest upper range without pretending 17 is a normal
    topic vertical.
  - AC / Text Edit Needed: No AC gate changes are required because this
    continuation plan does not author 17. Roadmap/inventory text in
    `.claude/knowledge/INDEX.md` and `STATUS.md` has been updated from
    "17 topics × 20-28 each" to "16 ordinary topics × 20-28 each, plus
    optional 0-15 synthesis cards in 17." Keep 17 listed in navigation
    and the meta-router because it remains a valid destination when
    synthesis cards exist.
  - Decision Status: RESOLVED.

- DEC-14: AC-33 scaling latency — hard gate vs informational.
  - Chosen Value: Use 50 ms median per query as the target and 200 ms
    median per query as a hard investigation threshold. AC-33 may close
    at any recorded median latency ≤200 ms if correctness checks pass;
    >200 ms blocks closure until investigated.
  - Rationale: AC-33 is a smoke test, not a full benchmark suite, but it
    still needs a hard tripwire for obvious scaling regressions. The
    continuation ends at ≥66 cards, so a median FTS query above 200 ms on
    shared terms would be surprising enough to merit investigation even
    on non-CI hardware. At the same time, the plan records CPU, Python,
    SQLite, and median-of-5 context, and treats 50 ms only as a target,
    which avoids turning normal laptop variance into a failure. This
    compromise preserves the correctness-first nature of AC-33 while
    preventing an accidental quadratic manifest/indexing path from being
    dismissed as merely informational. It is consistent with the
    inherited manifest BitLesson: scaling checks should not assume another
    layer will catch defects, but they also should record enough machine
    context to make a latency finding interpretable.
  - AC / Text Edit Needed: AC-33 now states the resolved latency
    semantics directly and removes provisional DEC-14 wording. Keep the
    existing negative test: median latency above 200 ms per query is a
    hard scaling regression that must be investigated before closure.
  - Decision Status: RESOLVED.

## Implementation Notes

### Code Style Requirements

- Implementation code and comments must NOT contain plan-specific
  terminology such as "AC-", "Milestone", "Step", "Phase", or similar
  workflow markers.
- These terms are for plan documentation only, not for the resulting
  codebase.
- Use descriptive, domain-appropriate naming in code (e.g.
  `_check_subcorpus_authorization` rather than `_ac14_check`,
  `cross_subcorpus_link_resolver` rather than `_phase_d_helper`).

### Inherited BitLessons (apply to every new gate-tooling round)

- `BL-20260504-marker-resolution-check`: every new marker check (e.g.
  `Extends:` in style guides, `subcorpora:` matrix column,
  outline-leaf backing-card paths, rule-registry diagnostic-code
  references) must verify both syntactic presence AND target
  resolution. A regression fixture per marker class.
- `BL-20260504-manifest-source-sha256-defect`: defense-in-depth applies
  to invariants the manifest has context to verify — namely
  source-eligibility / card-row invariants (the CITE-* family). The
  manifest validator MUST mirror every CITE-* invariant the linter
  enforces. Invariants that operate on documents the manifest does not
  load (volume drafts → VOL-*, outlines → OUTLINE-*, style guides →
  STYLE-*) remain in their dedicated gates; the manifest is not the
  defense layer for them.

### Round protocol (per RLCR loop)

Each round follows the proven subcorpus-08 protocol:

1. Read the active goal-tracker.md to understand which AC + task is
   active.
2. Run `bitlesson-selector` to apply relevant lessons.
3. Apply the round's coding/analyze tasks per the task breakdown.
4. Author regression fixtures for any new gate-tooling (BitLesson
   discipline).
5. Run all 9 deterministic gates + 6 pytest entry points; confirm
   no regression.
6. Write the round summary; update goal-tracker; ask Codex for review;
   commit on AGREE/COMPLETE.

## Output File Convention

This template is used to produce the main output file (e.g., `plan.md`).

### Translated Language Variant

When `alternative_plan_language` resolves to a supported language name
through merged config loading, a translated variant of the output file
is also written after the main file. For this plan, `alternative_plan_language`
is empty in the merged config, so no translated variant is produced.

> **Note**: The Original Design Draft below is the unrefined input that
> seeded this plan. It is preserved verbatim for traceability, but its
> language (e.g. "72-card scaling profile", references to retiring 08
> content) has been superseded by the structured ACs above. Read the
> structured plan as authoritative; consult the draft only for
> historical context.

--- Original Design Draft Start ---

# CFA Quick-Read Series — Continuation Plan (post-subcorpus-08)

## Context: where we are

Subcorpus 08 (Convertible Bonds) — the project's first complete vertical — was
closed on 2026-05-04 with Codex AGREE/COMPLETE on the volume draft. The
deliverable surface is:

- 24 cards under `.claude/knowledge/08_convertible_bonds/` (band 20-28).
- Volume outline at `volumes/cfa-quick-read-cb-volume-outline.md`.
- Volume draft at `volumes/cb-volume-draft.md` (six chapters, every paragraph
  card-traced).
- Skill router at `.claude/skills/understanding-convertible-bonds/SKILL.md`.
- FTS5 manifest indexing all 24 cards atomically.

23 subsequent RLCR rounds (Rounds 5-23) have tightened gate-tooling
correctness; the deliverable surface itself has been frozen since Round 4. The
gate suite now runs 9 deterministic gates, exposes 41 diagnostic codes across
10 categories, and is backed by 80 fixture/test cases across 6 pytest entry
points. **The methodology is mature and ready to replicate.**

## What I want to build next

The natural next vertical is **subcorpus 06 (Fixed Income & Credit)**, paired
with **subcorpus 07 (Derivatives & Volatility)**, because:

- Both share the Hull, Lando, and Glasserman anchors with subcorpus 08, so
  the source-eligibility matrix needs only modest extension and the SHA256s /
  audit ratings carry over.
- Subcorpus 08's `cb-credit-spread-machinery`, `cb-default-and-recovery`,
  `cb-greeks-delta-gamma-vega`, and `cb-volatility-surface` cards are
  specializations of generic 06/07 concepts that should appear in those
  parent subcorpora and be cross-referenced from 08 (currently 08 holds the
  generic + specialty content because 06/07 don't exist yet).
- CFA L1 Vol.5 is the parent curriculum source for both 06 and 07; the
  matrix already has the Vol.5 row from subcorpus 08.

A secondary goal is to make the methodology **sustainable across all 17
verticals**. The current style guide is per-subcorpus (08 only) and the manifest
schema scales linearly; both are fine at 24 cards but need lifting before the
next ~100 cards land.

## Workflow (replicates the proven subcorpus-08 pipeline)

1. **Cross-vertical infrastructure**: extract the cross-cutting rules from
   `08_convertible_bonds/_style_guide.md` into a shared
   `.claude/knowledge/_style_guide_common.md` so per-topic guides only carry
   topic-specific overrides. Add a per-subcorpus `_style_guide.md` linter
   inheritance check (extends STYLE-001).
2. **Source-matrix extension**: add rows for fixed-income / derivatives PDFs
   the new subcorpora will cite (Brigo+Mercurio, additional CFA Vol.5
   readings, possibly Tuckman or Fabozzi if available on disk). Re-run the
   PDF audit to confirm `OK`/`GOOD` ratings before any card cites them.
3. **Subcorpus 06 dependency graph + diagram primitives + style guide**
   (gate-first; `task8a` precedes `task8b` exactly as in the original plan).
4. **Subcorpus 06 first batch** (5-8 cards, dependency-clean) + Codex
   calibration round.
5. **Subcorpus 06 remaining batches** until card count reaches 22-26
   (acceptance band).
6. **Subcorpus 06 SKILL.md, manifest entry, volume outline, volume draft,
   final Codex review** — same closure protocol as subcorpus 08.
7. **Repeat for subcorpus 07** (Derivatives & Volatility), reusing the new
   shared style guide and the extended matrix.
8. **Cross-reference back into subcorpus 08**: replace the in-08 generic
   versions of credit-spread / Greeks / volatility-surface content with
   `Repo touchpoints:` links into 06/07; re-run the manifest and re-verify
   AC-13 holds for 08.
9. **Manifest scaling check**: profile FTS5 query latency at the
   72-card mark (24 + 24 + 24); document the cadence in STATUS.md.

## Cross-vertical infrastructure goals

- **Shared style guide** (`_style_guide_common.md`) — extracted from subcorpus
  08; per-topic guides reference it.
- **PDF audit re-run cadence** — quarterly (or pre-vertical) re-runs of
  `tools/audit_pdf_quality.py` against the matrix; pipe into the retraction
  check.
- **BitLesson promotion** — `BL-20260504-marker-resolution-check` and
  `BL-20260504-manifest-source-sha256-defect` distill the failure-mode
  patterns from Rounds 0-23. They should be re-applied (and extended where
  new patterns surface) in every new vertical's gate-tooling work.
- **Documented-rule linter audit** — the Round 22 generalization (every rule
  in `_style_guide.md` / `SKILL.md` / `CLAUDE.md` should map to a specific
  diagnostic code) carries forward; new style-guide rules need their linter
  hook added in the same round they're documented.

## Open questions / design choices

- **Card boundary between 06, 07, and 08.** Currently 08 holds generic
  credit / Greeks / vol-surface content because 06/07 don't exist. Once they
  do, should the 08 cards retire those generic surfaces and become pure
  specializations, or keep them with `Repo touchpoints:` cross-links? Trade-off:
  retirement keeps 08 lean but removes self-contained narrative; cross-links
  preserve the in-08 reading flow at the cost of duplicated maintenance.
- **Order between 06 and 07.** 06 (Fixed Income) is logically prior — 07
  (Derivatives) builds on it — but 07's Hull anchor is already deeply mined
  by 08. Open whether to author 06 first end-to-end then 07, or interleave.
- **Volume-draft length scaling.** The CB volume draft is ~120 KB; 06 may
  be longer because it spans yield curves, durations, MBS, credit spreads,
  and structured products. Open whether to split 06 into two volumes (FI
  proper vs. credit) or hold the line at one volume per topic area as DEC-1
  established.
- **Cross-volume citation policy.** When a 06 paragraph cites an 08 card by
  anchored relative-path link, the volume-citations checker needs to accept
  cross-subcorpus targets. Currently `check_volume_citations.py` only validates
  in-subcorpus links; this needs extension before the first cross-link lands.

## Hard constraints (from CLAUDE.md and prior decisions)

1. **No worked numerical calculations** in deliverable cards or volume drafts.
2. **Every distilled fact** carries a PDF + page citation back to the matrix.
3. **ASCII diagrams only** — Critical Rule 3.
4. **EPUB-blacklist** (DEC-2) — Maitland 2022 EPUB and the 攻守 EPUB stay
   non-quotable until clean PDF editions are sourced.
5. **Topic-first directory layout** — the 17 topic areas in
   `_corpus_planning/02_recommended_books.md` are authoritative.
6. **No paraphrase of math beyond the source's own rigor.**
7. **Gate-first sequencing** — every subcorpus authors its dependency graph,
   diagram primitives, and style guide BEFORE any card lands.
8. **Codex calibration** at the first-batch boundary of every new subcorpus
   (matches subcorpus 08's Round 0 protocol).
9. **Final cross-vertical Codex review** at AC-13 closure of every new
   subcorpus, until AGREE/COMPLETE.

## Acceptance — what done looks like for this continuation plan

The continuation plan is complete when:

- Subcorpus 06 has ≥22 cards, an outline, a volume draft, and a Codex
  AGREE/COMPLETE verdict.
- Subcorpus 07 has ≥20 cards, an outline, a volume draft, and a Codex
  AGREE/COMPLETE verdict.
- A shared `_style_guide_common.md` exists; per-topic guides reference it;
  the linter enforces inheritance.
- The source-eligibility matrix carries rows for every PDF cited by 06 / 07
  (with current SHA256s and audit ratings).
- Subcorpus 08's content is reviewed for cross-link opportunities into 06 /
  07 (without breaking AC-13 closure).
- All 9 deterministic gates and the pytest suite pass on `main` after the
  loop.

The roadmap deliberately does **not** attempt all 16 remaining subcorpora in
one plan — at the current per-vertical rate (≈4 build rounds + ≈19 defensive
rounds) two new verticals plus shared infrastructure is a realistic ceiling
for one continuation cycle.

--- Original Design Draft End ---
