# Subcorpus 10 — Finalized Stance Vocabulary

This document is the authoritative artifact for the subcorpus 10
(Behavioral Finance) admissible `Source Stance:` vocabulary. It exists
as a standalone file in `_corpus_planning/` because the parent
implementation plan must remain unmodified during the iterative review
loop; this file is the committed record of the design-derived
finalized stance set that the per-10 FM006 validator branches enforce.

## Methodology

Subcorpus 10 is opened as the eleventh closed vertical. Unlike
subcorpus 08 (whose admissible set is derived inventory-exactly from
24 already-authored cards), subcorpus 10 is opened with the
admissible set declared *forward-of-cards* so the FM006 branch lands
before card authoring. The finalized set is design-fixed by the v12
plan and the resolved decision DEC-1 (user chose "Extend notes +
ledger too"), narrowed by three source-matrix constraints:

1. A stance whose corresponding source-matrix row is
   `primary_or_supporting: supporting` cannot serve as a primary
   anchor — `CITE-009` rejects such citations. The Hart+Mas-Colell
   *Simple Adaptive Strategies* row at
   `_corpus_planning/05_source_matrix.md:222` is `supporting`, so no
   `primary-hart-mascolell` stance is admissible; Hart+Mas-Colell is
   supporting-source-only for the per-10 vertical. This does not admit
   `Source Stance: supporting-only` on 10; the stance vocabulary keeps
   FRA-pattern parity by requiring one of the four primary-anchor
   stances below.
2. A stance is admissible only if its corresponding source-matrix row
   includes `10` in the `subcorpora` column. Per the v12 Track-B (a)
   row extensions:
   - Shleifer 2000 row at `_corpus_planning/05_source_matrix.md:223`
     has `subcorpora: 10`. → `primary-shleifer` admitted.
   - Gennaioli + Shleifer 2018 row at line 224 has `subcorpora: 10`.
     → `primary-gennaioli-shleifer` admitted.
   - CFA L1 combined-PDF row at line 210 is extended in v12 Track-B
     (a) from `01, 02, 03, 05, 06, 07, 08, 09, 11, 17` to
     `01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 17` (adds
     04, 10, 12). → `primary-cfa` admitted for the per-10 branch,
     subject to "admit-only-defensive" semantics (see below).
   - CFA notes OCR row at line 217 is extended in v12 Track-B (a')
     from `01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 17` to
     `01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 17` (adds 10).
     → `primary-cfa-notes` admitted for the per-10 branch, subject
     to "admit-only-defensive" semantics (see below).
3. Legacy stances `theoretical` / `practitioner` / `mixed` were
   removed from `ALLOWED_SOURCE_STANCE` entirely in v10 (per the v10
   Round-6 enum cleanup). They remain unsupported on subcorpus 10
   regardless of any other consideration; the per-10 FM006 branch
   rejects them with an explicit error message naming the post-v10
   policy.

## OCR notes behavioral-content audit (Track B (a''))

The v12 Track-B (a'') audit examines `notes/CFA_note_2.ocr.pdf`
(119 pages, GOOD 1683.2 cpp) for pages that genuinely cover
behavioral-finance content (overconfidence in equity contexts, biases
in fixed-income decisions, anchoring in risk-budget allocation, etc.).

### Audit methodology

Two-pass programmatic scan over all 119 OCR JSON outputs at
`notes/CFA_note_2_ocr/CFA_note_2_<N>_res.json`:

**Pass 1 (exact-phrase scan, case-insensitive)** for the following
15 behavioral-finance signature phrases:

- `behavioral`, `behavioral finance`, `behavioral bias`,
- `overconfidence`, `loss aversion`, `prospect theory`,
- `mental accounting`, `disposition effect`, `herd behavior`,
- `representativeness heuristic`, `anchoring bias`, `framing effect`,
- `noise trader`, `limits to arbitrage`, `sentiment-based`.

**Pass 2 (fuzzy / OCR-tolerant patterns)** to catch OCR mis-recognition
of handwritten behavioral terms:

- `behav` / `beh[aw][vw]` (catches OCR variants like `Behawioral` /
  `Behawovial` / `behavioural` British spelling).
- `cognitive.{0,5}bias`, `heuristic`, `availability`, `hindsight`,
  `recency`, `confirmation.{0,10}bias`, `conservatism.{0,10}bias`,
  `self.{0,3}attribution`, `status.{0,3}quo`, `endowment`,
  `regret.{0,5}aversion`, `herding`, `salience`, `home.{0,3}bias`,
  `gamblers?.{0,10}fallacy`.

The 119-page chapter ledger at
`.claude/knowledge/_cfa_note_2_chapter_ledger.md` was cross-referenced
for any explicit behavioral chapter assignment; the ledger's
`intended_subcorpus` column maps every PDF page range in `1..119` to
a subcorpus in `01..17`.

### Audit findings

- **Pass 1 (exact-phrase scan): 0 hits.** No page in
  `notes/CFA_note_2.ocr.pdf` contains any of the 15 behavioral-finance
  signature phrases verbatim.
- **Pass 2 (fuzzy / OCR-tolerant scan): 1 genuine behavioral mention
  on PDF page 62**, appearing as "Behawioral biases" / "Behawovial
  biases" (OCR mis-recognition of handwritten "Behavioral biases").
  The page is part of the equity equity-risk-premium / cost-of-equity
  span; the mention is one of three risk categories in the
  ERP-estimation methodology (alongside `survivorship bias` and
  `sample/response biases`), NOT the topical subject of an
  anchorable behavioral-finance chapter. The remaining fuzzy hits on
  pages 30 / 61 / 101 (`availability` in equity / corporate-finance /
  alt-investments contexts), page 112 (`behavior of [hedge funds]` in
  alt-investments strategy framing), and page 113 (`Endowments` as
  institutional-investor category) are false positives — generic word
  usage unrelated to behavioral-finance concepts.
- **Chapter ledger cross-check: 0 chapters mapped to subcorpus 10.**
  The ledger explicitly assigns pages to subcorpora 01, 02, 03, 04,
  05, 06, 07, 09, 11, 12, 17; subcorpus 10 has no chapter row.

### Audit conclusion

**No anchorable subcorpus 10 notes chapter exists in
`notes/CFA_note_2.ocr.pdf`.** The single genuine behavioral-bias
mention on PDF page 62 is incidental (one of three bias categories
listed in equity ERP-estimation methodology) and falls inside the
chapter ledger's equity / ERP coverage rather than a standalone
behavioral chapter. Per the v12 plan AC-1 negative branch ("If none
are identified, document the 'admit-only-defensive' state explicitly"),
the `primary-cfa-notes` stance is **admit-only-defensive** for the
per-10 FM006 branch: the stance is admitted by the enum + per-10
branch in both validators (so the linter / manifest do not reject
it preemptively), but no current `be-*.md` card is expected to
declare this stance because the OCR corpus contains no anchorable
behavioral-finance chapter.

The `.claude/knowledge/_cfa_note_2_chapter_ledger.md` ledger's
per-page chapter rows remain unchanged because no NEW chapter row
maps to subcorpus 10. The ledger's preamble prose IS updated in this
round (Track-B (a')) so the documented matrix-row subcorpora list
agrees with the new matrix row at line 217 (adding 10 to the
admissible-set). The "Matrix row" provenance line in the ledger's
"OCR provenance" section is similarly updated.

## CFA L1 combined-PDF defensive admission

The `primary-cfa` stance is similarly **admit-only-defensive** for the
per-10 branch. The Track-B (a) row extension is forward-prescriptive:
it authorizes any future `be-*.md` card to anchor on CFA L1 if a
matrix-confirmed behavioral reading exists in Volumes 1-6. As of v12
M0, no canonical CFA L1 behavioral-finance reading has been mapped
to a specific Volume/Reading anchor in
`.claude/knowledge/_cfa_note_2_chapter_ledger.md` or the per-vertical
`_source_role_map.md` files. The v12 plan AC-6 stance distribution
budgets 0-2 `primary-cfa` cards conditional on AC-7's calibration
finding "CFA L1 backdrop anchorable"; the calibration may conclude
this stance remains unused, in which case the FM006 admission is
defensive only.

## Finalized admissible 10 stance set

The subcorpus 10 FM006 branch admits exactly the following four
values:

| Stance | Required `Primary raw source:` substring | Admission semantics |
|--------|-------------------------------------------|---------------------|
| `primary-shleifer` | `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf` | Active anchor (~7-10 cards budgeted) |
| `primary-gennaioli-shleifer` | `10_Behavioral_Finance/Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf` | Active anchor (~5-7 cards budgeted) |
| `primary-cfa` | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` | Admit-only-defensive (0-2 cards conditional on calibration) |
| `primary-cfa-notes` | `notes/CFA_note_2.ocr.pdf` | Admit-only-defensive (audit found 0 behavioral pages) |

The per-10 FM006 branch enforces these admissions plus the
**FM006-COUPLING** constraint: a card declaring
`Source Stance: primary-shleifer` MUST also declare a `Primary raw
source:` value that starts with the corresponding PDF path; symmetric
for `primary-gennaioli-shleifer`, `primary-cfa`, and `primary-cfa-notes`.
The `startswith` coupling is stricter than the existing per-08 / per-11
substring coupling (see `scripts/kb/lint_cards.py:696` for the existing
`primary-mcneil` containment reference). Coupling violations emit a
new `FM006-COUPLING` diagnostic naming the expected-vs-actual PDF
path.

## Hart+Mas-Colell supporting-only semantics

Hart+Mas-Colell support on subcorpus 10 is expressed only through the
`Supporting sources:` frontmatter field, never through `Primary raw
source:` and never by declaring `Source Stance: supporting-only`. A 10
card that cites Hart+Mas-Colell for the 2-3 adaptive-strategies /
regret-matching topics must still declare the primary-anchor stance
corresponding to its `Primary raw source:` value.

Per matrix row 222, Hart+Mas-Colell is `primary_or_supporting:
supporting` with `subcorpora: 02, 10`; the role permission is mirrored
on subcorpus 02 cards via the per-02 FM006 branch.

## Rejected stances on subcorpus 10

The per-10 FM006 branch rejects, with explicit error messages, every
stance value outside the four admitted above. Notably rejected:

- `supporting-only` — excluded for FRA-pattern parity. Hart+Mas-Colell
  may appear in `Supporting sources:` on the narrow adaptive-strategies
  / regret-matching cards, but the card's `Source Stance:` must remain
  one of the four admitted primary-anchor stances.
- `primary-mcneil` — admissible only on 11 cards (cross-vertical
  stance leak; v11 per-11 branch reservation).
- `primary-mwg` / `primary-romer` — admissible only on 02 cards
  (v10 per-02 branch reservation).
- `primary-cochrane` / `primary-pedersen` — admissible only on 09
  cards (v3 DEC-16 / DEC-17 reservations).
- `primary-damodaran` — admissible only on 05 cards.
- `primary-penman` — admissible only on 03 cards.
- `primary-brigo` / `primary-crepey` — admissible only on 06 cards.
- `primary-calamos` / `primary-despiegeleer` / `primary-anduquan` /
  `primary-hull` / `primary-lando` / `primary-glasserman` —
  admissible only on 08 cards (per-08 inventory-exact reservation).
- `primary-hart-mascolell` — explicitly NOT admitted on subcorpus
  10 (or on any subcorpus). The Hart+Mas-Colell matrix row 222 is
  `primary_or_supporting: supporting`; admitting `primary-hart-mascolell`
  as a primary stance anywhere would trigger CITE-009 because a
  `supporting`-row source cannot serve as a primary anchor. The
  Hart+Mas-Colell PDF appears in `Supporting sources:` only on the
  2-3 per-10 adaptive-strategies / regret-matching cards (and
  optionally on per-02 cards). The supporting-citation permission
  is granted by the source-matrix / CITE-012 / CITE-009 layer, NOT
  by any per-vertical FM006 branch — neither per-02 nor per-10 FM006
  needs an explicit Hart+Mas-Colell branch.
- Legacy `theoretical` / `practitioner` / `mixed` — removed from
  `ALLOWED_SOURCE_STANCE` entirely in v10; rejected globally.

## Future-research disposition

If the v12 closure round (or a later infrastructure round) identifies
a canonical CFA L1 behavioral-finance Volume/Reading anchor (e.g., a
Vol.6 Portfolio Management reading that explicitly covers behavioral
biases in risk-tolerance assessment) and pegs it in the per-10
`_source_role_map.md`, the `primary-cfa` stance transitions from
admit-only-defensive to active. The matrix row is already authorized
(Track B (a) added 10 to the CFA L1 row), so no further matrix-cell
edit is required at that point.

If a future OCR top-up over the original `notes/CFA_note_2.pdf` (or a
new note PDF in the `notes/` directory) surfaces behavioral-content
pages, a new behavioral-chapter row is added to
`.claude/knowledge/_cfa_note_2_chapter_ledger.md` and the
`primary-cfa-notes` stance transitions from admit-only-defensive to
active. The matrix row is already authorized (Track B (a') added 10
to the OCR notes row).

If a future plan authorizes Hart+Mas-Colell as a primary anchor on a
subcorpus 10 adaptive-strategies card (currently disallowed because
matrix row 222 is `primary_or_supporting: supporting`), the matrix
row must first be upgraded to `primary` per the source-matrix
policy, and then `primary-hart-mascolell` admitted to
`ALLOWED_SOURCE_STANCE` and the per-10 admissible set.

## Status

This document is the durable committed record of the finalized 10
stance vocabulary. The corresponding plan file
(`plans/cfa-quick-read-kb-plan-v12.md`) is treated as immutable during
active development sessions, so the vocabulary finalization lives
here as a standalone artifact rather than inside the plan body.
