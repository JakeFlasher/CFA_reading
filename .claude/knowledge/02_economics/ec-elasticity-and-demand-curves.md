---
Use when: re-teaching the CFA L1 R8 elasticity vocabulary at exam depth — price elasticity of demand `ε_p`, income elasticity `ε_y`, cross-price elasticity `ε_xy` — distinguishing slope from elasticity (the elasticity is unit-free; the slope is not), characterizing the elastic-vs-inelastic regimes by the magnitude `|ε_p|` relative to one, and tying the elasticity to total-revenue effects of price changes (the canonical L1 exam check)
Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.3-61
Supporting sources:
  - 02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.40-104
Repo touchpoints:
  - .claude/knowledge/02_economics/ec-consumer-utility-and-demand.md
  - .claude/knowledge/02_economics/ec-aggregate-supply-demand-mechanics.md
Out of scope: Walrasian / Hicksian demand derivation from utility maximization (sibling [`ec-consumer-utility-and-demand`](./ec-consumer-utility-and-demand.md)); aggregate-demand mechanics at the macro level (sibling [`ec-aggregate-supply-demand-mechanics`](./ec-aggregate-supply-demand-mechanics.md))
Version family: CFA 2022 Curriculum
CFA Relevance: core
Source Stance: primary-cfa
deliverable-ready: true
---

# Elasticity and Demand Curves (CFA L1 R8)

## Intuition

Elasticity measures the **responsiveness** of one quantity to another in unit-free percentage terms. The **price elasticity of demand** `ε_p = (% ΔQ) / (% ΔP)` answers: when price rises by one percent, by how many percent does quantity demanded fall? Because both numerator and denominator are percent changes, the elasticity is unit-free — it compares quantities and prices in different units (apples vs USD/apple, barrels vs USD/barrel) on a common scale. The slope of the demand curve `dQ/dP`, in contrast, is unit-dependent and changes with the choice of units. **Source:** CFA Institute (2022) Vol.2 pp.3-61.

```
   slope vs elasticity along a linear demand curve

   P
   ^
   |* (high P, low Q)   ← |ε_p| > 1  (elastic region)
   |   *
   |     *
   |        *
   |  midpoint *   ← |ε_p| = 1  (unit-elastic; TR maximum)
   |             *
   |                *
   |                   *   ← |ε_p| < 1  (inelastic region)
   |                      * (low P, high Q)
   +----------------------------+--> Q

   linear demand: constant slope dQ/dP everywhere, but
   elasticity ε_p = (P/Q) · (dQ/dP) VARIES along the curve
   because P/Q changes from high (top-left) to low (bottom-right)
```

The classic **total-revenue test** is the standard L1 exam check: if demand is elastic (`|ε_p| > 1`), a price increase reduces total revenue (`TR = P · Q`); if demand is inelastic (`|ε_p| < 1`), a price increase raises total revenue; at unit elasticity (`|ε_p| = 1`), total revenue is at its maximum. The intuition: when `|ε_p| > 1`, the percentage drop in quantity exceeds the percentage rise in price, so revenue falls; when `|ε_p| < 1`, quantity barely changes and the higher price wins. The total-revenue lens is the practical reason the elasticity vocabulary matters for firms setting prices and for governments setting taxes on demand-inelastic goods. **Source:** CFA Institute (2022) Vol.2 pp.3-61.

## Definition

The **own-price elasticity of demand**, in symbolic form. **Source:** CFA Institute (2022) Vol.2 pp.3-61.

```
ε_p  =  (% ΔQ) / (% ΔP)  =  (dQ/Q) / (dP/P)  =  (P/Q) · (dQ/dP)        (point elasticity)
```

For linear demand `Q = a − b · P`, the slope is constant `dQ/dP = −b`, and the point elasticity at `(P, Q)` is `ε_p = −b · P / Q`. Because `P/Q` varies along the demand curve, the elasticity varies even when the slope is constant — high at high prices (top of the curve), low at low prices (bottom of the curve), and exactly `−1` at the midpoint where total revenue is maximized. **Source:** CFA Institute (2022) Vol.2 pp.3-61.

The **arc elasticity** (the formula CFA L1 most often tests) uses the midpoint to avoid the asymmetry of point elasticity computed at one endpoint vs the other. **Source:** CFA Institute (2022) Vol.2 pp.3-61.

```
ε_p^arc  =  (Q2 − Q1) / [ (Q1 + Q2) / 2 ]   ÷   (P2 − P1) / [ (P1 + P2) / 2 ]
```

The CFA L1 exam treatment stays symbolic (no plug-and-chug arithmetic), but the arc formula's structure is the canonical one taught. **Source:** CFA Institute (2022) Vol.2 pp.3-61.

The **income elasticity of demand** `ε_y = (% ΔQ) / (% ΔY)` classifies goods by sign and magnitude. **Source:** CFA Institute (2022) Vol.2 pp.3-61.

```
ε_y > 0          : normal good
ε_y > 1          : luxury (income-elastic normal good)
0 < ε_y < 1      : necessity (income-inelastic normal good)
ε_y < 0          : inferior good
```

The **cross-price elasticity** `ε_{x,y} = (% ΔQ_x) / (% ΔP_y)` classifies goods as substitutes (`ε_{x,y} > 0`: when good y's price rises, demand for x rises) or complements (`ε_{x,y} < 0`: when good y's price rises, demand for x falls). **Source:** CFA Institute (2022) Vol.2 pp.3-61.

## Mathematical Reasoning

The **total-revenue derivation** ties elasticity to revenue's response to price. Total revenue is `TR = P · Q`; differentiating with respect to `P` gives `dTR/dP = Q + P · (dQ/dP) = Q · (1 + ε_p)`. So `dTR/dP > 0` iff `1 + ε_p > 0` iff `ε_p > −1` (since `ε_p` is negative for normal demand). Equivalently, a price increase raises revenue iff `|ε_p| < 1` (inelastic). At `|ε_p| = 1`, `dTR/dP = 0` and revenue is locally maximized along the demand curve. This is the symbolic statement underlying the L1 exam's total-revenue test. **Source:** CFA Institute (2022) Vol.2 pp.3-61.

The **determinants of price elasticity** the CFA curriculum emphasizes: (i) availability of close substitutes (more substitutes → more elastic; salt has few substitutes and is inelastic, brand-specific cola has many substitutes and is elastic); (ii) share of income spent on the good (larger budget share → more elastic; rent is inelastic if you must live somewhere, even though it's a large budget share, because few short-run substitutes exist); (iii) time horizon (longer horizon → more elastic; gasoline demand is inelastic in the short run but elastic over years as households substitute toward fuel-efficient vehicles). The L1 exam tests these determinants qualitatively — the right answer is structural reasoning, not numerical computation. **Source:** CFA Institute (2022) Vol.2 pp.3-61.

The bridge to the MWG microeconomic-foundation: the Walrasian demand `x(p, w)` derived in sibling [`ec-consumer-utility-and-demand`](./ec-consumer-utility-and-demand.md) yields the elasticities as derivatives of the demand function evaluated at the equilibrium price/income. The Slutsky decomposition splits the Marshallian own-price effect into a substitution effect (always negative for normal goods) and an income effect (negative for normal goods, positive for inferior goods), giving the theoretical foundation for why elastic / inelastic classifications hold. **Source:** Mas-Colell et al. (1995) Ch.3 pp.40-104.

## See Also

- [`ec-consumer-utility-and-demand`](./ec-consumer-utility-and-demand.md) — MWG Walrasian/Hicksian demand foundations; this CFA L1 elasticity card is the exam-depth re-teaching
- [`ec-aggregate-supply-demand-mechanics`](./ec-aggregate-supply-demand-mechanics.md) — macro-level AS-AD that aggregates individual demand elasticities
- [`ec-consumer-preference-and-choice`](./ec-consumer-preference-and-choice.md) — the rationality axioms that underlie the demand function whose elasticity is computed here

## Escalate to Raw When

The MWG microeconomic-foundation derivation of elasticities from the consumer's utility-maximization problem (Slutsky decomposition, gross substitutes / complements, Giffen-good edge case) is in Mas-Colell et al. (1995) Ch.3 pp.40-104. The empirical estimation of demand elasticities (instrumental-variable identification, panel-data techniques, willingness-to-pay surveys) is graduate-econometrics material out of v10 scope but cross-references the discussion of regression methodology in subcorpus 01 quantitative methods. The applied-pricing literature on demand-curve estimation in marketing and industrial-organization contexts (conjoint analysis, choice experiments, structural-discrete-choice models) is also out of v10 scope. **Source:** Mas-Colell et al. (1995) Ch.3 pp.40-104; CFA Institute (2022) Vol.2 pp.3-61.
