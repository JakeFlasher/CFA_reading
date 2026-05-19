---
Use when: framing what a fixed-coupon bond IS at issuance — the cash-flow profile, the indenture fields a holder reads first, the legal-and-economic primitive every later FI card refines
Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.5/pp.5-30
Supporting sources:
  - Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.78-92
  - 06_Fixed_Income_and_Credit/The handbook of fixed income securities..pdf pp.1-30
Repo touchpoints:
  - .claude/knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-credit-risk-fundamentals.md
Out of scope: yield mathematics, duration, convexity, credit-spread machinery, securitization, embedded options
Version family: CFA 2022 L1; Hull (recent edition)
CFA Relevance: core
Source Stance: primary-cfa
deliverable-ready: true
---

# Fixed-Income Bond Anatomy and Cashflows

## Intuition

A vanilla fixed-coupon bond is a contractual stream of periodic
coupon payments plus a single principal redemption at legal
maturity. The issuer raises issue proceeds at issuance and
promises the holder periodic coupons plus the principal `F` at
maturity `T`. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.5-30.

```
<!-- primitive: bond-cashflow-ladder source: _diagram_primitives.md -->
issuance                                                  maturity
   |                                                          |
   |   C       C       C       C       C       C       C+F    |
   v   v       v       v       v       v       v       v      v
   *---|---|---|---|---|---|---|---|---|---|---|---|---|---|--*
   t=0 t1  t2  t3  t4  t5  t6  t7  t8  t9 t10 t11 t12 t13  T
   issuer pays C at each coupon date; F repaid at T
```

## Definition

A fixed-coupon bond is the bundle `(F, c, freq, T, day_count,
seniority, callability, putability)` where `F` is the face
(par) value, `c` is the annual coupon rate, `freq` is coupon
frequency (typically annual or semi-annual), `T` is legal
maturity, `day_count` records the accrued-interest convention
(30/360, actual/actual, actual/360), `seniority` is the bond's
priority in the capital structure, and the optional
`callability` and `putability` fields enumerate issuer-call
and holder-put rights respectively. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.5-30.

The indenture is the legal contract that binds these fields;
covenants (affirmative, negative) constrain the issuer's
behavior over the bond's life and are part of the same
prospectus surface. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.10-25.

## Mathematical Reasoning

The pre-default cash-flow stream is `{(c / freq) · F at each
coupon date, F + (c / freq) · F at T}` for a vanilla bullet
bond paying an annual coupon rate `c` at frequency `freq` over
horizon `T`. **Source:**
CFA L1 Curriculum (2022) Vol.5/pp.15-25.

The stream is fully specified by the indenture's `(F, c, T,
freq, day_count)` fields plus the seniority and any issuer-
call / holder-put schedule. Default risk is parameterized
separately by the issuer's credit quality (see
[`fi-credit-risk-fundamentals.md`](./fi-credit-risk-fundamentals.md#definition));
this card models only the contractual stream conditional on
no default. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.25-30; Hull §4 pp.78-92.

For a holder who buys at issuance and holds to maturity with
no default and no call/put exercise, total return is the
internal rate of return that equates the price to the
discounted stream; the IRR is the bond's yield-to-maturity
under standard pricing conventions developed in
[`fi-yield-and-price-mechanics.md`](./fi-yield-and-price-mechanics.md#definition).
**Source:** CFA L1 Curriculum (2022) Vol.5/pp.20-30.

## See Also

- [`fi-yield-and-price-mechanics.md`](fi-yield-and-price-mechanics.md) — pricing the stream and computing yield-to-maturity
- [`fi-credit-risk-fundamentals.md`](fi-credit-risk-fundamentals.md) — modeling default conditional on the contractual stream

## Escalate to Raw When

Open the prospectus or CFA L1 Curriculum Vol.5 Reading 41
directly when any of the criteria below applies. **Source:**
CFA L1 Curriculum (2022) Vol.5/pp.5-30.

- The bond has non-standard features (PIK coupons, step-up
  coupons, sinking funds, change-of-control puts, tax events).
  **Source:** CFA L1 Curriculum (2022) Vol.5/pp.10-25.
- Day-count or coupon-frequency conventions matter for
  accrued-interest calculation beyond this card's scope.
  **Source:** CFA L1 Curriculum (2022) Vol.5/pp.15-30.
- The bond is a securitized cashflow (RMBS, CMBS, ABS) whose
  underlying mortgage / receivable behavior alters the simple
  contractual stream — the securitization layer follows a
  different decomposition than the holder-issuer case.
  **Source:** CFA L1 Curriculum (2022) Vol.5/pp.181-220.
