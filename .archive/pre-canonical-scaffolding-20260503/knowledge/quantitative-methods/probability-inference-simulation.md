---
use_when: Solve or explain CFA quantitative methods, time value of money, probability, conditional expectations, Bayes updates, sampling, inference, bootstrap, Monte Carlo, and backtest/simulation inputs.
primary_raw_sources:
  - cfa_l1_2022
  - glasserman_monte_carlo_financial_engineering
supporting_sources:
  - mcneil_frey_embrechts_qrm
  - references/web_sources.md
web_verified: 2026-05-03
web_sources:
  - cfa_tvm_2025
  - cfa_probability_2026
  - cfa_estimation_inference_2026
  - cfa_simulation_methods_2026
  - cfa_backtesting_simulation_2025
out_of_scope: Production statistical modeling, proprietary datasets, and live strategy claims without data audit.
---

# Quantitative Methods: Probability, Inference, Simulation

## Core CFA Quant Spine

Quantitative methods support valuation, risk, and portfolio decisions.
The practical sequence is:

1. discount dated cash flows consistently;
2. describe uncertain outcomes with probability distributions;
3. update beliefs with conditional information;
4. estimate population quantities from samples;
5. test whether evidence is strong enough to support a claim;
6. simulate outcomes when closed-form analysis is too restrictive.

## Time Value And No-Arbitrage

Present value, implied return, implied growth, and cash-flow additivity
are the bridge between basic math and asset pricing. Cash-flow
additivity is a no-arbitrage discipline: identical dated cash flows must
have identical value after adjusting for timing, currency, risk, and
market frictions.

## Probability And Bayes

Use expected value and variance to summarize payoff distributions, but
do not stop there when downside asymmetry matters. Conditional
expectation and Bayes' formula are the right tools when new information
changes the probability of a state, such as default, recession, fraud,
or earnings surprise.

## Sampling And Inference

Sampling error is unavoidable. Distinguish:

- population parameter vs sample statistic;
- standard deviation vs standard error;
- statistical significance vs economic significance;
- Type I error vs Type II error;
- in-sample fit vs out-of-sample evidence.

The central limit theorem is useful because many sample means are
approximately normal under broad conditions, but financial returns can
be autocorrelated, fat-tailed, heteroskedastic, and regime-dependent.

## Simulation

Monte Carlo is useful for path-dependent payoffs, nonlinear portfolios,
capital planning, and stress testing. Bootstrapping is useful when
resampling empirical data is more credible than imposing a full
parametric distribution. Simulation is only as good as the model,
inputs, correlations, tail assumptions, and validation.

## Common Failure Modes

- Look-ahead bias: using information unavailable at the decision date.
- Survivorship bias: excluding failed securities or funds.
- Data snooping: testing many rules until one appears significant.
- Overfitting: fitting noise instead of signal.
- Wrong distribution: assuming normality when skew, kurtosis, and tail
  dependence matter.
- Ignoring transaction costs, taxes, fees, liquidity, borrow, and
  capacity.

## Escalate To Raw Sources When

The task needs formula derivation, hypothesis-test mechanics, Monte
Carlo algorithm design, variance reduction, bootstrapping details, or a
reproducible empirical study.
