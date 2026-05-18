# ASCII Diagram Primitives — Subcorpus 02

This file holds reusable ASCII diagrams that economics cards instantiate. Each primitive has:

- a unique `<!-- primitive: <name> -->` HTML-comment header (machine-readable);
- a fenced code block whose lines are at most **80 columns**;
- a short rationale paragraph describing when to use it.

Cards instantiate a primitive by literal copy with the comment as the first line inside the fence:

    ```
    <!-- primitive: <name> source: _diagram_primitives.md -->
    <verbatim primitive body>
    ```

The linter checks both the canonical primitive and the card's instantiation hash (`scripts/kb/lint_cards.py --check-primitives`). PRIM-001 flags overwide primitives; PRIM-002 flags drift between an instantiation and the canonical form; PRIM-003 flags overwide diagram lines anywhere in a card; PRIM-005 flags duplicate primitive names within a file or across cross-vertical registries; PRIM-006 flags external rendering languages (mermaid / plantuml / graphviz / dot / d2 / kroki / vega / vegalite).

The 6 primitives below are required by AC-5 (5-7 ASCII primitives, ≤80 columns, no naming collision). All names are verified collision-free against the 46 existing primitives across subcorpora 01/03/05/06/07/08/09/17 (see Round 0 deep-research):

1. `supply-demand-equilibrium` (price-quantity crossing of supply and demand curves)
2. `indifference-and-budget` (consumer choice tangency at optimal bundle)
3. `solow-accumulation-steady-state` (capital-per-worker convergence to k*)
4. `phillips-curve-inflation-unemployment` (short-run vs long-run vertical Phillips)
5. `aggregate-supply-aggregate-demand` (AS-AD with SR / LR distinction)
6. `exchange-rate-parity-framework` (CIRP / UIRP / PPP overlay)

DIAGRAM-INTERPRETATION rule (per `_style_guide.md`): every primitive must communicate **structural relationships** (curve shape, equilibrium location, direction of shift), not **specific equilibrium values**. Axes are labeled with symbolic variable names (`P`, `Q`, `k`, `π`, `u`, etc.), not numerical plug-ins. Cards that instantiate these primitives MUST NOT add numerical example overlays.

---

## Primitive: supply-demand-equilibrium

Use this primitive when a card needs to show the canonical microeconomic equilibrium where supply (upward-sloping) and demand (downward-sloping) curves cross at the market-clearing price-quantity pair. The crossing locates `(P*, Q*)`; shifts in either curve trace out new equilibria. The diagram supports cards on price discovery, comparative statics, and welfare-loss / surplus areas.

<!-- primitive: supply-demand-equilibrium -->
```
   P
   ^                          S
   |                         /
   |                        /
   |                       /
   |                      *  <- (P*, Q*) equilibrium
   |                     / \
   |                    /   \
   |                   /     \
   |                  /       \
   |                 /         D
   |                /           \
   |               /             \
   |              /               \
   +-------------+-----------------+--------> Q
                Q*

   S: supply curve (upward slope)
   D: demand curve (downward slope)
   *: market-clearing equilibrium (P*, Q*)
```

## Primitive: indifference-and-budget

Use this primitive when a card needs to show consumer choice as the tangency of an indifference curve (convex toward origin) and a budget line (downward-sloping straight line). The tangency point is the utility-maximizing consumption bundle; the slope at tangency equals the price ratio. The diagram supports cards on consumer demand, marginal rate of substitution, and comparative statics under income / price changes.

<!-- primitive: indifference-and-budget -->
```
   y
   ^
   |  \
   |   \
   |    \                         budget line: p_x x + p_y y = m
   |     \                        slope = -p_x / p_y
   |      \  IC_2
   |       \  .
   |        \  *  <- (x*, y*) optimal bundle
   |         \. (tangency: MRS = p_x / p_y)
   |          \ IC_1
   |           \.
   |            \  .
   |             \   .
   |              \    . IC_0
   +---------------\---------*--------------> x
                                m / p_x

   IC_0 < IC_1 < IC_2: indifference curves (higher = more utility)
   *: tangency between budget line and IC_1 (highest reachable)
```

## Primitive: solow-accumulation-steady-state

Use this primitive when a card needs to show the Solow growth model's capital-per-worker dynamics: the saving curve `s·f(k)` and the break-even investment line `(n+δ)·k` cross at the steady state `k*`, where net capital accumulation is zero. Above `k*` capital depreciates net (`k` falls toward `k*`); below `k*` capital accumulates net (`k` rises toward `k*`). The diagram supports cards on convergence, balanced growth, and the impact of savings-rate changes.

<!-- primitive: solow-accumulation-steady-state -->
```
   investment
   per worker
   ^
   |                                 (n+delta) k    <- break-even line
   |                                /
   |                               /
   |                              /
   |                             /     ___________  <- s * f(k)
   |                            /  ___/
   |                           / _/   (concave)
   |                          *_/
   |                          *   <- (k*, s f(k*))
   |                         /steady state where
   |                        / s f(k*) = (n+delta) k*
   |                       /
   |                      /
   +----------------------+--------------------------> k
                          k*

   below k*: s f(k) > (n+delta) k --> k accumulates --> moves right
   above k*: s f(k) < (n+delta) k --> k depletes    --> moves left
   k*: balanced-growth-path capital per worker
```

## Primitive: phillips-curve-inflation-unemployment

Use this primitive when a card needs to show the short-run inflation-unemployment tradeoff (downward-sloping SRPC) versus the long-run vertical Phillips curve at the natural rate `u_n`. Expectations-augmented Phillips shifts the SRPC up when inflation expectations rise; in the long run output returns to `u_n` and only inflation changes. The diagram supports cards on monetary policy, expectations, and the natural rate of unemployment.

<!-- primitive: phillips-curve-inflation-unemployment -->
```
   pi
   ^
   |                LRPC (vertical at u_n)
   |                |
   |     .          |
   |       .        |
   |         .      |       SRPC2 (shifted up: higher expected pi)
   |           .    |      .
   |             .  |    .
   |               .|  .
   |                * SRPC1 (baseline: low expected pi)
   |                |\
   |                | \
   |                |  \
   |                |   \
   +----------------+----+------------> u (unemployment)
                    u_n

   SRPC: short-run Phillips curve (downward slope)
   LRPC: long-run Phillips curve (vertical at natural rate u_n)
   *: short-run equilibrium on SRPC1
   higher expected inflation -> SRPC shifts to SRPC2
```

## Primitive: aggregate-supply-aggregate-demand

Use this primitive when a card needs to show the macroeconomic equilibrium of aggregate demand (downward-sloping in P-Y space) crossing short-run aggregate supply (upward-sloping SRAS) at the current price level, while long-run aggregate supply (vertical LRAS at potential output Y*) anchors the long-run equilibrium. Shifts in AD or SRAS trace out new short-run equilibria; long-run equilibrium always returns to Y*. The diagram supports cards on demand-pull vs cost-push inflation, monetary / fiscal policy effects, and the output gap.

<!-- primitive: aggregate-supply-aggregate-demand -->
```
   P
   ^
   |     LRAS (vertical at Y*)
   |     |                                SRAS
   |     |                              /
   |     |                            /
   |     |                          /
   |     |                        *   <- SR equilibrium (P_SR, Y_SR)
   |     |                       /\
   |     |                      /  \
   |     |              [E_LR] /    \   AD
   |     |                    o      \
   |     |                   / \      \
   |     |                  /   \      \
   +-----+-----------------+-----+------*---------> Y
                          Y*

   AD: aggregate demand (downward slope)
   SRAS: short-run aggregate supply (upward slope)
   LRAS: long-run aggregate supply (vertical at potential Y*)
   *: short-run equilibrium where AD x SRAS
   o (E_LR): long-run equilibrium where AD x LRAS at Y*
```

## Primitive: exchange-rate-parity-framework

Use this primitive when a card needs to overlay the three parity conditions (covered interest-rate parity CIRP, uncovered interest-rate parity UIRP, purchasing-power parity PPP) on a single horizon-axis diagram so that the no-arbitrage forward rate, the expected spot rate, and the price-level-ratio prediction all locate on the same time line. CIRP is the strongest (algebraic identity given quoted forward); UIRP and PPP are conditional / long-run. The diagram supports cards on currency mechanics, FX policy, and international Fisher.

<!-- primitive: exchange-rate-parity-framework -->
```
   exchange rate
   (FC / DC)
   ^
   |
   |   spot S_0  *
   |             \
   |              \
   |               *   <- F_T = S_0 * (1 + i_FC)/(1 + i_DC)  [CIRP]
   |              /         (covered: no arbitrage given forward)
   |             /
   |    E[S_T]  *  <- UIRP prediction: E[S_T] = F_T
   |           /     (uncovered: holds only in expectation)
   |          /
   |   PPP   *  <- S_T(PPP) = S_0 * (1 + pi_FC)/(1 + pi_DC)
   |        /      (long-run; from inflation differential)
   |       /
   +------+--------+--------+----------> T (horizon)
          0        T_1      T_2

   S_0: current spot rate (foreign currency per domestic)
   F_T: forward rate quoted at t=0 for delivery at T (CIRP-locked)
   E[S_T]: expected spot at T (UIRP: E[S_T] = F_T in expectation)
   S_T(PPP): PPP-implied spot at T (long-run inflation-differential)
```

## Naming Collision Check

The 6 primitive names above (`supply-demand-equilibrium`, `indifference-and-budget`, `solow-accumulation-steady-state`, `phillips-curve-inflation-unemployment`, `aggregate-supply-aggregate-demand`, `exchange-rate-parity-framework`) are verified collision-free against the registered primitives in:

- 01 QM (7): regression-scatter-and-fit, residual-vs-fitted-plot, anova-decomposition-box, hypothesis-test-tail-regions, influence-leverage-plot, autocorrelation-decay, model-selection-penalty-curve
- 03 FRA (6): t-account, accrual-to-cash-bridge, statement-articulation-map, ratio-decomposition-tree, reporting-quality-ladder, inventory-cost-flow
- 05 Equity (5): valuation-waterfall, dcf-bridge, multiples-map, factor-score-grid, implied-cost-of-capital-loop
- 06 FI (5): yield-curve, bond-cashflow-ladder, duration-convexity-tangent, credit-spread-decomposition, default-recovery-decision-tree
- 07 Deriv (5): option-payoff-diagram, forward-futures-payoff, swap-cashflow-ladder, vol-surface-heatmap, greek-decomposition-tree
- 08 CB (6): call-payoff, put-payoff, parity-and-floor, conversion-decision, cb-cashflow-ladder, cb-t-account
- 09 PM (6): efficient-frontier, capital-market-line, security-market-line, factor-exposure-ladder, allocation-waterfall, active-passive-decision-tree
- 17 Ethics (6): ethics-standards-hierarchy, ethics-applicability-gate, ethics-conflict-flow, ethics-material-info-gate, ethics-gips-compliance-flow, ethics-action-response-tree

**Zero collisions.** All 02 primitives use names not registered elsewhere.

Topic-specific subsequent primitives (e.g. game-payoff-matrix if the Batch 3 game-theory card needs a 2x2 payoff visualization beyond pipe-markdown tables, or production-isoquant-and-isocost for the Batch 0 firm-profit-maximization card) may be added in subsequent rounds as 02 cards land. Names will remain unique across all subcorpora's primitive registries.
