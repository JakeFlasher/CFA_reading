# ASCII Diagram Primitives — Subcorpus 01

This file holds reusable ASCII diagrams that quantitative-methods cards
instantiate. Each primitive has:

- a unique `<!-- primitive: <name> -->` HTML-comment header
  (machine-readable);
- a fenced code block whose lines are at most **80 columns**;
- a short rationale paragraph describing when to use it.

Cards instantiate a primitive by literal copy with the comment as the
first line inside the fence:

    ```
    <!-- primitive: <name> source: _diagram_primitives.md -->
    <verbatim primitive body>
    ```

The linter checks both the canonical primitive and the card's
instantiation hash (`scripts/kb/lint_cards.py --check-primitives`).
PRIM-001 flags overwide primitives; PRIM-002 flags drift between an
instantiation and the canonical form; PRIM-003 flags overwide diagram
lines anywhere in a card; PRIM-005 flags drift between an instantiation
body and the canonical primitive body; PRIM-006 flags banned fence
languages (mermaid, plantuml, graphviz, dot, d2, kroki, vega, vegalite).

The 10 primitives below cover the canonical 01 set (7 v7 + 3 v7+ extension):

1. `regression-scatter-and-fit` — `(x, y)` scatter cloud with the
   fitted line `ŷ = b̂_0 + b̂_1 · x` overlaid. The OLS-foundations
   visual anchor.
2. `residual-vs-fitted-plot` — residuals on the vertical axis vs
   fitted values on the horizontal axis; the diagnostic visual for
   assumption-violation cards (homoskedastic band vs heteroskedastic
   fan).
3. `anova-decomposition-box` — `SST = SSR + SSE` partition diagram
   with symbolic component labels.
4. `hypothesis-test-tail-regions` — two-tailed critical-region
   diagram with `−t_crit` / `0` / `+t_crit` axis markers and shaded
   rejection regions.
5. `influence-leverage-plot` — leverage-vs-studentized-residual plane
   with the threshold band `3(k+1)/n` symbolic.
6. `autocorrelation-decay` — geometric `ρ_k = b_1^k`
   decay envelope under a stable AR(1) contrasted with the persistent
   unit-root case where autocorrelation does not decay.
7. `model-selection-penalty-curve` — AIC vs BIC penalty growth as a
   function of model complexity `k`; the linear `2(k+1)` slope and the
   logarithmic `ln(n)·(k+1)` slope rendered side by side.
8. `cv-fold-rotation` — K-fold cross-validation rotation
   schematic. Shows the fold-`k` partition rotating through the
   validation role across `K` rounds; the canonical anchor for the
   v7+ `qm-signal-validation-oos-discipline.md` card per AC-7.
9. `garch-volatility-clustering` — conditional-variance clustering
   schematic. Shows `ε_t²` autocorrelation under stable ARCH(1) /
   GARCH(1,1) where large shocks cluster temporally; the canonical
   anchor for the v7+ `qm-volatility-model-garch-multivariate.md` card.
10. `panel-fixed-effects-decomp` — `y_{it} = α_i +
    β x_{it} + ε_{it}` decomposition diagram showing the unit-fixed-
    effect `α_i` factored out of the residual variance; the canonical
    anchor for the v7+ `qm-panel-cb-factor-inference.md` card per AC-7.

Authoring requirement (forward): every primitive in this registry
MUST be instantiated by at least one card authored across the 01
batches. In particular, the `model-selection-penalty-curve` primitive
MUST be instantiated by `qm-aic-bic-model-selection.md` per AC-3's
mandatory-instantiation rule; the Batch-0 authoring of that card
satisfies the requirement. The remaining six v7 primitives are claimed
by specific cards in Batches 0/1/2 per `_style_guide.md`'s
RULE-01-DIAGRAM-INTERPRETATION mapping. The 3 v7+ extension primitives
(8 / 9 / 10 above) are claimed by the v14-plan v7+ cards:
`cv-fold-rotation` by `qm-signal-validation-oos-
discipline.md`, `garch-volatility-clustering` by
`qm-volatility-model-garch-multivariate.md`, and
`panel-fixed-effects-decomp` by
`qm-panel-cb-factor-inference.md`. The requirement is satisfied
incrementally as cards land; at vertical-closure time every primitive
has at least one instantiated card.

---

## Primitive: regression-scatter-and-fit

Use this primitive when a card needs to show the OLS scatter-and-fit
visual: a point cloud `(x_i, y_i)` with the fitted line
`ŷ = b̂_0 + b̂_1 · x` overlaid. The canonical anchor diagram for
regression-foundations and goodness-of-fit cards.

<!-- primitive: regression-scatter-and-fit -->
```
   y
    ^                                       .
    |                                   .  ŷ = b̂_0 + b̂_1·x
    |                              .   /
    |                         .       /  .
    |                    .           / .
    |               .       .       /
    |          .                .  /
    |     .            .          /  .
    |          .          .      /
    |  .             .          /     .
    |       .                  /  .
    | b̂_0  ___________________/
    |                        /
    +-----------------------+----------------------> x
```

## Primitive: residual-vs-fitted-plot

Use this primitive when a card needs to show the residual-vs-fitted
diagnostic plot. The homoskedastic case (band of constant width)
contrasts with the heteroskedastic case (fan-shape) and is the visual
anchor for assumption-violation diagnostics.

<!-- primitive: residual-vs-fitted-plot -->
```
    residual e_i
       ^
       |        homoskedastic band            heteroskedastic fan
       |       . .  .   .   . .   .              .       .
       |     .   . .  . .  .   . .              .    .   .
   0  -+----+-+-+-+-+-+-+-+-+-+-+-+----    -+--+-+-+-+-+--+-+--
       |    .  .  .   . . . .  . . .         .    .   . .
       |       .  .  .   .   . .              .       .
       |        (constant variance)              (fan widens)
       +--------------------------------> fitted ŷ_i
```

## Primitive: anova-decomposition-box

Use this primitive when a card needs to show the ANOVA SS-partition
identity `SST = SSR + SSE` with the F-ratio component labels. The
canonical anchor for ANOVA-table and goodness-of-fit cards.

<!-- primitive: anova-decomposition-box -->
```
   Total variation of Y                Σ (Y_i − Ȳ)²
   ┌─────────────────────────────────────────────────┐
   │                       SST                       │
   └─────────────────────────────────────────────────┘
                          ║
              ┌───────────╨───────────┐
              ▼                       ▼
       ┌─────────────┐         ┌─────────────┐
       │     SSR     │    +    │     SSE     │
       │ Σ(Ŷ_i − Ȳ)² │         │ Σ(Y_i − Ŷ_i)²│
       │  (explained)│         │ (residual)  │
       └─────────────┘         └─────────────┘
        MSR = SSR / k          MSE = SSE / (n − k − 1)

           F = MSR / MSE  ~  F(k, n − k − 1) under H_0
```

## Primitive: hypothesis-test-tail-regions

Use this primitive when a card needs to show the two-tailed
critical-region layout with `±t_crit` and the rejection-region shading.
The canonical anchor for hypothesis-testing and assumption-violation
diagnostic cards.

<!-- primitive: hypothesis-test-tail-regions -->
```
   density f(t)
       ^
       |             ___
       |           /     \
       |          /       \
       |         /         \
       |        /           \
       |  *****/             \*****            two-tailed
       |  ****/   accept H_0  \****            rejection at
       |  ***/                 \***            ± t_crit
       |  **/  (1 − α area)     \**
       |  *|                     |*
       +--+----+--------+--------+----+-----------> t
         -∞  −t_crit    0    +t_crit   +∞
         (reject)                       (reject)
```

## Primitive: influence-leverage-plot

Use this primitive when a card needs to show the leverage-vs-residual
diagnostic plane with the threshold `3(k+1)/n` and the Cook's-distance
combined-influence overlay. The canonical anchor for influence-analysis
cards.

<!-- primitive: influence-leverage-plot -->
```
   studentized residual e*_i
       ^
   +2  + ----- studentized-outlier threshold ------
       |       .          .                  .
       |  .         .            .   .
    0  +-----.-----+------+-------+-------------+--
       |        .              .       .
       |   .         .   .        .
   -2  + ----- studentized-outlier threshold ------
       |                                   .  <-- influential
       |                                       (high lev × |e*|)
       +------------|-------------+------+--------> leverage h_ii
                3(k+1)/n
              (leverage threshold)
```

## Primitive: autocorrelation-decay

Use this primitive when a card needs to show the geometric
autocorrelation decay under a stable AR(1) `(|b_1| < 1)` contrasted
with the persistent unit-root case where autocorrelation does not
decay. The canonical anchor for time-series-foundations and ARCH cards.

<!-- primitive: autocorrelation-decay -->
```
   ρ_k (autocorrelation at lag k)
       ^
   1.0 +■
       |■
       | ■                      stable AR(1):  ρ_k = b_1^k,
       |  ■                                    |b_1| < 1
       |   ■
       |    ■                   unit root:     ρ_k ≈ 1 for all k
       |  ●  ■                  (no decay)
   0.5 +  ●   ■■■
       |   ●     ■■■■
       |    ●        ■■■■■■
       |  ●  ●           ■■■■■■■■■■■■■  ←  AR(1) decay envelope
       |  ●  ●  ●  ●  ●  ●  ●  ●  ●  ●  ←  unit-root persistence
   0.0 +-------------------------------------> lag k
       0   1   2   3   4   5   6   7   8
```

## Primitive: model-selection-penalty-curve

Use this primitive when a card needs to show the AIC vs BIC penalty
growth as a function of model complexity `k`. The AIC linear slope
`2(k+1)` contrasts with the BIC logarithmic slope `ln(n)·(k+1)`; the
diagram shows the relative steepness and the BIC's tendency to favor
parsimony for large `n`. The canonical anchor for the
`qm-aic-bic-model-selection.md` card (mandatory instantiation).

<!-- primitive: model-selection-penalty-curve -->
```
   penalty term
       ^
       |                                   BIC: ln(n)·(k+1)
       |                                  /  (steeper for large n)
       |                                 /
       |                                /
       |                               /     AIC: 2(k+1)
       |                              /     /
       |                             /     /
       |                            /     /
       |                           /     /
       |                          /     /
       |                         /     /
       |                        /     /
       |                       /     /
       |                      /     /
       |                     /     /
       +--------------------+-----+----------> complexity k
       0                   k*_BIC  k*_AIC
                          (BIC prefers fewer regressors than AIC)
```

## Primitive: cv-fold-rotation

Use this primitive when a card needs to show the K-fold cross-
validation discipline: the data set is partitioned into `K` disjoint
folds, and across `K` rounds each fold rotates through the validation
role exactly once while the other `K − 1` folds form the training
set. The canonical anchor for the v7+
`qm-signal-validation-oos-discipline.md` card; the diagram makes the
out-of-sample evaluation rotation explicit and contrasts it with a
single train/validation/test holdout split.

<!-- primitive: cv-fold-rotation -->
```
   K-fold rotation (K = 5 illustrated)
   ──────────────────────────────────────────────────────
   Round   Fold 1   Fold 2   Fold 3   Fold 4   Fold 5
   ─────   ──────   ──────   ──────   ──────   ──────
     1      VAL      TRN      TRN      TRN      TRN
     2      TRN      VAL      TRN      TRN      TRN
     3      TRN      TRN      VAL      TRN      TRN
     4      TRN      TRN      TRN      VAL      TRN
     5      TRN      TRN      TRN      TRN      VAL
   ──────────────────────────────────────────────────────
   CV error = (1/K) · Σ_k Err(model trained on TRN_k,
                              evaluated on VAL_k)

   Each observation appears in VAL exactly once and in
   TRN exactly K − 1 times; the rotation eliminates the
   single-split variance of a one-shot holdout.
```

## Primitive: garch-volatility-clustering

Use this primitive when a card needs to show conditional-variance
clustering — the empirical hallmark of ARCH / GARCH effects. Large
absolute residuals tend to be followed by large absolute residuals
(volatility clustering), and small by small (calm regimes). The
diagram shows two contrasting residual-magnitude time-series traces:
a quiet IID regime with constant variance, and a clustered regime
where bursts of high `|ε_t|` cluster temporally. The canonical anchor
for the v7+ `qm-volatility-model-garch-multivariate.md` card.

<!-- primitive: garch-volatility-clustering -->
```
   |ε_t|  (absolute residual magnitude)
       ^
       |         IID / constant variance (no clustering)
       |    . . . . . . . . . . . . . . . . . . . . . .
       |    . . . . . . . . . . . . . . . . . . . . . .
       +────────────────────────────────────────────────> t
       |
       |   ARCH/GARCH conditional-variance clustering
       |
       |              ■■■                ■■■■
       |              ■■■■              ■■■■■
       |   .  .  .   ■■■■■   .  .  .   ■■■■■■   .  .
       |   . .  . .  ■■■■■■   . . .   ■■■■■■■  . . .
       +────────────────────────────────────────────────> t
                    └─cluster─┘        └──cluster──┘

   E[ε_t² | F_{t−1}] = a_0 + a_1·ε_{t−1}² + ...  (ARCH/GARCH)
   Large shock at t−1 inflates conditional variance at t.
```

## Primitive: panel-fixed-effects-decomp

Use this primitive when a card needs to show the panel-data fixed-
effects decomposition: each observation `y_{it}` decomposes into a
unit-specific intercept `α_i` (the fixed effect), a common slope
`β · x_{it}`, and an idiosyncratic residual `ε_{it}`. The within
transformation `y_{it} − ȳ_i` sweeps the fixed effect out, leaving
slope identification driven by within-unit variation only. The
canonical anchor for the v7+ `qm-panel-cb-factor-inference.md` card.

<!-- primitive: panel-fixed-effects-decomp -->
```
   y_{it} = α_i + β · x_{it} + ε_{it}
   ───────────────────────────────────────────────────────
                       ▲          ▲           ▲
                       │          │           │
        unit-fixed-effect      common      idiosyncratic
        (issuer / firm /       slope       within-unit
         person α_i)           β            shock ε_{it}

   Within transformation (sweeps α_i out):
   (y_{it} − ȳ_i) = β · (x_{it} − x̄_i) + (ε_{it} − ε̄_i)

   ───────────────────────────────────────────────────────
        Unit i = 1    │    Unit i = 2    │    Unit i = 3
                      │                  │
        ●     ●       │      ●           │           ●
          ●           │   ●     ●        │     ●  ●
                      │                  │
        ─── α_1 ───   │   ─── α_2 ───   │   ─── α_3 ───
                      │                  │
        within-i β identified after subtracting α_i
```
