# CFA Quick-Read — Quantitative Methods: A Foundations Volume

## Preface

Quantitative methods are the analyst's toolkit for fitting models
to data and judging whether the fitted models are reliable enough
to act on. The CFA Level 1 quantitative-methods reading frames the
toolkit around the multiple linear regression as the central
primitive: the regression's classical Gauss-Markov assumption set,
the per-coefficient sampling distribution, the joint-significance
F-statistic, the goodness-of-fit measures that read off the ANOVA
partition, and the penalty-based ranking rules (AIC, BIC) that
choose among competing fits. **Source:**
notes/CFA_note_2.ocr.pdf pp.1-10.

The reading then extends the toolkit in two directions. First, it
develops the diagnostic stack the analyst runs on a fitted
regression — hypothesis tests on coefficients, aggregate-residual
assumption-violation tests, and per-observation influence
diagnostics — that together decide whether the inferential
machinery is reliable. Second, it covers the time-series and
supervised-learning extensions that recur across the rest of the
CFA L1 curriculum: AR(p) and Dickey–Fuller unit-root testing for
time-series data, ARCH conditional heteroskedasticity for
risk-forecasting in volatile-residual settings, LASSO and CART for
regularised / non-parametric supervised learning, PCA for
dimensionality reduction, and the supervised-ML pipeline that
manages the train / validation / test split. **Source:**
notes/CFA_note_2.ocr.pdf pp.11-20.

This volume is intuition-first but mathematically rigorous. The
governing taste matches the rest of the CFA Quick-Read series:
definitions, symbolic formulas, and asymptotic / monotonicity
arguments yes; plug-and-chug arithmetic no. The backing card layer
at
[`.claude/knowledge/01_quantitative_methods/`](../.claude/knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md)
carries every formula's primary citation and source-mode marker
(`(source ASSERTS)` / `(source DECOMPOSES)`) keyed to the OCR'd
CFA L1 quantitative-methods chapter at
[`notes/CFA_note_2.ocr.pdf`](../notes/CFA_note_2.ocr.pdf).
**Source:** notes/CFA_note_2.ocr.pdf pp.1-20.

## Chapter 1 — Regression Foundations

This chapter assembles the four conceptual primitives the rest of
the volume invokes: the multiple-linear-regression model as a
statistical primitive, the ANOVA partition of total variation, the
R² / adjusted-R² goodness-of-fit measures that read off that
partition, and the AIC / BIC information criteria that supply
penalty-based ranking of competing fits. The per-section primary
sources are recorded in the chapter overview index.
[Backing card](../.claude/knowledge/01_quantitative_methods/_chapter_overviews.md#chapter-1-overview)

### 1.1 Multiple Linear Regression as a Statistical Primitive

A multiple linear regression posits that the conditional mean of a
target variable `Y` is a linear function of `k` explanatory
variables `(x_1, ..., x_k)` with an additive zero-mean error term
`ε`. The regression is "multiple" because more than one predictor
enters simultaneously; it is "linear" not in the predictors
themselves but in the parameters `(b_0, b_1, ..., b_k)` — quadratic
or cross-product predictor transforms remain admissible as long as
the parameters multiply functions of the predictors linearly.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md#intuition)

The classical Gauss-Markov assumption set (linearity,
homoskedasticity, independence, normality, and no-perfect-
multicollinearity) is the condition under which the OLS estimator
recovers the population coefficients with the clean unbiased-and-
efficient sampling distribution that the inference machinery later
in the volume depends on. Each assumption disabled changes a
property of the estimator; the diagnostic chapters that follow are
organised by which assumption the violation breaks.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md#definition)

### 1.2 The ANOVA Partition: SST = SSR + SSE

The ANOVA partition splits the total variation of `Y` across the
fitted regression's `n` observations into an explained component
and an unexplained component. The identity `SST = SSR + SSE` holds
exactly when the regression includes an intercept term; `SST` is
the sum of squared deviations of `Y` from the sample mean, `SSR` is
the sum of squared deviations of the fitted values from the sample
mean (the explained component), and `SSE` is the sum of squared
residuals (the unexplained component).
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-anova-table.md#definition)

The partition feeds the overall F-test of joint significance via
the mean squares `MSR = SSR / k` and `MSE = SSE / (n − k − 1)`.
The ratio `F = MSR / MSE` is distributed under the joint null
`H_0: b_1 = b_2 = ... = b_k = 0` as `F(k, n − k − 1)`. A large `F`
indicates that the regressors explain more variation than chance
under the null would predict.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-anova-table.md#mathematical-reasoning)

### 1.3 Goodness of Fit: R² and Adjusted R²

The coefficient of determination `R² = SSR / SST = 1 − SSE / SST`
reads the ANOVA partition off the regression: it is the fraction
of total variation in `Y` that the regressors explain. The
identity `R² ∈ [0, 1]` holds in the with-intercept setting. The
adjusted form `R̄² = 1 − (1 − R²) · (n − 1) / (n − k − 1)`
introduces a degree-of-freedom-penalty correction so that adding
weak predictors can lower the adjusted R² even when the raw R²
rises mechanically.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-goodness-of-fit-r2-adj-r2.md#definition)

The mechanical-rise property of raw R² — it can never fall when an
extra predictor is added, because OLS on the augmented design can
always replicate the smaller-model fit by zeroing the new
coefficient — is what makes raw R² unreliable as a model-comparison
statistic and motivates the adjusted form. The adjusted form can
even go negative when the residual mean square exceeds the sample
variance of `Y`, signalling that the predictors carry less
information than the unconditional mean does.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-goodness-of-fit-r2-adj-r2.md#mathematical-reasoning)

### 1.4 Information-Criterion Model Selection: AIC and BIC

The Akaike and Schwarz information criteria offer a penalty-based
ranking of competing regression models that adapts to non-nested
comparison (where the partial F-test does not apply). The Akaike
form is `AIC = n · ln(SSE / n) + 2 · (k + 1)`; the Schwarz form is
`BIC = n · ln(SSE / n) + ln(n) · (k + 1)`. Both criteria share the
goodness-of-fit term `n · ln(SSE / n)` and differ only in the
penalty multiplier — linear in AIC's case, logarithmic in BIC's
case. The decision rule is lower-is-better: among candidate models,
pick the one with the smallest AIC (or smallest BIC).
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-aic-bic-model-selection.md#definition)

The penalty contrast is what drives every practical guideline that
follows: whenever `ln(n) > 2`, BIC penalises every additional
regressor more harshly than AIC does, so BIC tends to favour
parsimony at non-trivial sample sizes while AIC tends to favour
predictive fit. The two criteria can disagree on the winner; the
analyst's choice between them reflects the trade-off between
parsimony and prediction priority for the question at hand.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-aic-bic-model-selection.md#mathematical-reasoning)

## Chapter 2 — Inference and Model Fit

This chapter develops the three diagnostic families the analyst
runs on a fitted regression to assess whether the inferential
machinery is reliable: hypothesis tests on the coefficients,
aggregate-residual assumption-violation diagnostics, and the
per-observation influence diagnostics. The per-section primary
sources are recorded in the chapter overview index.
[Backing card](../.claude/knowledge/01_quantitative_methods/_chapter_overviews.md#chapter-2-overview)

### 2.1 Hypothesis Tests on Regression Coefficients

The per-coefficient t-test of the null `H_0: b_j = b_{j,H_0}`
against the two-sided alternative uses the statistic
`t = (b̂_j − b_{j,H_0}) / SE(b̂_j)`, referenced against Student-t
with `n − k − 1` degrees of freedom under the classical-assumption
set. The two-tailed rejection region at significance `α` is
`|t| > t_{1 − α/2, n − k − 1}`; one-tailed alternatives use the
corresponding asymmetric region when an a-priori directional
hypothesis is appropriate.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-regression-hypothesis-tests.md#definition)

The overall F-test of joint significance tests `H_0: all b_j = 0`
against the alternative that at least one slope is non-zero, using
the F-statistic `F = MSR / MSE` from the ANOVA table referenced
against `F(k, n − k − 1)`. The partial F-test generalises this to
nested-model comparison: the statistic
`F_partial = ((SSE_R − SSE_U) / q) / (SSE_U / (n − k − 1))` is
referenced against `F(q, n − k − 1)` under the joint null that
the `q` restricted coefficients are zero. Both F-tests are
right-tailed: large statistic implies reject.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-regression-hypothesis-tests.md#mathematical-reasoning)

### 2.2 Assumption-Violation Diagnostics

Three aggregate-residual diagnostics detect the most common
violations of the classical-assumption set. The Breusch–Pagan test
regresses squared residuals on the original predictors and uses
`n · R²_resid` as the heteroskedasticity test statistic. The
Durbin–Watson statistic tests for first-order serial correlation
(values near `2` indicate no first-order correlation, near `0`
positive serial correlation, near `4` negative serial correlation);
the Breusch–Godfrey test extends to higher-order serial correlation.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-regression-assumption-violations.md#definition)

Multicollinearity is detected by the variance-inflation factor
`VIF_j = 1 / (1 − R²_j)`, where `R²_j` is the coefficient of
determination from regressing predictor `j` on the remaining
predictors. The rule-of-thumb thresholds are `VIF > 5` (worth
investigating) and `VIF > 10` (severe). Each violation pattern has
a characteristic effect on inferential standard errors:
heteroskedasticity and positive serial correlation inflate apparent
t-statistics (Type I error bias); multicollinearity inflates
standard errors of the affected coefficients (Type II error bias)
even when joint fit remains adequate.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-regression-assumption-violations.md#mathematical-reasoning)

### 2.3 Per-Observation Influence Analysis

Aggregate-residual diagnostics tell the analyst whether the
classical-assumption set is intact in the aggregate but do not
identify individual observations whose presence in the sample
materially shifts the fitted coefficient vector. The
influence-analysis toolkit fills that gap: leverage `h_{ii}` scores
how unusual the predictor profile of observation `i` is (with the
threshold `h_{ii} > 3 · (k + 1) / n` flagging high-leverage
observations); the studentised residual `e*_i` scores how unusual
the residual is, with the conventional `|e*_i| > 2` two-sigma
outlier flag.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-influence-analysis-leverage.md#definition)

Cook's distance pairs leverage with studentised residual into a
combined-influence diagnostic: a large value flags observations
whose deletion would materially shift the fitted coefficients. The
three statistics are complementary, not redundant — a high-leverage
observation on the fitted line carries small Cook's distance, and
a low-leverage aggregate outlier also produces small Cook's
distance; the dangerous overlap is observations with BOTH non-
negligible leverage AND a sizeable studentised residual, and that
is precisely what Cook's distance captures.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-influence-analysis-leverage.md#mathematical-reasoning)

## Chapter 3 — Diagnostics and Extensions

This chapter develops the time-series and supervised-learning
extensions of the regression toolkit: time-series foundations
(trend, AR(p), covariance stationarity, Dickey–Fuller unit-root
test), ARCH conditional heteroskedasticity, and the four
supervised-learning topics that the CFA L1 reading covers (LASSO,
CART, PCA, the supervised-ML pipeline with bias-variance and
K-fold cross-validation). The per-section primary sources are
recorded in the chapter overview index.
[Backing card](../.claude/knowledge/01_quantitative_methods/_chapter_overviews.md#chapter-3-overview)

### 3.1 Time-Series Foundations: Trend, AR(p), Stationarity, Unit Root

Time-series observations are not exchangeable rows: observation
`t` is naturally close to observation `t − 1` in clock-order, and
that serial dependence must enter the model directly through a lag
structure. The two basic time-series models the CFA notes cover
are the deterministic trend (linear `y_t = b_0 + b_1 · t + ε_t` or
log-linear `ln(y_t) = b_0 + b_1 · t + ε_t`) and the autoregressive
AR(p) recursion
`x_t = b_0 + b_1 · x_{t-1} + ... + b_p · x_{t-p} + ε_t`.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-time-series-foundations.md#definition)

Covariance stationarity (constant mean, constant variance, lag-`k`
autocovariance depending only on `k`) is the gating condition for
OLS-based AR estimation. When the AR(1) slope `b_1` equals `1` the
series has a unit root, has no finite mean-reverting level, and OLS
is invalid. The Dickey–Fuller test rearranges the AR(1) regression
as `Δx_t = b_0 + g_1 · x_{t-1} + ε_t` with `g_1 = b_1 − 1` and
tests `H_0: g_1 = 0` using revised critical values; failing to
reject implies the unit-root verdict, after which the series must
be first-differenced before AR estimation can proceed.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-time-series-foundations.md#mathematical-reasoning)

### 3.2 ARCH Conditional Heteroskedasticity

The aggregate-residual heteroskedasticity test from Chapter 2
detects whether residual variance depends on the original
PREDICTORS. The time-series counterpart asks a different question:
whether the residual variance at time `t` depends on what the
residual variance was at time `t − 1`. The ARCH(1) auxiliary
regression `ε_t² = a_0 + a_1 · ε_{t-1}² + u_t` operationalises this
diagnostic; a significant coefficient `â_1` is the conditional-
heteroskedasticity verdict.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-arch-conditional-heteroskedasticity.md#definition)

Under ARCH the analyst's risk forecast at time `t` should use the
conditional variance `σ_t² = a_0 + a_1 · ε_{t-1}²` rather than the
unconditional variance, because the conditional form is time-
varying and depends on the most recent squared residual. The
estimator also switches from OLS to GLS: OLS coefficient estimates
remain unbiased under ARCH but their standard errors are wrong;
GLS recovers the correct inferential apparatus.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-arch-conditional-heteroskedasticity.md#mathematical-reasoning)

### 3.3 LASSO Penalised Regression

When the predictor count `k` is large relative to the sample size
`n`, OLS tends to over-fit, producing many small-but-nonzero
coefficients that capture sample noise. LASSO ("least absolute
shrinkage and selection operator") adds an L1 penalty term to the
OLS objective: instead of minimising `SSE` alone, LASSO minimises
`SSE + λ · Σ |b_j|`, where `λ ≥ 0` is a hyperparameter that
controls penalty strength.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-penalized-regression-lasso.md#definition)

The L1 form of the penalty has a structural consequence: as `λ`
grows, more coefficient estimates are pushed exactly to zero rather
than just shrunk toward zero. LASSO thus simultaneously regularises
the fit (shrinkage) and performs feature selection (the zeroed
predictors are excluded from the fitted model). The kept predictors
form the LASSO-selected feature set; the analyst tunes `λ` to
balance fit and parsimony.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-penalized-regression-lasso.md#mathematical-reasoning)

### 3.4 Classification and Regression Trees (CART)

CART asks a fundamentally different question from linear
regression: instead of fitting one global function over the entire
feature space, it partitions the feature space into a tree of
disjoint regions and fits a simple constant prediction in each
region. The partitioning proceeds by recursive binary splits at
each level of the tree; the algorithm chooses a feature and a
split-point that best separates the labelled data, then recurses.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-decision-trees-and-roots.md#definition)

The tree has three node types: the root node at the top, decision
nodes in the middle (where a feature-and-split-point routes each
observation to a left or right child), and terminal nodes at the
leaves (where the algorithm stops splitting). The stopping rule
fires when further splits no longer materially reduce the
classification error. Terminals predict the majority class
(classification problems) or the mean of the labels (regression
problems).
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-decision-trees-and-roots.md#mathematical-reasoning)

### 3.5 Principal Components and Dimensionality Reduction

When the predictor count `k` is large and many predictors are
highly correlated, most of the meaningful variation lives in a
much smaller number of effective directions. Principal components
analysis rotates the original feature matrix onto a new orthogonal
coordinate system whose axes — the principal components — are
aligned with the directions of maximum variance. The procedure
standardises the features, finds the first PC as the maximum-
variance linear combination, then each subsequent PC as the next-
largest-variance combination orthogonal to all previous PCs.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-projection-and-dimensionality-reduction.md#definition)

The analyst keeps enough principal components to cover the chosen
cumulative-explained-variance threshold `τ` and discards the rest,
reducing the feature-space dimensionality from `k` to a smaller
`m < k` without losing much of the explanatory signal. Because the
retained components are uncorrelated by construction, PCA also
remedies the multicollinearity-induced ill-conditioning of
`(X^T X)` in the original feature matrix.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-projection-and-dimensionality-reduction.md#mathematical-reasoning)

### 3.6 Supervised ML Pipeline and Bias-Variance

Supervised machine learning maps a set of input features `X` to a
target variable `Y` using labelled training data. The fitted model
is a function `f̂(X) ≈ Y` whose quality depends on how well it
generalises from the training data to new, previously-unseen
inputs. The pipeline partitions the labelled data into three
disjoint samples: the training sample fits the model parameters;
the validation sample tunes the hyperparameters; the test sample
provides the final out-of-sample error estimate after the chosen
model is fixed.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-structured-data-ml.md#definition)

In-sample error reflects the bias contribution and out-of-sample
error reflects the variance contribution; the analyst diagnoses
which dominates from the relative size of the two error
measurements and adjusts model complexity accordingly. K-fold
cross-validation rotates each of `K` folds through the validation
role once and averages the `K` validation errors, producing a
less-noisy out-of-sample error estimate than a single train /
validation split provides. K-fold is the standard pipeline
companion to the train / validation / test partition.
[Backing card](../.claude/knowledge/01_quantitative_methods/qm-structured-data-ml.md#mathematical-reasoning)
