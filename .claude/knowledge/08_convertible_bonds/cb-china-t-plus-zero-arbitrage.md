---
Use when: explaining China onshore convertible-bond T+0 arbitrage strategy regimes — how the same-day round-trip trading convention combines with the strategy-design framework on shortable versus non-shortable underlying-stock regimes, the mean-reversion arbitrage premise, and the gamma-scalping mechanics that the T+0 turnover enables in the Chinese-CB context; symbolic-only treatment of strategy structure without worked back-testing numerics
Primary raw source: 20_Chinese_Convertible_Bonds_Research/academic_papers/SJTU_Antai/zhang-feng-cb-investment-strategy-2014.pdf pp.1-16
Supporting sources:
  - Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.4-92
  - Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf pp.17-48
  - Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf pp.95-130
  - Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.260-300
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md
  - .claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-china-csdc-settlement-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md
Out of scope: worked numerical back-testing tables of strategy returns (per Critical Rule 1; the C-14 paper itself includes sample-bond back-testing tables that this card does not import); per-name short-borrow rate quotations; intra-day micro-tick analysis; cross-border arbitrage (Bond Connect); pure-equity arbitrage strategies that do not involve a CB leg
Version family: SJTU Antai Zhang+Feng 2014 working paper (current primary); 安道全 2023 3ed; 攻守 1ed PDF; DeSpiegeleer 2014 1ed; Calamos 2003 1ed
CFA Relevance: extension
Source Stance: primary-sjtu-antai
topic_area: convertible_bonds
deliverable-ready: true
---

# China Convertible-Bond T+0 Arbitrage and Strategy Regimes

## Intuition

China onshore convertible bonds are notable in the Chinese
secondary market because they trade under a **same-day round-
trip turnover convention** (`实行当日回转交易或者转让`,
practitioner-called T+0; see [cb-china-csdc-settlement-mechanics](./cb-china-csdc-settlement-mechanics.md)
for the rule-level codification). Equities on the same exchanges
trade T+1, so the CB market is the chief intraday-tradable
equity-linked instrument in China for retail and quantitative
participants. The combination of T+0 turnover + the embedded
equity option + the mean-reverting-with-arbitrage-bands structure
of Chinese CB prices creates a strategy surface that Zhang+Feng
(2014) decompose into two regime cases according to whether the
underlying stock is shortable via the 融资融券 (margin financing
and short-borrow) framework. The shortable-underlying regime
admits a delta-neutral arbitrage construction familiar from
international practice (see [cb-arbitrage-strategy](./cb-arbitrage-strategy.md));
the non-shortable-underlying regime restricts the strategy to
long-CB positions with directional or mean-reversion entries.
**Source:** Zhang+Feng (2014) §一-§四 pp.1-12 (T+0 + shortable-vs-
non-shortable strategy regimes + mean-reversion framework).

```
   China-onshore CB T+0 arbitrage strategy surface

   +------------------------------------------------+
   |  Same-day round-trip trading + transfer (T+0)  |
   |  (codified in cb-china-csdc-settlement-        |
   |   mechanics; equities are T+1 on same exchange)|
   +------------------------------------------------+
                       |
        +--------------+--------------+
        |                             |
        v                             v
   shortable-underlying regime    non-shortable-underlying regime
   (融资融券 标的)                 (融资融券 标的 excluded)
        |                             |
        v                             v
   Strategy A: delta-neutral      Strategy B: long-only
   long-CB + short-stock          mean-reversion entries
   gamma-scalping (intraday       on 股性价值 / mean-reversion
   T+0 turnover allows P&L        signal; no short-stock
   capture from intraday          leg available
   volatility under positive
   gamma)
```

**Source:** Zhang+Feng (2014) §三 pp.6-9 (two regime cases);
Calamos (2003) §11 pp.260-300 (gamma-scalping framework);
DeSpiegeleer et al. (2014) §3.1-§3.3 pp.95-130 (delta-neutral
arbitrage on convertibles).

## Definition

The **T+0 arbitrage strategy regime** for Chinese onshore CBs
is defined by three structurally-distinct components.
**Source:** Zhang+Feng (2014) §三 pp.6-12; 安道全 (2023 3ed) §1.2-
§1.10 pp.4-92.

- **T+0 turnover dimension**: the same-day round-trip trading
  convention (codified in SZSE §五 / SSE compilation §三(一); see
  [cb-china-csdc-settlement-mechanics](./cb-china-csdc-settlement-mechanics.md))
  enables a CB position to be opened and closed within a single
  trading day. This is the structural feature that makes
  intraday gamma-scalping operational for CB strategies in
  China — the long-CB + short-stock leg can be unwound on the
  same day if the intraday price move is favourable. **Source:**
  Zhang+Feng (2014) §一 pp.1-3 (Chinese-market T+0 framing);
  安道全 (2023 3ed) §1.2-§1.4 pp.4-30 (T+0 turnover practitioner
  treatment).
- **Short-borrow dimension**: the 融资融券 framework restricts
  short-selling to a fixed set of qualifying underlying stocks.
  Zhang+Feng (2014) §三 pp.6-9 decomposes the strategy regime by
  this dimension: if the underlying stock is in the 融资融券
  pool, the holder can short it via the margin-broker channel
  and run a delta-neutral CB long + stock-short structure; if
  the underlying is excluded from the pool, short-borrow is
  unavailable and the strategy must be long-CB-only with a
  directional or mean-reversion entry. **Source:** Zhang+Feng
  (2014) §三 pp.6-12.
- **Mean-reversion dimension**: Zhang+Feng (2014) §二-§三 develop
  a mean-reverting framework for the CB-vs-fundamental-value
  spread, with a CB-specific 股性价值 (equity-value indicator)
  that quantifies how equity-like the CB currently trades. The
  arbitrage entry premise is that periods of large spread between
  CB price and the equity-value indicator tend to mean-revert in
  Chinese-CB cohorts that meet certain clause-structure conditions
  (no-put-back, no-dividend-protection, no-mandatory-下修).
  **Source:** Zhang+Feng (2014) §二-§三 pp.4-12.

The **strategy regimes** as defined by Zhang+Feng (2014) §三
pp.6-12 decompose into two cases by the short-borrow
availability dimension. Strategy A (shortable-underlying regime)
is a long-CB plus short-stock delta-neutral construction: the
position pays the intraday gamma-scalping P&L under positive
embedded-option gamma, plus the CB's coupon accrual minus the
short-stock carry cost, minus the CB's option theta; the T+0
turnover allows the entire structure to be opened and closed
within a single day, so liquidity-overnight risk is contained.
Strategy B (non-shortable-underlying regime) is long-CB only,
with entry triggered by a large spread between the current CB
price and the 股性价值 indicator; the exit is a directional
move back toward mean-reverting equilibrium or, alternatively,
a re-evaluation if the spread persists beyond the
practitioner-set holding horizon; the T+0 turnover supports
intraday entries and exits, but the strategy's P&L is
directional rather than delta-neutral.
**Source:** Zhang+Feng (2014) §三-§四 pp.6-12.

## Mathematical Reasoning

The Strategy A delta-neutral construction follows the standard
CB-arbitrage decomposition adapted to the Chinese-market T+0
context. **Source:** Zhang+Feng (2014) §三 pp.6-9; DeSpiegeleer
et al. (2014) §3.1-§3.3 pp.95-130.

```
   Strategy A delta-neutral P&L (schematic):

   Position:  +1 CB(F) at price P_CB
              −delta_CB * S shares of underlying stock
   where delta_CB = partial P_CB / partial S

   Intraday P&L = +(half * gamma_CB * (delta S)^2)     (gamma P&L from intraday move)
                  + accrual(CB coupon, theta_CB)         (carry net)
                  − carry(short stock, dividends)        (short-leg cost)

   T+0 allows: open AND close the whole structure within one trading day
                (no overnight short-stock funding cost if unwound intraday)
```

The intraday-gamma-scalping mechanic is the practitioner core
of Strategy A: under positive embedded-option gamma, any intraday
move in the underlying generates a half-gamma-squared P&L term
that compounds over multiple intraday entries. The T+0 turnover
is the structural feature that makes this compounding
operationally feasible — equity-only intraday strategies on the
same exchange are limited by the T+1 settlement convention.
**Source:** DeSpiegeleer et al. (2014) §3.1-§3.2 pp.95-115;
Calamos (2003) §11 pp.260-300 (gamma-scalping practitioner
description); Zhang+Feng (2014) §三 pp.6-9.

The Strategy B mean-reversion construction relies on the
**股性价值** (equity-value indicator) as the fundamental-value
proxy. **Source:** Zhang+Feng (2014) §二-§三 pp.4-12.

```
   Strategy B mean-reversion entry / exit (schematic):

   Entry signal:   P_CB << EQ_value_indicator(K_c, S, q, ...)
                     for a CB that meets clause conditions:
                       no-put-back AND no-mandatory-下修
                       AND no-dividend-conversion-adjustment

   Position:       +1 CB(F) at price P_CB
                   (no short leg; non-shortable underlying)

   Exit signal:    P_CB returns to EQ_value_indicator equilibrium
                   OR mean-reversion fails by holding-horizon
```

The clause-structure preconditions (no-put-back, no-dividend-
protection, no-mandatory-下修) are Zhang+Feng's empirical filter
for which Chinese-CB cohorts exhibit reliable mean-reversion
behaviour. Cohorts outside this filter exhibit weaker
mean-reversion and the strategy's entry premise breaks down.
**Source:** Zhang+Feng (2014) §三 pp.9-12.

The **short-borrow availability** constraint determines which
strategy applies. Strategy A applies when the underlying stock
is in the 融资融券 short-borrow pool — typically the largest-cap
A-shares with active broker-side inventory. Strategy B applies
when the underlying is excluded — typically smaller-cap A-shares
without short-borrow inventory; the strategy reduces to a
directional long-CB position with mean-reversion entry timing.
**Source:** Zhang+Feng (2014) §三 pp.6-12.

Asymptotic / regime behaviour of the strategy surface follows
three patterns. High-volatility regime: Strategy A's intraday
gamma-scalping P&L term dominates; the delta-neutral
construction's expected return per turn rises with realized
intraday volatility. Low-volatility regime: Strategy A's gamma
P&L shrinks; the carry-net term (coupon minus
short-stock-financing) dominates and the strategy may turn
negative if short-borrow financing exceeds CB coupon accrual.
Mean-reversion-failure regime: in Strategy B, if the CB-vs-EQ-
value spread persists beyond the holding horizon, the strategy
exits at unrealized loss (or holds through maturity into the
embedded-option payoff). The strategy surface itself stays
defined; only the realized P&L behaviour shifts across regimes.
**Source:** Zhang+Feng (2014) §四 pp.12-15; DeSpiegeleer et al.
(2014) §3.1-§3.3 pp.95-130.

## See Also

- [`cb-arbitrage-strategy.md`](cb-arbitrage-strategy.md) — generic CB arbitrage framework (delta-hedge construction + gamma-scalping mechanics) that Strategy A specializes to the Chinese-market T+0 + 融资融券 constraints
- [`cb-china-trading-mechanics.md`](cb-china-trading-mechanics.md) — base China-onshore CB trading mechanics that this card's strategy regimes operate within
- [`cb-china-csdc-settlement-mechanics.md`](cb-china-csdc-settlement-mechanics.md) — rule-layer codification of the T+0 same-day round-trip turnover convention that makes intraday gamma-scalping operational
- [`cb-greeks-delta-gamma-vega.md`](cb-greeks-delta-gamma-vega.md) — delta + gamma + vega definitions that the Strategy A delta-neutral construction uses

## Escalate to Raw When

Open Zhang+Feng (2014) directly for the China-specific academic
treatment of CB investment strategy under T+0 turnover + 融资融券
short-borrow constraints: §一 introduction + clause framework
(pp.1-3); §二 simulation modeling + theoretical pricing (pp.4-6);
§三 strategy-design under shortable-vs-non-shortable regimes +
mean-reversion framework + clause-structure filter (pp.6-12);
§四 sample-bond strategy-return back-testing (pp.12-15; this
card does NOT import the worked numeric back-testing tables per
Critical Rule 1). Open 安道全 (2023 3ed) §1.2-§1.10 pp.4-92 for
the Chinese-market practitioner treatment of T+0 turnover and
CB-specific arbitrage plays. Open 攻守 §2-§3 pp.17-48 for an
additional practitioner-handbook cross-check on T+0 arbitrage
strategies. Open DeSpiegeleer §3.1-§3.3 pp.95-130 for the
international-market delta-neutral CB arbitrage framework that
Strategy A specializes. Open Calamos §11 pp.260-300 for the
gamma-scalping practitioner description in the US-market context.
**Source:** Zhang+Feng (2014) §一-§四 pp.1-15; 安道全 (2023 3ed)
§1.2-§1.10 pp.4-92; 攻守 §2-§3 pp.17-48; DeSpiegeleer et al.
(2014) §3.1-§3.3 pp.95-130; Calamos (2003) §11 pp.260-300.
