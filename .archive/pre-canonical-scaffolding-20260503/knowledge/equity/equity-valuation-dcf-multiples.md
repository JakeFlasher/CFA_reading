---
use_when: Value common equity or enterprise value using DCF, FCFF, FCFE, dividends, residual income, multiples, terminal value, or cost of capital.
primary_raw_sources:
  - damodaran_investment_valuation_4e
  - penman_fsa_security_valuation_5e
  - cfa_l2_2023
supporting_sources:
  - economics-for-valuation.md
web_verified: 2026-05-03
web_sources:
  - treasury_daily_rates
  - damodaran_country_risk_premiums
out_of_scope: Live market data, current equity risk premia, trading recommendations, or individualized investment advice.
---

# Equity Valuation: DCF And Multiples

## Valuation Identity

Value is expected cash flow discounted at a rate consistent with risk,
currency, inflation, and claim priority. Most valuation errors are
consistency errors: nominal cash flows with real rates, firm cash flows
with equity discount rates, post-debt cash flows discounted at WACC, or
terminal growth above the economy without justification.

## DCF Choice

- **FCFF to enterprise value:** discount free cash flow to the firm at
  WACC; subtract net debt and non-common claims to reach equity.
- **FCFE to equity value:** discount cash flow after debt financing at
  cost of equity.
- **Dividend discount:** useful when dividends track distributable cash
  flow and payout policy is stable.
- **Residual income:** useful when cash flows are temporarily noisy but
  accounting book value and ROE forecasts are meaningful.

## Cost Of Capital Consistency

Use the same currency and inflation basis as the cash flows. WACC should
reflect target capital structure, marginal costs, tax effects, and
business risk. A company is not cheaper because leverage mechanically
reduces WACC if distress, tax shields, and operating risk are handled
inconsistently. Current risk-free rates and country risk premia should
come from current data sources, not from the dated textbook snapshots in
the local corpus.

## Terminal Value Discipline

Terminal value often dominates DCF. Test:

- terminal growth <= sustainable economy/industry growth;
- reinvestment supports growth;
- terminal ROIC converges toward competitive equilibrium unless a moat
  is defensible;
- terminal margin is consistent with industry structure;
- terminal capital structure is stable.

## Multiples

Multiples are compressed DCFs. Use them only after matching accounting,
growth, margins, reinvestment needs, leverage, risk, and cyclicality.
EV/EBITDA, P/E, P/B, EV/sales, and sector-specific multiples each
answer different questions and can mislead when denominator quality is
poor.

## Practical Workflow

1. Normalize financials.
2. Forecast operating drivers, not only line items.
3. Reconcile reinvestment with growth.
4. Choose discount rates consistent with cash flows.
5. Compute scenario and sensitivity ranges.
6. Cross-check DCF with multiples and market-implied assumptions.

## Escalate To Raw Sources When

The task needs full derivations, a worked valuation model, private
company valuation, option-like equity, distress, financial institutions,
or current market inputs such as yield curves, equity risk premia,
country risk premia, market multiples, or company filings.
