# CFA Quick-Read — Quantitative Methods Volume Outline

## About This Outline

This outline maps each chapter section in the quantitative-methods
volume to one or more authored cards under
`.claude/knowledge/01_quantitative_methods/`. Each leaf section either:

1. names ≥1 backing card by relative path, **or**
2. is explicitly marked `stub — needs card <name>` (the card needs to
   be authored before draft assembly), **or**
3. is explicitly marked `out-of-scope for this volume` (the topic is
   acknowledged but reserved for a different volume).

Every backing card in the map exists on disk (verified by
`scripts/kb/lint_cards.py --check-deps` and `--check-outline`). The
volume draft at `volumes/qm-volume-draft.md` inherits citations from
these backing cards via the chapter-overview anchors at
`.claude/knowledge/01_quantitative_methods/_chapter_overviews.md`.

The required chapters are listed below in the order they will appear
in the assembled draft, matching the prerequisite topology in
`.claude/knowledge/01_quantitative_methods/_dependency_order.md`
(verified by `--check-outline-topological`). Chapter 4 is the v7+
CB-arb synthesis extension authored under the v14 plan; it builds on
the Chapter 1-3 foundation by extending the regression / time-series /
ML toolkit with cross-source synthesis anchors (ESL, ISLP, Tsay,
Greene, Wooldridge) and applying the result to the CB-arb factor
modeling + out-of-sample signal validation domain.

## Chapter 1 — Regression Foundations

This chapter introduces the multiple-linear-regression primitive,
develops the ANOVA partition of total variation, defines the R² and
adjusted-R² goodness-of-fit measures that read off that partition,
and contrasts the AIC and BIC information criteria for model
selection.

### 1.1 Multiple Linear Regression as a Statistical Primitive

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md`](../.claude/knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md)

### 1.2 The ANOVA Partition: SST = SSR + SSE

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-anova-table.md`](../.claude/knowledge/01_quantitative_methods/qm-anova-table.md)

### 1.3 Goodness of Fit: R² and Adjusted R²

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-goodness-of-fit-r2-adj-r2.md`](../.claude/knowledge/01_quantitative_methods/qm-goodness-of-fit-r2-adj-r2.md)

### 1.4 Information-Criterion Model Selection: AIC and BIC

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-aic-bic-model-selection.md`](../.claude/knowledge/01_quantitative_methods/qm-aic-bic-model-selection.md)

## Chapter 2 — Inference and Model Fit

This chapter develops the three diagnostic families an analyst runs
on a fitted regression to assess whether the inferential machinery
is reliable: hypothesis tests on coefficients (per-slope t, overall
and partial F), aggregate-residual assumption-violation tests
(Breusch–Pagan, Durbin–Watson, Breusch–Godfrey, VIF), and the
per-observation influence diagnostics (leverage, studentised
residual, Cook's distance).

### 2.1 Hypothesis Tests on Regression Coefficients

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-regression-hypothesis-tests.md`](../.claude/knowledge/01_quantitative_methods/qm-regression-hypothesis-tests.md)

### 2.2 Assumption-Violation Diagnostics

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-regression-assumption-violations.md`](../.claude/knowledge/01_quantitative_methods/qm-regression-assumption-violations.md)

### 2.3 Per-Observation Influence Analysis

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-influence-analysis-leverage.md`](../.claude/knowledge/01_quantitative_methods/qm-influence-analysis-leverage.md)

## Chapter 3 — Diagnostics and Extensions

This chapter develops the time-series and supervised-learning
extensions of the regression toolkit: time-series foundations
(trend, AR(p), covariance stationarity, Dickey–Fuller), ARCH
conditional heteroskedasticity, and the supervised-ML extensions
(LASSO, CART, PCA, supervised-ML pipeline with bias-variance and
K-fold cross-validation).

### 3.1 Time-Series Foundations: Trend, AR(p), Stationarity, Unit Root

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-time-series-foundations.md`](../.claude/knowledge/01_quantitative_methods/qm-time-series-foundations.md)

### 3.2 ARCH Conditional Heteroskedasticity

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-arch-conditional-heteroskedasticity.md`](../.claude/knowledge/01_quantitative_methods/qm-arch-conditional-heteroskedasticity.md)

### 3.3 LASSO Penalised Regression

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-penalized-regression-lasso.md`](../.claude/knowledge/01_quantitative_methods/qm-penalized-regression-lasso.md)

### 3.4 Classification and Regression Trees (CART)

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-decision-trees-and-roots.md`](../.claude/knowledge/01_quantitative_methods/qm-decision-trees-and-roots.md)

### 3.5 Principal Components and Dimensionality Reduction

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-projection-and-dimensionality-reduction.md`](../.claude/knowledge/01_quantitative_methods/qm-projection-and-dimensionality-reduction.md)

### 3.6 Supervised ML Pipeline and Bias-Variance

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-structured-data-ml.md`](../.claude/knowledge/01_quantitative_methods/qm-structured-data-ml.md)

## Chapter 4 — CB-Arb Synthesis

This chapter extends the Chapter 1-3 regression / time-series / ML
toolkit with the v7+ CB-arb synthesis batch authored under the v14
plan. Four H3 subsections cover the cross-sectional factor-construction
pipeline (ESL Ch.3-4 linear models + ridge / lasso + Ch.10 boosting),
the out-of-sample signal-validation discipline that gates CB-arb
backtest realism (ESL Ch.7 bias-variance + K-fold cross-validation;
ISLP Ch.5 Python supporting), the conditional-variance vol-model
estimation that feeds CB-arb vega (Tsay TSA 3e Ch.3-4 ARCH / GARCH;
Tsay Multivariate Ch.10 BEKK / DCC), and the panel-data fixed-effects
inference that controls for unobserved issuer heterogeneity in
cross-issuer factor regressions (Greene 8e Ch.11; Wooldridge Intro 8e
Ch.13-14 supporting). The chapter lead carries a volume-level capstone
paragraph (per resolved DEC-7) that synthesises the four-card batch
back into the CB-arb statistical-learning pipeline as a single
end-to-end discipline.

### 4.1 CB-Arb Factor Construction (Linear Models, Shrinkage, Boosting)

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-cb-arb-factor-construction.md`](../.claude/knowledge/01_quantitative_methods/qm-cb-arb-factor-construction.md)

### 4.2 Out-of-Sample Signal Validation (Bias-Variance, K-Fold CV)

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-signal-validation-oos-discipline.md`](../.claude/knowledge/01_quantitative_methods/qm-signal-validation-oos-discipline.md)

### 4.3 Conditional Volatility Models (ARCH, GARCH, Multivariate BEKK / DCC)

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-volatility-model-garch-multivariate.md`](../.claude/knowledge/01_quantitative_methods/qm-volatility-model-garch-multivariate.md)

### 4.4 Panel-Data CB-Arb Factor Inference (Fixed / Random Effects, Hausman)

- Backing: [`.claude/knowledge/01_quantitative_methods/qm-panel-cb-factor-inference.md`](../.claude/knowledge/01_quantitative_methods/qm-panel-cb-factor-inference.md)

## Cross-Reference Sanity Check

- Total cards backing the outline: 17 (one card per H3 leaf; no
  card backs multiple leaves; every authored 01 card is reached —
  v7 13-card foundation + v14 4-card CB-arb synthesis extension).
- Stub sections: 0 (all 17 cards authored across Round 1 / Round 2
  / Round 3 of v7 and Round 3 / Round 5 / Round 6 of v14).
- Out-of-scope sections: 0.

## Notes on Mapping Method

- Each leaf section names a single `Backing:` card by relative
  path so the draft assembly can mechanically inherit citations
  from the card.
- One card per leaf: the volume's `### N.k` subsection count equals
  the authored 01 card count (17), which is the AC-9 H3-count-equals-
  card-count rule.
- Outline order matches the prerequisite topology in
  `_dependency_order.md`: each card appears in the outline AFTER all
  of its declared prerequisites. The `--check-outline-topological`
  gate verifies this. The Chapter 4 ordering reflects the dependency
  DAG: the pilot factor-construction card precedes both signal-
  validation and GARCH (its two direct children); the panel-inference
  card depends on both pilot and signal-validation so it lands last.
- Chapter slicing matches the chapter-overview file at
  `.claude/knowledge/01_quantitative_methods/_chapter_overviews.md`:
  Chapter 1 covers cards #1-#4 (Foundations + ANOVA + R² + AIC/BIC),
  Chapter 2 covers cards #5-#7 (Hypothesis tests + assumption
  violations + influence), Chapter 3 covers cards #8-#13 (time-
  series + ARCH + LASSO + CART + PCA + supervised-ML pipeline),
  Chapter 4 covers cards #14-#17 (CB-arb factor construction + signal
  validation + GARCH + panel-data factor inference).
