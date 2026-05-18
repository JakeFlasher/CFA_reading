# ASCII Diagram Primitives — Subcorpus 05

This file holds reusable ASCII diagrams that equity-valuation cards
instantiate. Each primitive has:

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
diagram lines anywhere in a card; PRIM-005 flags primitive-name
collisions across subcorpus registries; PRIM-006 flags banned
fence languages (mermaid, plantuml, graphviz, dot, d2, kroki, vega,
vegalite).

The 5 primitives below are required by AC-53:

1. `valuation-waterfall` — current price → fundamental adjustments →
   intrinsic-value bridge
2. `dcf-bridge` — projected free cash flows + terminal value →
   present-value stack
3. `multiples-map` — comparable-company / sector-multiple grid
4. `factor-score-grid` — security × factor scoring matrix
5. `implied-cost-of-capital-loop` — iterative loop solving the market-
   implied discount rate from price and forecast cash flows

Names are unique across all subcorpora's primitive registries. No
collisions with:

- 06: `yield-curve` / `bond-cashflow-ladder` / `duration-convexity-
  tangent` / `credit-spread-decomposition` / `default-recovery-
  decision-tree`;
- 07: `option-payoff-diagram` / `forward-futures-payoff` / `swap-
  cashflow-ladder` / `vol-surface-heatmap` / `greek-decomposition-
  tree`;
- 08: `call-payoff` / `put-payoff` / `parity-and-floor` / `conversion-
  decision` / `cb-cashflow-ladder` / `cb-t-account`;
- 09: `efficient-frontier` / `capital-market-line` / `security-market-
  line` / `factor-exposure-ladder` / `allocation-waterfall` / `active-
  passive-decision-tree`.

Note in particular that 09's `factor-exposure-ladder` (stacked
decomposition of a portfolio's expected return into factor
contributions) is a distinct primitive from 05's `factor-score-grid`
(security × factor scoring matrix used for cross-sectional ranking).
Likewise 09's `allocation-waterfall` (asset-class weight stack) is
distinct from 05's `valuation-waterfall` (price → fundamentals →
intrinsic-value bridge).

Topic-specific subsequent primitives may be added in later batches as
05 cards land. The plan's optional 6th and 7th primitives are deferred
unless first-batch Codex calibration (AC-58 / AC-59) recommends adding
them.

---

## Primitive: valuation-waterfall

Use this primitive when a card needs to compare current observed share
price with a fundamentals-derived intrinsic value built from operating
value, non-operating assets, debt and other claims, and share count.
The observed price is the comparison point, not an input to intrinsic
value. The figure communicates that the price-value gap is the result
of named valuation drivers, not a single residual.

<!-- primitive: valuation-waterfall -->
```
value per share
   ^
   |   observed market price
   |        |
   |        v
   |   compare after fundamental build
   |
   |   +----------+
   |   | + ops    |
   |   |  value   |
   |   +----------+
   |        |
   |        v   add non-operating assets (cash, stakes)
   |   +----------+
   |   | + non-op |
   |   |  assets  |
   |   +----------+
   |        |
   |        v   subtract debt + other claims
   |   +----------+
   |   | - debt + |
   |   |  claims  |
   |   +----------+
   |        |
   |        v   divide by diluted share count
   |   +----------+
   |   |intrinsic |
   |   |  value   |     <-- target
   |   +----------+
   |        |
   |        v
   |   +----------+
   |   | price -  |
   |   | value gap|
   |   +----------+
   |
   +-> bridge sign per step is conceptual, not numeric
```

## Primitive: dcf-bridge

Use this primitive when a card needs to show the present-value
decomposition of a discounted-cash-flow valuation: an explicit-
forecast period of free cash flows `FCF_t` for `t = 1..N`, a terminal
value `TV_N` capturing all flows beyond `N`, each discounted at the
weighted-average cost of capital `r` to today's enterprise value `EV`.
The figure makes the explicit-period vs terminal-value split visible
without committing to specific dollar amounts.

<!-- primitive: dcf-bridge -->
```
present value
   ^
   |  +--------+
   |  | FCF_1  |  / (1 + r)^1
   |  +--------+
   |  | FCF_2  |  / (1 + r)^2
   |  +--------+
   |  | FCF_3  |  / (1 + r)^3
   |  +--------+
   |  |  ...   |  ...
   |  +--------+
   |  | FCF_N  |  / (1 + r)^N
   |  +--------+
   |  |        |
   |  |  TV_N  |  / (1 + r)^N    <-- terminal value (perpetuity
   |  |        |                       or exit multiple)
   |  +--------+
   |
   +-> EV = sum of explicit-period PVs + PV of TV
       equity value = EV - net debt; per-share = / share count
```

## Primitive: multiples-map

Use this primitive when a card needs to organize comparable-company
relative-valuation evidence as a strike-by-tenor-style grid: rows are
named comparables (peer 1..K, sector median, sector mean), columns
are price-multiple metrics (P/E, P/B, EV/EBITDA, EV/Sales). Cells
encode whether each peer trades rich (`+`), in line (`.`), or cheap
(`-`) versus the target. The figure communicates the cross-sectional
spread without committing to numeric multiples.

<!-- primitive: multiples-map -->
```
multiples comparison       metric ->
peer set                   P/E   P/B   EV/EBITDA   EV/Sales
   |
   |  peer 1                 +     +        .          .
   |
   |  peer 2                 .     .        .          -
   |
   |  peer 3                 -     -        -          -
   |
   |  ...                    .     .        .          .
   |
   |  sector median          .     .        .          .
   |
   |  sector mean            .     +        .          .
   |
   |  TARGET company         ?     ?        ?          ?
   v
                  legend: + rich   . in line   - cheap
                  ? = the multiple value being assessed
                  cells are conceptual ranks, not numeric levels
```

## Primitive: factor-score-grid

Use this primitive when a card needs to depict cross-sectional factor
scoring at the security level: rows are securities in the universe
(sec 1..N), columns are named factors (value, momentum, quality, low-
vol, size). Cells encode the security's standardized score on that
factor (`+` high, `.` neutral, `-` low). A composite column sums the
row, illustrating that ranking aggregates per-factor evidence.

<!-- primitive: factor-score-grid -->
```
factor scoring          factor ->
security                value  mom  quality  low-vol  size  | comp
   |
   |  sec 1               +     +      .        .       -   |  +2
   |
   |  sec 2               .     +      +        .       .   |  +2
   |
   |  sec 3               -     .      +        +       .   |  +1
   |
   |  sec 4               +     -      .        .       .   |   0
   |
   |  sec 5               .     .      .        +       +   |  +2
   |
   |  ...                 .     .      .        .       .   |  ..
   |
   |  sec N               -     -      -        -       +   |  -3
   v
                  legend: + high  . neutral  - low
                  composite is conceptual aggregation, not a price
                  ranking method (equal-weight, IC-weighted, etc.)
                  is the card's choice
```

## Primitive: implied-cost-of-capital-loop

Use this primitive when a card needs to depict the market-implied
discount rate as the iterative fixed-point that equates a forecast
free-cash-flow stream to the observed market price. Given price `P_0`
and forecast cash flows `CF_t`, the loop searches for the discount
rate `r*` such that `P_0 = sum CF_t / (1 + r*)^t`. The figure makes
the inversion structure visible — the market gives the answer; the
investor recovers the implied cost of capital.

<!-- primitive: implied-cost-of-capital-loop -->
```
                       observed price P_0
                       forecast CF_1..N, TV_N
                              |
                              v
                       guess discount rate r
                              |
                              v
                       compute model price
                       PV(r) = sum CF_t / (1 + r)^t
                              |
                              v
                       PV(r)  =  P_0  ?
                              |
                  +-----------+-----------+
                  | no                    | yes
                  v                       v
              adjust r                r* := r
              (Newton / bisection)    implied cost
              loop back               of capital
                  |                       |
                  +-----------+           v
                              |       report r*
                              |       compare to claim-
                              |       level benchmark
                              v
                          (re-enter
                           guess step)
```
