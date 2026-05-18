---
use_when: Answer bond-pricing, yield, spot/forward rate, duration, convexity, spread, curve-risk, immunization, or fixed-income portfolio questions.
primary_raw_sources:
  - cfa_l1_2022
  - cfa_l2_2023
  - brigo_mercurio_interest_rate_models
supporting_sources:
  - cochrane_asset_pricing_2005
web_verified: 2026-05-03
web_sources:
  - treasury_daily_rates
out_of_scope: Current yield curves, live bond prices, or trade recommendations; browse market data when needed.
---

# Fixed Income: Yield, Duration, Convexity

## Pricing Identity

A bond is a package of dated cash flows. Price equals the present value
of cash flows discounted by spot rates appropriate for currency, timing,
optionality, liquidity, tax, and credit risk.

For U.S. Treasury curve inputs, use official Treasury daily rates when
the task needs current market data. The Treasury series has a December
2021 methodology break, so backtests should account for the HS-to-MC
yield-curve methodology change.

## Yield Caveat

Yield to maturity is a summary internal rate of return, not a full
term-structure model. It assumes reinvestment and holding-to-maturity
conditions that often do not hold. Prefer spot rates, forward rates, and
key-rate analysis when curve shape matters.

## Duration

Duration measures first-order price sensitivity to yield or curve
changes. Clarify the convention:

- Macaulay duration: weighted-average cash-flow timing.
- Modified duration: approximate percentage price change for a yield
  change.
- Effective duration: incorporates embedded options and modelled curve
  shifts.
- Key-rate duration: exposure to selected maturity nodes.

## Convexity

Convexity is second-order sensitivity. Plain option-free bonds usually
have positive convexity. Callable bonds can exhibit negative convexity
when rates fall because upside is capped by call risk. Mortgage-backed
and prepayable securities need effective duration/convexity, not static
cash-flow duration.

## Spread Measures

- Nominal spread compares YTM with benchmark YTM.
- Z-spread adds a constant spread to spot rates.
- OAS removes estimated option value and is model-dependent.
- Credit spread mixes expected loss, risk premium, liquidity, tax, and
  market technicals.

## Portfolio Use

Match duration to liabilities for immunization, but also manage
convexity, key-rate exposure, spread duration, liquidity, credit
migration, and embedded-option behavior. Duration matching alone is not
enough for nonparallel curve shifts.

## Escalate To Raw Sources When

The question needs term-structure model derivation, calibration,
callable/putable bond modeling, swaps, caps/floors, or current yield
curve data.
