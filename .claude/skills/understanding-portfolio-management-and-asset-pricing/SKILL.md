---
name: understanding-portfolio-management-and-asset-pricing
description: Routes portfolio-management, asset-pricing, and active-management questions to the distilled cards under .claude/knowledge/09_portfolio_management_and_asset_pricing/. Use when tasks mention portfolio perspective, return and risk fundamentals, diversification, correlation, efficient frontier, capital market line, CAPM, security market line, beta, factor exposure, factor models, systematic vs idiosyncratic risk, tracking error, active risk, investment policy statement, IPS, asset allocation, strategic vs tactical allocation, rebalancing, performance ratios, Sharpe ratio, Treynor ratio, Information ratio, active vs passive, market efficiency forms (weak/semi-strong/strong), risk tolerance, portfolio constraints LLTTU, investor types (retail/institutional/pension/endowment/foundation/insurance/sovereign-wealth), multifactor asset pricing, stochastic discount factor, SDF, Cochrane asset-pricing-theory framing, Pedersen efficiently-inefficient framing, alpha, anomalies (value/momentum/quality/low-volatility/size), or anything under .claude/knowledge/09_portfolio_management_and_asset_pricing/. Forbids EPUB citations (DEC-2 EPUB-blacklist) and worked numerical examples (Critical Rule 1). The CFA-core deliverables anchor on CFA L1 Vol.6 Readings 48-51; the extension cards anchor on Cochrane (asset-pricing theory) and Pedersen (active management / market efficiency).
---

# Understanding Portfolio Management and Asset Pricing

This skill owns every question about portfolio theory, asset
pricing, active vs passive management, market efficiency, and the
construction of the IPS-driven portfolio process. It is the
fourth complete vertical in the CFA Quick-Read Series alongside
06 (Fixed Income & Credit), 07 (Derivatives & Volatility), and
08 (Convertible Bonds).

The 09 surface decomposes 24 cards into 19 CFA-core cards
anchored on CFA L1 Vol.6 (Readings 48-51) and 5 extension cards
anchored on Cochrane (asset-pricing theory) and Pedersen
(efficient markets / active management). The CFA-core cards
cover the L1-process surface (IPS, allocation, rebalancing,
performance ratio definitions, active-vs-passive framing,
market efficiency forms) plus the L1-anchored asset-pricing
surface (return / risk fundamentals, diversification, efficient
frontier, CML, CAPM, SML, beta, factor-models intuition,
systematic vs idiosyncratic decomposition, tracking error). The
extension cards add the multifactor pricing structure and the
SDF interpretation (Cochrane), and the efficiently-inefficient
framing of active management with anomaly compensation
(Pedersen).

## Cards (read in this order for unfamiliar tasks)

24 cards across four dependency-clean batches. Read in
dependency order; the prerequisite DAG lives in
[`_dependency_order.md`](../../knowledge/09_portfolio_management_and_asset_pricing/_dependency_order.md).

### First batch (Round 4 — return / risk fundamentals + CAPM + SML)

1. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-perspective.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-perspective.md) — what a portfolio is from the investor perspective; portfolio-process loop
2. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-return-and-risk-fundamentals.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-return-and-risk-fundamentals.md) — return measures (HPR, arithmetic, geometric); variance / semi-variance
3. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-diversification-and-correlation.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-diversification-and-correlation.md) — covariance and correlation as the inputs to portfolio variance
4. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-frontier.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-frontier.md) — mean-variance optimization geometry; minimum-variance portfolio
5. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capital-market-line.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-capital-market-line.md) — risk-free asset; tangency portfolio; CML
6. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capm-and-sml.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-capm-and-sml.md) — CAPM single-factor pricing; SML
7. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-beta-and-factor-exposure.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-beta-and-factor-exposure.md) — single-factor beta; systematic / idiosyncratic decomposition

### Second batch (Round 5 — process side: IPS, allocation, performance, market efficiency)

8. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investment-policy-statement.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-investment-policy-statement.md) — IPS purpose; four-pillar structure; downstream allocation discipline
9. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-allocation-process.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-allocation-process.md) — strategic vs tactical asset allocation; band tolerance
10. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-rebalancing-mechanics.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-rebalancing-mechanics.md) — calendar vs threshold trigger; transaction-cost / tracking-risk tradeoff
11. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-performance-ratios-definitions.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-performance-ratios-definitions.md) — Sharpe, Treynor, Information Ratio symbolic definitions
12. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-active-vs-passive-decision.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-active-vs-passive-decision.md) — choice rule; active hurdle; efficiency premise
13. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-market-efficiency-core.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-market-efficiency-core.md) — weak / semi-strong / strong forms of efficiency

### Third batch (Round 5 — measurement and exposure deepening)

14. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-factor-models-intuition.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-factor-models-intuition.md) — single-factor → multifactor stepping stone (DEC-20 core slot)
15. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-systematic-vs-idiosyncratic-risk.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-systematic-vs-idiosyncratic-risk.md) — variance decomposition; `1/N` diversification limit
16. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-tracking-error-and-active-risk.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-tracking-error-and-active-risk.md) — active return + tracking error; allocation / selection split
17. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-risk-tolerance-and-objectives.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-risk-tolerance-and-objectives.md) — return / risk objectives; ability vs willingness
18. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-constraints.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-constraints.md) — five LLTTU constraint families; `W_IPS`
19. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investor-types.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-investor-types.md) — retail / institutional spectrum; per-type IPS profiles

### Fourth batch (Round 5 — extension cards on Cochrane and Pedersen)

20. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-multifactor-asset-pricing-intuition.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-multifactor-asset-pricing-intuition.md) — Cochrane multifactor pricing; expected-return-beta representation; APT / ICAPM derivation paths
21. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-stochastic-discount-factor-intuition.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-stochastic-discount-factor-intuition.md) — Cochrane SDF as the unifying object; basic pricing equation; existence under no-arbitrage
22. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-markets-and-anomalies.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-markets-and-anomalies.md) — Pedersen efficiently-inefficient equilibrium framing
23. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-active-management-and-alpha.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-active-management-and-alpha.md) — Pedersen active-manager evaluation; capacity discipline; factor-adjusted alpha
24. [`.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-anomalies-and-cross-sectional-pricing.md`](../../knowledge/09_portfolio_management_and_asset_pricing/pm-anomalies-and-cross-sectional-pricing.md) — Pedersen survey of value / momentum / quality / low-vol / size anomalies; rational-vs-behavioral interpretation

## Boundary discipline (route to neighboring subcorpora)

These boundaries are enforced by the per-card `Out of scope:`
declarations and by the v3 plan's Cross-Link-Hub-Authoring
synthesis. Cite the target card via `Repo touchpoints:` rather
than duplicating its content.

- **Equity-factor implementation, security-level factor models →
  future-05.** 09 covers factor-exposure intuition
  (`pm-beta-and-factor-exposure.md`,
  `pm-factor-models-intuition.md`) and multifactor-pricing theory
  (`pm-multifactor-asset-pricing-intuition.md`,
  `pm-anomalies-and-cross-sectional-pricing.md`) but not
  security-level Fama-French regression or value / momentum
  scoring at the security level.
- **CDS / CVA / XVA / counterparty risk → existing 06.** A 09
  card discussing fixed-income portfolio construction routes to
  `fi-cds-basics.md`, `fi-counterparty-risk-cva.md`,
  `fi-credit-spread-machinery.md` rather than duplicating.
- **Greeks / volatility surface / Monte Carlo → existing 07.** A
  09 card discussing portfolio hedging via options routes to
  `deriv-greeks-overview.md`, `deriv-vol-surface-anatomy.md`,
  `deriv-monte-carlo-pricing.md`.
- **Hybrid securities (convertibles) → existing 08.** A 09 card
  discussing portfolio inclusion of convertibles routes to
  `cb-payoff-decomposition-bond-plus-call.md`,
  `cb-investor-clientele.md`, `cb-issuer-motives.md`.
- **VaR / stress / generic risk metrics → subcorpus 11 (Risk Management, v11 closed).** 09 covers
  active risk and tracking error at the L1-process vocabulary
  level only; deeper VaR / expected-shortfall / stress-test
  framework belongs to subcorpus 11 (Risk Management, v11 closed).
- **Wealth IPS detail (private wealth, institutional mandates) →
  future-13.** 09 covers IPS at the L1-process level only;
  private-wealth lifecycle planning, defined-benefit ALM,
  endowment / foundation mandate detail, and behavioral-finance
  integration with IPS belong to future-13.
- **Performance attribution / GIPS → future-15.** 09 covers
  Sharpe / Treynor / IR definitions only (per DEC-19); Brinson
  attribution, multi-period attribution, and GIPS compliance
  framework belong to future-15.
- **Sample-stat estimation / hypothesis testing → future-01.** 09
  cards may use return-and-risk vocabulary at L1 depth;
  estimator bias / consistency, sampling distributions,
  hypothesis testing for alpha, Bayesian portfolio inference
  belong to future-01.
- **Behavioral-finance overlays → future-10.** 09 references
  but does not develop loss-aversion, mental-accounting, herding,
  or sentiment-based mispricing accounts.

## Style and rule references

- [`.claude/knowledge/09_portfolio_management_and_asset_pricing/_style_guide.md`](../../knowledge/09_portfolio_management_and_asset_pricing/_style_guide.md) — per-topic authoring standard (extends shared)
- [`.claude/knowledge/09_portfolio_management_and_asset_pricing/_dependency_order.md`](../../knowledge/09_portfolio_management_and_asset_pricing/_dependency_order.md) — prerequisite DAG (24-card graph)
- [`.claude/knowledge/09_portfolio_management_and_asset_pricing/_diagram_primitives.md`](../../knowledge/09_portfolio_management_and_asset_pricing/_diagram_primitives.md) — six named ASCII primitives (efficient-frontier, capital-market-line, security-market-line, factor-exposure-ladder, allocation-waterfall, active-passive-decision-tree)
- [`.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md`](../../knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md) — per-card primary anchor and Source Stance
- [`.claude/knowledge/_style_guide_common.md`](../../knowledge/_style_guide_common.md) — shared cross-cutting rules
- [`CLAUDE.md`](../../../CLAUDE.md) Critical Rules 1-6 (no numerical examples, citations required, ASCII diagrams, OK/GOOD-rated PDFs only, EPUB blacklist, no invented proofs)

## Source matrix

The authorized 09 sources are recorded in
[`_corpus_planning/05_source_matrix.md`](../../../_corpus_planning/05_source_matrix.md):

- CFA L1 combined PDF Vol.6 (primary core anchor; subcorpora cell extended in Round 0 from `06,07,08` to `06,07,08,09`)
- `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf` (audited GOOD; primary anchor for asset-pricing-theory extension cards only — DEC-16)
- `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf` (audited GOOD; primary anchor for efficient-markets / active-management extension cards only — DEC-17)

Per AC-34, these rows' `subcorpora` cells include `09`. Cards
under 09 are authorized to cite them; CITE-012 enforces this
in defense-in-depth. Cochrane and Pedersen are forbidden as
primary anchors on CFA-core cards (DEC-16 / DEC-17), and a
Cochrane / Pedersen primary on a card declaring
`CFA Relevance: core` fails AC-41 review.

## Cite consulted files

Every reply that draws on the KB ends with a `## Knowledge
Consulted` section listing the cards or raw sources actually
read. If no KB consultation was needed, write `## Knowledge
Consulted` `N/A — task not KB-relevant this round`.
