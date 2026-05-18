# ASCII Diagram Primitives — Subcorpus 09

This file holds reusable ASCII diagrams that portfolio-management
and asset-pricing cards instantiate. Each primitive has:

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
fence languages (mermaid, plantuml, etc).

The 6 primitives below are required by AC-37:

1. `efficient-frontier` — mean-variance optimization geometry
2. `capital-market-line` — CML with risk-free asset and tangency
3. `security-market-line` — SML in (beta, expected return) space
4. `factor-exposure-ladder` — stacked decomposition of factor returns
5. `allocation-waterfall` — asset-class breakdown
6. `active-passive-decision-tree` — manager-decision branch logic

Names are unique across all subcorpora's primitive registries (no
collisions with 06's `yield-curve` / `bond-cashflow-ladder` /
`duration-convexity-tangent` / `credit-spread-decomposition` /
`default-recovery-decision-tree`; with 07's `option-payoff-diagram` /
`forward-futures-payoff` / `swap-cashflow-ladder` / `vol-surface-heatmap`
/ `greek-decomposition-tree`; or with 08's `call-payoff` /
`put-payoff` / `parity-and-floor` / `conversion-decision` /
`cb-cashflow-ladder` / `cb-t-account` and any 08 successors).

The plan's optional 7th primitive `ips-funnel` is deferred unless
first-batch Codex calibration (AC-40) recommends adding it.

---

## Primitive: efficient-frontier

Use this primitive when a card needs to depict the mean-variance
efficient frontier in (σ, E[R]) space — the locus of portfolios that
maximize expected return for a given variance, with the global
minimum-variance portfolio (GMV) marked. Inefficient portfolios lie
strictly below the frontier.

<!-- primitive: efficient-frontier -->
```
E[R]
   ^                                   efficient frontier
   |                              . - *
   |                          . -
   |                       .                         (max-Sharpe
   |                    .                              tangency M
   |                 *  <-- max-Sharpe tangent          if Rf added)
   |               .
   |             *  <-- global minimum-variance (GMV)
   |            .
   |           .       . . . . . . . . inefficient
   |          .      . dominated portfolios .
   |         .
   +-----------------------------------------> sigma
                                                (volatility)
```

## Primitive: capital-market-line

Use this primitive when a card needs to overlay the risk-free asset Rf
and the resulting Capital Market Line (CML) — a straight line from
(0, Rf) tangent to the efficient frontier at the market portfolio M.
Combinations on the CML below M are lending portfolios; combinations
beyond M are borrowing portfolios.

<!-- primitive: capital-market-line -->
```
E[R]
   ^                                          CML
   |                                          /
   |                                         /
   |                               * M <----/    market / tangency
   |                            . /
   |                          ./
   |                        ./
   |                      ./   <-- lending segment (combine with Rf)
   |                    ./
   |                  ./
   |                ./
   |              ./
   |        Rf  *  <--  risk-free rate (beta = 0, sigma = 0)
   |
   +--------------------------------------> sigma
                                          (volatility)
```

## Primitive: security-market-line

Use this primitive when a card needs to plot the Security Market Line
(SML) in (beta, E[R]) space. The line passes through (0, Rf) and
(1, E[Rm]); its slope is the market-risk premium E[Rm] - Rf. Assets
plotting above the SML are underpriced relative to CAPM; below the SML
are overpriced.

<!-- primitive: security-market-line -->
```
E[R]
   ^                                     SML  /
   |                                         /
   |                                        /
   |                                  *    /  <-- mispriced asset
   |                                      /        (above SML = under-
   |                              *      /         priced; below SML =
   |                           E[Rm] *  /          overpriced)
   |                                   /
   |                                  /
   |                                 /
   |                                /
   |                          Rf  *
   |                              |
   +-----------+------+------+------------> beta
              0     0.5    1.0   1.5   2.0
```

## Primitive: factor-exposure-ladder

Use this primitive when a card needs to decompose a portfolio's
expected return into factor contributions — a stacked-bar layout where
each rung represents one factor's contribution. The figure communicates
that total expected return is the sum of risk-free baseline, market
beta exposure, and additional factor exposures (size, value, etc.) plus
residual alpha.

<!-- primitive: factor-exposure-ladder -->
```
E[R contribution]
   |
   |  +-----------------+    alpha
   |  | residual alpha  |     <-- manager skill / model error
   |  +-----------------+
   |  | quality factor  |
   |  +-----------------+
   |  | momentum factor |
   |  +-----------------+
   |  | value factor    |
   |  +-----------------+
   |  | size factor     |
   |  +-----------------+
   |  | market beta * MRP |  <-- systematic risk premium
   |  +-----------------+
   |  | Rf              |     <-- risk-free baseline
   |  +-----------------+
   |
   +-> stacked decomposition (single portfolio)
```

## Primitive: allocation-waterfall

Use this primitive when a card needs to show how a total portfolio
allocation breaks down by asset class (cash, fixed income, equity,
alternatives). Stack heights are proportional to weight; the figure
communicates that the sum of segment heights equals 100% by
construction. Useful for IPS / rebalancing cards.

<!-- primitive: allocation-waterfall -->
```
total portfolio
   ^
   |  +---------------+
   |  |     cash      |    <-- liquidity buffer
   |  +---------------+
   |  |               |
   |  |  fixed income |    <-- bonds (govt, corporate, securitized)
   |  |               |
   |  +---------------+
   |  |               |
   |  |               |
   |  |    equity     |    <-- public equity (domestic + intl)
   |  |               |
   |  |               |
   |  +---------------+
   |  | alternatives  |    <-- PE, RE, commodities, hedge funds
   |  +---------------+
   |
   +-> strategic-allocation breakdown (rung heights are conceptual,
       not specific weights)
```

## Primitive: active-passive-decision-tree

Use this primitive when a card needs to walk through the
active-vs-passive choice. The first decision is whether the market
segment is efficient (semi-strong / strong form). If yes, passive
indexing dominates. If no, the second decision is whether expected
manager skill exceeds active management costs. If yes, active
management is rational; if no, passive is still preferred even in an
inefficient market.

<!-- primitive: active-passive-decision-tree -->
```
                       market segment efficient?
                              |
                  +-----------+-----------+
                  | yes (semi-strong /     | no (anomalies persist;
                  |  strong form holds)    |  alpha may be available)
                  v                        v
              choose passive          mgr expected alpha
              (index / ETF)               > active costs?
                                              |
                                   +----------+----------+
                                   | yes (skill +         | no (costs
                                   |  net of fees beats   |  exceed alpha;
                                   |  passive)            |  net hurt)
                                   v                      v
                               choose active         choose passive
                               (selected mgr)        (default fallback)
```
