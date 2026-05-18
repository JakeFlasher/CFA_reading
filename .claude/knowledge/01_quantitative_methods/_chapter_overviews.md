# Subcorpus 01 — Chapter Overviews (Volume Backing Index)

This auxiliary file provides chapter-level backing-index entries for
the quantitative-methods volume draft at `volumes/qm-volume-draft.md`.
Each chapter overview enumerates the chapter's cards with their
primary anchor sources, so a chapter-lead paragraph in the volume
that previews multiple cards can cite this file via
`[Backing card](_chapter_overviews.md#chapter-N-overview)` and
transitively inherit the per-card source markers below.

The file is auxiliary (filename starts with `_`) and is not a
deliverable card; the card linter skips it. The volume citation
checker accepts anchored backing-card links to it because each
chapter section below contains `**Source:**` markers on every
per-card paragraph; the TRANS-001 backing-card-link transitivity
check enforces one paragraph per declared card so the chapter lead
inherits the per-card sourced evidence.

## Chapter 1 Overview

The Regression Foundations chapter develops four primitives the rest
of the volume invokes.

The regression-foundations material in
[`qm-multiple-linear-regression-foundations.md`](qm-multiple-linear-regression-foundations.md)
establishes multiple linear regression as a statistical primitive:
the population conditional-mean equation
`E[Y | x_1, ..., x_k] = b_0 + Σ_j b_j · x_j`, the OLS estimator's
classical Gauss-Markov assumptions (linearity, homoskedasticity,
independence, normality, no-perfect-multicollinearity), and the
linearity-in-parameters distinction that admits quadratic /
cross-product predictor transforms while ruling out genuinely
nonlinear-in-parameters specifications. **Source:**
notes/CFA_note_2.ocr.pdf pp.1-2.

The ANOVA-table material in
[`qm-anova-table.md`](qm-anova-table.md) develops the partition of
total variation: the identity `SST = SSR + SSE` decomposes the sum
of squared deviations of `Y` from its sample mean into the
explained (regression) component and the unexplained (residual)
component, and the mean squares `MSR = SSR / k` and
`MSE = SSE / (n − k − 1)` feed the overall F-statistic
`F = MSR / MSE` with reference distribution `F(k, n − k − 1)` under
the joint-zero null. **Source:** notes/CFA_note_2.ocr.pdf pp.2-3.

The goodness-of-fit material in
[`qm-goodness-of-fit-r2-adj-r2.md`](qm-goodness-of-fit-r2-adj-r2.md)
reads off the ANOVA partition: `R² = SSR / SST = 1 − SSE / SST`
measures the share of variation in `Y` that the regressors explain;
the adjusted form `R̄² = 1 − (1 − R²) · (n − 1) / (n − k − 1)`
introduces a degree-of-freedom penalty so adding a weak predictor
can lower `R̄²`. The mechanical-rise property of `R²` and the
possibility of a negative `R̄²` are diagnostic patterns the analyst
uses to filter junk predictors. **Source:**
notes/CFA_note_2.ocr.pdf pp.3-4.

The information-criterion material in
[`qm-aic-bic-model-selection.md`](qm-aic-bic-model-selection.md)
introduces the Akaike and Schwarz information criteria
`AIC = n · ln(SSE / n) + 2 · (k + 1)` and
`BIC = n · ln(SSE / n) + ln(n) · (k + 1)` as penalty-based ranking
rules for competing regression models. The linear AIC penalty
contrasts with the logarithmic BIC penalty; whenever `ln(n) > 2`,
BIC penalises every additional regressor more harshly than AIC, so
BIC tends to favour parsimony and AIC tends to favour predictive
fit. **Source:** notes/CFA_note_2.ocr.pdf pp.5-6.

## Chapter 2 Overview

The Inference and Model Fit chapter develops the three diagnostic
families the analyst runs on a fitted regression to assess whether
the inferential machinery is reliable.

The hypothesis-test material in
[`qm-regression-hypothesis-tests.md`](qm-regression-hypothesis-tests.md)
develops the per-coefficient t-statistic
`t = (b̂_j − b_{j,H_0}) / SE(b̂_j)` referenced against Student-t at
`n − k − 1` degrees of freedom, the overall F-test referenced
against `F(k, n − k − 1)`, and the partial F-test referenced against
`F(q, n − k − 1)`. Each test pairs a statistic with a specific
reference distribution; the partial F generalises the overall F to
nested-model comparison. **Source:** notes/CFA_note_2.ocr.pdf pp.7.

The assumption-violation material in
[`qm-regression-assumption-violations.md`](qm-regression-assumption-violations.md)
develops the three aggregate-residual diagnostics: Breusch–Pagan
tests `n · R²_resid` for heteroskedasticity; Durbin–Watson tests
first-order serial correlation and Breusch–Godfrey extends to
higher-order serial correlation; the variance-inflation factor
`VIF_j = 1 / (1 − R²_j)` quantifies multicollinearity with
rule-of-thumb thresholds at `>5` (investigate) and `>10` (severe).
Each violation pattern has a characteristic effect on inferential
standard errors. **Source:** notes/CFA_note_2.ocr.pdf pp.7-9.

The influence-analysis material in
[`qm-influence-analysis-leverage.md`](qm-influence-analysis-leverage.md)
develops the per-observation diagnostics: leverage `h_{ii}` with
threshold `h_{ii} > 3 · (k + 1) / n` for high-leverage observations;
leave-one-out studentised residual `e*_i` with the conventional
`|e*_i| > 2` two-sigma outlier flag; Cook's distance as the
combined-influence diagnostic that pairs leverage with studentised
residual to identify deletion-impact observations. **Source:**
notes/CFA_note_2.ocr.pdf pp.10.

## Chapter 3 Overview

The Diagnostics and Extensions chapter develops the time-series and
supervised-learning extensions of the regression toolkit.

The time-series-foundations material in
[`qm-time-series-foundations.md`](qm-time-series-foundations.md)
develops the deterministic-trend models
`y_t = b_0 + b_1 · t + ε_t` (linear) and
`ln(y_t) = b_0 + b_1 · t + ε_t` (log-linear), the AR(p) recursion
`x_t = b_0 + b_1 x_{t-1} + ... + b_p x_{t-p} + ε_t`, the
covariance-stationarity definition that gates OLS-based AR
estimation, and the Dickey–Fuller test rearrangement
`Δx_t = b_0 + g_1 · x_{t-1} + ε_t` for the unit-root null
`H_0: g_1 = 0` with revised critical values. **Source:**
notes/CFA_note_2.ocr.pdf pp.11-12.

The ARCH conditional-heteroskedasticity material in
[`qm-arch-conditional-heteroskedasticity.md`](qm-arch-conditional-heteroskedasticity.md)
develops the auxiliary regression
`ε_t² = a_0 + a_1 · ε_{t-1}² + u_t` whose significance test on `â_1`
diagnoses time-conditional heteroskedasticity in a residual series;
under ARCH the analyst uses the conditional-variance forecast as the
time-`t` risk input and switches the estimator from OLS to GLS.
**Source:** notes/CFA_note_2.ocr.pdf pp.13.

The penalised-regression material in
[`qm-penalized-regression-lasso.md`](qm-penalized-regression-lasso.md)
develops LASSO: the L1-penalised objective
`SSE + λ · Σ |b_j|` adds a hyperparameter-controlled penalty to the
OLS sum of squared residuals and produces a fit that
simultaneously shrinks coefficient magnitudes (regularisation) and
forces some coefficients exactly to zero (feature selection). The
hyperparameter `λ` controls penalty strength. **Source:**
notes/CFA_note_2.ocr.pdf pp.16.

The decision-tree material in
[`qm-decision-trees-and-roots.md`](qm-decision-trees-and-roots.md)
develops the CART algorithm: the feature space is recursively
partitioned by binary splits chosen to widen the separation of
labelled data, with terminal nodes predicting the majority class
(classification) or the mean of labels (regression). The
root → decision-nodes → terminal-nodes taxonomy makes CART
non-parametric: instead of fitting one global function, CART fits a
piecewise-constant prediction over disjoint regions. **Source:**
notes/CFA_note_2.ocr.pdf pp.16-17.

The dimensionality-reduction material in
[`qm-projection-and-dimensionality-reduction.md`](qm-projection-and-dimensionality-reduction.md)
develops PCA: standardise the features, then find the first
principal component as the maximum-variance linear combination, then
each subsequent PC as the next-largest-variance combination
orthogonal to all previous PCs. Keep enough components to cover the
analyst-chosen cumulative-explained-variance threshold and discard
the rest, reducing the feature-space dimensionality from `k` to a
smaller `m < k`. **Source:** notes/CFA_note_2.ocr.pdf pp.17-18.

The supervised-ML-pipeline material in
[`qm-structured-data-ml.md`](qm-structured-data-ml.md) develops the
train / validation / test partition discipline, the bias-variance
distinction (in-sample error reflects bias contribution;
out-of-sample error reflects variance contribution), and the K-fold
cross-validation procedure that rotates each fold through the
validation role exactly once and averages the `K` validation errors
to produce a less-noisy out-of-sample error estimate than a single
holdout split provides. **Source:** notes/CFA_note_2.ocr.pdf
pp.14-15.
