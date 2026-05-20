---
Use when: explaining how the post-2014 Chinese convertible-bond default cohort maps onto a life-cycle credit-risk taxonomy — issuer credit-quality downshift, four-stage exposure (上市初期 / 转股期 / 强赎促进 / 最后两个计息年度), and the case-by-case attribution of which workout-ladder rung each defaulted issuer ended on
Primary raw source: 20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf pp.1-9
Supporting sources:
  - 20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf pp.1-15
  - 20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-2025-h1-default-review-h2-outlook.pdf pp.1-15
  - 20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII/nafmii-2025-china-bond-market-reform-development-report.pdf pp.30-50
  - 20_Chinese_Convertible_Bonds_Research/court_judicial/spc-bond-disputes-symposium-2020.pdf pp.1-10
  - Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf pp.100-200
  - Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.130-170
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-distressed-workouts.md
  - .claude/knowledge/08_convertible_bonds/cb-default-and-recovery.md
  - .claude/knowledge/08_convertible_bonds/cb-credit-spread-machinery.md
Out of scope: quantitative recovery-rate estimation across the default cohort (covered by sibling [`fi-chinese-cb-recovery`](../06_fixed_income_and_credit/fi-chinese-cb-recovery.md) under subcorpus 06); cross-vertical operational-risk attribution from a risk-management perspective (covered by sibling [`rm-chinese-cb-default-cohort-attribution`](../11_risk_management/rm-chinese-cb-default-cohort-attribution.md) under subcorpus 11); per-issuer prospectus-level term-sheet analysis
Version family: NAFMII Dajia 2024 (李苍慧, 李志博, 刘德元, 张承刚); Lianhe Ratings 2025 (杨学慧, 王阳); Supreme People's Court 2020 minutes; Lando 2004 1ed; Calamos 2003 1ed
CFA Relevance: extension
Source Stance: primary-nafmii-dajia
topic_area: convertible_bonds
deliverable-ready: true
---

# China CB Default Cohort: Life-cycle Credit-Risk Attribution

## Intuition

Through 2023, China's onshore CB market displayed a **zero formal-default
record**, sustained by the conversion-route exit pattern: most issuers
either successfully promoted equity-route conversion (via 下修 + 强赎)
or used residual cash to honour 回售 / 到期赎回 obligations on the
non-converted residual. The post-2014 distressed cohort (蓝盾 / 鸿达 /
搜特 / 全筑 / 蓝盾退债 / 搜特退债, plus the 2024-2025 wave) shows that
this norm broke when **issuer credit deteriorated faster than the
conversion option could capture residual equity value**. The Dajia AM
credit desk frames the systematic risk via a four-stage life-cycle
taxonomy. **Source:** Dajia AM (2024) §I pp.1-3 (NAFMII Vol.142).

```
CB life-cycle credit-risk taxonomy (Dajia AM 2024)

  Stage 1: 上市初期 (initial listing window)
     |        - debt-like behaviour; investors face credit risk
     |        - similar to ordinary corporate bonds
     |        - default not yet structurally feasible (conversion option
     |          dormant until +6 months)
     ▼
  Stage 2: 转股期 (conversion window, post +6 months)
     |        - equity-like behaviour as S → K_c
     |        - issuer pulls 下修 / 强赎 (Lianhe's Rung 1) to promote
     |          conversion
     |        - debt-route credit risk receding if conversion succeeds
     ▼
  Stage 3: 强赎促进 (strong-call-promoted conversion)
     |        - if promotion succeeds, CB exits via equity route;
     |          credit risk effectively retired
     |        - if promotion fails, CB enters Stage 4
     ▼
  Stage 4: 最后两个计息年度 (final 2 interest years)
              - 回售 / 到期赎回 obligations bind
              - weakened credit profile → high credit risk
              - this is where the post-2014 cohort defaults concentrate
```

The post-2014 cohort attribution maps each defaulted issuer onto one of
the Rung-1-through-Rung-6 paths catalogued in `cb-china-distressed-workouts`.
The mapping is empirical (NAFMII Dajia + Lianhe case taxonomies) rather
than analytical; no closed-form selection rule exists. **Source:** Dajia
AM (2024) §I pp.1-3; Lianhe (2025) §1 pp.5-15.

## Definition

The **post-2014 Chinese-CB default cohort** consists of the convertible
bonds whose issuers reached substantive credit-deterioration outcomes —
explicit interest default, rating-downgrade-to-default, restructuring,
or delisting — between 2014 and the current frontier. **Source:** Dajia
AM (2024) §I pp.1-3.

### Credit-quality downshift relative to ordinary bonds

Per Dajia AM's 2023 issuance statistics, ordinary corporate-bond
issuers concentrate at the top three rating grades (AAA / AA+ / AA),
while CB issuers downshift by 2-3 sub-grades to AA / AA- / A+ as the
modal-rating cluster. This systematic downshift means CB issuers carry
materially higher unconditional credit risk than ordinary-bond peers,
even while the conversion-route exit empirically masks the realised
default rate. **Source:** Dajia AM (2024) §II pp.3-5.

### Four life-cycle stages of CB credit-risk exposure

The four stages are inventoried below in order of credit-risk-binding
intensity. **Source:** Dajia AM (2024) §I-§III pp.1-7.

**Stage 1 — 上市初期**: from issuance through the +6-month no-conversion lockout, the CB behaves as ordinary debt; investors face standard corporate-bond credit risk; default is structurally feasible but rare in this window. **Stage 2 — 转股期**: post-lockout, investors may convert on any trading day, and the issuer's optimal lever set includes the contractual 下修 + 强赎 mechanisms (covered in [cb-china-downward-conversion](./cb-china-downward-conversion.md) and [cb-china-call-redemption-rules](./cb-china-call-redemption-rules.md)); conversion promotes if S/K_c improves, otherwise the CB drifts toward Stage 4. **Stage 3 — 强赎促进**: the issuer pulls clause-game-play to force conversion (Lianhe Rung 1 in [cb-china-distressed-workouts](./cb-china-distressed-workouts.md)); success exits the CB via the equity route, failure escalates to Stages 4-6 of the workout ladder. **Stage 4 — 最后两个计息年度**: in the final two interest-payment years, 回售 and 到期赎回 obligations bind — investors holding the non-converted residual can put the bond back, and the issuer must honour the put or face explicit interest / principal default. The cohort defaults concentrate here. **Source:** Dajia AM (2024) §I-§III pp.1-9.

### Cohort attribution rule

For each defaulted issuer in the post-2014 cohort, attribution maps to a (stage, rung) pair: which life-cycle stage the issuer reached at the default event, and which workout-ladder rung was the operative exit path. The flagship examples documented by Lianhe + Dajia + SPC all sit at the final-interest-year stage along distinct workout rungs: **蓝盾退债** exited via bankruptcy with synchronized equity delisting (bankruptcy-plus-delisting rung); **搜特退债** experienced explicit interest default in early 2024 followed by the bankruptcy-plus-delisting rung with timed default-event linkage; **鸿达转债** exited via debt restructuring along the restructuring rung; **全筑转债** exited via bankruptcy-restructuring delivering a mixed cash-plus-equity-in-kind-plus-trust-receipt claim along the restructuring rung with bankruptcy-rung fall-through. **Source:** Lianhe (2025) §1 pp.5-15; Dajia AM (2024) §III pp.5-9.

## Mathematical Reasoning

Let `τ_default` denote the random default time and `τ_conv` the random
voluntary-conversion time for a holder. The cohort default rate is then
`P(τ_default < τ_conv ∧ τ_default < T_maturity)`. The Dajia AM thesis
is that **conversion-route success masks but does not eliminate the
underlying default intensity**: even when realised defaults are rare,
the issuer's unconditional default intensity λ(t) remains material
(consistent with the 2-3 sub-grade rating downshift). **Source:** Dajia
AM (2024) §II pp.3-5; Lando (2004) Ch.2-3 pp.100-200 (reduced-form
default-intensity framework).

```
cohort default-time decomposition:

  P(τ_default < T) ≈ ∫_0^T  λ(t) · S(t)_survival · dt
                       │
                       └── λ(t) reflects issuer credit profile
                            (CB issuer credit ≈ AAA - 2~3 sub-grades)

  But realised default rate:
  P(τ_default < min(τ_conv, T))
                       │
                       └── conversion competes with default
                            → (S/K_c) high → τ_conv ≪ τ_default → default ≈ 0
                            → (S/K_c) low → τ_default ≪ τ_conv → default high
```

The **stage-binding asymmetry** is structural: the conversion option's
hazard rate `λ_conv(t)` is bounded below by 0 in Stage 1 (lockout), peaks
in Stages 2-3 (post-lockout with active issuer promotion), and decays
toward 0 in Stage 4 as the maturity-truncation effect dominates. The
default hazard `λ_default(t)` is roughly stage-monotone — issuers
defaulting in Stage 1 are uncommon, and Stage 4 captures the bulk of
the cohort. The **cross-cohort homogeneity** of Stage-4 default
concentration suggests that the conversion-route exit pattern is
structurally biased toward Stage 2-3 success cases; the failures that
drive the realised default cohort are systematically those where the
issuer reaches Stage 4 without successful prior promotion. This is the
empirical observation that the Dajia AM credit desk frames as "CBs are
not immune to credit risk" (the paper's title question). **Source:**
Dajia AM (2024) §I, §III, §IV pp.1-9; Lando (2004) Ch.3 pp.150-200
(hazard-rate piecewise structure).

## See Also

- [`cb-china-distressed-workouts.md`](cb-china-distressed-workouts.md) — the 6-rung workout-ladder taxonomy that each defaulted issuer in this cohort traversed (Rung selection complements the life-cycle stage attribution here)
- [`cb-default-and-recovery.md`](cb-default-and-recovery.md) — general Lando-anchored default + recovery machinery that the Chinese-CB cohort instantiates
- [`cb-credit-spread-machinery.md`](cb-credit-spread-machinery.md) — hazard-rate framework for the unconditional default intensity used in the cohort decomposition
- [`rm-chinese-cb-default-cohort-attribution.md`](../11_risk_management/rm-chinese-cb-default-cohort-attribution.md) — sibling card (authored Round 10) under subcorpus 11 carrying the cross-vertical operational-risk + portfolio-threshold framing via McNeil portfolio-credit-risk machinery
- [`fi-chinese-cb-recovery.md`](../06_fixed_income_and_credit/fi-chinese-cb-recovery.md) — sibling card (authored Round 10) under subcorpus 06 carrying Lando reduced-form recovery analysis for the same default cohort

## Escalate to Raw When

Open Dajia AM (2024) NAFMII Vol.142 pp.1-9 directly for the
practitioner-credit-analyst framing of why CBs are not "immune" to
credit risk: 4-stage life-cycle taxonomy + 2-3 sub-grade rating
downshift + comparison with mature-market default rates. Open
Lianhe (2025) pp.1-15 for the case-by-case Rung-selection mapping
(which post-2014 default issuer ended on which workout-ladder rung +
2024-2025 default cohort + 退市新规 impact + 2027 maturity-cliff
projection). Open Supreme People's Court (2020) pp.1-10 for the
judicial-framework backbone of bond-dispute litigation when a Chinese-
CB issuer enters Rung 5 (bankruptcy liquidation). Open Lando (2004)
Ch.2-3 pp.100-200 for the reduced-form default-intensity machinery
(hazard rate, default intensity, defaultable term structure) that the
cohort decomposition uses; and Calamos (2003) §6 pp.130-170 for the
general practitioner framing of distressed-CB credit dynamics that
transfers to the Chinese-market cohort. Open Lianhe 2025 H1 default
review pp.1-15 for empirical confirmation of the maturity-cliff
projection through the latest cohort + outlook period, and the NAFMII
2025 China bond market reform report pp.30-50 for the macro-regulatory
context that has reshaped Chinese CB issuance + secondary-market
liquidity since the prior cohort attribution was authored.
**Source:** Dajia AM (2024) §I-§IV pp.1-9; Lianhe (2025) §1 pp.1-15;
Lianhe 2025 H1 default review §1 pp.1-15; NAFMII 2025 reform report
pp.30-50; Supreme People's Court (2020) §I-§V pp.1-10; Lando (2004)
Ch.2-3 pp.100-200; Calamos (2003) §6 pp.130-170.
