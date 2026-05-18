# CFA Quick-Read Series — FRA Closure Plan v6 (AC-82 + AC-83 + Anti-Drift Hardening)

## Goal Description

Close out the Financial Reporting and Analysis (FRA, subcorpus 03) mainline RLCR work via a narrowly-scoped fresh loop after the prior v5 loop hit the mainline drift circuit breaker at Round 21. The fresh loop runs a paced two-round structure that defends against re-opening the prior drift cycle:

- **Round 0**: Codex re-verifies AC-81 (FRA volume draft) against the post-Option-D state where chapter leads use `[Backing card](../.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md#chapter-N-overview)` links to the new auxiliary file at `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md`. The Round 0 verdict gates Round 1.
- **Round 1**: AC-82 (Codex final cross-vertical AGREE/COMPLETE review focused on FRA boundaries plus the 4 named 05 Equity cards / 5 future-03 dispositions per `_future_03_resolution.md`) closes first, then AC-83 (smoke test extension + INDEX `## Status` promotion to "Six Codex-verified-complete verticals"), AC-83A (Round 1 evidence + STATUS.md / CLAUDE.md refresh + goal-tracker bump), and AC-83B (deterministic `_chapter_overviews.md` coverage check as a new `lint_cards.py` diagnostic).

Out of scope (carry-forward Blocking Side Issues, not addressed in this loop):

- AC-84 (04 Corporate Finance sourcing closure) — blocked on user-supplied 04 anchor PDF.
- Plan-reconciliation impasse (the v5 plan at `plans/cfa-quick-read-kb-plan-v5.md` still records DEC-1..DEC-5 as PENDING; tracked-plan reconciliation requires user authorization for `/humanize:cancel-rlcr-loop`). The fresh loop continues on Path B (goal-tracker authoritative).
- AC-81 line-target findings on already-passing-gates paragraphs (the new loop must NOT reopen line-target findings unless AC-81 gates regress).

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-81R: Re-verify AC-81 post-Option-D state in Round 0 as a hard gate before AC-82 / AC-83 work begins.
  - Positive Tests:
    - All 6 chapter leads in `volumes/fra-volume-draft.md` end with the literal form `[Backing card](../.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md#chapter-N-overview)` (full path; not a shortened form).
    - `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` has 6 sections with heading slugs `chapter-1-overview` through `chapter-6-overview`; each section body contains per-card paragraphs ending in `**Source:**` markers; the union of card references across the 6 sections covers all 24 fra-* card basenames.
    - `python3 scripts/kb/lint_cards.py --check-document volumes/fra-volume-draft.md --strict` exits 0.
    - `python3 scripts/kb/check_volume_citations.py volumes/fra-volume-draft.md --strict` exits 0.
    - Codex's expanded plan-label audit (`rg -n '\bAC-[0-9]+|\bDEC-[0-9]+|\bVOL-[0-9]+|\bv[0-9]+|\bultimate-goal\b|\bFM[0-9]+|\bSource Stance\b|_corpus_planning|per-subcorpus|goal-tracker|rule-registry|audit pattern|audit discipline|algebra-direction-check' volumes/fra-volume-draft.md`) returns 0 matches.
    - The full 13-gate deterministic stack exits 0; aggregate manifest count is 138.
    - Draft size is in the 80–110 KB band (≥ 80000 bytes, ≤ 112640 bytes).
    - Codex's Round 0 verdict is `AGREE/COMPLETE`. (Per DEC-3, Codex MAY also issue informational `OPTIONAL_IMPROVEMENTS`; these do NOT block AC-81R PASS unless they identify current gate failures.)
  - Negative Tests:
    - If any chapter lead reverts to a `**Source:**` line that cites a single narrow source under a multi-source-family active claim, AC-81R fails (the structural drift defense is broken).
    - If `_chapter_overviews.md` is renamed or any of its 6 chapter-overview heading slugs fails to resolve, `check_volume_citations.py --strict` exits ≠ 0 and AC-81R fails.
    - If Codex Round 0 review returns `REQUIRED_CHANGES`, Round 1 (AC-82 / AC-83 / AC-83A / AC-83B) MUST NOT start until those changes are applied and a second Round-0-style verification round verdicts PASS.
    - If any FRA card basename is missing from `_chapter_overviews.md`'s 6 sections, AC-81R fails (manual coverage check); this defect class is also caught by AC-83B's deterministic check once that lands.

- AC-82: Codex final cross-vertical AGREE/COMPLETE review of the FRA closure surface, scoped per DEC-2 to full 138-card visibility with findings limited to 24 FRA cards + 4 named 05 Equity cards / 5 future-03 disposition rows.
  - Positive Tests:
    - Codex review artifact written at `.humanize/rlcr/<fresh-loop>/round-1-codex-final-review.md` (no `-ac82` suffix; matches the goal-tracker's deferral language).
    - Verdict is `AGREE/COMPLETE` (no required changes) OR `AGREE_WITH_CHANGES_APPLIED` (changes inline-applied + 13-gate stack re-run within Round 1 before AC-83 starts). Both close AC-82.
    - Review explicitly verifies: the 24 fra-* cards remain Layer-9-aligned; the 4 named 05 Equity cards (`eq-fcfe-fcff-decomposition.md`, `eq-share-count-and-per-share-effects.md`, `eq-sum-of-parts-valuation.md`, `eq-industry-and-sector-factor-models.md`) carry no remaining `future-03` references; the 5 disposition rows in `.claude/knowledge/03_financial_reporting_analysis/_future_03_resolution.md` are RESOLVED-by-FRA or OUT-OF-SCOPE.
    - Pre-review evidence (produced by `task82-evidence`): `rg -n 'future-03' .claude/knowledge/05_equity/*.md` returns 0; the 5 disposition rows are enumerated with their resolved status in the Round 1 summary.
    - Codex sees the full 138-card surface (per DEC-2: full visibility) but its findings are scoped to FRA + the 4 named 05 cards; the review does NOT re-audit 06 / 07 / 08 / 09 card content.
    - Verdict captured in the Round 1 summary with command/exit evidence.
  - Negative Tests:
    - If the Codex review artifact is missing or the verdict is `DISAGREE` / `REQUIRED_CHANGES_NOT_APPLIED`, AC-82 fails.
    - If the review surfaces `REQUIRED_CHANGES` on AC-81 line targets that pass current gates (i.e., reopens the prior drift cycle), AC-82 escalates as a Round 1 remediation pass and must NOT close until the changes are applied (or the user explicitly overrides Path B).
    - If the review expands findings to 06 / 07 / 08 / 09 card-content audit, AC-82 fails (scope creep).
    - If any of the 4 named 05 Equity cards still contains a `future-03` reference, AC-82 fails.

- AC-83: Manifest scaling smoke test extension + `.claude/knowledge/INDEX.md` `## Status` block promotion to "Six Codex-verified-complete verticals".
  - Positive Tests:
    - `scripts/kb/smoke_manifest_scaling.py` is updated as follows:
      - `MIN_CARDS = 114` → `MIN_CARDS = 136` (per DEC-1: lower-bound floor matching goal-tracker DEC-4's 22-card minimum FRA contribution; `114 + 22 = 136`).
      - New `FRA_SUBCORPUS = "03_financial_reporting_analysis"` constant added.
      - `_expected_hit` predicate gains a new `fra_required` branch returning `FRA_SUBCORPUS in hit_subcorpora` (mirrors `equity_required`).
      - `_expected_hit` gains a new `cross_vertical_03_required` branch returning `FRA_SUBCORPUS in hit_subcorpora` (other subcorpora may also appear; mirrors `cross_vertical_05_required`).
      - `QUERY_SPEC` is extended with 10 query tuples:
        - 8 `fra_required`: `accrual` (FTS `accrual`), `inventory` (FTS `inventory`), `deferred tax` (FTS `deferred AND tax`), `cash flow statement` (FTS `"cash flow statement"`), `reporting quality` (FTS `"reporting quality"`), `Penman` (FTS `Penman`), `DuPont` (FTS `DuPont`), `earnings quality` (FTS `"earnings quality"`).
        - 2 `cross_vertical_03_required`: `IFRS` (FTS `IFRS`), `GAAP` (FTS `GAAP`).
      - Smoke-test docstring + failure-message labels updated from AC-66 carry-forward language to reference AC-83.
    - A fresh manifest build (`python3 scripts/kb/build_manifest.py --quiet --retraction-check`) precedes the smoke test and exits 0; manifest reports 138 cards.
    - `python3 scripts/kb/smoke_manifest_scaling.py` exits 0; the 8 `fra_required` queries each hit `03_financial_reporting_analysis`; the 2 `cross_vertical_03_required` queries each include `03_financial_reporting_analysis` in hits; median per-query latency < 50 ms (DEC-14 hard threshold 200 ms).
    - Round 1 records dry-run evidence per Codex's optional improvement: per-query hit counts and per-query hit-subcorpora distribution, so any zero-hit query is auditable.
    - `.claude/knowledge/INDEX.md` `## Status` block opening line is changed from "Five Codex-verified-complete verticals" to "Six Codex-verified-complete verticals"; the per-vertical roster is updated to include 03 (Financial Reporting & Analysis) alongside 08, 06, 07, 09, 05. Targeted by heading slug, not by absolute line number (line numbers were 93–116 at v6 plan creation but are not durable plan requirements).
    - The full 13-gate deterministic stack exits 0 after the changes; manifest count holds at 138.
  - Negative Tests:
    - If `MIN_CARDS` is bumped before the smoke test passes, OR if `INDEX.md` `## Status` is promoted to "Six" without a passing smoke-test run, AC-83 fails (gate ordering violation).
    - If the smoke test exits ≠ 0 (any `fra_required` query missing 03; any `cross_vertical_03_required` query missing 03; or median latency > 50 ms), AC-83 fails and the INDEX MUST NOT be promoted in the same commit.
    - If the 10 FRA query tuples or the new `fra_required` / `cross_vertical_03_required` kind branches are not present in the script after Round 1, AC-83 fails.
    - If the AC-83 docstring/labels still reference AC-66 instead of AC-83, AC-83 fails (cosmetic drift).

- AC-83A: Round 1 summary evidence chain + STATUS.md / CLAUDE.md refresh (per DEC-5) + goal-tracker bump.
  - Positive Tests:
    - `.humanize/rlcr/<fresh-loop>/round-1-summary.md` records, at minimum: the actual manifest card count from `build_manifest.py`; the AC-82 Codex review verdict + artifact path + REQUIRED_CHANGES applied (if any); per-query hit subcorpora and median latency from the smoke run; the `INDEX.md` `## Status` block before/after diff; the AC-83B coverage-check command + exit code (see AC-83B); the full 13-gate deterministic stack exit codes; the `STATUS.md` / `CLAUDE.md` / `README.md` diff summary.
    - `STATUS.md` is refreshed: header date, `## What is done` section enumerates 6 Codex-verified-complete verticals (08, 06, 07, 09, 05, 03), and any roadmap counts that mention card totals are updated to 138 (current manifest).
    - `CLAUDE.md` "Current state" line near the top is refreshed to reflect 6 complete verticals and the post-Option-D AC-81 state including the new `_chapter_overviews.md` auxiliary file.
    - `README.md` Status callout is refreshed in lockstep with `CLAUDE.md`.
    - Goal-tracker is bumped: Plan Version → ≥ 1.40; task82 / task83 / task83A / task83B marked completed; AC-82 / AC-83 / AC-83A / AC-83B evidence rows added under `### Completed and Verified`; `### Plan Evolution Log` records 2 new rows (Round 0 verification, Round 1 close).
  - Negative Tests:
    - If the Round 1 summary is missing any of the 6 evidence categories (manifest count, AC-82 verdict, smoke output, INDEX diff, STATUS/CLAUDE/README diff, AC-83B exit), AC-83A fails.
    - If `STATUS.md`, `CLAUDE.md`, or `README.md` is not refreshed in lockstep with the INDEX promotion, AC-83A fails (state-snapshot drift).
    - If the goal-tracker is not bumped (Plan Version unchanged) or the `### Completed and Verified` section lacks evidence rows for AC-82 / AC-83 / AC-83A / AC-83B, AC-83A fails.

- AC-83B: Deterministic `_chapter_overviews.md` coverage check (new `lint_cards.py` diagnostic, per DEC-4).
  - Positive Tests:
    - A new diagnostic code (suggested name: `TRANS-001`) is added to `scripts/kb/lint_cards.py`, surfacing under `--check-document` mode (or a dedicated `--check-chapter-overviews` mode if the existing structure does not fit) and emitting an ERROR when:
      - A volume draft contains a chapter lead with a `[Backing card](.../_chapter_overviews.md#chapter-N-overview)` link, AND
      - The target `_chapter_overviews.md` section does not collectively contain enough `**Source:**` markers (≥1 per card claimed in the chapter lead's body) to support the multi-card claim, OR
      - Any FRA card basename in the chapter's dependency-graph batch is missing from the corresponding chapter-overview section.
    - The diagnostic implementation reuses or generalizes `_collect_sourced_sections` from `scripts/kb/check_volume_citations.py` (lines 93–125) for the section-walk logic.
    - At least one new pytest test in `scripts/kb/tests/` exercises the diagnostic against the live `volumes/fra-volume-draft.md` + `_chapter_overviews.md` pair (positive case: passes when all 24 fra-* cards are covered) and against a synthetic fixture removing one card from the overview (negative case: TRANS-001 fires).
    - `python3 scripts/kb/lint_cards.py --check-document volumes/fra-volume-draft.md --strict` continues to exit 0 with the new diagnostic active (the post-Option-D state already covers all 24 cards across the 6 chapter overviews).
    - The full 13-gate deterministic stack still exits 0 with the new diagnostic active.
  - Negative Tests:
    - If `_chapter_overviews.md` is edited to drop one card's coverage, the new diagnostic fires (TRANS-001 ERROR) and the strict gate exits ≠ 0.
    - If the diagnostic is added but the corresponding pytest test is missing, AC-83B fails (no deterministic regression coverage).
    - If the diagnostic resolves to a chained backing-card link (A → B → C), it must NOT silently follow the chain; the discipline is one-level transitivity only. (Documented constraint per the BitLesson note in Implementation Notes.)

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

- Two-round paced close: Round 0 = Codex Round-0 verification of AC-81R with `OPTIONAL_IMPROVEMENTS` permitted; Round 1 = AC-82 final review (full 138-card visibility / scoped findings) → AC-83 mechanical close → AC-83A summary + STATUS / CLAUDE / README refresh + goal-tracker bump → AC-83B new lint diagnostic with regression test.
- The Round 1 summary records the full evidence chain (commands, exits, latencies, INDEX diff, STATUS / CLAUDE / README diffs, AC-83B exit, Codex verdict + applied changes).
- Goal-tracker entries record the round delta in the Plan Evolution Log + task82 / task83 / task83A / task83B transitions; Plan Version bumped to ≥ 1.40.

### Lower Bound (Minimum Acceptable Scope)

- Two rounds in the artifact tree (`round-0-*` + `round-1-*` files).
- AC-81R verified before AC-82 starts (Round 0 verdict captured in `round-0-codex-review.md` or equivalent).
- AC-82 verdict captured as a Codex review artifact at `round-1-codex-final-review.md`.
- AC-83 smoke script update + smoke run + INDEX promotion all land in Round 1 if and only if AC-82 verdicts AGREE.
- AC-83B diagnostic + at least one pytest test added; full 13-gate stack still exits 0.
- AC-83A: Round 1 summary written; STATUS / CLAUDE / README refreshed; goal-tracker bumped.

### Allowed Choices

- Can use:
  - Paced 2-round structure (primary direction) OR a collapsed Round 0 preflight checklist embedded in Round 1 (alt; but the Round 0 verdict must still be recorded as a separate artifact for drift defense).
  - `fra_required` query kind for FRA-only terms; `cross_vertical_03_required` (analogous to existing `cross_vertical_05_required`) for legitimate bridge terms (`IFRS`, `GAAP`).
  - For the new `lint_cards.py` diagnostic (AC-83B): either extend the existing `--check-document` mode with TRANS-001, or introduce a dedicated `--check-chapter-overviews` mode. Either works as long as the diagnostic surfaces under the standard linter invocation surface and a pytest fixture exercises positive + negative cases.
  - For `_collect_sourced_sections` reuse (AC-83B): import from `check_volume_citations.py`, refactor into a shared helper module, or duplicate the logic into `lint_cards.py` if cross-script imports are awkward. All three are acceptable; the choice is implementation-time.
- Cannot use:
  - Reopening AC-81 line-target findings on already-passing-gates paragraphs (this is the explicit drift-defense constraint).
  - Promoting `INDEX.md` `## Status` block before the smoke test passes.
  - Expanding AC-82 scope to a full re-audit of 06 / 07 / 08 / 09 card content.
  - Modifying `plans/cfa-quick-read-kb-plan-v5.md` (still under reconciliation impasse / Path B).
  - Modifying or deleting `_chapter_overviews.md` such that any of its 6 chapter-overview heading slugs break.
  - Chaining backing-card links (A → B → C); AC-83B's diagnostic enforces one-level transitivity only.

> **Note**: This plan resolves DEC-1 (MIN_CARDS = 136), DEC-2 (full visibility / scoped findings), DEC-3 (verdict + OPTIONAL_IMPROVEMENTS allowed), DEC-4 (add deterministic coverage check this loop), and DEC-5 (refresh STATUS / CLAUDE in Round 1) explicitly per the user's gen-plan-phase decisions. The path boundaries reflect those resolved decisions.

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

**Round 0 (verification gate):**

1. Run AC-81 gates and capture exits:
   - `python3 scripts/kb/lint_cards.py --check-document volumes/fra-volume-draft.md --strict`
   - `python3 scripts/kb/check_volume_citations.py volumes/fra-volume-draft.md --strict`
2. Run the full 13-gate deterministic stack; capture per-gate exits.
3. Confirm manifest count = 138, draft size ∈ [80000, 112640].
4. Run Codex's expanded plan-label audit; confirm 0 matches.
5. Manually verify all 6 chapter leads in `volumes/fra-volume-draft.md` use the literal `[Backing card](../.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md#chapter-N-overview)` form.
6. Manually verify `_chapter_overviews.md` covers all 24 FRA card basenames across its 6 chapter-overview sections.
7. Capture Codex's Round 0 verdict in `.humanize/rlcr/<fresh-loop>/round-0-codex-review.md` (AGREE/COMPLETE → unblock Round 1; OPTIONAL_IMPROVEMENTS allowed and recorded but not blocking).

**Round 1 (close gate):**

1. AC-82 evidence (`task82-evidence`): run `rg -n 'future-03' .claude/knowledge/05_equity/*.md` and confirm 0 matches; enumerate the 5 disposition rows in `_future_03_resolution.md` with their RESOLVED-by-FRA / OUT-OF-SCOPE status.
2. AC-82 (`task82-codex`): frame Codex's review prompt with explicit DEC-2 scope (full 138-card visibility / scoped findings on 24 FRA + 4 named 05 cards / 5 dispositions); capture verdict in `.humanize/rlcr/<fresh-loop>/round-1-codex-final-review.md`.
3. If verdict is `AGREE_WITH_CHANGES_APPLIED`, apply changes inline; re-run the 13-gate stack; only then proceed.
4. AC-83 mechanical changes (`task83-script`):
   - `scripts/kb/smoke_manifest_scaling.py`:
     - Bump `MIN_CARDS` from 114 to 136.
     - Add `FRA_SUBCORPUS = "03_financial_reporting_analysis"` constant.
     - Extend `_expected_hit` with `fra_required` and `cross_vertical_03_required` branches.
     - Append the 10 FRA query tuples (8 `fra_required` + 2 `cross_vertical_03_required`).
     - Update docstring + failure-message labels to reference AC-83.
5. `task83-manifest`: run `python3 scripts/kb/build_manifest.py --quiet --retraction-check`; verify 138 cards.
6. `task83-smoke`: run `python3 scripts/kb/smoke_manifest_scaling.py`; capture per-query hit subcorpora + median latency (record in Round 1 summary).
7. `task83-index`: promote `.claude/knowledge/INDEX.md` `## Status` block ("Five" → "Six"; add 03 to the per-vertical roster).
8. `task83b-trans001`: implement TRANS-001 diagnostic in `scripts/kb/lint_cards.py`; add pytest test under `scripts/kb/tests/`; rerun the 13-gate stack (must still exit 0).
9. `task83a-docs`: refresh `STATUS.md` (header date, "What is done" section, roadmap counts), `CLAUDE.md` ("Current state" line), and `README.md` (Status callout) in lockstep.
10. `task83a-summary`: write `round-1-summary.md` with the full evidence chain.
11. Update goal-tracker (Plan Version, task82 / task83 / task83A / task83B transitions, Plan Evolution Log rows for Round 0 + Round 1).
12. Commit.

### Relevant References

- `volumes/fra-volume-draft.md` — the FRA volume draft (post-Option-D state, 80712 bytes, 6 chapters, 24 leaves; chapter leads at lines around 83–93, 282–289, 444–448, 769–773, 1058–1063, 1226–1231).
- `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` — auxiliary file with 6 chapter-overview sections; per-card `**Source:**` markers in each section body.
- `scripts/kb/smoke_manifest_scaling.py` — current `MIN_CARDS = 114` (line 75); existing kinds: `shared`, `equity_required`, `cross_vertical_05_required` (lines 89–166); failure-message paths at lines 242–246, 281–296, 319, 365.
- `scripts/kb/check_volume_citations.py` — implements `_collect_sourced_sections` (lines 93–125) and `_has_resolvable_anchored_link` (lines 136–149) for backing-card transitivity; `--strict` mode at lines 311–320.
- `scripts/kb/lint_cards.py` — implements `_is_auxiliary_file` at line 1252 (skips `_*.md`, `INDEX.md`, `README.md`); existing `--check-document` mode is the natural extension point for AC-83B's TRANS-001 diagnostic.
- `.claude/knowledge/INDEX.md` — current `## Status` block reads "Five Codex-verified-complete verticals"; targeted promotion is by heading slug.
- `.claude/knowledge/03_financial_reporting_analysis/_future_03_resolution.md` — the 4 named 05 Equity cards / 5 future-03 disposition rows (lines 95–199 contain the dispositions; summary at lines 187–199).
- `.humanize/rlcr/2026-05-06_22-32-18/` — the prior loop's Round 0..21 + post-21 Option D artifacts (artifact-naming precedent).
- `.humanize/rlcr/2026-05-06_22-32-18/goal-tracker.md` — the authoritative reconciliation under Path B (currently Plan Version 1.39).
- `.humanize/rlcr/2026-05-06_22-32-18/round-7-gate-stack-closure.md` — gate-stack-closure artifact pattern (149 lines; 13 deterministic gates + manifest count + DENS-001 fixture + 6 carry-forward audits).
- `STATUS.md`, `CLAUDE.md`, `README.md` — checked-in documentation that needs refresh per AC-83A (DEC-5).

## Dependencies and Sequence

### Milestones

1. **M0: Round 0 verification (AC-81R)**
   - Phase A: Run AC-81 gates + 13-gate stack; capture exit codes.
   - Phase B: Manual verification of 6 chapter leads + `_chapter_overviews.md` 24-card coverage.
   - Phase C: Codex Round-0 review; capture verdict (AGREE/COMPLETE or REQUIRED_CHANGES). OPTIONAL_IMPROVEMENTS recorded but non-blocking per DEC-3.

2. **M1: Round 1 close (AC-82 + AC-83 + AC-83A + AC-83B)**
   - Phase A: AC-82 evidence (`rg`-grep of 05 Equity cards + 5 disposition row enumeration) → AC-82 Codex final review (full visibility / scoped findings) → capture verdict.
   - Phase B: AC-83 smoke script update (MIN_CARDS, FRA_SUBCORPUS, fra_required, cross_vertical_03_required, 10 query tuples, docstring/labels).
   - Phase C: Fresh manifest build; smoke test run; per-query evidence captured.
   - Phase D: AC-83B new lint diagnostic (TRANS-001) + pytest fixture; full 13-gate stack rerun.
   - Phase E: AC-83 INDEX `## Status` promotion (gates on Phase C smoke PASS + Phase D 13-gate stack PASS).
   - Phase F: AC-83A STATUS / CLAUDE / README refresh + goal-tracker bump + Round 1 summary + commit.

Dependencies: M1.A blocks on M0.C verdict AGREE. M1.E blocks on M1.B + M1.C + M1.D all PASS. M1.F blocks on M1.A + M1.B + M1.C + M1.D + M1.E all PASS.

## Task Breakdown

Each task includes exactly one routing tag:
- `coding`: implemented by Claude
- `analyze`: executed via Codex (`/humanize:ask-codex`)

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|-----------|
| task81r-gates | Run AC-81 gates (`lint_cards.py --check-document --strict`, `check_volume_citations.py --strict`); capture exits | AC-81R | coding | - |
| task81r-stack | Run full 13-gate deterministic stack; verify manifest count 138, draft size ∈ [80000, 112640] | AC-81R | coding | task81r-gates |
| task81r-audit | Run Codex's expanded plan-label audit; verify 0 matches | AC-81R | coding | task81r-stack |
| task81r-coverage | Manually verify 6 chapter leads use literal backing-card form + `_chapter_overviews.md` covers all 24 FRA card basenames | AC-81R | coding | task81r-audit |
| task81r-codex | Codex Round 0 verification review against captured evidence; verdict AGREE/COMPLETE (OPTIONAL_IMPROVEMENTS allowed, non-blocking per DEC-3) | AC-81R | analyze | task81r-coverage |
| task82-evidence | Verify `rg -n 'future-03' .claude/knowledge/05_equity/*.md` returns 0; enumerate the 5 disposition rows in `_future_03_resolution.md` with RESOLVED-by-FRA / OUT-OF-SCOPE status | AC-82 | coding | task81r-codex |
| task82-codex | Codex final cross-vertical review (full 138-card visibility / scoped findings on 24 FRA + 4 named 05 cards / 5 dispositions per DEC-2); verdict AGREE/COMPLETE or AGREE_WITH_CHANGES_APPLIED | AC-82 | analyze | task82-evidence |
| task83-script | Update `scripts/kb/smoke_manifest_scaling.py`: `MIN_CARDS=136`, `FRA_SUBCORPUS` constant, `fra_required` + `cross_vertical_03_required` branches in `_expected_hit`, 10 query tuples (8 + 2), AC-83 docstring/labels | AC-83 | coding | task82-codex |
| task83-manifest | Run `python3 scripts/kb/build_manifest.py --quiet --retraction-check`; verify 138 cards | AC-83 | coding | task83-script |
| task83-smoke | Run `python3 scripts/kb/smoke_manifest_scaling.py`; capture per-query hit subcorpora + median latencies | AC-83 | coding | task83-manifest |
| task83b-trans001 | Implement TRANS-001 diagnostic in `scripts/kb/lint_cards.py`; reuse / generalize `_collect_sourced_sections` from `check_volume_citations.py`; add positive + negative pytest fixtures under `scripts/kb/tests/` | AC-83B | coding | task83-smoke |
| task83b-stack | Re-run full 13-gate deterministic stack with TRANS-001 active; verify all gates exit 0 | AC-83B | coding | task83b-trans001 |
| task83-index | Promote `.claude/knowledge/INDEX.md` `## Status` block ("Five" → "Six"; add 03 to roster); re-run 13-gate stack | AC-83 | coding | task83b-stack |
| task83a-docs | Refresh `STATUS.md` (header date, "What is done" section, roadmap counts), `CLAUDE.md` ("Current state" line), and `README.md` (Status callout) in lockstep with the INDEX promotion | AC-83A | coding | task83-index |
| task83a-summary | Write Round 1 summary at `.humanize/rlcr/<fresh-loop>/round-1-summary.md` with full evidence chain (manifest count, AC-82 verdict, smoke output, INDEX diff, STATUS/CLAUDE/README diffs, TRANS-001 exit, 13-gate exits) | AC-83A | coding | task83a-docs |
| task83a-tracker | Bump goal-tracker Plan Version to ≥ 1.40; transition task82 / task83 / task83A / task83B to completed; add evidence rows under `### Completed and Verified` for AC-82 / AC-83 / AC-83A / AC-83B; add 2 Plan Evolution Log rows (Round 0 + Round 1) | AC-83A | coding | task83a-summary |
| task83a-commit | Atomic commit: smoke script + INDEX + STATUS + CLAUDE + README + goal-tracker + new TRANS-001 diagnostic + pytest + Round 0/1 artifacts | AC-83A | coding | task83a-tracker |

## Claude-Codex Deliberation

### Agreements

- Round 0 AC-81R hard gate is reasonable; AC-81 is still pending fresh Codex verification after Option D.
- AC-82 → AC-83 ordering aligns with v5 plan task dependencies.
- Fresh `build_manifest.py --quiet --retraction-check` before the smoke test is required (smoke script reads the sqlite manifest, which is gitignored and can be stale).
- Backing-card full-path link form `../.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md#chapter-N-overview` matches current draft form across all 6 chapter leads.
- `_chapter_overviews.md` is correctly auxiliary (filename `_`-prefixed; skipped by `lint_cards.py:_is_auxiliary_file`).
- Smoke-script update surface correctly identified: `MIN_CARDS = 114`, FRA_SUBCORPUS constant addition, `_expected_hit` branch additions.
- AC-82 verdict acceptance for `AGREE/COMPLETE` and `AGREE_WITH_CHANGES_APPLIED` (with gates re-run before AC-83) is implementation-ready.
- The revised 10-query AC-83 set is execution-safe on the current manifest (all 10 produce nonzero hits; all require/include `03_financial_reporting_analysis`).
- `task82-evidence` ordering before `task82-codex` lets AC-82 consume evidence rather than produce it.
- One-level backing-card transitivity is the correct discipline; chained links are forbidden.

### Resolved Disagreements

- **AC-82 scope precision**: Claude initially proposed "24 FRA + 4 future-03 references"; Codex pointed out this is imprecise because `_future_03_resolution.md:95-160` shows 4 named 05 cards but 5 dispositions (`eq-sum-of-parts-valuation.md` carries two deferrals). Resolution: AC-82 scope reads "24 FRA cards + 4 named 05 Equity cards / 5 future-03 disposition rows", with explicit verification of all 5 outcomes per `_future_03_resolution.md:189-199`.
- **AC-83 query block uniformity**: Claude proposed 10 `fra_required` queries; Codex pointed out `IFRS` and `GAAP` are bridge terms where 05 may legitimately also hit (per `plans/cfa-quick-read-kb-plan-v5.md:201-202`). Resolution: split the 10 tuples into 8 `fra_required` + 2 `cross_vertical_03_required` (the latter mirrors the existing `cross_vertical_05_required` kind).
- **MIN_CARDS value**: Claude initially proposed `{136 | 138}` as DEC-1; Codex pointed out this is not implementation-ready (single constant in script). Resolution: DEC-1 RESOLVED to `MIN_CARDS = 136` (per goal-tracker DEC-4: `AC-77 / AC-83 floor recalculated to MIN_CARDS = 114 + 22 = 136`; preserves 22-card lower-bound headroom for the 22–26 cards band).
- **FTS query forms for `ratio analysis` and `financial reporting quality`**: Codex empirically tested both against the live manifest and found 0 hits. Resolution: replace `financial reporting quality` with label `reporting quality` and FTS query `"reporting quality"` (quoted phrase; matches `fra-reporting-quality-framework.md`); replace `ratio analysis` with label `DuPont` and FTS query `DuPont` (matches `fra-ratio-decomposition-dupont.md`).
- **Task ordering for AC-82 evidence**: Codex pointed out that pre-AC-82 evidence (the `rg`-grep + 5-disposition enumeration) must run BEFORE the Codex review consumes it. Resolution: renamed `task83-evidence` to `task82-evidence`; reordered to run after `task81r-codex` and before `task82-codex`.
- **AC-82 artifact naming**: Claude proposed `round-1-codex-final-review-ac82.md`; Codex pointed out the goal-tracker (`.humanize/rlcr/2026-05-06_22-32-18/goal-tracker.md:223`) expects the form `round-N-codex-final-review.md`. Resolution: drop the `-ac82` suffix.
- **AC-83 docstring / failure-message updates**: Codex required these are explicit AC-83 evidence (not implicit). Resolution: included in the AC-83 positive tests.
- **`cross_vertical_03_required` semantics**: Codex's round-2 review suggested generalizing the description from "05 may also appear" to "other subcorpora may also appear". Resolution: applied; the kind branch's contract is "03 must appear in hits; other subcorpora may also appear in the same hit row".
- **INDEX line-number anchors**: Codex flagged that line numbers (currently 93–116) are not durable. Resolution: AC-83 targets the `## Status` block by heading slug; line numbers are noted as anchors at v6 plan creation but not durable plan requirements.

### Convergence Status

- **Final Status**: `converged`
- Convergence reached in 2 rounds (v1 → v2 → v3); Codex round-3 verdict: "Convergence is reached" with no remaining REQUIRED_CHANGES or DISAGREE items.

## Pending User Decisions

> **Note**: This plan's `DEC-1`..`DEC-5` are scoped to the v6 close loop and are distinct from the v5 goal-tracker's resolved `DEC-1`..`DEC-5` (CFA 2022 / Hybrid stance / Re-teach valuation / 22–26 cards / Include AC-84). Reference the goal-tracker for v5 DEC values when contextually needed.

All 5 v6 DECs are RESOLVED at plan-generation time per the user's gen-plan-phase decisions.

- DEC-1: Smoke-test `MIN_CARDS` floor for AC-83
  - Claude Position: `MIN_CARDS = 136` (loose floor; allows 2-card retraction headroom; matches the user's draft).
  - Codex Position: `MIN_CARDS = 138` (exact current count; tighter regression detection).
  - Tradeoff Summary: Loose floor (136) tolerates legitimate retraction events without breaking the smoke test but allows up to 2 cards of silent shrinkage; tight floor (138) detects any shrinkage but breaks under the AC-67 retraction-trigger contract if a card is legitimately retracted.
  - Decision Status: **RESOLVED — `MIN_CARDS = 136`** (per goal-tracker DEC-4: `AC-77 / AC-83 floor recalculated to MIN_CARDS = 114 + 22 = 136`; preserves the 22-card lower-bound headroom for the 22–26 cards band; consistent with v5 plan reconciliation).

- DEC-2: AC-82 review scope discipline
  - Claude Position: Codex sees the full 138-card surface but its findings are scoped to 24 FRA cards + 4 named 05 Equity cards / 5 future-03 disposition rows.
  - Codex Position: Hard 28-card scope — Codex does not visit other subcorpora's cards beyond the 4 named 05 cards.
  - Tradeoff Summary: Full visibility / scoped findings catches accidental cross-vertical leakage; hard scope is more efficient but may miss unrelated regressions.
  - Decision Status: **RESOLVED — Full visibility, scoped findings** (user's gen-plan-phase decision).

- DEC-3: Round 0 edit authority
  - Claude Position: Round 0 may issue REQUIRED_CHANGES on AC-81R if gates fail; OPTIONAL_IMPROVEMENTS on AC-81 are recorded but do NOT block Round 1.
  - Codex Position: Round 0 issues only verdict AGREE/COMPLETE or REQUIRED_CHANGES; OPTIONAL_IMPROVEMENTS are deferred to a separate post-AC-83 hardening pass.
  - Tradeoff Summary: Permissive Round 0 catches near-defects but risks scope creep; strict Round 0 stays narrow but may queue work that Round 1 then has to address.
  - Decision Status: **RESOLVED — Verdict + OPTIONAL_IMPROVEMENTS allowed (non-blocking)** (user's gen-plan-phase decision).

- DEC-4: Deterministic `_chapter_overviews.md` coverage check
  - Claude Position: Defer to a post-loop hardening pass; manual verification in Round 0 + Round 1 is sufficient for this loop.
  - Codex Position: Defer; agree (Claude+Codex agreement on defer).
  - Tradeoff Summary: Adding a coverage-check linter diagnostic now expands surface; deferring it leaves Layer-9 transitivity as a manual review obligation.
  - Decision Status: **RESOLVED — Add now as a `lint_cards.py` diagnostic (TRANS-001)** (user's gen-plan-phase decision; overrides the Claude+Codex defer recommendation; codified as AC-83B).

- DEC-5: STATUS.md / CLAUDE.md refresh timing
  - Claude Position: Defer to a post-AC-83 documentation cleanup PR (not in this loop's scope).
  - Codex Position: Defer; agree (Claude+Codex agreement on defer).
  - Tradeoff Summary: In-loop refresh keeps state synchronized but expands scope; post-loop refresh keeps the loop narrow but leaves checked-in docs stale until the cleanup PR lands.
  - Decision Status: **RESOLVED — Include in Round 1 as part of AC-83A** (user's gen-plan-phase decision; overrides the Claude+Codex defer recommendation; codified as `task83a-docs`).

## Implementation Notes

### Code Style Requirements

- Implementation code, comments, commit messages, and the deliverable card / volume / SKILL surface must use domain-native language.
- Plan-specific terminology (`AC-`, `DEC-`, `Milestone`, `Step`, `Phase`, `task83b-trans001`, etc.) is for plan documentation only, not for the resulting codebase or deliverables.
- Per the existing v5 plan-label audit, `volumes/fra-volume-draft.md` and the deliverable card surface must remain free of plan-routing labels (`AC-`, `DEC-`, `VOL-`, `v5`, `v6`, `ultimate-goal`, `FM006`, `Source Stance`, `_corpus_planning`, `per-subcorpus`, `goal-tracker`, `rule-registry`, `audit pattern`, `audit discipline`, `algebra-direction-check`).
- The new `TRANS-001` diagnostic in `scripts/kb/lint_cards.py` and its pytest fixture MAY use the diagnostic code itself in code (it is a domain identifier, like existing `DENS-001`, `CITE-008`), but error messages and docstrings should describe the underlying behavior in domain terms (backing-card transitivity, chapter-overview coverage), not in plan terms.

### Anti-Drift Discipline

- The new loop must NOT reopen AC-81 line-target findings on already-passing-gates paragraphs. Round 0's role is verification only: compare the post-Option-D state against the AC-81R definition; if it passes, unblock Round 1; if not, record REQUIRED_CHANGES and remediate.
- Round 1's AC-82 review must be explicitly scoped per DEC-2 (full visibility / scoped findings on 24 FRA + 4 named 05 cards / 5 dispositions). Codex's review prompt MUST explicitly state this scope to prevent re-audit of unrelated card surfaces.
- The TRANS-001 diagnostic (AC-83B) enforces one-level backing-card transitivity only. Chained backing-card links (e.g., a chapter lead linking to `_chapter_overviews.md#chapter-1-overview` whose section then links to another `_*.md#anchor`) are NOT covered by the diagnostic and MUST NOT be introduced into deliverables.

### Path B Reaffirmation

- The tracked v5 plan at `plans/cfa-quick-read-kb-plan-v5.md` remains under reconciliation impasse with v5 DEC-1..DEC-5 still recorded as PENDING. This v6 plan operates on Path B (goal-tracker as authoritative).
- The v6 plan does NOT modify the v5 plan; it documents the v6-scoped close as a new RLCR loop iteration on top of the post-Option-D state.

### Documentation Refresh Scope (per DEC-5)

- `STATUS.md`: header date → 2026-05-07 (or current); `## What is done` section enumerates 6 Codex-verified-complete verticals (08, 06, 07, 09, 05, 03); roadmap card-count totals updated to 138 (current manifest); any FRA-specific roadmap notes updated to reflect AC-67..AC-83 closure.
- `CLAUDE.md`: line ~12 "Current state (2026-05-05)" → "Current state (2026-05-07)" with text reflecting 6 complete verticals + the post-Option-D AC-81 state including the new `_chapter_overviews.md` auxiliary file.
- `README.md`: Status callout (lines ~8–11) refreshed in lockstep with `CLAUDE.md`.

### Goal-Tracker Bump Scope (per AC-83A)

- Plan Version: 1.39 → ≥ 1.40 (or higher).
- Active Tasks: task82 / task83 / task83A / task83B → completed.
- Completed and Verified: add evidence rows for AC-82 / AC-83 / AC-83A / AC-83B.
- Plan Evolution Log: add 2 new rows (Round 0 verification with AC-81R PASS evidence; Round 1 close with AC-82 verdict + AC-83 mechanical changes + AC-83A docs refresh + AC-83B TRANS-001 diagnostic).
- Blocking Side Issues: AC-81 source-span row resolved (the post-Option-D state passes AC-81R re-verification).

## Output File Convention

This plan resolves to the main output file `plans/cfa-quick-read-kb-plan-v6.md`.

### Translated Language Variant

The merged Humanize config has `alternative_plan_language: ""` (empty) at v6 plan creation. No translated variant file is generated. If a future user wishes to enable translation, the variant filename would be `plans/cfa-quick-read-kb-plan-v6_<code>.md` (e.g., `plans/cfa-quick-read-kb-plan-v6_zh.md` for Chinese), inserted before the `.md` extension per the standard suffix algorithm.

--- Original Design Draft Start ---

# Two-Round FRA Close With AC-81 Re-Verification Gate

## Original Idea

Scope the idea to closing out the remaining FRA subcorpus mainline work on a narrower recovered scope after the v5 RLCR loop hit the mainline drift circuit breaker after Round 21. Specifically: (a) AC-82 — Codex final cross-vertical AGREE/COMPLETE review of the existing 138-card surface, with explicit holistic verification of AC-81 (FRA volume draft) against the post-Option-D state where each chapter lead uses a `[Backing card](_chapter_overviews.md#chapter-N-overview)` link to the new auxiliary file at `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md`; (b) AC-83 — promote `scripts/kb/smoke_manifest_scaling.py` MIN_CARDS to 136 and add an FRA query block, run the smoke test against the actual 138-card manifest, then promote `.claude/knowledge/INDEX.md` `## Status` block from "Five Codex-verified-complete verticals" to "Six" only after the smoke test passes. AC-84 (04 Corporate Finance sourcing closure) remains blocked on a user-supplied anchor PDF and is explicitly out of scope for this fresh loop. Plan reconciliation impasse (the v5 plan file at `plans/cfa-quick-read-kb-plan-v5.md` still records DEC-1..DEC-5 as PENDING) also remains out of scope; the new loop continues on Path B (goal-tracker as authoritative). The drift cycle the prior loop hit was the structural tension between AC-81's chapter-overview deliverable scope and RULE-03-LAYER-9-AUDIT — Option D's backing-card-link pattern broke that cycle structurally, and the new loop must NOT reopen AC-81 line-target findings.

## Primary Direction: Two-Round Paced Close With AC-81 Re-Verification Gate

### Rationale

Adds a Round 0 explicit holistic AC-81 re-verification by Codex against the post-Option-D state as a hard gate before any AC-82 / AC-83 work, defending against re-opening AC-81 line-target findings that triggered the prior loop's drift circuit breaker.

### Approach Summary

Introduce a Round 0 explicit re-verification round as a hard gate before AC-82 and AC-83 work begins. Round 0 conducts a holistic Codex-led audit of the post-Option-D AC-81 state to confirm the backing-card-link pattern is sound and the 138-card manifest prerequisites are ready. The verification round follows the prior loop's Round-0 contract / prompt / review-result artifact pattern but is tailored to re-verification scope, not new authorization scope.

**Round 0 (verification, mandatory PASS gate):**

- The Round 0 contract defines "AC-81 PASS" as: (a) every chapter lead's backing-card link to `_chapter_overviews.md#chapter-N-overview` resolves to a section containing `**Source:**` markers covering the chapter's full multi-card claim; (b) both AC-81 gates (`lint_cards.py --check-document --strict` and `check_volume_citations.py`) exit 0; (c) manual Layer-9 audit confirms no card / volume-routing claims remain outside backing-card links; (d) draft size in 80–110 KB; (e) aggregate manifest count 138 (24 FRA + 114 prior); (f) Codex's expanded plan-label audit returns 0 matches.
- Codex re-reads `_collect_sourced_sections` and `_has_resolvable_anchored_link` in `scripts/kb/check_volume_citations.py` (lines 93–149) — the existing transitivity-check mechanism that validates anchored backing-card links resolve to sections with `**Source:**` markers — and confirms the mechanism is fit for the new auxiliary-file + chapter-overview pattern.
- Codex visually inspects all 6 chapter leads in `volumes/fra-volume-draft.md` and confirms each backing-card link supports the multi-card preview claim in the paragraph body.
- Codex spot-checks the 4 specific lines flagged in the prior loop's Round-21 review (lines 83-97, 1011-1023, 1051-1064, 1397-1410 in the post-Option-D draft) to confirm the rewrites removed all repository-internal routing language.
- Codex verdict gates the round: AGREE/COMPLETE → Round 1 unblocked; REQUIRED_CHANGES → Round 0 remediation, then re-verification, before Round 1.

**Round 1 (mainline, AC-82 + AC-83 close, conditional on Round 0 PASS):**

- AC-82: Codex final cross-vertical AGREE/COMPLETE review focused on 03 boundaries against 04 / 05 / 06 / 07 / 08 / 09 / 10..16 verticals plus the 4 explicit `future-03` deferral references in 05 Equity cards (per `_future_03_resolution.md` mappings). Captured as `.humanize/rlcr/<loop>/round-1-codex-final-review-ac82.md`.
- AC-83 (only if AC-82 verdicts AGREE): update `scripts/kb/smoke_manifest_scaling.py` — `MIN_CARDS = 114` → `MIN_CARDS = 136`; add a new `fra_required` query-kind branch in `_expected_hit` mirroring `equity_required`; append 10 FRA query tuples (`accrual`, `inventory`, `deferred tax`, `cash flow statement`, `financial reporting quality`, `Penman`, `IFRS`, `GAAP`, `ratio analysis`, `earnings quality`) with `expected_subcorpora = {"03_financial_reporting_analysis"}`. Run the smoke test (must exit 0; manifest 138 confirmed; median latencies <50 ms). Then promote `.claude/knowledge/INDEX.md` `## Status` block opening line from "Five" to "Six".

**Affected components:**

- New: `.humanize/rlcr/<fresh-loop>/round-0-contract.md`, `round-0-prompt.md`, `round-0-review-prompt.md`, `round-0-review-result.md`, `round-0-summary.md`
- New: `.humanize/rlcr/<fresh-loop>/round-1-contract.md`, `round-1-prompt.md`, `round-1-review-prompt.md`, `round-1-codex-final-review-ac82.md`, `round-1-summary.md`
- Modified Round 1: `scripts/kb/smoke_manifest_scaling.py` (~30 LOC: MIN_CARDS bump, FRA query tuples, `fra_required` predicate branch), `.claude/knowledge/INDEX.md` (one-line `## Status` block edit)
- Goal-tracker: 2 new Plan Evolution Log rows (Round 0 verification, Round 1 close); task82 / task83 status transitions
- No card surface changes (manifest stays at 138; FRA stays at 24 cards / 80712 bytes draft)

### Objective Evidence

- Round-0 contract / prompt / review-result artifact pattern — `.humanize/rlcr/2026-05-06_22-32-18/round-0-*` files demonstrate the template structure for explicit authorization / verification rounds. Round 0 of the prior loop shows the two-phase pattern (contract + prompt define scope; summary + review-result document Codex verdict). The new round-0 re-verification reuses the same artifact naming and structure.
- Post-Option-D backing-card-link pattern — `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` (235 lines) provides the architectural precedent. The file is auxiliary (`_` prefix), skipped by the card linter (`scripts/kb/lint_cards.py:_is_auxiliary_file` at line 1252), but accepted by `check_volume_citations.py` because each of its 6 chapter-overview sections contains `**Source:**` markers in the body. Each chapter section enumerates the cards that chapter covers with source citations, enabling chapter leads in the volume draft to cite the overview and transitively inherit multi-card sourcing.
- Citation-check transitivity mechanism — `scripts/kb/check_volume_citations.py` lines 93–125 define `_collect_sourced_sections`, which walks a Markdown file, extracts sections, and returns the set of slugified heading anchors whose body contains `**Source:**` markers. The function caches results and is invoked by line 147 in `_has_resolvable_anchored_link` to validate that an anchored link target (e.g., `_chapter_overviews.md#chapter-1-overview`) actually resolves to a sourced section. The mechanism is already in production use and fits the new backing-card pattern without modification.
- Gate-stack-closure artifact pattern — `.humanize/rlcr/2026-05-06_22-32-18/round-7-gate-stack-closure.md` (149 lines) demonstrates the documented-gate-closure template. It records 13 deterministic gates with exit codes, manifest count verification (138 = 114 + 24), DENS-001 negative-fixture reproduction, and 6 carry-forward audits. The Round 0 re-verification round can reuse this pattern.
- Layer-9 source-marker / active-claim alignment audit — documented in `.claude/knowledge/03_financial_reporting_analysis/_style_guide.md` as RULE-03-LAYER-9-AUDIT and operationalized through Round-21 review. The audit is a per-paragraph verification that every non-heading paragraph's terminal `**Source:**` marker or backing-card link supports the paragraph's full active claim. The discipline is mature; Round 0 re-verification applies it as a gate.
- 138-card aggregate manifest ceiling and structure — Round-7 gate-stack-closure artifact shows the manifest count breakdown: 03 FRA (24) + 05 Equity (24) + 06 Fixed Income (22) + 07 Derivatives (20) + 08 Convertible (24) + 09 PM & Asset Pricing (24) = 138 total. `scripts/kb/build_manifest.py` builds the FTS5 manifest against this count; `smoke_manifest_scaling.py` line 75 currently enforces `MIN_CARDS = 114` but is designed to accept reconfiguration.
- Smoke-test query-specification pattern — `scripts/kb/smoke_manifest_scaling.py` lines 89–150 define `QUERY_SPEC`, a list of (label, fts_query, kind, expected_subcorpora) tuples. Three query kinds exist today: `shared` (legacy AC-33 / AC-49), `equity_required` (AC-66), `cross_vertical_05_required` (AC-66). The FRA query block follows this pattern with a new `fra_required` kind requiring `03_financial_reporting_analysis` in hits, analogous to `equity_required`.
- INDEX.md promotion template — `.claude/knowledge/INDEX.md` lines 93–101 currently state "Five Codex-verified-complete verticals" (08, 06, 07, 09, 05). The block has been promoted twice before (1→4 verticals post-v2; 4→5 post-v4-AC-66). The 03 row in the per-subcorpus table was already promoted to `complete | 24` in Round 14 (AC-79); only the `## Status` block opening line remains to be edited.
- Plan-evolution-log row template — goal-tracker.md Plan Evolution Log shows the established pattern (Round, Change, Reason, Impact on AC). Two new rows (Round 0 verification, Round 1 close) mirror the existing Round-N entries.

### Known Risks

- Backing-card link target scope ambiguity — if Codex and Claude interpret the backing-card-link contract differently (e.g., Codex expects the chapter overview to enumerate every card cited in the chapter, not just a representative subset), Round 0 could fail on a definition mismatch. Mitigation: Round 0 contract explicitly defines "PASS" as "every chapter lead's backing-card link resolves to a section containing per-card `**Source:**` markers covering the chapter's full card surface" (measurement: every fra-* card in that chapter has at least one bullet in the chapter overview with a source marker). This removes ambiguity.
- Auxiliary-file linter exclusion not surfaced in lint diagnostics — the card linter skips files starting with `_` by convention (`_is_auxiliary_file`), but this is not documented as a first-class diagnostic. A future maintainer might accidentally lint `_chapter_overviews.md` as a deliverable card. Mitigation: Round 0 contract includes a gate that explicitly verifies the linter skips the file and that `check_volume_citations.py` accepts it; the gate-stack-closure artifact documents this.
- Smoke-test query specification bloat — adding 10 FRA query tuples increases per-run latency by ~10–50 ms (10 additional FTS5 queries × 5 runs). This is well under the 50 ms-per-query target (DEC-14 hard threshold 200 ms). Mitigation: Round 1 contract notes the runtime impact in the smoke-test section.
- Codex final cross-vertical review scope drift — Round 1's AC-82 is a "final cross-vertical Codex review", which differs from prior subject-specific reviews. If Codex interprets this as requiring a full re-read of all 138 cards, Round 1 could balloon. Mitigation: Round 1 contract explicitly scopes AC-82 to (a) verdict on the 24 FRA cards plus the 4 flagged 05 Equity `future-03` cards (28 cards total), (b) confirmation that the `_future_03_resolution.md` mappings are complete, (c) no re-audit of the 05 / 06 / 07 / 08 / 09 card surface (already verified in prior loops).
- INDEX.md Status block promotion timing — AC-83 gates the INDEX promotion on smoke-test PASS, but a transient sqlite / FTS5 issue could stall Round 1. Mitigation: Round 1 contract includes a retry protocol; the 13 deterministic gates are the primary verification mechanism, with the smoke test as a secondary scaling check.
- Plan-reconciliation impasse persists — the tracked v5 plan at `plans/cfa-quick-read-kb-plan-v5.md` still records DEC-1..DEC-5 as PENDING. Path B (goal-tracker as authoritative) continues. Mitigation: documented as out of scope in both round contracts; persistent Blocking Side Issue requiring user direction.

## Alternative Directions Considered

### Alt-1: Single-Round Atomic Close

- Gist: Closes both AC-82 and AC-83 in one RLCR round with the smallest possible plan surface; trusts the post-Option-D state and minimizes the chance of re-opening AC-81 line-target drift by avoiding multi-round paced structures. AC-83 mechanical changes (smoke test extension + INDEX promotion) and the AC-82 Codex review artifact land together.
- Objective Evidence:
  - `scripts/kb/smoke_manifest_scaling.py` lines 75 (MIN_CARDS = 114), 89-150 (QUERY_SPEC), 153-166 (`_expected_hit` predicate) — extension surface is ~30 LOC for the FRA query block.
  - `.claude/knowledge/INDEX.md` line 95 — single-line promotion ("Five" → "Six").
  - Round-21 review-prompt and review-result artifacts (`.humanize/rlcr/2026-05-06_22-32-18/round-21-*`) provide the Codex review template.
  - Prior single-round close precedent: AC-65 Equity Round 28 returned AGREE/COMPLETE; AC-13 Convertible Bonds Round 4 returned AGREE/COMPLETE.
- Why not primary: lacks an explicit AC-81 re-verification gate, so if Codex's AC-82 review surfaces residual AC-81 defects (the prior loop's exact failure mode), the single-round structure forces an immediate drift recovery and the loop count blows up. The user's explicit constraint is "must NOT reopen AC-81 line-target findings", which the single-round structure cannot defend against.

### Alt-2: AC-83-First Inversion

- Gist: Reverses the natural AC-82 → AC-83 sequencing — closes the deterministic AC-83 mechanical changes (smoke test + INDEX status promotion) first so the "Six Codex-verified-complete verticals" state is in place before Codex's AC-82 final review verifies against it. Anchors Codex's AGREE/COMPLETE judgment in mechanical ground truth.
- Objective Evidence:
  - AC-66 Round 29 commit `79ba2fe` (smoke-test extension + INDEX promotion) is the precedent template.
  - Rollback precedent: commit `a56b9ca` (AC-31 INDEX status restore) shows the INDEX promotion can be mechanically reverted via direct edit + commit if AC-82 surfaces defects.
  - `scripts/kb/smoke_manifest_scaling.py` lines 75, 89–150, 153–166 — same extension surface as Alt-1.
  - `.humanize/rlcr/2026-05-06_22-32-18/plan.md` line ~140 explicitly gates AC-83 on AC-82, so this direction requires a deliberate plan-amendment / inversion.
- Why not primary: breaks the natural ordering and requires plan amendment; if AC-82's Codex review then surfaces AC-81 defects, the INDEX promotion must be reverted, adding a remediation round and creating a stale-revision risk. The defensive value is lower than the Round 0 verification gate.

### Alt-3: Anti-Drift Hardening Close

- Gist: Locks in the Option-D backing-card-transitivity pattern as a permanent architectural constraint by adding a new BitLesson (`BL-20260507-backing-card-transitivity`), updating `_style_guide.md` RULE-03-LAYER-9-AUDIT to explicitly permit and require backing-card transitivity for multi-source-family chapter leads, and promoting the marker-resolution-check Layer-9 discipline into a deterministic `lint_cards.py --check-document` diagnostic (TRANS-001). AC-82 + AC-83 close on top of the hardening.
- Objective Evidence:
  - `scripts/kb/lint_cards.py:2012-2038` — existing `check_document` function is the natural extension point; existing diagnostic codes (DENS-001/002, CITE-008) provide the pattern.
  - `scripts/kb/check_volume_citations.py:93-130` `_collect_sourced_sections` — already implements the core transitivity-resolver logic; TRANS-001 extends it to ~80–120 LOC of new diagnostic.
  - BitLesson precedent at `.humanize/bitlesson.md` (BL-20260504-marker-resolution-check, BL-20260505-restore-not-substitute-on-plan-drift) provides the entry-format template.
  - `.claude/knowledge/03_financial_reporting_analysis/_style_guide.md` RULE-03-LAYER-9-AUDIT (lines 308-349) — wording extension surface is small (~10–20 lines).
- Why not primary: expands the deliverable surface significantly beyond AC-82 + AC-83, conflicting with the user's "narrower recovered mainline objective" direction from the circuit-breaker hint. The structural lock-in is valuable but is better treated as a follow-up post-AC-83 hardening loop, not folded into the closure loop.

### Alt-4: Cross-Vertical Regression Sweep Close

- Gist: Treats AC-82 as both FRA-acceptance and a cross-vertical regression check across all 6 verticals (08, 05, 09, 06, 07, 03), running explicit per-vertical regression sweeps so Codex's final review certifies "no prior vertical regressed during FRA work". Adds per-vertical hit-count floors to the smoke test as a regression assertion.
- Objective Evidence:
  - `scripts/kb/lint_cards.py:350` `_card_subcorpus` and lines 489-580 (FM006 stance-vocabulary branching) — proven per-subcorpus linter isolation.
  - `.claude/kb_manifest.sqlite` schema (`scripts/kb/build_manifest.py:833`) — `cards.subcorpus` column is already first-class.
  - `scripts/kb/smoke_manifest_scaling.py` lines 80–166 — three query-kind tiers already exist; adding per-vertical hit-count floors extends the same pattern.
  - 6 volume drafts at `volumes/cfa-quick-read-{cb,fi,derivatives,pm,equity,fra}-volume-outline.md` — all pass `--check-outline` per AC-25/AC-31/AC-46/AC-63/AC-64 closures.
- Why not primary: adds significant new test infrastructure (per-vertical hit-count baselines requiring manual calibration) without directly defending against the primary AC-81 re-opening risk. Useful as a defense-in-depth follow-up but not on the critical path for AC-82 + AC-83 closure.

### Alt-5: Documentation-First Close

- Gist: Refreshes STATUS.md and CLAUDE.md to reflect the post-Option-D AC-81 state and the upcoming AC-82 + AC-83 close as a Round 0 documentation deliverable that becomes the canonical state-snapshot Codex's final review verifies against; shifts the ground-truth from `.humanize/`-local goal-tracker to checked-in human-readable docs.
- Objective Evidence:
  - Commit `79ba2fe` (Round 29 [v4 AC-66]) is the proven template: simultaneous `smoke_manifest_scaling.py` extension + INDEX.md `## Status` block "Four"→"Five" promotion + per-vertical history sub-bullet insertion.
  - `STATUS.md` (current 257 lines) header reads "Last refreshed: 2026-05-05 (post-migration archive cleanup)" — stale; the file's roadmap table at line ~186 lists "24 cb + 22 fi + 20 deriv" matching v2 not the current v5 138-card state.
  - `CLAUDE.md` line 12 "Current state (2026-05-05)" reads "subcorpus 08 (Convertible Bonds) is the first complete vertical" — also stale relative to 6 complete verticals post-FRA.
  - `.gitignore` line 2 ignores `.humanize*`, confirming checked-in docs are the canonical state-snapshot.
- Why not primary: pragmatic and high-value but doesn't directly defend against the primary AC-81 re-opening risk; refreshing STATUS.md and CLAUDE.md is best done after AC-82 + AC-83 actually close, not before, so it folds naturally into the Round 1 summary or a post-loop documentation refresh PR.

## Synthesis Notes

The Round 0 verification gate from the primary direction is the load-bearing defense against the prior loop's drift cycle; everything else is layered on top. If the user prefers a tighter scope, the verification gate can be collapsed into Round 1's pre-checks (regressing toward Alt-1's Single-Round Atomic Close) at the cost of weaker defense; if the user wants additional safety, Alt-3's TRANS-001 deterministic linter check could be added as a Round 1 sub-task to lock in the Option-D pattern permanently. Alt-2's AC-83-first inversion is mostly orthogonal — the primary direction could absorb it (close AC-83 within Round 1 before triggering Codex's AC-82 review) if Codex needs a stable INDEX state to anchor its AGREE/COMPLETE judgment, though this carries the same rollback-cost risk that pushed Alt-2 below primary. Alt-4's cross-vertical regression sweep complements the primary cleanly: the Round 0 gate-stack-closure artifact can include per-vertical hit-count baselines without expanding round count. Alt-5's documentation refresh is best treated as a Round 1 summary appendix or a post-loop PR — the primary direction does not preclude it.

--- Original Design Draft End ---
