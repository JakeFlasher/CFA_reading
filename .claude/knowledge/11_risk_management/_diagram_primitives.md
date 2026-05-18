# ASCII Diagram Primitives — Subcorpus 11

This file holds reusable ASCII diagrams that risk-management cards instantiate. Each primitive has:

- a unique `<!-- primitive: <name> -->` HTML-comment header (machine-readable);
- a fenced code block whose lines are at most **80 columns**;
- a short rationale paragraph describing when to use it.

Cards instantiate a primitive by literal copy with the comment as the first line inside the fence:

    ```
    <!-- primitive: <name> source: _diagram_primitives.md -->
    <verbatim primitive body>
    ```

The linter checks both the canonical primitive and the card's instantiation hash (`scripts/kb/lint_cards.py --check-primitives`). PRIM-001 flags overwide primitives; PRIM-002 flags drift between an instantiation and the canonical form; PRIM-003 flags overwide diagram lines anywhere in a card; PRIM-005 flags duplicate primitive names within a file or across cross-vertical registries; PRIM-006 flags external rendering languages (mermaid / plantuml / graphviz / dot / d2 / kroki / vega / vegalite).

The 5 primitives below are required by the per-11 plan's primitive registry (4-5 ASCII primitives, ≤80 columns, no naming collision). All names are verified collision-free against the 52 existing primitives across subcorpora 01/02/03/05/06/07/08/09/17:

1. `var-tail-and-es` (loss-distribution tail with VaR quantile and ES tail-conditional-expectation overlay)
2. `pl-distribution-decomposition` (P&L distribution split into delta / gamma / vega contributions)
3. `scenario-pyramid` (stress / scenario layering from base case to tail / reverse-stress)
4. `risk-aggregation-tree` (firm-wide risk aggregation across market / credit / operational silos)
5. `backtest-failure-cones` (out-of-sample VaR exceedance bands across confidence levels)

DIAGRAM-INTERPRETATION rule (per `_style_guide.md`): every primitive communicates **structural relationships** (distribution shape, tail location, aggregation topology, sensitivity direction), not **specific numerical values** (no concrete VaR magnitudes, no concrete correlation matrices). Axes are labeled with symbolic variable names (`L`, `α`, `q_α`, `Δ`, `Γ`, etc.), not numerical plug-ins. Cards that instantiate these primitives MUST NOT add numerical example overlays.

---

## Primitive: var-tail-and-es

Use this primitive when a card needs to show the canonical loss-distribution tail with the VaR quantile separating the body from the tail and the ES (expected shortfall) labeled as the conditional expectation over the tail region. The diagram supports cards on VaR vs ES taxonomy, expected-shortfall mechanics, coherent risk measures, and the subadditivity contrast.

<!-- primitive: var-tail-and-es -->
```
   density f_L(l)
   ^
   |   * * *
   |  *       *
   | *          *
   |*             *
   |*               *
   |*                 *
   |*                   *
   |*                      *           VaR_α = q_α(L)
   |*                          *       (α-quantile of loss L)
   |*                              *
   |*                                  ES_α = E[L | L >= q_α]
   |*                                     *
   |*           body of f_L                * tail (mass = 1 − α)
   |*                                          *
   |*                                                 *  *
   +*------------------------------------*------------------> L
                                       q_α (VaR)
       <-------- α probability mass -------->
       <------- 1 − α tail mass: ES averages L here ------>
```

## Primitive: pl-distribution-decomposition

Use this primitive when a card needs to show how a portfolio's P&L distribution decomposes into Greek-based contributions (delta, gamma, vega) plus a residual. The diagram supports cards on delta-gamma-vega P&L decomposition, sensitivity-based risk measurement, and the bridge to portfolio-level Monte Carlo VaR.

<!-- primitive: pl-distribution-decomposition -->
```
   density f_ΔV(v)
   ^
   |            * *  total P&L = ΔV
   |          *      *
   |        *           *
   |      *                *
   |    *                    *
   |  *                        *
   |*                            *
   +------------------------------------> ΔV

   ΔV   ≈   Δ · ΔS    +    1/2 · Γ · (ΔS)^2    +    ν · Δσ    +    ε
          (delta)         (gamma curvature)       (vega)        (residual)

   * delta contribution: linear in underlying move ΔS
   * gamma contribution: convexity term (non-negative for long-option books)
   * vega contribution:  sensitivity to volatility shift Δσ
   * residual ε:         theta, rho, higher-order cross-Greeks
```

## Primitive: scenario-pyramid

Use this primitive when a card needs to show the layering of risk scenarios from a base case at the apex down through deterministic stress scenarios to tail / reverse-stress at the base. The diagram supports cards on scenario analysis, stress testing, reverse stress, and the relationship between scenario severity and frequency.

<!-- primitive: scenario-pyramid -->
```
              ___________________
             /                   \
            /     central case    \           expected outcomes
           /_______________________\
          /                         \
         /     moderate stress       \        plausible adverse
        /_____________________________\
       /                               \
      /      historical extreme         \     prior crisis replay
     /___________________________________\
    /                                     \
   /       hypothetical extreme            \  beyond historical
  /_________________________________________\
 /                                           \
/    reverse stress (loss → solvency limit)   \  find the scenario
\_____________________________________________/  explaining the loss

   severity ↑ as you descend; frequency ↓ as you descend
   reverse stress inverts the question: given a target loss, what scenario?
```

## Primitive: risk-aggregation-tree

Use this primitive when a card needs to show firm-wide risk aggregation across market / credit / operational silos with the modular-vs-fully-integrated trade-off implicit in the tree topology. The diagram supports cards on integrated firm-wide risk aggregation, coherent aggregation, capital allocation via the Euler principle, and the boundary against silo-level metrics.

<!-- primitive: risk-aggregation-tree -->
```
                           +-----------------------+
                           |   Firm-wide risk      |
                           |   ρ(L_total)          |
                           +-----+-----------+-----+
                                 |           |
                  modular        |           |    fully-integrated
                  aggregation    |           |    aggregation
                  (sum or        |           |    (joint loss dist
                  copula-link)   |           |    via copula)
                                 |           |
              +------------------+           +-------------------+
              |                                                  |
       +------+-------+                                  +-------+------+
       | Market risk  |                                  | Credit risk  |
       | ρ(L_market)  |                                  | ρ(L_credit)  |
       +------+-------+                                  +-------+------+
              |                                                  |
              |                +---------------------+           |
              +--------------> |  Operational risk   | <---------+
                               |  ρ(L_op)            |
                               +---------------------+

   modular sum:   ρ(L_total) = ρ(L_market) + ρ(L_credit) + ρ(L_op)
   integrated:    ρ(L_total) <= sum of silos     (sub-additive bound)
   Euler allocation distributes ρ(L_total) back to silos
```

## Primitive: backtest-failure-cones

Use this primitive when a card needs to show how observed VaR exceedance counts compare against expected confidence bands across multiple confidence levels (α). The diagram supports cards on backtesting investment strategies, violation-based VaR tests, and the elicitability framework for comparing risk-measure estimates.

<!-- primitive: backtest-failure-cones -->
```
   cumulative exceedances over T periods
   ^
   |                                                 .
   |                                               .   <- upper band (reject)
   |                                          . .
   |                                       . .
   |                                    . .
   |                                 . .
   |                              . . __________
   |                           . .   /            \
   |                        . .     / observed     \   <- pass corridor
   |                     . .       (cumulative)     \
   |                  . . ___________________________\
   |               . .
   |            . .                          <- lower band (anti-conservative)
   |         . .
   |       .
   +----------------------------------------------------> period t (1..T)

   expected exceedance count: E[N] = (1 − α) · T
   alpha-band corridor: Bernoulli (1 − α) confidence interval around E[N]
   pass corridor: observed N stays inside bands across T periods
   above upper band: VaR underestimates tail (too few exceedances expected)
   below lower band: VaR overestimates tail (too many exceedances allowed)
```
