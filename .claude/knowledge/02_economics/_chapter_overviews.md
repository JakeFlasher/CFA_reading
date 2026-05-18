<!-- CHAPTER_OVERVIEW_MAP_V1
{
  "schema_version": 1,
  "subcorpus": "02_economics",
  "chapters": [
    {"n": 1, "title": "Microeconomic Foundations", "cards": [
      "ec-consumer-preference-and-choice",
      "ec-consumer-utility-and-demand",
      "ec-utility-and-choice-under-uncertainty",
      "ec-risk-aversion-utility-derivation",
      "ec-production-functions-and-firm",
      "ec-firm-profit-maximization",
      "ec-rental-rate-of-capital-microeconomic-foundation",
      "ec-perfect-competition-equilibrium",
      "ec-monopoly-pricing",
      "ec-externalities-and-public-goods",
      "ec-welfare-theorems",
      "ec-aggregate-demand-representative-consumer"
    ]},
    {"n": 2, "title": "Macroeconomic Foundations", "cards": [
      "ec-solow-growth-model",
      "ec-ramsey-cass-koopmans-savings",
      "ec-endogenous-growth-and-convergence",
      "ec-real-business-cycle-theory",
      "ec-nominal-rigidity-and-NK-monetary",
      "ec-permanent-income-consumption",
      "ec-investment-cost-of-capital",
      "ec-monetary-policy-and-inflation",
      "ec-fiscal-policy-and-budget-deficits"
    ]},
    {"n": 3, "title": "L1-Core Economics", "cards": [
      "ec-elasticity-and-demand-curves",
      "ec-aggregate-supply-demand-mechanics",
      "ec-business-cycles-and-output-gaps",
      "ec-monetary-fiscal-policy-mechanics-l1",
      "ec-currency-exchange-rates-and-parity",
      "ec-commodity-price-forecasting",
      "ec-international-trade-and-capital-flows"
    ]},
    {"n": 4, "title": "Cross-Cutting Extensions", "cards": [
      "ec-game-theory-and-strategic-equilibrium"
    ]}
  ],
  "preface_cards": ["ec-consumer-preference-and-choice"],
  "closing_cards": ["ec-game-theory-and-strategic-equilibrium"],
  "out_of_scope": [],
  "allow_duplicate_card_coverage": false
}
-->

# Subcorpus 02 — Chapter Overviews (Volume Backing Index)

This auxiliary file provides chapter-level backing index entries for the
economics volume draft at `volumes/economics-volume-draft.md`. Each chapter
overview enumerates the chapter's cards with their primary anchor sources,
so a chapter-lead paragraph in the volume that previews multiple cards can
cite this file via `[Backing card](_chapter_overviews.md#chapter-N-overview)`
and transitively inherit the per-card source markers below.

The file is auxiliary (filename starts with `_`) and is not a deliverable
card; the card linter skips it. The volume citation checker accepts
anchored backing-card links to it because each chapter section below
contains `**Source:**` markers in its body. Each chapter section
explicitly names every backing card by its `ec-*` basename so that the
per-card-coverage check (TRANS-001) finds the expected basename in a
sourced paragraph.

The machine-readable explicit chapter→card mapping at the top of this
file (the `CHAPTER_OVERVIEW_MAP_V1` HTML comment block) is the canonical
source of truth for which cards belong to which chapter — consumed by
`scripts/kb/build_html_volumes.py` to render the interactive HTML book.
The 02 volume's chapters are dependency-ordered with no card duplication
across chapters, so `allow_duplicate_card_coverage: false`.

## Chapter 1 Overview

The Microeconomic Foundations chapter develops twelve micro-theory
primitives that the rest of the volume invokes.

The `ec-consumer-preference-and-choice` material introduces the rationality
axioms — completeness and transitivity — that make the maximization rule
well-defined as a choice procedure. The utility representation `u: X → R`
exists for rational preferences on countable spaces; continuous spaces
require an additional continuity axiom. **Source:** Mas-Colell et al.
(1995) Ch.1 pp.5-12.

The `ec-consumer-utility-and-demand` material derives the Walrasian
(Marshallian) demand from utility maximization subject to the budget
constraint; the Hicksian (compensated) demand from the dual expenditure-
minimization problem; the Slutsky decomposition of an own-price effect
into a substitution effect (always negative for normal goods) and an
income effect (sign depends on whether the good is normal or inferior).
**Source:** Mas-Colell et al. (1995) Ch.2-3 pp.17-104.

The `ec-utility-and-choice-under-uncertainty` material develops the von
Neumann-Morgenstern (vNM) expected-utility theorem: a preference relation
over lotteries satisfying the four vNM axioms admits an expected-utility
representation `U(L) = Σ p_i · u(x_i)`. This is the foundation under which
the 09 portfolio-management vertical derives the CAPM. **Source:** Mas-
Colell et al. (1995) Ch.6 pp.167-216.

The `ec-risk-aversion-utility-derivation` material defines the Arrow-Pratt
absolute risk-aversion coefficient, the relative risk-aversion
coefficient, distinguishes CRRA from CARA utility families, and derives
the risk premium as approximately `(1/2) · A(c) · σ²` for small risks.
**Source:** Mas-Colell et al. (1995) Ch.6 pp.167-216.

The `ec-production-functions-and-firm` material introduces `Y = F(K, L)`
with constant-returns-to-scale or decreasing-returns-to-scale
specifications, the canonical Cobb-Douglas, CES, Leontief, and linear
limit cases. The marginal-product functions characterize input demand.
**Source:** Mas-Colell et al. (1995) Ch.5 pp.127-166.

The `ec-firm-profit-maximization` material frames the competitive firm's
profit-max problem as the dual of consumer utility-maximization;
Hotelling's lemma derives the supply function as the gradient of the
profit function with respect to output price; the comparative-statics
result that profit is convex in price gives the standard supply-curve-
slopes-upward result. **Source:** Mas-Colell et al. (1995) Ch.5 pp.135-152.

The `ec-rental-rate-of-capital-microeconomic-foundation` material derives
the rental rate from the firm's break-even condition for hiring capital.
This identity is the production-theory analog of the discount rate used in
WACC mechanics (deferred to 05 equity vertical per AC-11 BOUNDARY-
DISCIPLINE; the 02 card stops at the microeconomic foundation).
**Source:** Mas-Colell et al. (1995) Ch.5 pp.135-152.

The `ec-perfect-competition-equilibrium` material defines Walrasian
equilibrium as the price-quantity pair where supply equals demand under
price-taker behavior on both sides; the First Welfare Theorem states that
any Walrasian equilibrium is Pareto-efficient under nonsatiation + no
externalities. **Source:** Mas-Colell et al. (1995) Ch.10 pp.311-349.

The `ec-monopoly-pricing` material derives the optimality condition `MR =
MC` for a single firm facing the entire market demand; the Lerner index
characterizes the markup as the inverse demand elasticity; the deadweight-
loss triangle measures the welfare cost of monopoly relative to the
competitive benchmark. **Source:** Mas-Colell et al. (1995) Ch.12 pp.383-
410.

The `ec-externalities-and-public-goods` material frames externalities and
public goods as market-failure classes where the First Welfare Theorem
assumptions break; develops the Pigovian tax remedy and the Samuelson
public-goods provision condition; notes the Coase-theorem private-
bargaining alternative under low transaction costs. **Source:** Mas-Colell
et al. (1995) Ch.11 pp.350-382.

The `ec-welfare-theorems` material states the First and Second
Fundamental Welfare Theorems and characterizes Pareto efficiency.
**Source:** Mas-Colell et al. (1995) Ch.16 pp.545-577.

The `ec-aggregate-demand-representative-consumer` material develops the
MWG aggregation conditions (Gorman polar form) under which individual
demand functions aggregate to a well-defined aggregate-demand function.
This bridge connects the micro foundations of Chapter 1 to the macro
framework of Chapter 2. **Source:** Mas-Colell et al. (1995) Ch.4 pp.105-
126.

## Chapter 2 Overview

The Macroeconomic Foundations chapter develops nine macro-theory
primitives anchored on Romer's Advanced Macroeconomics.

The `ec-solow-growth-model` material introduces the workhorse aggregate
framework: capital accumulation per effective worker; the steady state;
the golden-rule saving rate; the central result that the saving rate
raises levels but not the long-run per-capita growth rate. The Malthusian
historical contrast clarifies why Solow's per-capita-output framework is
the modern lens. **Source:** Romer (2019) Ch.1 pp.6-49.

The `ec-ramsey-cass-koopmans-savings` material extends Solow by
endogenizing savings via an infinitely-lived representative household
maximizing intertemporal utility. The consumption Euler equation is the
optimality condition; the modified golden rule pins down the steady-state
interest rate; saddle-path stability characterizes the dynamics.
**Source:** Romer (2019) Ch.2 pp.50-75.

The `ec-endogenous-growth-and-convergence` material relaxes Solow's
exogenous-technology assumption to model long-run per-capita growth as
endogenous. The AK model produces constant growth by eliminating
diminishing returns; the Romer-Lucas R&D model derives growth from the
labor allocation between final-goods production and R&D. The absolute-vs-
conditional convergence distinction is the central debate of cross-
country growth empirics. **Source:** Romer (2019) Ch.3-4 pp.99-187.

The `ec-real-business-cycle-theory` material develops the RBC framework
as the equilibrium response of a Ramsey-style economy to stochastic
productivity shocks. The stochastic Euler equation and the intratemporal
labor-leisure FOC characterize household behavior; the central claim is
that observed cycles are efficient equilibrium responses to real shocks.
**Source:** Romer (2019) Ch.5 pp.188-237.

The `ec-nominal-rigidity-and-NK-monetary` material extends RBC with
sticky prices (Calvo pricing) to derive the New Keynesian Phillips curve.
The three-equation NK system (dynamic IS + NK Phillips curve + Taylor
rule) is the modern macro workhorse for analyzing monetary policy.
**Source:** Romer (2019) Ch.6-7 pp.238-367.

The `ec-permanent-income-consumption` material develops the PIH: rational
consumers smooth consumption by responding only to permanent income
changes. Hall's random walk result follows from quadratic utility plus
rational expectations. The empirical excess-sensitivity and excess-
smoothness puzzles motivate buffer-stock-savings and liquidity-
constraint extensions. **Source:** Romer (2019) Ch.8 pp.368-419.

The `ec-investment-cost-of-capital` material develops Tobin's q theory of
investment with adjustment costs. The FOC makes investment a linear
function of q; the user cost of capital is the threshold rental rate.
Hayashi's theorem links empirically-observable average q to the marginal
q the FOC requires. **Source:** Romer (2019) Ch.9 pp.420-459.

The `ec-monetary-policy-and-inflation` material characterizes Taylor-rule
design in the NK environment: the Taylor principle ensures unique stable
equilibrium; the zero lower bound constrains conventional monetary policy
and motivates unconventional tools; the Barro-Gordon dynamic-inconsistency
analysis motivates central-bank independence as a commitment device.
**Source:** Romer (2019) Ch.12 pp.578-659.

The `ec-fiscal-policy-and-budget-deficits` material develops the
government intertemporal budget constraint and debt-sustainability
dynamics; the Ricardian-equivalence theorem under Ramsey households; the
fiscal-multiplier framework; and the FTPL alternative (supporting depth).
**Source:** Romer (2019) Ch.13 pp.660-708.

## Chapter 3 Overview

The L1-Core Economics chapter re-teaches the Chapter 1-2 foundations at
CFA L1 exam depth across seven L1-flavored mechanics cards.

The `ec-elasticity-and-demand-curves` material introduces the CFA L1 R8
elasticity vocabulary: price elasticity, income elasticity, and cross-
price elasticity, plus the slope-vs-elasticity distinction and the total-
revenue test. The determinants of elasticity drive the directional
reasoning the L1 exam tests. **Source:** CFA Institute (2022) Vol.2
pp.3-61.

The `ec-aggregate-supply-demand-mechanics` material introduces the CFA L1
R10 AS-AD framework: the downward-sloping AD curve, the upward-sloping
SRAS curve, the vertical LRAS curve at potential output; the demand-pull-
vs-cost-push inflation taxonomy as shifts of AD vs SRAS; the long-run
adjustment dynamics that return output to potential while permanently
shifting the price level. **Source:** CFA Institute (2022) Vol.2 pp.143-
197.

The `ec-business-cycles-and-output-gaps` material introduces the CFA L1
R11 business-cycle framework: the four canonical phases, the leading/
coincident/lagging-indicator taxonomy, the output-gap diagnostic, and
Okun's law. The output-gap estimation challenge is highlighted.
**Source:** CFA Institute (2022) Vol.2 pp.199-241.

The `ec-monetary-fiscal-policy-mechanics-l1` material introduces the CFA
L1 R12 policy framework: the monetary-transmission channels; the fiscal
multiplier closed-form; the policy-mix taxonomy by shock source and
constraint regime; the policy limits (ZLB, crowding out, time
inconsistency, political-economy frictions). **Source:** CFA Institute
(2022) Vol.2 pp.243-341.

The `ec-currency-exchange-rates-and-parity` material collapses the CFA
personal notes Chapter 9 into a single unified card covering FX
exchange-rate mechanics, the three canonical parity conditions (CIRP,
absolute PPP, relative PPP), capital-flow effects on FX, the Mundell-
Fleming framework, and the impossible-trinity policy constraint.
**Source:** CFA Notes Ch.9 pp.90-94.

The `ec-commodity-price-forecasting` material (per resolved DEC-6) builds
a CFA L1-aligned commodity-forecasting framework integrating business-
cycle context, AS-AD shifts, and commodity-specific factors; bridges to
the 05 equity cycle-adjustment methodology for valuing cyclical equities;
closes the prior `future-02 Economics` deferral in the 05 equity card.
**Source:** CFA Institute (2022) Vol.2 pp.143-197.

The `ec-international-trade-and-capital-flows` material introduces the CFA
L1 R13 international-trade framework: the Ricardian comparative-advantage
argument; the trade-policy welfare-cost taxonomy (tariffs, quotas, VERs,
subsidies, embargoes); the balance-of-payments accounting identity CA + KA
= zero modulo statistical discrepancy. **Source:** CFA Institute (2022)
Vol.2 pp.343-441.

## Chapter 4 Overview

The Cross-Cutting Extensions chapter develops the canonical game-theory
foundation that underlies strategic interaction across micro, macro, and
behavioral domains.

The `ec-game-theory-and-strategic-equilibrium` material introduces the
MWG Ch.7-9 framework: normal-form and extensive-form game representations;
the Nash equilibrium as the canonical solution; the existence theorem
that every finite game has at least one mixed-strategy NE; the subgame-
perfect equilibrium refinement for extensive-form games via backward
induction; the Bayesian-Nash and perfect-Bayesian-equilibrium extensions
for games with private information. Hart-MasColell adaptive-strategies
content is supporting only (per resolved DEC-3). **Source:** Mas-Colell
et al. (1995) Ch.7-9 pp.219-306.
