---
Use when: framing the equity risk premium (ERP) as the per-unit price of equity-market risk — what ERP measures, how it appears in CAPM and other equity-risk models, and how the historical and implied estimation approaches differ at intuition depth
Primary raw source: 05_Equity/Damodaran_Investment_Valuation_4ed.pdf pp.246-278
Supporting sources:
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.4/pp.361-416
Repo touchpoints:
  - .claude/knowledge/05_equity/eq-discount-rate-and-required-return-foundations.md
  - .claude/knowledge/05_equity/eq-intrinsic-value.md
  - .claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capm-and-sml.md
Out of scope: country-risk-premium adjustment for emerging markets (deferred to future authoring under Damodaran Ch.7 country-risk subsection — covered later as needed); reverse-DCF inversion that recovers an implied ERP from current market prices (see `eq-implied-cost-of-capital-from-market-prices.md`); behavioral causes of historical-ERP variation (deferred to future-10)
Version family: Damodaran 2012 4ed; CFA 2022 L1
CFA Relevance: core
Source Stance: primary-damodaran
deliverable-ready: true
---

# Equity Risk Premium Intuition

## Intuition

The equity risk premium (ERP) is the excess return the equity market
is expected to earn over the riskless rate. It is the per-unit price
of equity-market risk — the compensation an investor demands for
holding equity in aggregate, beyond what the riskless asset offers.
ERP is the slope of the security-market line in CAPM and a primary
input to every cost-of-equity calculation. **Source:** Damodaran
(2012) Ch.7 pp.246-278.

ERP is a forward-looking quantity that is observed only after the
fact (as realized excess returns) or estimated under modeling
assumptions. Damodaran's Ch.7 emphasizes two broad valuation routes:
historical premiums estimated from realized stock-minus-riskless
returns, and implied premiums backed out of current equity prices.
The choice of route matters for the cost of equity, the discount rate,
and ultimately every intrinsic-value estimate that depends on `r`.
**Source:** Damodaran (2012) Ch.7 pp.246-278.

```
ERP estimation routes

  historical                            implied
  +---------+                         +-----------+
  | average |                         | invert    |
  | realized|                         | DDM/DCF   |
  | excess  |                         | from      |
  | return  |                         | market    |
  | over a  |                         | price     |
  | window  |                         |           |
  +---------+                         +-----------+
       |                                  |
       v                                  v
   ERP_hist                           ERP_implied
   (backward-looking;                 (forward-looking;
    window / risk-free                 current-price and
    proxy / averaging                  forecast-cash-flow
    sensitive)                         sensitive)
```

## Definition

The equity risk premium is the difference between the expected return
on the equity market portfolio and the riskless rate:
`ERP = E[Rm] - Rf`. It is a single scalar that prices broad equity
risk relative to a riskless benchmark; asset-specific exposure to
this premium is captured through beta in CAPM (an asset's required
risk premium is `beta_i · ERP`). **Source:** Damodaran (2012) Ch.7
pp.246-278.

The historical ERP is the arithmetic or geometric mean of realized
excess returns of an equity index over the riskless asset, computed
over a historical window (commonly 10, 30, or 50+ years). The
historical ERP is window-sensitive: changing the window changes the
estimate; using arithmetic vs geometric averaging changes the
estimate; choosing the riskless proxy (T-bill vs T-bond) changes the
estimate. The historical-ERP family thus produces a range, not a
unique number. **Source:** Damodaran (2012) Ch.7 pp.246-278.

The implied ERP is recovered by inverting an aggregate equity-pricing
model: given the current market index level and a forecast of
aggregate dividends or free cash flow plus a long-run growth rate,
solve for the discount rate consistent with the observed price; the
implied ERP is that discount rate minus the riskless rate. The
implied estimate is forward-looking and updates with current prices
— it is the practitioner ERP for valuation work that must be price-
consistent. **Source:** Damodaran (2012) Ch.7 pp.246-278.

## Mathematical Reasoning

The historical-ERP estimator is the sample mean of realized excess
returns: `ERP_hist = (1 / T) · sum over the window of (R_m,t - R_f,t)`,
where `R_m,t` is the equity-index return at time `t` and `R_f,t` is
the contemporaneous riskless return. The arithmetic mean is the
best unbiased estimate for a one-period premium when returns are
uncorrelated; Damodaran argues that geometric averages are often more
appropriate for long-horizon valuation work because they reflect
compound returns and avoid overstating long-term premiums when returns
mean-revert. **Source:** Damodaran (2012) Ch.7 pp.246-278.

The implied-ERP estimator inverts an aggregate-equity DDM-style
model. With current index level `P_0`, forecast dividend `D_1`, and
long-run growth `g`, the Gordon-DDM inversion yields the implied
discount rate `r_implied = D_1 / P_0 + g`, and the implied ERP is
`r_implied - R_f`. The implied estimate moves with the market: a
higher `P_0` (richer market) gives a lower implied ERP; a lower `P_0`
(cheaper market) gives a higher implied ERP. **Source:** Damodaran
(2012) Ch.7 pp.246-278.

Historical and implied ERP values can differ substantially, and the
discrepancy is itself diagnostic information. Damodaran ties the
choice to the analyst's market view and valuation mission: use the
current implied premium for market-neutral valuation at today's price
level, use a historical or average-implied premium when the analysis
assumes aggregate market premia mean-revert, and check that the
risk-free-rate convention is consistent across the estimate. **Source:**
Damodaran (2012) Ch.7 pp.246-278.

The CFA L1 frame presents ERP at intuition depth as the price of
equity-market risk and notes the historical-vs-forward-looking
distinction without elaborating the implied-ERP inversion machinery.
**Source:** CFA L1 Curriculum (2022) Vol.4/pp.361-416.

## See Also

- [`eq-discount-rate-and-required-return-foundations`](./eq-discount-rate-and-required-return-foundations.md) — ERP as a CAPM input feeding the cost-of-equity decomposition
- [`eq-intrinsic-value`](./eq-intrinsic-value.md) — the consumer of the cost-of-equity estimate that ERP populates
- [`pm-capm-and-sml`](../09_portfolio_management_and_asset_pricing/pm-capm-and-sml.md) — CAPM/SML derivation that places ERP as the SML slope

## Escalate to Raw When

Open Damodaran Ch.7 directly when any of the criteria below applies.
**Source:** Damodaran (2012) Ch.7 pp.246-278.

- the implied-ERP estimation is the focus and a richer cash-flow forecast (multi-stage DCF, sector-disaggregated FCFE) is required — Damodaran Ch.7 develops the inversion machinery with multi-stage variants. **Source:** Damodaran (2012) Ch.7 pp.246-278.
- a country-risk-premium adjustment is needed (emerging market, distressed sovereign, hard-currency mismatch) — Damodaran Ch.7 develops the country-risk-premium framework as an additive adjustment to the mature-market ERP. **Source:** Damodaran (2012) Ch.7 pp.246-278.
- the discrepancy between historical and implied ERP is large and the analyst needs to reconcile the two — Damodaran Ch.7 documents the regime-shift and mean-reversion arguments that support each estimate. **Source:** Damodaran (2012) Ch.7 pp.246-278.
