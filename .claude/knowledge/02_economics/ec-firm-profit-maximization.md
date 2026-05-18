---
Use when: framing the competitive firm's profit-maximization problem as the dual of consumer utility-maximization, deriving the supply function and the input demands via Hotelling's lemma, and using the comparative-statics result that profit is convex in output price (envelope-style argument) to characterize how supply responds to price changes
Primary raw source: 02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.135-152
Supporting sources:
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.63-141
Repo touchpoints:
  - .claude/knowledge/02_economics/ec-production-functions-and-firm.md
  - .claude/knowledge/02_economics/ec-perfect-competition-equilibrium.md
  - .claude/knowledge/02_economics/ec-monopoly-pricing.md
  - .claude/knowledge/02_economics/ec-investment-cost-of-capital.md
Out of scope: the production function itself (sibling `ec-production-functions-and-firm`); market-clearing equilibrium when supply meets demand (sibling `ec-perfect-competition-equilibrium`); monopoly pricing as the firm-with-market-power problem (sibling `ec-monopoly-pricing`); intertemporal investment with adjustment costs (lives in Romer Ch.9 / sibling `ec-investment-cost-of-capital`)
Version family: MWG 1995 1ed
CFA Relevance: extension
Source Stance: primary-mwg
deliverable-ready: true
---

# Firm Profit Maximization

## Intuition

A competitive firm takes prices as given (one output price `p` and a vector of input prices `(w, r, ...)`) and chooses inputs to maximize profit `π = p · y − w · L − r · K − ...`. The first-order conditions equate the value of each input's marginal product to its price — `p · MPL = w`, `p · MPK = r` — so the firm hires each input up to the point where the last unit's contribution to revenue covers its cost. The optimal output is the supply function `y(p, w, r)`; the optimal inputs are the conditional factor demands `L(p, w, r)` and `K(p, w, r)`. **Source:** Mas-Colell et al. (1995) Ch.5 pp.135-148.

```
   p · MPL
   ^
   |
   |    .
   |     .
   |      .                    horizontal: input price w
   |       .   .   .   .   .   .   .   .   .   .   .   . w
   |          .
   |             .
   |               .         (decreasing because MPL decreases as L rises;
   |                  .       value-of-marginal-product curve)
   +-------------+------+-------------+----> L (labor)
                       L*

   optimal L: hire labor up to where p · MPL = w
   slope of VMPL curve traces the firm's conditional labor demand
```

The profit function `π(p, w, r) = max p · f(K, L) − wL − rK` is a key object because by the **envelope theorem** its derivatives are exactly the firm's choices: `∂π/∂p = y(p, w, r)` (supply equals output partial of profit), `∂π/∂w = −L(p, w, r)` (negative of labor demand), `∂π/∂r = −K(p, w, r)` (negative of capital demand). This is **Hotelling's lemma**, the firm-side analog of Shephard's lemma on the consumer cost side. **Source:** Mas-Colell et al. (1995) Ch.5 pp.142-148.

## Definition

The competitive firm's **profit-maximization problem** with production function `f(K, L)`, output price `p`, and input prices `(w, r)` is: **Source:** Mas-Colell et al. (1995) pp.135-152.

```
max_{K ≥ 0, L ≥ 0}  π(K, L; p, w, r) = p · f(K, L)  −  w · L  −  r · K
```

The **first-order conditions** (interior solution) are: **Source:** Mas-Colell et al. (1995) pp.135-152.

```
p · ∂f/∂L = w        (value of marginal product of labor = wage)
p · ∂f/∂K = r        (value of marginal product of capital = rental rate)
```

The **profit function** `π(p, w, r)` is the maximized value: **Source:** Mas-Colell et al. (1995) pp.135-152.

```
π(p, w, r) = max_{K, L}  [ p · f(K, L) − wL − rK ]
```

**Hotelling's lemma** (envelope theorem applied to `π`): **Source:** Mas-Colell et al. (1995) pp.135-152.

```
∂π / ∂p  =  y(p, w, r)        (supply)
∂π / ∂w  =  − L(p, w, r)      (negative of labor demand)
∂π / ∂r  =  − K(p, w, r)      (negative of capital demand)
```

The **supply function** `y(p, w, r)` satisfies the comparative-statics property of being non-decreasing in `p` (Law of Supply); the conditional factor demands `L(p, w, r), K(p, w, r)` are non-increasing in their own price. **Source:** Mas-Colell et al. (1995) Ch.5 pp.135-152.

## Mathematical Reasoning

The first-order conditions translate the technology (marginal products) into the firm's behavior (input demands). At the interior optimum, the value of each input's marginal product equals its price; equivalently the ratio of marginal products equals the price ratio: `MPL / MPK = w / r`. This is the MRTS = (w/r) tangency condition from `ec-production-functions-and-firm` — the firm cost-minimizes for the chosen output level, then chooses output to maximize profit. **Source:** Mas-Colell et al. (1995) Ch.5 pp.140-145.

The profit function `π(p, w, r)` is **convex in `(p, w, r)`**, monotone non-decreasing in `p`, non-increasing in `(w, r)`, and **homogeneous of degree 1**: `π(λp, λw, λr) = λ · π(p, w, r)` for `λ > 0`. Convexity follows because `π` is the maximum of linear functions in `(p, w, r)` (each fixed `(K, L)` gives a linear-in-prices function); the max of linear functions is convex. Convexity of `π` in `p` implies that supply `y(p) = ∂π/∂p` is non-decreasing in `p`, recovering the Law of Supply without separately proving it. **Source:** Mas-Colell et al. (1995) Ch.5 pp.142-148.

The CRS case is **special**: if `f` exhibits CRS, then `π(p, w, r) = 0` along any positive-profit equilibrium (otherwise the firm could scale up indefinitely and obtain unbounded profit). At zero profit, factor payments exhaust output (`w · L + r · K = p · y`), and CRS plus constant factor shares (e.g., Cobb-Douglas) give the macro accounting identity `Y = wL + rK`. The competitive firm under CRS is indeterminate in scale — only the input proportions are pinned down, not the absolute size; aggregate equilibrium resolves the scale at the level of industry / economy supply meeting demand. The decreasing-returns case (DRS) gives a well-defined per-firm scale with positive profit; IRS gives a natural-monopoly tendency where one firm captures the market. **Source:** Mas-Colell et al. (1995) Ch.5 pp.146-152.

## See Also

- [`ec-production-functions-and-firm`](./ec-production-functions-and-firm.md) — the technology side `f(K, L)` that this card maximizes profit over
- [`ec-perfect-competition-equilibrium`](./ec-perfect-competition-equilibrium.md) — how the firm's supply combines with market demand to clear prices
- [`ec-monopoly-pricing`](./ec-monopoly-pricing.md) — what changes when the firm faces a downward-sloping demand curve instead of a fixed `p`
- [`ec-investment-cost-of-capital`](./ec-investment-cost-of-capital.md) — extends the static profit-max to dynamic investment under adjustment costs (Romer Ch.9)

## Escalate to Raw When

The full proof of Hotelling's lemma via the envelope theorem requires differentiability of `π` and uses the maximum theorem to pass derivatives through the constrained optimization — re-open MWG Ch.5 pp.142-145. The duality between profit function and production set (recovering `Y` from `π`) is in MWG pp.146-152. For the CRS-indeterminacy resolution at industry level (long-run supply curves) see MWG Ch.10 pp.311-349, treated in the sibling `ec-perfect-competition-equilibrium` card. The dynamic investment problem with adjustment costs and Tobin's q is in Romer Ch.9 and lives in `ec-investment-cost-of-capital`. **Source:** Mas-Colell et al. (1995) pp.135-152.
