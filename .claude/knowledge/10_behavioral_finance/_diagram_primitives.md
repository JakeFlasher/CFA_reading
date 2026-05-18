# ASCII Diagram Primitives — Subcorpus 10

This file holds reusable ASCII diagrams that behavioral-finance cards instantiate. Each primitive has:

- a unique `<!-- primitive: <name> -->` HTML-comment header (machine-readable);
- a fenced code block whose lines are at most **80 columns**;
- a short rationale paragraph describing when to use it.

Cards instantiate a primitive by literal copy with the comment as the first line inside the fence:

    ```
    <!-- primitive: <name> source: _diagram_primitives.md -->
    <verbatim primitive body>
    ```

The linter checks both the canonical primitive and the card's instantiation hash (`scripts/kb/lint_cards.py --check-primitives`). PRIM-001 flags overwide primitives; PRIM-002 flags drift between an instantiation and the canonical form; PRIM-003 flags overwide diagram lines anywhere in a card; PRIM-005 flags duplicate primitive names within a file or across cross-vertical registries; PRIM-006 flags external rendering languages (mermaid / plantuml / graphviz / dot / d2 / kroki / vega / vegalite).

Names are kept ≤ 28 characters so the per-card instantiation comment `<!-- primitive: <name> source: _diagram_primitives.md -->` stays within the 80-column PRIM-003 limit (16 + name + 36 = 52 + name ≤ 80 ⇒ name ≤ 28).

The 5 primitives below are required by the per-10 plan's primitive registry (4-5 ASCII primitives, ≤80 columns, no naming collision). All names are verified collision-free against the pre-existing primitives across subcorpora 01/02/03/05/06/07/08/09/11/17:

1. `behavioral-bias-taxonomy` (decision tree categorizing behavioral biases by source)
2. `arbitrage-activation-gate` (decision tree for limits-of-arbitrage activation)
3. `sentiment-vs-fundamentals` (price-path divergence with convergence horizon)
4. `credit-cycle-feedback` (loop diagram for belief-driven credit-cycle feedback)
5. `investor-clientele-tiers` (table-driven segmentation of investor types)

DIAGRAM-INTERPRETATION rule (per `_style_guide.md`): every primitive communicates **structural relationships** (bias categorization topology, activation logic, divergence direction, feedback-loop polarity), not **specific numerical values** (no concrete bias magnitudes, no concrete spread widths, no concrete probabilities). Axes are labeled with symbolic variable names (`P`, `V`, `t`, `Δ`, etc.), not numerical plug-ins. Cards that instantiate these primitives MUST NOT add numerical example overlays.

---

## Primitive: behavioral-bias-taxonomy

Use this primitive when a card needs to show how behavioral biases categorize by their cognitive source (heuristic-based, framing-based, emotional, social). The diagram supports cards on the two-model mispricing taxonomy, the limits-of-arbitrage activation conditions, and any card that needs to position a specific bias within the broader inventory.

<!-- primitive: behavioral-bias-taxonomy -->
```
                          +-----------------------+
                          |   Behavioral biases   |
                          +-----------+-----------+
                                      |
              +-----------------------+------------------------+
              |                       |                        |
       +------+------+         +------+-------+         +------+--------+
       | Heuristic   |         | Framing /    |         | Emotional /   |
       | (cognitive) |         | reference    |         | social        |
       +------+------+         +------+-------+         +------+--------+
              |                       |                        |
   +----------+----------+   +--------+--------+    +----------+----------+
   | representativeness  |   | anchoring       |    | overconfidence      |
   | availability        |   | framing effect  |    | loss aversion       |
   | recency / hindsight |   | mental accounts |    | herding / consensus |
   | gambler's fallacy   |   | status quo bias |    | regret aversion     |
   +---------------------+   +-----------------+    +---------------------+

   downstream pricing effect: each bias drives a specific deviation
   from the rational-expectations benchmark documented in card bodies.
```

## Primitive: arbitrage-activation-gate

Use this primitive when a card needs to show the conditions under which arbitrageurs activate against a sentiment-driven mispricing — the failure of any one condition leaves the mispricing in place. The diagram supports cards on limits of arbitrage, noise-trader risk, fundamental-risk constraints, and capital / agency costs.

<!-- primitive: arbitrage-activation-gate -->
```
   mispricing observed (P deviates from V_fundamental)
                       |
                       v
   +-----------------------------------+
   | Is mispricing identifiable?       |
   | (model risk / known fundamental)  |---No---> mispricing persists
   +-----------------+-----------------+         (fundamental risk)
                     | Yes
                     v
   +-----------------------------------+
   | Is convergence horizon bounded?   |
   | (vs noise-trader-risk hold)       |---No---> mispricing persists
   +-----------------+-----------------+         (noise-trader risk)
                     | Yes
                     v
   +-----------------------------------+
   | Capital + agency constraints OK?  |
   | (margin, drawdown, redemption)    |---No---> mispricing persists
   +-----------------+-----------------+         (agency / capital cost)
                     | Yes
                     v
   +-----------------------------------+
   | Trading frictions below profit?   |
   | (transaction + tax cost)          |---No---> mispricing persists
   +-----------------+-----------------+         (transaction cost)
                     | Yes
                     v
              arbitrage activates: P -> V_fundamental
```

## Primitive: sentiment-vs-fundamentals

Use this primitive when a card needs to show a sentiment-driven price path overlayed against a stable fundamental anchor, with the divergence opening before convergence at some indefinite horizon. The diagram supports cards on noise-trader equilibrium, sentiment-driven mispricing, value/momentum anomalies, and overreaction patterns.

<!-- primitive: sentiment-vs-fundamentals -->
```
   price P                                    sentiment-driven
   ^                                          path P(t)
   |                              * *
   |                          * *     *
   |                       *             *
   |                    *                   *
   |                  *                       *
   |               *                            * *
   |             *                                   * *  *
   |          *                                              *  convergence
   |        *                                                      to V
   |- - -*- - - - - - - - - - - - - - - - - - - - - - - - - - * -  fundamental
   |    *                                                      anchor V
   |   *                                                       (slow drift)
   |  *
   | *
   +*--------------------------------------------------> time t
   t0       t1: divergence opens       t2: peak       t3: convergence
                                                       horizon (indef.)

   * P deviates from V because noise-trader demand is partially price-inelastic.
   * Arbitrage capacity bounds the maximum divergence (P - V) but cannot
     guarantee convergence within any pre-specified t3 horizon.
   * Cards instantiating this MUST NOT overlay numerical P or V values.
```

## Primitive: credit-cycle-feedback

Use this primitive when a card needs to show the four-stage belief-driven credit-cycle feedback loop (belief revision → credit expansion → asset prices → belief reinforcement) plus the tail-risk-neglect trigger that breaks the loop. The diagram supports cards on diagnostic expectations, belief-driven credit-cycle dynamics, neglected tail-risk underpricing, and financial-crisis narrative formation.

<!-- primitive: credit-cycle-feedback -->
```
          [1] Diagnostic upward revision in beliefs about future
              cash flows / collateral values (recent-data extrapolation)
                                 |
                                 v
          [2] Credit expansion: lenders ease standards, borrowers lever up
              (rate spreads compress, loan-to-value ratios drift up)
                                 |
                                 v
          [3] Asset prices rise: collateral revaluation feeds back into
              credit supply (margin-call slack widens; new lending added)
                                 |
                                 v
          [4] Belief reinforcement: the realized price gain is mis-attributed
              to a fundamental shift, NOT to belief / leverage feedback
                                 |
                                 v
                          (loop back to [1])
                                 |
              ============================================
              tail-risk neglect: the loop ignores low-probability
              high-severity scenarios (Minsky-style "stable instability");
              crisis trigger arrives exogenously (regulatory shift, default
              cascade, liquidity shock) and unwinds [1]-[4] in reverse.
              ============================================
```

## Primitive: investor-clientele-tiers

Use this primitive when a card needs to show the noise-trader / arbitrageur / fundamentals-anchored-institution segmentation of the investor base, with the per-clientele horizon, risk tolerance, and capital-constraint distinctions that drive aggregate-price formation. The diagram supports cards on noise-trader equilibrium, investor-clientele effects, and fund-flow pressure.

<!-- primitive: investor-clientele-tiers -->
```
   +---------------------+---------+-----------+-------------+-------------+
   | Clientele tier      | Horizon | Risk tol. | Cap. constr.| Price role  |
   +---------------------+---------+-----------+-------------+-------------+
   | Noise traders       | Short   | High      | Low         | Distorting  |
   |  (retail, narrative-|         | (sentim.- |  (margin    |  push: drive|
   |   driven, fad)      |         |  driven)  |   sensitive)|  P off V    |
   +---------------------+---------+-----------+-------------+-------------+
   | Arbitrageurs        | Medium  | Bounded   | Medium      | Restoring   |
   |  (prop., hedge fund,|         | (drawdown |  (margin +  |  pull: push |
   |   stat. arb.)       |         |  bounded) |   redempt.) |  P toward V |
   +---------------------+---------+-----------+-------------+-------------+
   | Fundamental holders | Long    | Patient   | High        | Anchoring   |
   |  (pension, endow.,  |         | (long     |  (rebal.    |  weight: V  |
   |   value-style mgr)  |         |  horizon) |   capacity) |  reference  |
   +---------------------+---------+-----------+-------------+-------------+

   Equilibrium P forms as a clientele-weighted average; the mispricing
   (P - V) widens when noise-trader weight rises and arbitrageurs hit
   capital / agency constraints. Cards MUST NOT overlay numerical
   weights / horizons / risk-tolerance magnitudes.
```
