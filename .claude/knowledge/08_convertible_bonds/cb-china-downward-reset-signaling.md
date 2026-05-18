---
Use when: explaining the strategic and signaling layer of China onshore convertible-bond downward-conversion (下修) — the issuer's optimization of the dilution-vs-coupon-savings-vs-put-avoidance tradeoff, the holder's response and abstention-vote dynamics, the asymmetric-information framing, and the empirical pre-put-eligible-date timing pattern (the mechanics layer lives in cb-china-downward-conversion)
Primary raw source: Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.25-83
Supporting sources:
  - Convertible_Bonds/classic_pricing_books_english/Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf pp.50-100
  - Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf pp.100-200
  - Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf pp.16-26
  - Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf pp.110-145
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-downward-conversion.md
  - .claude/knowledge/08_convertible_bonds/cb-call-and-put-protection.md
  - .claude/knowledge/08_convertible_bonds/cb-china-call-redemption-rules.md
Out of scope: mechanical clause definition (trigger threshold, M-of-N window, strike floor, vote rule — covered in cb-china-downward-conversion); empirical recovery-rate estimation across the 下修 cohort; per-issuer prospectus-language variation
Version family: 安道全 2023 3ed (current primary); Koziol 2004 1ed (migrated here from cb-china-downward-conversion in v13a Round 4 scope-trim); 安道全 2014 2ed; 攻守 1ed PDF; DeSpiegeleer 2014 1ed
CFA Relevance: extension
Source Stance: primary-anduquan-3ed
topic_area: convertible_bonds
deliverable-ready: true
---

# China Convertible-Bond Downward-Reset Signaling and Game Theory

## Intuition

The mechanical 下修 clause (see [cb-china-downward-conversion](./cb-china-downward-conversion.md))
gives the issuer's board a contractual lever to lower the conversion
strike `K_c` after share-price weakness, subject to a supermajority
shareholder vote (convertible holders abstain). The **strategic** and
**signaling** content is when and why the board chooses to pull the
lever, what the announcement reveals about the issuer's outlook, and
how holders respond. This card carries that strategic layer — the
issuer's optimization over the dilution-vs-coupon-savings-vs-put-
avoidance tradeoff, the holder's response, asymmetric-information
signaling, and the empirical pre-put-eligible-date timing pattern.
**Source:** 安道全 (2023 3ed) §3-§5 pp.25-83; Koziol (2004) §3
pp.50-100.

```
issuer's 下修 strategic decision (game theory layer)

           depressed S << K_c, put-eligible date approaching
                                 │
                                 ▼
          ┌──────────────────────────────────────────────┐
          │  Option A: do nothing                        │
          │    → holders likely exercise put             │
          │    → forced cash redemption                  │
          │    → cash-flow + balance-sheet strain        │
          │                                              │
          │  Option B: propose 下修                       │
          │    → shareholders vote (CB holders abstain)  │
          │    → if approved: K_c' < K_c                 │
          │       → dilution increases (q' > q)          │
          │       → equity-route conversion likelier     │
          │       → put avoided                          │
          │       → market may infer issuer's outlook    │
          │         (signaling channel)                  │
          └──────────────────────────────────────────────┘
                                 │
                                 ▼
              issuer trades dilution PV cost
              against coupon-savings PV + put-avoidance PV
              (the "Koziol-style" strategic-investor optimization)
```

## Definition

The 下修 strategic decision is governed by three jointly-determined
quantities at the issuer level: (a) the **dilution PV cost** of the
proposed strike reduction, (b) the **coupon-savings PV** if the post-
reset conversion completes earlier than scheduled, and (c) the
**put-avoidance PV** if the reset blocks an otherwise-imminent put
exercise. On the holder side, the decision is whether to accept the
post-reset CB value `V_new(S, t; K_c')` over the put-exercise PV
`E^Q[P_put · D_rf(t, T_put)]`. **Source:** 安道全 (2023 3ed) §4 pp.45-83;
Koziol (2004) §3 pp.50-100 (strategic-investor framework migrated here
from the cb-china-downward-conversion card in v13a Round 4 scope-trim);
DeSpiegeleer et al. (2014) §4.2 pp.115-130 (post-strike-shift CB
valuation).

## Mathematical Reasoning

The issuer's net-of-下修 expected-PV optimization decomposes into the
three components above, schematically. **Source:** Koziol (2004) §3 pp.50-100; 安道全 (2023 3ed) §4-§5 pp.45-83.

```
maximize over K_c':  −E^Q[ q' · S(τ) · D_rf(0, τ) ]   (dilution PV cost)
                      + E^Q[ Σ c · F · D_rf · 1{τ > t_k} ]   (coupon-savings PV)
                      − P(forced put) · F · D_rf(0, T_put)   (put-avoidance PV)
       subject to:  K_c' ≥ max(S_avg_20, S_avg_1)   (floor constraint)
                    K_c' ≤ K_c                        (downward only)
```

The first-order condition trades marginal dilution against marginal
put-avoidance. The empirical regularity is that 下修 votes pass when
the issuer is approaching a put-eligible date AND the put strike is
close to par — the board wants to lower the strike enough to make
conversion the equity-likely outcome before the put binds. **Source:**
Koziol (2004) §3 pp.50-100; 安道全 (2023 3ed) §4-§5 pp.45-83.

The **holder's response** to a 下修 proposal depends on the comparison
between (a) the new convertible value `V_new(S, t; K_c')` and (b) the
expected put exercise PV. The pre-vote signaling channel modifies the
naive comparison: when the board chooses to propose 下修, it implicitly
reveals private information about the issuer's outlook (chief among
which: that the board believes the company will be able to honor the
diluted-share trajectory rather than face cash-redemption stress).
**Source:** 安道全 (2023 3ed) §4 pp.45-83; DeSpiegeleer et al. (2014)
§4.2 pp.115-130 (mandatory-vs-optional framing transferred to the
post-reset case).

```
holder's vote-window decision tree:

  下修 announced
     │
     ▼
  compare V_new(S, t; K_c') vs. E^Q[P_put · D_rf(t, T_put)]
     │
     ├── if V_new > put PV: holder favors 下修
     │   (bond keeps trading; bond floor reset; signaling positive)
     │
     └── if V_new < put PV: holder prefers put
         (forced put if not blocked by 下修; signaling negative)
```

Asymptotic behavior of the **strategic** 下修 in the Chinese-market
context follows three regime cases. Pre-put-eligible period with
depressed `S`: 下修 votes are most common in the 6-12 months prior
to a put-eligible date (the empirical regularity documented across the
post-2014 Chinese-CB sample). Deep S<<K_c (no put-eligible date
within horizon): 下修 is rarer because put-avoidance PV is zero; the
issuer is choosing between dilution cost and continued debt-route
accrual. S→K_c (trigger never arms): 下修 dormant; signaling channel
inactive. **Source:** 安道全 (2023 3ed) §5 pp.55-83; 安道全 (2014)
§7 pp.150-200 (Chinese-market empirical pre-put-eligible-date pattern).

The **issuer's signaling tradeoff** has a clean intuition: pulling 下修
preserves the bond's continued equity-route option (good for the board
if it believes share price can recover), but the act of pulling
implicitly reveals that the board no longer thinks share price will
recover on its own — a negative signal that may itself depress S
further. The empirical resolution of this tension is what makes 下修
decisions strategically informative rather than mechanical, and is the
focus of the asymmetric-information academic literature on Chinese-CB
reset behaviour (e.g., the Martin / Qiu / Zhang 2015 paper to be
acquired in a future round and added to Supporting). **Source:**
Koziol (2004) §3 pp.50-100; 攻守 §2 pp.16-26 (Chinese-market 下修
practitioner cross-check).

## See Also

- [`cb-china-downward-conversion.md`](cb-china-downward-conversion.md) — the mechanical 下修 clause (trigger threshold, M-of-N window, strike floor, shareholder-vote supermajority) that this card's strategic layer sits on top of
- [`cb-call-and-put-protection.md`](cb-call-and-put-protection.md) — the holder put right whose avoidance is the issuer's chief reason for proposing 下修
- [`cb-china-call-redemption-rules.md`](cb-china-call-redemption-rules.md) — the issuer-side counterpart (强赎); the 下修-and-强赎 are jointly the contractual game-theoretic surface

## Escalate to Raw When

Open 安道全 (2023 3ed) §4-§5 pp.45-83 directly for the China-specific
practitioner playbook on 下修 strategic decisions: typical board-
proposal patterns, vote-passing rates, post-下修 stock-price dynamics,
and the empirical correlation with put-eligible dates. Open Koziol
(2004) §3 pp.50-100 for the strategic-investor formal analysis that
derives the issuer's 下修-decision rule as a Stackelberg game between
issuer and holder. Open DeSpiegeleer §4.2 pp.115-130 for the
mandatory-vs-optional payoff decomposition that adapts to the post-
下修 strike-shift case. Open 安道全 (2014) §7 pp.150-200 for the
pre-2018 baseline practitioner language on 下修-vote-rate observations.
Open 攻守 §2 pp.16-26 for the cross-check practitioner-handbook
treatment of 下修 in the broader Chinese-CB clause-game-play ecosystem.
**Source:** 安道全 (2023 3ed) §4-§5 pp.45-83; Koziol (2004) §3
pp.50-100; DeSpiegeleer et al. (2014) §4.2 pp.115-130; 安道全 (2014)
§7 pp.150-200; 攻守 §2 pp.16-26.
