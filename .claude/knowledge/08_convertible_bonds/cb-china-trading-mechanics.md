---
Use when: explaining China onshore convertible-bond trading mechanics — face/lot conventions, T+0 settlement, daily price-limit rules, and how these differ from US-style listed convertibles
Primary raw source: Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf pp.20-100
Supporting sources:
  - Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf pp.50-90
  - Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.95-130
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md
  - .claude/knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md
Out of scope: China-specific call-redemption rules (separate card), down-conversion mechanics (separate card), regulatory filing requirements
Version family: 安道全 2014 2ed; Zubulake 1ed; Calamos 2003 1ed
CFA Relevance: extension
Source Stance: primary-anduquan
deliverable-ready: true
---

# China Convertible-Bond Trading Mechanics

## Intuition

China onshore convertibles (可转债) trade on the Shanghai and Shenzhen
exchanges with a set of mechanics that materially differ from US-style
listed CBs. Three differences matter most for the arbitrageur and the
buy-and-hold investor: **T+0 settlement** (a CB bought today can be sold
today, unlike stocks which are T+1), **daily price-limit rules** that
differ between the bond and its underlying share, and **lot conventions**
that fix the unit of trading at one bond per lot rather than per share.
**Source:** 安道全 (2014) §1-§3 pp.20-60.

```
US listed CB                       China onshore CB (可转债)
   |                                  |
   |- next-day settlement             |- same-day round-trip allowed
   |- one bond is the face unit       |- one bond is the face unit (面值)
   |- round-lot varies by issue       |- one lot fixes the bond count (一手)
   |- no daily price cap by default   |- intraday move triggers exchange
   |  (circuit breakers ad hoc)       |  suspension at practitioner caps
   |- equity short usually borrowable |- equity short typically gated
```

## Definition

The mechanics below summarize the practitioner-quoted conventions for
exchange-listed China onshore convertibles. **Source:** 安道全 (2014) §1-§3
pp.20-60; Zubulake §3 pp.50-90.

- **Face per unit** `F`: every issued bond has a fixed RMB face; prices are
  quoted "per bond" against the face anchor, so a bond trading at "120"
  means 120% of face per bond. **Source:** 安道全 (2014) §1 pp.20-30.
- **Lot size**: one **lot** is a fixed number of bonds (`1 手 = 10 张`),
  i.e. ten bonds. Most retail trading is in single-lot increments.
  **Source:** 安道全 (2014) §1 pp.25-35.
- **Settlement** (`T+0`): a bond purchased on a trade date `τ` can be sold
  the same day; cash settles on the next business day. This contrasts
  with the underlying share, which is next-business-day settlement (sale
  proceeds available the day after). The asymmetry has practical
  implications for arbitrage hedging — a hedged short-stock leg cannot be
  unwound the same day as a CB purchase. **Source:** 安道全 (2014) §2
  pp.40-55.
- **Daily price limits**: while individual stocks are subject to fixed
  daily limits (board-dependent), exchange-listed convertibles do not
  have a hard daily cap but trigger temporary trading suspensions when
  intraday moves cross practitioner-quoted thresholds. **Source:** 安道全
  (2014) §2 pp.55-80.
- **Conversion timing**: holders may submit conversion orders on any
  trading day after the conversion-eligible start date `T_conv_start`
  (typically six months after issuance). Conversion settles on the next
  business day in the underlying share. **Source:** 安道全 (2014) §3
  pp.60-80.
- **No fractional shares**: the conversion ratio `q = F / K_c` is rounded
  down per holder; residual face value is paid in cash. This is consistent
  with the rounding behavior described in the
  [conversion-mechanics card](./cb-conversion-feature-mechanics.md#definition).
  **Source:** 安道全 (2014) §3 pp.80-100.

The trading-mechanics rules **do not** alter the issuer's contractual
embedded options (call, put, downward-conversion). Those are governed by
prospectus and are covered by the related cards on
[issuer-call mechanics](./cb-call-and-put-protection.md#definition) and
the China-specific call/down-conversion cards (later batch).
**Source:** 安道全 (2014) §3 pp.80-100.

## Mathematical Reasoning

The settlement asymmetry between bond and stock changes the arbitrageur's
cash-flow timing but not the steady-state hedge math. **Source:** 安道全
(2014) §2 pp.40-55. Specifically, if the trader purchases `M` face of CB
on trade date `τ` (settles next day) and shorts `Δ_S · M` shares on the
same trade date (also next-day settlement), the cash-balance impact
matches the settlement-conventional case discussed in the
[arbitrage-strategy card](./cb-arbitrage-strategy.md#mathematical-reasoning).
However, an intraday close-out of the CB leg on the same day as the
opening trade (allowed under same-day round-trip rules) cannot be matched
by a same-day close of the stock leg (next-day rule). This asymmetry
matters for **scalping** strategies but not for **buy-and-hold-plus-
delta-hedge** strategies. **Source:** 安道全 (2014) §2 pp.40-80.

The price-limit rule is **soft**: trading is suspended rather than capped.
A bond that has moved >20% intraday simply cannot be traded for the
remaining session, but the next day's open is unconstrained. This differs
from US listed convertibles, which have no intraday cap absent ad-hoc
circuit-breaker triggers. **Source:** 安道全 (2014) §2 pp.55-80;
Zubulake §3 pp.50-90.

The lot-size convention `10 bonds = 1 lot` interacts with the conversion
ratio `q = F / K_c`. A holder converting one lot of face `1,000 RMB` at
strike `K_c` receives `floor(1,000 / K_c)` shares plus residual cash for
the rounding remainder. This is the practitioner intuition that
"conversion is share-discrete; the residual settles in cash". **Source:**
安道全 (2014) §3 pp.80-100.

Asymptotic regimes for China-onshore CBs (cases below). **Source:**
安道全 (2014) §1-§3 pp.20-100; Calamos (2003) §6 pp.95-130.

- **Low-vol bull regime**: many CBs trade well above face (e.g. >120) for
  long stretches, sustained by retail demand and the absence of effective
  short-selling on the underlying. **Source:** 安道全 (2014) §1-§3
  pp.20-100.
- **Forced-conversion regime**: when the issuer triggers a strong-call
  redemption (covered in the China call-redemption card, later batch),
  the bond price collapses toward parity within a single trading window.
  **Source:** 安道全 (2014) §3 pp.80-100.
- **Distressed regime**: low-credit issuers see secondary-market liquidity
  shrink dramatically; bid-ask spreads widen and the bond floor is poorly
  enforced because the implied stock-borrow market is illiquid. **Source:**
  Calamos (2003) §6 pp.95-130 (general distressed-CB framing transferred
  to the China context per 安道全 §3 pp.80-100).

## See Also

- [`cb-bond-anatomy-and-cashflows.md`](cb-bond-anatomy-and-cashflows.md) — face, coupon, maturity contracted in prospectus
- [`cb-conversion-feature-mechanics.md`](cb-conversion-feature-mechanics.md) — base conversion exercise rules
- [`cb-call-and-put-protection.md`](cb-call-and-put-protection.md) — issuer call / holder put structure (trigger forms)
- [`cb-arbitrage-strategy.md`](cb-arbitrage-strategy.md) — hedge-ratio mechanics that the T+0 asymmetry interacts with

## Escalate to Raw When

Open 安道全 (2014) §1-§3 pp.20-100 directly for the China-onshore
practitioner playbook: lot conventions, settlement timeline, intraday
suspensions, and conversion-day mechanics. **Source:** 安道全 (2014)
§1-§3 pp.20-100.

Open Zubulake §3 pp.50-90 for the cross-jurisdictional comparison
(US, Europe, Japan, China) of trading and settlement mechanics.
**Source:** Zubulake §3 pp.50-90.

Open Calamos (2003) §6 pp.95-130 for the practitioner's framing of
illiquid / distressed CB trading dynamics that transfer to the China
distressed regime. **Source:** Calamos (2003) §6 pp.95-130.
