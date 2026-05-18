# Finance Corpus Navigator

This file is the raw-source companion to `.claude/knowledge/INDEX.md`.
Use it when a task needs direct source selection rather than distilled
cards.

## Fast Source Selection

| Question type | Start with | Escalate to |
|---|---|---|
| CFA topic map, curriculum framing, exam-style synthesis | `cfa_l1_2022`, `cfa_l2_2023`, `cfa_l3_2022` | CFA Institute web pages for current topic weights and program changes |
| Accounting quality, residual income, earnings analysis | `penman_fsa_security_valuation_5e` | IFRS Foundation / FASB pages for current standards |
| Equity valuation, DCF, multiples, terminal value | `damodaran_investment_valuation_4e` | Damodaran data pages for current ERP, country risk, and multiples |
| Rates, duration, convexity, term structure | `brigo_mercurio_interest_rate_models`, CFA curriculum | Treasury/FRED yield data if the task needs market rates |
| Credit risk, default intensity, CVA/FVA | `lando_credit_risk_modeling`, `crepey_bielecki_brigo_counterparty_risk` | BIS/BCBS pages for current capital/risk-rule language |
| Options, futures, swaps, Greeks, Monte Carlo | `hull_options_futures_derivatives`, `glasserman_monte_carlo_financial_engineering` | Exchange/OCC/ISDA pages for current contract or documentation facts |
| Factor investing, SDF, active management | `cochrane_asset_pricing_2005`, `pedersen_efficiently_inefficient` | Academic papers or current index-provider methodology pages |
| VaR, expected shortfall, stress testing, tail risk | `mcneil_frey_embrechts_qrm` | Basel market-risk pages for current expected shortfall framework |
| Behavioral finance, belief errors, limits to arbitrage | `shleifer_inefficient_markets`, `gennaioli_shleifer_crisis_beliefs` | Current market episodes or academic papers if requested |
| Convertible bonds, hybrids, arbitrage, China CB practice | `calamos_convertible_arbitrage`, `despiegeler_hybrid_securities`, `maitland_convertible_securities_2022`, China CB sources | Exchange/company filings and current market data for live examples |

## Path-Independence Rule

Knowledge cards and future graph artifacts should cite `source_id`s from
`sources.yaml`. If a book is renamed or moved, edit `sources.yaml` only.

## Citation Discipline

For user-facing research:

- Use cards for orientation.
- Open raw local sources for page-level evidence.
- Browse for current facts, standards, market data, regulations, and
  CFA Program changes.
- State clearly when a conclusion is an inference that combines sources.
