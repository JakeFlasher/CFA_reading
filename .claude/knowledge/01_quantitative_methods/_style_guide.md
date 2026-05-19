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

## v7+ Extension Rules (v14 plan)

The v14 plan extends the v7-closed 01 vertical with a calibration-gated
bundle of 4 cross-source synthesis cards anchored on 6 newly-fetched
GOOD-rated `01_Quantitative_Methods/` PDFs in service of the documented
CB-FOCUS PIVOT. The rules in this section apply to new cards authored
under the v14 extension only; the existing 13 v7-closed cards are
preserved intact and continue to follow the v7 base rules above.

### v7+ FM006 stance vocabulary (RULE-01-V14-FM006-VOCAB)

Per resolved DEC-2, the per-01 FM006 stance vocabulary is extended to
the full 7-value per-source set:

```
{
  primary-cfa,                # v7 base, CFA L1 combined PDF
  primary-cfa-notes,          # v7 base, notes/CFA_note_2.ocr.pdf
  primary-esl,                # v14 v7+, Hastie ESL 2e 2009
  primary-tsay,               # v14 v7+, Tsay TSA 3e 2010
  primary-wooldridge,         # v14 v7+, Wooldridge Intro 8e
  primary-greene,             # v14 v7+, Greene 8e 2019 Global
  primary-isl                 # v14 v7+, ISLP 2e 2023 Python (DEC-6)
}
```

The per-01 FM006 branch in `scripts/kb/lint_cards.py` and
`scripts/kb/build_manifest.py` admits exactly this set; every other
admissible value (legacy `theoretical / practitioner / mixed`; v3
`primary-cochrane / primary-pedersen / supporting-only`; v4
`primary-damodaran`; v5 `primary-penman`; v10 `primary-mwg /
primary-romer`; v11 `primary-mcneil`; behavioral `primary-shleifer /
primary-gennaioli-shleifer`) is rejected on 01. The reserved
`primary-tsay-multivariate` is NOT admitted (Tsay Multivariate is
supporting-only on 01 cards per the canonical CB-focus stance vocabulary; cards that need its
multivariate-vol depth cite it in `Supporting sources:` while
declaring `Source Stance: primary-tsay`).

Defense-in-depth coupling: each new `primary-X` stance is paired with
a global `X_PDF` path constant in both validators; a card declaring
`Source Stance: primary-X` MUST cite `X_PDF` in its `Primary raw
source:` field (substring containment check). Mismatched stance /
primary-source pairs are rejected with the FM006 diagnostic naming
the expected and actual PDF paths.

Rule ID: RULE-01-V14-FM006-VOCAB

### Per-card source budget (RULE-01-V14-SOURCE-BUDGET)

Every v14 v7+ extension card MUST follow the per-card source budget:

- Exactly 1 lead source declared in `Primary raw source:`, with a
  narrow `pp.<N-M>` page span (topic-label-matched, not a broad page
  band such as `pp.1-200`).
- Up to 3 supporting sources declared in `Supporting sources:`, each
  with a narrow `pp.<N-M>` (or `Vol.<N>/pp.<P-Q>` for the CFA combined
  PDF) page span.
- Total ≤ 4 distinct PDFs cited per card (1 primary + ≤ 3 supporting).

A card whose `Supporting sources:` list exceeds 3 entries or whose
total distinct-PDF citations exceed 4 is rejected at Codex
calibration / `--check-style-guide` review. The budget reflects the
v14 plan AC-2 rule on per-card source budgets and matches the v10 /
v11 multi-anchor precedents (where most cards anchor on 1 primary +
1-2 supporting).

Rule ID: RULE-01-V14-SOURCE-BUDGET

### CB-arb application-language grounding (RULE-01-V14-CB-ARB-GROUNDING)

Per resolved DEC-1, every CB-arb application sentence in a v14 v7+
card MUST be grounded in one of two ways:

1. **Direct source example backing**: the cited source contains an
   explicit example, calculation, or methodology that the card's
   sentence paraphrases AND the source's example is one whose
   text the author has literally inspected on the cited pages. The
   source citation pinpoints the passage by narrow `pp.<N-M>` span.
   Example admissible form: "Tsay 3e Ch.3 §3.4.4 illustrates the
   ARCH model using Deutsche mark / U.S. dollar 10-minute exchange-
   rate returns (Figure 3.2); the same conditional-variance
   machinery is the building block for any equity-vol estimator
   (see `cb-volatility-surface.md` for the CB underlying-equity vol
   input to vega). **Source:** Tsay 3e pp.109-115." The example's
   first sentence is a literal paraphrase of the §3.4.4 worked
   example the author verified by inspecting the Tsay 3e Ch.3 TOC
   (Ch.3 §3.4 The ARCH Model at p.102; §3.4.4 Some Examples at
   p.109; §3.5 GARCH at p.113); the second sentence bridges to the
   CB-arb domain via cross-link.

2. **Named cross-link to an existing 08 card**: the CB-arb claim is
   grounded by an explicit `[link](../08_convertible_bonds/<card>.md)`
   to a named 08 card that anchors the CB-arb fact (typically
   `cb-arbitrage-strategy.md`, `cb-relative-value-screens.md`,
   `cb-volatility-surface.md`, or `cb-greeks-delta-gamma-vega.md`).
   Example admissible form: "Cross-validation discipline is the
   in-sample / out-of-sample firewall for CB-arb backtest realism (see
   `cb-arbitrage-strategy.md` for the delta-hedged-convertible signal
   pipeline). **Source:** ESL 2e Ch.7 pp.219-260."

Generic statistical-learning claims without one of these two
grounding modes are rejected at Codex calibration. Example
INADMISSIBLE form (rejected): "Cross-validation is relevant to
CB-arb because regression is general." This is generic / unsourced
on the CB-arb application; the rule forces the writer to either find
a direct CB / convertible / bond / credit example in the source OR
add the 08 cross-link.

Rule ID: RULE-01-V14-CB-ARB-GROUNDING

### v7+ Prohibited patterns (RULE-01-V14-PROHIBITED-EXT)

In addition to the v7 RULE-01-PROHIBITED-PATTERNS list above, v14 v7+
cards MUST NOT contain:

- **Worked ESL boosting iteration counts.** "After 200 boosting
  rounds the training error is 0.07 and test error is 0.18." Symbolic
  AdaBoost / gradient-boosting framework `F_M(x) = Σ_m α_m h_m(x)`
  yes; specific iteration counts and error numbers no.
- **Worked GARCH parameter fits.** "GARCH(1,1) on data gives α = 0.07,
  β = 0.92, persistence α + β = 0.99." Symbolic GARCH recursion
  `σ_t² = ω + α · ε_{t-1}² + β · σ_{t-1}²` yes; fitted parameters no.
- **Greene Wald-test p-value plug-ins.** "Wald-test statistic = 12.3,
  p-value = 0.002, reject H_0." Symbolic Wald form
  `W = (Rβ̂ − r)' [R · V̂(β̂) · R']⁻¹ (Rβ̂ − r) ~ χ²(q)` yes; specific
  p-value evaluation no.
- **ISL / ISLP Python or R code snippets in cards.** No code blocks
  containing `from sklearn.linear_model import Lasso`, `library(glmnet)`,
  `fit$cv.glmnet(...)`, or any other source-language code. Symbolic
  algorithm descriptions yes; code snippets no.
- **R-edition ISLP citations.** Per resolved DEC-6, the on-disk Python
  edition of ISLP is the sole canonical ISLP source for this repo.
  Card body or frontmatter citations that reference the R edition
  page numbers (e.g., `ISL 1ed (2013) R-edition pp.<N-M>`) are
  rejected. Cite the on-disk Python edition's pp.<N-M> verified
  against the ISLP_website.pdf TOC.
- **SCAN-PDF citations.** Per AC-1 + CITE-003 / CITE-012, no card
  may cite the Wooldridge Cross/Panel 2e SCAN PDF in `Primary raw
  source:` or `Supporting sources:`. The panel-inference card
  (`qm-panel-cb-factor-inference.md`) carries an explicit `Out of
  scope:` note that Wooldridge Cross/Panel 2e is the would-be deepest
  primary pending clean publisher PDF acquisition; until then Greene
  Ch.11 + Wooldridge Intro Ch.13-14 are the substitute anchors per
  resolved DEC-5.

Rule ID: RULE-01-V14-PROHIBITED-EXT

### v7+ BOUNDARY-DISCIPLINE extensions (RULE-01-V14-BOUNDARY-EXT)

The v7 RULE-01-BOUNDARY-DISCIPLINE rule names 5 cross-vertical
boundaries (equity beta → 05, yield-curve regression → 06, portfolio
factor-model → 09, VaR backtesting → 11, AI factor models →
future-12). The v14 v7+ extension adds within-source boundaries that
keep cards inside the CB-arb scope and out of broader L2 ML /
time-series / big-data depth:

- **ESL Ch.12-13 kernel methods / SVM → out of scope.** The v7+
  cards anchor on ESL Ch.3-4 (linear models) + Ch.7 (model
  assessment, used by the sibling signal-validation card) + Ch.10
  (boosting only — NOT random forests; see the Ch.15 boundary
  below). ESL Ch.12 SVMs and Ch.13 prototype-and-NN methods are out
  of scope per the canonical CB-focus pivot. If a card's analysis
  would pull from Ch.12-13, the card stops at the boundary and notes
  in `Out of scope:` that kernel methods / SVM are deferred to a
  future L2-ML extension plan.
- **ESL Ch.11 neural-net depth → out of scope.** Deep neural-network
  depth (Ch.11 backpropagation derivations, deep-learning
  architectures) is out of scope; the in-scope ML machinery is
  Ch.10 boosting only.
- **ESL Ch.15 random forests → out of scope.** Random-forest depth
  is in ESL Ch.15 (NOT Ch.10-11); RF is out of scope for the v7+
  CB-arb extension. The pilot card admits boosting (ESL Ch.10) as
  the in-scope tree-ensemble; cards needing RF or bagging depth must
  defer to a future L2-ML extension plan.
- **ESL Ch.14 unsupervised clustering / SOMs → out of scope.**
  Cluster analysis, self-organizing maps, association rules, and
  market-basket analysis are out of scope; the CB-arb application
  context is supervised factor scoring + signal validation.
- **Tsay state-space / Kalman-filter depth → out of scope.** The
  GARCH card anchors on Tsay TSA Ch.3-4 (ARCH / GARCH univariate)
  with Tsay Multivariate Ch.10 (multivariate-vol covariance
  estimation) as supporting. Advanced state-space models / Kalman
  filter / particle filter depth (Tsay TSA Ch.11 and later) are out
  of scope.
- **Greene panel-data IV / GMM estimation depth → out of scope.**
  The panel-inference card anchors on Greene Ch.11 (panel-data
  fixed/random effects) with Wooldridge Intro Ch.13-14 supporting.
  Instrumental variables / GMM / dynamic panel estimators (Greene
  Ch.13-15 / Wooldridge Intro Ch.15-17) are out of scope.
- **Wooldridge Intro reduced-form structural depth → out of scope.**
  The panel-inference card uses Wooldridge Intro's Ch.13-14 panel-data
  treatment; reduced-form vs structural distinctions in Ch.16 are out
  of scope (deferred to a future econometrics extension plan).
- **Big-data / distributed-computing / Spark / MapReduce → out of
  scope.** ESL Ch.18 high-dimensional regression touches sparse-data
  algorithms; CFA L2 LM7 "Big Data Projects" is broader scope. The
  v14 cards are not big-data-pipeline cards; the boundary is the
  shrinkage / variable-selection statistical machinery (admitted)
  vs. distributed-computing infrastructure (out of scope).

Rule ID: RULE-01-V14-BOUNDARY-EXT
