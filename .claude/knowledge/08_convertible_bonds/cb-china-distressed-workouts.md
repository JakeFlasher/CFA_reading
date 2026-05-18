---
Use when: explaining the workout taxonomy for distressed Chinese convertible bonds — the six-step gradient from contractual-clause manoeuvres (条款博弈) through restructuring (债务重组) to bankruptcy (破产清算) and delisting linkage (退市联动), and the post-2024 default-cohort lessons that broke the prior zero-default norm
Primary raw source: 20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf pp.1-15
Supporting sources:
  - 20_Chinese_Convertible_Bonds_Research/court_judicial/spc-bond-disputes-symposium-2020.pdf pp.1-10
  - 20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf pp.1-9
  - Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf pp.100-200
  - Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.130-170
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-default-and-recovery.md
  - .claude/knowledge/08_convertible_bonds/cb-china-call-redemption-rules.md
  - .claude/knowledge/08_convertible_bonds/cb-china-downward-conversion.md
Out of scope: per-issuer credit-rating-agency methodology beyond the case-narrative inventory; quantitative recovery-rate estimation (deferred to the planned `fi-chinese-cb-recovery` card under subcorpus 06); cross-cohort default-risk attribution (deferred to the planned `cb-china-default-cohort-attribution` card)
Version family: Lianhe Ratings 2025 (杨学慧, 王阳); Supreme People's Court 2020 minutes; NAFMII Dajia 2024 (李苍慧 et al.); Lando 2004 1ed; Calamos 2003 1ed
CFA Relevance: extension
Source Stance: primary-lianhe-research
topic_area: convertible_bonds
deliverable-ready: true
---

# China Convertible-Bond Distressed Workouts (post-2024 default cohort)

## Intuition

Through 2023, China's onshore convertible-bond market had a **zero
formal-default record**: every CB had either converted, been called,
been put back, or matured-with-cash-redemption. **2024 broke this
norm**: in 2024-2025, five convertible bonds reached substantive default
status (multiple-bond rating downgrades, five issues delisted alongside
their underlying equity), and the regulatory delisting-rule revision
(`退市新规`) tightened the gradient from distress to delisting. Lianhe
Ratings frames the workout space as a **"常规化解 — 极端处置" gradient**:
a six-step ladder from contractual-clause manoeuvres at the gentle end
to bankruptcy + delisting at the punitive end. **Source:** Lianhe (2025)
§1 pp.1-5.

```
distressed-CB workout ladder
(常规化解 — 极端处置 gradient)
                                                   severity
            (1) 条款博弈 (clause game-play: 下修 / call / put) │ gentle
                       │                                       │
                       ▼                                       │
            (2) 提前赎回 (early issuer call to wash out CB)     │
                       │                                       │
                       ▼                                       │
            (3) 引入战投 (introduce strategic investor)          │
                       │                                       │
                       ▼                                       │
            (4) 债务重组 (debt restructuring)                    │
                       │                                       │
                       ▼                                       │
            (5) 破产清算 (bankruptcy liquidation)                │
                       │                                       │
                       ▼                                       ▼
            (6) 退市联动 (delisting linkage post-退市新规)         punitive
```

The post-2024 case-study cohort (蓝盾, 鸿达, 搜特, 全筑, 岭南, etc.)
demonstrates that the upper rungs (clause game-play, early call) succeed
when issuer fundamentals are still serviceable and the market retains
trust; the lower rungs (restructuring, bankruptcy, delisting) become
inevitable when underlying credit collapses faster than the conversion
option can capture residual equity value. **Source:** Lianhe (2025) §1
pp.1-5; Dajia AM (2024) §1 pp.1-3 (NAFMII Vol.142).

## Definition

A **distressed Chinese convertible bond** is a CB whose issuer has
encountered material credit deterioration AND for which the conversion
option has lost value (typically S << K_c) such that the equity-route
exit is no longer credible. The workout space then becomes the
contractual + restructuring + judicial space rather than the conversion
market. **Source:** Lianhe (2025) §1 pp.1-5.

The six workout rungs in order of increasing severity are documented
below. **Source:** Lianhe (2025) §1 pp.5-15.

### Rung 1 — 条款博弈 (clause game-play)

The mildest distressed manoeuvre: the issuer pulls the contractual
levers in the prospectus to keep the CB in equity-route mode without
recourse to the credit-route. Two main tools: (a) **downward conversion**
(下修, see [cb-china-downward-conversion](./cb-china-downward-conversion.md))
to drop `K_c` close to the depressed share price so that conversion
becomes mechanically possible; (b) **strong call** (强赎, see
[cb-china-call-redemption-rules](./cb-china-call-redemption-rules.md))
after a brief share-price recovery, forcing investors to convert
before the next leg down. Success depends on the depth of the downward
revision, regulatory compliance, and the market's belief in the
subsequent recovery story. **Source:** Lianhe (2025) §1 pp.5-6.

### Rung 2 — 提前赎回 (early issuer call to wash out CB)

When clause game-play is insufficient, the issuer may call the CB
outright using residual cash. This requires the issuer to have liquidity
above what the put-eligible holders would demand, and effectively
converts the CB into a one-shot cash payout. **Source:** Lianhe (2025)
§1 pp.5-7.

### Rung 3 — 引入战投 (introduce strategic investor)

A third party injects equity or subordinated debt to either underwrite
the conversion or settle the put-back. Often combined with a 下修 vote
so the strategic investor's eventual conversion is at a low enough
strike. Requires a willing strategic investor — typically dependent
on industry recovery prospects + regulator approval. **Source:** Lianhe
(2025) §1 pp.7-8.

### Rung 4 — 债务重组 (debt restructuring)

Out-of-court or court-supervised restructuring of the CB along with
other liabilities. Typical structure: a haircut on principal + extended
maturity + sometimes equity-for-debt conversion in unusual ratios. The
**全筑转债** case (2023) is representative: bankruptcy-restructuring
treatment delivered an explicit non-standard mix of cash + share
conversion + trust-receipt-in-kind that departs from the prospectus's
vanilla conversion. **Source:** Lianhe (2025) §1 pp.7-9.

### Rung 5 — 破产清算 (bankruptcy liquidation)

When restructuring fails, the bond enters bankruptcy liquidation under
the standard sequence in the Supreme People's Court 2020 bond-disputes
symposium minutes: bondholders are treated as ordinary unsecured
creditors unless the prospectus or the relevant secured-creditor
classification governs. The exit cash-flow profile is then determined
by the recovery realised on the issuer's residual assets net of higher-
priority claims. **Source:** Supreme People's Court (2020) §I-§V pp.1-6;
Lianhe (2025) §1 pp.9-11.

### Rung 6 — 退市联动 (delisting linkage post-退市新规)

The 2024 delisting-rule revision (`退市新规`) introduced a tighter coupling
between equity-side delisting triggers and CB exit paths. When the
underlying equity is delisted, the CB is typically delisted alongside.
Holders then face an OTC / interbank settlement venue with materially
worse liquidity, and the bond's residual value is constrained by the
issuer's post-delisting cash position. **Source:** Lianhe (2025) §1
pp.1-5; Lianhe (2025) §1 pp.11-15 (退市新规 + post-delisting cash-flow
analysis).

## Mathematical Reasoning

Let `V(t)` denote the CB market value at time `t`. In the equity-route
regime, `V(t)` tracks `q · S(t)` plus an embedded-option premium. In the
**distressed regime**, the credit floor collapses and the CB price moves
toward `max( H · F, q · S(t))` where `H` is the recovery fraction the
issuer's residual assets can support. **Source:** Lando (2004) Ch.2-3
pp.100-200 (reduced-form credit machinery transferred to CB context);
Calamos (2003) §6 pp.130-170 (distressed-CB practitioner framing).

```
distressed-regime CB value:
    V(t) ≈ max( H · F · D_rf(t, T) ,  q · S(t) )
           └──────credit floor──────┘  └───equity───┘
                       │
                       ▼
   typical post-default: H << 1, S(t) << K_c
   ⇒ both legs collapse; V(t) collapses similarly.
```

The **workout-rung selection** maps to which of the six contractual
or judicial mechanisms is feasible given the residual cash, regulator
acceptance, and bondholder coordination. The mapping is empirical
(Lianhe's case taxonomy) rather than analytical; no closed-form
selection rule exists across the rungs. **Source:** Lianhe (2025) §1
pp.5-15.

The **recovery fraction** `H` for Chinese-CB defaults observed in 2024-
2025 has been small in restructuring outcomes (mixed cash + equity-in-
kind + trust-receipt-in-kind for the 全筑转债 bankruptcy-restructuring
case; broadly comparable across the 蓝盾退债 / 搜特退债 cohort with
explicit interest default events). Quantitative recovery-rate
estimation across the default cohort is the natural domain of a paired
card under subcorpus 06 (planned: `fi-chinese-cb-recovery`). **Source:**
Lianhe (2025) §1 pp.7-12; Dajia AM (2024) §2 pp.3-7 (life-cycle credit-
risk taxonomy arguing CBs are not "immune" to credit risk).

The **rung-1 → rung-6 ladder** is monotonic in severity (lower rungs
strictly dominate higher rungs in terms of value preservation), so a
rational issuer pulls the lowest-rung lever first. The empirical
observation is that **the gentle-rung tools** (下修 + 提前赎回) succeed
only when the underlying credit is **transient-distressed** rather than
**structurally-distressed**; the post-2024 cohort consists chiefly of
the latter. **Source:** Lianhe (2025) §1 pp.1-15; Dajia AM (2024) §2
pp.4-9.

## See Also

- [`cb-default-and-recovery.md`](cb-default-and-recovery.md) — general Lando-anchored default + recovery machinery that distressed-CB workouts instantiate in the Chinese market
- [`cb-china-call-redemption-rules.md`](cb-china-call-redemption-rules.md) — strong-call mechanics that drive Rung 1 (clause game-play)
- [`cb-china-downward-conversion.md`](cb-china-downward-conversion.md) — 下修 mechanics that drive Rung 1 (clause game-play)

Note: the planned `cb-china-default-cohort-attribution` card (Round 5+, target_subcorpus `08+11+06`) will carry the cross-cohort attribution of which Rung-1-through-Rung-6 paths each post-2014 default issuer took; the planned `fi-chinese-cb-recovery` card (Round 5+, subcorpus 06) will carry the quantitative recovery-rate estimation across the cohort. **Source:** Lianhe (2025) §1 pp.5-15 (cohort + workout taxonomy basis for both deferred cards).

## Escalate to Raw When

Open Lianhe (2025) pp.5-15 directly for the case-by-case workout-path
taxonomy + 2024-2025 default cohort + 退市新规 impact analysis +
forward-looking 2027 maturity-cliff projection. The Lianhe paper is the
freshest distressed-CB workout reference in the corpus; consult it for
issuer-specific case narratives (花王 / 冠中 / 全筑 / 帝欧 / 搜特 / 蓝盾,
etc.). **Source:** Lianhe (2025) §1 pp.1-15.

Open Supreme People's Court (2020) pp.1-10 for the judicial-framework
backbone of bond-dispute litigation, bondholder-rights protection, and
issuer-bankruptcy administrator duties; this is the operative legal text
referenced when a Chinese CB enters Rung 5 (bankruptcy liquidation). **Source:**
Supreme People's Court (2020) §I-§V pp.1-10.

Open Dajia AM (2024) NAFMII journal Vol.142 pp.1-9 for the
practitioner-credit-analyst framing of why "CBs are not immune to
credit risk": life-cycle credit-risk taxonomy by stage (initial debt-
only window → conversion window with 下修 / 强赎 promotion → final two-
interest-year window where 回售 + 到期赎回 bite). **Source:** Dajia AM
(2024) §1-§2 pp.1-9.

Open Lando (2004) Ch.2-3 pp.100-200 for the reduced-form credit
modelling machinery (hazard rate, default intensity, defaultable term
structure) that the Chinese-CB distressed regime can be evaluated
against. **Source:** Lando (2004) Ch.2-3 pp.100-200.

Open Calamos (2003) §6 pp.130-170 for the general practitioner framing
of distressed-CB trading dynamics that transfers to the Chinese-market
case. **Source:** Calamos (2003) §6 pp.130-170.
