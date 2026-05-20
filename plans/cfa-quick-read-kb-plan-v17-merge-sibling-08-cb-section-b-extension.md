# CFA Quick-Read KB Plan v17 — Merge Sibling 08 Convertible-Bonds Section B Strategy Cards

## Goal Description

Import 6 newly authored Chinese-CB strategy cards from the sibling repository
`/home/jakeshea/CFA_reading_refreshed_CB_Knowledge_base` (latest commit
`a10cf88`) into master's `.claude/knowledge/08_convertible_bonds/` subcorpus.
The 6 cards anchor on two PDFs that are ALREADY present in master's source
matrix at lines 208 (安道全 2014 2ed; line 209 is the EPUB-blacklisted 攻守 row that MUST NOT be cited) and 210 (安道全 2023 3ed) plus a third
sibling-only stance target — the 攻守 PDF — that lives in master at matrix
row 211 but has no master-side card citing it yet. Master's per-08 surface already
holds 34 cards (24 v8 base + 10 v13a/v13b additions); after import the per-08
surface holds 40 cards and the aggregate FTS5 manifest grows from 258 → 264.

The merge extends per-08 FM006 stance vocabulary by exactly one new value
(`primary-tao-tao-hai` bound to the 攻守 PDF basename); `primary-anduquan-3ed`
is already admitted in both `scripts/kb/lint_cards.py` line 278 and
`scripts/kb/build_manifest.py` line 225, so the four-stance-set move from
sibling DEC-20 collapses to a one-value extension. The merge updates the per-08
auxiliary triplet `_source_role_map.md` / `_chapter_overviews.md` (both prose
sections AND the `CHAPTER_OVERVIEW_MAP_V1` JSON map at the file head) /
`_dependency_order.md` in place, extends the v8-anchored Chapter 6 in
`volumes/cb-volume-draft.md` + `volumes/cfa-quick-read-cb-volume-outline.md`,
bumps `smoke_manifest_scaling.py` `MIN_CARDS = 258 → 264` and adds a
`cb_china_strategy_required` (or `cb_required`-reused) predicate set covering
the new vocabulary (三线复式 / 双低 / 下修博弈 / 摊大饼 / 复式兑现 / CB-vs-EB),
and appends a v17 closure ledger to `STATUS.md`. The merge is **one-way**
sibling → master and **scope-limited**: master's 10 v13a/v13b cards must
remain byte-identical, master's prior 4 closure SHA256 diff-zero invariants
(v13a/v13b Chinese-CB, v14 QM, v15 06 FI, v16 03 FRA) become a 5th hard
invariant for v17, and OUT OF SCOPE items (sibling's source-matrix `provenance`
column extension, sibling's `_phase_0_delta_list.md` governance artifact,
sibling's divergent edits on 11 shared-filename cards) do NOT enter the
merge surface.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: Baseline inventory captured + closure SHA256 diff-zero invariant
  established.
  - AC-1.1: pre-import per-08 file count and aggregate manifest count are
    captured as the M0 baseline.
    - Positive: `find .claude/knowledge/08_convertible_bonds -maxdepth 1 -name 'cb-*.md' | wc -l` reports exactly 34 at HEAD before M3.
    - Negative: any baseline log claiming the pre-import per-08 count is 24 (or any value other than 34) fails AC-1.1 and blocks M3.
  - AC-1.2: 5th SHA256 diff-zero invariant covers master's v13a/v13b/v14/v15/v16 protected surfaces plus all pre-existing per-08 cards.
    - Positive: post-merge `git diff --stat 1dc2413..HEAD` shows zero byte-level modifications to ALL of the following Protected Path Set (PPS):
      - 10 master-only v13a/v13b cards: cb-china-csdc-settlement-mechanics, cb-china-csrc-disclosure-timing, cb-china-default-cohort-attribution, cb-china-distressed-workouts, cb-china-downward-reset-signaling, cb-china-exchange-price-limit-suitability-rules, cb-china-hkex-offshore-cb-comparison, cb-china-no-call-commitments, cb-china-strong-call-game-theory, cb-china-t-plus-zero-arbitrage
      - 3 v8-base China cards that currently declare `Source Stance: primary-anduquan`: cb-china-call-redemption-rules, cb-china-downward-conversion, cb-china-trading-mechanics
      - 21 remaining v8-base 08 cards (the non-China per-08 set: cb-arbitrage-strategy, cb-binomial-tree-valuation, cb-bond-anatomy-and-cashflows, cb-bond-floor-investment-value, cb-call-and-put-protection, cb-conversion-feature-mechanics, cb-conversion-premium, cb-credit-spread-machinery, cb-credit-vs-equity-decomposition, cb-default-and-recovery, cb-greeks-delta-gamma-vega, cb-investor-clientele, cb-issuer-motives, cb-mandatory-and-exotic-structures, cb-mandatory-vs-optional-conversion, cb-monte-carlo-pricing, cb-parity-and-conversion-value, cb-payoff-decomposition-bond-plus-call, cb-pde-and-free-boundary, cb-relative-value-screens, cb-volatility-surface)
      - v13a/v13b/v14/v15/v16 prior-closure protected surfaces (carried over from the v16 plan's protected set: all non-08 framework files, all non-08 cards, all _source_role_map.md / _chapter_overviews.md / _dependency_order.md auxiliary triplets for subcorpora ≠ 08, all `volumes/*.md` ≠ `cb-volume-draft.md` and ≠ `cfa-quick-read-cb-volume-outline.md`, the validator scripts EXCEPT the named patch sites in `lint_cards.py` line 278 / `build_manifest.py` line 225 / `_lint_fm006_dispatch.py` per-08 admit-set + `_STANCE_PDF_SINGLE`, the test files EXCEPT the named fixture additions in `test_fm006_per_vertical_stance.py` + `test_build_manifest_per_vertical.py`, `smoke_manifest_scaling.py` EXCEPT the `MIN_CARDS` constant + `cb_required` block lines, `_corpus_planning/05_source_matrix.md` (entirely byte-immutable; no matrix edits in v17), STATUS.md EXCEPT the v17 ledger append, `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` modified only if DEC-E admits)
    - Negative: any byte-level modification to any file in the PPS that is not on the explicit allow-list (per-08 auxiliary triplet for 08 only, 6 new card files, 4 patch-site files, 2 volume files, STATUS.md ledger append, optional stance vocabulary doc) fails AC-1.2.

- AC-2: Per-08 FM006 stance vocabulary extended to admit `primary-tao-tao-hai`.
  - AC-2.1: validator admission (lint).
    - Positive: a card with `Source Stance: primary-tao-tao-hai` and `Primary raw source:` citing the exact 攻守 PDF basename passes `python3 scripts/kb/lint_cards.py`.
    - Negative: a card with `Source Stance: primary-tao-tao-hai` and `Primary raw source:` citing either 安道全 PDF basename is rejected with FM006 coupling failure.
  - AC-2.2: manifest mirror.
    - Positive: the same card passes `python3 scripts/kb/build_manifest.py --retraction-check`.
    - Negative: a card with `Source Stance: primary-tao-tao-hai` that is otherwise valid is rejected by `build_manifest.py` if the value is absent from `ALLOWED_SOURCE_STANCE` after the patch.
  - AC-2.3: pre-existing `primary-anduquan-3ed` continues to admit cards citing the exact 安道全 2023 3ed PDF basename.
    - Positive: each of `cb-china-three-line-duplex-strategy.md` and `cb-china-forced-redemption-tactics-2020s.md` passes both validators after import.
    - Negative: pairing `primary-anduquan-3ed` with the 2014 2ed PDF basename fails FM006.
  - AC-2.4: pre-existing `primary-anduquan` alias continues to admit the 6 master cards that currently declare it (cb-china-call-redemption-rules, cb-china-downward-conversion, cb-china-downward-reset-signaling, cb-china-no-call-commitments, cb-china-strong-call-game-theory, cb-china-trading-mechanics) without frontmatter migration.
    - Positive: all 6 cards continue to pass lint and manifest gates byte-identical.
    - Negative: any of the 6 cards being silently rewritten by the M2 patch is a workflow violation.
  - AC-2.5: paired test fixtures cover BOTH the `_lint_fm006_dispatch.py` per-08 admit-set helper AND the `_STANCE_PDF_SINGLE` stance→PDF coupling table.
    - Positive: at least 2 new positive fixtures (1 per-08 admit-set admission of `primary-tao-tao-hai`+攻守-PDF; 1 manifest mirror admission) + at least 2 new negative fixtures (one stance/PDF mismatch exercising the `_STANCE_PDF_SINGLE` coupling rejection; one stance-absent-from-admit-set negative if admit-set is hypothetically truncated) exist and pass in `scripts/kb/tests/test_fm006_per_vertical_stance.py` and `scripts/kb/tests/test_build_manifest_per_vertical.py`.
    - Negative: any fixture failure fails AC-2.5; missing coupling-table coverage (positive fixtures only against admit-set) fails AC-2.5 because the coupling failure mode would go untested.

- AC-3: All 6 sibling Section B cards imported intact with correct frontmatter.
  - AC-3.1: each of the 6 card files exists at `.claude/knowledge/08_convertible_bonds/<basename>.md` with the sibling basename preserved exactly: `cb-china-three-line-duplex-strategy.md`, `cb-china-forced-redemption-tactics-2020s.md`, `cb-china-basket-diversification-strategy.md`, `cb-china-cb-vs-eb-comparison.md`, `cb-china-double-low-strategy.md`, `cb-china-downward-revision-game-strategy.md`.
    - Positive: `ls .claude/knowledge/08_convertible_bonds/cb-china-{three-line-duplex-strategy,forced-redemption-tactics-2020s,basket-diversification-strategy,cb-vs-eb-comparison,double-low-strategy,downward-revision-game-strategy}.md` returns 6 paths and `wc -l` for each reports a non-empty file.
    - Negative: any of the 6 files missing OR renamed fails AC-3.1.
  - AC-3.2: each imported card declares `Source Stance:` exactly as sibling: 4 cards `primary-tao-tao-hai` + 2 cards `primary-anduquan-3ed`.
    - Positive: `grep -h "^Source Stance:" .../cb-china-{three-line-duplex-strategy,forced-redemption-tactics-2020s,basket-diversification-strategy,cb-vs-eb-comparison,double-low-strategy,downward-revision-game-strategy}.md | sort | uniq -c` reports `2 Source Stance: primary-anduquan-3ed` and `4 Source Stance: primary-tao-tao-hai`.
    - Negative: any other distribution fails AC-3.2.
  - AC-3.3: each imported card's `Primary raw source:` path is the exact-byte string from `_corpus_planning/05_source_matrix.md` (curly quotes preserved for 安道全 2023 3ed row at master matrix line 210; embedded ampersand + Chinese punctuation preserved for 攻守 row at line 211).
    - Positive: each `Primary raw source:` line, when extracted and string-compared against the matrix row's `path` cell, matches byte-for-byte.
    - Negative: any straight-quote substitution, en-dash → hyphen substitution, or whitespace difference fails AC-3.3 (and would silently break FM006 path-coupling at lint time).

- AC-4: Critical Rule 1 (no worked numerical calculations) compliance audit on
  the 6 imported cards + any volume sections that paraphrase them.
  - AC-4.1: pre-import audit screens every numeric token in each card and classifies it as one of:
    (a) source-named symbolic formula parameter (kept; e.g., `双低数值 = 价格 + 溢价率 × 100`);
    (b) source-named discrete rule constant (kept with explicit "per source" attribution; e.g., the `>5` 双低数值 differential threshold);
    (c) date / period boundary (kept; e.g., `2017-12-29 → 2020-03-06`);
    (d) qualitative band (kept; e.g., "smallest 5–20 names");
    (e) worked plug-and-chug arithmetic (rewritten as qualitative reporting).
    - Positive: every numeric token in every imported card is classifiable in (a)-(d) OR has been rewritten to qualitative reporting before commit.
    - Negative: any (e)-class plug-and-chug example surviving in the imported text fails AC-4.1.
  - AC-4.2: the audit produces a per-card disposition log under `.humanize/rlcr/<timestamp>/cr1-audit-ledger.md` with one row per numeric token classified.
    - Positive: ledger row count ≥ count of numeric tokens grep-matched across the 6 cards.
    - Negative: a missing ledger entry for any encountered numeric token is a workflow violation.

- AC-5: EPUB blacklist compliance (Critical Rule 4).
  - AC-5.1: no imported card cites any `.epub` path in `Primary raw source:` OR `Supporting sources:` OR inline body Source markers.
    - Positive: `grep -l "\.epub" .claude/knowledge/08_convertible_bonds/cb-china-{three-line-duplex-strategy,forced-redemption-tactics-2020s,basket-diversification-strategy,cb-vs-eb-comparison,double-low-strategy,downward-revision-game-strategy}.md` returns no matches.
    - Negative: any `.epub` reference (the blacklisted 攻守 EPUB lives at the same path stem as the PDF; substitution risk is real) fails AC-5.1.
  - AC-5.2: linter and manifest gate continue to reject any `.epub` citation defense-in-depth.
    - Positive: `python3 scripts/kb/lint_cards.py` and `python3 scripts/kb/build_manifest.py --retraction-check` exit 0 with no EPUB-related diagnostics.
    - Negative: any silent admission of an EPUB path by either gate fails AC-5.2.

- AC-6: Per-08 auxiliary triplet extended in place (NOT replaced) to cover the
  6 new cards.
  - AC-6.1: `_source_role_map.md` gains 6 new rows naming each imported card's `Source Stance` + `Primary raw source` + supporting cross-references, appended after the existing 34-card block; existing rows are not edited.
    - Positive: post-merge row count = 34 + 6 = 40; every existing row's text is unchanged.
    - Negative: any reorganization or edit to existing rows fails AC-6.1.
  - AC-6.2: `_chapter_overviews.md` JSON map `CHAPTER_OVERVIEW_MAP_V1` (HTML-comment block at file head) lists all 6 new cards in the chapter they are assigned to (per DEC-B resolution); prose sections include topic paragraphs for each new card.
    - Positive: post-merge the JSON `chapters` array includes all 6 new basenames; `python3 scripts/kb/lint_cards.py --check-trans` exits 0 (TRANS-002 coverage gate passes).
    - Negative: omitting any of the 6 basenames from the JSON map fails TRANS-002.
  - AC-6.3: `_dependency_order.md` gains 6 new dependency entries with explicit `prerequisite:` lines into existing master cards (e.g., `cb-china-three-line-duplex-strategy` → prerequisite `cb-china-trading-mechanics`; `cb-china-double-low-strategy` → prerequisite `cb-conversion-premium`).
    - Positive: `python3 scripts/kb/lint_cards.py --check-deps` exits 0 with the new prerequisite edges resolved.
    - Negative: any cycle introduction or missing-prerequisite edge fails AC-6.3.

- AC-7: SCOPE-001/002/003 symmetry maintained between role-map and card-set.
  - Positive: post-merge `python3 scripts/kb/lint_cards.py` exits 0 with no SCOPE-001 / SCOPE-002 / SCOPE-003 diagnostics on the 08 surface.
  - Negative: any SCOPE-* diagnostic on 08 fails AC-7 and blocks closure.

- AC-8: Per-08 FM006 stance vocabulary documentation kept in lockstep with
  validator state (per DEC-E RESOLVED = update now).
  - AC-8.1: `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` admit-set enumeration includes `primary-tao-tao-hai` (in addition to the already-present `primary-anduquan` and `primary-anduquan-3ed`).
    - Positive: grep of the vocabulary doc reports the new stance value `primary-tao-tao-hai` alongside the existing entries; existing entries' text is byte-identical to pre-v17 state.
    - Negative: drift between validator admit-set (which contains the new value after M2) and the vocabulary doc (if it does not) fails AC-8.1. Any rewrite of existing vocabulary-doc entries during the M4 append fails AC-8.1.

- AC-9: Topical-collision boundary language present in the 3 overlap cases
  (outbound-only `See also:` links from the new cards; reverse links into
  PPS-protected master cards forbidden unless DEC-C admits a named
  reverse-edit exception set).
  - AC-9.1: `cb-china-downward-revision-game-strategy.md` `Out of scope:` line explicitly excludes corporate-action mechanics covered by master's `cb-china-downward-conversion.md` and signaling-game payoff structure covered by master's `cb-china-downward-reset-signaling.md`; outbound `See also:` lines in this new card point to both.
    - Positive: grep finds the explicit `Out of scope:` exclusion phrases AND the 2 outbound cross-link lines in the new card. Master cards are byte-identical (no reverse edits).
    - Negative: missing boundary language fails AC-9.1 (would create content duplication across 3 cards). Reverse edits into master cards without DEC-C exception fail AC-1.2.
  - AC-9.2: `cb-china-forced-redemption-tactics-2020s.md` `Out of scope:` line excludes the corporate-action call rules covered by `cb-china-call-redemption-rules.md` and the issuer-side strong-call game theory covered by `cb-china-strong-call-game-theory.md`; outbound `See also:` lines in this new card point to both.
    - Positive: same as AC-9.1 form (outbound-only).
    - Negative: same form.
  - AC-9.3: `cb-china-basket-diversification-strategy.md` `Out of scope:` line explicitly excludes the cross-issuer fair-value / vol / credit-equity multifactor screens covered by master's `cb-relative-value-screens.md` (Calamos-style desk-arbitrage screens vs the new card's long-only retail basket discipline with name-count/single-name caps); outbound `See also:` line in the new card points to `cb-relative-value-screens.md`. No boundary required against `cb-china-distressed-workouts.md` per audit conclusion (distinct surface: distressed-workout court/recovery mechanics vs healthy-name basket construction).
    - Positive: grep finds the explicit `Out of scope:` exclusion phrase + the outbound `See also:` line in the basket-diversification card.
    - Negative: missing boundary phrase fails AC-9.3.

- AC-10: Volume disposition — `volumes/cb-volume-draft.md` +
  `volumes/cfa-quick-read-cb-volume-outline.md` updated in lockstep per
  **DEC-B RESOLVED = new Chapter 7 "Chinese-CB Trading Strategy Playbook"**.
  - AC-10.1: cb-volume-draft.md gains a new "Chapter 7 — Chinese-CB Trading Strategy Playbook" section (appended after current Chapter 6 at line 493) listing all 6 new cards, with one backing-card link per card resolving to a per-chapter section in `_chapter_overviews.md` plus inline body coverage matching the v6/v8 chapter-lead pattern.
    - Positive: `python3 scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md` exits 0; all 6 backing-card links resolve to chapter-7 sections in `_chapter_overviews.md`.
    - Negative: any new card uncovered in the volume OR backing-card link resolving to a non-chapter-7 anchor fails AC-10.1.
  - AC-10.2: cb-volume-outline.md gains a parallel new chapter section listing the same 6 cards under a "Chapter 7 — Chinese-CB Trading Strategy Playbook" heading.
    - Positive: outline and draft chapter-7 headings + card lists agree byte-for-byte on card basenames; `python3 scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md` exits 0.
    - Negative: outline chapter-7 heading missing OR card list disagreement fails AC-10.2.
  - AC-10.3: `_chapter_overviews.md` `CHAPTER_OVERVIEW_MAP_V1` JSON map gains a 7th `chapters` entry with `n: 7`, title "Chinese-CB Trading Strategy Playbook", and `cards` array listing all 6 new basenames.
    - Positive: JSON map has 7 chapter entries; `python3 scripts/kb/lint_cards.py --check-trans` exits 0 (TRANS-002 coverage gate).
    - Negative: JSON map missing the 7th entry OR cards array missing any of the 6 basenames fails AC-10.3.

- AC-11: Manifest rebuild zero retractions; aggregate count grows by exactly 6.
  - Positive: `python3 scripts/kb/build_manifest.py --retraction-check` reports `Cards: 264` post-merge (was 258 at HEAD `1dc2413`); per-08 reports 40 (was 34); no other vertical's count changes.
  - Negative: any retraction OR any per-vertical count drift outside `+6 on 08` fails AC-11.

- AC-12: Smoke-test scaling floor + new strategy-vocabulary FTS5 predicates.
  - AC-12.1: `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS = 264` (was 258).
    - Positive: `python3 scripts/kb/smoke_manifest_scaling.py` exits 0 with `PASS`.
    - Negative: any leftover `MIN_CARDS = 258` value fails AC-12.1.
  - AC-12.2: smoke predicates include at least 6 cb-strategy-vocabulary English-token AND-queries under the new `cb_china_strategy_required` kind (per DEC-D RESOLVED), each returning ≥1 08 hit. Canonical safe predicate set (FTS5-tokenization-tested): `three AND line AND duplex`, `double AND low`, `downward AND revision`, `forced AND redemption`, `basket AND diversification`, `exchangeable AND bond`. The new kind requires extending `_expected_hit()` (around line 549 of `smoke_manifest_scaling.py`) with a new dispatch clause mapping `cb_china_strategy_required` to `{CB_SUBCORPUS}` expected-hit semantics, mirroring the existing `cb_required` branch.
    - Positive: each of the 6 named English-token AND-queries appears in `smoke_manifest_scaling.py` under the `cb_china_strategy_required` kind; the smoke run reports per-predicate hit counts ≥1 in the 08 column; `_expected_hit()` dispatch correctly resolves the new kind.
    - Negative: any predicate returning 0 hits (e.g., due to FTS5 mixed-script tokenization fragility) is replaced with a working AND-query alternative before commit; introducing the new kind without a corresponding `_expected_hit()` clause fails AC-12.2 (the dispatch fall-through would emit an unknown-kind diagnostic). Chinese-token predicates (单字 / mixed-CJK) are explicitly disallowed as closure evidence due to FTS5 tokenization brittleness — they may be used in card prose but not as smoke-floor evidence.

- AC-13: Full 14-gate stack exits 0 at closure commit.
  - Positive: all of `lint_cards.py {basic, --check-deps, --check-skills, --check-style-guide, --check-primitives, --check-trans}`, `check_source_matrix.py`, `check_rule_registry.py`, `build_manifest.py --retraction-check`, `check_volume_citations.py` ×3 volumes, `smoke_manifest_scaling.py`, `pytest scripts/kb/tests` all exit 0.
  - Negative: any non-zero exit code from any gate fails AC-13.

- AC-14: Closure audit ledger appended to STATUS.md (NOT plan) as a v17
  supplement block.
  - Positive: STATUS.md gains a "v17 03 08 CB Section B Extension Closure (YYYY-MM-DD)" section that records: M0 baseline 34 per-08 + 258 aggregate; M3 imported 6 cards; M4 auxiliary triplet extended; M5 smoke floor 264 + N new predicates; M6 14-gate stack exit-0 evidence; the 5 SHA256 diff-zero invariants preserved.
  - Negative: missing supplement block fails AC-14.

- AC-15: Stance/row orphan policy preserved.
  - AC-15.1: every admitted per-08 primary stance is cited by ≥1 accepted card after import.
    - Positive: `primary-anduquan` cited by 6 master cards; `primary-anduquan-3ed` cited by 2 imported cards; `primary-tao-tao-hai` cited by 4 imported cards.
    - Negative: any admitted stance with 0 citing cards triggers AC-19-style orphan rule and must either gain a citing card OR be pruned (mirror of v16 Round-3 `primary-hkfrs9` orphan-stance handling).
  - AC-15.2: every quotable supporting matrix row used by the 6 imported cards continues to satisfy the supporting-only orphan exemption (no change to existing supporting rows).

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)
The implementation includes all 15 acceptance criteria across M0-M6, the
6-card import with full frontmatter preservation, the single-stance FM006
extension with paired ≥4-fixture coverage, in-place auxiliary triplet
extension (including `CHAPTER_OVERVIEW_MAP_V1` JSON map), volume chapter +
outline updates with one backing-card link per imported card, smoke-test
predicate set covering all six vocabulary themes (三线复式 / 双低 / 下修博弈 /
摊大饼 / 复式兑现 / CB-vs-EB), STATUS.md closure ledger, optional
`07_subcorpus_08_stance_vocabulary.md` update (per DEC-E), and 14-gate stack
exit-0 evidence with full pytest run.

### Lower Bound (Minimum Acceptable Scope)
The implementation imports the 6 cards verbatim from sibling, adds exactly
one new admissible value (`primary-tao-tao-hai`) to the per-08 FM006 admit-set
in both validators with the minimum 2 positive + 2 negative paired fixtures,
extends the auxiliary triplet enough to satisfy SCOPE-001/002/003 + TRANS-002
(JSON map coverage), adds 1 backing-card link per new card in the
volume + outline pair, bumps `MIN_CARDS = 264` + ≥6 working
strategy-vocabulary FTS5 predicates (kind reused or new), runs the 14-gate
stack to exit 0, and appends the STATUS.md closure ledger.

### Allowed Choices
- Can use: identical sibling card text byte-for-byte after the Critical-Rule-1
  audit; the existing per-08 FM006 dispatch helper (extend the per-08 admit-set
  + add one stance→PDF coupling entry); existing TRANS-002 JSON-map gate;
  existing `_expected_hit()` reuse with `cb_required` kind OR a new
  `cb_china_strategy_required` kind handled in `smoke_manifest_scaling.py`;
  the existing v14/v15/v16 sibling-merge RLCR pattern (M0-M6 milestones,
  loop directory under `.humanize/rlcr/<timestamp>/`, BitLesson discipline).
- Cannot use: any modification to the 10 master-only v13a/v13b cards; any
  rewrite of the 6 existing master cards that currently declare
  `primary-anduquan`; any matrix `provenance`-column extension; any import of
  sibling's `_phase_0_delta_list.md` artifact; any merge of sibling's
  divergent edits on the 11 shared-filename cards (deferred to future-19);
  any new gate logic or new diagnostic kind beyond what already exists; any
  `git add -A` / `git add --all` / `git add .` during the loop; any AI
  co-authorship line in commit messages.

> **Deterministic Design Note**: This plan is a near-clone of v14/v15/v16
> sibling-merge plans. Path boundaries are narrow: the FM006 extension is
> exactly one new value; the auxiliary triplet pattern is fixed; the volume
> chapter pattern is one of two DEC-B(a)/DEC-B(b) options; the smoke
> predicate pattern is one of two DEC-D(a)/DEC-D(b) options. Bounds converge
> tightly because the deliverable shape is dictated by the sibling card set
> + master's existing per-08 surface invariants.

## Feasibility Hints and Suggestions

### Conceptual Approach

```
M0 (baseline)
├── capture per-08 card count = 34, aggregate manifest = 258
├── enumerate the 10 master-only v13a/v13b cb-china-* cards (5th hard invariant)
└── snapshot HEAD SHA256 for the 5-invariant protected set

M1 (matrix admission) — SKIPPED
   (rows 208 + 210 + 211 already exist; no admission step needed)

M2 (FM006 stance extension) — per DEC-A RESOLVED = omit alias
├── add "primary-tao-tao-hai" to ALLOWED_SOURCE_STANCE in build_manifest.py
├── add "primary-tao-tao-hai" to per-08 admit-set in lint_cards.py
├── add stance→PDF coupling entry in _lint_fm006_dispatch.py _STANCE_PDF_SINGLE
├── add 2 positive + 2 negative pytest fixtures (paired across lint/manifest)
└── (no primary-anduquan-2ed alias — sibling-parity deferred to future-18)

M3 (card import + Critical-Rule-1 audit)
├── copy 6 sibling card files into .claude/knowledge/08_convertible_bonds/
├── verify exact-byte preservation of curly-quote paths in frontmatter
├── per-card numeric-token audit per AC-4.1 classification scheme
├── rewrite any (e)-class plug-and-chug into qualitative reporting
└── write cr1-audit-ledger.md under loop directory

M4 (auxiliary triplet extension) — per DEC-B = new Chapter 7, DEC-E = update vocab doc
├── topical-collision boundary edits (3 cards: downward-revision-game, forced-redemption-tactics-2020s, basket-diversification-strategy) FIRST so subsequent prose reflects scoped text
├── _source_role_map.md: append 6 new rows after the existing 34-card block
├── _chapter_overviews.md: extend CHAPTER_OVERVIEW_MAP_V1 JSON map with 7th chapter entry "Chinese-CB Trading Strategy Playbook"; add 6 topic paragraphs
├── _dependency_order.md: add 6 prerequisite edges into existing master cards
└── _corpus_planning/07_subcorpus_08_stance_vocabulary.md: append 1 new admit-set bullet for primary-tao-tao-hai

M5 (smoke + manifest) — per DEC-D = add new cb_china_strategy_required kind
├── bump MIN_CARDS 258 → 264 in smoke_manifest_scaling.py
├── introduce new "cb_china_strategy_required" kind constant
├── extend _expected_hit() dispatch (around line 549) with new clause mapping kind to {CB_SUBCORPUS}
├── author 6 English-token AND-queries (three AND line AND duplex; double AND low; downward AND revision; forced AND redemption; basket AND diversification; exchangeable AND bond)
├── rebuild manifest (build_manifest.py --retraction-check)
└── verify Cards: 264, 08 at 40, no retractions, no per-vertical drift

M6 (volume + closure) — per DEC-B = new Chapter 7
├── append "Chapter 7 — Chinese-CB Trading Strategy Playbook" to cb-volume-draft.md after current Chapter 6 (line 493+)
├── append parallel Chapter 7 section to cfa-quick-read-cb-volume-outline.md
├── ensure 6 backing-card links resolve to chapter-7 sections in _chapter_overviews.md
├── run full 14-gate stack to exit 0
├── append STATUS.md v17 closure ledger
└── final RLCR Codex sign-off
```

### Relevant References

- `/home/jakeshea/CFA_reading_refreshed_CB_Knowledge_base/.claude/knowledge/08_convertible_bonds/cb-china-{three-line-duplex-strategy,forced-redemption-tactics-2020s,basket-diversification-strategy,cb-vs-eb-comparison,double-low-strategy,downward-revision-game-strategy}.md` — the 6 source cards (already audited 12 rounds in sibling)
- `_corpus_planning/05_source_matrix.md` lines 208 + 210 + 211 — the 3 already-admitted Chinese PDF rows (curly quotes intact); line 209 is the EPUB-blacklisted 攻守 row that MUST NOT be cited
- `scripts/kb/_lint_fm006_dispatch.py` lines 78-86 (current per-08 stance→PDF coupling) + line 285-286 (per-08 admit-set) — the patch site for `primary-tao-tao-hai`
- `scripts/kb/lint_cards.py` line 278 (`ALLOWED_SOURCE_STANCE`) — the patch site for `primary-tao-tao-hai`
- `scripts/kb/build_manifest.py` line 225 (`ALLOWED_SOURCE_STANCE`) — the patch site for `primary-tao-tao-hai`
- `scripts/kb/smoke_manifest_scaling.py` line 404-410 (`cb_required` block) + line 549 (`_expected_hit` kind dispatch) — the patch site for `MIN_CARDS` and new predicates
- `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` lines 1-65 — the `CHAPTER_OVERVIEW_MAP_V1` JSON map (TRANS-002 validates explicit chapter→card coverage)
- `volumes/cb-volume-draft.md` Chapter 6 at line 493 — current Chinese-Market Practice chapter (13 cards already; DEC-B(a) adds a new Chapter 7, DEC-B(b) extends Chapter 6)
- `plans/cfa-quick-read-kb-plan-v16-merge-sibling-03-fra-extension.md` — the precedent plan whose pattern v17 inherits (same M0-M6 milestone structure, same SHA256 invariant pattern, same RLCR closure ritual)

## Dependencies and Sequence

### Milestones

1. **M0 — Baseline + Inventory**: capture per-08 = 34 + aggregate = 258 + 10-card master-only protected set + 5-invariant SHA256 snapshot.
   - Phase A: enumerate per-08 surface + verify count via `find ... | wc -l`
   - Phase B: snapshot the 10 master-only v13a/v13b card filenames + compute SHA256
   - Phase C: snapshot 4 prior closure protected paths (v13a/v13b/v14/v15/v16)

2. **M1 — Source matrix admission** — **SKIPPED**: matrix rows 208 (安道全 2014 2ed), 210 (安道全 2023 3ed), 211 (攻守 PDF) already present; no admission step needed. (Row 209 is the 攻守 EPUB; non-quotable per DEC-2 EPUB-blacklist.)

3. **M2 — FM006 stance vocabulary extension** (depends on M0): add 1 new admissible value (`primary-tao-tao-hai`) + stance→PDF coupling + paired test fixtures.
   - Step 1: extend `ALLOWED_SOURCE_STANCE` in both validators
   - Step 2: extend per-08 admit-set + stance→PDF coupling table
   - Step 3: author paired fixtures (2 positive + 2 negative minimum)
   - Step 4: smoke local lint + manifest gate exit 0
   - Step 5: rollback-on-failure gate (if any of Steps 1-4 fail, restore via `git restore` before M3)

4. **M3 — Card import + Critical Rule 1 audit** (depends on M2 success): copy 6 cards into per-08 + numeric-token audit + qualitative-reporting rewrites where needed.
   - Step 1: file copy from sibling (preserves exact-byte frontmatter, including curly-quote paths)
   - Step 2: numeric-token classification per AC-4.1
   - Step 3: rewrite (e)-class arithmetic to qualitative reporting
   - Step 4: write `cr1-audit-ledger.md` under loop dir
   - Step 5: local lint + manifest gate exit 0 (cards admit)

5. **M4 — Auxiliary triplet extension** (depends on M3 commit): extend `_source_role_map.md` (6 new rows), `_chapter_overviews.md` (JSON map + prose), `_dependency_order.md` (6 new prerequisite edges). Optionally extend `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` per DEC-E.
   - Step 1: role-map extension (append-only)
   - Step 2: chapter-overviews JSON map + prose extension (per DEC-B chapter placement)
   - Step 3: dependency-order extension
   - Step 4: optional stance-vocabulary doc extension
   - Step 5: SCOPE-001/002/003 + TRANS-002 local gates exit 0

6. **M5 — Smoke + manifest rebuild** (depends on M4 commit): bump `MIN_CARDS` 258→264, add ≥6 strategy-vocabulary FTS5 predicates (per DEC-D kind choice), rebuild manifest, verify 264 cards / 08 at 40 / no retractions.
   - Step 1: `MIN_CARDS` bump
   - Step 2: predicate authoring + FTS5 hit-count verification per predicate
   - Step 3: `_expected_hit()` kind dispatch update (if DEC-D(a))
   - Step 4: `build_manifest.py --retraction-check` exit 0

7. **M6 — Volume + closure ledger + 14-gate stack** (depends on M5 commit): extend `volumes/cb-volume-draft.md` + `volumes/cfa-quick-read-cb-volume-outline.md` per DEC-B; run full 14-gate stack; append STATUS.md v17 ledger; final RLCR sign-off.
   - Step 1: volume + outline extension
   - Step 2: full 14-gate stack run + evidence capture
   - Step 3: STATUS.md ledger append
   - Step 4: final RLCR Codex sign-off (COMPLETE + code-review-clean)

## Task Breakdown

Each task carries exactly one routing tag: `coding` (Claude executes) or `analyze` (Codex executes via `/humanize:ask-codex`).

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task-01 | M0 baseline capture: per-08 count, aggregate manifest count, 10 master-only card SHA256 snapshot, 5-invariant protected-set snapshot | AC-1.1, AC-1.2 | coding | - |
| task-02 | M2: add `primary-tao-tao-hai` to `ALLOWED_SOURCE_STANCE` in both validators; extend per-08 admit-set; add stance→PDF coupling table entry | AC-2.1, AC-2.2 | coding | task-01 |
| task-03 | M2: author 2 positive + 2 negative paired pytest fixtures for `primary-tao-tao-hai` admission and stance/PDF coupling | AC-2.5 | coding | task-02 |
| task-04 | M2 verification: run full lint + manifest gate + fixtures locally; rollback via `git restore` if any failure | AC-2.1-2.5 | coding | task-03 |
| task-05 | M3: copy 6 sibling card files into per-08 directory preserving exact-byte frontmatter (curly quotes intact) | AC-3.1, AC-3.2, AC-3.3 | coding | task-04 |
| task-06 | M3: per-card numeric-token Critical-Rule-1 audit; classify each token (a-e); rewrite (e)-class to qualitative reporting | AC-4.1, AC-4.2 | analyze | task-05 |
| task-07 | M3: EPUB blacklist sweep on the 6 imported cards (grep for `.epub`); fail-loud on any reference | AC-5.1, AC-5.2 | coding | task-05 |
| task-08 | M3 verification: lint + manifest gates exit 0 on the 6 newly imported cards | AC-3, AC-4, AC-5 | coding | task-06, task-07 |
| task-12 | M3 follow-on: author topical-collision boundary `Out of scope:` + outbound `See also:` on the 3 overlap cards (downward-revision-game, forced-redemption-tactics-2020s, basket-diversification-strategy); reverse-link prohibition per AC-1.2 unless DEC-C admits exception set | AC-9.1, AC-9.2, AC-9.3 | coding | task-08 |
| task-09 | M4: append 6 new rows to `_source_role_map.md` (after existing 34-card block); existing rows byte-identical | AC-6.1, AC-7 | coding | task-12 |
| task-10 | M4: extend `_chapter_overviews.md` `CHAPTER_OVERVIEW_MAP_V1` JSON map (per DEC-B) + add 6 topic paragraphs reflecting final scoped card text from task-12 | AC-6.2 | coding | task-09 |
| task-11 | M4: add 6 prerequisite edges to `_dependency_order.md` linking new cards to existing master cards | AC-6.3 | coding | task-10 |
| task-13 | M4 verification: SCOPE-001/002/003 + TRANS-002 gates exit 0 | AC-6, AC-7 | coding | task-11 |
| task-14 | M4 (per DEC-E RESOLVED = update now): extend `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` to include `primary-tao-tao-hai` (one new admit-set bullet appended; existing content byte-identical) | AC-8.1 | coding | task-13 |
| task-15 | M5: bump `MIN_CARDS = 258 → 264` in `smoke_manifest_scaling.py` | AC-12.1 | coding | task-13 |
| task-16 | M5: introduce new `cb_china_strategy_required` kind (per DEC-D RESOLVED); extend `_expected_hit()` dispatch; author 6 English-token AND-queries; verify each returns ≥1 08 hit | AC-12.2 | analyze | task-15 |
| task-17 | M5: rebuild manifest; verify Cards: 264 / 08 at 40 / no retractions / no other-vertical drift | AC-11 | coding | task-15, task-16 |
| task-18 | M6: append new Chapter 7 "Chinese-CB Trading Strategy Playbook" to `volumes/cb-volume-draft.md` (per DEC-B RESOLVED); add 6 backing-card links resolving to chapter-7 sections in `_chapter_overviews.md` | AC-10.1, AC-10.3 | coding | task-13 |
| task-19 | M6: append parallel Chapter 7 section to `volumes/cfa-quick-read-cb-volume-outline.md` in lockstep with cb-volume-draft chapter placement | AC-10.2 | coding | task-18 |
| task-20 | M6: run full 14-gate stack; capture exit-code evidence | AC-13 | coding | task-17, task-19 |
| task-21 | M6: append v17 closure ledger to `STATUS.md` (5 SHA256 invariants preserved, M0-M6 evidence) | AC-14, AC-15 | coding | task-20 |
| task-22 | M6: final RLCR Codex cross-vertical sign-off via `/humanize:start-rlcr-loop` round-summary protocol | AC-1.2, AC-15 | analyze | task-21 |

## Claude-Codex Deliberation

### Agreements
- The 6 sibling cards' content is sound (already passed 12 Codex review rounds in sibling); v17 is a structural import, not a re-author.
- Master's per-08 surface is at 34 cards (not 24); aggregate manifest is at 258; expected post-merge is 40 per-08 + 264 aggregate.
- `primary-anduquan-3ed` is already admissible in both master validators; only `primary-tao-tao-hai` requires extension.
- The 14-gate closure stack, SHA256 diff-zero invariant pattern, RLCR loop discipline, and BitLesson recording cadence all carry over from v14/v15/v16 unchanged.
- Critical Rule 1 audit (per AC-4) must be a manual classification pass — the linter alone cannot enforce.
- Topical collisions between `cb-china-downward-revision-game-strategy` ↔ `cb-china-downward-reset-signaling` + `cb-china-downward-conversion` AND `cb-china-forced-redemption-tactics-2020s` ↔ `cb-china-call-redemption-rules` + `cb-china-strong-call-game-theory` require explicit `Out of scope:` + `See also:` boundary language.
- Curly-quote frontmatter path preservation is non-negotiable (string mismatch silently breaks FM006 coupling).
- `volumes/cfa-quick-read-cb-volume-outline.md` must be updated in lockstep with `volumes/cb-volume-draft.md` (v16 precedent for FRA Chapter 7 set this pattern).

### Resolved Disagreements
- **Baseline inventory error**: Claude's draft v0 claimed per-08 = 24; Codex first-pass corrected to 34. Plan v1 adopts the verified count.
- **Stance-vocabulary scope**: Claude's draft v0 said add 3 stances (`primary-anduquan-2ed`, `primary-anduquan-3ed`, `primary-tao-tao-hai`); Codex confirmed `primary-anduquan-3ed` is already admitted, leaving only `primary-tao-tao-hai` as required. Plan v1 carries `primary-anduquan-2ed` as DEC-A user decision (sibling-parity vs minimum-touch).
- **Touch-scope invariant scope conflict**: Claude's draft v0 said "no file outside per-08 + FM006 + smoke" but then named volume + STATUS deliverables. Plan v1 expands the explicit allow-list to: per-08 cards + per-08 auxiliary triplet + FM006 dispatch + ALLOWED_SOURCE_STANCE in both validators + smoke_manifest_scaling.py + cb-volume-draft + cb-volume-outline + STATUS.md + optional 07_subcorpus_08_stance_vocabulary.md (per DEC-E).
- **TRANS-002 JSON-map requirement**: Claude's draft v0 said extend `_chapter_overviews.md` prose; Codex pointed out the file's `CHAPTER_OVERVIEW_MAP_V1` JSON-comment-block at the head is what TRANS-002 validates. Plan v1 requires both JSON map AND prose updates.
- **Smoke predicate kind**: Claude's draft v0 named a new `cb_china_strategy_required` kind; Codex pointed out `smoke_manifest_scaling.py` `_expected_hit()` line 549 hardcodes known kinds. Plan v1 carries DEC-D as user choice between (a) add new kind + extend dispatch and (b) reuse existing `cb_required` kind.
- **Critical Rule 1 audit scope**: Claude's draft v0 said "likely includes backtest stats"; Codex broadened to "threshold formulas, score weights, portfolio caps, dates, percentage caps, name-count bands, simulated logs". Plan v1's AC-4.1 enumerates 5 token classes (a-e) and requires a per-token disposition ledger.
- **Matrix line-number error (Round 1 review)**: Plan v1 referenced 攻守 PDF at matrix row 207 (which is actually Lando). Codex Round 1 corrected to row 211; Plan v2 fixed all in-text references. Matrix lines confirmed: 208 = 安道全 2014 2ed, 209 = 攻守 EPUB (blacklisted, MUST NOT cite), 210 = 安道全 2023 3ed, 211 = 攻守 PDF (the actual `primary-tao-tao-hai` coupling target).
- **AC-1.2 enumeration gap (Round 1 review)**: Plan v1 said "5th SHA256 diff-zero invariant" but did not enumerate every byte-immutable path. Codex Round 1 flagged. Plan v2's AC-1.2 enumerates: 10 master-only v13a/v13b cards + 3 v8-base China cards that declare `primary-anduquan` + 21 remaining v8-base 08 cards + all v13a/v13b/v14/v15/v16 prior-closure protected surfaces, with the explicit per-file allow-list spelled out.
- **AC-9 invariant conflict (Round 1 review)**: Plan v1's AC-9 required "converse See also links both directions" which would force reverse edits into byte-immutable master cards. Plan v2's AC-9 explicitly scopes cross-links to OUTBOUND-only (from the 6 new cards), with reverse edits forbidden unless DEC-C admits a named exception set.
- **3rd topical collision (Round 1 review)**: Codex flagged `cb-china-basket-diversification-strategy` vs `cb-relative-value-screens` overlap (long-only retail basket vs Calamos-style desk-arbitrage). Plan v2 adds AC-9.3 with mandatory boundary language and `See also:` cross-link (outbound from the new card only).
- **AC-12.2 Chinese predicate brittleness (Round 1 review)**: Plan v1 listed mixed-CJK candidate predicates (`安道全`, `攻守`); FTS5 tokenization for mixed-script tokens is fragile and would create unstable closure evidence. Plan v2 specifies a 6-predicate English-vocabulary AND-query set: `three AND line AND duplex`, `double AND low`, `downward AND revision`, `forced AND redemption`, `basket AND diversification`, `exchangeable AND bond`.
- **AC-2.5 coverage gap (Round 1 review)**: Plan v1's AC-2.5 fixtures hit the per-08 admit-set helper but did not explicitly require coupling-table coverage. Plan v2 requires both the per-08 admit-set helper AND the `_STANCE_PDF_SINGLE` stance→PDF coupling table to be covered.
- **task-12 dependency error (Round 1 review)**: Plan v1 had task-12 depend on task-10. Codex Round 1: task-12 (boundary language) should depend on task-08 (imported/audited cards) and run BEFORE task-09/task-10 so the role-map and chapter-overview prose can describe final scoped card text. Plan v2's task-12 now depends on task-08 and is sequenced before task-09/10.
- **DEC-D recommendation vs user resolution (Round 1 review + Phase 6 resolution)**: Codex recommended (b) reuse `cb_required` — avoids a new `_expected_hit()` dispatch branch with no semantic gain. Plan v2 listed (b) as the default. Phase 6 user resolution overrode to (a) — add new `cb_china_strategy_required` kind for finer-grained smoke reporting. Plan v3's AC-12.2 + task-16 + Feasibility M5 sequence updated to require the new kind constant + extended `_expected_hit()` dispatch clause around line 549.

### Convergence Status
- Final Status (after Phase 5 convergence loop + Phase 6 user resolution): **`converged`**. All 5 DEC items resolved by user in Phase 6 (DEC-A omit alias / DEC-B new Chapter 7 / DEC-C outbound-only / DEC-D new `cb_china_strategy_required` kind / DEC-E update vocab doc now). Plan v3 carries all resolutions hard-coded into AC-12.2, AC-10, AC-1.2 allow-list, and the task table.

## Pending User Decisions

All 5 DEC items resolved by user in Phase 6 of plan generation. Decisions
recorded below for traceability; no `PENDING` items remain.

- DEC-A: Should v17 admit `primary-anduquan-2ed` as a sibling-parity alias for the 2014 2nd-edition PDF, or restrict the stance extension to only `primary-tao-tao-hai`?
  - Claude Position: omit `primary-anduquan-2ed` for minimum-touch.
  - Codex Position: same recommendation.
  - Tradeoff Summary: admitting the alias costs a validator-line + 1 fixture pair; omitting it leaves a sibling-vocabulary gap that future-18 can close cheaply.
  - **Decision Status: RESOLVED — Omit alias.** Only `primary-tao-tao-hai` is added to the per-08 admit-set; sibling-parity gap deferred to future-18.

- DEC-B: Where should the 6 new strategy cards be placed in `volumes/cb-volume-draft.md`?
  - Claude Position: (a) new Chapter 7.
  - Codex Position: (a) is feasible if JSON map + outline updated consistently.
  - Tradeoff Summary: (a) cleaner scope; (b) minimum structural footprint but unwieldy 19-card chapter.
  - **Decision Status: RESOLVED — New Chapter 7 "Chinese-CB Trading Strategy Playbook"** appended after current Chapter 6. Requires lockstep updates to `CHAPTER_OVERVIEW_MAP_V1` JSON map (add 7th `chapters` entry) and `volumes/cfa-quick-read-cb-volume-outline.md` (add new chapter section).

- DEC-C: Should v17 author reverse "See also" cross-links FROM existing master cards TO the 6 new cards?
  - Claude Position: outbound-only from new cards (preserves byte-identical invariant).
  - Codex Position: reverse edits valuable but conflict with the master-card preservation invariant.
  - Tradeoff Summary: outbound-only cleaner under the invariant; bi-directional improves UX but breaks the byte-identical guarantee.
  - **Decision Status: RESOLVED — Outbound-only.** No reverse-link exception set; existing master cards remain byte-identical. Discoverability of new cards from existing cards relies on role-map + chapter-overviews, not inline cross-links. AC-1.2 PPS preserved as-is with no whitelisted reverse edits.

- DEC-D: Should `smoke_manifest_scaling.py` use a new predicate kind or reuse `cb_required`?
  - Claude Position: (b) reuse `cb_required`.
  - Codex Position: (b) reuse — minimum footprint, no semantic gain from (a).
  - Tradeoff Summary: (a) finer-grained smoke reporting; (b) minimum code change.
  - **Decision Status: RESOLVED — Add new `cb_china_strategy_required` kind** (user override of joint recommendation in favor of finer-grained smoke reporting). M5 must extend `_expected_hit()` (around line 549) with a new dispatch clause mapping the kind to `{CB_SUBCORPUS}` expected-hit semantics, in addition to the predicate authoring in the new `cb_china_strategy_required` block.

- DEC-E: Should `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` be updated in M4 or deferred to future-18?
  - Claude Position: update now.
  - Codex Position: same — update now.
  - Tradeoff Summary: update-now is the right precedent; defer creates known doc-validator drift.
  - **Decision Status: RESOLVED — Update now.** M4 includes the stance-vocabulary doc extension. AC-1.2 allow-list confirmed to include `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` (mod allowed; one new bullet for `primary-tao-tao-hai` added without rewriting existing content).

## Implementation Notes

### Code Style Requirements
- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", "DEC-", "M0/M1/M2/...", or similar workflow markers.
- These terms belong in the plan document and round summaries, not in card frontmatter, validator code, test fixtures, smoke predicates, or commit messages.
- Use descriptive, domain-appropriate naming in code (e.g., `primary-tao-tao-hai` stance, `cb-china-three-line-duplex-strategy` card basename, `cb_china_strategy_required` smoke kind if DEC-D(a)).
- Commit messages may reference the plan by version (`v17`) and the round number (`Round N`) but must not embed AC/DEC/Milestone identifiers in card/code surfaces themselves.

### Loop Discipline (RLCR-aligned, inherited from v14/v15/v16)
- Loop directory at `.humanize/rlcr/<timestamp>/`; never staged.
- Each round writes `round-N-summary.md`; Codex reviews; loop continues until `COMPLETE` + code-review-clean.
- BitLesson updates per round per `.humanize/bitlesson.md` discipline (the v16-queued lesson candidates — FTS5 predicate-tokenization, local-Source-marker discipline, multi-round documentation-vs-implementation drift, CI-equivalent author environment — are post-v17 maintenance pass; v17 itself does not author them).
- All commits without AI co-authorship; no `--no-verify`; never `git add -A` / `git add .` / `git add --all`.
- The 5-invariant protected set MUST be re-verified at every commit (not just at closure): `git diff --stat <baseline-sha>..HEAD` must show zero modifications to the 10 protected master-only cards + the v13a/v13b/v14/v15/v16 protected paths.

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

# v17 Draft: Merge Sibling 08 Convertible-Bonds Section B Cards

## Origin

The sibling repository `/home/jakeshea/CFA_reading_refreshed_CB_Knowledge_base`
ran a "v12 08 PDF-refresh" plan stream (12 rounds, last commit `a10cf88`) that
authored six new China-CB strategy cards anchored on two PDFs that are already
present in master's source matrix (rows 206 and 207). Master diverged from the
sibling across v13a/v13b (Chinese-CB), v14 (QM), v15 (06 FI), and v16 (03 FRA),
so the merge is **scope-limited to the six new cards** and their auxiliary-file
ripples — NOT a full sibling-tree sync.

## Goal

Bring master `/home/jakeshea/CFA_reading` to functional equivalence with sibling
`/home/jakeshea/CFA_reading_refreshed_CB_Knowledge_base` v12 08 PDF-refresh
on the per-08 Section B card surface only:

- Import 6 sibling-only `cb-china-*-strategy.md` (and variant) card files into
  `.claude/knowledge/08_convertible_bonds/`.
- Extend per-08 FM006 stance vocabulary to admit the new stances those cards
  declare.
- Update the 3 per-08 auxiliary files (`_source_role_map.md`,
  `_chapter_overviews.md`, `_dependency_order.md`) IN PLACE so they cover the
  6 new cards, without disturbing master's v13a/v13b 10-card additions or any
  v14-v16 closure.
- Bump manifest scaling smoke test floor from `MIN_CARDS=258` to `MIN_CARDS=264`
  and add a `cb_china_strategy_required` (or similarly-named) FTS5 predicate
  set capturing the new vocabulary: 三线复式 / 双低 / 下修博弈 / 摊大饼 /
  复式兑现 / CB-vs-EB.
- Run all 14 closure gates to exit 0 at the closure commit.

## The 6 Cards Being Imported

| Sibling card basename | Primary anchor | Topic |
|------------------------|----------------|-------|
| `cb-china-three-line-duplex-strategy.md` | 安道全 2023 3ed PDF pp.97-149 | 三线—复式 buy-side price-thresholds (建仓线 / 加仓线 / 重仓线) paired with sell-side 强赎-trigger line |
| `cb-china-forced-redemption-tactics-2020s.md` | 安道全 2023 3ed PDF pp.171-298 | 复式兑现 holder-side sell-and-buy-back playbook anchored on strong-call (强赎) trigger price |
| `cb-china-basket-diversification-strategy.md` | 攻守 PDF pp.63-86 | 摊大饼 multi-strategy composite (三个尽可能: max strategy types, max name count, single-name ≤ 5%) under 筛选分散 / 不做预测 / 低频轮动 / 小步调仓 governing principles |
| `cb-china-cb-vs-eb-comparison.md` | 攻守 PDF pp.38-62 | CB-vs-EB framing ("牛市都一样, 熊市大不同") driven by shareholder-incentive asymmetry on 下修 willingness |
| `cb-china-double-low-strategy.md` | 攻守 PDF pp.63-86 | 双低 defensive screen on (price ∩ premium) implemented via 双低数值 composite score; adjustable (X, Y) weighting; reported 2017-12-29 → 2020-03-06 backtest |
| `cb-china-downward-revision-game-strategy.md` | 攻守 PDF pp.63-86 | 下修博弈 3-category taxonomy (被动下修 / 主动下修 / 特殊事件博弈) plus selection criteria; distinct from mechanics card |

## The 2 Source PDFs (Already in Master Matrix)

| Path | SHA256 | Master matrix row |
|------|--------|-----|
| `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书"三线—复式"策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` | `94a072d2f9fd8e6aded27a7b4d44b4967b49407b09ff9898ca756c9f1e9aee49` | row 206 (安道全 2023 3ed; OK 529.8 cpp; quotable:yes; primary; extension) |
| `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守...pdf` | `e714e7459f99dfac9076ebc90a3ed5cffa3970e1bce1d3896b11fea94b58bffb` | row 207 (攻守 1ed PDF; EPUB-derived; Stage-B canary passed v13a Round 0; OK 668.6 cpp; quotable:yes; primary; extension) |

NO matrix admission step needed — the rows already exist.

## Per-08 FM006 Stance Vocabulary Extension

Sibling extended per-08 FM006 to admit:

- `primary-anduquan-2ed` — bound to the 2014 2nd-edition PDF basename (split
  out from the legacy `primary-anduquan` value).
- `primary-anduquan-3ed` — new value bound to the 2023 3rd-edition PDF
  basename. Used by the 2 安道全-anchored cards.
- `primary-tao-tao-hai` — new value bound to the 攻守 PDF basename.
  Used by the 4 攻守-anchored cards.

Master must absorb the same 3 additions without breaking the 3 existing
master-only China cards that currently declare `Source Stance:
primary-anduquan` against the 2014 PDF. Implementation options for the
2ed-alias transition (DEC-A): (a) retain `primary-anduquan` as an alias
bound to the 2014 PDF and add `primary-anduquan-2ed` as a new admissible
value (sibling DEC-20 approach); (b) hard-migrate the 3 existing cards'
`Source Stance:` line from `primary-anduquan` → `primary-anduquan-2ed` and
drop the alias entirely (cleaner end-state, more frontmatter edits).

## Preservation Invariants

- **Inv-1 (master-only v13a/v13b 10 cards)**: these 10 `cb-china-*.md` cards
  must remain unchanged on disk:
  - cb-china-csdc-settlement-mechanics
  - cb-china-csrc-disclosure-timing
  - cb-china-default-cohort-attribution
  - cb-china-distressed-workouts
  - cb-china-downward-reset-signaling
  - cb-china-exchange-price-limit-suitability-rules
  - cb-china-hkex-offshore-cb-comparison
  - cb-china-no-call-commitments
  - cb-china-strong-call-game-theory
  - cb-china-t-plus-zero-arbitrage
- **Inv-2 (master auxiliary files AHEAD)**: master's `_source_role_map.md`,
  `_chapter_overviews.md`, `_dependency_order.md` for per-08 are ahead of
  sibling's because they cover the 10 v13a/v13b cards sibling never saw.
  These files must be EXTENDED IN PLACE for the 6 new cards, not replaced.
- **Inv-3 (v13a/v13b/v14/v15/v16 closure SHA256 diff-zero preserved)**: the
  v16 plan tracked 4 prior closures under a hard SHA256 diff-zero invariant
  (v13a/v13b Chinese-CB, v14 QM, v15 06 FI, v16 03 FRA). v17 adds a 5th hard
  invariant: NO file outside the per-08 surface + the FM006 dispatch table +
  the smoke-scaling predicate set may be modified.

## Decision Points (Resolved Before Plan)

- **DEC-A (stance-vocabulary transition pattern)**: option (a) alias retention
  vs (b) hard-migration. Recommend (a) for minimum-disturbance — matches
  sibling's DEC-20 resolution and avoids touching 3 master cards that have
  passed Codex review.
- **DEC-B (provenance column adoption)**: sibling extended the source-matrix
  schema with a `provenance` column. OUT OF SCOPE for v17 — would force
  master-wide migration on all 60+ rows, far exceeds the 6-card import.
  Carry as a future-18 candidate.
- **DEC-C (`_phase_0_delta_list.md` governance artifact)**: sibling-specific
  workflow. NOT imported.
- **DEC-D (sibling's pre-existing card edits to shared filenames)**: sibling
  has divergent edits on cb-arbitrage-strategy, cb-china-call-redemption-rules,
  cb-china-downward-conversion, cb-china-trading-mechanics,
  cb-conversion-feature-mechanics, cb-credit-spread-machinery,
  cb-default-and-recovery, cb-greeks-delta-gamma-vega,
  cb-mandatory-and-exotic-structures, cb-relative-value-screens,
  cb-volatility-surface. These edits were authored against a sibling base
  state that PREDATES master's v13a/v13b/v14/v15/v16 work, so reconciling
  them line-by-line is high-risk. OUT OF SCOPE for v17. Future-19 candidate
  if any of these edits prove substantively valuable in a focused audit.
- **DEC-E (cross-link additions in existing master cards)**: a one-line
  "See also" cross-link from existing master cards (e.g.,
  cb-china-downward-conversion → new cb-china-downward-revision-game-strategy;
  cb-china-strong-call-game-theory → new cb-china-forced-redemption-tactics-2020s)
  is IN SCOPE if and only if the link target IS one of the 6 new cards.
  Reverse links (new cards → existing master cards) are mandatory under
  AC-11 SCOPE symmetry (the dependency-graph completion gate).
- **DEC-F (volume disposition)**: master's `volumes/cb-volume-draft.md`
  needs to mention the 6 new strategy cards. Option (a): add a new
  Chapter "Chinese-CB Trading Strategy Playbook" section that lists each
  with a backing-card link. Option (b): leave the volume untouched and
  defer to a future-20 volume-refresh round. Recommend (a) for AC-12
  parity with v15/v16 (every new card gets a backing-card link in the
  corresponding volume chapter).
- **DEC-G (Critical Rule 1 compliance audit on imported cards)**: per
  master's CLAUDE.md Critical Rule 1, no worked numerical calculations.
  The 6 sibling cards likely include backtest stats (e.g., the
  2017-12-29 → 2020-03-06 双低 backtest mentioned in the frontmatter).
  Pre-import audit must screen each card for plug-and-chug arithmetic
  and rewrite as qualitative reporting if found.

## Out of Scope (Explicit)

- Sibling's source-matrix schema `provenance` column extension (DEC-B).
- Sibling's `_phase_0_delta_list.md` artifact (DEC-C).
- Sibling's divergent edits to 11 shared-filename cards (DEC-D).
- Sibling's other per-08 sibling-only changes beyond the 6 Section B cards.
- Modifications to any non-08 framework files or cards.
- Modifications to validator/manifest logic beyond the per-08 FM006 stance
  vocabulary extension and the smoke-scaling predicate addition.

## Expected Outcome

- **Manifest cards**: 258 → 264 (master + 6 new).
- **Per-08 cards**: 24 → 30.
- **Per-08 FM006 admit-set**: extended to include `primary-anduquan-2ed`,
  `primary-anduquan-3ed`, `primary-tao-tao-hai` (3 new values per option
  DEC-A(a); alias `primary-anduquan` preserved).
- **`smoke_manifest_scaling.py`**: `MIN_CARDS = 264`; new
  `cb_china_strategy_required` predicate set with ≥6 FTS5 predicates
  covering 三线复式 / 双低 / 下修博弈 / 摊大饼 / 复式兑现 / CB-vs-EB.
- **`volumes/cb-volume-draft.md`**: new chapter or section listing all 6
  cards with backing-card links (option DEC-F(a)).
- **All 14 closure gates exit 0** at closure commit.
- **5 hard SHA256 diff-zero invariants preserved**: v13a/v13b Chinese-CB +
  v14 QM + v15 06 FI + v16 03 FRA + (new) v16 03 FRA Round-2+ state itself
  (i.e., nothing outside the per-08 surface modified).
- **Closure ledger appended to STATUS.md** under a new v17 supplement
  section (not v16's; v17 is a separate plan-stream entry).

## Methodology / Reusable Pattern

This is a near-clone of the v14/v15/v16 sibling-merge pattern:

- **M0**: baseline capture + 4-bucket diff inventory (master vs sibling on
  per-08 surface + the 2 source PDFs + the FM006 dispatch table + the smoke
  scaling).
- **M1**: source-matrix row admission — SKIPPED because rows 206-207
  already exist in master.
- **M2**: per-08 FM006 stance vocabulary extension (DEC-A(a) — add 3 new
  values, retain `primary-anduquan` alias) + paired test fixtures.
- **M3**: import 6 sibling-only cards as-is (Critical-Rule-1 pre-import
  audit per DEC-G; tighten any plug-and-chug to qualitative reporting).
- **M4**: per-08 auxiliary-file extension in place — `_source_role_map.md`
  (6 new rows), `_chapter_overviews.md` (6 new topic paragraphs or a new
  "trading strategies" section), `_dependency_order.md` (6 new dependency
  nodes plus reverse cross-links from new to existing master cards per
  DEC-E SCOPE symmetry).
- **M5**: smoke-test scaling — bump `MIN_CARDS` 258 → 264; add
  `cb_china_strategy_required` predicate set.
- **M6**: manifest rebuild + 14-gate stack + AC-12 volume disposition (DEC-F(a)
  new chapter in `volumes/cb-volume-draft.md`) + STATUS.md v17 closure ledger.

## Loop Discipline (RLCR-aligned)

- Per-task routing: each task gets exactly one of `coding` (Claude executes)
  or `analyze` (Codex executes via `/humanize:ask-codex`).
- Loop directory `.humanize/rlcr/<timestamp>/` for round artifacts; never
  staged.
- Each round writes `round-N-summary.md`; Codex review verifies; loop
  continues until COMPLETE + code-review-clean.
- BitLesson updates per round per the standard `.humanize/bitlesson.md`
  discipline.
- All commits with no AI co-authorship; no `--no-verify`; never `git add -A`
  / `git add .` / `git add --all` during the loop.

--- Original Design Draft End ---
