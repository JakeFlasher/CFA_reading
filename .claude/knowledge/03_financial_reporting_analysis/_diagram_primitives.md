# ASCII Diagram Primitives — Subcorpus 03

This file holds reusable ASCII diagrams that financial-reporting-and-analysis
cards instantiate. Each primitive has:

- a unique `<!-- primitive: <name> -->` HTML-comment header
  (machine-readable);
- a fenced code block whose lines are at most **80 columns**;
- a short rationale paragraph describing when to use it.

Cards instantiate a primitive by literal copy with the comment as
the first line inside the fence:

    ```
    <!-- primitive: <name> source: _diagram_primitives.md -->
    <verbatim primitive body>
    ```

The linter checks both the canonical primitive and the card's
instantiation hash (`scripts/kb/lint_cards.py --check-primitives`).
PRIM-001 flags overwide primitives; PRIM-002 flags drift between
an instantiation and the canonical form; PRIM-003 flags overwide
diagram lines anywhere in a card; PRIM-005 flags primitive-name
collisions across subcorpus registries; PRIM-006 flags banned
fence languages (mermaid, plantuml, graphviz, dot, d2, kroki, vega,
vegalite).

The 6 primitives below cover the AC-70 canonical set. The
canonical name `t-account` is reserved here for 03's general
double-entry foundation primitive, per the v5 AC-70 contract. A
prior name collision with 08's CB-specific issuer T-account was
resolved in Round 2 by renaming 08's primitive to `cb-t-account`
(see `.claude/knowledge/08_convertible_bonds/_diagram_primitives.md`).
The two primitives are now distinct: 03 owns `t-account` for the
general-purpose ledger tablet; 08 owns `cb-t-account` for the
CB-specific debt-vs-equity component split.

1. `t-account` — general-purpose debit / credit double-entry
   tablet for journal-level accrual-accounting demonstrations.
   (Distinct from 08's `cb-t-account`, which is the debt-vs-equity
   component split for convertible bonds.)
2. `accrual-to-cash-bridge` — net-income / cash-flow reconciliation
   showing how non-cash adjustments and working-capital changes
   bridge the income statement to the cash flow statement.
3. `statement-articulation-map` — three-statement linkage diagram
   showing how the income statement, balance sheet, and cash flow
   statement articulate via retained earnings and cash.
4. `ratio-decomposition-tree` — DuPont-style multiplicative
   decomposition of a top-line ratio (typically ROE) into
   profit-margin × asset-turnover × leverage components, with
   optional 5-step extension.
5. `reporting-quality-ladder` — vertical ladder ordering financial
   reporting quality from "high-quality earnings + high-quality
   reporting" down to "fraud", with intermediate rungs for
   conservative bias, aggressive bias, and earnings management.
6. `inventory-cost-flow` — three-column comparison showing how
   FIFO, LIFO, and weighted-average-cost methods route purchase
   costs into inventory and COGS under rising / falling prices.

Names are unique across all subcorpora's primitive registries. No
collisions with:

- 06: `yield-curve` / `bond-cashflow-ladder` /
  `duration-convexity-tangent` / `credit-spread-decomposition` /
  `default-recovery-decision-tree`;
- 07: `option-payoff-diagram` / `forward-futures-payoff` /
  `swap-cashflow-ladder` / `vol-surface-heatmap` /
  `greek-decomposition-tree`;
- 08: `call-payoff` / `put-payoff` / `parity-and-floor` /
  `conversion-decision` / `cb-cashflow-ladder` / `cb-t-account`
  (the convertible-bond debt-vs-equity component split);
- 09: `efficient-frontier` / `capital-market-line` /
  `security-market-line` / `factor-exposure-ladder` /
  `allocation-waterfall` / `active-passive-decision-tree`;
- 05: `valuation-waterfall` / `dcf-bridge` / `multiples-map` /
  `factor-score-grid` / `implied-cost-of-capital-loop`.

Note in particular that 03's `t-account` is distinct from 08's
`cb-t-account`: the 08 primitive has fixed slots for ASSETS vs
LIABILITIES & EQUITY with convertible-bond-specific labels (Cash + F,
Convertible bond F debt component, Embedded option q·c equity
component); 03's `t-account` is a generic debit-side / credit-side
ledger tablet without convertible-bond labels.

Topic-specific additional primitives may be added in later batches as
03 cards land (e.g., a `tax-temporary-difference-bridge` for
deferred-tax accounting if Batch 2's `fra-income-tax-accounting` card
needs deeper visual). The 7th primitive slot is reserved for
first-batch Codex calibration (AC-73) recommendations.

---

## Primitive: t-account

Use this primitive when a card needs to demonstrate the debit / credit
mechanics of a single accrual-accounting transaction at the ledger
level. The left column holds debits; the right column holds credits.
Total-debit and total-credit foots must equal (the bookkeeping
identity).

This is distinct from 08's `cb-t-account`, which is a specialized
split of a convertible-bond's balance sheet into debt and equity
components. 03 cards use `t-account` for general accrual-accounting
illustration; 08 cards use `cb-t-account` for the CB-specific
decomposition.

<!-- primitive: t-account -->
```
+-----------------------------------------+
|  Account: <Account Name>                |
+--------------------+--------------------+
|       DEBIT        |       CREDIT       |
+--------------------+--------------------+
|  <Dr entry 1>   X  |  <Cr entry 1>   X  |
|  <Dr entry 2>   X  |  <Cr entry 2>   X  |
|                    |                    |
+--------------------+--------------------+
|  Total Dr       X  |  Total Cr       X  |
+--------------------+--------------------+
```

---

## Primitive: accrual-to-cash-bridge

Use this primitive when a card needs to show how net income (an
accrual measure) reconciles to operating cash flow (a cash measure).
The bridge enumerates non-cash adjustments (depreciation, amortization,
stock-based compensation) and working-capital changes (Δ AR, Δ
inventory, Δ AP) as additive / subtractive terms. The figure
communicates that NI and CFO disagree precisely because of these
identifiable terms; the disagreement is not noise.

<!-- primitive: accrual-to-cash-bridge -->
```
       Net Income (accrual)
              |
              |  + non-cash D&A
              |  + non-cash SBC
              |  + non-cash impairments
              v
       NI + non-cash adjustments
              |
              |  +- working-capital changes
              |    (- Δ AR  - Δ Inv  + Δ AP  + Δ Acc Liab)
              v
       Operating Cash Flow (cash)
```

---

## Primitive: statement-articulation-map

Use this primitive when a card needs to show how the three core
financial statements (income statement, balance sheet, cash flow
statement) articulate. Net income flows into retained earnings on the
balance sheet; cash from the cash flow statement flows into the cash
line on the balance sheet; the balance sheet's beginning vs ending
cash equals the cash flow statement's net change in cash.

<!-- primitive: statement-articulation-map -->
```
+------------------+        +-------------------+
| Income Statement |        | Cash Flow Stmt    |
|                  |        |                   |
|  Revenue         |        |  Operating CF     |
|  - Expenses      |        |  Investing CF     |
|  = Net Income ---+--+     |  Financing CF     |
+------------------+  |     |  = Net Δ Cash --+ |
                      |     +-------------------+
                      v                       |
                 +---------+                  |
                 | RE Beg  |                  |
                 | + NI    |                  |
                 | - Div   |                  |
                 | = RE End|                  |
                 +---------+                  |
                      |                       |
                      v                       v
              +---------------------------------+
              | Balance Sheet                   |
              |                                 |
              |  Cash Beg + Net Δ Cash = Cash End|
              |  Liab + Equity (incl. RE End)   |
              |  = Total Assets                 |
              +---------------------------------+
```

---

## Primitive: ratio-decomposition-tree

Use this primitive when a card needs to show how a top-line ratio
(typically ROE) decomposes multiplicatively into a chain of
intermediate ratios. The 3-step DuPont decomposes ROE into net profit
margin × asset turnover × leverage. The 5-step extension splits net
profit margin into tax-burden × interest-burden × EBIT-margin and
preserves the leverage / turnover terms.

<!-- primitive: ratio-decomposition-tree -->
```
ROE = Net Income / Equity
 |
 +-- 3-step DuPont:
 |
 |   ROE = (NI / Sales) x (Sales / Assets) x (Assets / Equity)
 |        ----------    ----------------    ----------------
 |        Net Margin     Asset Turnover     Leverage
 |
 +-- 5-step extension:
 |
 |   Net Margin = (NI / EBT) x (EBT / EBIT) x (EBIT / Sales)
 |               ----------    -----------    -------------
 |               Tax Burden    Int. Burden    EBIT Margin
 |
 |   ROE = TaxBur x IntBur x EBITMargin x Turnover x Leverage
 |
 +-- Cross-section interpretation:
        - High Margin sectors: tech, pharma
        - High Turnover sectors: retail, distribution
        - High Leverage sectors: banks, REITs
```

---

## Primitive: reporting-quality-ladder

Use this primitive when a card needs to order financial reporting
along a quality spectrum. The top rung is "high-quality earnings +
high-quality reporting" (faithful representation of high-sustainability
operations). Intermediate rungs introduce conservative bias, aggressive
bias, earnings management, and outright misrepresentation. The bottom
rung is "fraud" (intentional misrepresentation).

<!-- primitive: reporting-quality-ladder -->
```
  Reporting Quality
       |
       v
  +----------------------------------------------------+
  |  Tier A:  HIGH quality reporting + HIGH earnings   |
  |           Faithful representation, sustainable     |
  +----------------------------------------------------+
  |  Tier B:  HIGH quality reporting + LOW earnings    |
  |           Faithful, but operations are weak        |
  +----------------------------------------------------+
  |  Tier C:  CONSERVATIVE bias                        |
  |           Understates earnings, overstates losses  |
  +----------------------------------------------------+
  |  Tier D:  AGGRESSIVE bias                          |
  |           Overstates earnings, understates losses  |
  +----------------------------------------------------+
  |  Tier E:  EARNINGS MANAGEMENT                      |
  |           Smoothing, cookie-jar reserves           |
  +----------------------------------------------------+
  |  Tier F:  MISREPRESENTATION (within GAAP / IFRS)   |
  |           Aggressive choices crossing into intent  |
  +----------------------------------------------------+
  |  Tier G:  FRAUD                                    |
  |           Intentional misstatement, GAAP violation |
  +----------------------------------------------------+
       |
       v
  Reporting Quality (lowest)
```

---

## Primitive: inventory-cost-flow

Use this primitive when a card needs to compare how FIFO, LIFO, and
weighted-average-cost methods route purchase costs into ending
inventory vs cost of goods sold. The figure communicates that the
identity COGS_avail = COGS_period + Inv_end holds for all three
methods (the conservation law); only the partition differs. Under
rising prices: LIFO maximizes COGS / minimizes Inv_end; FIFO
minimizes COGS / maximizes Inv_end; WAC sits between.

<!-- primitive: inventory-cost-flow -->
```
                  Goods Available for Sale
                  (Beginning Inv + Purchases)
                              |
        +---------------------+---------------------+
        |                     |                     |
        v                     v                     v
   +---------+           +---------+           +---------+
   |  FIFO   |           |  LIFO   |           |  WAC    |
   +---------+           +---------+           +---------+
   First-in =            Last-in =             All units
   first-out             first-out             at avg cost
        |                     |                     |
        v                     v                     v
   COGS = oldest         COGS = newest         COGS = avg
   Inv_end = newest      Inv_end = oldest      Inv_end = avg

  Identity (all 3): COGS_period + Inv_end = COGS_available
  Rising-price ranking: LIFO COGS > WAC COGS > FIFO COGS
                        FIFO Inv_end > WAC Inv_end > LIFO Inv_end
```

The figure illustrates the partition and the rising-price ranking
*symbolically* (no plug-in arithmetic). The conservation identity is
the invariant that links the three columns. Cards instantiating this
primitive must NOT add concrete dollar values to any cell — per the
03 style guide PROHIBITED-PATTERNS rule and the v5 critical rule
on no-worked-numerical-examples.

---

## Primitive: cb-split-t-account

Use this primitive when a card needs to depict the IAS 32 mandatory
liability/equity split for a compound financial instrument at
issuance — most notably a convertible bond from the issuer's
perspective. The figure communicates that issue proceeds are
**bifurcated** between a Liability component (the PV of contractual
cash flows discounted at the market rate for a comparable
non-convertible bond) and a residual Equity component (computed as
proceeds minus liability), with the equity component remaining
unaltered for subsequent fair-value changes in the embedded option.

<!-- primitive: cb-split-t-account -->
```
       Convertible Bond Issuance (issuer-side, IAS 32 split)

          +--------------------------+
   Cash   |  Issue Proceeds  =  P    |    (single inflow)
   (Dr.)  +--------------------------+
                       |
            split mandated by IAS 32.31
                       |
              +--------+--------+
              v                 v
   +----------------------+  +-------------------------+
   |  LIABILITY (Cr.)     |  |  EQUITY (Cr.)           |
   |  L_0 = PV(coupons +  |  |  E_0 = P - L_0          |
   |          face;       |  |  (residual; no          |
   |          r_market)   |  |   subsequent FV re-     |
   |  r_market = yield    |  |   measurement under     |
   |  on comparable non-  |  |   IAS 32.32)            |
   |  convertible bond    |  |                         |
   +----------------------+  +-------------------------+
              |                       (parked in Share
              |                        Premium - Conversion Equity)
              v
       subsequent measurement at amortized cost using
       effective-interest method (extends the t-account
       primitive's general amortized-cost convention)

  Identity (issuance): P = L_0 + E_0
  Asymmetry: L_0 is re-measured (amortization to face);
             E_0 stays at carrying value through life.
```

The figure illustrates the residual-equity allocation principle and
the asymmetric subsequent-measurement convention *symbolically* (no
numeric values for proceeds, market rate, coupon rate, or split
allocations). Cards instantiating this primitive must NOT plug in
dollar amounts or specific yield levels — per the 03 style guide
PROHIBITED-PATTERNS "Compound-instrument split numerical
instantiation" rule and Critical Rule 1
(no-worked-numerical-examples).

**v16 instantiations**: `fra-issuer-side-compound-instrument-split.md`
(Batch 5; Kieso Ch.16 anchor). Future cards covering
compound-instrument mechanics from a different angle may instantiate
this primitive too.
