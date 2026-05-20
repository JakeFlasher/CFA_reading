# Financial Reporting & Analysis Card Style Guide

Extends: ../_style_guide_common.md

This guide is the per-topic authoring standard for
`.claude/knowledge/03_financial_reporting_analysis/*.md`. Cross-cutting
rules (rigor density, ASCII diagram complexity, citation density,
prohibited patterns) live in the shared guide referenced above. This
file carries 03-specific additions:

- the SYMBOLIC-FORMULAS-ONLY policy (algebra allowed; arithmetic
  forbidden) per Critical Rule 1 in `CLAUDE.md`;
- the PROHIBITED-PATTERNS list specific to financial reporting and
  analysis (cash-flow-statement plug-ins, inventory FIFO/LIFO
  plug-ins, ratio computations, tax-rate plug-ins, deferred-tax
  worked examples, depreciation worked examples);
- the SOURCE-ROLE-POLICY governing which 03 cards may use which
  primary anchor (per DEC-2 = Hybrid: `primary-penman` for
  analytical / extension cards; `primary-cfa` for
  CFA-curriculum-anchored standards / mechanics cards);
- the BOUNDARY-DISCIPLINE specifying which content belongs in 03 vs
  in adjacent existing-or-future subcorpora (existing-05 with DEC-3
  overlap permission for Batch 4 / existing-09 / future-04 / future-10
  / 11_risk_management (closed v11) / future-12 / future-13 / future-14 / future-15 /
  future-16);
- the STANDARDS-VS-ANALYSIS rule (per DEC-3 = `Re-teach valuation`
  resolved Round 0; Batch 4 cards re-derive valuation mechanics within
  Penman's accrual-accounting frame);
- the LAYER-9-AUDIT rule (per BL-20260505-restore-not-substitute-on-
  plan-drift Layers 9 + Round-26/27/30/31 generalizations; per-paragraph
  terminal-source-marker / active-claim alignment is enforced at
  composition time, not as a Codex-flagged remediation);
- the DIAGRAM-INTERPRETATION rules (T-account columns labeled
  symbolically; ratio decomposition tree shows multiplicative
  structure not numeric values; cost-flow comparison shows partition
  structure not specific dollar magnitudes);
- positive / negative exemplars (empty as of Round 1; populated when
  Batch-1 cards land and AC-73 first-batch Codex calibration
  completes).

## Topic-specific additions

### SYMBOLIC-FORMULAS-ONLY policy

Symbolic algebra is allowed and encouraged. The cash-flow / accrual
identity `CFO = NI + D&A − ΔNWC` may appear in any card. The
DuPont 3-step decomposition `ROE = (NI/Sales) × (Sales/Assets) ×
(Assets/Equity)` may appear; the 5-step extension splitting
`NI/Sales = (NI/EBT) × (EBT/EBIT) × (EBIT/Sales)` may appear. The
deferred-tax temporary-difference identity
`DTA - DTL = τ × (Tax-Book Difference)` may appear. The inventory-
identity `COGS_avail = COGS_period + Inv_end` may appear. Penman's
residual-earnings valuation
`V_t = B_t + Σ_τ (RE_τ / (1 + r)^τ)` (where
`RE = Earnings - r × Equity`) may appear. The constant-growth
residual-earnings continuation `V_t = B_t + RE_{t+1} / (r - g)` may
appear. The clean-surplus relation `B_t = B_{t-1} + Earnings_t -
Dividends_t` may appear.

Plug-and-chug arithmetic is forbidden per the shared guide's
PROHIBITED-PATTERNS section and Critical Rule 1 in `CLAUDE.md`. The
03 style guide specifies the prohibited patterns concretely below.

Rule ID: RULE-03-SYMBOLIC-FORMULAS

### PROHIBITED-PATTERNS list

03 cards MUST NOT contain any of the following patterns. Each pattern
is rejected by NUM-001 / NUM-002 (when arithmetic is detected) or by
manual review at AC-73 / AC-77 / AC-82 closure.

- **Cash-flow-statement plug-ins.** "Net Income $50M + D&A $10M −
  ΔNWC $5M = CFO $55M." Symbolic identity yes; numeric instantiation
  no. The `accrual-to-cash-bridge` primitive captures the bridge
  structure conceptually, not numerically.
- **Inventory FIFO / LIFO plug-ins.** "Beginning inventory 100 units
  at $5; purchase 200 units at $6; sell 150 units; under FIFO COGS =
  100·$5 + 50·$6 = $800; ending inventory = 150·$6 = $900; under
  LIFO COGS = 150·$6 = $900; ending inventory = 100·$5 + 50·$6 =
  $800." The cost-flow conservation identity and the rising-price
  ranking are in scope; specific dollar partitions are not.
- **Ratio computation.** "ROE = Net Income $5M / Equity $50M = 10%."
  Symbolic ratio definition yes; numeric instantiation no. The
  `ratio-decomposition-tree` primitive captures the multiplicative
  structure conceptually.
- **Tax-rate plug-ins.** "$100K pre-tax income × (1 - 25%) = $75K
  after-tax income." Symbolic tax-burden ratio yes; numeric
  evaluation no.
- **Deferred-tax worked examples.** "Tax basis = $100; book basis =
  $120; deferred tax liability = (120 − 100) × 25% = $5." Symbolic
  temporary-difference identity yes; numeric DTL evaluation no.
- **Depreciation worked examples.** "Asset cost $100; salvage $10;
  useful life 5 years; straight-line annual depreciation = (100 −
  10) / 5 = $18 / year; book value year 3 = 100 − 3·18 = $46."
  Symbolic depreciation identity (cost minus accumulated D over
  useful life) yes; numeric evaluation no.
- **Lease-classification arithmetic.** "PV of lease payments at 8%
  discount rate over 10 years = $1,234M; lease asset / liability
  recognized at $1,234M; depreciation $123/year; interest expense Y1
  = $99M." Symbolic lease identity yes; numeric PV / amortization
  schedule no.
- **Residual-earnings numeric instantiation** (Batch 4-specific).
  "Book value $20; forecast Earnings_1 = $3, $3.5, $4; required return
  10%; compute residual earnings sequence; PV = ..." The
  residual-earnings framework (clean-surplus identity, RE definition,
  continuation-value formulation) is in scope at intuition + symbolic
  depth; specific year-by-year numeric traces are not. The Penman
  Ch.5-6 framework appears symbolically; Penman's worked Kimberly-Clark
  examples are NOT reproduced verbatim — instead cards summarize what
  the example IS without reproducing its arithmetic.
- **Multiples plug-ins** (Batch 4-specific). "Stock trades at trailing
  P/E = 18; sector median = 14; relative-value premium = (18 − 14)
  / 14 = 29%." Per DEC-3 = Re-teach, Batch 4 cards may re-derive the
  P/E framework but at symbolic intuition depth — not numeric instantiation.
- **Compound-instrument split numerical instantiation** (Batch 5-specific).
  "Convertible bond issued at $1,000; market yield on comparable
  non-convertible bond = 9%; PV of liability component = $887;
  equity component = $113." The IAS 32 split identity
  `Proceeds = L_0 + E_0` where `L_0 = PV(coupons + face; r_market)`
  and `E_0 = Proceeds - L_0` may appear symbolically in any Batch 5
  card; specific dollar allocations / market-rate plug-ins are
  prohibited. The `cb-split-t-account` diagram primitive captures
  the bifurcation structure conceptually, not numerically.
- **Effective-interest amortization numeric ladder** (Batch 5-specific).
  "Carrying amount Y1 = $887; interest expense Y1 = $887 × 9% = $80;
  coupon Y1 = $1,000 × 4% = $40; amortization Y1 = $80 − $40 = $40;
  carrying Y2 = $887 + $40 = $927; ..." The effective-interest
  recursion `Carrying_t = Carrying_{t-1} + r_market × Carrying_{t-1}
  − Coupon_t` may appear symbolically in any Batch 5 card;
  period-by-period dollar amortization tables are prohibited.
- **IFRS 9 fair-value-tracking arithmetic** (Batch 5-specific).
  "Embedded derivative call option fair value at issuance = $50;
  at year-end = $75; FVTPL gain = $25." Symbolic discussion of
  embedded-derivative fair-value classification (FVTPL vs.
  fixed-for-fixed equity treatment) is allowed at the Kieso-anchored
  intuition depth; specific fair-value tracking arithmetic is
  prohibited. The deeper IFRS 9 reclassification mechanics are
  deferred to a future repair round with a direct IFRS 9 anchor.

Rule ID: RULE-03-PROHIBITED-PATTERNS

### SOURCE-ROLE-POLICY

Per AC-67 / AC-68 and DEC-2 = `Hybrid: primary-penman + primary-cfa`,
extended in v5 to admit `primary-cfa-notes` (notes/CFA_note_2.ocr.pdf
hybrid policy) and extended in v16 to admit `primary-kieso` for the
Kieso CB-cap Batch 5 cards:

- **`primary-penman` admissible on analytical / extension cards.**
  Cards in Batch 3 (Analysis / Quality) and Batch 4 (Extension /
  Valuation Re-Teach) declare `Source Stance: primary-penman` and
  cite `03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf`
  (sha256 `70f51ee693949a6810f3f42960ae162505723040267bbf4ab1f7d7720d673522`,
  GOOD@2406.0 cpp, 769pp) as the `Primary raw source:` with a
  chapter-span citation (`Penman (2013) Ch.<N> pp.<P-Q>`). Selected
  Batch-1 / Batch-2 cards whose anchor narrative is Penman's
  textbook treatment (e.g., `fra-articulation-of-financial-statements`
  on Penman Ch.2; `fra-cash-vs-accrual-accounting` on Penman Ch.4)
  also use `primary-penman`. CFA Vol.2 / Vol.3 readings appear in
  `Supporting sources:` with the AC-2.1 `Vol.<N>/pp.<P-Q>` qualifier.

- **`primary-cfa` admissible on CFA-curriculum-anchored standards /
  mechanics cards.** Cards in Batch 1 foundations (CFA-anchored
  subset) and Batch 2 standards / mechanics declare `Source Stance:
  primary-cfa` and cite `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf`
  (sha256 `ea788e3c4d0f2538c3424643f2478b1b78a8478c5217e28d2d2df73364254580`,
  GOOD@2178.9 cpp) as the `Primary raw source:` with the AC-2.1
  `Vol.<N>/pp.<P-Q>` qualifier. Penman appears in `Supporting
  sources:` to provide deeper textbook context. The per-card
  source-stance assignment is in `_source_role_map.md`.

- **`primary-cfa-notes` admissible on CFA-notes-anchored cards (v5
  DEC-2 hybrid policy).** Cards in Batch 1/2 whose anchor narrative is
  the `notes/CFA_note_2.ocr.pdf` hybrid notes set declare
  `Source Stance: primary-cfa-notes` and cite `notes/CFA_note_2.ocr.pdf`
  as the `Primary raw source:` with a `pp.<N-M>` page-span citation.

- **`primary-kieso` admissible on v16 issuer-side CB-cap cards.**
  Cards in Batch 5 declare `Source Stance: primary-kieso` and cite
  `03_Financial_Reporting_Analysis/Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf`
  as the `Primary raw source:` with a page-span citation to Kieso
  Ch.16's convertible-debt sub-section (PDF pp.1253-1258). CFA L1
  and Penman may appear in `Supporting sources:` for context, but
  the Kieso Ch.16 page span is the controlling primary anchor. Two
  candidate cards (`fra-ifrs9-vs-ias32-compound-evolution`,
  `fra-compound-instrument-disclosure-requirements`) were re-authored
  in v16 Round 2 from direct HKICPA HKAS 32 + HKFRS 9 + HKFRS 7
  standards supplied by the user (DEC-11 deferral RESOLVED); they
  declare stances `primary-hkas32` and `primary-hkfrs7` respectively
  (HKFRS 9 is supporting-only on the boundary card).

- **`primary-hkas32` admissible on the v16-Round-2 IAS-32-vs-IFRS-9
  boundary card.** `fra-ifrs9-vs-ias32-compound-evolution.md`
  declares `Source Stance: primary-hkas32` and cites
  `03_Financial_Reporting_Analysis/HKICPA_HKAS_32_Financial_Instruments_Presentation_2022.pdf`
  as the `Primary raw source:` with a page-span citation to HKAS 32
  paragraphs 28-32 (Compound financial instruments). HKICPA HKFRS 9
  appears in `Supporting sources:` for §4.3 embedded-derivative
  bifurcation context.

- **`primary-hkfrs7` admissible on the v16-Round-2 disclosure
  baseline card.** `fra-compound-instrument-disclosure-requirements.md`
  declares `Source Stance: primary-hkfrs7` and cites
  `03_Financial_Reporting_Analysis/HKICPA_HKFRS_7_Financial_Instruments_Disclosures_2018.pdf`
  as the `Primary raw source:` with page-span citations to HKFRS 7
  §§8/17/20/25 (the five-cell convertible-bond disclosure stack).
  HKICPA HKAS 32 appears in `Supporting sources:` for the equity-
  component separate-presentation anchor (HKAS 32 §§28-31).

- **Per-03-subcorpus FM006 branch enforces the FRA set.** A 03
  card with `Source Stance` not in `{primary-penman, primary-cfa,
  primary-cfa-notes, primary-kieso, primary-hkas32, primary-hkfrs7}`
  is rejected by both `lint_cards.py` and `build_manifest.py`, even
  if the stance value is itself enum-valid for some other
  subcorpus. The Round-2-added `primary-hkfrs9` stance was pruned
  in v16 Round 3 because no accepted card uses HKFRS 9 as Primary
  (HKFRS 9 is supporting-only on the boundary card per the AC-19
  orphan rule). Specifically rejected on 03: legacy
  `theoretical` / `practitioner` / `mixed` (admissible globally for
  06/07/08), v3 `primary-cochrane` / `primary-pedersen` /
  `supporting-only` (admissible globally for 09), v4
  `primary-damodaran` (admissible globally for 05).

- **CFA L1 Vol.2 / Vol.3 may appear as `Primary raw source:`** for
  `primary-cfa` cards (the CFA reading IS the primary anchor for
  standards / mechanics content). On `primary-penman` cards CFA
  appears only in `Supporting sources:`. The matrix-level row's
  `primary_or_supporting: primary` cell records the maximum allowed
  role; the role map narrows per-card.

- **CFA L1 Vol.4 (Equity) may appear as `Supporting sources:`** for
  Batch-4 cards that bridge to 05 Equity content, but ONLY at the
  cross-reference depth — Vol.4 readings R36-R38 are NOT primary
  anchors on any 03 card. The accounting-first re-derivation of
  valuation mechanics in Batch 4 is anchored on Penman, not on CFA
  Vol.4.

Rule ID: RULE-03-SOURCE-ROLE-POLICY

### BOUNDARY-DISCIPLINE

Cross-subcorpus boundary placement (extending v4 DEC-12). Each rule
specifies where 03 stops and which existing or future subcorpus picks
up. The rule is enforced by per-card `Out of scope:` declarations and
by AC-78 specialty SKILL routing.

- **Equity valuation pipeline → existing-05 + DEC-3 RE-TEACH OVERLAP.**
  Per DEC-3 = `Re-teach valuation` resolved Round 0, Batch 4 cards
  (`fra-residual-earnings-valuation`, `fra-earnings-based-valuation`,
  `fra-accrual-anomaly-and-factor-scoring`,
  `fra-quality-of-financial-statements`, etc.) RE-DERIVE valuation
  mechanics within Penman's accrual-accounting frame. Cards may
  overlap with 05's `eq-pe-and-relative-valuation.md`,
  `eq-pb-and-multiples-taxonomy.md`, `eq-dcf-mechanics.md`,
  `eq-fcfe-fcff-decomposition.md`, `eq-value-and-momentum-factor-scoring.md`,
  `eq-multiples-dispersion.md` content but anchor on Penman's
  accounting-first treatment rather than Damodaran's market-data-first
  treatment. The accounting-first vs market-data-first framing
  differential MUST be documented in each Batch-4 card's `## See Also`
  section. Cite 05 cards as `Repo touchpoints:` for cross-reference.
  The existing-05 boundary check is RELAXED for Batch 4 only;
  Batches 1-3 do NOT re-derive valuation content.

- **Portfolio-context use of accounting metrics → existing-09.**
  When a 03 card discusses ratio analysis or earnings quality at
  portfolio-level aggregation (tracking error of accounting-quality-
  screened portfolios, factor exposures), link to
  `pm-tracking-error-and-active-risk.md`,
  `pm-factor-models-intuition.md`,
  `pm-multifactor-asset-pricing-intuition.md` rather than re-deriving.
  03 covers security-level accounting-information depth; 09 covers
  portfolio aggregation.

- **M&A consolidation depth, dividend-policy mechanics,
  capital-structure choice → future-04.** Per the v5 DEC-5 = Include
  resolution, AC-84 will (when the user supplies an approved 04
  anchor PDF) make 04 an existing subcorpus; until then, 04 boundary
  work uses `future-04` labels. 03 covers ONLY the accounting /
  measurement view of these topics (e.g., consolidation accounting
  standards, dividend recognition timing); the policy view (optimal
  capital structure, M&A deal structuring, dividend signaling theory)
  defers to future-04. Cite future-04 cards as `Repo touchpoints:`
  only (no future-04 cards exist yet to cite, so the deferral is
  documented via per-card `Out of scope:` declarations).

- **Behavioral earnings-management forensics, anchoring biases on
  accounting numbers → future-10.** Beneish-style detection
  statistics, Dechow-Sloan accruals-anomaly forensic depth, and
  prospect-theory / cognitive-bias attribution defer to future-10.
  03's `fra-earnings-quality-and-sustainability` and
  `fra-accrual-anomaly-and-factor-scoring` cards stay at L1
  reporting-quality framework depth and Penman Ch.18 accrual-anomaly
  signal depth without behavioral causation depth.

- **Regulatory capital ratio depth, bank-specific RWA accounting →
  11_risk_management (closed v11).** 03's `fra-credit-risk-from-accounting` card (Penman
  Ch.20) covers the accounting-information view of credit analysis
  (financial-statement leverage / interest coverage / cash-flow
  generation) without regulatory-capital framework depth (Basel III
  capital ratios, Tier 1 / Tier 2 capital, RWA calculation).

- **Alternative-investment fund accounting → future-12.** Private
  equity / hedge fund / infrastructure / real-estate fund accounting
  is out-of-scope; 03 covers public-company financial reporting only.

- **Bank / insurance regulatory accounting depth → future-13.** 03
  covers credit analysis for any company at L1 + Penman Ch.20 depth;
  bank-specific capital adequacy regulations (Basel, SREP, CCAR) and
  insurance-specific reserve accounting (SAP, IFRS-17) defer to
  future-13.

- **Audit / internal-controls automation, real-time accounting
  tooling, tax-arbitrage execution → future-14.** 03 covers
  reporting-quality assessment (whether the financial statements
  faithfully represent economic reality) without audit-procedure
  depth, controls-automation depth, or tax-arbitrage execution
  mechanics.

- **GIPS performance attribution from accounting data → future-15.**
  03 covers security-level accounting-information depth;
  portfolio-level GIPS-aligned attribution defers to future-15.

- **ESG accounting / sustainability reporting standards → future-16.**
  03 stays at the IFRS / US GAAP financial-reporting frame without
  ESG-disclosure-framework depth (TCFD, SASB, GRI, CDP, climate-risk
  disclosures, scope 1/2/3 emissions accounting).

Rule ID: RULE-03-BOUNDARY-DISCIPLINE

### STANDARDS-VS-ANALYSIS rule (DEC-3 = Re-teach valuation)

Per DEC-3 = `Re-teach valuation` resolved Round 0 (departs from
Claude/Codex bridge-framing recommendation; user confirmed
intentional):

- **Batch 1-3 cards stay at MEASUREMENT + DISCLOSURE + DIAGNOSTIC
  depth.** Foundation cards (Batch 1) cover statement objectives,
  articulation, accrual mechanics, double-entry, balance sheet, and
  income statement at the L1-LOS / Penman Ch.2-4 depth. Standards
  cards (Batch 2) cover IFRS / US GAAP framework, cash flow
  mechanics, inventory cost methods, long-lived asset capitalization,
  depreciation, income-tax accounting, and non-current liabilities
  at the CFA L1 Vol.2-Vol.3 reading depth + Penman Ch.10-11 analytical
  context. Analysis / quality cards (Batch 3) cover ratio
  decomposition, earnings-quality diagnostics, and reporting-quality
  framework at the Penman Ch.12-13 + CFA L1 R20+R25+R26 depth. None
  of Batches 1-3 re-derive valuation mechanics; the boundary check
  against existing-05 is FIRM for Batches 1-3.

- **Batch 4 cards RE-DERIVE valuation mechanics within Penman's
  accrual-accounting frame.** Per DEC-3 = `Re-teach valuation`,
  Batch 4 covers residual-earnings valuation (Penman Ch.5),
  earnings-based valuation / P/E and P/B anchoring (Penman Ch.6),
  accrual-accounting and valuation reconciliation (Penman Ch.4-6),
  accrual-anomaly to factor-scoring bridge (Penman Ch.18),
  accounting-quality of financial statements (Penman Ch.18), equity
  risk and return from accounting (Penman Ch.19), credit risk and
  return from accounting (Penman Ch.20). Batch-4 cards may overlap
  with 05's valuation content (P/E, P/B, DCF, FCFE/FCFF, factor
  scoring, multiples dispersion) but anchor on Penman's
  accounting-first treatment rather than Damodaran's
  market-data-first treatment.

- **Each Batch-4 card MUST document the framing differential.** The
  `## See Also` section MUST cross-reference the corresponding 05
  card and explicitly note "this card derives X within the
  accrual-accounting frame; 05's `eq-X.md` derives X within the
  market-data-first frame; both are valid; the difference is the
  ordering of accounting-input vs market-data-input in the
  derivation."

- **The `existing-05` boundary check is RELAXED for Batch 4.** Lint
  / review checks against re-derivation of `eq-*` content are
  RELAXED specifically for Batch-4 cards under DEC-3; Batches 1-3
  retain the firm boundary.

Rule ID: RULE-03-STANDARDS-VS-ANALYSIS

### LAYER-9-AUDIT rule (composition-time discipline)

Per BL-20260505-restore-not-substitute-on-plan-drift Layer 9 +
Round-26/27/30/31 generalizations:

- **Per-paragraph terminal-source-marker / active-claim alignment
  is enforced at composition time.** When authoring a card paragraph
  (in any of the required sections: Intuition, Definition,
  Mathematical Reasoning, See Also, Escalate to Raw When), the
  paragraph's terminal `**Source:**` marker MUST cite the specific
  chapter span / reading span supporting the paragraph's full active
  claim, NOT a default chapter span pulled from the section's
  structural template.

- **Multi-chapter paragraph claims use canonical multi-chapter
  form.** When a paragraph's active claim spans multiple Penman
  chapters or CFA readings, use the form
  `**Sources:** Penman (2013) Ch.<N> pp.<P-Q> + Ch.<M> pp.<R-S>.`
  (semicolon-separated multi-cite form is also acceptable).

- **Directional checks on signed claims.** When a paragraph asserts
  a comparative-statics result (∂X/∂Y, monotonicity in a parameter,
  sign of a ratio change), verify both partial derivatives /
  signs explicitly. E.g., for "FIFO COGS < LIFO COGS under rising
  prices" verify both that prices rise AND that COGS-cost-flow
  ordering reverses; do not assume one without the other.

- **Ranking-derived score formulas need (a)/(b) parallelism check.**
  When an analytical claim uses a multi-step ranking (e.g.,
  ranking-derived ratio decomposition or multi-factor scoring), the
  (a) and (b) sub-claims must be parallel in sign and structure to
  avoid the v4 Round-31 sign-flip pattern.

- **The audit runs at draft-authoring time, not as a Codex-flagged
  Round-N+1 remediation.** Each card's authoring round (AC-72 /
  AC-74 / AC-75 / AC-76) MUST run the per-paragraph audit before
  marking the round summary complete. The audit catches
  source-citation drift before Codex review has to flag it.

Rule ID: RULE-03-LAYER-9-AUDIT

### DIAGRAM-INTERPRETATION rules

The 6 ASCII primitives in `_diagram_primitives.md` enforce:

- **T-account columns are labeled symbolically.** `<Account Name>`,
  `<Dr entry>`, `<Cr entry>` are labels; `Cash $1,000`, `Accounts
  Receivable $5,000` are not. The `t-account` primitive's
  `Total Dr X / Total Cr X` cells use `X` as a symbolic placeholder,
  not a specific dollar amount.

- **Bridge / waterfall step signs are conceptual.** The
  `accrual-to-cash-bridge` primitive shows the bridge sign per step
  (additive for non-cash D&A / SBC, subtractive for ΔAR / ΔInv,
  additive for ΔAP) without committing to magnitudes.

- **Statement-articulation-map shows linkages, not balances.** The
  `statement-articulation-map` primitive shows how NI flows to RE,
  cash flows to balance-sheet cash, etc., without specific
  beginning-of-period or end-of-period balance values.

- **Ratio decomposition trees show multiplicative structure.** The
  `ratio-decomposition-tree` primitive shows the DuPont chain
  (Net Margin × Turnover × Leverage) symbolically; not numeric
  ratios. The cross-section interpretation panel uses sector labels
  (tech, retail, banks), not specific company ROE values.

- **Reporting-quality ladder shows tiers, not specific companies.**
  The `reporting-quality-ladder` primitive shows the tier ordering
  (high-quality, conservative bias, aggressive bias, earnings
  management, fraud) without naming specific companies / case
  studies. Case-study mentions belong in card body prose with
  citations, not in the primitive itself.

- **Inventory-cost-flow shows partition, not numeric splits.** The
  `inventory-cost-flow` primitive shows the conservation identity
  `COGS_period + Inv_end = COGS_avail` and the rising-price ranking
  (LIFO COGS > WAC COGS > FIFO COGS) symbolically; not specific
  dollar partitions.

Rule ID: RULE-03-DIAGRAM-INTERPRETATION

### CFA Relevance hint guidance for 03

The shared frontmatter field `CFA Relevance:` accepts `core`,
`adjacent`, or `extension`. For 03 cards:

- `core`: REQUIRED for the 18 CFA-core 03 cards (Batches 1-3 per
  `_dependency_order.md` and `_source_role_map.md`). These cards
  anchor on Penman or CFA L1 Vol.2 / Vol.3 with a chapter-span /
  reading-span citation; `Source Stance:` is `primary-penman` or
  `primary-cfa` per the role map. CFA L1 Vol.2 R15-R16 and Vol.3
  R17-R26 readings appear in `Supporting sources:` (for
  `primary-penman` cards) or in `Primary raw source:` (for
  `primary-cfa` cards) with the AC-2.1 `Vol.<N>/pp.<P-Q>` qualifier.
  FM004 fires if a `CFA Relevance: core` card omits the CFA L1
  supporting cite OR omits a `LOS:` field; this is the same contract
  enforced on 06 / 07 / 08 / 09 / 05 CFA-core cards.

- `extension`: REQUIRED for the 6 Batch-4 extension /
  valuation-re-teach cards. These cards re-derive valuation
  mechanics within Penman's accrual-accounting frame per DEC-3.
  All 5 v16 Batch 5 cards also use `extension` because they
  extend the FRA vertical into issuer-side convertible-bond
  compound-instrument accounting + the IAS-32-vs-IFRS-9
  classification boundary + the IFRS 7 disclosure baseline,
  beyond the original CFA-core surface. `Source Stance:
  primary-penman` is required for Batch 4. Batch-5 stance
  distribution: `Source Stance: primary-kieso` is required for the
  3 Kieso-anchored cards (`fra-issuer-side-compound-instrument-split`,
  `fra-effective-interest-amortization-bond-side`,
  `fra-conversion-extinguishment-accounting`); `Source Stance:
  primary-hkas32` is required for `fra-ifrs9-vs-ias32-compound-evolution`
  (v16 Round-2 HKICPA classification-boundary card); `Source
  Stance: primary-hkfrs7` is required for
  `fra-compound-instrument-disclosure-requirements` (v16 Round-2
  HKICPA disclosure-baseline card). CFA L1 Vol.4 (Equity)
  supporting cite is optional and used only when bridging to
  05 Equity's L1-anchored framework on Batch 4 cards; Batch 5
  cards may also cite 05 Equity cards as `Repo touchpoints:`
  for cross-reference.

- `adjacent`: reserved for the small number of 03 cards that bridge
  into existing-05 (valuation re-derivation), existing-09 (portfolio
  context), or future-04 (policy view of corporate finance). Source
  Stance remains `primary-penman` or `primary-cfa` per role map; the
  bridge is documented in `Repo touchpoints:`. As of M1 (Round 1) no
  03 card is planned at `adjacent` — the slot is reserved for any
  first-batch Codex calibration (AC-73) that recommends an
  `adjacent` reclassification.

The frontmatter linter enforces (via FM004) that every
`CFA Relevance: core` card cites either the combined CFA L1 PDF
(with the `Vol.<N>/pp.<P-Q>` qualifier) or carries a `LOS:` field. 03
authors default to citing CFA Vol.2 + Vol.3 readings.

### AC-77 carry-forward audit-scope decisions (Round 7)

The AC-77 closure round resolved three recurring enforcement-scope
ambiguities. Each decision is recorded here so future-round audits
default to the same scope without re-litigating the question.

#### Plan-routing-label leak audit scope

The expanded leak audit per Codex Round-5 + Round-6 prescription is

```
rg -n '\bAC-[0-9]+|\bBatch[- ][0-9]+|\btask[0-9]+|\bRound[- ][0-9]+|
       \bBL-[0-9]+|\bLayer[- ][0-9]+|\bCodex\b|\bClaude\b|
       goal-tracker|audit pattern|audit discipline|
       algebra-direction-check' .claude/knowledge/03_financial_reporting_analysis/fra-*.md
```

The audit is scoped to the **deliverable surface** (`fra-*.md`)
only. The auxiliary surface (`_*.md` — style guide, dependency
graph, diagram primitives, source role map, future-03 resolution
map) is exempt by design: auxiliaries are the implementation
scaffolding that documents the deliverable surface, so they
legitimately reference plan-stage labels (Batch numbers, AC
numbers, Round numbers, BitLesson IDs, Layer numbers) as part of
their documentation function. Auxiliary files are not consumed
by learners — they are consumed by future authoring rounds and by
review tooling that needs to trace the deliverable surface back to
its plan-stage authority.

The contract is therefore: deliverable cards (`fra-*.md`) are clean
of plan-routing labels; auxiliary files (`_*.md`) inherit them by
necessity. The audit must be invoked with the explicit
`fra-*.md` glob; running it across the full subcorpus directory
without the glob restriction will produce expected (not erroneous)
matches in the auxiliaries.

Rule ID: RULE-03-LEAK-AUDIT-SCOPE

#### Numeric worked-example detection scope

Critical Rule 1 (no worked numerical calculations in deliverable
books) is enforced by three complementary audits on the deliverable
surface (`fra-*.md`):

1. **Decimal-form**: `rg -in '\b[0-9]+\.[0-9]+\b' fra-*.md`. Catches
   concrete decimal ratio values (`NetMargin 0.10`, `Beta 1.3`,
   `ROE 0.20`). The Round-4 lesson surfaced this audit when a
   DuPont decimal example escaped the existing NUM-001 / NUM-002
   lint diagnostics.
2. **Word-form ratio**: `rg -in '\bcoverage of (one|two|three|four|
   five|six|seven|eight|nine|ten)\b|\bcoverage (above|below|at|near|
   well above) (one|two|three|four|five|six|seven|eight|nine|ten)\b'
   fra-*.md` and analogous patterns for ratios named in card text
   (margin / leverage / turnover). Catches the word-form numeric
   ratio examples (`coverage of three`, `coverage fell below one`)
   that the decimal-only audit misses. The Round-5 lesson surfaced
   this audit when concrete coverage levels in the credit-risk
   card escaped the Round-4 decimal audit.
3. **Percentage / percentage-point form**: `rg -in '\b[0-9]+\s*%|
   \b[0-9]+ to [0-9]+ ?%|\b(one|two|three|four|five|six|seven|eight|
   nine|ten)-percentage-point\b|\b(one|two|three|four|five|six|seven|
   eight|nine|ten) percentage points?\b' fra-*.md`. Catches concrete
   percentage examples (`35% to 21%`, `ten-percentage-point widening`)
   that escape both the decimal and word-form-ratio audits. The
   Round-9 lesson surfaced this audit when a TCJA statutory-rate
   example and a common-size widening example were flagged on the
   FRA card surface.

All three audits run as **manual audit steps inside the BL-20260505
9-layer composition-time methodology** (Layer 8). Promotion of any
of them to a deterministic linter diagnostic (NUM-003 word-form
companion, NUM-004 percentage companion, or expanded NUM-001 /
NUM-002) is queued as future-round hardening; until promoted, the
manual audits are the contract. Authors of new 03 cards must run
all three audits before marking a round summary complete.

Exempt set (these are NOT worked numerical examples and are
permitted in card text):

- Citation tokens: `Vol.<N>` / `Ch.<N>` / `pp.<N-M>`.
- Chapter and reading numbers (e.g., `Penman Ch.9`, `R20`, `IFRS 8`,
  `ASC Topic 280`).
- Mathematical-structure parameters (`(1 − t)`, `r × BV`, signed
  ranking percentiles).
- Mathematical-structure indices (`t = 1..N`).
- **Standards-required thresholds where the standard itself names
  the numeric value.** Example: the IFRS 8 / ASC 280 segment-
  reporting `10%` revenue / assets / profit reportable-segment
  threshold and the corresponding `75%` combined-revenue floor
  are the standards' own values; they appear in card text where
  the card cites the standards span and discusses the threshold
  rule. They are not analyst-illustrative examples.

The manual audit classifies each match against this exempt set
before flagging it as a Critical-Rule-1 violation.

Rule ID: RULE-03-NUMERIC-DETECTION-SCOPE

#### AC-70 canonical-primitive-name enforcement scope

The v5 plan AC-70 contract — that the 03 subcorpus owns the 6
canonical primitive names (`t-account`, `accrual-to-cash-bridge`,
`statement-articulation-map`, `ratio-decomposition-tree`,
`reporting-quality-ladder`, `inventory-cost-flow`) — is enforced
by **deterministic regression tests** in
`scripts/kb/tests/test_check_deps_primitives.py`:

- `_check_v5_03_canonical_primitives_present` (live-registry
  assertion that 03 owns all 6 canonical primitive names)
- `_check_v5_08_t_account_renamed_to_cb_t_account` (live-registry
  assertion that 08 owns `cb-t-account` rather than the generic
  `t-account` after the Round-2 cross-registry rename)
- `_check_v5_08_generic_t_account_would_be_rejected` (negative
  companion fixture verifying the parser detection logic)

These tests sit inside the existing `pytest scripts/kb/tests/
tools/tests/ -q` invocation that the v5 plan AC-77 deterministic-
gate stack already runs. They are **the accepted enforcement
surface** for the canonical-primitive-name invariant.

The lint-level `--check-primitives` mode hashes primitive content
for cross-card consistency but does not enforce per-subcorpus
canonical-name presence; promoting the bespoke tests' semantics
into a first-class `--check-primitives` PRIM-style diagnostic is
queued as future-round hardening but is not required for AC-77
closure. The bespoke pytest runner is the documented enforcement
surface for the canonical-name invariant.

Rule ID: RULE-03-PRIMITIVE-NAME-ENFORCEMENT

## Positive Exemplar

(empty as of Round 1 — populated when AC-72 first-batch cards land
and AC-73 first-batch Codex calibration completes. The proven 06 /
07 / 08 / 09 / 05 exemplar pattern names two cards: one math-heavy
reference and one process-heavy reference. Once 03's first batch is
calibrated, the exemplars selected here should mirror that pattern:
a `fra-cash-vs-accrual-accounting` or
`fra-articulation-of-financial-statements` card as the math /
identity anchor, and a `fra-financial-statement-objectives` card as
the process / framework anchor.)

## Negative Exemplar

(empty as of Round 1 — populated when AC-72 first-batch cards or
AC-73 Codex calibration surfaces fixable failure modes. The 06 / 07
/ 08 / 09 / 05 exemplar pattern names cards whose Round-N drafts had
overstatements that Codex flagged; the analogous 03 entries appear
here once such drafts exist. Likely candidates: any Batch-2 card
that drifts into worked numerical examples for inventory cost
methods, or any Batch-4 card that re-derives valuation mechanics
without the DEC-3-mandated framing-differential `## See Also`
disclosure.)
