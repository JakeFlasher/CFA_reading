---
Use when: explaining the China-market **下修博弈 (downward-revision-game)** convertible-bond strategy as 攻守 defines it — a taxonomy of three event categories (被动下修 / 主动下修 / 特殊事件博弈) plus specific selection criteria for candidates, distinct from the mechanics card which covers the corporate-action rules
Primary raw source: Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf pp.63-86
Supporting sources:
  - Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.97-149
  - Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf pp.100-200
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-downward-conversion.md
  - .claude/knowledge/08_convertible_bonds/cb-china-downward-reset-signaling.md
  - .claude/knowledge/08_convertible_bonds/cb-conversion-premium.md
Out of scope: corporate-action filing timelines + shareholder-vote mechanics + downward-reset rule machinery (all covered by cb-china-downward-conversion); cross-investor signaling-game payoff structure under partial reset (covered by cb-china-downward-reset-signaling); legal-disclosure timing; prospectus-level vote-weight rules
Version family: 攻守 2020 1ed; 安道全 2023 3ed; 安道全 2014 2ed
CFA Relevance: extension
Source Stance: primary-tao-tao-hai
deliverable-ready: true
---

# China Convertible Bond — 下修博弈 (Downward-Revision Game) Strategy

## Intuition

The mechanics card
[`cb-china-downward-conversion.md`](./cb-china-downward-conversion.md#definition)
covers the rules: who can trigger 下修, what shareholder vote is
required, how `K_c` is recomputed. This card answers the
orthogonal question: given the rules, when does the issuer
actually invoke 下修, and how do investors position into the
event? 攻守 classifies 下修 events by who is driving and why,
yielding a three-category taxonomy with specific candidate-
selection criteria per category. **Source:** 攻守 (2020) Ch.4
§6 pp.71-73.

```
   conceptual event taxonomy:

      ┌────────────────────────────────────┐
      │  被动下修 (passive / forced):       │
      │    avoid put-back trigger          │
      │    avoid additional put-back       │
      ├────────────────────────────────────┤
      │  主动下修 (proactive):              │
      │    push-to-conversion              │
      │    allottee self-rescue            │
      ├────────────────────────────────────┤
      │  特殊事件博弈 (special-event game): │
      │    e.g., 减资 (capital reduction)   │
      └────────────────────────────────────┘
```

## Definition

The author enumerates three event categories with explicit
candidate-selection criteria for each. **Source:** 攻守 (2020)
Ch.4 §6 pp.71-73.

- **被动下修 — avoid put-back (避免回售).** Issuer reduces `K_c`
  to keep conversion value above the put-back trigger. Candidate
  filter: ≥ 4 years since listing AND conversion value < 70 RMB.
  **Source:** 攻守 (2020) Ch.4 §6 pp.71-72.
- **被动下修 — avoid additional put-back (触发附加回售条款).**
  Triggered when the issuer changes the use of fundraised
  capital; investors gain a put-back right tied to that change.
  Issuer often pre-empts by revising `K_c` aggressively.
  **Source:** 攻守 (2020) Ch.4 §6 pp.72.
- **主动下修 — push-to-conversion (促使转股).** Some issuers
  revise even without put-back pressure, signaling strong
  intent. Bank CBs with PB > 1 are the prototypical case (bank
  must convert to top up regulatory capital). Joint candidate
  filter: ①strong stated revision intent; ②stock price below the
  下修 threshold; ③正股 PB > 1, ideally > 1.3; ④controlling
  shareholder selling its CB position to clear voting-rights
  conflicts. **Source:** 攻守 (2020) Ch.4 §6 pp.72.
- **主动下修 — allottee self-rescue (配售方自救).** Underwriters
  or controlling shareholders end up over-allocated at issuance
  when the CB trades long-term below face; the issuer revises to
  lift price above face so the over-allocation can exit at a
  profit. Joint candidate filter: ①CB long-term below face;
  ②controlling shareholder OR underwriter holds ≥ 20% of the
  outstanding CB. **Source:** 攻守 (2020) Ch.4 §6 pp.72.
- **特殊事件博弈 — special-event game.** Examples include
  corporate **减资 (capital reduction)** invoking the put-back
  right under PRC Company Law Article 177 (within 45 days of
  the reduction announcement). The author cites the 2019 洪涛
  + 永鼎 cases where an outside CB holder triggered the
  put-back-right negotiation that forced the issuer to revise
  `K_c` downward to settle. **Source:** 攻守 (2020) Ch.4
  §6 pp.73.

```
   per-category candidate filter (qualitative):

      被动 — avoid put-back:        ≥4 yr listed & V < 70 RMB
      被动 — additional put-back:   issuer changed use-of-funds
      主动 — push-to-conversion:    bank w/ PB>1; intent signals
      主动 — allottee self-rescue:  ≥20% holdings + below face
      特殊事件:                     减资 (Co. Law §177) etc.
```

## Mathematical Reasoning

The strategy is a **rule-based event-classification scheme**: the
author enumerates which issuer behaviors precede a 下修 announcement
and which candidate features identify a CB whose issuer is on the
edge of one of those behaviors. The "math" lives in the
classification rules, not in any closed-form probability or payoff
formula — the cited pages do not state a `p_revise` or an
expected-return model. **Source:** 攻守 (2020) Ch.4 §6 pp.71-73.

The 被动 category groups events the issuer cannot avoid: the
put-back arithmetic of the prospectus forces a `K_c` reduction
when the conversion-value falls below the put-back trigger, and
the use-of-funds change adds a second put-back right that the
issuer pre-empts by revising. The 主动 category groups events
where the issuer initiates: a bank with PB > 1 needs the conversion
to top up regulatory capital; an over-allocated underwriter or
controlling shareholder needs the CB above face to exit. The
特殊事件 category groups corporate actions (e.g., 减资 capital
reductions) where outside CB holders assert PRC Company Law
Article 177 put-back rights and the issuer settles via 下修.
**Source:** 攻守 (2020) Ch.4 §6 pp.71-73.

The card preserves this taxonomy and the per-category candidate
filters but omits the per-CB numerical case-study returns per
Critical Rule 1. **Source:** 攻守 (2020) Ch.4 §6 pp.71-73.

## See Also

- [`cb-china-downward-conversion.md`](./cb-china-downward-conversion.md#definition)
  — the mechanics card describing rules and shareholder vote.
- [`cb-china-downward-reset-signaling.md`](./cb-china-downward-reset-signaling.md#intuition)
  — the partial-reset signaling-game payoff structure separating
  passive (被动) from active (主动) issuer behavior.
- [`cb-conversion-premium.md`](./cb-conversion-premium.md#definition)
  — the `π = (P − V)/V` premium that this event re-anchors.

## Escalate to Raw When

Open 攻守 (2020) Ch.4 §6 pp.71-73 directly when the reader needs the
specific worked case studies the author cites (江银 + 无锡 +
常熟 + 洪涛 + 永鼎 + 蓝思) or the per-category filter conditions
applied to a real prospectus. **Source:** 攻守 (2020) Ch.4
§6 pp.71-73.

Open 安道全 (2014) §4-§5 pp.100-200 when the reader needs the
mechanics of `K_c` recomputation under the prospectus's stated
revision rule (this card focuses on event-classification, not
arithmetic). **Source:** 安道全 (2014) §4-§5 pp.100-200.
