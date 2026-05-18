---
Use when: framing the required return for an equity claim — what the discount rate `r` represents in an intrinsic-value model, how it decomposes into a riskless rate plus a risk premium, and how CAPM operationalizes the risk-premium component as the foundational pricing model in Damodaran's frame
Primary raw source: 05_Equity/Damodaran_Investment_Valuation_4ed.pdf pp.120-155
Supporting sources:
  - 05_Equity/Damodaran_Investment_Valuation_4ed.pdf pp.246-278
  - 05_Equity/Damodaran_Investment_Valuation_4ed.pdf pp.279-332
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.4/pp.361-416
Repo touchpoints:
  - .claude/knowledge/05_equity/eq-intrinsic-value.md
  - .claude/knowledge/05_equity/eq-dividend-discount-models.md
  - .claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capm-and-sml.md
  - .claude/knowledge/09_portfolio_management_and_asset_pricing/pm-beta-and-factor-exposure.md
Out of scope: portfolio-level cost-of-capital aggregation (deferred to future-04 Corporate Finance — WACC mechanics and capital-structure choice); Fama-MacBeth regression machinery and continuous-time pricing (deferred to future-01 Quantitative Methods); multifactor-pricing theory derivation (covered upstream in 09 — `pm-multifactor-asset-pricing-intuition.md`)
Version family: Damodaran 2012 4ed; CFA 2022 L1
CFA Relevance: core
Source Stance: primary-damodaran
deliverable-ready: true
---

# Discount Rate and Required Return Foundations

## Intuition

The discount rate `r` in an intrinsic-value model is not an external
market quote — it is the return an investor REQUIRES to bear the risk
of the asset's cash flows. A riskier cash-flow stream demands a higher
required return; a less risky stream demands less. The required
return is what the analyst supplies as the price of bearing the
asset's specific risk profile. **Source:** Damodaran (2012) Ch.4
pp.120-155.

The required return decomposes into two components: a riskless rate
that compensates for the time value of money under no risk, and a
risk premium that compensates for bearing the asset's risk. Different
asset-pricing models (CAPM, APT, multifactor) differ in HOW they
decompose the risk premium, but they share the additive structure.
**Source:** Damodaran (2012) Ch.4 pp.120-155.

```
required return r
   ^
   |  +-----------------+
   |  |  risk premium   |    <-- compensation for asset risk
   |  |  (model-specific |        (CAPM: beta * (Rm - Rf);
   |  |   decomposition) |         APT/multifactor: sum
   |  |                  |         of factor-beta * factor-
   |  |                  |         premium contributions)
   |  +-----------------+
   |  |  riskless rate  |    <-- compensation for time
   |  |  Rf             |        value of money under no risk
   |  +-----------------+
   |
   +-> r = Rf + risk premium
```

## Definition

The riskless rate `Rf` is the return on an asset that delivers its
promised cash flow with certainty. In practice, default-risk-free
government bonds (matched to the cash-flow horizon) supply the
riskless-rate proxy; the riskless rate carries the time-horizon
convention of the cash-flow being discounted. **Source:** Damodaran
(2012) Ch.7 pp.246-278.

The equity risk premium `ERP = E[Rm] - Rf` is the excess return the
market portfolio is expected to earn over the riskless rate; it is
the per-unit price of equity-market risk. ERP is estimated from
historical excess returns, from market-implied inversions of current
prices (see
[`eq-implied-cost-of-capital-from-market-prices`](./eq-implied-cost-of-capital-from-market-prices.md)),
and from country-risk-premium adjustments when the relevant equity
market is not a mature default-risk-free benchmark. Historical and
implied estimates can differ substantially, so the analyst must align
the ERP choice with the risk-free-rate convention and valuation
mission. **Source:** Damodaran (2012) Ch.7 pp.246-278.

The Capital Asset Pricing Model (CAPM) is Damodaran's foundational
single-factor decomposition of the risk premium: an asset's required
return equals the riskless rate plus the asset's beta times the equity
risk premium. Beta measures the asset's exposure to market risk —
the only risk that is not diversifiable in CAPM's framing. **Source:**
Damodaran (2012) Ch.4 pp.120-155.

## Mathematical Reasoning

The CAPM equation expresses the required return on an asset as a
linear function of its market-beta exposure: `r_i = Rf + beta_i ·
(E[Rm] - Rf)`. The slope `(E[Rm] - Rf)` is the equity risk premium.
**Source:** Damodaran (2012) Ch.4 pp.120-155.

Beta itself is the covariance of the asset's return with the market
portfolio's return divided by the market portfolio's variance:
`beta_i = Cov(R_i, Rm) / Var(Rm)`. By construction the market
portfolio has beta one and the riskless asset has beta zero.
**Source:** Damodaran (2012) Ch.8 pp.279-332.

For estimation, beta is recoverable from a regression of the asset's
historical excess returns on the market's historical excess returns;
the regression slope is beta. Alternatively, bottom-up beta builds
the asset's beta from the betas of its business segments weighted by
revenue or value contribution — useful when the firm's history does
not represent its forward-looking business mix. **Source:** Damodaran
(2012) Ch.8 pp.279-332.

CAPM is one of several equity-risk models. Multifactor models such as
Arbitrage Pricing Theory (APT) and the Fama-French three-factor model
generalize the single-beta decomposition to a sum of factor-beta-
times-factor-premium contributions. The multifactor framing is
covered upstream in 09 (see
[`pm-multifactor-asset-pricing-intuition.md`
](../09_portfolio_management_and_asset_pricing/pm-multifactor-asset-pricing-intuition.md));
05's security-level construction of value / momentum / quality /
low-vol factor scores is covered in
[`eq-fama-french-construction-at-security-level`](./eq-fama-french-construction-at-security-level.md),
[`eq-value-and-momentum-factor-scoring`](./eq-value-and-momentum-factor-scoring.md),
and
[`eq-quality-and-low-vol-factor-scoring`](./eq-quality-and-low-vol-factor-scoring.md).
**Source:** Damodaran (2012) Ch.4 pp.120-155.

The CFA L1 frame at intuition depth presents required return as a
sum of nominal-riskless rate plus an equity-risk premium; the
elaborated CAPM derivation lives in CFA Vol.6 (Portfolio Management),
which 05 cites only via 09 cross-references. **Source:** CFA L1
Curriculum (2022) Vol.4/pp.361-416.

## See Also

- [`eq-intrinsic-value`](./eq-intrinsic-value.md) — the consumer of `r` in `V_0 = sum CF_i / (1 + r)^i`
- [`eq-dividend-discount-models`](./eq-dividend-discount-models.md) — DDM uses cost of equity as the discount rate
- [`pm-capm-and-sml`](../09_portfolio_management_and_asset_pricing/pm-capm-and-sml.md) — CAPM/SML derivation upstream in 09
- [`pm-beta-and-factor-exposure`](../09_portfolio_management_and_asset_pricing/pm-beta-and-factor-exposure.md) — beta and factor exposure upstream in 09

## Escalate to Raw When

Open Damodaran Ch.4 / Ch.7 / Ch.8 directly when any of the criteria
below applies. **Source:** Damodaran (2012) Ch.4 pp.120-155.

- the riskless-rate proxy is non-obvious (emerging market, distressed sovereign, hard-currency mismatch with cash-flow currency) — Damodaran Ch.7 develops the country-risk-premium adjustment. **Source:** Damodaran (2012) Ch.7 pp.246-278.
- bottom-up beta is needed (the firm has changed its business mix or has insufficient trading history) — Damodaran Ch.8 develops the segment-weighted construction in detail. **Source:** Damodaran (2012) Ch.8 pp.279-332.
- a multifactor model (Fama-French, APT) is required and the security-level factor construction is the focus — see [`eq-fama-french-construction-at-security-level`](./eq-fama-french-construction-at-security-level.md) and the upstream theory cards in 09. **Source:** Damodaran (2012) Ch.4 pp.120-155.
