---
use_when: Evaluate portfolio performance, attribution, benchmarks, active management, manager selection, information ratio, backtesting, factor data, or strategy simulation.
primary_raw_sources:
  - cfa_l2_2023
  - cfa_l3_2022
  - cochrane_asset_pricing_2005
  - pedersen_efficiently_inefficient
supporting_sources:
  - mcneil_frey_embrechts_qrm
  - references/web_sources.md
web_verified: 2026-05-03
web_sources:
  - cfa_active_portfolio_management_2025
  - cfa_backtesting_simulation_2025
  - cfa_market_risk_2026
  - cfa_gips_overview_2026
  - cfa_l3_pathways_2026
  - cfa_l3_portfolio_pathway_outline_2026
  - ken_french_data_library
out_of_scope: Endorsing a manager or investment strategy without full diligence, client mandate, and current data.
---

# Performance, Backtesting, And Manager Selection

## Performance Question

Performance evaluation asks whether results came from skill, compensated
risk exposure, luck, leverage, illiquidity, data mining, benchmark
choice, or fees. Always evaluate performance relative to the mandate and
opportunity set.

## Attribution

Separate return into policy allocation, tactical allocation, security
selection, currency, sector/country/factor exposure, derivatives,
financing, fees, and trading costs. Attribution must use a benchmark
that the manager could plausibly have used and that matches the mandate.

## Active Management

Active return can come from security selection, market timing, factor
tilts, sector/country allocation, trading, liquidity provision, or
structural risk premia. The information ratio is a compact summary, but
it hides drawdown, skew, turnover, capacity, tail risk, and benchmark
dependency.

## Backtesting

Backtesting should approximate the actual investment process:

1. define a hypothesis before testing;
2. specify the universe and data available at each historical date;
3. form portfolios using only then-known information;
4. rebalance according to executable rules;
5. include transaction costs, fees, borrow, taxes, and liquidity;
6. evaluate robustness across regimes and out of sample.

Watch for survivorship bias, look-ahead bias, data snooping,
overfitting, structural breaks, short samples, fat tails, and tail
dependence. Scenario analysis and Monte Carlo complement backtests
because history is finite.

## Factor Data

Kenneth French's public data library is a useful source for academic
factor returns, but even canonical factor datasets change. The library
notes a January 2025 shift from CRSP's FIZ format to CIZ format for U.S.
research returns, so factor backtests spanning the change need
methodology awareness.

## Manager Selection

Due diligence should cover investment philosophy, process repeatability,
people, risk systems, capacity, costs, trading, governance, compliance,
operations, benchmark fit, and performance persistence. Strong past
returns are not enough.

## Escalate To Raw Sources When

The task needs attribution math, a reproducible backtest, manager search
framework, GIPS treatment, factor-regression implementation, or current
fund/manager data.
