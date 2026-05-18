---
Use when: framing the ARCH(1) conditional-heteroskedasticity recursion for a time-series residual process — the regression of squared residuals on their own lag that defines ARCH, the significance test on the lag coefficient, and the consequence for risk forecasting and OLS-versus-GLS estimator choice when ARCH is present
Primary raw source: notes/CFA_note_2.ocr.pdf pp.13
Supporting sources:
  - notes/CFA_note_2.ocr.pdf pp.11-20
Repo touchpoints:
  - .claude/knowledge/01_quantitative_methods/qm-time-series-foundations.md
  - .claude/knowledge/01_quantitative_methods/qm-regression-assumption-violations.md
Out of scope: the GARCH(p, q) generalisation that adds lagged conditional-variance terms; the EGARCH / TGARCH asymmetric-volatility extensions; maximum-likelihood estimation of ARCH-family models beyond the OLS-on-squared-residuals regression the notes describe; full GLS implementation details — each is outside the notes' pp.13 scope and belongs to a raw time-series-volatility reference
LOS: CFA L1 Vol.1 Quantitative Methods — ARCH(1) conditional heteroskedasticity in time-series residuals
Version family: CFA 2022 L1 (notes 2026-05)
CFA Relevance: core
Source Stance: primary-cfa-notes
Node type: Definition
edges:
  - depends_on:.claude/knowledge/01_quantitative_methods/qm-time-series-foundations.md
  - depends_on:.claude/knowledge/01_quantitative_methods/qm-regression-assumption-violations.md
deliverable-ready: true
---

# ARCH(1) Conditional Heteroskedasticity

## Intuition

The aggregate-residual heteroskedasticity test in the sibling
[`qm-regression-assumption-violations`](qm-regression-assumption-violations.md)
card detects whether residual variance depends on the original
PREDICTORS. The time-series counterpart asks a different question:
whether the residual variance at time `t` depends on what the
residual variance was at time `t − 1`. When it does, the residual
process has "volatility clustering" — periods of large squared
residuals tend to cluster together, and periods of small squared
residuals tend to cluster together. **Source:**
notes/CFA_note_2.ocr.pdf pp.13.

ARCH (Autoregressive Conditional Heteroskedasticity) is the simplest
parametric model of that clustering: it regresses the squared
residual at time `t` on the squared residual at time `t − 1`. The
slope coefficient on the lag, if significantly different from zero,
is the diagnostic that conditional heteroskedasticity is present.
When it is, the unconditional variance is no longer the correct
input to a risk forecast at time `t`; the conditional variance
`σ_t²` is, and the OLS estimator that assumes constant residual
variance is inefficient — generalised least squares (GLS) becomes
the appropriate estimator. **Source:** notes/CFA_note_2.ocr.pdf
pp.13.

```
   ε_t² (squared residual at time t)
       ^
       |                                       .
       |                                  .
       |                              .
       |                          .
       |                      .              σ_t² conditional-variance
       |                  .                  line under ARCH(1):
       |              .                      σ_t² = a_0 + a_1 · ε_{t-1}²
       |          .
       |       .                              slope a_1  >  0
       |    .                                 ⇒ large ε_{t-1}² predicts
       | a_0                                    large ε_t² ("volatility
       | .                                      clustering")
       |
       +-------------------------------------> ε_{t-1}² (squared residual
                                               at the previous period)

   under conditional homoskedasticity (a_1 = 0):  σ_t² ≡ a_0  (flat)
   under ARCH (a_1 > 0):                          σ_t² rises with ε_{t-1}²
```

## Definition

For a time-series regression residual process `{ε_t}` from a fitted
linear regression (the time-series foundations card's AR or trend
model providing the residual stream), the **ARCH(1) model** is the
auxiliary regression
`ε_t² = a_0 + a_1 · ε_{t-1}² + u_t`,
where `a_0` is the intercept, `a_1` is the slope on the lagged
squared residual, and `u_t` is the auxiliary-regression error. The
ARCH(1) coefficient `a_1` is fitted by OLS on the squared residual
series. **Source:** notes/CFA_note_2.ocr.pdf pp.13.

The **ARCH detection rule** is to test `H_0: a_1 = 0` against
`H_A: a_1 ≠ 0` using the standard t-statistic on the OLS estimate
`â_1`. Rejecting the null is the verdict that conditional
heteroskedasticity is present in the residual process. **Source:**
notes/CFA_note_2.ocr.pdf pp.13.

The **conditional-variance forecast** under ARCH(1) is
`σ_t² = a_0 + a_1 · ε_{t-1}²`, which is time-varying (it depends
on the most recent squared residual rather than being a constant).
The notes assert that under conditional heteroskedasticity the
analyst's risk forecast at time `t` should use the conditional
variance `σ_t²` rather than the unconditional variance. **Source:**
notes/CFA_note_2.ocr.pdf pp.13.

The **estimator switch** when ARCH is present is from OLS to
generalised least squares (GLS); the notes assert this substitution
as the appropriate estimator response under conditional
heteroskedasticity without specifying the GLS weighting scheme or
the standard-error correction details. **Source:**
notes/CFA_note_2.ocr.pdf pp.13.

## Mathematical Reasoning

The ARCH(1) recursion (source ASSERTS) `ε_t² = a_0 + a_1 · ε_{t-1}² + u_t`
is the notes' auxiliary regression for the second moment of the
residual process. The notes assert the recursion form; the
interpretation of `a_1 ≠ 0` as significant lag-dependence is the
content of the detection test below. The reduction `a_1 = 0 →
constant variance` and the deeper estimator-foundations question
(maximum-likelihood vs OLS-on-squared-residuals) are outside the
notes' span and belong to a raw time-series-volatility reference.
**Source:** notes/CFA_note_2.ocr.pdf pp.13.

The detection test (source ASSERTS) is the notes' significance test
on `â_1`: a significant coefficient on the lagged squared residual
is the conditional-heteroskedasticity verdict. The notes pair this
test with Breusch–Pagan as the predictor-conditioned analogue in
the sibling assumption-violations card; ARCH is the time-conditional
version. The specific reference distribution / asymptotic argument
for `â_1` in the squared-residual auxiliary regression is outside
the notes' span. **Source:** notes/CFA_note_2.ocr.pdf pp.13.

The conditional-variance forecasting input (source ASSERTS) is the
notes' guidance that under conditional heteroskedasticity the
time-`t` risk projection uses the conditional variance
`σ_t² = a_0 + a_1 · ε_{t-1}²` — a time-varying quantity that depends
on the most recent squared residual — rather than the unconditional
variance. The notes state this as a forecasting-input choice; the
algebraic relationship between conditional and unconditional
variance is outside the notes' span. **Source:**
notes/CFA_note_2.ocr.pdf pp.13.

The OLS-to-GLS switch (source ASSERTS) is the notes' prescription
that generalised least squares becomes the appropriate estimator
when ARCH conditional heteroskedasticity is present. The notes
assert the substitution at the estimator-name level; the detailed
weighting scheme and standard-error correction are outside the
notes' span and belong to a raw econometric reference. **Source:**
notes/CFA_note_2.ocr.pdf pp.13.

## See Also

- [`qm-time-series-foundations`](qm-time-series-foundations.md) —
  provides the AR(p) and trend models whose fitted residuals
  `{ε_t}` are the inputs to this card's ARCH(1) auxiliary
  regression
- [`qm-regression-assumption-violations`](qm-regression-assumption-violations.md)
  — covers the Breusch–Pagan predictor-conditioned heteroskedasticity
  test, of which this card's ARCH(1) detection is the
  time-conditional analogue

## Escalate to Raw When

Open the underlying source or a more rigorous econometric reference
when any of the criteria below applies. **Source:**
notes/CFA_note_2.ocr.pdf pp.13.

- The residual process exhibits more complex volatility memory than
  ARCH(1) captures — the notes on `notes/CFA_note_2.ocr.pdf pp.13`
  cover the single-lag ARCH(1) form only; multi-lag and lagged-
  variance extensions are outside the notes' scope and belong to a
  raw time-series-volatility reference. **Source:**
  notes/CFA_note_2.ocr.pdf pp.13.
- The volatility response to positive and negative residual shocks
  is asymmetric — the notes' ARCH(1) on `notes/CFA_note_2.ocr.pdf
  pp.13` is symmetric in the sign of `ε_{t-1}`; asymmetric-volatility
  extensions are outside the notes' scope and belong to a raw
  time-series-volatility reference. **Source:**
  notes/CFA_note_2.ocr.pdf pp.13.
- The analyst needs full likelihood-based estimation of the ARCH
  parameters — the notes on `notes/CFA_note_2.ocr.pdf pp.13` describe
  the OLS regression on squared residuals as the detection device;
  full maximum-likelihood ARCH-family estimation is outside the
  notes' scope and belongs to a raw time-series-volatility reference.
  **Source:** notes/CFA_note_2.ocr.pdf pp.13.
- The analysis requires multivariate ARCH (cross-asset volatility
  spillover) — the notes' ARCH on `notes/CFA_note_2.ocr.pdf pp.13`
  is single-series; multivariate-ARCH extensions are outside the
  notes' scope and belong to a raw time-series-volatility reference.
  **Source:** notes/CFA_note_2.ocr.pdf pp.13.
