# Subcorpus 03 — Financial Reporting & Analysis Dependency Order

This file orders subcorpus-03 cards by prerequisite. The skeleton is
authored as a planning artifact in v5 Round 1 (AC-69); cards land in
batches under the v5 acceptance contract: AC-72 first batch + Codex
calibration (AC-73), AC-74 standards / mechanics batch, AC-75 analysis
/ quality batch, AC-76 Penman extension / valuation-re-teach batch.

The linter's `--check-deps` mode reads `- card: <name>.md` lines to
build the prerequisite DAG and `- prerequisite: <name>.md` lines to
record edges. Per Round 14 of `BL-20260504-marker-resolution-check`,
DEP-004 is ungated: every `- card:` declaration must correspond to a
file on disk. Per Round 20 of the same lesson, DEP-005 is symmetric:
every on-disk `fra-*.md` card must be declared in this graph.

The `(planned)` annotation on `- card:` lines is the v3-Round-3 /
v4-Round-3 mechanism that lets the AC-69 graph contract be satisfied
before any `fra-*.md` card exists on disk. The annotation exempts a
card from DEP-004 (declared-but-not-on-disk) specifically; DEP-001
(cycle), DEP-002 (prereq-resolves-to-graph-node), DEP-003 (first-batch
closure), and DEP-005 (on-disk-but-not-declared) all still apply
universally. Once a card lands on disk in a card-authoring round, the
round that adds the file removes the `(planned)` annotation in
lockstep, and DEP-004 immediately catches drift if the file is
missing or renamed.

The target card count is 24 (per the v5 DEC-4 = `22-26 cards`
resolution and the role-map's mid-band target), split as 18 CFA-core
cards across Batches 1-3 plus 6 Penman-extension / valuation-re-teach
cards in Batch 4. Lower-band fallback at 22 cards drops two CFA-core
cards (one from Batch 2 — likely `fra-depreciation-and-amortization`
folded into `fra-long-lived-asset-capitalization` — and one from
Batch 3) if first-batch Codex calibration recommends consolidation.
Upper-band stretch at 26 cards adds two more Penman-extension cards
in Batch 4 (e.g., a dedicated `fra-business-strategy-from-accounting`
plus a dedicated `fra-cash-flow-vs-accrual-reconciliation`) if the
authoring round shows comfortable depth headroom.

## Planned topic flow

The 24-card target unfolds in four planned batches per the v5 plan
M2 stage. Each batch builds on the prior; the topology mirrors the
proven 06 / 07 / 08 / 09 / 05 sequencing (foundations roots first,
then standards / mechanics, then analysis / quality, then
extension / valuation).

### First batch (Round 2-3 — accounting foundations: statement objectives, articulation, accrual mechanics)

6 dependency-clean cards anchored on Penman Ch.2 (Introduction to
the Financial Statements) + Ch.4 (Cash vs Accrual) + CFA Vol.2 R15
(Introduction to FRA) + CFA Vol.3 R17 (Income Statements) + R18
(Balance Sheets). Every prerequisite is either `none` or a card
within the first batch (DEP-003 first-batch closure).

- card: `fra-financial-statement-objectives.md`
  - prerequisite: none
- card: `fra-articulation-of-financial-statements.md`
  - prerequisite: `fra-financial-statement-objectives.md`
- card: `fra-cash-vs-accrual-accounting.md`
  - prerequisite: `fra-financial-statement-objectives.md`
- card: `fra-double-entry-mechanics.md`
  - prerequisite: `fra-articulation-of-financial-statements.md`
  - prerequisite: `fra-cash-vs-accrual-accounting.md`
- card: `fra-balance-sheet-foundations.md`
  - prerequisite: `fra-double-entry-mechanics.md`
- card: `fra-income-statement-foundations.md`
  - prerequisite: `fra-double-entry-mechanics.md`
  - prerequisite: `fra-cash-vs-accrual-accounting.md`

### Second batch (Round 4-5 — standards / mechanics: IFRS/GAAP, cash flow, inventory, depreciation, taxes, liabilities)

7 cards built on first-batch foundations. CFA L1 Vol.2 R16 (Financial
Reporting Standards) + Vol.3 R19 (Cash Flow Statements) + R21
(Inventories) + R22 (Long-Lived Assets) + R23 (Income Taxes) + R24
(Non-Current Liabilities) are the primary anchors; Penman Ch.10-11
(Balance Sheet / Cash Flow Analysis) supports. Authored at AC-74.

| # | Card (planned) | Prereqs |
|---|---|---|
| 7 | `fra-ifrs-vs-us-gaap-framework.md` | `fra-financial-statement-objectives.md` |
| 8 | `fra-cash-flow-statement-mechanics.md` | `fra-articulation-of-financial-statements.md`, `fra-cash-vs-accrual-accounting.md` |
| 9 | `fra-inventory-cost-methods.md` | `fra-balance-sheet-foundations.md`, `fra-income-statement-foundations.md` |
| 10 | `fra-long-lived-asset-capitalization.md` | `fra-balance-sheet-foundations.md`, `fra-cash-vs-accrual-accounting.md` |
| 11 | `fra-depreciation-and-amortization.md` | `fra-long-lived-asset-capitalization.md` |
| 12 | `fra-income-tax-accounting.md` | `fra-income-statement-foundations.md`, `fra-balance-sheet-foundations.md` |
| 13 | `fra-non-current-liabilities.md` | `fra-balance-sheet-foundations.md` |

- card: `fra-ifrs-vs-us-gaap-framework.md`
  - prerequisite: `fra-financial-statement-objectives.md`
- card: `fra-cash-flow-statement-mechanics.md`
  - prerequisite: `fra-articulation-of-financial-statements.md`
  - prerequisite: `fra-cash-vs-accrual-accounting.md`
- card: `fra-inventory-cost-methods.md`
  - prerequisite: `fra-balance-sheet-foundations.md`
  - prerequisite: `fra-income-statement-foundations.md`
- card: `fra-long-lived-asset-capitalization.md`
  - prerequisite: `fra-balance-sheet-foundations.md`
  - prerequisite: `fra-cash-vs-accrual-accounting.md`
- card: `fra-depreciation-and-amortization.md`
  - prerequisite: `fra-long-lived-asset-capitalization.md`
- card: `fra-income-tax-accounting.md`
  - prerequisite: `fra-income-statement-foundations.md`
  - prerequisite: `fra-balance-sheet-foundations.md`
- card: `fra-non-current-liabilities.md`
  - prerequisite: `fra-balance-sheet-foundations.md`

### Third batch (Round 6 — analysis and quality: ratio decomposition, earnings quality, reporting quality, applications)

5 cards built on Batch-1 + Batch-2 foundations. Penman Ch.12
(Profitability Analysis), Ch.13 (Growth and Sustainable Earnings),
Ch.18 (Quality of Financial Statements) supply analytical depth; CFA
L1 Vol.3 R20 (Financial Analysis Techniques), R25 (Reporting
Quality), R26 (Applications) supply L1-LOS structure. Authored at
AC-75.

| # | Card (planned) | Prereqs |
|---|---|---|
| 14 | `fra-financial-analysis-techniques.md` | `fra-cash-flow-statement-mechanics.md`, `fra-income-statement-foundations.md` |
| 15 | `fra-ratio-decomposition-dupont.md` | `fra-financial-analysis-techniques.md` |
| 16 | `fra-earnings-quality-and-sustainability.md` | `fra-income-statement-foundations.md`, `fra-cash-vs-accrual-accounting.md` |
| 17 | `fra-reporting-quality-framework.md` | `fra-earnings-quality-and-sustainability.md`, `fra-ifrs-vs-us-gaap-framework.md` |
| 18 | `fra-financial-statement-applications.md` | `fra-ratio-decomposition-dupont.md`, `fra-reporting-quality-framework.md` |

- card: `fra-financial-analysis-techniques.md`
  - prerequisite: `fra-cash-flow-statement-mechanics.md`
  - prerequisite: `fra-income-statement-foundations.md`
- card: `fra-ratio-decomposition-dupont.md`
  - prerequisite: `fra-financial-analysis-techniques.md`
- card: `fra-earnings-quality-and-sustainability.md`
  - prerequisite: `fra-income-statement-foundations.md`
  - prerequisite: `fra-cash-vs-accrual-accounting.md`
- card: `fra-reporting-quality-framework.md`
  - prerequisite: `fra-earnings-quality-and-sustainability.md`
  - prerequisite: `fra-ifrs-vs-us-gaap-framework.md`
- card: `fra-financial-statement-applications.md`
  - prerequisite: `fra-ratio-decomposition-dupont.md`
  - prerequisite: `fra-reporting-quality-framework.md`

### Fourth batch (Round 7 — Penman extension / valuation re-teach per DEC-3)

6 cards anchored on Penman Ch.5-6 (Accrual Accounting and Valuation)
+ Ch.18 (Quality / Accrual Anomaly) + Ch.19 (Equity Risk and Return)
+ Ch.20 (Credit Risk and Return). Per DEC-3 = `Re-teach valuation`,
these cards re-derive valuation mechanics within Penman's
accrual-accounting frame; they may overlap with 05 Equity's
`eq-pe-and-relative-valuation.md`, `eq-pb-and-multiples-taxonomy.md`,
`eq-dcf-mechanics.md`, `eq-fcfe-fcff-decomposition.md` content but
anchor on Penman's accounting-first treatment rather than Damodaran's
market-data-first treatment. Cards cite 05 cards as Repo touchpoints
for cross-reference. Authored at AC-76.

| # | Card (planned) | Prereqs |
|---|---|---|
| 19 | `fra-residual-earnings-valuation.md` | `fra-cash-vs-accrual-accounting.md`, `fra-income-statement-foundations.md` |
| 20 | `fra-earnings-based-valuation.md` | `fra-residual-earnings-valuation.md`, `fra-ratio-decomposition-dupont.md` |
| 21 | `fra-accrual-anomaly-and-factor-scoring.md` | `fra-earnings-quality-and-sustainability.md` |
| 22 | `fra-equity-risk-from-accounting.md` | `fra-residual-earnings-valuation.md`, `fra-earnings-quality-and-sustainability.md` |
| 23 | `fra-credit-risk-from-accounting.md` | `fra-non-current-liabilities.md`, `fra-earnings-quality-and-sustainability.md` |
| 24 | `fra-quality-of-financial-statements.md` | `fra-reporting-quality-framework.md`, `fra-earnings-quality-and-sustainability.md` |

- card: `fra-residual-earnings-valuation.md`
  - prerequisite: `fra-cash-vs-accrual-accounting.md`
  - prerequisite: `fra-income-statement-foundations.md`
- card: `fra-earnings-based-valuation.md`
  - prerequisite: `fra-residual-earnings-valuation.md`
  - prerequisite: `fra-ratio-decomposition-dupont.md`
- card: `fra-accrual-anomaly-and-factor-scoring.md`
  - prerequisite: `fra-earnings-quality-and-sustainability.md`
- card: `fra-equity-risk-from-accounting.md`
  - prerequisite: `fra-residual-earnings-valuation.md`
  - prerequisite: `fra-earnings-quality-and-sustainability.md`
- card: `fra-credit-risk-from-accounting.md`
  - prerequisite: `fra-non-current-liabilities.md`
  - prerequisite: `fra-earnings-quality-and-sustainability.md`
- card: `fra-quality-of-financial-statements.md`
  - prerequisite: `fra-reporting-quality-framework.md`
  - prerequisite: `fra-earnings-quality-and-sustainability.md`

### Fifth batch (v16 Kieso CB-cap + Round-2 HKICPA standards extension)

Batch 5 imports three Kieso-anchored cards on issuer-side
convertible-bond compound-instrument accounting under IAS 32 plus
two HKICPA-standards-anchored cards on the IAS-32-vs-IFRS-9
classification boundary and the IFRS 7 disclosure baseline (five
cards total). The three Kieso cards declare Stance `primary-kieso`
and anchor on Kieso IFRS 4e Ch.16 (Convertible Debt sub-section
pp.1253-1258); the two HKICPA cards declare Stance `primary-hkas32`
and `primary-hkfrs7` respectively, anchoring on HKICPA HKAS 32 and
HKICPA HKFRS 7 (with HKICPA HKFRS 9 as supporting cross-reference
on the boundary card). Common prerequisites for the three Kieso
cards: `fra-ifrs-vs-us-gaap-framework` (Batch 2; IFRS framework
grounding) and `fra-non-current-liabilities` (Batch 2; bond-issuance
plus effective-interest amortization general reference). The two
HKICPA cards build on the three Kieso cards as upstream prerequisites.

- card: `fra-issuer-side-compound-instrument-split.md`
  - prerequisite: `fra-ifrs-vs-us-gaap-framework.md`
  - prerequisite: `fra-non-current-liabilities.md`
- card: `fra-effective-interest-amortization-bond-side.md`
  - prerequisite: `fra-issuer-side-compound-instrument-split.md`
  - prerequisite: `fra-non-current-liabilities.md`
- card: `fra-conversion-extinguishment-accounting.md`
  - prerequisite: `fra-issuer-side-compound-instrument-split.md`
  - prerequisite: `fra-effective-interest-amortization-bond-side.md`
- card: `fra-ifrs9-vs-ias32-compound-evolution.md`
  - prerequisite: `fra-issuer-side-compound-instrument-split.md`
  - prerequisite: `fra-conversion-extinguishment-accounting.md`
- card: `fra-compound-instrument-disclosure-requirements.md`
  - prerequisite: `fra-issuer-side-compound-instrument-split.md`
  - prerequisite: `fra-effective-interest-amortization-bond-side.md`
  - prerequisite: `fra-conversion-extinguishment-accounting.md`
  - prerequisite: `fra-ifrs9-vs-ias32-compound-evolution.md`

## Topology rationale

- Foundations precede measurement: `fra-financial-statement-objectives`
  and `fra-articulation-of-financial-statements` ground every later
  card; `fra-cash-vs-accrual-accounting` is the conceptual prerequisite
  for every accrual-related card downstream.
- Standards mechanics (Batch 2) build on the double-entry foundation
  before introducing IFRS/GAAP-specific measurement rules.
- Analysis / quality (Batch 3) requires Batch-1 + Batch-2 because
  ratio decomposition (`fra-ratio-decomposition-dupont`) reads off the
  income-statement and balance-sheet structures from Batch 1, while
  reporting-quality assessment (`fra-reporting-quality-framework`)
  builds on earnings-quality diagnostics + IFRS/GAAP framing.
- Extension / valuation re-teach (Batch 4) requires accrual-accounting
  foundations (Ch.4-6 Penman) AND analysis-layer outputs (Ch.12-13);
  per DEC-3, Batch 4 may re-derive valuation mechanics within the
  accounting frame (the existing-05 boundary check is RELAXED for
  Batch 4).
- The four-batch topology mirrors 06 (4 batches across 22 cards),
  07 (4 batches across 20 cards), 08 (4 batches across 24 cards),
  09 (4 batches across 24 cards), and 05 (4 batches across 24 cards).
  03's 24-card target with 6 + 7 + 5 + 6 distribution lands within
  the established band (22-26 per DEC-4).
- DEC-7 split-pressure threshold (carried forward from v3/v4) is 28
  cards; the planned 24 cards remain comfortably below the threshold.
  No subcorpus split is required.

## Cross-subcorpus boundary touchpoints

These are reference-only deferrals; no 03 card duplicates content
that lives in another subcorpus EXCEPT for Batch 4 which per DEC-3
may re-derive valuation mechanics already covered in 05 Equity. The
mapping is enforced by the specialty SKILL (AC-78) and by per-card
`Repo touchpoints:` / `Out of scope:` declarations.

- **Equity valuation pipeline → existing-05 (Equity).** Batch 4 cards
  (`fra-residual-earnings-valuation`, `fra-earnings-based-valuation`,
  `fra-accrual-anomaly-and-factor-scoring`,
  `fra-quality-of-financial-statements`) RE-DERIVE valuation
  mechanics within Penman's accrual-accounting frame per DEC-3;
  cards cite `eq-pe-and-relative-valuation.md`,
  `eq-pb-and-multiples-taxonomy.md`, `eq-dcf-mechanics.md`,
  `eq-fcfe-fcff-decomposition.md`,
  `eq-value-and-momentum-factor-scoring.md`,
  `eq-multiples-dispersion.md` as Repo touchpoints for
  cross-reference. The accounting-first vs market-data-first framing
  differential is documented in each Batch-4 card's `## See Also`
  section. Batches 1-3 do NOT re-derive 05 valuation content; they
  cover accounting foundations only.
- **Portfolio-context use of accounting metrics → existing-09
  (Portfolio Management & Asset Pricing).** When a 03 card discusses
  ratio analysis or earnings quality at portfolio-level aggregation
  (tracking error of accounting-quality-screened portfolios, factor
  exposures), link to `pm-tracking-error-and-active-risk.md`,
  `pm-factor-models-intuition.md`, `pm-multifactor-asset-pricing-intuition.md`
  rather than re-deriving. 03 covers security-level accounting-information
  depth; 09 covers portfolio aggregation.
- **M&A consolidation depth, dividend-policy mechanics, capital-structure
  choice → future-04 (Corporate Finance).** Per the v5 DEC-5 = Include
  resolution, AC-84 will (when the user supplies an approved 04 anchor
  PDF) make 04 an existing subcorpus; until then, 04 boundary work
  uses `future-04` labels. 03 covers ONLY the accounting / measurement
  view of these topics (e.g., consolidation accounting standards,
  dividend recognition timing); the policy view (optimal capital
  structure, M&A deal structuring, dividend signaling theory) defers
  to future-04.
- **Behavioral earnings-management forensics, anchoring biases on
  accounting numbers → future-10 (Behavioral Finance).** The
  Beneish-style detection statistics + earnings-management forensics
  depth defer to future-10; 03's `fra-earnings-quality-and-sustainability`
  card stays at L1 reporting-quality framework depth without behavioral
  causation depth.
- **Regulatory capital ratio depth, bank-specific RWA accounting →
  11_risk_management (closed v11) (Risk Management).** 03's `fra-credit-risk-from-accounting`
  card (Penman Ch.20) covers the accounting-information view of credit
  analysis (financial-statement leverage / interest coverage / cash-flow
  generation) without regulatory-capital framework depth.
- **Alternative-investment fund accounting → future-12 (Alternative
  Investments).** Private equity / hedge fund / infrastructure
  accounting is out-of-scope; 03 covers public-company financial
  reporting only.
- **Bank / insurance regulatory accounting depth, GIPS-aligned reporting
  for institutional mandates → future-13 (Wealth & Institutional).**
  03's `fra-credit-risk-from-accounting` covers credit analysis for
  any company; bank-specific capital adequacy / insurance reserve
  accounting defers to future-13.
- **Audit / internal-controls automation, real-time accounting tooling,
  tax-arbitrage execution → future-14 (Microstructure & Trading).**
  03 covers reporting-quality assessment (whether the financial
  statements faithfully represent economic reality) without
  audit-procedure or controls-automation depth.
- **GIPS performance attribution from accounting data → future-15
  (Performance & Attribution).** 03 covers security-level
  accounting-information depth; portfolio-level GIPS attribution
  defers to future-15.
- **ESG accounting / sustainability reporting standards (TCFD, SASB,
  GRI), climate-risk disclosures → future-16 (ESG).** 03 stays at
  the IFRS / US GAAP financial-reporting frame without
  ESG-disclosure-framework depth.

## Acceptance reference

This artifact satisfies AC-69 positive tests:

- 24 `- card: <name>.md (planned)` entries enumerated across Batch 1
  (6) + Batch 2 (7) + Batch 3 (5) + Batch 4 (6) = 24 (mid-band per
  DEC-4 = `22-26 cards`).
- Every prerequisite resolves to `none` or another card in this file
  (DEP-002 closure).
- First-batch (6 cards) prerequisites resolve to `none` or another
  first-batch member (DEP-003 closure).
- Boundary-notes section explicitly defers to existing-05 (with the
  DEC-3 = Re-teach overlap permission for Batch 4), existing-09,
  future-04 (M&A / dividend / capital-structure POLICY view), future-10
  (behavioral forensics), 11_risk_management (closed v11) (regulatory capital depth),
  future-12 (alternative-investment accounting), future-13 (bank /
  insurance regulatory accounting), future-14 (audit / controls /
  tax-arbitrage execution), future-15 (GIPS attribution), future-16
  (ESG accounting / sustainability reporting). Note: per DEC-5 =
  Include, future-04 will become existing-04 when AC-84 closes (user
  supplies an approved 04 anchor PDF); until then, the future-04
  label stands.
- `python3 scripts/kb/lint_cards.py --check-deps` exits 0; the
  `(planned)` marker exempts each declared 03 card from DEP-004 only;
  DEP-001/002/003/005 still apply universally.

The corresponding negative tests:

- A planted cycle inside the planned graph fires DEP-001 with exit 1.
- A graph entry with a `prerequisite:` pointing at a card that is not
  declared in this file (and is not `none`) fires DEP-002 with exit 1.
- A first-batch card whose prerequisite is not in the first batch
  fires DEP-003 with exit 1.
- A `- card:` line WITHOUT the `(planned)` marker whose file does not
  exist on disk still fires DEP-004 with exit 1 — the marker is the
  only mechanism that exempts DEP-004.
- A new on-disk `fra-*.md` card not declared in this graph fires
  DEP-005 with exit 1.
