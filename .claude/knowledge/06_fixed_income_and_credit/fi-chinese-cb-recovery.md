---
Use when: applying the Lando reduced-form recovery framework to senior-unsecured convertible-bond recovery in the post-2014 Chinese-CB default cohort — the structural-seniority position of CB claims (between secured / preferred and equity), the post-default recovery cash-flow timing, and the legal-recovery framework that governs the LGD realization in Chinese bankruptcy procedure
Primary raw source: Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf pp.130-200
Supporting sources:
  - 20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf pp.1-15
  - 20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf pp.1-9
  - 20_Chinese_Convertible_Bonds_Research/court_judicial/spc-bond-disputes-symposium-2020.pdf pp.1-10
  - Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf pp.60-130
  - Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.130-170
Repo touchpoints:
  - ../08_convertible_bonds/cb-china-distressed-workouts.md
  - ../08_convertible_bonds/cb-china-default-cohort-attribution.md
  - fi-default-models-and-recovery.md
  - fi-credit-spread-machinery.md
  - fi-credit-risk-fundamentals.md
Out of scope: per-issuer Chinese-CB case studies (08 territory: `cb-china-distressed-workouts.md`); legal procedural detail under CSRC / SPC (covered in 08 + cross-link from this card); generic single-name recovery modeling (covered in `fi-default-models-and-recovery.md`)
Version family: Lando 2004 1ed; Lianhe 2025; NAFMII Dajia 2024; SPC 2020; Calamos 2003 1ed
CFA Relevance: extension
Source Stance: primary-lando
deliverable-ready: true
---

# Senior-Unsecured Convertible-Bond Recovery in the Chinese Post-2014 Default Cohort

## Intuition

The 08 vertical's [cb-china-distressed-workouts](../08_convertible_bonds/cb-china-distressed-workouts.md)
card carries the per-case practitioner taxonomy for the 6-rung CB-
workout escalation (条款博弈 -> 提前赎回 -> 引入战投 -> 债务重组 ->
破产清算 -> 退市联动). The 06 vertical's recovery-specific companion
card re-frames the same cohort through the **fixed-income recovery-
modeling lens**: a convertible bond's recovery in a defaulted issuer
is governed by (a) the structural seniority of the CB claim against
other creditor classes, (b) the post-default recovery cash-flow
timing as determined by the bankruptcy / restructuring procedure,
and (c) the legal-recovery framework that maps the issuer's residual
asset value into a concrete LGD realization for CB holders. Lando's
reduced-form credit-risk framework provides the formal model for the
recovery process; the Chinese-CB case studies provide the empirical
anchor for calibration. The boundary against 08 is precise: 08 owns
the practitioner workout taxonomy and per-case sequence; 06 owns the
formal recovery-modeling layer and the credit-spread implications.
**Source:** Lando (2004) Ch.6 pp.130-200; Lianhe (2025) pp.1-15
(Chinese-market post-2014 recovery empirics).

```
   Chinese-CB recovery framework — 08 vs 06 framing
   ------------------------------------------------

   08 vertical (workout taxonomy):
     +-----------------------------------+
     | 6-rung distressed CB escalation:  |   <- 08 owns
     |   condition-clause gaming         |
     |   early redemption                 |
     |   strategic investor               |
     |   debt restructuring               |
     |   bankruptcy liquidation           |
     |   delisting linkage                |
     | per-case sequence                  |
     +-----------------------------------+
                       |
                       v cross-link
   06 vertical (recovery modeling):
     +-----------------------------------+
     | CB recovery process:              |   <- 06 owns
     |   structural seniority             |
     |   recovery-cash-flow timing        |
     |   LGD calibration from cohort      |
     |   credit-spread implications       |
     | Lando reduced-form recovery model  |
     +-----------------------------------+
```

**Source:** Lando (2004) Ch.6 pp.130-200; Lianhe (2025) pp.1-15.

## Definition

The **convertible-bond recovery process** in a defaulted Chinese
issuer is governed by three jointly-determined quantities at the
claim level: (a) the **structural seniority** of the CB claim (in
Chinese onshore practice, CBs rank as senior unsecured corporate
debt, behind secured / preferred claims but ahead of equity), (b)
the **recovery-cash-flow timing** (the time elapsed between default
event and recovery realization, which feeds the discount-PV factor
in the LGD formula), and (c) the **legal-recovery framework** under
the Supreme People's Court (2020) symposium ruling that formalizes
acceleration of CB principal on event-of-default, treatment of CB
holders as senior unsecured creditors in restructuring, and the
sequencing of recovery distributions. Lando's reduced-form framework
maps these three components into a recovery-rate process R(t)
calibrated to empirical cohort data. **Source:** Lando (2004) Ch.6
§6.1-§6.3 pp.130-180 (reduced-form recovery framework); SPC (2020)
pp.1-10 (Chinese-market legal-recovery framework).

## Mathematical Reasoning

The reduced-form recovery framework decomposes the realized recovery
into a process discounted to the default event. **Source:** Lando
(2004) Ch.6 pp.130-200.

```
   recovery at default time tau:
     R(tau) = realized recovery rate (fraction of face)

   discounted recovery PV (recovery of market value convention):
     RecoveryPV(tau) = R(tau) * V_pre_default(tau-) * D_rf(0, tau + delta)
     where delta is the recovery delay (time from default to realization)

   LGD definition:
     LGD = 1 - R(tau)
     E[LGD] = 1 - E[R(tau)]                              (cohort mean)
     Var[LGD] = Var[R(tau)]                              (cohort dispersion)

   structural seniority constraint:
     R_CB(tau) >= R_subordinated(tau)
     R_CB(tau) <= R_secured(tau)
     subject to: bankruptcy waterfall ranking
```

The **Chinese-market structural-seniority position** of CBs is
between secured / preferred claims (higher recovery) and equity
(zero recovery). Lando's framework predicts the cohort's R_CB(tau)
distribution as a two-branch mixture: a high-recovery branch when
the issuer's asset value at default exceeds the senior-unsecured
claim aggregate (in which case the CB recovery approaches face
value minus haircut), and a low-recovery branch when the asset
value falls below that threshold (in which case the CB recovery
scales linearly with the asset shortfall). The post-2014 Chinese-CB
cohort, as documented qualitatively by Lianhe (2025) and NAFMII
Dajia (2024), maps onto this two-branch mixture in the workout-
taxonomy sense: defaults resolved via debt-restructuring workouts
fall in the higher-recovery branch (continued-issuer scenario);
defaults associated with delisting and bankruptcy liquidation fall
in the lower-recovery branch. Lianhe and NAFMII Dajia report
qualitative case-by-case workout outcomes rather than a calibrated
recovery-rate distribution; the two-branch mixture is Lando's
theoretical framework that this card uses to interpret the
qualitative cohort empirics.
**Source:** Lando (2004) Ch.6 §6.2 pp.140-170 (recovery-process
mixture decomposition); Lianhe (2025) pp.1-15 (qualitative cohort
workout-outcome cases).

The **recovery-cash-flow timing** is a Chinese-market-specific
refinement of the standard Lando framework: the SPC (2020) ruling
formalizes a multi-stage recovery sequence in which CB principal
is accelerated on event-of-default, then a structured negotiation /
restructuring window precedes any distribution to bondholders. This
recovery delay delta appears in the recovery-PV discount factor and
reduces the present value of recovery relative to face value. The
SPC framework provides the legal-recovery anchor for Chinese-market
LGD calibration; the cohort case-by-case timing varies, with longer
delays observed qualitatively in the bankruptcy-liquidation rung of
the 08-vertical workout taxonomy and shorter delays in the
debt-restructuring rung. **Source:** SPC (2020) pp.1-10 (multi-
stage recovery sequence + acceleration on event-of-default);
NAFMII Dajia (2024) pp.1-9 (qualitative cohort workout-stage
description).

The **credit-spread implications** of the cohort recovery
distribution feed back into the [fi-credit-spread-machinery](./fi-credit-spread-machinery.md)
framework: the bond's pre-default credit spread is the expected-loss
PV per unit time scaled by the discount factor; with cohort R_CB(tau)
distribution as the empirical anchor, the implied PD term-structure
for the surviving CB cohort can be backed out from the observed
yield-to-default-event under the standard reduced-form pricing
formula. The [fi-default-models-and-recovery](./fi-default-models-and-recovery.md)
card carries the generic single-name PD / R(tau) calibration; this
card specializes the calibration to the Chinese-CB cohort empirics.
**Source:** Lando (2004) Ch.3 + Ch.6 pp.60-130 + pp.130-200 (single-
name calibration + recovery model); Calamos (2003) §5 pp.130-170
(CB credit-equity decomposition with recovery treatment).

Asymptotic behaviour of the recovery process under the three
structural-seniority regimes follows three patterns from Lando's
theoretical framework. Senior-unsecured-dominated regime: when the
issuer's asset value at default substantially exceeds the
secured-claim aggregate, the CB recovery approaches face value
minus a haircut; this is the higher-recovery theoretical branch
of Lando's two-branch mixture. Asset-deficiency regime: when asset
value falls below the secured-claim aggregate but above the
senior-unsecured aggregate, the CB recovery scales linearly with
the asset surplus over secured claims; this is the middle-branch
theoretical case typical of debt-restructuring workouts in the
qualitative Chinese-CB workout taxonomy. Equity-dominated regime:
when asset value falls below the senior-unsecured aggregate, the
CB recovery approaches zero and the loss distribution behaves like
an equity position; this is the lower-recovery theoretical branch
typical of delisting + bankruptcy liquidation cases qualitatively
described in Lianhe / NAFMII Dajia's case-by-case workout outcomes.
**Source:** Lando (2004) Ch.6 pp.130-200; SPC (2020) pp.1-10.

## See Also

- [[cb-china-distressed-workouts]] — [`../08_convertible_bonds/cb-china-distressed-workouts.md`](../08_convertible_bonds/cb-china-distressed-workouts.md) — 08-vertical paired card carrying the 6-rung distressed-CB workout taxonomy (the practitioner-side process whose recovery implications this card models)
- [[cb-china-default-cohort-attribution]] — [`../08_convertible_bonds/cb-china-default-cohort-attribution.md`](../08_convertible_bonds/cb-china-default-cohort-attribution.md) — 08-vertical sibling for the post-2014 default-cohort case-study taxonomy
- [`fi-default-models-and-recovery.md`](fi-default-models-and-recovery.md) — generic single-name PD / R(tau) calibration that this card specializes to the Chinese-CB cohort
- [`fi-credit-spread-machinery.md`](fi-credit-spread-machinery.md) — credit-spread framework that the cohort recovery distribution feeds into
- [`fi-credit-risk-fundamentals.md`](fi-credit-risk-fundamentals.md) — CFA L1 baseline for credit-risk metrics

## Escalate to Raw When

Open Lando (2004) Ch.6 §6.1-§6.3 pp.130-200 directly for the
formal reduced-form recovery framework: recovery-process mixture
decomposition, recovery-of-market-value convention, recovery-cash-
flow PV mechanics. Open Lando Ch.3 pp.60-130 for the single-name
PD + R(tau) calibration that this card specializes. Open Lianhe
(2025) pp.1-15 for the Chinese-market post-2014 cohort case-by-case
workout outcomes (qualitative case ledger of recovery pathways
across debt-restructuring vs delisting + bankruptcy rungs) and the
2027 maturity-cliff projection. Open NAFMII Dajia (2024) pp.1-9 for
the 4-stage life-cycle taxonomy and qualitative workout-stage
description across the Chinese-CB cohort. Open SPC (2020) pp.1-10
for the Chinese-market legal-recovery framework (acceleration on
default, structured negotiation window, distribution sequencing).
Open Calamos (2003) §5 pp.130-170 for the cross-jurisdictional
CB credit-equity decomposition with recovery treatment. **Source:**
Lando (2004) Ch.3 + Ch.6 pp.60-200; Lianhe (2025) pp.1-15; NAFMII
Dajia (2024) pp.1-9; SPC (2020) pp.1-10; Calamos (2003) §5 pp.130-170.
