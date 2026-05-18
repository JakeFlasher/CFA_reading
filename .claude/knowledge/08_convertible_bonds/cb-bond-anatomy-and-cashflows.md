---
Use when: framing what a convertible bond IS at issuance — the cash-flow profile, the mandatory features, the prospectus fields a holder reads first
Primary raw source: Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf pp.21-30
Supporting sources:
  - Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.3-12
  - Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf pp.5-18
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.5/pp.42-58
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md
Out of scope: pricing, Greeks, arbitrage, Chinese-market trading mechanics
Version family: DeSpiegeleer 2014 1ed; Calamos 2003 1ed; CFA 2022 L1
CFA Relevance: core
Source Stance: primary-despiegeleer
deliverable-ready: true
---

# Convertible Bond Anatomy and Cashflows

## Intuition

A convertible bond (CB) is a corporate-debt instrument whose holder also owns
an embedded right to surrender the bond in exchange for a fixed number of the
issuer's shares. Until conversion or maturity, it pays coupons like an
ordinary corporate bond; if the holder converts, the bond ceases to exist and
the holder receives shares instead.
**Source:** DeSpiegeleer et al. (2014) §2.1-§2.2 pp.21-30; Calamos (2003) §1
pp.3-12.

```
issuance
   |
   |  face F, coupon c, maturity T,
   v  conversion ratio q (shares per face F)
+-----+      coupon c    +---------+   coupon c   +---------+
|     |--------------> | holder    |------------> | holder  |
| t=0 |  pay F to        | t = 1Y    |   ...        | t = T-1 |
+-----+  issuer          +---------+              +---------+
                              |                         |
                              |hold (no conv.)          | redeem F
                              v                         | OR convert q shares
                          continue                      v
                                                    maturity
```

## Definition

A convertible bond is the bundle `(F, c, T, q, S, callability, putability,
seniority)` where `F` is face value, `c` is the coupon rate, `T` is legal
maturity, `q` is the conversion ratio, `S` is the issuer's underlying common
share, and the remaining fields enumerate optional issuer-call and holder-put
rights and the bond's seniority in the capital structure.
**Source:** DeSpiegeleer et al. (2014) §2.2 pp.25-30.

The conversion price `K_c = F / q` is implied by `(F, q)`; markets often quote
`K_c` directly even though `q` is the prospectus primitive. **Source:**
DeSpiegeleer et al. (2014) §2.2 pp.27-29.

## Mathematical Reasoning

The pre-conversion cash-flow stream of an ordinary CB is identical to the
straight-bond stream of the same `(F, c, T)`: coupons `c · F` paid at the
contractual coupon dates and face `F` paid at maturity if the bond is not
converted. The convertible adds the embedded right at any (or specific)
conversion-eligible date `t_k ∈ T_conv ⊆ [0, T]` to exchange the remaining
stream for `q · S(t_k)` worth of equity. **Source:** DeSpiegeleer et al.
(2014) §2.4 pp.30-40.

At any conversion-eligible date `t ∈ T_conv`, no-arbitrage forces
`V(t) ≥ q · S(t)` because the holder could otherwise convert immediately for
risk-free profit, and `V(t) ≥ B(t)` (the credit-risky straight-bond floor; see
the [bond-floor card](./cb-bond-floor-investment-value.md#definition)),
yielding `V(t) ≥ max(q · S(t), B(t))`; the inequality is in general strict by
the unexercised early-conversion option's time value. **Source:**
DeSpiegeleer et al. (2014) §2.3-§2.4 pp.30-40; Calamos (2003) §1 pp.3-12.

The CB's coupon `c` is typically lower than the issuer's straight-bond
coupon `c_straight` for the same seniority and tenor; the gap is the price
the holder pays for the embedded conversion right (see the
[conversion-mechanics card](./cb-conversion-feature-mechanics.md#definition)).
**Source:** DeSpiegeleer et al. (2014) §2.3 pp.30-32.

### Cash-Flow Ladder

The contractual cash-flow stream — face `F` paid by the holder at
issuance, periodic coupon `c` paid by the issuer, and either redemption
of `F` at maturity or holder conversion into `q` shares — plots as a
ladder over time. **Source:** DeSpiegeleer et al. (2014) §2.1-§2.2
pp.21-30; Calamos (2003) §1 pp.3-12.

```
<!-- primitive: cb-cashflow-ladder source: _diagram_primitives.md -->
issuance
   |
   |  face F, coupon c, maturity T,
   v  conversion ratio q
+-----+    coupon c   +-------+    coupon c    +-------+
|     |------------> | holder |--------------> | holder|
| t=0 | pay F to       | t=1Y    |    ...           | t=T-1 |
+-----+ issuer         +-------+                  +-------+
                            |                          |
                            |hold (no conv.)           | redeem F
                            v                          | OR convert
                       continue                        v
                                                  maturity
```

## See Also

- [`cb-conversion-feature-mechanics.md`](cb-conversion-feature-mechanics.md) — how the embedded right is exercised
- [`cb-bond-floor-investment-value.md`](cb-bond-floor-investment-value.md) — `B(t)` as the credit-risky lower bound
- [`cb-parity-and-conversion-value.md`](cb-parity-and-conversion-value.md) — `q · S(t)` as the other lower bound

## Escalate to Raw When

Open the prospectus or DeSpiegeleer §2.2 pp.25-30 directly when any of the
criteria below applies. **Source:** DeSpiegeleer et al. (2014) §2.2
pp.25-30.

- The bond has non-standard features (PIK coupons, step-up coupons,
  cross-default triggers, change-of-control puts, tax events).
  **Source:** DeSpiegeleer et al. (2014) §2.2 pp.25-30.
- Coupon-frequency or day-count conventions matter for accrued-interest
  calculations beyond the level of this card. **Source:** DeSpiegeleer et al.
  (2014) §2.2 pp.25-30.
- The issuer is regulated and the bond may be a contingent convertible (CoCo)
  with capital-trigger conversion mechanics — those follow a different
  decomposition than the holder-discretion case. **Source:** DeSpiegeleer
  et al. (2014) §1.5 pp.16-20.
