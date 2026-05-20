# Future-03 Resolution Map

**Purpose**: Document the disposition of every explicit `future-03` reference left
in earlier subcorpora at the time the 03 vertical opened. For each reference,
record whether the FRA vertical now covers the deferred topic (in which case the
05 card text is updated to switch from `future-03` to a concrete `fra-*` citation)
or whether the deferred topic falls outside the FRA vertical's authorized scope
per the Ultimate Goal boundary discipline (in which case the reference is either
re-routed to the correct future-N or left unchanged with the boundary documented).

**Authority**: This map satisfies the AC-77 carry-forward audit "future-N boundary
correctness" per the v5 plan. The mapping is the FRA-vertical-side authoritative
record; the 05-side updates listed below are the corresponding card-text
adjustments.

**Scope**: 4 explicit `future-03` references in 05 Equity cards survey (the
Ultimate Goal lists these by name).

---

## Reference 1: `eq-fcfe-fcff-decomposition.md`

**Original text** (frontmatter `Out of scope`):
> detailed working-capital and capital-expenditure forecasting (deferred to
> future-03 Financial Reporting and Analysis)

**Deferred topic**: detailed working-capital and capital-expenditure forecasting.

**Disposition**: **RESOLVED by FRA card surface.**

The FRA vertical covers both halves of the deferred topic at L1 + Penman depth:

- **Working-capital mechanics**: `fra-cash-flow-statement-mechanics.md` derives
  the indirect-method CFO including working-capital change adjustments
  (line 137 collects depreciation, amortization, stock-based comp, working-capital
  changes); `fra-financial-analysis-techniques.md` covers the working-capital
  ratio family (current ratio, quick ratio, cash conversion cycle) within the
  broader ratio-analysis toolkit.
- **Capital-expenditure mechanics**: `fra-cash-flow-statement-mechanics.md`
  treats capex as the headline investing-cash-flow line (line 103); `fra-long-
  lived-asset-capitalization.md` derives the capitalization-vs-expensing decision
  per IFRS / US GAAP and links it to depreciation; `fra-cash-vs-accrual-accounting.md`
  treats capex as a multi-period cash transaction whose accrual treatment differs
  from cash treatment (line 98).

**05-side update**: edit the 05 card's `Out of scope` to switch the future-03
reference to a concrete fra-* cross-reference.

---

## Reference 2: `eq-share-count-and-per-share-effects.md`

**Original text** (frontmatter `Out of scope`):
> employee stock option compensation expense and grant-date accounting (deferred
> to future-03 Financial Reporting and Analysis)

**Deferred topic**: ESOP compensation expense + grant-date fair-value accounting.

**Disposition**: **RESOLVED by FRA card surface.**

The FRA vertical covers stock-based compensation at L1 depth across three
existing cards:

- `fra-income-statement-foundations.md` covers the recognition framework: SBC
  expense equals the grant-date fair value of the equity instrument, allocated
  over the employee's service (vesting) period; the expense reduces net income
  and increases additional paid-in capital with no cash flow at recognition;
  the non-cash add-back reverses the expense in the indirect-method CFO
  bridge; issuer cash inflow arises only when employees exercise stock options
  at the strike price (a financing-activity item); restricted-stock vesting is
  itself non-cash for the issuer at the L1 recognition frame.
- `fra-cash-vs-accrual-accounting.md` (Round-8 addition) covers the grant-date
  fair-value concept and the SBC accrual treatment: the expense is fixed at
  grant date and recognized over the vesting period; subsequent share-price
  movement does not change the recognized expense; the cash itself does not
  move at recognition, so the indirect-method CFO add-back returns the
  recognized expense to operating cash flow.
- `fra-cash-flow-statement-mechanics.md` (line 137) treats stock-based
  compensation as one of the non-cash add-backs in the CFO bridge from net
  income to operating cash flow.

L1-depth coverage is the recognition concept + non-cash add-back mechanics +
balance-sheet impact. Standards-application detail (Black-Scholes /
binomial-lattice option-pricing for grant-date fair-value calculation,
modification-event accounting, performance-condition vesting variations) is
out of L1 scope and is therefore not authored within the FRA vertical;
analysts who need that depth should consult IFRS 2 / ASC 718 directly.

**05-side update**: switch the 05 card's `Out of scope` for ESOP from
"deferred to future-03" to a concrete fra-* cross-reference naming the three
resolving cards.

---

## Reference 3: `eq-sum-of-parts-valuation.md` (TWO future-03 references)

### Reference 3a: segment-reporting accounting standards

**Original text** (frontmatter `Out of scope`, first future-03 deferral):
> detailed segment-reporting accounting standards (deferred to future-03 Financial
> Reporting and Analysis)

**Deferred topic**: standards-level segment-reporting depth (IFRS 8 / ASC 280
disclosure rules).

**Disposition**: **RESOLVED by FRA card surface.**

The FRA vertical covers segment-reporting standards at L1 depth across two
existing cards, with source attribution split between the CFA standards span
and Penman's analyst commentary:

- `fra-ifrs-vs-us-gaap-framework.md` covers the standards-level framing
  (operating-segment definition, IFRS 8 / ASC 280 management-approach
  principle, senior-management / chief-operating-decision-maker review,
  reportable-segment thresholds, required disclosures, consolidated-statement
  reconciliation), citing CFA L1 Curriculum (2022) Vol.3/pp.234-252 (R20
  Section 18 "Business and Geographic Segments"); the analyst's use of
  disaggregated footnote disclosures cites Penman (2013) Ch.10 pp.292-341.
- `fra-financial-statement-applications.md` covers the applications-level use
  of segment disclosures (industry-mix concentration, geographic exposure,
  product-line profitability, segment-level DuPont decomposition, and the
  disclosure-quality assessment overlay), with the same source split: CFA
  Vol.3/pp.234-252 for the standards anchor and Penman Ch.10 pp.292-341 for
  the analyst-side commentary.

L1-depth coverage is the standards-framework concept + analyst's applications
+ disclosure-quality overlay. Standards-application detail (the precise
arithmetic of reportable-segment threshold computation, aggregation-criteria
fine print, restatement requirements when segment definitions change) is out
of L1 scope and is therefore not authored within the FRA vertical; analysts
who need that depth should consult IFRS 8 / ASC 280 directly.

**05-side update**: switch the 05 card's `Out of scope` for segment reporting
from "deferred to future-03" to a concrete fra-* cross-reference naming the
two resolving cards.

### Reference 3b: minority-interest / non-controlling-interest consolidation

**Original text** (frontmatter `Out of scope`, second future-03 deferral):
> minority-interest / non-controlling-interest consolidation depth (deferred to
> future-03)

**Deferred topic**: minority-interest / NCI consolidation accounting depth.

**Disposition**: **OUT OF SCOPE PER ULTIMATE GOAL BOUNDARY — re-route from
future-03 to future-04.**

The FRA vertical's Ultimate Goal explicitly places "M&A consolidation depth ...
against future-04 (Corporate Finance)" via the cross-subcorpus boundary
discipline. `fra-balance-sheet-foundations.md` line 10 already records the
matching disposition: "equity-method accounting and consolidation of
subsidiaries (which extends into M&A territory and defers to future-04)".

The 05 card's reference therefore mis-routes the deferral: minority-interest /
NCI consolidation belongs to future-04, not future-03. This is a Round-7
boundary-correctness fix on the 05 side.

**05-side update**: edit the 05 card's `Out of scope` to re-route the
minority-interest / NCI deferral from future-03 to future-04 per the Ultimate
Goal boundary.

---

## Reference 4: `eq-industry-and-sector-factor-models.md`

**Original text** (frontmatter `Out of scope`):
> detailed bank-and-insurance regulatory accounting (deferred to future-03
> Financial Reporting and Analysis and future-13 Wealth and Institutional)

**Deferred topic**: bank-and-insurance regulatory accounting depth.

**Disposition**: **OUT OF SCOPE PER ULTIMATE GOAL BOUNDARY — re-route from
future-03 + future-13 to future-13 only.**

The FRA vertical's Ultimate Goal explicitly places "regulatory accounting depth
(bank/insurance) against future-13 (Wealth & Institutional)" via the cross-
subcorpus boundary discipline. The 05 reference's joint future-03 + future-13
attribution incorrectly includes future-03; the FRA vertical does not author
bank-and-insurance regulatory-accounting depth at any horizon.

**05-side update**: edit the 05 card's `Out of scope` to re-route the bank-and-
insurance regulatory-accounting deferral to future-13 only, removing the
future-03 attribution per the Ultimate Goal boundary.

---

## Summary

| 05 card | Future-03 deferred topic | Disposition | 05-side update |
|---------|--------------------------|-------------|----------------|
| `eq-fcfe-fcff-decomposition.md` | working-capital + capex forecasting | RESOLVED by FRA | switch to `fra-cash-flow-statement-mechanics.md` + `fra-long-lived-asset-capitalization.md` + `fra-financial-analysis-techniques.md` |
| `eq-share-count-and-per-share-effects.md` | ESOP comp expense + grant-date accounting | RESOLVED by FRA | switch to `fra-income-statement-foundations.md` + `fra-cash-vs-accrual-accounting.md` + `fra-cash-flow-statement-mechanics.md` |
| `eq-sum-of-parts-valuation.md` (Ref 3a) | segment-reporting standards | RESOLVED by FRA | switch to `fra-ifrs-vs-us-gaap-framework.md` + `fra-financial-statement-applications.md` |
| `eq-sum-of-parts-valuation.md` (Ref 3b) | minority-interest / NCI consolidation | OUT OF SCOPE | re-route from future-03 to future-04 per Ultimate Goal boundary |
| `eq-industry-and-sector-factor-models.md` | bank/insurance regulatory accounting | OUT OF SCOPE | re-route from future-03 + future-13 to future-13 only per Ultimate Goal boundary |

3 RESOLVED-by-FRA + 2 OUT-OF-SCOPE-PER-ULTIMATE-GOAL = 5 dispositions; every
deferral is either fully covered by a named fra-* card or routed cleanly to
the correct future-N domain destination per the Ultimate Goal boundary.

After Round-8 closure, `rg -n 'future-03' .claude/knowledge/05_equity/*.md`
returns 0 matches and the resolution-disposition column above contains no
mid-state outcomes.

---

## v16 Kieso CB-cap extension — RESOLVED in v16 Round 2 with HKICPA direct-standard anchors

The v16 03 FRA Extension Merge imported three Kieso-anchored cards
on issuer-side convertible-bond compound-instrument accounting
(Batch 5) into master in Round 0/1. Two further candidate cards
were initially deferred per DEC-11 because the Kieso Ch.16 anchor
did not substantiate their primary claims at the citation precision
required by the corpus citation discipline.

Codex Round-1 review verdict NOT COMPLETE flagged the deferral as
incomplete closure. The user supplied three HKICPA standard PDFs
(HKAS 32 Presentation, HKFRS 9 Financial Instruments, HKFRS 7
Disclosures) under `03_Financial_Reporting_Analysis/` in v16
Round 2; each PDF was audited GOOD, admitted to
`_corpus_planning/05_source_matrix.md` as primary, and three new
FM006 stances (`primary-hkas32`, `primary-hkfrs9`, `primary-hkfrs7`)
were temporarily added to the per-03 admit-set (4 → 7 values) with
paired fixtures + manifest mirrors. Codex Round-2 review then
identified `primary-hkfrs9` as an orphan stance because no accepted
card uses HKFRS 9 as `Primary raw source:` (HKFRS 9 is supporting-
only on the boundary card); Round-3 pruned `primary-hkfrs9` from
all 8 validator/test/docs surfaces, reverting the per-03 admit-set
to **6 values** `{primary-penman, primary-cfa, primary-cfa-notes,
primary-kieso, primary-hkas32, primary-hkfrs7}` (see
`_source_role_map.md` Source-stance vocabulary block). HKICPA
HKFRS 9 remains a quotable supporting source on the boundary card
without a primary stance per the AC-19 orphan rule.

Both formerly-deferred cards have now been **RE-AUTHORED** from the
direct HKICPA anchors and are on disk + in the manifest:

- `fra-ifrs9-vs-ias32-compound-evolution.md` — RE-AUTHORED. Primary
  anchor HKICPA HKAS 32 (2022) pp.17-19 (Compound financial
  instruments paragraphs 28-32 + the fixed-for-fixed classification
  gate); supporting HKICPA HKFRS 9 (2024) pp.20-23 (§4.3 Embedded
  derivatives bifurcation cascade). Stance: `primary-hkas32`.
- `fra-compound-instrument-disclosure-requirements.md` — RE-AUTHORED.
  Primary anchor HKICPA HKFRS 7 (2018) pp.14-15 (§17 Compound
  financial instruments with multiple embedded derivatives + §20
  income/expense/gains/losses) plus supporting pp.8-9 (§8
  categories) and pp.21-22 (§25-30 fair-value disclosures). Stance:
  `primary-hkfrs7`.

The Robinson + White + Schilit + Stickney supporting rows admitted
at M1 remain available for future cards; none of the v16-Round-2
HKICPA-anchored cards required them as additional supporting cites.
The matrix rows for Robinson,
White, Schilit, and Stickney admitted at M1 remain available as
supporting candidates for the future repair round.
