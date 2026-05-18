# ASCII Diagram Primitives — Subcorpus 08

This file holds reusable ASCII diagrams that convertible-bond cards
instantiate. Each primitive has:

- a unique `<!-- primitive: <name> -->` HTML-comment header (machine-readable);
- a fenced code block whose lines are at most **80 columns**;
- a short rationale paragraph describing when to use it.

Cards instantiate a primitive by literal copy with the comment as the first
line inside the fence:

    ```
    <!-- primitive: <name> source: _diagram_primitives.md -->
    <verbatim primitive body>
    ```

The linter checks both the canonical primitive and the card's instantiation
hash (`scripts/kb/lint_cards.py --check-primitives`). PRIM-001 flags overwide
primitives; PRIM-002 flags drift between an instantiation and the canonical
form; PRIM-003 flags overwide diagram lines anywhere in a card.

---

## Primitive: call-payoff

Use this primitive when a card needs to show the long-call hockey-stick
payoff at expiry.

<!-- primitive: call-payoff -->
```
payoff
   ^
   |             /
   |            /
   |           /
   |          /
   |---------+--------------> S
              K
   intrinsic = max(S - K, 0)
```

## Primitive: put-payoff

Use this primitive when a card needs to show the long-put payoff at expiry.

<!-- primitive: put-payoff -->
```
payoff
   ^
   | \
   |  \
   |   \
   |    \
   |-----+----------------> S
         K
   intrinsic = max(K - S, 0)
```

## Primitive: parity-and-floor

Use this primitive when a card needs the canonical parity vs bond-floor vs
CB-price overlay (the "balanced CB" picture).

<!-- primitive: parity-and-floor -->
```
value
  ^                             parity P(t) = q · S(t)
  |                                /
  |                               /
  |                              /
  |                  ____________/
  |                 /           /
  |   _____________/           /
  |  /                        /
  | /        bond floor B(t) /
  |/_________________________________> share price S
       OTM      ATM      ITM
```

## Primitive: conversion-decision

Use this primitive when a card needs to show the holder's
convert-vs-continue decision flow.

<!-- primitive: conversion-decision -->
```
holder at conversion-eligible date t
(bond price V(t), share price S(t)):

      q · S(t)  >  V(t) ?
           |                \
           | yes              no
           v                   v
      convert              hold (collect coupon,
      receive q · S(t)      retain optionality)
```

## Primitive: cb-cashflow-ladder

Use this primitive when a card needs to show the CB's cash-flow stream from
issuance through optional conversion.

<!-- primitive: cb-cashflow-ladder -->
```
issuance
   |
   |  face F, coupon c, maturity T,
   v  conversion ratio q
+-----+    coupon c   +-------+    coupon c    +-------+
|     |------------> | holder |--------------> | holder|
| t=0 | pay F to       | t=1Y    |    ...           | t=T-1 |
+-----+ issuer         +-------+                  +-------+
                            |                          |
                            |hold (no conv.)           | redeem F
                            v                          | OR convert
                       continue                        v
                                                  maturity
```

## Primitive: cb-t-account

Use this primitive when a card needs an issuer-side T-account showing the
CB's effect on assets, liabilities, and equity. Renamed from `t-account`
in v5 Round 2 to clear the canonical `t-account` name for 03's general
double-entry registry primitive (per v5 AC-70 contract). The 08 primitive's
body is unchanged; only the canonical name and HTML-comment header
changed. No 08 cards instantiate this primitive on disk, so there is no
card-level cascade.

<!-- primitive: cb-t-account -->
```
+----------------------+----------------------+
|  ASSETS              |  LIABILITIES & EQUITY|
+----------------------+----------------------+
|  Cash + F            |  Convertible bond F  |
|                      |  (debt component)    |
|                      |  Embedded option q·c |
|                      |  (equity component)  |
+----------------------+----------------------+
```
