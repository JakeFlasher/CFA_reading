---
Use when: explaining China onshore convertible-bond downward-conversion (下修) — the issuer's right (subject to shareholder vote) to lower the conversion strike `K_c`, the trigger conditions, and the dilution-vs-coupon-savings game theory
Primary raw source: Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf pp.100-200
Supporting sources:
  - Convertible_Bonds/classic_pricing_books_english/Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf pp.50-100
  - Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf pp.110-145
  - Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.25-83
  - Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf pp.16-26
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md
Out of scope: legal-disclosure timing of board resolutions, share-class-specific voting weights, voting-trustee abstention rules
Version family: 安道全 2014 2ed; Koziol 2004 1ed; DeSpiegeleer 2014 1ed; 安道全 2023 3ed (added v13a Round 3 ADD_SUPPORTING); 攻守 1ed PDF (added v13a Round 3 ADD_SUPPORTING)
CFA Relevance: extension
Source Stance: primary-anduquan
deliverable-ready: true
---

# China Convertible-Bond Downward Conversion (下修)

## Intuition

China onshore convertibles include a **downward-conversion** (下修)
clause that lets the issuer's board propose lowering the conversion
strike `K_c` after a stretch of share-price weakness. The proposal must
pass a shareholder vote (typically by two-thirds majority of voting
shareholders excluding the convertible's holders). The clause is the
issuer's lever to **prevent forced put** (回售) or **stretch the
maturity-equity-conversion option** when the share price has drifted far
below `K_c`. Because lowering `K_c` mechanically increases dilution, the
incumbent shareholders' incentive is to vote against — but the board's
fiduciary tradeoff is dilution vs. cash-redemption stress on the firm.
**Source:** 安道全 (2014) §5-§7 pp.100-200.

```
downward-conversion (下修) lifecycle:

  share price S(t)
       ^
       |\
       | \
   K_c |--+----------- current strike
       |   \
       |    \      M of N days < trigger threshold
       |     \      |
       |      \-----+--- board proposes K_c → K_c'
       |             \  (typical: 30 of last 30 days
       |              \  closing < 80% × K_c)
       |               +-- shareholder vote
       |                |
   K_c'|----------------+----- new strike (if approved)
       +---------------------------> t
```

## Definition

The **downward-conversion** (`下修`) provision in a typical China
onshore convertible prospectus carries the following parameter triple.
**Source:** 安道全 (2014) §5-§7 pp.100-150.

- **Trigger threshold** `β`: the share-price ratio below `K_c` that
  arms the board's right to propose. Typical practitioner value is
  `β = 80%`. Lower-quality issuers may set looser thresholds at `90%`.
  **Source:** 安道全 (2014) §5 pp.100-130.
- **Window length** `M-of-N`: the threshold-counting convention.
  Typical China value is `15-of-30` or `20-of-30` consecutive trading
  days closing below `β · K_c`. **Source:** 安道全 (2014) §5 pp.105-135.
- **Floor on the new strike** `K_c_floor`: the new strike `K_c'`
  cannot fall below the maximum of (a) the prior 20-day average share
  price and (b) the prior 1-day average share price. This floor
  prevents pathological dilution. **Source:** 安道全 (2014) §6
  pp.130-160.

The **shareholder-vote requirement** is the structural feature that
distinguishes Chinese 下修 from a generic call provision: the board may
propose `K_c'`, but the proposal must be ratified by a supermajority of
voting shareholders (typically two-thirds of those present at a
special general meeting, with convertible holders excluded from the
vote on conflict-of-interest grounds). **Source:** 安道全 (2014) §6
pp.130-160.

The clause is conceptually a **strategic-investor adjustment** in
Koziol's framework: the issuer side may revise the dilution coefficient
`q = F / K_c` upward in exchange for relaxing the holder's outside
option (the put). **Source:** Koziol (2004) §3 pp.50-100.

## Mathematical Reasoning

Let `q = F / K_c` denote the conversion ratio at issuance and
`q' = F / K_c'` denote the post-下修 ratio. Because `K_c' < K_c`, we have
`q' > q` (more shares per face on conversion). The board's net-of-下修
expected-PV optimization is given below. **Source:** Koziol (2004) §3
pp.50-100.

```
maximize over K_c':   −E^Q[ q' · S(τ) · D_rf(0, τ) ]   (dilution PV cost)
                       + E^Q[ Σ c · F · D_rf · 1{τ > t_k} ]   (coupon savings)
                       − P(forced put) · F · D_rf(0, T_put)   (put-avoidance)
```

The issuer's first-order condition trades dilution at the margin against
the avoided-put PV. **Source:** Koziol (2004) §3 pp.50-100. The
empirical regularity is that 下修 votes pass when the issuer is
approaching a put-eligible date and the put strike is close to par —
the board wants to lower the strike enough to make conversion the
equity-likely outcome. **Source:** 安道全 (2014) §6-§7 pp.130-200.

The **floor constraint** `K_c' ≥ max(S_avg_20, S_avg_1)` produces a
deterministic ratchet structure: the new strike cannot exceed the
recent share price, so the dilution boost is always weakly bounded
below by the minimum recent trading price `K_c' ≥ S_min,recent`.
**Source:** 安道全 (2014) §6 pp.130-160.

The **holder's response** to a 下修 proposal depends on the comparison
between (a) the new convertible value `V_new(S, t; K_c')` and (b) the
expected put exercise PV `E^Q[ P_put · D_rf(t, T_put) ]`: if
`V_new > E^Q[P_put · ...]`, the holder is indifferent or supportive of
conversion (which the 下修 makes more likely); otherwise the holder
prefers the put. **Source:** DeSpiegeleer et al. (2014) §4.2 pp.115-130
(mandatory-vs-optional framing transferred).

```
holder's preference threshold:

  V_new(S, t; K_c')   vs.   E^Q[ P_put · D_rf(t, T_put) ]
        |                            |
        |--- if V_new > RHS:          \
                holder favors 下修      |- bond keeps trading;
                                        |  bond floor reset
        |--- if V_new < RHS:          /
                holder prefers put     |- forced put if not
                                        |  blocked by 下修
```

Asymptotic behavior of the 下修 provision (regime cases below):
**Source:** 安道全 (2014) §5-§7 pp.100-200.

- `S → 0` deeply: the put becomes the dominant outside option;
  shareholders may approve aggressive 下修 (closer to floor) to keep the
  bond outstanding rather than face cash-redemption strain. **Source:**
  安道全 (2014) §7 pp.150-200.
- `S → K_c`: the trigger never arms; 下修 is dormant and the
  convertible behaves as a baseline optional CB. **Source:** 安道全
  (2014) §5 pp.100-130.
- **Pre-put-eligible period** with depressed `S`: the practitioner's
  empirical regularity is that 下修 votes are common in the 6-12
  months prior to a put-eligible date. **Source:** 安道全 (2014) §7
  pp.150-200.

## See Also

- [`cb-conversion-feature-mechanics.md`](cb-conversion-feature-mechanics.md) — base conversion mechanics that 下修 modifies
- [`cb-china-trading-mechanics.md`](cb-china-trading-mechanics.md) — base China-onshore mechanics
- [`cb-call-and-put-protection.md`](cb-call-and-put-protection.md) — holder put that 下修 is designed to forestall
- [`cb-china-call-redemption-rules.md`](cb-china-call-redemption-rules.md) — strong-call mirror provision (issuer-friendly side)

## Escalate to Raw When

Open 安道全 (2014) §5-§7 pp.100-200 directly for the China-specific
practitioner playbook on 下修 mechanics: typical board-proposal
patterns, vote-passing rates, post-下修 stock-price dynamics, the
empirical correlation with put-eligible dates. **Source:** 安道全
(2014) §5-§7 pp.100-200.

Open Koziol (2004) §3 pp.50-100 for the strategic-investor formal
analysis that derives the issuer's 下修-decision rule as a Stackelberg
game between issuer and holder. **Source:** Koziol (2004) §3 pp.50-100.

Open DeSpiegeleer §4.2 pp.115-130 for the mandatory-vs-optional payoff
decomposition that adapts to the post-下修 strike-shift case.
**Source:** DeSpiegeleer et al. (2014) §4.2 pp.115-130.
