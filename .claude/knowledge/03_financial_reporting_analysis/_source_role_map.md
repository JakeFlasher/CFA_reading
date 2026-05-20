# Subcorpus 03 — Source-Role Map

This file maps every planned 03 card to its primary anchor source and an
explicit chapter or reading span, plus the per-card `CFA Relevance` and
`Source Stance` declarations required by AC-68. The map is authored
before any 03 card is drafted; each card's frontmatter MUST agree with
the row below at draft time. Every `Primary anchor` cell uses the exact
repo-relative path recorded in `_corpus_planning/05_source_matrix.md`
(no basenames). Where a card cannot yet be narrowed below a chapter or
reading, the full chapter / reading scope is used (per Codex Round-0
review guidance carried from v3 AC-35).

> **Provenance (current state, Round 0)**: this file is built against
> the actual Penman 5ed publisher Brief Contents (front-matter pages
> 17-26 of the on-disk PDF, extracted via `pdftotext -layout`) and
> against the actual CFA L1 combined-PDF reading-start page anchors
> for Readings 15-26 (extracted via `pdftotext -f <pdf-page> -l
> <pdf-page>` and reading the volume-internal page labels). The
> reading-table below records the verified spans; the Penman chapter
> index records the verified spans. Per BL-20260505 Round-1 anchor
> discipline, no chapter or reading span is fabricated; if a span is
> approximate (typically ±2 pages near a section break), the entry
> notes the approximation.

## Source-stance vocabulary (v5 DEC-2 hybrid policy + v16 Kieso + v16 Round-2 HKICPA extension)

The seven allowed values for `Source Stance:` on every 03 card are:

- `primary-penman` — card's `Primary raw source:` is
  `03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf`
  with a `pp.<N-M>` page span. Used by analytical / extension cards
  whose anchor narrative is Penman's textbook treatment of
  accrual-accounting valuation, ratio decomposition, earnings-quality
  diagnostics, and accounting-information informativeness for security
  selection.

- `primary-cfa` — card's `Primary raw source:` is the CFA L1 combined
  PDF
  (`CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf`) with a
  `Vol.<N>/pp.<P-Q>` page span (per AC-2.1). Used by
  CFA-curriculum-anchored standards / mechanics cards whose anchor
  narrative is the CFA L1 reading's authoritative treatment of
  IFRS / US GAAP standards, statement mechanics, and L1 LOS
  coverage. Distinct from 09's `primary-cfa` usage in that 09 reserves
  the stance for CFA-core cards complemented by Cochrane / Pedersen
  extensions, while 03 pairs `primary-cfa` (standards-heavy) with
  `primary-penman` (analytical / extension) under the hybrid policy.

- `primary-cfa-notes` — card's `Primary raw source:` is the OCR'd
  CFA personal-notes PDF (`notes/CFA_note_2.ocr.pdf`). Admissible
  on 03 cards because the source matrix authorizes that PDF for the
  03 subcorpus (its OCR'd content covers IFRS-vs-US-GAAP, pension
  accounting, currency translation, and financial reporting quality
  on PDF pp.68-75). Used by cards that distill the CFA notes' FRA
  chapter directly.

- `primary-kieso` — card's `Primary raw source:` is the Kieso 2020
  IFRS 4ed textbook
  (`03_Financial_Reporting_Analysis/Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf`)
  with a `pp.<N-M>` page span. The v16 extension anchor for the
  issuer-side convertible-bond compound-instrument accounting cards
  under IAS 32 (Kieso Ch.16 Dilutive Securities and EPS, Convertible
  Debt sub-section at PDF pp.1253-1258). Distinct from `primary-penman` because Kieso
  is a standards-treatment textbook (IFRS-canonical chapter
  organisation; specific liability/equity-split allocation worked
  examples) whereas Penman is an analytical-valuation textbook
  (informativeness / quality-of-earnings frame). Per v16 DEC-4 path A.
- `primary-hkas32` — card's `Primary raw source:` is the HKICPA HKAS 32
  Financial Instruments: Presentation standard
  (`03_Financial_Reporting_Analysis/HKICPA_HKAS_32_Financial_Instruments_Presentation_2022.pdf`)
  with a `pp.<N-M>` page span. The v16 Round-2 extension anchor for the
  IAS-32-vs-IFRS-9 classification boundary card; HKICPA HKAS 32 contains
  IFRS Foundation copyright material and is Hong Kong-aligned with IAS 32.
  Per Codex Round-1 directive after DEC-11 (Kieso does not anchor the
  fixed-for-fixed reclassification mechanics — the direct standard PDF
  is required).
- `primary-hkfrs9` — card's `Primary raw source:` is the HKICPA HKFRS 9
  Financial Instruments standard
  (`03_Financial_Reporting_Analysis/HKICPA_HKFRS_9_Financial_Instruments_2024.pdf`)
  with a `pp.<N-M>` page span. The v16 Round-2 extension anchor for the
  embedded-derivative classification mechanics (HKFRS 9 §4.3 Embedded
  derivatives); HKICPA HKFRS 9 contains IFRS Foundation copyright
  material and is Hong Kong-aligned with IFRS 9. Per Codex Round-1
  directive.
- `primary-hkfrs7` — card's `Primary raw source:` is the HKICPA HKFRS 7
  Financial Instruments: Disclosures standard
  (`03_Financial_Reporting_Analysis/HKICPA_HKFRS_7_Financial_Instruments_Disclosures_2018.pdf`)
  with a `pp.<N-M>` page span. The v16 Round-2 extension anchor for the
  IFRS 7 convertible-specific disclosure baseline card (HKFRS 7 §17
  Compound financial instruments with multiple embedded derivatives, plus
  the cross-cutting disclosure provisions); HKICPA HKFRS 7 contains IFRS
  Foundation copyright material and is Hong Kong-aligned with IFRS 7.
  Per Codex Round-1 directive after DEC-11.

The per-03-subcorpus FM006 branch in both validators rejects every
other admissible value: legacy `theoretical` / `practitioner` /
`mixed` (admissible only on 06/07/08 cards), v3 `primary-cochrane` /
`primary-pedersen` / `supporting-only` (admissible only on 09 cards),
v4 `primary-damodaran` (admissible only on 05 cards). The 03
source-role map narrows the global enum to the four-value hybrid set,
mirroring the v3 Round-12 per-09-subcorpus and v4 per-05-subcorpus
stance vocabulary discipline (see
`BL-20260505-stance-enum-vs-plan-vocabulary` Round-12 generalization
in `.humanize/bitlesson.md`).

CFA L1 Vol.2 + Vol.3 FRA readings appear in the role map's "supporting"
role for `primary-penman` cards — they are cited in `Supporting
sources:` to ground analytical claims in the CFA L1 LOS frame. For
`primary-cfa` cards, Penman appears in `Supporting sources:` to
provide deeper textbook context. Cards do not declare
`Source Stance: supporting-only` (that meta-tag is reserved for 09).

## Penman (2013, 5ed) chapter index

Verified against
`03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf`
(769 pages; audited GOOD at 2406.0 chars/page; SHA256
`70f51ee693949a6810f3f42960ae162505723040267bbf4ab1f7d7720d673522`;
copyright 2013, McGraw-Hill 5ed; ISBN 978-0-07-802531-0). Chapter
labels and page spans below are extracted from the publisher Brief
Contents (front-matter PDF pages 18-19) using `pdftotext -layout`,
then refined against per-chapter title-page samples. End-of-chapter
spans are bounded by the next chapter's start-page minus one
(end-of-chapter Solutions / Practice Problems / Appendix included).

**PART ONE — Financial Statements and Valuation**

- Ch.1  Introduction to Investing and Valuation (pp.2-31)
- Ch.2  Introduction to the Financial Statements (pp.32-71)
- Ch.3  How Financial Statements Are Used in Valuation (pp.74-109)
- Ch.4  Cash Accounting, Accrual Accounting, and Discounted Cash Flow Valuation (pp.110-139)
- Ch.5  Accrual Accounting and Valuation: Pricing Book Values (pp.140-177)
- Ch.6  Accrual Accounting and Valuation: Pricing Earnings (pp.178-209)
- Ch.7  Valuation and Active Investing (pp.210-231)

**PART TWO — The Analysis of Financial Statements**

- Ch.8  Viewing the Business Through the Financial Statements (pp.234-257)
- Ch.9  The Analysis of the Statement of Shareholders' Equity (pp.258-291)
- Ch.10 The Analysis of the Balance Sheet and Income Statement (pp.292-341)
- Ch.11 The Analysis of the Cash Flow Statement (pp.342-363)
- Ch.12 The Analysis of Profitability (pp.364-391)
- Ch.13 The Analysis of Growth and Sustainable Earnings (pp.392-433)

**PART THREE — Forecasting and Valuation Analysis**

- Ch.14 The Value of Operations and the Evaluation of Enterprise Price-to-Book Ratios and Price-Earnings Ratios (pp.436-479)
- Ch.15 Anchoring on the Financial Statements: Simple Forecasting and Simple Valuation (pp.480-503)
- Ch.16 Full-Information Forecasting, Valuation, and Business Strategy Analysis (pp.504-551)

**PART FOUR — Accounting Analysis and Valuation**

- Ch.17 Creating Accounting Value and Economic Value (pp.554-589)
- Ch.18 Analysis of the Quality of Financial Statements (pp.590-639)

**PART FIVE — The Analysis of Risk and Return**

- Ch.19 The Analysis of Equity Risk and Return for Active Investing (pp.642-679)
- Ch.20 The Analysis of Credit Risk and Return (pp.680-708)

Appendix: A Summary of Formulas (pp.709-724); Index (pp.725-).

Citation form: `Penman (2013) Ch.<N> pp.<P-Q>`.

## CFA L1 Vol.2 + Vol.3 FRA reading-table

Verified against `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf`
(combined; audited GOOD at 2178.9 cpp; SHA256
`ea788e3c4d0f2538c3424643f2478b1b78a8478c5217e28d2d2df73364254580`;
2022 cycle). Page spans are volume-internal (per AC-2.1
`Vol.<N>/pp.<P-Q>` convention), extracted by sampling each reading's
start-page in the combined PDF and reading the printed volume-page
labels. Reading-end pages are bounded by the next reading's start-page
minus one (Practice Problems / Solutions included). The Vol/Reading
boundary between Vol.2 and Vol.3 — verified by sampling combined-PDF
pages 1170-1191 — places R15 + R16 in Vol.2 and R17 onwards in Vol.3
(NOT R15-R19 Vol.2 + R20-R26 Vol.3 as the v5 plan text initially
described; the actual on-disk split is corrected here per AC-68's
"if the actual Vol/Reading boundary differs ... AC-68 corrects the
table" mandate).

| CFA L1 Reading | Vol | Topic | Page span (extracted) |
|---|---|---|---|
| R15 | 2 | Introduction to Financial Statement Analysis | Vol.2/pp.475-514 |
| R16 | 2 | Financial Reporting Standards (IFRS / US GAAP) | Vol.2/pp.515-540 |
| R17 | 3 | Understanding Income Statements | Vol.3/pp.5-62 |
| R18 | 3 | Understanding Balance Sheets | Vol.3/pp.63-118 |
| R19 | 3 | Understanding Cash Flow Statements | Vol.3/pp.119-174 |
| R20 | 3 | Financial Analysis Techniques | Vol.3/pp.175-252 |
| R21 | 3 | Inventories | Vol.3/pp.253-320 |
| R22 | 3 | Long-Lived Assets | Vol.3/pp.321-396 |
| R23 | 3 | Income Taxes | Vol.3/pp.397-434 |
| R24 | 3 | Non-Current (Long-Term) Liabilities | Vol.3/pp.435-488 |
| R25 | 3 | Financial Reporting Quality | Vol.3/pp.489-560 |
| R26 | 3 | Applications of Financial Statement Analysis | Vol.3/pp.561-598 |

Citation form: `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.<N>/pp.<P-Q>`.

## Kieso IFRS 4e (2020) chapter index

Verified against
`03_Financial_Reporting_Analysis/Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf`
(2581 pages; audited GOOD at 1676.6 chars/page; SHA256
`1d1fe248aeff5c44e1850c3477ab769b030bfdb10471a8a022bb98f64f348788`;
copyright 2020, Wiley 4e IFRS edition; ISBN 9781119607519). Chapter
boundaries for Ch.16, Ch.17, and Ch.18 below use PDF page indices
extracted via `pdftotext -f <p> -l <p>` against each chapter's
`CHAPTER N` and `PREVIEW OF CHAPTER N` body markers (1-indexed
against the on-disk PDF). Ch.14, Ch.15 spans are approximate because
they are cross-reference-only (not v16 primary anchors). Per-card
citations use the PDF-index convention (e.g. `Kieso (2020) Ch.16
pp.1250-1338`); future refinements may add printed-book page numbers
in parentheses if a card author has access to the printed edition
for verification.

The v16 Kieso scope is **Ch.16 only** (issuer-side convertible
accounting; the EPS sub-sections inside Ch.16 are not the v16
anchor — v16 cards anchor the Convertible Debt sub-section at PDF
pp.1253-1258). Ch.17 (Investments — holder-side debt and equity
investments under IFRS 9) is in the chapter index for completeness
but is OUT-OF-SCOPE for v16. Ch.14 (Non-Current Liabilities) is the
canonical effective-interest amortization reference and is
cross-referenced from the v16 cards for the bond-side liability
mechanics; it is not anchored as a primary span.

- Ch.14 Non-Current Liabilities (PDF pp.~1100-1199; approximate
  range; effective-interest amortization general reference; not a
  primary anchor span but cross-referenced for bond-side mechanics)
- Ch.15 Equity (PDF pp.~1200-1249; not in scope; approximate range)
- **Ch.16 Dilutive Securities and Earnings per Share (PDF pp.1250-1338)** —
  the primary anchor span; verified exactly via `CHAPTER 16` body
  marker at p.1250 and `CHAPTER 17 Investments` body marker at
  p.1339 (Ch.16's last page is therefore p.1338). Sub-section
  anchors for issuer-side convertible-debt accounting
  (compound-instrument liability/equity split under IAS 32;
  effective-interest amortization on the liability component;
  conversion/extinguishment derecognition; induced-conversion
  mechanics) live inside this chapter; per-card citations narrow
  to the applicable sub-section pp.<N-M> ranges (Convertible Debt
  sub-section at PDF pp.1253-1258 within the chapter; EPS
  sub-sections at PDF pp.1269-1338 are not anchored by v16).
- **Ch.17 Investments (PDF pp.1339-1519)** — verified exactly via
  `CHAPTER 17 Investments` body marker at p.1339 and `PREVIEW OF
  CHAPTER 18` body marker at p.1520. OUT-OF-SCOPE for v16; recorded
  here for chapter-index completeness only — holder-side IFRS 9
  classification of debt + equity investments.
- Ch.18 Revenue Recognition (PDF pp.1520+; not in scope; Ch.18
  start verified exactly via `PREVIEW OF CHAPTER 18` body marker)

Citation form: `Kieso (2020) Ch.<N> pp.<P-Q>` (PDF page indices;
optional printed-page parenthetical if verified).

## Per-card source-stance plan (v5 DEC-4 = 22-26 cards, planned 24)

Per the v5 DEC-4 resolution selecting the Codex-flagged broader card-count
band (22-26), the role map plants 24 card slots distributed across four
dependency-clean batches. Batch sizing follows the v4 Equity precedent
(6-7 / 6-7 / 5-6 / 5-6) scaled to the 24-target. Per the v5 DEC-3
resolution selecting the re-teach-valuation framing, Batch 4 cards
re-derive valuation mechanics within FRA's accounting context (rather
than the bridge-only framing originally proposed). Card names below are
provisional; AC-72 / AC-74 / AC-75 / AC-76 may rename a card if the
batch authoring reveals a more accurate label.

### Batch 1 — Foundations (6 cards, dependency-clean against `none`)

| # | Card | Stance | Anchor span | CFA Relevance |
|---|------|--------|-------------|---------------|
| 1 | `fra-financial-statement-objectives.md` | primary-cfa | CFA L1 Vol.2/pp.475-514 (R15) | core |
| 2 | `fra-articulation-of-financial-statements.md` | primary-penman | Penman (2013) Ch.2 pp.32-71 | core |
| 3 | `fra-cash-vs-accrual-accounting.md` | primary-penman | Penman (2013) Ch.4 pp.110-139 | core |
| 4 | `fra-double-entry-mechanics.md` | primary-cfa | CFA L1 Vol.2/pp.475-514 + Vol.3/pp.5-62 (R15 + R17) | core |
| 5 | `fra-balance-sheet-foundations.md` | primary-cfa | CFA L1 Vol.3/pp.63-118 (R18) | core |
| 6 | `fra-income-statement-foundations.md` | primary-cfa | CFA L1 Vol.3/pp.5-62 (R17) | core |

### Batch 2 — Standards / Mechanics (7 cards)

| # | Card | Stance | Anchor span | CFA Relevance |
|---|------|--------|-------------|---------------|
| 7 | `fra-ifrs-vs-us-gaap-framework.md` | primary-cfa | CFA L1 Vol.2/pp.515-540 (R16) | core |
| 8 | `fra-cash-flow-statement-mechanics.md` | primary-cfa | CFA L1 Vol.3/pp.119-174 (R19) | core |
| 9 | `fra-inventory-cost-methods.md` | primary-cfa | CFA L1 Vol.3/pp.253-320 (R21) | core |
| 10 | `fra-long-lived-asset-capitalization.md` | primary-cfa | CFA L1 Vol.3/pp.321-396 (R22) | core |
| 11 | `fra-depreciation-and-amortization.md` | primary-cfa | CFA L1 Vol.3/pp.321-396 (R22) | core |
| 12 | `fra-income-tax-accounting.md` | primary-cfa | CFA L1 Vol.3/pp.397-434 (R23) | core |
| 13 | `fra-non-current-liabilities.md` | primary-cfa | CFA L1 Vol.3/pp.435-488 (R24) | core |

### Batch 3 — Analysis / Quality (5 cards)

| # | Card | Stance | Anchor span | CFA Relevance |
|---|------|--------|-------------|---------------|
| 14 | `fra-financial-analysis-techniques.md` | primary-cfa | CFA L1 Vol.3/pp.175-252 (R20) | core |
| 15 | `fra-ratio-decomposition-dupont.md` | primary-penman | Penman (2013) Ch.12 pp.364-391 | core |
| 16 | `fra-earnings-quality-and-sustainability.md` | primary-penman | Penman (2013) Ch.13 pp.392-433 | core |
| 17 | `fra-reporting-quality-framework.md` | primary-cfa | CFA L1 Vol.3/pp.489-560 (R25) | core |
| 18 | `fra-financial-statement-applications.md` | primary-cfa | CFA L1 Vol.3/pp.561-598 (R26) | core |

### Batch 4 — Extension / Valuation Re-Teach per DEC-3 (6 cards)

Per DEC-3 = `Re-teach valuation`, Batch 4 cards re-derive valuation
mechanics within FRA's accrual-accounting frame. Cards may overlap
with 05 Equity's valuation cards (e.g. `eq-pe-and-relative-valuation.md`,
`eq-pb-and-multiples-taxonomy.md`, `eq-dcf-mechanics.md`,
`eq-fcfe-fcff-decomposition.md`) but anchor on Penman's accounting-first
treatment rather than 05's Damodaran-anchored treatment. Cards still
cite 05 cards as Repo touchpoints for cross-reference and explicitly
note the accounting-vs-valuation framing differential in the "See Also"
section.

| # | Card | Stance | Anchor span | CFA Relevance |
|---|------|--------|-------------|---------------|
| 19 | `fra-residual-earnings-valuation.md` | primary-penman | Penman (2013) Ch.5 pp.140-177 | extension |
| 20 | `fra-earnings-based-valuation.md` | primary-penman | Penman (2013) Ch.6 pp.178-209 | extension |
| 21 | `fra-accrual-anomaly-and-factor-scoring.md` | primary-penman | Penman (2013) Ch.18 pp.590-639 | extension |
| 22 | `fra-equity-risk-from-accounting.md` | primary-penman | Penman (2013) Ch.19 pp.642-679 | extension |
| 23 | `fra-credit-risk-from-accounting.md` | primary-penman | Penman (2013) Ch.20 pp.680-708 | extension |
| 24 | `fra-quality-of-financial-statements.md` | primary-penman | Penman (2013) Ch.18 pp.590-639 | extension |

Total: 24 planned cards (band 22-26 per DEC-4 lower / upper).

### Batch 5 — v16 Kieso CB-cap + Round-2 HKICPA standards extension (5 imported cards)

The v16 extension adds three Kieso-anchored cards on issuer-side
convertible-bond compound-instrument accounting under IAS 32, plus
two HKICPA-standards-anchored cards on the IAS-32-vs-IFRS-9
classification boundary and the IFRS 7 disclosure baseline. The first
three cards are sibling-provenanced from `/home/jakeshea/CFA_reading_03_addons`
v14 03 Kieso CB-Cap Add-On; the latter two were initially deferred
per DEC-11 (Kieso Ch.16 does not substantiate the fixed-for-fixed
mechanics or the IFRS 7 baseline) and were re-authored in v16
Round 2 from direct HKICPA standards anchors per Codex Round-1
directive (HKICPA HKAS 32, HKFRS 9, and HKFRS 7 admitted to disk
under `03_Financial_Reporting_Analysis/`; each PDF audited GOOD).

| # | Card | Stance | Anchor span | CFA Relevance |
|---|------|--------|-------------|---------------|
| 25 | `fra-issuer-side-compound-instrument-split.md` | primary-kieso | Kieso (2020) Ch.16 pp.1253-1255 (Convertible Debt + Accounting for Convertible Debt + Accounting at Time of Issuance; IAS 32 with-and-without method; Illustrations 16.1–16.4) | extension |
| 26 | `fra-effective-interest-amortization-bond-side.md` | primary-kieso | Kieso (2020) Ch.16 pp.1254-1256 (Roche issuance + Illustration 16.5 Convertible Bond Amortization Schedule; cross-ref Ch.14 for general effective-interest mechanics) | extension |
| 27 | `fra-conversion-extinguishment-accounting.md` | primary-kieso | Kieso (2020) Ch.16 pp.1255-1258 (Settlement of Convertible Bonds: conversion at maturity p.1255, conversion before maturity p.1256, repurchase before maturity p.1257, induced conversions p.1258; Illustrations 16.6–16.7) | extension |
| 28 | `fra-ifrs9-vs-ias32-compound-evolution.md` | primary-hkas32 | HKICPA HKAS 32 (2022) pp.17-19 (Compound financial instruments paragraphs 28-32; fixed-for-fixed classification gate) + pp.33-34 (AG30-AG35 application guidance); supporting HKICPA HKFRS 9 (2024) pp.20-23 (§4.3 Embedded derivatives bifurcation cascade) | extension |
| 29 | `fra-compound-instrument-disclosure-requirements.md` | primary-hkfrs7 | HKICPA HKFRS 7 (2018) pp.14-15 (§17 Compound financial instruments with multiple embedded derivatives + §20 Items of income/expense/gains/losses); supporting pp.8-9 (§8 Categories of financial assets and liabilities), pp.21-22 (§25 Fair-value disclosures) | extension |

Total after v16: 29 cards (24 v6-closed + 3 v16 Kieso imports +
2 v16 Round-2 HKICPA-standard-anchored cards).

The v16 Round-2 HKICPA additions satisfy Codex Round-1's "no
deferral" directive: the Round-0 DEC-11 source-quality concern that
Kieso Ch.16 does not anchor the fixed-for-fixed / IFRS 9 / IFRS 7
material is dissolved by anchoring the two boundary cards directly
on HKICPA's HK-aligned IAS 32 / IFRS 9 / IFRS 7 standards (HKICPA
HKFRS series contains IFRS Foundation copyright material per the
HKICPA copyright notice).

## Supporting sources (v16 admission, plain supporting; no v16 card cites)

Per v16 DEC-7 path A (Codex recommendation at Round 0), four
additional 03 sources were admitted to `_corpus_planning/05_source_matrix.md`
as plain `supporting` rows (`quotable: yes`, `primary_or_supporting:
supporting`). No v16 card cites them; AC-19 at v16 closure accepts the
4 supporting-orphan rows because AC-19's hard coverage rule applies
only to imported `primary` rows. Future v17+ cards may cite these as
Supporting sources freely without re-touching the matrix.

- `03_Financial_Reporting_Analysis/Robinson_Henry_Pirie_Broihahn_2020_International_FSA_4ed.pdf`
  — Robinson + Henry + Pirie + Broihahn 2020 4ed, the CFA Institute's
  official International FSA 4ed text. Available as Supporting source
  for any 03 card that benefits from the CFA-Institute-published FSA
  treatment of IFRS / US GAAP framework comparison, ratio
  decomposition, or earnings-quality diagnostics.
- `03_Financial_Reporting_Analysis/White_Sondhi_Fried_2003_Analysis_and_Use_of_Financial_Statements_3ed.pdf`
  — White + Sondhi + Fried 2003 3ed, the classic FSA generalist
  reference. Available as Supporting source for cards covering
  statement articulation, ratio analysis, and accrual-vs-cash
  reconciliation at the textbook depth Penman + Kieso + Robinson
  don't fully cover.
- `03_Financial_Reporting_Analysis/Schilit_Perler_2018_Financial_Shenanigans_4ed.pdf`
  — Schilit + Perler 2018 4ed *Financial Shenanigans*. Available as
  Supporting source for earnings-management / accounting-fraud
  detection cards (cross-link to Penman's earnings-quality treatment
  + the per-03 `fra-earnings-quality-and-sustainability` card).
- `03_Financial_Reporting_Analysis/Stickney_Brown_Wahlen_2013_FRA_and_Valuation_8ed.pdf`
  — Stickney + Brown + Wahlen 2013 8ed FRA-and-Valuation, a
  comprehensive FRA-and-valuation reference. Available as Supporting
  source for cards bridging accounting depth and valuation (similar
  scope to Penman but different pedagogical structure).

## Boundary discipline

Per the v5 plan AC-69 boundary-notes contract, the 03 vertical excludes:

- **future-04 (Corporate Finance)**: M&A consolidation depth,
  dividend-policy mechanics, capital-structure choice, optimal WACC.
  03 covers ONLY the accounting / measurement view. (DEC-5 = Include
  04 sourcing AC; pending user-supplied 04 anchor PDF.)
- **future-10 (Behavioral Finance)**: behavioral earnings-management
  forensics, anchoring biases on accounting numbers, cognitive
  illusions in P/E interpretation.
- **11_risk_management (closed v11) (Risk Management)**: regulatory capital ratio depth,
  bank-specific risk-weighted-asset accounting, insurance
  reserve mechanics.
- **future-12 (Alternative Investments)**: alternative-investment
  fund accounting (private equity, hedge fund, infrastructure).
- **future-13 (Wealth & Institutional)**: bank / insurance
  regulatory accounting depth, GIPS-aligned reporting for
  institutional mandates.
- **future-14 (Microstructure & Trading)**: audit / internal-controls
  automation, real-time accounting tooling, tax-arbitrage execution.
- **future-15 (Performance & Attribution)**: GIPS performance
  attribution from accounting data.
- **future-16 (ESG)**: ESG accounting / sustainability reporting
  standards (TCFD, SASB, GRI), climate-risk disclosures.

The 03 vertical complements (does not duplicate):

- **existing-05 (Equity)**: valuation pipeline (Damodaran-anchored).
  03 Batch 4 cards re-derive valuation mechanics within accounting
  context per DEC-3; cards cross-reference 05 cards via Repo
  touchpoints but do not re-anchor on Damodaran.
- **existing-09 (Portfolio Management & Asset Pricing)**:
  portfolio-context use-cases of accounting metrics. 03 stays at
  accounting-information depth; 09 cites accounting metrics as
  inputs to portfolio decisions.

## Re-running

To re-validate this map on demand:

    python3 scripts/kb/lint_cards.py --check-style-guide
    python3 scripts/kb/lint_cards.py --check-deps
    python3 scripts/kb/build_manifest.py --quiet --retraction-check

After any Penman PDF replacement (e.g. sourcing a clean publisher
edition), re-run audit, recompute SHA256, update both the matrix row
and the chapter index above. The CFA combined-PDF row is shared with
05/06/07/08/09; an update to that row affects all six verticals'
role maps.
