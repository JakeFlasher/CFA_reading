---
Use when: explaining the China-market **双低 (double-low)** convertible-bond screening strategy as 攻守 defines it — a defensive screen on (price ∩ premium) implemented via the 双低数值 composite score, with a stated 2017-12-29 → 2020-03-06 backtest and adjustable (X, Y) weighting for personalized risk tilt
Primary raw source: Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf pp.63-86
Supporting sources:
  - Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.97-149
  - Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.50-80
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-conversion-premium.md
  - .claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-china-basket-diversification-strategy.md
Out of scope: optimal-weight basket construction (Markowitz), prospectus-level coupon-rate optimization, broker-level lot-size limits, retail-tax filing
Version family: 攻守 2020 1ed; 安道全 2023 3ed; Calamos 2003 1ed
CFA Relevance: extension
Source Stance: primary-tao-tao-hai
deliverable-ready: true
---

# China Convertible Bond — 双低 (Double-Low) Strategy

## Intuition

攻守 organizes Chinese CBs on a price × premium plane, partitioning
candidates into four quadrants: 象限 1 (high price, high premium,
"双高"), 象限 2 (low price, high premium), 象限 3 (low price, low
premium, "双低"), 象限 4 (high price, low premium). 双低 sits in
象限 3: bond-like protection from the low price, equity-like
participation from the low premium. The author classifies the
quadrant as 防守反击的典范 — "the model of defensive
counter-attack" — because either leg alone is too permissive (low
price can mean credit distress; low premium can mean an exhausted
equity story), while the conjunction binds both. **Source:** 攻守
(2020) Ch.4 §7 pp.74-75.

```
   conceptual price × premium quadrants:

           π (premium %)
                ↑
                │ 象限 1: 双高           象限 2: 低价+高溢价
                │ (high P, high π)        (low P, high π)
                │ excluded                 — 丑小鸭 candidates
                │
       ─────────┼─────────────────────────→  P (price)
                │ 象限 4: 高价+低溢价      象限 3: 双低
                │ (high P, low π)          (low P, low π)
                │ — strong call,           — INCLUDE
                │   pre-strong-call         (defensive)
```

## Definition

The **standard 双低** screen ranks the ~200 actively-trading
Chinese CBs by a composite score. **Source:** 攻守 (2020) Ch.4
§7 pp.74-75.

```
   双低数值 = 价格 + 溢价率 × 100
```

The author picks the smallest 5–20 names by 双低数值 as the basket.
The construction excludes high-price names (the price term) and
high-premium names (the premium term) simultaneously. **Source:**
攻守 (2020) Ch.4 §7 pp.74-75.

Rotation rules are stated explicitly. The strategy is **dynamic**:
rebalance either by a time cadence (e.g., weekly) OR by a
threshold on 双低数值 differences. The author's backtest uses a
threshold rotation rule: replace a held name with a candidate when
`(held 双低数值) − (candidate 双低数值) > 5`. The chosen backtest
window is **2017-12-29 → 2020-03-06**; the author reports the 双低
前十指数 (top-10-双低 index) outperformed both the 国证转债 index
and 沪深 300 over that window, while noting that the strategy's
drawdown extreme can exceed the 国证转债 index — the screen
captures upside concentration AND downside volatility. **Source:**
攻守 (2020) Ch.4 §7 pp.75-76.

The author offers a **personalization knob** on the score.
**Source:** 攻守 (2020) Ch.4 §7 pp.75-76.

```
   personalized 双低 score:
   转债价格 × X + 100 × 转债溢价率 × Y
```

with `(X = 1.2, Y = 0.8)` weighting price more heavily (more
defensive: lower-price, higher-premium candidates); `(X = 0.8,
Y = 1.2)` weighting premium more heavily (more aggressive: higher-
price, lower-premium candidates). **Source:** 攻守 (2020) Ch.4
§7 pp.75-76.

## Mathematical Reasoning

The composite score additively combines the two screening
dimensions, so the conjunction is implicit: a candidate with high
`P` OR high `π` (alone) is pushed out of the top of the ranking;
only candidates low on BOTH ranks-low end up in the basket. The
`×100` scaling on premium is a unit-balancing choice that makes
one price-unit comparable to one premium-percentage-point at the
default `(X, Y) = (1, 1)`; the personalized `(X, Y)` lets a user
tilt the conjunction's defensive / offensive bias without rewriting
the screen. **Source:** 攻守 (2020) Ch.4 §7 pp.74-76.

The author closes the section with two practitioner cautions: the
screen uses only price + premium, so it is "two-factor" and
deliberately blind to underlying-stock fundamentals, industry, or
rating. The author recommends layering qualitative filters (正股
质地、所处行业、信用评级、转债条款) on top of the screened
basket. The card preserves the formula surface and the backtest
window but does NOT reproduce the per-name return tables or the
specific weighting calibrations per Critical Rule 1. **Source:**
攻守 (2020) Ch.4 §7 pp.75-76.

## See Also

- [`cb-conversion-premium.md`](./cb-conversion-premium.md#definition)
  — the `π = (P − V)/V` premium definition used as the second leg
  of the screen.
- [`cb-china-trading-mechanics.md`](./cb-china-trading-mechanics.md#definition)
  — face / lot / T+0 conventions the screen presupposes.
- [`cb-china-basket-diversification-strategy.md`](./cb-china-basket-diversification-strategy.md#intuition)
  — the 摊大饼 multi-strategy composite that uses 双低 as one of
  its inputs.

## Escalate to Raw When

Open 攻守 (2020) Ch.4 §7 pp.74-76 directly when the reader needs the
specific per-name return tables and the figure 4-2 + table 4-1
comparing the 双低 前十指数 against the 国证转债 index and 沪深
300 over the cited backtest window (the card intentionally omits
the numeric tables per Critical Rule 1). **Source:** 攻守 (2020)
Ch.4 §7 pp.74-76.

Open 攻守 (2020) Ch.4 §7 pp.75-76 when the reader is tuning the
`(X, Y)` weighting for a specific risk tilt; the author's
defensive vs offensive examples sit at the bottom of p.76.
**Source:** 攻守 (2020) Ch.4 §7 pp.75-76.
