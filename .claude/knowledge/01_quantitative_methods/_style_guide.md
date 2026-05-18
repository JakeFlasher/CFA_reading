# Quantitative-Methods Card Style Guide

Extends: ../_style_guide_common.md

This guide is the per-topic authoring standard for
`.claude/knowledge/01_quantitative_methods/*.md`. Cross-cutting rules
(rigor density, ASCII diagram complexity, citation density, prohibited
patterns) live in the shared guide referenced above. This file carries
01-specific additions:

- the SYMBOLIC-ONLY mathematical reasoning policy (algebra and symbolic
  derivations allowed; numerical evaluation forbidden) per Critical
  Rule 1 in `CLAUDE.md`;
- the SOURCE-PROVES-VS-ASSERTS-VS-DECOMPOSES marker policy governing
  every formula block in a card's Mathematical Reasoning section;
- the FULL-PATH BODY-CITATION convention: every `**Source:**` marker
  uses the full PDF path `notes/CFA_note_2.ocr.pdf pp.<N-M>` (NOT the
  short alias `CFA_note_2 notes pp.<N-M>` that the prototype Round-0
  draft used);
- the PROHIBITED-PATTERNS list specific to quantitative methods
  (regression numerical examples, hypothesis-test p-value plug-ins,
  ANOVA worked SS partitions, AIC/BIC numeric comparisons, leverage
  threshold plug-ins, AR(p) parameter fits, LASSO lambda tuning runs);
- the BOUNDARY-DISCIPLINE specifying which content belongs in 01 vs
  in adjacent existing or future subcorpora (existing-05 / existing-06
  / existing-09 / 11_risk_management (closed v11) / future-12);
- the DIAGRAM-INTERPRETATION rules (regression scatter labels are
  symbolic; ANOVA SS partition shows decomposition structure not
  numeric magnitudes; tail-region hypothesis-test diagram shows
  critical-value structure not specific α values).

## Topic-specific additions

### SYMBOLIC-ONLY policy

Symbolic algebra is allowed and encouraged. The OLS estimator
`b̂ = (XᵀX)⁻¹ XᵀY` may appear in any card. The ANOVA identity
`SST = SSR + SSE` and the F-statistic `F = MSR / MSE` may appear. The
coefficient-of-determination identity `R² = SSR / SST = 1 − SSE / SST`
and the adjusted-R² penalty `R̄² = 1 − (1 − R²) · (n − 1) / (n − k − 1)`
may appear. The information-criterion formulas
`AIC = n · ln(SSE / n) + 2(k + 1)` and
`BIC = n · ln(SSE / n) + ln(n) · (k + 1)` may appear. The slope-coefficient
t-statistic `t = (b̂_j − b_{j,H₀}) / SE(b̂_j)` and the joint-significance
null `H₀: b_1 = b_2 = ... = b_k = 0` may appear. The variance-inflation
factor `VIF_j = 1 / (1 − R²_j)` may appear. The leverage threshold
`h_{ii} > 3(k + 1) / n` and Cook's-distance combined-influence rule
may appear. The AR(p) recursion
`x_t = b_0 + b_1 x_{t-1} + ... + b_p x_{t-p} + ε_t` and the
covariance-stationarity definition may appear. The ARCH(1) recursion
`ε_t² = a_0 + a_1 ε_{t-1}² + u_t` may appear. The L1-penalized objective
`SSE + λ · Σ |b_j|` may appear.

Plug-and-chug arithmetic is forbidden per the shared guide's
PROHIBITED-PATTERNS section and Critical Rule 1 in `CLAUDE.md`. The
01 style guide specifies the prohibited patterns concretely below.

Rule ID: RULE-01-SYMBOLIC-ONLY

### SOURCE-PROVES-VS-ASSERTS-VS-DECOMPOSES marker policy

Every formula block in a `## Mathematical Reasoning` section MUST
carry an explicit marker declaring how the source treats the result:

- `(source PROVES)` — the cited source gives a derivation that
  establishes the result from earlier postulates. Rare in
  `notes/CFA_note_2.ocr.pdf` because the OCR'd notes are handwritten
  lecture notes that compress proofs into asserted results.
- `(source ASSERTS)` — the cited source states the result as a
  named formula or rule without deriving it from earlier postulates.
  The dominant mode in `notes/CFA_note_2.ocr.pdf` for QM topics.
- `(source DECOMPOSES)` — the cited source breaks a composite
  quantity into its parts (e.g., `SST = SSR + SSE` for ANOVA, CART
  partition into root / decision / terminal nodes) without proving
  the parts add up under arbitrary perturbations.

The marker is placed at the end of the formula block's introductory
sentence or as a parenthetical on the formula's `**Source:**` line.
Each formula block carries exactly one marker; multi-step derivations
carry the strictest applicable marker (PROVES > DECOMPOSES > ASSERTS
in declarative strength).

The marker is keyed to the `_source_role_map.md` row's `reason` cell:
a row whose reason says "notes ASSERT the OLS regression equation,
slope-coefficient meanings, and the Gauss-Markov assumption set" binds
the corresponding card's regression-equation and Gauss-Markov formula
blocks to the `(source ASSERTS)` marker form. A row whose reason says
"notes DECOMPOSE SST into SSR + SSE" binds the ANOVA-decomposition
formula block to the `(source DECOMPOSES)` marker form.

A card stating a result the source only asserts WITHOUT the
`(source ASSERTS)` marker is flagged at Codex calibration.
A card inventing a derivation the source does not contain — even one
that is correct — is flagged at Codex calibration as a Critical Rule
6 violation (paraphrase what the source proves; assert and label what
the source merely asserts).

Rule ID: RULE-01-SOURCE-MODE-MARKERS

### FULL-PATH BODY-CITATION convention

Every `**Source:**` marker in a card body MUST use the full PDF path:

    **Source:** notes/CFA_note_2.ocr.pdf pp.<N-M>

Supporting CFA L1 Vol.1 citations use the AC-2.1 qualifier form:

    **Source:** notes/CFA_note_2.ocr.pdf pp.<N-M>;
                CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.1/pp.<P-Q>

The short alias `CFA_note_2 notes pp.N-M` used by the Round-0 prototype
draft is NOT admissible. The prototype's body citations are normalized
to full-path form when the prototype is touched in any subsequent
batch; until then the prototype's existing short-alias citations
remain as the documented status quo (the linter's CITE-005 / CITE-009
rules do not reject the short alias outright because the prototype
predates this guide, but new cards MUST use the full-path form, and
any prototype rewrite MUST normalize at the same time).

Rule ID: RULE-01-FULL-PATH-CITATION

### PROHIBITED-PATTERNS list

01 cards MUST NOT contain any of the following patterns. Each pattern
is rejected by NUM-001 / NUM-002 (when arithmetic is detected) or by
manual review at Codex calibration.

- **Regression numerical examples.** "Suppose Y = 2 + 3·x_1 − 0.5·x_2 + ε
  with σ² = 4 and n = 100. Compute SE(b̂_1)." Symbolic estimator yes;
  numeric instantiation no. The `regression-scatter-and-fit` primitive
  captures the scatter-and-line structure conceptually.
- **Hypothesis-test p-value plug-ins.** "t-statistic = 2.34 with 95 df;
  p-value ≈ 0.021; reject H₀." Symbolic t-statistic form yes; numeric
  p-value evaluation no.
- **ANOVA worked SS partitions.** "SST = 200, SSR = 140, SSE = 60;
  MSR = 140 / 2 = 70; MSE = 60 / 97 = 0.62; F = 70 / 0.62 = 113."
  Symbolic decomposition `SST = SSR + SSE` and the F-ratio form
  `F = MSR / MSE` are in scope; specific numeric partitions are not.
- **AIC / BIC numeric comparisons.** "Model A has AIC = 230; Model B
  has AIC = 225; choose B." Symbolic information-criterion formulas
  yes; specific numeric comparisons no.
- **Leverage threshold plug-ins.** "k = 3, n = 100, threshold = 3·(3+1)/100 = 0.12;
  observation 42 has h_{ii} = 0.15 > 0.12, flag as influential."
  Symbolic threshold formula `h_{ii} > 3(k+1)/n` yes; numeric flag no.
- **AR(p) parameter fits.** "AR(1) on data gives b_1 = 0.85; series is
  stationary because |0.85| < 1." Symbolic stationarity condition
  `|b_1| < 1` yes; fitted-coefficient values no.
- **LASSO lambda tuning runs.** "λ = 0.1 keeps 8 of 12 features; λ = 1.0
  keeps 3; cross-validated optimum λ* = 0.42." Symbolic penalty term
  `λ · Σ |b_j|` and the L1-shrinkage-and-selection mechanism are in
  scope; specific numeric λ values and feature retention counts are not.
- **CART worked split tables.** "Node 1 splits on x_1 ≤ 0.5: left has 60
  observations with class 1; right has 40 with class 0. Gini = 0.32."
  Symbolic recursive-binary-split mechanism yes; specific node counts
  and impurity numerics no.
- **PCA worked variance-explained tables.** "First PC explains 0.62 of
  variance; second 0.21; third 0.09." Symbolic PCA pipeline
  (standardize → orthogonal eigenvectors → cumulative explained variance)
  yes; specific variance percentages no.

Rule ID: RULE-01-PROHIBITED-PATTERNS

### BOUNDARY-DISCIPLINE

Cross-subcorpus boundary placement. Each rule specifies where 01 stops
and which existing or future subcorpus picks up. The rule is enforced
by per-card `Out of scope:` declarations and by SKILL routing at the
`understanding-quantitative-methods` skill router.

- **Equity beta / factor-exposure regression depth → existing-05.**
  CAPM as a univariate regression of stock excess return on market
  excess return — the slope IS beta — is exemplified in 01's
  `qm-multiple-linear-regression-foundations.md` cross-reference, but
  the equity-specific cost-of-equity / Fama-French depth lives in
  `eq-equity-cost-of-capital-estimation.md` and
  `eq-fama-french-construction-at-security-level.md`. 01 covers the
  regression machinery itself; 05 covers what the regression OUTPUT
  means for equity valuation.

- **Yield-curve regression / term-structure estimation → existing-06.**
  Spot / par / forward-rate fitting and term-structure-model estimation
  use OLS / GLS regression machinery anchored in 01, but the
  fixed-income / credit-specific application lives in 06. 01 covers
  the regression / GLS / time-series machinery; 06 covers the
  yield-curve interpretation and the curve-fitting decisions.

- **Portfolio factor-model regression / tracking-error attribution
  → existing-09.** Multi-factor regression `R_i = α + β_1 F_1 + ... +
  β_K F_K + ε` is anchored in 01 (the regression mechanics), but the
  portfolio-context use (tracking error, active risk, fundamental
  law of active management) lives in
  `pm-tracking-error-and-active-risk.md`,
  `pm-multifactor-asset-pricing-intuition.md`. 01 covers the
  regression mechanics; 09 covers the portfolio decomposition.

- **VaR backtesting regression / forecasting-quality scoring →
  11_risk_management (closed v11).** Backtesting an investment strategy uses regression
  diagnostics anchored in 01, but the risk-management-specific
  forecasting-quality view (loss-function design, real-rate /
  policy-rate decomposition, VaR backtest framework) defers to
  11_risk_management (closed v11).

- **Alternative-investment factor models → future-12.** Hedge-fund /
  private-equity factor regressions use 01's machinery but the
  AI-specific factor taxonomy (illiquidity premium, smoothing biases)
  defers to future-12.

- **Bias-variance / generalization theory beyond CFA L1 scope.** The
  `qm-structured-data-ml.md` card covers the supervised-ML pipeline
  AT CFA L1 reading depth — train / validation / test, K-fold,
  bias-variance distinction. Deeper bias-variance / generalization
  bounds, Stein's identity, kernel methods, neural-network theory are
  OUT of scope; the card's `Escalate to Raw When` section names the
  appropriate raw references (Hastie & Tibshirani, Wasserman) without
  citing them.

Rule ID: RULE-01-BOUNDARY-DISCIPLINE

### DIAGRAM-INTERPRETATION rules

The 7 ASCII primitives in `_diagram_primitives.md` enforce:

- **Regression scatter labels are symbolic.** The
  `regression-scatter-and-fit` primitive shows `(x_i, y_i)` cloud and
  the fitted line `ŷ = b̂_0 + b̂_1 · x` symbolically — no specific
  data points and no fitted slope value.

- **Residual-vs-fitted plot shows pattern, not magnitude.** The
  `residual-vs-fitted-plot` primitive shows the diagnostic structure
  (zero-mean horizontal band, fan-shape under heteroskedasticity)
  without specific residual values; the card body's prose distinguishes
  the homoskedastic / heteroskedastic visual cues.

- **ANOVA decomposition box shows partition structure.** The
  `anova-decomposition-box` primitive shows `SST` decomposed into
  `SSR + SSE` with symbolic component labels — no specific sum-of-
  squares numbers and no specific F-ratio.

- **Hypothesis-test tail regions show critical-value structure.** The
  `hypothesis-test-tail-regions` primitive shows the two-tailed
  critical-region symmetric layout `−t_crit` / `0` / `+t_crit` and
  the rejection-region shading — no specific α value and no specific
  critical-value number.

- **Influence-leverage plot shows positional structure.** The
  `influence-leverage-plot` primitive shows the leverage-vs-residual
  plane with the threshold band `3(k+1)/n` symbolic — no specific
  threshold number and no specific data points.

- **Time-series autocorrelation decay shows shape, not magnitudes.**
  The `autocorrelation-decay` primitive shows the
  geometric `ρ_k = b_1^k` decay envelope under a stable AR(1) with
  `|b_1| < 1` and the unit-root contrast (persistent autocorrelation
  not decaying) — no specific decay rate and no specific lag-k value.

- **Model-selection penalty curve shows shape contrast.** The
  `model-selection-penalty-curve` primitive shows AIC vs BIC penalty
  curves as a function of model complexity `k` — the linear AIC slope
  `2(k+1)` vs the log-n BIC slope `ln(n)·(k+1)` rendered as comparative
  shapes — no specific n, no specific k* optimum.

Rule ID: RULE-01-DIAGRAM-INTERPRETATION

### CFA Relevance hint guidance for 01

The shared frontmatter field `CFA Relevance:` accepts `core`,
`adjacent`, or `extension`. For 01 cards:

- `core`: REQUIRED for every 01 card authored in this vertical. The
  notes' QM chapter (pp.1-20 per `_cfa_note_2_chapter_ledger.md`) maps
  to CFA L1 Vol.1 quantitative readings; every card anchors on the
  notes and supports with Vol.1. `Source Stance:` is `primary-cfa-notes`
  per `_source_role_map.md` (the audit-stance invariant). FM004 fires
  if a `CFA Relevance: core` card omits the CFA L1 supporting cite OR
  omits a `LOS:` field; this is the same contract enforced on 03 / 05
  / 06 / 07 / 08 / 09 CFA-core cards.

- `extension`: reserved for future-round 01 cards that go beyond CFA
  L1 scope (logistic regression, Cox proportional hazards, kernel
  methods). None planned in v7.

- `adjacent`: reserved for 01 cards that bridge into existing 05 /
  06 / 09 (regression / time-series machinery applied in those
  verticals). None planned in v7; the AC-13 cross-link pass uses
  `Repo touchpoints:` rather than `CFA Relevance: adjacent`.

The frontmatter linter enforces (via FM004) that every
`CFA Relevance: core` card cites either the combined CFA L1 PDF (with
the `Vol.<N>/pp.<P-Q>` qualifier) OR carries a `LOS:` field. Per the
AC-1 narrow-span invariant, every non-prototype 01 card has
`vol1_span: Vol.1 SUPPORTING NOT VERIFIED` in `_source_role_map.md`,
so non-prototype 01 cards MUST satisfy FM004 via the `LOS:` field
(e.g., `LOS: CFA L1 Vol.1 R8 LOS a/b/c`) and MUST NOT inline a Vol.1
page-span citation in the body until narrow Vol.1 verification lands
for the specific card. Reusing the prototype's broad
`Vol.1/pp.300-360` band on a non-prototype card is prohibited:
propagating an unverified broad supporting span into a new card body
violates AC-1's narrow-span invariant and the `_source_role_map.md`
sentinel rule. The prototype card itself keeps its existing broad
`Vol.1/pp.300-360` supporting cite as documented status quo (it
predates the narrow-span rule); Batch 0 normalizes only the
prototype's body-citation phrasing to the full-path form, not the
breadth of its Vol.1 span.

Rule ID: RULE-01-VOL1-NARROW-OR-LOS

## Positive Exemplar

The prototype `qm-multiple-linear-regression-foundations.md` is the
intended model for math-heavy 01 cards: it states the OLS estimator
`b̂ = (XᵀX)⁻¹ XᵀY` symbolically without numerical instantiation,
identifies the Gauss-Markov assumptions one by one, ties each
assumption to the OLS property it controls (unbiasedness, efficiency,
inference validity), and `Escalate to Raw When` enumerates the regime
boundaries (panel data, censored Y, nonlinear-in-parameters models)
where the OLS apparatus breaks. The prototype's two ASCII diagrams
fit within 80 columns, every paragraph carries a full-path
`notes/CFA_note_2.ocr.pdf` citation, and every Mathematical Reasoning
formula block carries an explicit `(source ASSERTS)` marker.

Two exemplars per the 06 / 07 / 08 / 09 / 05 / 03 pattern:

- **Math-heavy reference**:
  [`qm-multiple-linear-regression-foundations.md`](qm-multiple-linear-regression-foundations.md)
  — symbolic OLS estimator, Gauss-Markov assumptions, explicit
  `(source ASSERTS)` markers in Mathematical Reasoning, four
  notes-anchored regime-boundary bullets in `Escalate to Raw When`,
  full-path body citations.
- **Decomposition / inferential reference**:
  [`qm-anova-table.md`](qm-anova-table.md) — explicit
  `(source DECOMPOSES)` marker on the `SST = SSR + SSE` partition,
  `(source ASSERTS)` marker on the F-statistic distribution claim,
  notes-anchored boundary bullets (with-intercept vs no-intercept;
  classical-error vs robust; linear vs nonlinear; joint F-test vs
  per-coefficient) that route the analyst to sibling cards or to a
  raw econometric reference without attributing beyond-source
  method names to the narrow notes citation.

## Negative Exemplar

(Empty as of Round 0 — populated when Batch-0 / Batch-1 / Batch-2
authoring surfaces fixable failure modes during Codex calibration.
The proven 06 / 07 / 08 / 09 / 05 / 03 exemplar pattern names cards
whose Round-N drafts had overstatements that Codex flagged; the
analogous 01 entries appear here once such drafts exist. Likely
candidates: any Batch-0 card that drifts into worked SS-partition
arithmetic for ANOVA, any Batch-1 card that paraphrases an
OLS-residual proof the OCR'd notes only assert, any Batch-2 card
that derives a bias-variance bound beyond the notes' assertion depth.)
