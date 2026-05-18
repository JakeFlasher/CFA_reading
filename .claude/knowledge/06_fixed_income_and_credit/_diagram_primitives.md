# ASCII Diagram Primitives — Subcorpus 06

This file holds reusable ASCII diagrams that fixed-income / credit
cards instantiate. Each primitive has:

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
diagram lines anywhere in a card.

The 5 primitives below are required by AC-21:

1. `yield-curve` (zero / par / forward overlay)
2. `bond-cashflow-ladder` (coupon + principal time-line)
3. `duration-convexity-tangent` (price-vs-yield linear tangent
   plus convex curve)
4. `credit-spread-decomposition` (Treasury / risky-yield /
   spread stack)
5. `default-recovery-decision-tree` (survival / default with
   recovery branches)

Topic-specific subsequent primitives (e.g. par-rate construction,
swap-cashflow ladder, OAS tree) may be added in later batches as
06 cards land. Names are unique across all subcorpora's
primitive registries (no `yield-curve`-style collision with 08).

---

## Primitive: yield-curve

Use this primitive when a card needs to overlay the zero-rate,
par-rate, and forward-rate curves to communicate that they are
three views of the same term structure (zero rates discount a
single cashflow at horizon `T`; par rates are coupon yields;
forward rates are implied between two horizons).

<!-- primitive: yield-curve -->
```
yield (%)
   ^                                       forward
   |                                . - - .
   |                              .         . - - .
   |                            *                  par
   |                       *                   ====
   |                  *                  zero
   |             o
   |        o
   |   o
   +-----------------------------------------------> T (years)
   0    1     2     3     5     7    10    20    30
   legend:  o zero rate    * par rate    . forward
```

## Primitive: bond-cashflow-ladder

Use this primitive when a card needs to show the coupon-and-
principal cashflow stream of a vanilla fixed-coupon bond. The
diagram is calendar-time horizontal; coupons (`C`) are equal
along the way; the principal (`F`) lands at maturity together
with the final coupon.

<!-- primitive: bond-cashflow-ladder -->
```
issuance                                                  maturity
   |                                                          |
   |   C       C       C       C       C       C       C+F    |
   v   v       v       v       v       v       v       v      v
   *---|---|---|---|---|---|---|---|---|---|---|---|---|---|--*
   t=0 t1  t2  t3  t4  t5  t6  t7  t8  t9 t10 t11 t12 t13  T
   issuer pays C at each coupon date; F repaid at T
```

## Primitive: duration-convexity-tangent

Use this primitive when a card needs to show that **modified
duration** is the linear approximation (tangent slope at the
current yield) of the convex price-yield curve. The first-order
linear estimate over- or under-states price for large yield
moves; the second-order convexity correction recovers the
curvature.

<!-- primitive: duration-convexity-tangent -->
```
price
   ^   *
   |    *
   |     *               actual price (convex)
   |      *
   |       *
   |        *
   |         o ----- linear duration tangent at y0
   |          *  --
   |           *    --
   |            *     --
   |             *      --
   |              o-------+--> tangent under-prices when y >> y0
   |               *
   |                *
   +-----------------------------> yield
                  y0
```

## Primitive: credit-spread-decomposition

Use this primitive when a card needs to decompose a corporate /
credit-risky bond yield into the riskless Treasury yield plus a
credit spread. The spread itself splits into expected-loss and
risk-premium components (per Lando's reduced-form view).

<!-- primitive: credit-spread-decomposition -->
```
yield (%)
   ^
   |
   |  +----------------------+   <- risky-bond YTM
   |  |    risk premium      |
   |  | (compensation for    |
   |  |   spread variation)  |
   |  +----------------------+
   |  |   expected loss      |
   |  | (default probability |
   |  |   x loss given def.) |
   |  +----------------------+   <- Treasury (riskless) YTM
   |  |     time value       |
   |  |  + inflation premium |
   |  +----------------------+
   |
   +--------------------------------> tenor
```

## Primitive: default-recovery-decision-tree

Use this primitive when a card needs to show the survival /
default outcome split for a credit-risky bond at horizon `T`,
with recovery `R · F` paid on default and full notional `F`
plus accrued coupons paid on survival.

<!-- primitive: default-recovery-decision-tree -->
```
                            t0
                             |
                  +----------+----------+
              survive (1 - p)       default (p)
                  |                     |
                  v                     v
           full notional F        recovery R . F
           + accrued coupon       (R in [0, 1];
           paid at T              loss = (1 - R) . F)
                                         |
                                         v
                                  no further coupons
```
