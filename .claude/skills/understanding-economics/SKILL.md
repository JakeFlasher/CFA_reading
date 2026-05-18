---
name: understanding-economics
description: Routes microeconomics, macroeconomics, monetary/fiscal-policy mechanics, exchange-rate parity, business-cycle, and economic-growth questions to the distilled cards under .claude/knowledge/02_economics/. Use when tasks mention demand, supply, elasticity, consumer preference, utility, indifference curve, Walrasian demand, Hicksian demand, Slutsky decomposition, expected utility, vNM, Arrow-Pratt risk aversion, certainty equivalent, production function, Cobb-Douglas, marginal product, MPK, marginal rate of substitution, MRS, firm profit maximization, Hotelling's lemma, rental rate of capital, perfect competition, monopoly, Lerner index, deadweight loss, DWL, externalities, Pigovian tax, Coase theorem, public goods, Samuelson condition, First Welfare Theorem, Second Welfare Theorem, FFWT, SFWT, aggregate demand, AD, aggregate supply, AS, SRAS, LRAS, AS-AD, demand-pull inflation, cost-push inflation, stagflation, Solow growth model, balanced growth path, golden-rule saving, conditional convergence, Ramsey-Cass-Koopmans, Euler equation, modified golden rule, endogenous growth, AK model, R&D growth, absolute convergence, real business cycle, RBC, productivity shock, intertemporal labor substitution, nominal rigidity, New Keynesian, NK, Calvo pricing, Phillips curve, dynamic IS, Taylor rule, monetary policy, inflation targeting, zero lower bound, ZLB, dynamic inconsistency, Barro-Gordon, fiscal policy, Ricardian equivalence, fiscal multiplier, budget deficit, debt-to-GDP, FTPL, permanent income hypothesis, PIH, Hall random walk, excess sensitivity, buffer-stock saving, investment, Tobin's q, adjustment cost, user cost of capital, business cycle phase, expansion, peak, contraction, trough, leading indicator, coincident indicator, lagging indicator, output gap, Okun's law, fiscal transmission, monetary transmission, currency exchange rate, FX, bid-offer spread, covered interest rate parity, CIRP, absolute PPP, relative PPP, Mundell-Fleming, impossible trinity, comparative advantage, Ricardian trade, tariff, quota, VER, balance of payments, BOP, current account, capital account, commodity price forecasting, game theory, Nash equilibrium, subgame perfect, Bayesian game, or anything under .claude/knowledge/02_economics/. Forbids EPUB citations (DEC-2 EPUB-blacklist) and worked numerical examples (Critical Rule 1). All 29 cards declare deliverable-ready and pass DENS-001/002/003 density checks.
---

# Understanding Economics

This skill owns every question about microeconomic foundations
(consumer preference, utility theory, demand, firm theory,
production, profit maximization, market equilibrium, perfect
competition, monopoly, externalities, public goods, welfare
theorems), macroeconomic foundations (Solow growth, Ramsey-Cass-
Koopmans optimal savings, endogenous growth, convergence, RBC,
New Keynesian sticky-price model, permanent-income consumption,
investment with adjustment costs, monetary policy, fiscal policy),
CFA L1 exam-depth mechanics (elasticity, AS-AD, business cycles,
monetary/fiscal policy transmission, currency exchange rates and
parity, commodity-price forecasting, international trade and
capital flows), and the cross-cutting game-theory / strategic-
equilibrium foundation. It is the ninth complete vertical in the
CFA Quick-Read Series alongside 01 (Quantitative Methods),
03 (Financial Reporting & Analysis), 05 (Equity Valuation),
06 (Fixed Income & Credit), 07 (Derivatives & Volatility),
08 (Convertible Bonds), 09 (Portfolio Management & Asset Pricing),
and 17 (Ethics & Professional Standards + Cross-cutting Synthesis).

The 02 surface decomposes 29 cards into 4 dependency-clean batches
under a **tri-anchor design** (per-02 FM006 stance branch admits
`{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}`):
12 cards under `primary-mwg` (Batch 0 Micro Foundations: 8 pure
micro + 3 utility-theory bridge cards per resolved DEC-4 + 1
aggregation-bridge card); 9 cards under `primary-romer` (Batch 1
Macro Foundations); 7 cards under `primary-cfa` + `primary-cfa-
notes` (Batch 2 L1-Core + Notes — Demand/Supply elasticity, AS-AD,
business cycles, monetary/fiscal mechanics, currency parity,
commodity forecasting, international trade); 1 card under
`primary-mwg` (Batch 3 Cross-Cutting: game theory).

## Cards (read in this order for unfamiliar tasks)

29 cards across four dependency-clean batches. Read in dependency
order; the prerequisite DAG lives in
[`_dependency_order.md`](../../knowledge/02_economics/_dependency_order.md).

### Batch 0 — Micro Foundations (12 cards, `primary-mwg`)

1. [`.claude/knowledge/02_economics/ec-consumer-preference-and-choice.md`](../../knowledge/02_economics/ec-consumer-preference-and-choice.md) — rationality axioms (completeness + transitivity); preference relation; utility representation; WARP
2. [`.claude/knowledge/02_economics/ec-consumer-utility-and-demand.md`](../../knowledge/02_economics/ec-consumer-utility-and-demand.md) — Walrasian (Marshallian) demand from utility maximization; Hicksian (compensated) demand from expenditure minimization; Slutsky decomposition
3. [`.claude/knowledge/02_economics/ec-utility-and-choice-under-uncertainty.md`](../../knowledge/02_economics/ec-utility-and-choice-under-uncertainty.md) — vNM expected-utility theorem; lottery axioms; bridge to 09 SDF / CAPM
4. [`.claude/knowledge/02_economics/ec-risk-aversion-utility-derivation.md`](../../knowledge/02_economics/ec-risk-aversion-utility-derivation.md) — Arrow-Pratt absolute/relative risk-aversion coefficients; CRRA + CARA utility families; risk premium
5. [`.claude/knowledge/02_economics/ec-production-functions-and-firm.md`](../../knowledge/02_economics/ec-production-functions-and-firm.md) — production function `Y = F(K, L)`; CRS / DRS; Cobb-Douglas, CES, Leontief; MPK + MPL
6. [`.claude/knowledge/02_economics/ec-firm-profit-maximization.md`](../../knowledge/02_economics/ec-firm-profit-maximization.md) — competitive firm's profit-max problem; Hotelling's lemma; supply function from production duality
7. [`.claude/knowledge/02_economics/ec-rental-rate-of-capital-microeconomic-foundation.md`](../../knowledge/02_economics/ec-rental-rate-of-capital-microeconomic-foundation.md) — rental rate `r = MPK − δ` from firm break-even; bridge to 05 WACC and Solow steady-state
8. [`.claude/knowledge/02_economics/ec-perfect-competition-equilibrium.md`](../../knowledge/02_economics/ec-perfect-competition-equilibrium.md) — Walrasian equilibrium; price-taker behavior; First Welfare Theorem statement
9. [`.claude/knowledge/02_economics/ec-monopoly-pricing.md`](../../knowledge/02_economics/ec-monopoly-pricing.md) — monopolist's MR=MC optimality; Lerner index `(P−MC)/P = 1/|ε|`; deadweight loss
10. [`.claude/knowledge/02_economics/ec-externalities-and-public-goods.md`](../../knowledge/02_economics/ec-externalities-and-public-goods.md) — Pigovian tax remedy for externalities; Samuelson condition for public goods; Coase theorem
11. [`.claude/knowledge/02_economics/ec-welfare-theorems.md`](../../knowledge/02_economics/ec-welfare-theorems.md) — First + Second Welfare Theorems; Pareto efficiency characterization; assumption failures
12. [`.claude/knowledge/02_economics/ec-aggregate-demand-representative-consumer.md`](../../knowledge/02_economics/ec-aggregate-demand-representative-consumer.md) — MWG aggregation conditions (Gorman polar form); when does a representative consumer exist; bridge to macro AS-AD

### Batch 1 — Macro Foundations (9 cards, `primary-romer`)

13. [`.claude/knowledge/02_economics/ec-solow-growth-model.md`](../../knowledge/02_economics/ec-solow-growth-model.md) — capital accumulation `k̇ = sf(k) − (n+g+δ)k`; steady state; golden-rule saving rate; convergence; Malthusian historical contrast
14. [`.claude/knowledge/02_economics/ec-ramsey-cass-koopmans-savings.md`](../../knowledge/02_economics/ec-ramsey-cass-koopmans-savings.md) — Ramsey infinite-horizon optimal-savings; Euler equation `c̊/c = (r−ρ)/θ`; modified golden rule `r* = ρ + θg`
15. [`.claude/knowledge/02_economics/ec-endogenous-growth-and-convergence.md`](../../knowledge/02_economics/ec-endogenous-growth-and-convergence.md) — AK model; Romer-Lucas R&D growth; absolute vs conditional convergence types
16. [`.claude/knowledge/02_economics/ec-real-business-cycle-theory.md`](../../knowledge/02_economics/ec-real-business-cycle-theory.md) — RBC stochastic Ramsey; productivity shocks; intertemporal labor substitution; cycle as efficient equilibrium response
17. [`.claude/knowledge/02_economics/ec-nominal-rigidity-and-NK-monetary.md`](../../knowledge/02_economics/ec-nominal-rigidity-and-NK-monetary.md) — Calvo sticky pricing; NK Phillips curve; three-equation NK DSGE system
18. [`.claude/knowledge/02_economics/ec-permanent-income-consumption.md`](../../knowledge/02_economics/ec-permanent-income-consumption.md) — PIH; Hall random walk; excess-sensitivity and excess-smoothness puzzles; buffer-stock saving extension
19. [`.claude/knowledge/02_economics/ec-investment-cost-of-capital.md`](../../knowledge/02_economics/ec-investment-cost-of-capital.md) — Tobin's q theory of investment; adjustment costs; user cost of capital; bridge to 05 WACC
20. [`.claude/knowledge/02_economics/ec-monetary-policy-and-inflation.md`](../../knowledge/02_economics/ec-monetary-policy-and-inflation.md) — Taylor rule; Taylor principle; zero lower bound; Barro-Gordon dynamic inconsistency
21. [`.claude/knowledge/02_economics/ec-fiscal-policy-and-budget-deficits.md`](../../knowledge/02_economics/ec-fiscal-policy-and-budget-deficits.md) — Ricardian equivalence; debt sustainability `ḋ = (r−γ)d − σ`; fiscal multiplier; FTPL supporting depth

### Batch 2 — L1-Core + Notes (7 cards, `primary-cfa` + `primary-cfa-notes`)

22. [`.claude/knowledge/02_economics/ec-elasticity-and-demand-curves.md`](../../knowledge/02_economics/ec-elasticity-and-demand-curves.md) — CFA L1 R8 price/income/cross-price elasticity; slope vs elasticity; total-revenue test
23. [`.claude/knowledge/02_economics/ec-aggregate-supply-demand-mechanics.md`](../../knowledge/02_economics/ec-aggregate-supply-demand-mechanics.md) — CFA L1 R10 AS-AD framework; SRAS/LRAS; demand-pull vs cost-push inflation
24. [`.claude/knowledge/02_economics/ec-business-cycles-and-output-gaps.md`](../../knowledge/02_economics/ec-business-cycles-and-output-gaps.md) — CFA L1 R11 cycle phases; leading/coincident/lagging indicators; output-gap measurement; Okun's law
25. [`.claude/knowledge/02_economics/ec-monetary-fiscal-policy-mechanics-l1.md`](../../knowledge/02_economics/ec-monetary-fiscal-policy-mechanics-l1.md) — CFA L1 R12 transmission channels; fiscal multiplier closed-form; policy mix; ZLB / crowding-out limits
26. [`.claude/knowledge/02_economics/ec-currency-exchange-rates-and-parity.md`](../../knowledge/02_economics/ec-currency-exchange-rates-and-parity.md) — Notes Ch.9 FX + CIRP + abs/rel PPP + capital flows + Mundell-Fleming + impossible trinity
27. [`.claude/knowledge/02_economics/ec-commodity-price-forecasting.md`](../../knowledge/02_economics/ec-commodity-price-forecasting.md) — CFA L1 commodity-forecasting framework (per DEC-6); closes the 05 equity future-02 deferral
28. [`.claude/knowledge/02_economics/ec-international-trade-and-capital-flows.md`](../../knowledge/02_economics/ec-international-trade-and-capital-flows.md) — CFA L1 R13 comparative advantage; trade-policy welfare-cost taxonomy; BOP identity CA+KA=0

### Batch 3 — Cross-Cutting (1 card, `primary-mwg`)

29. [`.claude/knowledge/02_economics/ec-game-theory-and-strategic-equilibrium.md`](../../knowledge/02_economics/ec-game-theory-and-strategic-equilibrium.md) — MWG Ch.7-9 normal-form + extensive-form; Nash equilibrium; subgame-perfect equilibrium; Bayesian games

## Boundary Discipline (AC-11 + per-02 style guide)

- **Equity valuation / WACC mechanics → 05.** 02 covers the
  production-theory foundation (`r = MPK − δ`); the WACC weighted-
  average composition + CAPM-based cost-of-equity machinery sits
  in 05 (`eq-equity-cost-of-capital-estimation.md`,
  `eq-implied-cost-of-capital-foundations.md`,
  `eq-implied-cost-of-capital-from-market-prices.md`,
  `eq-discount-rate-and-required-return-foundations.md`). The
  02 utility-theory bridge cards cross-link via Repo touchpoints
  but never re-derive WACC.
- **CAPM derivation / SDF asset pricing → 09.** 02 covers the
  vNM expected-utility + Arrow-Pratt machinery underlying any
  rational-portfolio-theory derivation; the CAPM and SDF
  derivations themselves sit in 09 (`pm-capm-and-sml.md`,
  `pm-capital-market-line.md`, `pm-beta-and-factor-exposure.md`,
  `pm-stochastic-discount-factor-intuition.md`). 02 cards
  cross-link via Repo touchpoints but never re-derive CAPM.
- **Behavioral overlays → future-10.** v10 assumes rational
  agents; loss-aversion, mental-accounting, prospect-theory,
  hyperbolic-discounting overlays defer to future-10 Behavioral
  Finance (when authored).
- **Industrial organization beyond perfect competition →
  future-04.** v10 covers monopoly (canonical single-firm) +
  game-theoretic strategic interaction (canonical Nash); deeper
  IO content (Cournot, Bertrand, Stackelberg, repeated-game
  collusion, cartel coordination, auction-theory applications)
  defers to future-04 Corporate Finance.
- **FTPL Cochrane primary anchor → future plan.** The Cochrane
  FTPL source-matrix row is `supporting`; v10 cites Cochrane
  only as supporting depth in `ec-fiscal-policy-and-budget-
  deficits.md` (FTPL subsection). Upgrading the Cochrane row to
  primary requires a matrix-row scope change followed by a per-02
  vocabulary extension (out-of-scope here).
- **Hart+MasColell adaptive strategies → future-10.** Hart+
  MasColell is matrix-`supporting` (cross-listed 02, 10); v10
  Batch 3 cites it as supporting only. v12 Behavioral Finance is
  the natural place for a primary-Hart+MasColell card.
- **Cyclicality-adjustment equity valuation → 05.** 02 covers
  the macro forecasting framework for commodity prices
  (`ec-commodity-price-forecasting`); the equity-valuation
  mechanics that USE that forecast (mid-cycle margin estimation,
  CAPE, normalized-earnings DCF) sit in 05
  (`eq-cyclicality-and-cycle-adjustment.md`). Per resolved DEC-6
  the 05 card cross-references this 02 card rather than carrying
  a deferral placeholder.
- **Financial-sector macro / banking / credit cycles →
  future-06 extension.** v10 macro covers the standard non-
  financial-sector general-equilibrium framework; deeper
  financial-sector macro (banking, financial intermediation,
  Bernanke-Gertler accelerator) is in Romer Ch.10 (excluded
  from `ec-investment-cost-of-capital`'s pp.420-459 span) and
  defers to future-06 extension.
- **Trade-theory graduate extensions → out of v10 scope.**
  Heckscher-Ohlin factor-endowment, Stolper-Samuelson,
  factor-price equalization, New Trade Theory (Krugman
  intra-industry, monopolistic competition), gravity-equation
  empirics defer to future-research.

## Style and rule references

- [`_style_guide.md`](../../knowledge/02_economics/_style_guide.md) — per-02 authoring standard (extends shared); 5 per-02 rules (SYMBOLIC-FORMULAS-ONLY, PROHIBITED-PATTERNS, SOURCE-ROLE-POLICY, BOUNDARY-DISCIPLINE, DIAGRAM-INTERPRETATION)
- [`_dependency_order.md`](../../knowledge/02_economics/_dependency_order.md) — prerequisite DAG (29-card graph; 13 cross-batch + 6 internal Batch 1 + 4 internal Batch 2 edges)
- [`_diagram_primitives.md`](../../knowledge/02_economics/_diagram_primitives.md) — 6 named ASCII primitives (supply-demand-equilibrium, indifference-and-budget, solow-accumulation-steady-state, phillips-curve-inflation-unemployment, aggregate-supply-aggregate-demand, exchange-rate-parity-framework)
- [`_source_role_map.md`](../../knowledge/02_economics/_source_role_map.md) — per-card primary anchor + Source Stance (4 admitted values for 02)
- [`_style_guide_common.md`](../../knowledge/_style_guide_common.md) — shared cross-cutting rules
- [`CLAUDE.md`](../../../CLAUDE.md) Critical Rules 1-7 (no numerical examples, citations required, ASCII diagrams, OK/GOOD-rated PDFs only, EPUB blacklist, no invented proofs, archived scaffolding informs inventory only)

## Source matrix

The authorized 02 sources are recorded in
[`_corpus_planning/05_source_matrix.md`](../../../_corpus_planning/05_source_matrix.md):

- `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf` (audited GOOD; primary anchor for all 12 Batch 0 cards + the 1 Batch 3 cross-cutting card — 13 cards total under `primary-mwg`)
- `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf` (audited GOOD; primary anchor for all 9 Batch 1 cards under `primary-romer`)
- `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` (audited GOOD; primary anchor for 6 of the 7 Batch 2 cards under `primary-cfa`; subcorpora cell extended in v10 Round 0 from `01,03,05,06,07,08,09,17` to `01,02,03,05,06,07,08,09,17`)
- `notes/CFA_note_2.ocr.pdf` (primary anchor for the 1 Batch 2 currency card under `primary-cfa-notes`; subcorpora cell already includes 02 from prior 01 vertical work)
- `02_Economics/Cochrane_Fiscal_Theory_of_the_Price_Level.pdf` (supporting only — cited in `ec-fiscal-policy-and-budget-deficits.md` FTPL subsection)
- `02_Economics/MasColell_General_Equilibrium_and_Game_Theory.pdf` (supporting only — cited in `ec-welfare-theorems.md` and `ec-game-theory-and-strategic-equilibrium.md`)
- `02_Economics/Hart_MasColell_Simple_Adaptive_Strategies_Regret_Matching.pdf` (supporting only — cited in `ec-game-theory-and-strategic-equilibrium.md`; matrix dual-listed `02, 10`)

Because these source-matrix rows include `02` in their `subcorpora`
cells, cards under 02 are authorized to cite them; CITE-012 enforces
this in defense-in-depth. The per-02-subcorpus FM006 branch in both
`scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`
rejects any 02 card whose `Source Stance` is anything other than
one of the 4 admitted values (`primary-cfa`, `primary-mwg`,
`primary-romer`, `primary-cfa-notes`); legacy `theoretical` /
`practitioner` / `mixed`, other-subcorpus `primary-damodaran` /
`primary-penman` / `primary-cochrane` / `primary-pedersen` /
`primary-hull` / etc., and the meta-tag `supporting-only` are
all rejected.

## Cite consulted files

Every reply that draws on the KB ends with a `## Knowledge
Consulted` section listing the cards or raw sources actually
read. If no KB consultation was needed, write `## Knowledge
Consulted` `N/A — task not KB-relevant this round`.
