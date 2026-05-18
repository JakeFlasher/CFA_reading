---
Use when: estimating the cost of equity for a specific firm at the L1 process depth — what inputs CAPM requires, how the riskless rate, beta, and equity risk premium are sourced, and how bottom-up beta is constructed when the firm's history does not represent its forward-looking business mix
Primary raw source: 05_Equity/Damodaran_Investment_Valuation_4ed.pdf pp.279-332
Supporting sources:
  - 05_Equity/Damodaran_Investment_Valuation_4ed.pdf pp.246-278
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.4/pp.361-416
Repo touchpoints:
  - .claude/knowledge/05_equity/eq-discount-rate-and-required-return-foundations.md
  - .claude/knowledge/05_equity/eq-equity-risk-premium-intuition.md
  - .claude/knowledge/09_portfolio_management_and_asset_pricing/pm-beta-and-factor-exposure.md
  - .claude/knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md
  - .claude/knowledge/01_quantitative_methods/qm-regression-assumption-violations.md
  - .claude/knowledge/01_quantitative_methods/qm-influence-analysis-leverage.md
Out of scope: full multifactor cost-of-equity estimation (Fama-French / APT factor construction is in `eq-fama-french-construction-at-security-level.md`, an extension card; multifactor pricing intuition is upstream in 09 — `pm-multifactor-asset-pricing-intuition.md`); WACC weight-and-cost estimation depth (deferred to future-04 Corporate Finance); the OLS regression machinery that produces beta (the estimator itself is in `qm-multiple-linear-regression-foundations.md`; the assumption-violation diagnostics in `qm-regression-assumption-violations.md`; the per-observation leverage and influence diagnostics in `qm-influence-analysis-leverage.md`); private-firm illiquidity-adjusted cost of equity (covered in `eq-private-vs-public-equity-valuation-l1.md`)
Version family: Damodaran 2012 4ed; CFA 2022 L1
CFA Relevance: core
Source Stance: primary-damodaran
deliverable-ready: true
---

# Equity Cost of Capital Estimation

## Intuition

Estimating a firm's cost of equity is not a single calculation —
it is a sequence of input choices, each of which the analyst must
defend. CAPM says `r_e = Rf + beta · ERP`; that equation hides three
input questions: which riskless rate proxy to use, which beta
estimate to use, and which equity risk premium estimate to use. The
answers depend on the firm being valued, the cash-flow horizon
being discounted, and the analyst's mission. **Source:** Damodaran
(2012) Ch.8 pp.279-332.

The L1-process discipline is to make each input choice explicit and
internally consistent: match the riskless rate to the cash-flow
currency and tenor; use a beta that reflects the firm's forward-
looking business mix (top-down regression beta only when the firm
is stable, bottom-up beta otherwise); use an ERP that is consistent
with the riskless rate's currency and the analyst's historical-vs-
implied estimation choice. Failure to align these inputs produces a
cost of equity that is internally inconsistent — for example,
discounting USD cash flows with a USD riskless rate but pairing
with a global-historical-USD ERP estimated against a different
riskless-rate proxy. **Source:** Damodaran (2012) Ch.8 pp.279-332.

```
r_e = Rf + beta · ERP

  +-- Rf source -----+----- equity-claim cash-flow horizon
  |                  |      and currency match
  |                  |
  |  10-year govt   |  matched-tenor govt yield in CF currency
  |  (mature mkt)   |  (default-risk-free; CRP add-on if not)
  |
  +-- beta source ---+----- firm-specific risk exposure
  |                  |
  |  regression     |  history >= 5y; stable business
  |  bottom-up      |  segment-weighted; new firm or
  |                  |  changing-mix firm
  |  factor-implied |  multifactor (deferred to extension cards)
  |
  +-- ERP source ---+----- per-unit market-risk price
                    |
                    historical excess return,
                    implied-from-prices,
                    country-risk-premium add-on
```

## Definition

The cost of equity for a single firm at L1 depth is the CAPM-form
required return: `r_e = Rf + beta · ERP`, where `Rf` is a riskless
rate proxy matched to the cash-flow horizon and currency, `beta` is
the firm's exposure to systematic market risk, and `ERP` is the
expected excess return of the equity market over the riskless rate.
The estimation is a three-input procedure where each input has its
own sourcing methodology. **Source:** Damodaran (2012) Ch.8
pp.279-332.

The riskless rate `Rf` proxy is conventionally a default-risk-free
government bond yield matched to the cash-flow currency and tenor.
For mature-market USD cash flows, the 10-year U.S. Treasury yield
is the standard proxy. For non-mature-market currencies, the
analyst either uses the local default-risk-free yield (rare —
emerging-market sovereigns are not default-risk-free) or the U.S.
yield with a country-risk-premium adjustment that captures the
incremental sovereign risk. The matching tenor convention applies
because long-horizon equity cash flows reflect long-horizon
inflation expectations. **Source:** Damodaran (2012) Ch.7
pp.246-278.

Beta estimation has two main routes: top-down (regression) beta and
bottom-up beta. Top-down beta regresses the firm's historical
excess returns on the market's historical excess returns; the
slope is the regression beta. The estimate is statistically clean
when the firm has a long history (5+ years) of stable business
mix. Bottom-up beta computes the firm's beta as the value-weighted
average of the betas of pure-play firms in each of the firm's
business segments, then unlevers and relevers to the firm's target
capital structure. Bottom-up is preferred when the firm has changed
its business mix, has insufficient trading history, or operates in
multiple distinct industries. **Source:** Damodaran (2012) Ch.8
pp.279-332.

The ERP estimate has three main approaches: historical (average
excess return of the equity market over the riskless rate over a
long sample); implied (back out from current prices and forecast
cash flows — see
[`eq-implied-cost-of-capital-foundations`](./eq-implied-cost-of-capital-foundations.md));
country-risk-premium (CRP) adjustment for non-mature markets where
neither historical nor implied estimates from a default-risk-free
benchmark are available. The choice of approach depends on whether
the analyst is estimating a steady-state ERP (historical) or a
current-conditions ERP (implied), and the choice must be consistent
with the riskless-rate sourcing. **Source:** Damodaran (2012) Ch.7
pp.246-278.

The internal consistency rule pairs the inputs: USD cash flows
discounted at a U.S. cost of equity should pair a U.S. Treasury
riskless rate with a U.S.-equity-market-derived ERP and a beta
referenced to a U.S. market-portfolio proxy. Mixing across currencies
or markets requires explicit translation (currency forward parity
on cash flows; CRP add-ons for emerging-market exposure). **Source:**
Damodaran (2012) Ch.8 pp.279-332.

## Mathematical Reasoning

The CAPM cost-of-equity equation in symbolic form expresses the
required return as a linear combination of the riskless rate and a
beta-weighted equity risk premium. **Source:** Damodaran (2012)
Ch.8 pp.279-332.

```
r_e  =  Rf  +  beta · ERP

  where ERP  =  E[Rm]  -  Rf
        beta  =  Cov(R_firm, Rm)  /  Var(Rm)
```

Top-down beta regresses historical excess returns of the firm on
historical excess returns of the market: `(R_firm - Rf) = alpha +
beta · (Rm - Rf) + e`. The regression slope is the beta estimate;
the standard error of the slope quantifies estimation noise; the
R-squared captures the share of firm return variance explained by
market exposure. Damodaran's recommendation is at least 5 years of
weekly data for the regression sample to balance estimation
precision against business-mix-change risk. **Source:** Damodaran
(2012) Ch.8 pp.279-332.

Bottom-up beta construction in symbolic form unlevers per-segment
pure-play betas, value-weights them, and relevers to the firm's
target capital structure. **Source:** Damodaran (2012) Ch.8
pp.279-332.

```
unlever each peer's regression beta by removing the peer's
financial-leverage effect (Hamada-style):

  beta_unlevered_peer_k = beta_levered_peer_k
                       / (1 + (1 - t) · (D/E)_peer_k)

aggregate to industry / segment unlevered beta (median or
revenue-weighted across peers in the industry):

  beta_unlevered_industry_i = aggregate_over_k(beta_unlevered_peer_k)

aggregate firm unlevered beta across the firm's business segments
(value- or revenue-weighted):

  beta_unlevered_firm = sum over segments of
                        (revenue_share_i · beta_unlevered_industry_i)

relever to the firm's target capital structure:

  beta_relevered_firm = beta_unlevered_firm
                      · (1 + (1 - t) · (D/E)_target_firm)
```

The unlevering step strips the financial-leverage component from
the pure-play firms' regression betas; the value-weighted (or
revenue-weighted) average aggregates the firm's segment betas; the
relevering step reapplies the firm's target capital structure.
Bottom-up betas are typically more stable than regression betas
because the segment weights are observable today rather than
estimated from a 5-year window. **Source:** Damodaran (2012) Ch.8
pp.279-332.

The historical ERP is the time-series average of `(Rm_t - Rf_t)`
over a long sample. Damodaran's preferences: long sample (since
1928 for U.S. data) for noise reduction; geometric mean for long-
horizon valuation (matches the compounding of cash flows over the
horizon); arithmetic mean only when the analyst is estimating a
one-period unbiased mean under uncorrelated returns. The implied
ERP is the difference between the implied cost of equity (recovered
by inversion of the DDM/DCF, see
[`eq-implied-cost-of-capital-foundations`](./eq-implied-cost-of-capital-foundations.md))
and the riskless rate. The CRP add-on supplements the mature-market
ERP for non-mature-market exposures. **Source:** Damodaran (2012)
Ch.7 pp.246-278.

The CFA L1 frame presents CAPM as the canonical cost-of-equity
formula, identifies the three inputs (Rf, beta, ERP) as the
required estimates, and emphasizes internal consistency across the
inputs. The bottom-up beta construction is covered as a "when
to use" alternative. **Source:** CFA L1 Curriculum (2022)
Vol.4/pp.361-416.

## See Also

- [`eq-discount-rate-and-required-return-foundations`](./eq-discount-rate-and-required-return-foundations.md) — the foundational CAPM frame the estimation operationalizes
- [`eq-equity-risk-premium-intuition`](./eq-equity-risk-premium-intuition.md) — the ERP estimation intuition (historical vs implied vs country-risk-premium)
- [`eq-implied-cost-of-capital-foundations`](./eq-implied-cost-of-capital-foundations.md) — the implied-cost-of-equity inversion that supplies the implied ERP
- [`pm-beta-and-factor-exposure`](../09_portfolio_management_and_asset_pricing/pm-beta-and-factor-exposure.md) — beta and factor exposure upstream in 09

## Escalate to Raw When

Open Damodaran Ch.7 / Ch.8 directly when any of the criteria below
applies. **Source:** Damodaran (2012) Ch.8 pp.279-332.

- the riskless-rate proxy is non-obvious (emerging market, distressed sovereign, hard-currency mismatch with cash-flow currency) — Damodaran Ch.7 develops the country-risk-premium adjustment in detail. **Source:** Damodaran (2012) Ch.7 pp.246-278.
- the firm has changed its business mix or has insufficient trading history, and the bottom-up beta construction needs the segment-weighted methodology in detail — Damodaran Ch.8 develops the bottom-up procedure. **Source:** Damodaran (2012) Ch.8 pp.279-332.
- the ERP source choice (historical vs implied vs CRP) materially affects the cost-of-equity estimate and the analyst needs the comparison framework — Damodaran Ch.7 surveys the trade-offs. **Source:** Damodaran (2012) Ch.7 pp.246-278.
