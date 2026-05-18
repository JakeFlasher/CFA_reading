---
name: understanding-quantitative-methods
description: Routes quantitative-methods questions to the distilled cards under .claude/knowledge/01_quantitative_methods/. Use when tasks mention multiple regression, OLS, Gauss-Markov assumptions, ANOVA decomposition, SST / SSR / SSE, mean-square ratio, F-statistic, R² / adjusted R², AIC / BIC information criteria, model selection, slope-coefficient t-test, overall F-test, partial F-test, regression assumption violations, heteroskedasticity, Breusch-Pagan, serial correlation, Durbin-Watson, Breusch-Godfrey, multicollinearity, variance-inflation factor, VIF, leverage, studentised residual, Cook's distance, influence analysis, time-series, trend model, AR(p), covariance stationarity, unit root, Dickey-Fuller, autocorrelation decay, ARCH(1), conditional heteroskedasticity, GLS, LASSO, L1 penalty, penalised regression, classification and regression trees, CART, decision trees, principal components analysis, PCA, dimensionality reduction, supervised machine learning, train / validation / test, bias-variance, K-fold cross-validation, structured-data ML, or anything under .claude/knowledge/01_quantitative_methods/. Forbids EPUB citations (DEC-2 EPUB-blacklist) and worked numerical examples (Critical Rule 1). The 13 deliverables anchor on `notes/CFA_note_2.ocr.pdf` pp.1-20 (the OCR'd CFA L1 quantitative-methods chapter) with CFA L1 Vol.1 as supporting reference.
---

# Understanding Quantitative Methods

This skill owns every question about the CFA L1 quantitative-methods
toolkit: multiple linear regression and its diagnostics, model-fit
and model-selection statistics, hypothesis tests on regression
coefficients, time-series foundations including unit-root testing
and ARCH conditional heteroskedasticity, and the supervised-machine-
learning extensions covered by the CFA L1 reading on big-data / ML
(LASSO, CART, PCA, the supervised-ML pipeline with bias-variance and
K-fold cross-validation). It is the seventh complete vertical in the
CFA Quick-Read Series alongside 03 (FRA), 05 (Equity), 06 (Fixed
Income & Credit), 07 (Derivatives & Volatility), 08 (Convertible
Bonds), and 09 (Portfolio Management & Asset Pricing).

The 01 surface decomposes 13 cards into three batches: 5 foundational
regression cards (the prototype on regression foundations plus the
4 Batch-0 cards on ANOVA / R² / AIC-BIC / hypothesis tests), 4
inference-and-diagnostics cards (Batch 1: assumption violations,
influence analysis, time-series foundations, ARCH), and 4 extension
cards (Batch 2: LASSO, CART, PCA, supervised-ML pipeline). Every
card anchors on `notes/CFA_note_2.ocr.pdf` (the OCR'd CFA L1
quantitative-methods chapter, pp.1-20) with `CFA L1 Vol.1` as
supporting reference via the `LOS:` frontmatter field for
non-prototype cards.

## Cards (read in this order for unfamiliar tasks)

13 cards across three dependency-clean batches. Read in dependency
order; the prerequisite DAG lives in
[`_dependency_order.md`](../../knowledge/01_quantitative_methods/_dependency_order.md).

### Prototype (the regression-foundations anchor)

1. [`.claude/knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md`](../../knowledge/01_quantitative_methods/qm-multiple-linear-regression-foundations.md)
   — multiple linear regression as a statistical primitive: the
   population conditional-mean equation, the OLS estimator's
   classical Gauss-Markov assumptions, the linearity-in-parameters
   distinction. The math-heavy reference card whose symbolic-only
   OLS estimator `b̂ = (XᵀX)⁻¹ XᵀY` anchors the 01 style.

### First batch (Batch 0 — foundational regression statistics)

2. [`.claude/knowledge/01_quantitative_methods/qm-anova-table.md`](../../knowledge/01_quantitative_methods/qm-anova-table.md)
   — `SST = SSR + SSE` partition; mean squares `MSR`, `MSE`; overall
   F-statistic `F = MSR / MSE` with `F(k, n − k − 1)` reference
3. [`.claude/knowledge/01_quantitative_methods/qm-goodness-of-fit-r2-adj-r2.md`](../../knowledge/01_quantitative_methods/qm-goodness-of-fit-r2-adj-r2.md)
   — `R² = SSR / SST = 1 − SSE / SST` and the adjusted-R²
   degree-of-freedom-penalty correction; the mechanical-rise
   property of `R²` and the negative-`R̄²` regime
4. [`.claude/knowledge/01_quantitative_methods/qm-aic-bic-model-selection.md`](../../knowledge/01_quantitative_methods/qm-aic-bic-model-selection.md)
   — Akaike and Schwarz information criteria with linear (AIC) vs
   log-`n` (BIC) penalty growth; lower-is-better ranking rule;
   parsimony-vs-fit contrast that follows from the explicit
   `ln(n) > 2` threshold
5. [`.claude/knowledge/01_quantitative_methods/qm-regression-hypothesis-tests.md`](../../knowledge/01_quantitative_methods/qm-regression-hypothesis-tests.md)
   — per-coefficient t-test, overall F-test (joint zero null), and
   partial F-test (nested-model comparison) with their respective
   reference distributions

### Second batch (Batch 1 — inference and diagnostics)

6. [`.claude/knowledge/01_quantitative_methods/qm-regression-assumption-violations.md`](../../knowledge/01_quantitative_methods/qm-regression-assumption-violations.md)
   — Breusch–Pagan `n · R²` heteroskedasticity test; Durbin–Watson
   first-order serial-correlation test; Breusch–Godfrey higher-order
   alternative; VIF multicollinearity diagnostic with `>5` and `>10`
   thresholds
7. [`.claude/knowledge/01_quantitative_methods/qm-influence-analysis-leverage.md`](../../knowledge/01_quantitative_methods/qm-influence-analysis-leverage.md)
   — leverage threshold `h_{ii} > 3(k + 1) / n`; leave-one-out
   studentised residual with two-sigma flag; Cook's distance as
   combined-influence diagnostic
8. [`.claude/knowledge/01_quantitative_methods/qm-time-series-foundations.md`](../../knowledge/01_quantitative_methods/qm-time-series-foundations.md)
   — linear / log-linear trend models; AR(p) recursion; covariance
   stationarity; Dickey–Fuller unit-root test via the rearranged
   regression `Δx_t = b_0 + g_1 · x_{t-1} + ε_t`
9. [`.claude/knowledge/01_quantitative_methods/qm-arch-conditional-heteroskedasticity.md`](../../knowledge/01_quantitative_methods/qm-arch-conditional-heteroskedasticity.md)
   — ARCH(1) auxiliary regression `ε_t² = a_0 + a_1 · ε_{t-1}² + u_t`;
   significance test on `â_1`; conditional-variance forecast as the
   time-`t` risk input; OLS-to-GLS estimator switch

### Third batch (Batch 2 — extensions: LASSO, CART, PCA, supervised ML)

10. [`.claude/knowledge/01_quantitative_methods/qm-penalized-regression-lasso.md`](../../knowledge/01_quantitative_methods/qm-penalized-regression-lasso.md)
    — L1-penalised objective `SSE + λ · Σ |b_j|`; shrinkage / feature-
    selection joint effect; `λ` hyperparameter trade-off
11. [`.claude/knowledge/01_quantitative_methods/qm-decision-trees-and-roots.md`](../../knowledge/01_quantitative_methods/qm-decision-trees-and-roots.md)
    — CART recursive-binary-split partition; root / decision /
    terminal node taxonomy; majority-class (classification) and
    mean-label (regression) terminal predictions
12. [`.claude/knowledge/01_quantitative_methods/qm-projection-and-dimensionality-reduction.md`](../../knowledge/01_quantitative_methods/qm-projection-and-dimensionality-reduction.md)
    — PCA standardise → PC1 → orthogonal subsequent PCs;
    cumulative-explained-variance stopping with analyst-chosen
    threshold
13. [`.claude/knowledge/01_quantitative_methods/qm-structured-data-ml.md`](../../knowledge/01_quantitative_methods/qm-structured-data-ml.md)
    — supervised-ML pipeline (train / validation / test partition);
    bias-variance distinction; K-fold cross-validation procedure

## Boundary discipline (route to neighboring subcorpora)

These boundaries are enforced by the per-card `Out of scope:`
declarations and by the `_style_guide.md`'s
RULE-01-BOUNDARY-DISCIPLINE entries. Cite the target card via
`Repo touchpoints:` rather than duplicating its content.

- **Equity beta / factor-exposure regression depth → existing-05.**
  CAPM as a univariate regression of stock excess return on market
  excess return is exemplified here in
  `qm-multiple-linear-regression-foundations.md` cross-references,
  but the equity-specific cost-of-equity / Fama-French depth lives
  in [`understanding-equity-valuation`](../understanding-equity-valuation/SKILL.md)
  cards `eq-equity-cost-of-capital-estimation.md` and
  `eq-fama-french-construction-at-security-level.md`. 01 covers the
  regression machinery itself; 05 covers what the regression OUTPUT
  means for equity valuation.

- **Yield-curve regression / term-structure estimation → existing-06.**
  Spot / par / forward-rate fitting and term-structure-model
  estimation use OLS / GLS regression machinery anchored in 01, but
  the fixed-income / credit-specific application lives in
  [`understanding-fixed-income-and-credit`](../understanding-fixed-income-and-credit/SKILL.md).
  01 covers the regression / GLS / time-series machinery; 06 covers
  the yield-curve interpretation.

- **Portfolio factor-model regression / tracking-error attribution
  → existing-09.** Multi-factor regression
  `R_i = α + β_1 F_1 + ... + β_K F_K + ε` is anchored in 01 (the
  regression mechanics), but the portfolio-context use (tracking
  error, active risk, fundamental law of active management) lives
  in [`understanding-portfolio-management-and-asset-pricing`](../understanding-portfolio-management-and-asset-pricing/SKILL.md)
  cards `pm-tracking-error-and-active-risk.md` and
  `pm-multifactor-asset-pricing-intuition.md`.

- **VaR backtesting regression / forecasting-quality scoring →
  subcorpus 11 (Risk Management, v11 closed).** Backtesting an investment strategy uses regression
  diagnostics anchored in 01, but the risk-management-specific
  forecasting-quality view defers to subcorpus 11 (Risk Management, v11 closed).

- **Alternative-investment factor models → future-12.** Hedge-fund /
  private-equity factor regressions use 01's machinery but the
  AI-specific factor taxonomy defers to future-12.

- **Bias-variance / generalization theory beyond CFA L1 scope.** The
  `qm-structured-data-ml.md` card covers the supervised-ML pipeline
  at CFA L1 reading depth — train / validation / test, K-fold,
  bias-variance distinction. Deeper generalization bounds, Stein's
  identity, kernel methods, and neural-network theory are out of
  scope; the card's `Escalate to Raw When` section names them as
  raw-reference boundaries without citing specific reference
  works.

## Style and rule references

- [`.claude/knowledge/01_quantitative_methods/_style_guide.md`](../../knowledge/01_quantitative_methods/_style_guide.md)
  — per-topic authoring standard (extends shared); codifies
  RULE-01-SYMBOLIC-ONLY, RULE-01-SOURCE-MODE-MARKERS,
  RULE-01-FULL-PATH-CITATION, RULE-01-PROHIBITED-PATTERNS,
  RULE-01-BOUNDARY-DISCIPLINE, RULE-01-DIAGRAM-INTERPRETATION,
  RULE-01-VOL1-NARROW-OR-LOS
- [`.claude/knowledge/01_quantitative_methods/_dependency_order.md`](../../knowledge/01_quantitative_methods/_dependency_order.md)
  — prerequisite DAG (13-card graph)
- [`.claude/knowledge/01_quantitative_methods/_diagram_primitives.md`](../../knowledge/01_quantitative_methods/_diagram_primitives.md)
  — seven named ASCII primitives (regression-scatter-and-fit,
  residual-vs-fitted-plot, anova-decomposition-box,
  hypothesis-test-tail-regions, influence-leverage-plot,
  autocorrelation-decay, model-selection-penalty-curve)
- [`.claude/knowledge/01_quantitative_methods/_source_role_map.md`](../../knowledge/01_quantitative_methods/_source_role_map.md)
  — per-card primary anchor, Vol.1-verification status, and
  Source Stance
- [`.claude/knowledge/_style_guide_common.md`](../../knowledge/_style_guide_common.md)
  — shared cross-cutting rules
- [`CLAUDE.md`](../../../CLAUDE.md) Critical Rules 1-6 (no
  numerical examples, citations required, ASCII diagrams,
  OK/GOOD-rated PDFs only, EPUB blacklist, no invented proofs)

## Source matrix

The authorized 01 sources are recorded in
[`_corpus_planning/05_source_matrix.md`](../../../_corpus_planning/05_source_matrix.md):

- `notes/CFA_note_2.ocr.pdf` (audited GOOD 1683.2 cpp; primary
  anchor for every 01 card; the OCR'd CFA L1 quantitative-methods
  chapter, pp.1-20)
- `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.1
  (audited GOOD; supporting reference; the prototype cites a broad
  Vol.1 span as status quo, but non-prototype cards satisfy FM004
  via the `LOS:` frontmatter field per RULE-01-VOL1-NARROW-OR-LOS
  to avoid propagating an unverified broad supporting cite into
  new card bodies)

Per CITE-012, these are the only two sources authorized for
subcorpus 01.

## Cite consulted files

Every reply that draws on the KB ends with a `## Knowledge
Consulted` section listing the cards or raw sources actually
read. If no KB consultation was needed, write `## Knowledge
Consulted` `N/A — task not KB-relevant this round`.
