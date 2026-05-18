# ASCII Diagram Primitives — Subcorpus 07

This file holds reusable ASCII diagrams that derivatives /
volatility cards instantiate. Each primitive has:

- a unique `<!-- primitive: <name> -->` HTML-comment header
  (machine-readable);
- a fenced code block whose lines are at most **80 columns**;
- a short rationale paragraph describing when to use it.

Cards instantiate a primitive by literal copy with the comment as
the first line inside the fence:

    ```
    <!-- primitive: <name> source: _diagram_primitives.md -->
    <verbatim primitive body>
    ```

The linter checks both the canonical primitive and the card's
instantiation hash (`scripts/kb/lint_cards.py --check-primitives`).
PRIM-001 flags overwide primitives; PRIM-002 flags drift between
an instantiation and the canonical form; PRIM-003 flags overwide
diagram lines anywhere in a card; PRIM-006 (Round 22) bans
external rendering languages (mermaid, plantuml, graphviz, dot,
d2, kroki, vega, vegalite) inside fenced blocks.

The 5 primitives below are required by AC-29:

1. `option-payoff-diagram` (long-call AND long-put hockey-stick
   payoffs side-by-side at expiry)
2. `forward-futures-payoff` (linear long-forward / short-forward
   payoff diagram)
3. `swap-cashflow-ladder` (fixed-vs-floating leg cashflow stream)
4. `vol-surface-heatmap` (implied-volatility surface across
   strike × tenor)
5. `greek-decomposition-tree` (option-price → first-order Greeks
   → second-order Greeks tree)

Names are unique across the 06 / 08 primitive registries (no
collision with `call-payoff`, `put-payoff`,
`bond-cashflow-ladder`, `cb-cashflow-ladder`, `yield-curve`,
etc.). Topic-specific subsequent primitives may be added in
later batches as 07 cards land.

---

## Primitive: option-payoff-diagram

Use this primitive when a card needs to show both long-call and
long-put hockey-stick payoffs at expiry on a single diagram, so
the reader sees the put-call symmetry around the strike. The
diagram is the canonical entry-point for option-anatomy cards
(call / put / put-call parity / option-bound).

<!-- primitive: option-payoff-diagram -->
```
payoff                                payoff
   ^   long call                         ^   long put
   |             /                       | \
   |            /                        |  \
   |           /                         |   \
   |          /                          |    \
   |---------+----------> S              |-----+--------> S
             K                                 K
   max(S - K, 0)                         max(K - S, 0)
```

## Primitive: forward-futures-payoff

Use this primitive when a card needs to show the linear payoff
of a long forward (or future) position at maturity, alongside
the symmetric short payoff. The diagram is the canonical entry-
point for forward / futures cards and pairs with the option
payoff diagram to contrast linear vs convex payoffs.

<!-- primitive: forward-futures-payoff -->
```
payoff
   ^   long forward                short forward
   |       /                              \
   |      /                                \
   |     /                                  \
   |----+------------> S      ---------------\---> S
        K                                     K
   |   /                                      \
   |  /                                        \
   | /                                          \
   payoff = (S_T - K)             payoff = (K - S_T)
   per long contract              per short contract
```

## Primitive: swap-cashflow-ladder

Use this primitive when a card needs to show the fixed-vs-
floating leg cashflow stream of a vanilla interest-rate swap
from inception through maturity. Fixed-leg payments are equal
along the way; floating-leg payments reset each period to the
prevailing reference rate. The party paying fixed receives
floating and vice versa.

<!-- primitive: swap-cashflow-ladder -->
```
inception                                            maturity
   |                                                     |
   |   F       F       F       F       F       F        |
   v   v       v       v       v       v       v        v
A--*---|---|---|---|---|---|---|---|---|---|---|---|----*    fixed leg
   t=0 t1  t2  t3  t4  t5  t6  t7  t8  t9 t10 t11 t12  T
                       |
                       |    L1      L2      L3      LN
                       v    v       v       v       v
B--*---|---|---|---|---|---|---|---|---|---|---|---|----*    float leg
       net = (F - Li) per period; A pays fixed, B pays float
```

## Primitive: vol-surface-heatmap

Use this primitive when a card needs to show the implied-
volatility surface as a strike-by-tenor grid. Cells encode
implied volatility (% ATM-vol equivalent) using `.` (low),
`+` (mid), `*` (high). The diagram makes smile / skew / term-
structure features visible without numerical examples.

<!-- primitive: vol-surface-heatmap -->
```
implied vol      tenor (months) ->
strike            1m    3m    6m   12m   24m   36m
   |
   |  90% K       *     +     +     .     .     .
   |
   |  95% K       +     +     .     .     .     .
   |
   | 100% K       .     .     .     .     .     .
   |
   | 105% K       +     +     .     .     .     .
   |
   | 110% K       *     +     +     .     .     .
   v
                  legend: . low  + mid  * high
                  smile rises in K-wings; term flattens with t
```

## Primitive: greek-decomposition-tree

Use this primitive when a card needs to show how an option's
price decomposes into first-order Greeks (delta, vega, theta,
rho) and second-order Greeks (gamma, vanna, volga). The tree
makes the BSM partial-derivative structure visible at a glance.

<!-- primitive: greek-decomposition-tree -->
```
                  option price V
                         |
        +----------+-----+-----+----------+
        |          |           |          |
      delta       vega       theta       rho
   = dV/dS    = dV/d(sig)   = dV/dt    = dV/dr
        |          |
        |          +---------+
        |                    |
      gamma                vanna
    = d2V/dS2          = d2V/dS d(sig)
                              |
                            volga
                       = d2V/d(sig)2
   first-order: linear sensitivities
   second-order: curvature / cross-curvature
```
