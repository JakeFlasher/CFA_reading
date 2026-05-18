# Local Citation Index

First pass generated: 2026-05-03.

This index records page-level anchors found in the local corpus with
`scripts/kb/search_sources.py`. It is a starting point for local
evidence, not a substitute for opening the raw source when a user needs
precise formulas, exhibits, examples, or legal/standards language.

Page numbers are PDF page numbers emitted by `pdftotext`, not
necessarily printed book page numbers.

## How To Refresh

Examples:

```bash
python3 scripts/kb/search_sources.py --root . --source-id damodaran_investment_valuation_4e --query 'terminal value' --page-min 80
python3 scripts/kb/search_sources.py --root . --source-id penman_fsa_security_valuation_5e --query 'residual income' --page-min 100
python3 scripts/kb/search_sources.py --root . --source-id cfa_l2_2023 --query 'rolling-window backtesting' --page-min 1800
```

## Card Anchors

### CFA Program Map

- `cfa_l1_2022` p. 1831 - Corporate Issuers learning outcomes identify capital allocation, NPV, and IRR as Level I material.
- `cfa_l2_2023` p. 2799 - Level II portfolio content includes rolling-window backtesting in factor-allocation strategy evaluation.
- `cfa_l3_2022` p. 148 - Level III behavioral/portfolio content links investment policy statements to disciplined asset allocation.

### Ethics And Professional Standards

- Local exact Standards text should be checked directly in the CFA curriculum PDFs for exam-style cases.
- For current governing text, use `cfa_code_standards_2024` in `references/web_sources.md`.

### Quantitative Methods

- `glasserman_monte_carlo_financial_engineering` p. 31 - Monte Carlo principles are introduced as a formal simulation-estimation framework.
- `glasserman_monte_carlo_financial_engineering` p. 33 - Monte Carlo pricing is tied to derivative-pricing theory and replication/no-arbitrage logic.
- `cfa_l2_2023` p. 2254 - The Level II backtesting reading explicitly covers survivorship bias, look-ahead bias, data snooping, and historical scenario analysis.

### Economics For Valuation

- `cochrane_asset_pricing_2005` p. 68 - Stochastic discount factor is presented through contingent-claims/state-pricing logic.
- `cochrane_asset_pricing_2005` p. 69 - The pricing equation is expressed as expected discounted payoff, supporting SDF-based valuation.
- `damodaran_investment_valuation_4e` p. 268 - Required return/equity premium estimation is connected to discounted terminal value.

### Financial Reporting Analysis

- `penman_fsa_security_valuation_5e` p. 172 - Residual income valuation links intrinsic premium over book value to present value of future residual income.
- `penman_fsa_security_valuation_5e` p. 187 - Residual income and discounted cash flow are reconciled in a value-added example.
- `penman_fsa_security_valuation_5e` p. 188 - Return on investment and growth in investment are identified as residual-income value drivers.

### Corporate Issuers

- `cfa_l1_2022` p. 1392 - Cash conversion cycle is described as the time from operating cash outflow to operating cash inflow.
- `cfa_l1_2022` p. 1837 - NPV and IRR are presented as core capital-investment decision criteria.
- `damodaran_investment_valuation_4e` p. 102 - ROIC is positioned as a return measure comparable to cost of capital.
- `damodaran_investment_valuation_4e` p. 279 - Cost of capital is built from the cost of equity, cost of debt, and market-value weights.

### Equity Valuation

- `damodaran_investment_valuation_4e` p. 279 - WACC mechanics and source-of-capital weighting support cost-of-capital analysis.
- `damodaran_investment_valuation_4e` p. 361 - Terminal-value tax-rate assumptions should use a perpetuity-appropriate marginal tax rate.
- `damodaran_investment_valuation_4e` p. 362 - FCFF and terminal value are shown together in firm-value calculation.

### Fixed Income

- `brigo_mercurio_interest_rate_models` p. 180 - Swaption examples depend on maturity and underlying swap tenor/duration structure.
- For CFA-style duration/convexity formulas, search `cfa_l1_2022` and `cfa_l2_2023` directly because the Brigo/Mercurio source is more model-oriented.

### Credit Risk And XVA

- `lando_credit_risk_modeling` p. 140 - Credit pricing depends materially on which recovery-rate assumption is held constant.
- `lando_credit_risk_modeling` p. 158 - Default intensity and recovery rate are identified as key model components.
- `crepey_bielecki_brigo_counterparty_risk` p. 42 - CVA is introduced as a pricing adjustment computed under the pricing measure.

### Derivatives

- `hull_options_futures_derivatives` p. 247 - Put-call parity is presented as the central relationship between European calls, puts, and the underlying.
- `hull_options_futures_derivatives` p. 255 - Hull derives put-call parity for European put/call options with common strike and maturity.
- `hull_options_futures_derivatives` p. 288 - Binomial option pricing is connected to the Black-Scholes-Merton limit.

### Portfolio And Asset Pricing

- `cochrane_asset_pricing_2005` p. 68 - Contingent-claims framing supports SDF asset-pricing logic.
- `pedersen_efficiently_inefficient` p. 22 - The book frames real markets through the idea of efficient inefficiency.
- `pedersen_efficiently_inefficient` p. 23 - Successful active trading is tied to discipline, capital, skill, and infrastructure.

### Investment Policy And Client Constraints

- `cfa_l3_2022` p. 148 - Investment policy statements are linked to disciplined decision-making and appropriate asset allocation.
- `cfa_l3_2022` p. 152 - Self-control bias is discussed as deviation from long-term goals and IPS strategy.
- `cfa_l3_2022` p. 158 - Behavioral bias diagnosis is tied to creating an appropriate IPS and behaviorally modified allocation.

### Performance, Backtesting, And Manager Selection

- `cfa_l2_2023` p. 2799 - Rolling-window backtesting is tested through a factor-allocation strategy example.
- `cfa_l2_2023` p. 2801 - Rolling-window procedure is connected to assessing factor allocation in a risk-parity strategy.
- `cfa_l2_2023` p. 2254 - Common backtesting problems include survivorship bias, look-ahead bias, and data snooping.

### Risk Management

- `mcneil_frey_embrechts_qrm` p. 46 - Expected shortfall is described as expected loss conditional on loss exceeding VaR.
- `mcneil_frey_embrechts_qrm` p. 63 - Risk measures are introduced from loss distributions, especially VaR and expected shortfall.
- `mcneil_frey_embrechts_qrm` p. 90 - Expected shortfall is formally defined and compared with VaR.

### Behavioral Finance

- `shleifer_inefficient_markets` p. 22 - Behavioral finance is framed around risky and therefore limited real-world arbitrage.
- `cfa_l3_2022` p. 126 - Familiarity bias can narrow the investment opportunity set and reduce diversification.

### Alternative Investments And Private Markets

- `cfa_l3_2022` p. 126 - CFA Level III behavioral material notes that investors may fail to consider alternative investments when appropriate.
- `cfa_l3_2022` p. 225 - Alternative-investment expertise is treated as a distinct investment-committee competency.
- Current private-fund structure and investor-risk warnings should be checked in `sec_private_fund_2024`, `sec_private_fund_adviser_overview`, and `finra_alternative_products`.

### Convertible Securities

- `calamos_convertible_arbitrage` p. 43 - Put features can provide a bond floor and reduce downside equity risk.
- `despiegeler_hybrid_securities` p. 42 - Convertible payoff is defined using face value, stock price, and conversion ratio.
- `despiegeler_hybrid_securities` p. 39 - Change-of-control features can alter the conversion ratio via ratchet-like terms.
- `koziol_convertible_bonds_strategic_investors` p. 40 - Convertible valuation is linked to straight-bond value and option-like conversion value.
