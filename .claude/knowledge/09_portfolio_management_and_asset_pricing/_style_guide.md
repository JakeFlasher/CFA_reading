# Portfolio Management & Asset Pricing Card Style Guide

Extends: ../_style_guide_common.md

This guide is the per-topic authoring standard for
`.claude/knowledge/09_portfolio_management_and_asset_pricing/*.md`.
Cross-cutting rules (rigor density, ASCII diagram complexity, citation
density, prohibited patterns) live in the shared guide referenced
above. This file carries 09-specific additions:

- the SYMBOLIC-FORMULAS-ONLY policy (algebra allowed; arithmetic
  forbidden) per Critical Rule 1;
- the PROHIBITED-PATTERNS list specific to portfolio management
  (CAPM plug-in, portfolio-variance numeric tables, sample-covariance
  worked examples, Sharpe / Treynor / IR plug-ins, "investor A/B with
  60/40 weights" prose);
- the SOURCE-ROLE-POLICY governing which 09 cards may use which
  primary anchor;
- the BOUNDARY-DISCIPLINE specifying which content belongs in 09 vs
  in adjacent existing-or-future subcorpora;
- the DIAGRAM-INTERPRETATION rules (axes labeled symbolically; no
  implied numeric slopes; tangency portfolios noted as concept rather
  than point estimate);
- positive / negative exemplars (populated as cards land; empty as of
  Round 3).

## Topic-specific additions

### SYMBOLIC-FORMULAS-ONLY policy

Symbolic algebra is allowed and encouraged. The CAPM equation
`E(R_i) = R_f + β_i · [E(R_m) - R_f]` may appear in any card. The
risk-aversion utility `U = E(R) - 0.5 · A · σ²` may appear. The
mean-variance optimization `min w'Σw subject to w'μ = R̄` may appear.
The Sharpe ratio `S = (R̄ - R_f) / σ`, Treynor ratio `T = (R̄ - R_f) / β`,
and Information Ratio `IR = α / σ_ε` are symbolic-form definitions.

Plug-and-chug arithmetic is forbidden per the shared guide's Prohibited
Patterns section and Critical Rule 1 in `CLAUDE.md`. The 09 style guide
specifies the prohibited patterns concretely below.

Rule ID: RULE-09-SYMBOLIC-FORMULAS

### PROHIBITED-PATTERNS list

09 cards MUST NOT contain any of the following patterns. Each pattern
is rejected by NUM-001 / NUM-002 (when arithmetic is detected) or by
manual review at AC-39 / AC-40 / AC-41 / AC-42 / AC-48 closure.

- **CAPM expected-return plug-in.** "Given β = 1.2, R_f = 3%,
  E[R_m] = 8%, compute E[R_i] = 3% + 1.2 × (8% - 3%) = 9%." Symbolic
  formula yes; numeric plug-in no.
- **Portfolio-variance numeric table.** "Consider assets A and B with
  variances 0.04 and 0.09, covariance 0.012. The 60/40 portfolio has
  variance = 0.6² × 0.04 + 0.4² × 0.09 + 2 × 0.6 × 0.4 × 0.012 =
  0.034." Symbolic formula yes; numeric instantiation no.
- **Sample-covariance worked examples.** "Stock returns over 5 months
  are 2%, 5%, -1%, 3%, 4%; sample mean = 2.6%; sample variance = ..."
  Sample-stat treatment defers to future-01 quantitative methods.
- **Sharpe / Treynor / IR plug-ins.** "Portfolio P has return 12%,
  volatility 15%, R_f = 3%; Sharpe = (12% - 3%) / 15% = 0.6." Symbolic
  yes; numeric plug-in no.
- **"Investor A / Investor B with 60/40 weights" prose.** "Suppose
  Investor A holds 60% in stocks and 40% in bonds; Investor B holds
  80% / 20%; compute their respective expected returns..." Investor
  scenarios as plug-in vehicles are forbidden; describe the framework
  symbolically without specific weight pairs.
- **Worked Markowitz optimization.** "Solving min w'Σw subject to
  w'μ = R̄ for the example above yields w* = (0.45, 0.35, 0.20)."
  The optimization framework is in scope; specific solutions are not.
- **Numeric back-tested performance examples.** "Strategy X returned
  9.2% per year vs benchmark Y returning 7.5% over 2010-2020; alpha
  = 1.7%." Backtest specifics are not in scope; the alpha framework
  is.

Rule ID: RULE-09-PROHIBITED-PATTERNS

### SOURCE-ROLE-POLICY

Per AC-35 and DEC-16 / DEC-17 / DEC-20:

- **CFA Vol.6 is the default primary anchor for L1-core cards.** Every
  CFA-core 09 card declares `Source Stance: primary-cfa` and cites
  `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf`
  with the AC-2.1 `Vol.6/pp.<P-Q>` qualifier. R48 covers
  pp.405-441 (Portfolio Management Overview); R49 covers pp.442-519
  (Risk and Return Pt.I); R50 covers pp.520-572 (Risk and Return
  Pt.II); R51 covers pp.5-48 in a separate Vol.6 publisher-pagination
  sequence (Basics of Portfolio Planning).

- **Cochrane is primary only for asset-pricing-theory extension cards.**
  An extension card with `CFA Relevance: extension` may declare
  `Source Stance: primary-cochrane` and cite
  `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf`
  with chapter-span citations. Cochrane is forbidden as a primary
  anchor on CFA-core cards (per DEC-16 RESOLVED).

- **Pedersen is primary only for market-efficiency / active-management
  extension cards.** An extension card with
  `CFA Relevance: extension` may declare
  `Source Stance: primary-pedersen` and cite
  `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf`.
  Pedersen is forbidden as a primary anchor on CFA-core cards (per
  DEC-17 RESOLVED). Pedersen Ch.1 / Ch.4 may appear as
  `Supporting sources:` on CFA-core cards.

- **`supporting-only` Source Stance** is reserved for cards whose
  declared Primary raw source is one of the three above, but where a
  particular cited row is intentionally restricted to a supporting
  slot.

Rule ID: RULE-09-SOURCE-ROLE-POLICY

### BOUNDARY-DISCIPLINE

Cross-subcorpus boundary placement (extending v2 DEC-12). Each rule
specifies where 09 stops and which existing or future subcorpus
picks up. The rule is enforced by per-card `Out of scope:` declarations
and by the AC-44 specialty SKILL routing.

- **Greeks / volatility surface / Monte Carlo → existing 07.** A 09
  card discussing portfolio hedging via options does NOT include
  Greeks-decomposition, vol-surface anatomy, or simulation-based
  pricing content. Cite `deriv-greeks-overview.md`,
  `deriv-vol-surface-anatomy.md`, `deriv-monte-carlo-pricing.md` as
  `Repo touchpoints:`.

- **CDS / CVA / XVA / counterparty risk → existing 06.** A 09 card
  discussing fixed-income portfolio construction does NOT cover CDS
  mechanics, CVA / DVA / FVA accounting, or collateral / CSA
  agreements. Cite `fi-cds-basics.md`, `fi-counterparty-risk-cva.md`,
  `fi-credit-spread-machinery.md` as `Repo touchpoints:`.

- **Hybrid securities (convertibles) → existing 08.** A 09 card
  discussing portfolio inclusion of convertible bonds does NOT cover
  conversion-feature mechanics, embedded-option valuation, or the
  bond-floor / parity geometry. Cite
  `cb-payoff-decomposition-bond-plus-call.md`,
  `cb-investor-clientele.md`, `cb-issuer-motives.md` as
  `Repo touchpoints:`.

- **Equity-factor implementation, security-level factor models →
  future-05.** 09 covers factor-exposure intuition
  (`pm-beta-and-factor-exposure.md`) and multifactor-pricing theory
  (`pm-multifactor-asset-pricing-intuition.md`) but not security-level
  Fama-French regression, value / momentum / quality scoring at the
  security level, or quantitative-equity backtest construction.

- **VaR / stress / generic risk metrics → 11_risk_management (closed v11).** 09 covers
  active risk and tracking error at the L1-process vocabulary level
  (per DEC-19); deeper VaR (parametric, historical, Monte Carlo),
  expected shortfall, and stress-test framework belong in 11_risk_management (closed v11).

- **Wealth IPS detail (private wealth, institutional mandates) →
  future-13.** 09 covers IPS at the L1-process level (purpose,
  objectives, the five constraint families, retail / institutional
  spectrum at L1 depth). Private-wealth lifecycle planning, defined-
  benefit asset-liability management, endowment / foundation mandate
  detail, and behavioral-finance integration with IPS belong in
  future-13.

- **Performance attribution / GIPS → future-15.** 09 covers Sharpe /
  Treynor / Information Ratio definitions only (per DEC-19); Brinson
  attribution, multi-period attribution, GIPS compliance framework
  belong in future-15.

- **Sample-stat estimation / hypothesis testing → future-01.** 09
  cards may use return-and-risk vocabulary at L1 depth. Estimator
  bias / consistency, sampling distributions, hypothesis testing for
  alpha, Bayesian portfolio inference belong in future-01.

Rule ID: RULE-09-BOUNDARY-DISCIPLINE

### DIAGRAM-INTERPRETATION rules

The 6 ASCII primitives in `_diagram_primitives.md` enforce:

- **Axes are labeled symbolically.** `E[R]` and `sigma` for
  efficient-frontier / CML / SML axes; `beta` for SML horizontal
  axis. Numbers like `12%` or `0.6` do not appear on axes.
- **No implied numeric slopes.** SML slope is the market risk
  premium `E[R_m] - R_f` symbolically; not "0.05" or "5%". CML slope
  is the maximum Sharpe ratio symbolically.
- **Tangency portfolios noted as concept, not point estimate.** The
  CML's tangency M is described as "the market portfolio (per
  CAPM-equilibrium derivation)"; not "a portfolio with σ = 18% and
  E[R] = 11%."
- **Beta tick marks are illustrative landmarks**, not specific
  values. SML horizontal axis shows `0`, `0.5`, `1.0`, `1.5`, `2.0`
  as conceptual reference points (β = 1 is the market; β = 0 is the
  risk-free; β > 1 is more volatile than market).
- **Stacked decompositions (factor-exposure-ladder, allocation-
  waterfall) communicate proportionality, not specific weights.**
  Rung heights in factor-exposure-ladder are not drawn to scale; the
  number of rungs and their labels carry the information.

Rule ID: RULE-09-DIAGRAM-INTERPRETATION

### CFA Relevance hint guidance for 09

The shared frontmatter field `CFA Relevance:` accepts `core`,
`adjacent`, or `extension`. For 09 cards:

- `core`: cards anchored on CFA L1 Vol.6 R48-R51. Required Source
  Stance is `primary-cfa`. The card MUST cite the combined CFA L1 PDF
  with the `Vol.6/pp.<P-Q>` qualifier (per AC-2.1 / CITE-005). FM004
  enforces this.
- `extension`: cards anchored on Cochrane (asset-pricing theory) or
  Pedersen (market efficiency / active management). Source Stance is
  `primary-cochrane` or `primary-pedersen`. These cards extend beyond
  CFA L1 mechanics into theory or active-management territory.
- `adjacent`: rarely used in 09; reserve for cards that explicitly
  bridge into 06 / 07 / 11 / 13 framing (rare; most 09 cards are
  either core or extension).

The frontmatter linter enforces (via FM004) that every
`CFA Relevance: core` card cites either the combined CFA L1 PDF or
carries a `LOS:` field. 09 authors default to citing CFA Vol.6.

## Positive Exemplar

(empty as of Round 3 — populated when AC-39 first-batch cards land.
The proven 06 / 07 / 08 exemplar pattern names two cards: one
math-heavy reference and one process-heavy reference. Once 09's
first batch is calibrated, the exemplars selected here should mirror
that pattern: a CAPM / SML / efficient-frontier card as the math
anchor, and an IPS / allocation card as the process anchor.)

## Negative Exemplar

(empty as of Round 3 — populated when AC-39 first-batch cards or the
AC-40 Codex calibration round surface fixable failure modes. The 06 /
07 / 08 exemplar pattern names cards whose Round-0 drafts had
overstatements that Codex flagged; the analogous 09 entries appear
here once such drafts exist.)
