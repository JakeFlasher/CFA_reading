---
Use when: framing the bond-portfolio screening tools that flag mispricing — z-spread vs OAS, peer-group cheapness, curve-relative basis, asset-swap spread
Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.5/pp.350-380
Supporting sources:
  - Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf pp.150-180
Repo touchpoints:
  - .claude/knowledge/06_fixed_income_and_credit/fi-oas-and-effective-duration.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-credit-spread-machinery.md
  - .claude/knowledge/08_convertible_bonds/cb-relative-value-screens.md
Out of scope: factor-model attribution, machine-learning bond-mispricing screens, curve-trade construction
Version family: CFA 2022 L1; Lando 2004 1ed
CFA Relevance: extension
Source Stance: primary-cfa
deliverable-ready: true
---

# Relative-Value Screens

## Intuition

Every cash bond can be summarized by a vector of yield
components: rate (zero curve), credit (Z-spread), option
(Z minus OAS), and liquidity (residual). A relative-
value screen compares one bond's component vector to a
peer group of similar bonds (same issuer / same tenor
band / same rating) and flags the outliers — bonds whose
components diverge from the peer median. The cheap
bonds are buy candidates; the rich bonds are sell
candidates. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.350-380.

```
peer-group OAS distribution
   ^
   |        median           rich
   |        |                |
   |    *   |   *   *   *   *
   |  *   * | *   *   *   * |  *
   |   *   *|*  *  *  *  *  | *
   |        |                |
   +--+-----+----------------+----> OAS
   cheap   median            rich
   z-score below 0           z-score above 0
```

## Definition

Z-score relative to peer median is the standard cheapness
metric:
`z = (s_{bond} - s_{peer median}) / s_{peer std}`. Bonds
with `z < -1` are flagged cheap; `z > 1` flagged rich.
The peer set must be defined sharply (issuer cohort,
sector, rating band, tenor band) for the metric to be
meaningful. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.350-380.

Asset-swap spread isolates pure credit / liquidity by
swapping the bond's fixed coupon for a floating reference
+ spread. A bond's asset-swap spread should equal its
CDS-implied spread plus a small basis; persistent
deviation indicates relative-value opportunity in the
cash-or-CDS direction. **Source:** Lando (2004) §4
pp.150-180.

Curve-relative basis: a bond's yield can be compared to
its issuer's own yield curve (built from the issuer's
other outstanding bonds). A bond whose yield is
materially above the issuer's curve at the same tenor
is cheap relative to the issuer's other paper. **Source:**
CFA L1 Curriculum (2022) Vol.5/pp.350-380.

## Mathematical Reasoning

The z-score normalizes for peer-group variance, so a
two-sigma cheapness is comparable across sectors with
different absolute spread levels. The metric assumes
peer-group spreads are roughly Gaussian, which is
approximately true for investment-grade bonds and
breaks down for high-yield where the right tail
fattens during credit cycles. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.350-380.

The OAS-vs-Z-spread comparison from
[`fi-oas-and-effective-duration.md`](./fi-oas-and-effective-duration.md#mathematical-reasoning)
is one input to the screen: a bond whose OAS is in
line with peers but whose Z-spread is rich means the
embedded-option value is rich, not the credit. The two
metrics decompose differently and the relative-value
screen surfaces the decomposition. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.350-380.

The credit-spread machinery from
[`fi-credit-spread-machinery.md`](./fi-credit-spread-machinery.md#mathematical-reasoning)
provides the spread-versus-CDS basis check: cash bonds
trade rich to CDS in stressed markets when CDS demand
exceeds bond demand; bonds trade cheap to CDS when bond
holders bear funding costs CDS sellers do not. The
basis is observable and the screen surfaces persistent
deviations. **Source:** Lando (2004) §4 pp.150-180.

The convertible-bond relative-value screens at
[`../08_convertible_bonds/cb-relative-value-screens.md`](../08_convertible_bonds/cb-relative-value-screens.md#definition)
extend the same z-score / peer-group mechanics into
the convertible-specific dimensions (adjusted
conversion premium, IV-RV gap, parity-spread).
**Source:** CFA L1 Curriculum (2022) Vol.5/pp.350-380.

## See Also

- [`fi-oas-and-effective-duration.md`](fi-oas-and-effective-duration.md) — OAS as one of the screen's inputs
- [`fi-credit-spread-machinery.md`](fi-credit-spread-machinery.md) — spread vs CDS basis check
- [`../08_convertible_bonds/cb-relative-value-screens.md`](../08_convertible_bonds/cb-relative-value-screens.md) — convertible-specific relative-value extension

## Escalate to Raw When

Open CFA L1 Curriculum Vol.5 Reading 46 or Lando
Chapter 4 directly when any of the criteria below
applies. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.350-380; Lando (2004) §4 pp.150-180.

- A factor-model attribution (carry, slide, curvature
  factors) is required to decompose the screen's
  signal. **Source:** CFA L1 Curriculum (2022)
  Vol.5/pp.350-380.
- Machine-learning peer-group construction is in
  scope; this card uses sector / rating / tenor as
  the peer-defining variables. **Source:** Lando
  (2004) §4 pp.150-180.
- The screen's signal is for curve-trade construction
  (steepeners, flatteners) rather than single-name
  buy / sell decisions; curve trades require additional
  hedging logic. **Source:** CFA L1 Curriculum
  (2022) Vol.5/pp.350-380.
