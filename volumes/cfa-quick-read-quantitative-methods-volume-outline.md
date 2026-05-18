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

The three required chapters are listed below in the order they will
appear in the assembled draft, matching the prerequisite topology in
`.claude/knowledge/01_quantitative_methods/_dependency_order.md`
(verified by `--check-outline-topological`).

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

## Cross-Reference Sanity Check

- Total cards backing the outline: 13 (one card per H3 leaf; no
  card backs multiple leaves; every authored 01 card is reached).
- Stub sections: 0 (all 13 cards authored across Round 1 / Round 2
  / Round 3).
- Out-of-scope sections: 0.

## Notes on Mapping Method

- Each leaf section names a single `Backing:` card by relative
  path so the draft assembly can mechanically inherit citations
  from the card.
- One card per leaf: the volume's `### N.k` subsection count equals
  the authored 01 card count (13), which is the AC-9 H3-count-equals-
  card-count rule.
- Outline order matches the prerequisite topology in
  `_dependency_order.md`: each card appears in the outline AFTER all
  of its declared prerequisites. The `--check-outline-topological`
  gate verifies this.
- Chapter slicing matches the chapter-overview file at
  `.claude/knowledge/01_quantitative_methods/_chapter_overviews.md`:
  Chapter 1 covers cards #1-#4 (Foundations + ANOVA + R² + AIC/BIC),
  Chapter 2 covers cards #5-#7 (Hypothesis tests + assumption
  violations + influence), Chapter 3 covers cards #8-#13 (time-
  series + ARCH + LASSO + CART + PCA + supervised-ML pipeline).
