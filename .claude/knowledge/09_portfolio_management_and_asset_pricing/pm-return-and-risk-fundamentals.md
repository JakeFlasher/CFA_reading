---
Use when: framing return measures (holding period return, arithmetic mean, geometric mean) and risk measures (variance, semi-variance, downside) at the holding and portfolio level
Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.6/pp.442-475
Supporting sources:
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.6/pp.475-500
Repo touchpoints:
  - .claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-perspective.md
  - .claude/knowledge/09_portfolio_management_and_asset_pricing/pm-diversification-and-correlation.md
Out of scope: sample-stat estimation theory (defers to future-01); VaR / expected shortfall / parametric risk models (see [`../11_risk_management/rm-var-and-es-taxonomy.md`](../11_risk_management/rm-var-and-es-taxonomy.md) for VaR/ES side-by-side, [`../11_risk_management/rm-parametric-var.md`](../11_risk_management/rm-parametric-var.md) for variance-covariance VaR, and [`../11_risk_management/rm-expected-shortfall-mechanics.md`](../11_risk_management/rm-expected-shortfall-mechanics.md) for ES mechanics)
Version family: CFA 2022 L1
CFA Relevance: core
Source Stance: primary-cfa
deliverable-ready: true
---

# Return and Risk Fundamentals

## Intuition

Return is a random variable that summarizes one period's investment
outcome relative to the capital deployed. Risk quantifies the
dispersion or downside of the return distribution. The two are joint
descriptors of an asset or portfolio: a higher return is desirable; a
narrower or less-asymmetric distribution is desirable. **Source:** CFA
L1 Curriculum (2022) Vol.6/pp.442-475.

```
   density f(r)
       ^
       |          .  <-- mode
       |        .   .
       |      .       .
       |    .           .
       |  .               .
       | .                  .  <-- right tail
       |.       E[r]          .
       +---|---*-|-|---|---|----> r
        loss      gain
       |<-- downside | upside -->|
       |  semi-       (uncon-
       | variance     strained
       |  domain      variance)
```

The investor decomposes the distribution into central tendency
(mean / median / mode), spread (variance / standard deviation), and
asymmetry (skewness / downside-only measures). Variance treats upside
and downside symmetrically; downside measures isolate losses below a
threshold the investor cares about. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.442-475.

## Definition

The single-period holding period return is the price change plus
income relative to the entry price. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.442-475.

```
HPR_i = (P_i - P_{i-1} + D_i) / P_{i-1}
```

Over multiple periods the arithmetic mean is the simple average of
period HPRs while the geometric mean is the constant compounded rate
equivalent that produces the observed terminal wealth. **Source:**
CFA L1 Curriculum (2022) Vol.6/pp.442-475.

```
arithmetic mean: r_bar  is the simple average of HPR_i across periods
geometric mean:  r_geo  satisfies  (1 + r_geo)^horizon  = product of (1 + HPR_i)
```

Variance measures squared deviation around the mean; standard
deviation is its square root. Semi-variance restricts the deviation
sum to returns below a threshold (often the mean or zero); downside
deviation is its square root. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.442-475.

```
variance:        var(r) = E[(r - E[r])^2]
semi-variance:   sv(r, c) = E[max(c - r, 0)^2]
```

## Mathematical Reasoning

The arithmetic mean overstates the geometric mean whenever returns
have non-zero variance; equality holds only for constant returns.
This is a direct consequence of Jensen's inequality applied to the
log function. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.442-475.

```
r_bar  >=  r_geo
gap proportional to var(r) (second-order term)
```

The geometric mean is the relevant compounding rate for buy-and-hold
horizon planning; the arithmetic mean is the relevant input for
expected one-period return calculations. The two answer different
questions, and the gap between them grows with return volatility.
**Source:** CFA L1 Curriculum (2022) Vol.6/pp.442-475.

Variance is symmetric — a return one unit above the mean and one unit
below contribute equally to the dispersion. Investors who care
asymmetrically about losses (loss aversion) under-account for tail
risk if they use variance alone. Semi-variance preserves the
quadratic penalty structure but sums only the below-threshold
deviations, restoring sensitivity to downside concentration without
penalizing upside spread. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.475-500.

The threshold `c` in semi-variance is typically chosen as the mean
(then `sv = downside variance around mean`), the risk-free rate
(then `sv = below-Rf variance`), or a wealth-preservation threshold
(then `sv = shortfall risk`). The choice anchors the metric to the
investor's loss-aversion reference point. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.475-500.

## See Also

- [`pm-portfolio-perspective.md`](pm-portfolio-perspective.md) — portfolio as joint distribution; portfolio expected return and variance formulas
- [`pm-diversification-and-correlation.md`](pm-diversification-and-correlation.md) — covariance and correlation as the inputs that determine portfolio variance

## Escalate to Raw When

Open the CFA L1 Curriculum Vol.6 R49 directly when any of the
criteria below applies. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.442-475.

- Return-distribution shape detail (skewness, kurtosis, tail
  parametrizations) beyond the mean / variance framing here. The
  reading discusses higher moments where they affect portfolio-
  selection conclusions. **Source:** CFA L1 Curriculum (2022)
  Vol.6/pp.442-475.
- Time-weighted vs money-weighted return distinction for managed
  accounts; the distinction is necessary when external cash flows
  enter or leave the portfolio. **Source:** CFA L1 Curriculum (2022)
  Vol.6/pp.442-475.
- Sample-statistics treatment (estimator bias, sampling distribution,
  hypothesis testing) of mean and variance — sample-stat theory
  belongs in future-01 quantitative methods. **Source:** CFA L1
  Curriculum (2022) Vol.6/pp.442-475.
