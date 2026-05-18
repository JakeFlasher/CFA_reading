---
Use when: framing the two main global financial-reporting standard frameworks (IFRS issued by the IASB; US GAAP issued by the FASB), the conceptual-framework basis they share, the principles-based vs rules-based design difference, and the specific measurement-rule areas where the two diverge enough that the analyst must track each separately
Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.515-540
Supporting sources:
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.475-514
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.3/pp.234-252
  - 03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf pp.32-71
  - 03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf pp.292-341
Repo touchpoints:
  - .claude/knowledge/03_financial_reporting_analysis/fra-financial-statement-objectives.md
  - .claude/knowledge/03_financial_reporting_analysis/fra-balance-sheet-foundations.md
  - .claude/knowledge/03_financial_reporting_analysis/fra-income-statement-foundations.md
Out of scope: per-standard regulatory enforcement mechanics (SEC, IOSCO, national securities commissions); auditor-specific compliance procedures; standard-setting due-process at the IASB / FASB committee level; the convergence-project history and political economy; per-jurisdiction local-GAAP variations beyond the IFRS / US GAAP contrast
Version family: CFA 2022 L1; Penman 2013 5ed
CFA Relevance: core
Source Stance: primary-cfa
deliverable-ready: true
---

# IFRS vs US GAAP Framework

## Intuition

The world's listed firms report under one of two main standards
systems. International Financial Reporting Standards (IFRS), issued
by the International Accounting Standards Board (IASB), is required
or permitted in over 100 jurisdictions and is principles-based at
its core. US Generally Accepted Accounting Principles (US GAAP),
issued by the Financial Accounting Standards Board (FASB), is
required for SEC-registered firms in the United States and is
historically rules-based with extensive industry-specific guidance.
Both systems share the same valuation-relevant ambition — to produce
faithful, comparable financial information about the firm — but
they reach the goal through different mixes of principles and
detailed rules. **Source:** CFA L1 Curriculum (2022)
Vol.2/pp.515-540.

The practical consequence for the analyst is double-tracked.
Cross-listed firms that report under both frameworks publish
reconciliation footnotes; same-jurisdiction peer comparisons are
within-framework and therefore directly comparable; cross-framework
comparisons require the analyst to identify and adjust for the
specific measurement differences (inventory cost methods,
development-cost capitalization, asset revaluation, lease
accounting, financial-instrument classification). The analyst's
working knowledge needs to be where the systems agree and
specifically where they diverge. **Source:** CFA L1 Curriculum (2022)
Vol.2/pp.515-540.

```
+--------------------------------------------+
| Standards System Comparison                |
+--------------------------------------------+
|              | IFRS         | US GAAP      |
+--------------+--------------+--------------+
| Issuer       | IASB         | FASB         |
| Approach     | Principles   | Rules + Prin.|
| Inventory    | FIFO/WAC     | FIFO/WAC/LIFO|
| LIFO allowed | NO           | YES          |
| Dev. costs   | Capitalize   | Expense      |
|              | (criteria)   |              |
| PP&E reval.  | Allowed      | NOT allowed  |
| Goodwill     | No amort.,   | No amort.,   |
|              | impair test  | impair test  |
| Intangibles  | Reval allowed| Reval not    |
|              | (criteria)   | allowed      |
| Loss reverse | Allowed      | NOT allowed  |
+--------------+--------------+--------------+
```

The schematic above lists the most-cited measurement differences.
The list is not exhaustive — lease accounting, financial-instrument
classification, employee-benefit accounting, and certain
revenue-recognition edge cases also differ — but the listed items
are the canonical L1 LOS-level set the analyst should know.
**Source:** CFA L1 Curriculum (2022) Vol.2/pp.515-540.

## Definition

A financial-reporting framework is the codified set of recognition,
measurement, presentation, and disclosure rules that govern how
firms prepare and present financial statements. The two main
frameworks are IFRS and US GAAP. **Source:** CFA L1 Curriculum (2022)
Vol.2/pp.515-540.

IFRS is published by the IASB, which operates under the IFRS
Foundation. IFRS standards consist of the IFRS conceptual framework
(qualitative characteristics, elements of financial statements,
recognition / measurement bases) plus individual IFRS and IAS
standards on specific topics. The IFRS approach is generally
principles-based: standards state the underlying economic principle
and require management judgment to apply it to specific
transactions. **Source:** CFA L1 Curriculum (2022) Vol.2/pp.515-540.

US GAAP is published by the FASB, an independent private-sector
body whose standards have official authority for SEC-registered
firms via SEC delegation under the Sarbanes-Oxley Act of 2002. US
GAAP standards historically include extensive industry-specific
guidance and detailed bright-line rules that reduce the need for
judgment but increase the volume of rules to track. The FASB has
been engaged in a long-running convergence project with the IASB
that has narrowed but not eliminated differences. **Source:** CFA
L1 Curriculum (2022) Vol.2/pp.515-540.

The principles-vs-rules distinction has three practical
consequences. First, IFRS reporting often requires more management
judgment in application; rules-based reporting often requires
detailed rule-following. Second, IFRS allows certain accounting
choices (revaluation of PP&E, intangible-asset revaluation, certain
loss reversals) that US GAAP does not permit. Third, US GAAP
permits LIFO inventory cost flow that IFRS prohibits. **Source:**
CFA L1 Curriculum (2022) Vol.2/pp.515-540.

## Mathematical Reasoning

The two frameworks share the accounting identity `Assets =
Liabilities + Equity` and the articulation identities for the four
primary statements. They differ in measurement bases for specific
line items, which can lead to different reported asset values,
different reported earnings, and different reported equity for the
same underlying firm activity. **Source:** CFA L1 Curriculum (2022)
Vol.2/pp.515-540.

The most cited measurement-rule differences and their valuation
consequences are listed below. Each pairing identifies one IFRS
choice, the US GAAP counterpart, and the direction in which reported
balance-sheet or income-statement values differ. **Source:** CFA L1
Curriculum (2022) Vol.2/pp.515-540.

- Inventory cost flow: IFRS permits FIFO and weighted-average cost
  but prohibits LIFO. US GAAP permits FIFO, weighted-average, and
  LIFO. Under rising prices, LIFO produces higher COGS and lower
  reported inventory than FIFO; the choice affects gross margin,
  inventory turnover ratios, and tax (LIFO is selected partly for
  tax-deferral effect under US tax law). The LIFO-vs-FIFO contrast
  is a routine peer-comparability adjustment for US-GAAP-reporting
  firms. **Source:** CFA L1 Curriculum (2022) Vol.2/pp.515-540.
- Development costs: IFRS permits capitalization of development
  costs once specified criteria are met (technical feasibility,
  intent and ability to complete, future economic benefits
  identifiable). US GAAP generally requires expensing of all
  research and development costs as incurred (with narrow exceptions
  for software development under ASC 985-20). IFRS-reporting firms
  with capitalized development costs show higher intangible-asset
  balances and lower current-period expense than US-GAAP-reporting
  peers with similar R&D activity. **Source:** CFA L1 Curriculum
  (2022) Vol.2/pp.515-540.
- Property, plant, and equipment: IFRS permits revaluation to fair
  value (with the gain recorded in OCI as a revaluation surplus, or
  in net income if reversing a prior impairment loss). US GAAP
  prohibits upward revaluation; PP&E is at historical cost less
  accumulated depreciation. IFRS-reporting firms that revalue PP&E
  show higher asset balances and higher reported equity than peers
  on the cost model. **Source:** CFA L1 Curriculum (2022)
  Vol.2/pp.515-540.
- Impairment loss reversals: IFRS permits reversal of previously
  recognized impairment losses (other than for goodwill) when the
  conditions causing the loss have changed. US GAAP prohibits
  reversal of any impairment loss. IFRS-reporting firms whose
  asset values recover from a prior impairment show recovery in
  net income; US-GAAP peers show no such recovery. **Source:** CFA
  L1 Curriculum (2022) Vol.2/pp.515-540.
- Intangible-asset revaluation: IFRS permits revaluation of
  intangible assets (other than goodwill) when an active market
  exists for the asset. US GAAP prohibits intangible-asset
  revaluation. IFRS-reporting firms with revalued intangibles show
  higher intangible balances. **Source:** CFA L1 Curriculum (2022)
  Vol.2/pp.515-540.

For both frameworks, goodwill is not amortized; instead, goodwill
is tested for impairment annually (or more frequently if indicators
exist), and the impairment is recognized immediately in net income
and is non-reversible under both frameworks. The convergence
project has aligned several other treatments (revenue recognition
under IFRS 15 / ASC 606; lease accounting under IFRS 16 / ASC 842).
**Source:** CFA L1 Curriculum (2022) Vol.2/pp.515-540.

Segment reporting under IFRS 8 (Operating Segments) and FASB ASC
Topic 280 (Segment Reporting) follows the management-approach
principle: an operating segment is a component of a company that
engages in revenue-generating activities, whose results are
regularly reviewed by the company's senior management (including
the chief operating decision maker), and for which discrete
financial information is available. A segment is reportable if it
constitutes 10 percent or more of the combined operating segments'
revenue, assets, or profit; if the combined revenue from external
customers across reportable segments falls below 75 percent of
total company revenue, additional segments are added until the
75 percent floor is reached. For each reportable segment the
firm discloses a measure of segment profit or loss, segment
assets, segment revenue (distinguishing external customers from
inter-segment revenue), and reconciliation of segment totals to
the consolidated statements. **Source:** CFA L1 Curriculum (2022)
Vol.3/pp.234-252.

The analyst uses these disclosures to assess business-mix
concentration, segment-level profitability divergence, and
capital-allocation priorities. Disaggregated segment detail from
footnote disclosures often reveals more about a firm's operations
than the consolidated statements convey at first reading.
**Source:** Penman (2013) Ch.10 pp.292-341.

The cross-framework comparability problem has a structural
solution: cross-listed firms publish a reconciliation that adjusts
their reported numbers from one framework to the other. The
reconciliation makes the underlying differences explicit, and the
analyst can use it to construct comparable peer benchmarks. For
firms reporting under only one framework, the analyst must
estimate the adjustments using disclosed footnote information.
**Source:** Penman (2013) Ch.2 pp.32-71.

## See Also

- [`fra-financial-statement-objectives`](./fra-financial-statement-objectives.md) — the qualitative-characteristics framework that both IFRS and US GAAP share
- [`fra-balance-sheet-foundations`](./fra-balance-sheet-foundations.md) — measurement-basis heterogeneity within total assets is governed by the framework choice
- [`fra-income-statement-foundations`](./fra-income-statement-foundations.md) — comprehensive-income vs net-income classification interacts with framework-specific OCI treatments

## Escalate to Raw When

Open the CFA L1 curriculum Vol.2 R16 directly when any of the
criteria below applies. **Source:** CFA L1 Curriculum (2022)
Vol.2/pp.515-540.

- the analyst is comparing peer firms across the IFRS / US GAAP
  boundary and needs the specific measurement-rule differences for
  inventory, PP&E, intangibles, or impairment — the curriculum's
  per-area treatment is the authoritative reference. **Source:** CFA
  L1 Curriculum (2022) Vol.2/pp.515-540.
- the firm has a recently published cross-framework reconciliation
  footnote and the analyst needs to interpret the magnitude and
  direction of each line. **Source:** CFA L1 Curriculum (2022)
  Vol.2/pp.515-540.
- the firm is in an industry with significant standard-specific
  treatments (financial services, insurance, real estate, oil and
  gas) where US GAAP has detailed industry guidance that IFRS does
  not. **Source:** CFA L1 Curriculum (2022) Vol.2/pp.515-540.
