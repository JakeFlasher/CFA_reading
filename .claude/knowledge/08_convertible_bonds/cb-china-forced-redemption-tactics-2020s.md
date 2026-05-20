---
Use when: explaining the China-market **复式兌现** tactical playbook around forced-redemption (强赎) events — the holder-side sell-and-buy-back discipline that anchors the strong-call trigger price as a reliable cash-out point and treats below-trigger dips as low-cost re-entries
Primary raw source: Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.171-298
Supporting sources:
  - Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf pp.80-150
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-call-redemption-rules.md
  - .claude/knowledge/08_convertible_bonds/cb-china-strong-call-game-theory.md
  - .claude/knowledge/08_convertible_bonds/cb-china-three-line-duplex-strategy.md
  - .claude/knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md
Out of scope: prospectus-level redemption-price accretion + corporate-action call-rule machinery (covered by cb-china-call-redemption-rules); issuer-side strong-call game-theoretic equilibrium (covered by cb-china-strong-call-game-theory); broker-level conversion-handling logistics; retail-tax filing
Version family: 安道全 2023 3ed; 安道全 2014 2ed
CFA Relevance: extension
Source Stance: primary-anduquan-3ed
deliverable-ready: true
---

# China Convertible Bond — 复式兌现 Tactics Around the 强赎 Trigger (post-2014 case studies)

## Intuition

The mechanics card
[`cb-china-call-redemption-rules.md`](./cb-china-call-redemption-rules.md#definition)
covers the strong-call (强赎) rule. This card covers the
**holder-side tactical** discipline 安道全 develops around that
rule in Ch.5 (周报撷英, weekly-note retrospectives 2018-2022):
how to sell at the strong-call trigger, how to re-enter on
below-trigger dips, and how to keep the discipline through false-
trigger near-misses. The author's framing is summarized as
"在到期价值内（尽量低价）买入，并坚持持有到强赎触収线以上"
("buy within maturity value, hold until above the strong-call
trigger"). **Source:** 安道全 (2023 3ed) Ch.5 pp.171-189.

```
   conceptual playbook timeline:

      price
        │
        │  ─── 强赎触収线 (~130 RMB) ───  → 复式兌现 (SELL)
        │           ↑ ↓
        │     post-sell dip
        │           ↓
        │     etalonge-quantity buy-back below 130 (LOWER COST)
        │           ↓
        │  ─── 建仓 / 三线 region ────  → buy buy buy
        ▼ time
```

## Definition

The author defines **复式兌现** as a holder-side action paired
with the 三线—复式 framework's sell-side line (typically near 130
RMB; see
[`cb-china-three-line-duplex-strategy.md`](./cb-china-three-line-duplex-strategy.md#definition)).
The discipline has three elements. **Source:** 安道全 (2023 3ed)
Ch.5 §10 pp.198-213.

- **Sell on trigger.** When the CB price touches the strong-call
  trigger, the holder treats this as the strategy's pre-committed
  exit. No effort is spent predicting whether the call will be
  invoked; the trigger itself is the action signal. **Source:**
  安道全 (2023 3ed) Ch.5 §10 pp.200-213.
- **Equal-quantity buy-back below trigger.** If the price retraces
  below the trigger after the sell, the holder buys back the same
  quantity at the lower price; the round-trip lowers the cost
  basis for the rest of the strategy. The author labels the
  ordering rule "**先复式兌现, 再等量 (一次或分批) 买回**" — sell
  first, then re-enter equal-quantity. **Source:** 安道全 (2023
  3ed) Ch.5 §10 pp.198-200.
- **Hold through near-misses.** If the price comes close to but
  does not cross the trigger (e.g., touches 129 then retraces),
  the position stays put. The author writes: "持有, 就是对它们
  能够达成强赎触収线价栺, 在概率丆是认可的" — "to hold IS the
  endorsement that this CB will eventually touch the trigger over
  its remaining life." **Source:** 安道全 (2023 3ed) Ch.5
  §10 pp.198-199.

```
   per-CB action map (qualitative):

      price ≥ 强赎触収线          →  复式兌现 (sell)
      price falls back below     →  等量 buy-back (lower basis)
      price between 三线 and trigger →  hold; ignore noise
      price ≤ 三线 (建仓线)        →  fill per cap schedule
```

The author also articulates the strategy's worst-case stance with
"两个不介意" (two non-cares): "不介意满仓以后出现更低价栺，
不介意满仓后出现更好的可转债" — don't mind that a lower price may
appear after you've filled position, don't mind that a better CB
candidate appears after you've committed. **Source:** 安道全 (2023
3ed) Ch.5 pp.162.

## Mathematical Reasoning

The discipline is **rule-based, not probability-weighted**. The
author explicitly rejects forecasting whether the call will be
invoked on this trigger touch; the rule fires the same way
regardless. The author's stated buy-back rule is plain: after the
trigger-touch sell, if the price retraces back below the trigger,
buy back the **same quantity** (one shot or in slices) at the
lower price; the round-trip lowers the cost basis on the
re-acquired CB. The order matters because the buy-back price is
unknown ex ante — the discipline says NEVER to skip the sell on
the chance of a more advantageous re-entry. **Source:** 安道全
(2023 3ed) Ch.5 §10 pp.198-200.

The author's claim about the strategy's robustness is empirical
not theoretical. The Ch.5 retrospective entries (dated 2018-2022)
illustrate the rule applied through multiple CB life-cycles:
straight-shot trigger hits (e.g., 丅一转债, 东财转债, 常熟转债)
where the sell completes cleanly; oscillating cases (e.g., 蓝标
转债, 曙光转债, 隆基转债, 景旺转债) where the round-trip equal-
quantity buy-back lowers the basis multiple times; and
near-misses where the patience to wait pays off later. The author
treats the rule's robustness as a function of the asymmetry
inherent to the Chinese CB market (most CBs eventually touch the
trigger because the structural distribution concentrates on
strong-call exit), not as a function of issuer-specific
forecasts. **Source:** 安道全 (2023 3ed) Ch.5 pp.171-220.

## See Also

- [`cb-china-call-redemption-rules.md`](./cb-china-call-redemption-rules.md#definition)
  — the rule mechanics this card complements with holder-side
  tactics.
- [`cb-china-strong-call-game-theory.md`](./cb-china-strong-call-game-theory.md#intuition)
  — the issuer-side strategic-call equilibrium that explains why
  the trigger is a reliable cash-out anchor.
- [`cb-china-three-line-duplex-strategy.md`](./cb-china-three-line-duplex-strategy.md#mathematical-reasoning)
  — the 三线—复式 framework whose sell-side line this card
  operationalizes.
- [`cb-conversion-feature-mechanics.md`](./cb-conversion-feature-mechanics.md#definition)
  — the conversion mechanics that underpin the sell-at-trigger
  decision.

## Escalate to Raw When

Open 安道全 (2023 3ed) Ch.5 pp.171-298 directly when the reader
needs the specific 2018-2022 周报撷英 case studies (e.g., the
丅一 / 东财 / 常熟 / 蓝标 / 曙光 / 隆基 examples) or the
author's reflections on discipline through individual CB
life-cycles. **Source:** 安道全 (2023 3ed) Ch.5 pp.171-298.

Open 安道全 (2023 3ed) Ch.5 §10 pp.198-213 specifically when
applying the **复式兌现** + **equal-quantity buy-back** mechanics
to a live CB; that section also covers the 三-state action map
this card collapses to summary form. **Source:** 安道全 (2023
3ed) Ch.5 §10 pp.198-213.
