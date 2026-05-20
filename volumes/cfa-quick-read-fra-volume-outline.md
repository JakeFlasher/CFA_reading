# CFA Quick-Read — Financial Reporting and Analysis Volume Outline

## About This Outline

This outline maps each chapter section in the financial reporting
and analysis volume to one or more authored cards under
`.claude/knowledge/03_financial_reporting_analysis/`. Each leaf
section either:

1. names ≥1 backing card by relative path, **or**
2. is explicitly marked `[appendix-only]` or `[reference-only]`
   (the AC-17 outline gate's exemption set; outside scope of this
   volume but documented for the operator).

Every backing card in the map exists on disk (verified by
`scripts/kb/lint_cards.py --check-outline`). The companion volume
draft at `volumes/fra-volume-draft.md` inherits citations from
these backing cards.

The six chapters below are listed in the order they will appear in
the assembled draft. Total backing-card coverage: 24 of 24 03 cards
(no orphans, no exemptions). Chapter ordering respects the
dependency DAG declared in `_dependency_order.md`: every card's
leaf appears after the leaves containing its declared prerequisites
(verified by `--check-outline-topological`).

## Chapter 1 — Foundations: Statement Objectives, Articulation, and the Accrual Frame

This chapter grounds the volume by introducing the purpose of
financial reporting, the four primary statements and how they
articulate as a single connected accounting system, the conceptual
distinction between cash and accrual accounting, and the
double-entry mechanics that make each transaction self-balancing.
These four foundations are the prerequisites every later chapter
silently invokes; without them the standards-driven measurement
choices in Chapter 3 and the ratio / quality / valuation work in
Chapters 4-6 cannot be read coherently.

### 1.1 Objectives of Financial Reporting

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-financial-statement-objectives.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-financial-statement-objectives.md)

### 1.2 Articulation of the Four Statements

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-articulation-of-financial-statements.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-articulation-of-financial-statements.md)

### 1.3 Cash vs Accrual Accounting

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-cash-vs-accrual-accounting.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-cash-vs-accrual-accounting.md)

### 1.4 Double-Entry Mechanics

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-double-entry-mechanics.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-double-entry-mechanics.md)

## Chapter 2 — Statement-Level Foundations: Balance Sheet, Income Statement, and the Reporting Framework

This chapter develops the balance-sheet and income-statement
structures that the foundation cards in Chapter 1 build toward,
then introduces the IFRS-vs-US-GAAP reporting framework that
governs every measurement choice in Chapter 3 and every
quality / applications judgment in Chapter 4. The IFRS / GAAP card
is placed at the foundations level (rather than within the
standards-driven measurement chapter) because every later mechanics
card silently invokes the principles-vs-rules contrast and the
standards-setting institutional structure from this card.

### 2.1 Balance Sheet Foundations

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-balance-sheet-foundations.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-balance-sheet-foundations.md)

### 2.2 Income Statement Foundations

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-income-statement-foundations.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-income-statement-foundations.md)

### 2.3 IFRS vs US-GAAP Reporting Framework

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-ifrs-vs-us-gaap-framework.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-ifrs-vs-us-gaap-framework.md)

## Chapter 3 — Standards-Driven Measurement: Cash Flow, Inventory, Long-Lived Assets, Taxes, and Liabilities

This chapter walks through the L1 standards-driven measurement
surface. The cash-flow statement is the indirect-method bridge
between accrual income and cash; inventory cost methods (FIFO /
LIFO / weighted average) and long-lived-asset capitalization
choices govern how cost flows from the balance sheet through
depreciation into the income statement; income-tax accounting
introduces deferred tax assets and liabilities arising from
temporary differences; non-current liabilities cover bond
effective-interest amortization, lease accounting, and contingent
liabilities. Together these six cards constitute the
"recognition and measurement" core that the analysis layer in
Chapter 4 reads off and the valuation layer in Chapters 5-6
re-frames within the accrual-accounting valuation lens.

### 3.1 Cash Flow Statement Mechanics

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-cash-flow-statement-mechanics.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-cash-flow-statement-mechanics.md)

### 3.2 Inventory Cost Methods

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-inventory-cost-methods.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-inventory-cost-methods.md)

### 3.3 Long-Lived Asset Capitalization

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-long-lived-asset-capitalization.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-long-lived-asset-capitalization.md)

### 3.4 Depreciation and Amortization

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-depreciation-and-amortization.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-depreciation-and-amortization.md)

### 3.5 Income Tax Accounting

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-income-tax-accounting.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-income-tax-accounting.md)

### 3.6 Non-Current Liabilities

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-non-current-liabilities.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-non-current-liabilities.md)

## Chapter 4 — Financial Analysis: Ratios, DuPont, Earnings Quality, Reporting Quality, and Applications

This chapter is the analyst's read of the financial statements.
It opens with the financial-analysis-techniques toolkit
(common-size, time-series, cross-sectional comparisons), develops
the DuPont ratio decomposition (margin × turnover × leverage; the
Penman-style RNOA / FLEV / SPREAD reformulation that separates
operating from financing returns), then turns to the analyst's
quality lens — earnings quality and sustainability (the persistence
of reported earnings; accrual share vs cash share), the reporting
quality framework (faithful representation; conservatism vs
aggressive bias; earnings-management forensics), and the synthesis
financial-statement applications card that integrates ratios,
quality assessment, and IFRS 8 / ASC 280 segment-reporting depth
into a coherent analyst protocol.

### 4.1 Financial Analysis Techniques

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-financial-analysis-techniques.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-financial-analysis-techniques.md)

### 4.2 DuPont Ratio Decomposition

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-ratio-decomposition-dupont.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-ratio-decomposition-dupont.md)

### 4.3 Earnings Quality and Sustainability

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-earnings-quality-and-sustainability.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-earnings-quality-and-sustainability.md)

### 4.4 Reporting Quality Framework

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-reporting-quality-framework.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-reporting-quality-framework.md)

### 4.5 Financial Statement Applications

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-financial-statement-applications.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-financial-statement-applications.md)

## Chapter 5 — Penman Extension I: Accounting-Anchored Valuation

This chapter opens the Penman accounting-anchored valuation
extension by deriving valuation models that depend on
accrual-accounting fundamentals rather than market-data inputs. Residual-earnings
valuation expresses equity value as book value plus the present
value of future excess earnings over the equity charge, anchoring
intrinsic value on the balance sheet rather than on free-cash-flow
forecasts. Earnings-based valuation (the abnormal-earnings-growth
or AEG model) re-anchors the same value on capitalized
forward-period earnings plus the present value of subsequent
abnormal-growth changes, with explicit treatment of when AEG and
residual earnings imply the same value. The accrual anomaly card
then connects the analytical lens to factor-investing practice:
firms with high accrual share of earnings tend to underperform on
a forward basis, a finding that converts the earnings-quality
diagnostic from Chapter 4 into a portfolio-construction signal.

### 5.1 Residual Earnings Valuation

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-residual-earnings-valuation.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-residual-earnings-valuation.md)

### 5.2 Earnings-Based Valuation (AEG)

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-earnings-based-valuation.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-earnings-based-valuation.md)

### 5.3 Accrual Anomaly and Factor Scoring

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-accrual-anomaly-and-factor-scoring.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-accrual-anomaly-and-factor-scoring.md)

## Chapter 6 — Penman Extension II: Equity Risk, Credit Risk, and the Synthesis Quality Lens

The closing chapter completes the Penman extension by inferring
risk from the same accounting fundamentals the valuation chapter
used. Equity risk from accounting fundamentals reverse-engineers
the implied required return from forecasts of profitability and
growth — the firm's accounting-risk indicator family substitutes
for the market-data factor exposures of Chapter 9 of the portfolio
volume. Credit risk from accounting fundamentals adopts Penman's
pro-forma default-scenario lens (the probability that cash
available for debt service falls below debt-service requirements
under stress assumptions), staying entirely within the
accounting-information frame and deferring Merton-style asset-value
default boundaries to specialized risk-management material outside
the FRA volume's scope. The
synthesis quality-of-financial-statements card closes the volume
by integrating the earnings-quality, reporting-quality, accrual
anomaly, and Penman-style risk diagnostics into a single
analyst-protocol checklist.

### 6.1 Equity Risk from Accounting Fundamentals

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-equity-risk-from-accounting.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-equity-risk-from-accounting.md)

### 6.2 Credit Risk from Accounting Fundamentals

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-credit-risk-from-accounting.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-credit-risk-from-accounting.md)

### 6.3 Quality of Financial Statements (Synthesis)

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-quality-of-financial-statements.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-quality-of-financial-statements.md)

## Chapter 7 — Kieso + HKICPA Extension: Issuer-Side Convertible-Bond Compound-Instrument Accounting under IAS 32 / IFRS 9 / IFRS 7

Specialty extension covering issuer-side IFRS treatment of
convertible bonds under IAS 32, IFRS 9, and IFRS 7. Three cards
anchor on Kieso 2020 IFRS 4ed Ch.16 (v16 Kieso CB-cap sibling
extension); two further cards anchor directly on HKICPA HKAS 32
+ HKFRS 9 + HKFRS 7 standards (v16 Round-2 extension added in
response to Codex Round-1 directive). All five cards are
deliverable-ready and on disk.

### 7.1 IAS 32 Compound-Instrument Split at Issuance

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-issuer-side-compound-instrument-split.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-issuer-side-compound-instrument-split.md)

### 7.2 Effective-Interest Amortization of the Liability Leg

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-effective-interest-amortization-bond-side.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-effective-interest-amortization-bond-side.md)

### 7.3 Five Settlement Paths and Gain/Loss Recognition

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-conversion-extinguishment-accounting.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-conversion-extinguishment-accounting.md)

### 7.4 IAS-32-vs-IFRS-9 Classification Boundary

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-ifrs9-vs-ias32-compound-evolution.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-ifrs9-vs-ias32-compound-evolution.md)

### 7.5 IFRS 7 Disclosure Baseline for Issuer Compound Instruments

- Backing: [`.claude/knowledge/03_financial_reporting_analysis/fra-compound-instrument-disclosure-requirements.md`](../.claude/knowledge/03_financial_reporting_analysis/fra-compound-instrument-disclosure-requirements.md)

## Cross-Reference Sanity Check

- Total cards backing the outline: 29 (24 v6-closed CFA-core /
  Penman-extension cards + 3 v16 Kieso CB-cap extension cards +
  2 v16 Round-2 HKICPA standards extension cards).
- Stub sections: 0 (every leaf carries a backing-card link).
- Out-of-scope sections: 0 (no `[appendix-only]` /
  `[reference-only]` flags needed; every authored 03 card lives
  in exactly one leaf).
- Chapter count: 7.
- Deferred-card placeholders: 0 leaves in the outline (Codex
  Round-1 directive satisfied: the two formerly-deferred cards
  were re-authored in v16 Round 2 from direct HKICPA HKAS 32 +
  HKFRS 9 + HKFRS 7 anchors; the DEC-11 deferral is now resolved).
- Dependency-respecting progression: every chapter's leaves are
  the prerequisites of (or peers of) the next chapter's leaves;
  every leaf appears after its declared prerequisites; foundations
  open the volume, statement-level structures and the reporting
  framework follow, then standards-driven measurement, then the
  analyst's quantitative and quality lens, then the
  Penman accounting-anchored valuation extension across two
  chapters, then the Kieso + HKICPA issuer-side CB-cap extension
  as a specialty closer (with the classification-boundary card
  and the disclosure-baseline card building on the three Kieso
  cards as upstream prerequisites). The deterministic
  dependency-DAG verification is delegated to
  `--check-outline-topological`, which exits 0 on this file.
