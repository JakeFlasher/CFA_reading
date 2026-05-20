# Subcorpus 03 — Chapter Overviews (Volume Backing Index)

This auxiliary file provides chapter-level backing index entries for the
financial-reporting-and-analysis volume draft at
`volumes/fra-volume-draft.md`. Each chapter overview enumerates the
chapter's cards with their primary anchor sources, so a chapter-lead
paragraph in the volume that previews multiple cards can cite this file
via `[Backing card](_chapter_overviews.md#chapter-N-overview)` and
transitively inherit the per-card source markers below.

The file is auxiliary (filename starts with `_`) and is not a
deliverable card; the card linter skips it. The volume citation
checker accepts anchored backing-card links to it because each chapter
section below contains `**Source:**` markers in its body.

## Chapter 1 Overview

The Foundations chapter develops four conceptual primitives the rest
of the volume invokes.

The statement-objectives material establishes that financial reporting
exists to provide information useful to capital providers — present and
prospective investors, lenders, and other creditors — and lays out the
qualitative characteristics (relevance, faithful representation,
comparability, verifiability, timeliness, understandability) and the
elements (assets, liabilities, equity, revenues, expenses) that the
four primary statements report. **Source:** CFA L1 Curriculum (2022)
Vol.2/pp.475-514.

The articulation material develops how the four statements move
together as a single connected description of period activity rather
than as four independent reports: every change in a balance-sheet
account during the period is explained by exactly one flow-statement
entry, and every flow-statement total reconciles to a balance-sheet
movement. The equity roll-forward and cash articulation identities
implement this property in algebra. **Source:** Penman (2013) Ch.2
pp.32-71.

The cash-versus-accrual material distinguishes the cash recognition
of operating, investing, and financing activities from the accrual
recognition that produces the period's measured performance. The
accrual identity `Net Income = Operating Cash Flow + ΔAccruals`
decomposes earnings into a cash component and an accrual component,
giving the analyst a diagnostic for earnings quality and forward
persistence. **Source:** Penman (2013) Ch.4 pp.110-139.

The double-entry-mechanics material develops the recording technique
that enforces the accounting identity at the transaction level: every
transaction is recorded as equal-and-opposite debits and credits so
that the balance-sheet identity `Assets = Liabilities + Equity` is
preserved before and after; the T-account primitive captures the
bookkeeping form. **Source:** CFA L1 Curriculum (2022)
Vol.2/pp.475-514.

## Chapter 2 Overview

The Statement-Level Foundations chapter develops the balance-sheet
and income-statement structures plus the IFRS-versus-US-GAAP
reporting framework that governs measurement choices.

The balance-sheet material reports the firm's financial position at a
point in time as the inventory of assets, liabilities, and equity
stocks under the constraint `Assets = Liabilities + Equity`.
Classification follows liquidity for assets and maturity for
liabilities; measurement varies by line item across historical cost,
amortized cost, and fair value. **Source:** CFA L1 Curriculum (2022)
Vol.3/pp.63-118.

The income-statement material reports performance over a period as
the sequence of revenues less costs that generates net income, with
revenue recognition tied to performance-obligation satisfaction and
expense recognition tied to economic resource consumption.
Comprehensive income captures all changes in equity not arising from
owner transactions; basic and diluted EPS present at the bottom.
**Source:** CFA L1 Curriculum (2022) Vol.3/pp.5-62.

The IFRS-versus-US-GAAP-framework material introduces the two
dominant accounting frameworks and their principles-versus-rules
contrast, the specific divergences the L1 candidate must know
(inventory cost methods, R&D capitalization, revaluation,
impairment-reversal, lease classification), and the standards-setting
institutional structure (IASB, FASB, IOSCO, SEC). **Source:** CFA L1
Curriculum (2022) Vol.2/pp.515-540.

## Chapter 3 Overview

The Standards-Driven Measurement chapter walks through the L1
recognition-and-measurement core across six cards.

The cash-flow-statement material reconciles the period's net change
in cash through three activity classifications (operating, investing,
financing), develops the indirect-method bridge from net income to
cash from operations, and supports the analyst's quality lens via the
spread between net income and cash flow from operations. **Source:**
CFA L1 Curriculum (2022) Vol.3/pp.119-174.

The inventory-cost-methods material develops cost-flow assumptions
(specific identification, weighted-average, FIFO, LIFO), their
income-statement and balance-sheet effects under rising and falling
prices, the IFRS-versus-US-GAAP boundary on LIFO, the LIFO-reserve
disclosure that enables LIFO-to-FIFO conversion, and the
lower-of-cost-and-net-realizable-value rule. **Source:** CFA L1
Curriculum (2022) Vol.3/pp.253-320.

The long-lived-asset-capitalization material distinguishes
capitalizable acquisition / construction / installation costs from
non-capitalizable training and ordinary-maintenance costs, develops
the subsequent-expenditure bifurcation between repairs (expensed) and
improvements (capitalized), and walks through R&D treatment under
both frameworks plus internally developed versus externally acquired
intangible-asset treatment and goodwill. **Source:** CFA L1
Curriculum (2022) Vol.3/pp.321-396.

The depreciation-and-amortization material develops the systematic
allocation of long-lived-asset cost over useful life through
straight-line, accelerated (declining-balance, sum-of-the-years'-digits),
and units-of-production methods, plus impairment recognition when an
asset's recoverable amount falls below carrying value. **Source:**
CFA L1 Curriculum (2022) Vol.3/pp.321-396.

The income-tax-accounting material distinguishes current tax (period
taxable income) from deferred tax (temporary differences between
accounting and tax treatment), develops deferred tax liability and
asset recognition, valuation-allowance reduction, statutory-rate
change effects, and the income-tax footnote disclosure. **Source:**
CFA L1 Curriculum (2022) Vol.3/pp.397-434.

The non-current-liabilities material develops bonds payable under the
effective-interest method, lease accounting on the balance sheet
under the new lease standards, and contingent liabilities with
recognition / disclosure depending on probability and measurability.
**Source:** CFA L1 Curriculum (2022) Vol.3/pp.435-488.

## Chapter 4 Overview

The Financial Analysis chapter is the analyst's read of the financial
statements across five cards.

The financial-analysis-techniques material develops the toolkit:
common-size analysis, time-series analysis, cross-sectional peer-group
analysis, ratio analysis (activity, liquidity, solvency,
profitability, valuation), and the standard DuPont decomposition.
**Source:** CFA L1 Curriculum (2022) Vol.3/pp.175-252.

The ratio-decomposition-DuPont material develops Penman's RNOA / FLEV
/ SPREAD reformulation that separates operating from financing
returns and the five-factor DuPont split into tax burden, interest
burden, operating margin, asset turnover, and financial leverage.
**Source:** Penman (2013) Ch.12 pp.364-391.

The earnings-quality-and-sustainability material develops the accrual
diagnostic for earnings persistence, the decomposition of reported
earnings into recurring and transitory components, and the
cash-flow-based check that operating cash flow supports reported
earnings as a multi-period accumulation. **Source:** Penman (2013)
Ch.13 pp.392-433.

The reporting-quality-framework material arrays reporting outputs
along a spectrum from high-quality (faithful representation,
decision-useful, free of bias) through conservative and aggressive to
fraudulent, develops the quality ladder from structural
faithful-representation through earnings-management forensics, and
covers the verification chain (independent audit, internal controls
over financial reporting, audit-committee oversight, securities-
regulator enforcement). **Source:** CFA L1 Curriculum (2022)
Vol.3/pp.489-560.

The financial-statement-applications material synthesizes prior
chapter material into the analyst's forward-looking workflow across
equity-investment, credit-investment, and M&A-screen analyses, and
covers segment reporting under IFRS 8 and ASC Topic 280 (the
management-approach principle, chief-operating-decision-maker concept,
quantitative thresholds, required disclosures). **Source:** CFA L1
Curriculum (2022) Vol.3/pp.561-598.

## Chapter 5 Overview

The Penman Extension I chapter opens the accounting-anchored
valuation extension across three cards.

The residual-earnings-valuation material expresses equity value as
current book value plus the present value of future excess earnings
over the equity charge: the firm earns its required return when
residual earnings are zero, positive residual earnings raise value
above book, and the model is mathematically equivalent to the
dividend discount model under the clean-surplus relation.
**Source:** Penman (2013) Ch.5 pp.140-177.

The earnings-based-valuation material develops the abnormal-earnings-
growth (AEG) model, mathematically equivalent to residual earnings
under clean-surplus, that re-parameterizes the valuation around
forward-period earnings and abnormal-growth corrections rather than
around current book value. The implied-cost-of-capital identity
inverts AEG to solve for the required return implicit in market
prices. **Source:** Penman (2013) Ch.6 pp.178-209.

The accrual-anomaly-and-factor-scoring material develops the
empirical regularity that high-accrual-share earnings tend to earn
lower future returns than low-accrual-share earnings, the
factor-scoring construction (rank firms by accrual share or by total
accruals scaled by total assets), and the multifactor-pricing
interaction with value, momentum, quality, and low-volatility
signals. **Source:** Penman (2013) Ch.18 pp.590-639.

## Chapter 6 Overview

The Penman Extension II chapter completes the volume across three
cards integrating risk and synthesis.

The equity-risk-from-accounting material reverse-engineers the
implied required return from forecasts of profitability and growth
through the residual-earnings or AEG identities, supplements with
forward-looking accounting-risk indicators (earnings volatility,
leverage, working-capital intensity, growth volatility), and stays
within the accounting-information frame. **Source:** Penman (2013)
Ch.19 pp.642-679.

The credit-risk-from-accounting material adopts Penman's pro-forma
default-scenario lens, computing the probability that cash available
for debt service falls below debt-service requirements under stress
assumptions, supports the calculation through coverage-ratio leading
indicators, and stays within the accounting-information frame as a
complement to structural and reduced-form credit-risk models.
**Source:** Penman (2013) Ch.20 pp.680-708.

The quality-of-financial-statements synthesis material integrates the
earnings-quality, reporting-quality, accrual-anomaly, and
Penman-style risk diagnostics into a single analyst-protocol
checklist that moves from institutional infrastructure (audit, ICFR,
regulator enforcement) through firm-level reporting-quality ladder
(faithful representation, internal consistency, peer-comparability,
conservative-versus-aggressive bias, earnings-management indicators)
to per-line-item quality red flags. **Source:** Penman (2013) Ch.18
pp.590-639.

## Chapter 7 Overview

The Issuer-Side CB Compound-Instrument Accounting chapter develops
five cards covering the IFRS treatment of convertible bonds from the
issuer's perspective. Three Kieso-anchored cards cover the IAS 32
mandatory liability/equity bifurcation, the effective-interest
amortization of the bond-side liability, and the settlement-path
gain/loss recognition mechanics. Two additional HKICPA-standards-
anchored cards added in v16 Round 2 cover the IAS-32-vs-IFRS-9
classification boundary (fixed-for-fixed criterion + embedded-
derivative bifurcation under HKFRS 9 §4.3) and the IAS 32 / IFRS 7
disclosure baseline (HKFRS 7 §17 multiple-embedded-derivatives
disclosure + §8 categories + §20 income/expense + §25 fair-value
disclosures). The HKICPA HK-aligned standards contain IFRS
Foundation copyright material and supply the direct-standard anchors
that the Kieso Ch.16 textbook treatment does not.

The issuer-side-compound-instrument-split material develops the
IAS 32 mandatory bifurcation of convertible-bond issue proceeds into
a liability component (PV of contractual cash flows discounted at the
market rate for a comparable non-convertible bond) and a residual
equity component, applies the "with-and-without" valuation method,
and develops the asymmetric subsequent-measurement convention where
the liability component amortizes toward face value while the equity
component remains fixed at issuance. **Source:** Kieso (2020) Ch.16
pp.1253-1255.

The effective-interest-amortization-bond-side material develops the
period-by-period accounting trajectory of the convertible bond's
liability component, applies the effective-interest recursion to
drive the carrying amount from `L_0` at issuance toward face value
at maturity (climbing upward in the common discount-issuance case
and falling downward in the mirror premium-issuance case), and
shows that reported interest expense differs from cash coupon by
the period's amortization (exceeding cash coupon in the discount
case, falling below cash coupon in the premium case). The total
lifetime gap of reported interest from cash coupon equals the
amortized discount or premium `Face − L_0` (which equals the
original equity component `E_0` only at par issuance P = Face;
under general issuance the two are distinct).
**Source:** Kieso (2020) Ch.16 pp.1254-1256.

The conversion-extinguishment-accounting material develops the five
settlement paths a convertible bond can take (repurchase at maturity,
conversion at maturity, pre-maturity conversion, pre-maturity
repurchase, induced conversion) and develops the rule that gain/loss
recognition occurs only on the pre-maturity-repurchase path (where
the with-and-without method is reapplied at the prevailing market
rate for a shortened-maturity non-convertible bond) and on
induced-conversion sweetener expense; the other three settlement
paths transfer carrying amounts within equity without P&L impact.
**Source:** Kieso (2020) Ch.16 pp.1255-1258.

The ifrs9-vs-ias32-compound-evolution material develops the
classification boundary between an IAS 32 compound-instrument
(equity-component-on-day-one accounting; the fixed-for-fixed
criterion of HKAS 32 paragraph 29 holds) and an IFRS 9 host-debt-
plus-embedded-derivative bifurcation (when fixed-for-fixed fails:
variable conversion ratio, contingent reset, or settlement-option
features), applies the HKFRS 9 §4.3.3 three-condition bifurcation
gate, and contrasts the income-statement consequences (smooth
amortized-cost interest expense under IAS 32 versus stochastic
fair-value-through-profit-or-loss recognition each period under
IFRS 9 for the bifurcated embedded derivative). **Source:** HKICPA
HKAS 32 (2022) pp.17-19; HKICPA HKFRS 9 (2024) pp.20-23.

The compound-instrument-disclosure-requirements material develops
the HKFRS 7 disclosure baseline for issuer compound instruments
across five cells (paragraph 8 categories carrying amounts;
paragraph 17 multiple-embedded-derivative existence disclosure;
paragraph 20 income/expense/gains/losses; paragraph 25-30 fair-
value disclosures; cross-referenced accounting-policy footnotes),
and provides the analyst's reconstruction protocol for recovering
original issue proceeds, implicit market rate, and the unamortized
discount or premium from the disclosed cells alone. **Source:**
HKICPA HKFRS 7 (2018) pp.14-15, pp.8-9, pp.21-22.
