# Subcorpus 09 — Source-Role Map

This file maps every planned 09 card to its primary anchor source and an
explicit page-range or chapter span, plus the per-card `CFA Relevance` and
`Source Stance` declarations required by AC-35. The map is authored before
any 09 card is drafted; each card's frontmatter MUST agree with the row
below at draft time. Every `Primary anchor` cell uses the exact
repo-relative path recorded in `_corpus_planning/05_source_matrix.md`
(no basenames). CFA-core anchors carry a `Vol.6/pp.<N-M>` page span per
AC-2.1; Cochrane / Pedersen anchors carry a chapter span. Where a card
cannot yet be narrowed below a reading, the full reading page span is used
(per Codex Round 0 review guidance).

## Source-stance vocabulary

The four allowed values for `Source Stance:` are:

- `primary-cfa` — card's `Primary raw source:` is
  `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6 with a
  `Vol.6/pp.<N-M>` page span. Required for every CFA-core card.
- `primary-cochrane` — card's `Primary raw source:` is
  `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf`
  with a `pp.<N-M>` page span. Allowed only when `CFA Relevance: extension`
  (asset-pricing-theory extension cards). Forbidden on CFA-core cards by
  the SOURCE-ROLE-POLICY in the 09 style guide.
- `primary-pedersen` — card's `Primary raw source:` is
  `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf`
  with a `pp.<N-M>` page span. Allowed only when `CFA Relevance: extension`
  (market-efficiency or active-management extension cards). Forbidden on
  CFA-core cards.
- `supporting-only` — the source appears only in `Supporting sources:` of
  the card; the `Primary raw source:` is one of the other three. Pedersen
  is the typical `supporting-only` slot on CFA-core cards.

## Vol.6 reading scopes (publisher pagination per the on-disk PDF)

Verified against `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf`
(combined PDF, 4353 pages; running headers extracted from pp.~3030-3470 of
the combined offset, inclusive of two distinct Vol.6 publisher-pagination
sequences as documented by AC-2.1's `Vol.<N>/pp.<P-Q>` convention).

| Reading | Title | Vol.6 publisher page span | Subcorpus 09 topical scope |
|---|---|---|---|
| R48 | Portfolio Management: An Overview | pp.405-441 | Portfolio perspective; investor types; active vs passive; market efficiency forms; portfolio process |
| R49 | Portfolio Risk and Return: Part I | pp.442-519 | Return measures; risk measures; diversification; correlation; efficient frontier; portfolio variance |
| R50 | Portfolio Risk and Return: Part II | pp.520-572 | Capital market line; CAPM derivation; security market line; beta; factor-exposure single-factor framing; performance ratios |
| R51 | Basics of Portfolio Planning and Construction | pp.5-48 (separate Vol.6 publisher-pagination sequence) | IPS structure (purpose, objectives, constraints); strategic asset allocation; rebalancing; risk tolerance |

R51 lives in a separate Vol.6 publisher-pagination sequence (pp.5-48) than
R48-R50 (pp.405-572). Both sequences are addressed via the `Vol.6/pp.<P-Q>`
convention authorized by AC-2.1. Cards anchored on R51 declare
`Vol.6/pp.5-48` (or sub-range); cards anchored on R48-R50 declare the
appropriate `Vol.6/pp.<N-M>` within pp.405-572.

## Cochrane (2005) chapter index

Verified against `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf`
(553 pages; audited GOOD).

- Pt.I — Asset Pricing Theory: Ch.1 (Consumption-Based Pricing); Ch.2
  (Applying the Basic Model); Ch.3 (Contingent Claims Markets); Ch.4 (The
  Discount Factor / Discount Factor Means and Variance); Ch.5
  (Mean-Variance Frontier and Beta Representations); Ch.6 (Relation
  between Discount Factors, Betas, and Mean-Variance Frontiers); Ch.7
  (Implications of Existence and Equivalence Theorems); Ch.8 (Conditioning
  Information); Ch.9 (Factor Pricing Models).
- Pt.II — Estimating and Evaluating Asset Pricing Models: Ch.10-15.
- Pt.III — Bonds: Ch.18-20.
- Pt.IV — Equity Premium and Open Topics: Ch.21+.

## Pedersen (2015) chapter index

Verified against `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf`
(369 pages; audited GOOD).

- Pt.I — Active Investment: Ch.1 (Efficiently Inefficient Markets); Ch.2
  (Evaluating Trading Strategies); Ch.3 (Finding and Backtesting
  Strategies); Ch.4 (Portfolio Construction and Risk Management); Ch.5
  (Trading and Financing a Strategy).
- Pt.II — Equity Strategies: Ch.6-9 (discretionary equity, dedicated short
  bias, quantitative equity, equity market neutral).
- Pt.III — Asset Allocation and Macro Strategies: Ch.10-12.
- Pt.IV — Arbitrage Strategies: Ch.13-15.

## Card-by-card map

24 planned cards: 19 CFA-core + 5 extension. The split satisfies AC-41
(18-20 core) and AC-42 (4-6 extension). Total card count satisfies DEC-15
(24 target; 22-24 band).

### First batch (7 cards) — CFA-core, anchored on CFA Vol.6 R48-R50

These seven cards carry `CFA Relevance: core` and `Source Stance:
primary-cfa`. Their `Primary raw source:` is the CFA combined-volume PDF
with the `Vol.6/pp.<N-M>` citation form mandated by AC-2.1.

| Card filename | CFA Relevance | Source Stance | Primary anchor (full matrix path + page span) | First-batch role |
|---|---|---|---|---|
| `pm-portfolio-perspective.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.405-441 (R48 full reading) | What a portfolio is; the investor-level rationale for diversification; portfolio-process steps |
| `pm-return-and-risk-fundamentals.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.442-475 (R49 early half) | Return measures (HPR, average, geometric); risk measures (variance, downside); asymmetric distributions |
| `pm-diversification-and-correlation.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.460-500 (R49 mid) | Covariance, correlation, naive vs Markowitz diversification |
| `pm-efficient-frontier.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.490-519 (R49 late) | Mean-variance optimization geometry; minimum-variance portfolio; efficient frontier |
| `pm-capital-market-line.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.520-545 (R50 early) | Risk-free asset; tangency portfolio; CML geometry |
| `pm-capm-and-sml.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.540-565 (R50 mid) | CAPM single-factor pricing; SML axes; beta as systematic-risk price |
| `pm-beta-and-factor-exposure.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.536-572 (R50 beta, CAPM, and applications sections) | Single-factor beta intuition; systematic vs idiosyncratic decomposition (DEC-20 core slot) |

Supporting sources for the first batch are typically Pedersen Ch.1
(`primary-pedersen` matrix role, but on these cards used only as
`Supporting sources:` because `Source Stance: primary-cfa` constrains
non-CFA paths to the supporting slot). No first-batch card carries
Cochrane as supporting because Cochrane's framing is asset-pricing-theory
first, not L1-process first.

### Second batch (6 cards) — CFA-core process side, primary-cfa

Process / IPS / measurement / active-vs-passive / market-efficiency cards.
All carry `CFA Relevance: core` and `Source Stance: primary-cfa`.

| Card filename | CFA Relevance | Source Stance | Primary anchor (full matrix path + page span) | Notes |
|---|---|---|---|---|
| `pm-investment-policy-statement.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.5-25 (R51 IPS sections) | IPS L1-process per DEC-18: purpose, objectives, constraints. Wealth detail deferred to future-13. |
| `pm-allocation-process.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.20-40 (R51 strategic asset allocation) | Strategic vs tactical allocation; rebalancing trigger |
| `pm-rebalancing-mechanics.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.35-48 (R51 portfolio rebalancing) | Calendar vs threshold; transaction-cost tradeoff |
| `pm-performance-ratios-definitions.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.555-572 (R50 risk-adjusted performance) | Sharpe / Treynor / IR definitions per DEC-19. Attribution and GIPS deferred to future-15. |
| `pm-active-vs-passive-decision.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.420-441 (R48 active vs passive management section) | CFA-framing decision tree. Pedersen Ch.1 may appear as `supporting-only`. |
| `pm-market-efficiency-core.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.420-441 (R48 market-efficiency forms) | Weak / semi-strong / strong forms in CFA framing. Pedersen Ch.1 supporting only. Per AC-41 / DEC-17 boundary: Pedersen-primary efficient-markets framing lives in the extension batch as a separate card. |

### Third batch (6 cards) — CFA-core measurement and exposure, primary-cfa

These six cards extend the measurement and exposure vocabulary while
staying within CFA Vol.6 anchoring. Each carries `CFA Relevance: core`
and `Source Stance: primary-cfa`. Pedersen Ch.4 (Portfolio Construction
and Risk Management) may appear as `supporting-only` on tracking-error
and constraint cards.

| Card filename | CFA Relevance | Source Stance | Primary anchor (full matrix path + page span) | Notes |
|---|---|---|---|---|
| `pm-factor-models-intuition.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.560-572 (R50 multi-factor stepping stone) | Single-factor → multi-factor as core intuition (DEC-20 core slot). Cochrane multifactor card lives in the extension batch. |
| `pm-systematic-vs-idiosyncratic-risk.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.500-540 (R49 late + R50 early) | Variance decomposition; portfolio diversification limit |
| `pm-tracking-error-and-active-risk.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.560-572 (R50 active management vocabulary) | Active risk; tracking error; benchmark dependence. Generic VaR / stress / risk-metric depth deferred to 11_risk_management (closed v11). |
| `pm-risk-tolerance-and-objectives.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.5-25 (R51 investor objectives) | Return objective; risk objective; ability vs willingness |
| `pm-portfolio-constraints.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.10-35 (R51 liquidity, time horizon, taxes, regulations, unique) | Five constraint families. Wealth and institutional mandate detail deferred to future-13. |
| `pm-investor-types.md` | core | primary-cfa | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.6/pp.420-441 (R48 investors and their needs) | Retail / institutional spectrum at L1 depth. Wealth and institutional depth deferred to future-13. |

### Fourth batch (5 cards) — extension, primary-cochrane or primary-pedersen

These five cards carry `CFA Relevance: extension`. Two are
Cochrane-primary (asset-pricing theory); three are Pedersen-primary
(market efficiency and active management). Per DEC-16 / DEC-17, an
extension card MUST declare `primary-cochrane` or `primary-pedersen`; no
L1-core card may use them.

| Card filename | CFA Relevance | Source Stance | Primary anchor (full matrix path + chapter span) | Notes |
|---|---|---|---|---|
| `pm-multifactor-asset-pricing-intuition.md` | extension | primary-cochrane | `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf` Ch.5 (Mean-Variance Frontier and Beta Representations) + Ch.9 (Factor Pricing Models) | DEC-20 extension slot: APT and Fama-French intuition; multi-beta pricing geometry. Equity-factor implementation deferred to future-05. |
| `pm-stochastic-discount-factor-intuition.md` | extension | primary-cochrane | `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf` Ch.1 (Consumption-Based Pricing) + Ch.4 (The Discount Factor) | SDF intuition; existence theorem flavor; bridge from CAPM to general factor pricing. |
| `pm-efficient-markets-and-anomalies.md` | extension | primary-pedersen | `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf` Ch.1 (Efficiently Inefficient Markets) | DEC-17 extension slot: Pedersen efficiently-inefficient framing; anomalies as compensation for risk-bearing capacity. |
| `pm-active-management-and-alpha.md` | extension | primary-pedersen | `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf` Ch.2 (Evaluating Trading Strategies) + Ch.4 (Portfolio Construction and Risk Management) | Active management theory; alpha capacity; fund-flow / decreasing-returns-to-scale. |
| `pm-anomalies-and-cross-sectional-pricing.md` | extension | primary-pedersen | `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf` Pt.II (Equity Strategies, Ch.6-9) | Cross-sectional anomalies (value, momentum, quality, low-vol) at intuition level; Cochrane Ch.9 supporting. Deeper equity-factor implementation deferred to future-05. |

## Boundary discipline summary

Boundary deferrals enforced by the source-role map (and by AC-44 specialty
SKILL routing at promotion time):

- Greeks / vol references → 07 (already complete; cite `deriv-*` cards in
  `Repo touchpoints:`).
- CDS / CVA / XVA references → 06 (already complete; cite `fi-*` cards).
- Hybrid-security references → 08 (already complete; cite `cb-*` cards).
- Equity-factor implementation, security-level factor models → future-05.
- VaR / stress / generic risk metrics → 11_risk_management (closed v11).
- Wealth IPS detail (private wealth, institutional mandates) → future-13.
- Performance attribution / GIPS → future-15.

## Explicit Cochrane / Pedersen un-cited-part deferrals

The 09 vertical's 24 cards cite Cochrane Part I (asset-pricing theory,
Ch.1-9, pp.3-183) and Pedersen Parts I-II (active investment + equity
strategies, Ch.1-9, pp.3-164). The un-cited remainder of each book is
explicitly deferred to other subcorpora (or to a future 09 extension)
per the closure-integrity discipline:

### Cochrane (2005) un-cited parts

| Part | Chapters | Topic | Deferral target |
|------|----------|-------|------------------|
| Pt.II | Ch.10-15 | Estimating and evaluating asset pricing models (GMM, time-series tests, cross-sectional regressions, Fama-MacBeth procedure) | **future-01** Quantitative Methods — empirical-econometrics methods belong in QM, not PM. |
| Pt.III | Ch.18-20 | Bonds and the term structure of asset pricing (affine models, log-linear approximations, expectations hypothesis tests) | **future-06** Fixed Income & Credit — term-structure modeling extends the existing 06 short-rate / HJM cards. |
| Pt.IV | Ch.21+ | Equity premium and open topics (consumption-CAPM puzzles, habit / long-run-risk / disaster models, ICAPM extensions) | **future-09-extension** — a future plan may add a 4th-batch extension on equity-premium puzzles; outside the current portfolio-management extension boundary. |

These deferrals are documented HERE rather than in individual 09 card
frontmatter because they apply across the Cochrane anchor as a whole, not
to any single card.

### Pedersen (2015) un-cited parts

| Part | Chapters | Topic | Deferral target |
|------|----------|-------|------------------|
| Pt.III | Ch.10-12 (or per Pedersen's actual Pt.III scope) | Asset-allocation strategies (institutional mandates, long-horizon allocation, currency overlays) | **future-13** Wealth & Institutional — institutional-mandate allocation is the 13 vertical's natural home; alternatively **future-09-extension** if the user opens a 09 4th-batch extension. |
| Pt.IV | Macro / global strategies (global-macro discretionary, systematic macro, currency strategies) | Pedersen's macro chapters | **future-13** or **future-09-extension** — macro strategies sit at the intersection of wealth/institutional and active-management; resolution deferred to whichever vertical opens first. |

Pedersen has Parts I-IV only (no Part V, despite an earlier draft's miscount). Parts I and II are cited by 09 cards as documented in the per-card table above.

These boundary deferrals do NOT trigger SCOPE-002 (map→card dangling
rows) because they are explicit out-of-scope notes, not per-card map rows.
The SCOPE-001/002 diagnostics validate only the per-card
table above.

## Summary counts

- 19 CFA-core cards (`Source Stance: primary-cfa`) — first batch (7) + second batch (6) + third batch (6).
- 5 extension cards — two `primary-cochrane`, three `primary-pedersen`.
- Total: 24 (DEC-15 target). Lower-band fallback at 22 cards drops two of
  the third-batch process cards (`pm-investor-types`, `pm-tracking-error-and-active-risk`)
  if first-batch Codex calibration recommends consolidation.
