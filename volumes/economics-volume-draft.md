# CFA Quick-Read — Economics Volume Draft

## About This Volume

This is the assembled draft of the economics volume for the CFA Quick-Read
Series. It is built from the 29 distilled cards under `.claude/knowledge/
02_economics/` per the outline in `volumes/cfa-quick-read-economics-volume-
outline.md`. Every chapter section below corresponds to one card; every
non-heading paragraph carries a `**Source:**` marker or an anchored
relative-path link inheriting transitively from the per-card source
markers below. [Backing card](../.claude/knowledge/02_economics/_chapter_overviews.md#chapter-1-overview).

The volume is organized into four chapters per the dependency-clean batch
structure: Microeconomic Foundations (12 cards anchored on MWG), Macro-
economic Foundations (9 cards anchored on Romer), L1-Core Economics
(7 cards anchored on CFA L1 Vol.2 + CFA Notes Ch.9), and Cross-Cutting
Extensions (1 game-theory card anchored on MWG). [Backing card](../.claude/knowledge/02_economics/_chapter_overviews.md#chapter-1-overview).

## Chapter 1 — Microeconomic Foundations

This chapter develops twelve micro-theory primitives that every subsequent
chapter invokes. The cards span MWG Chapters 1-6, 10-12, 16 covering
consumer theory, production theory, market equilibrium, externalities,
and the welfare theorems, plus the aggregation bridge that connects
individual to representative-agent demand. [Backing card](../.claude/knowledge/02_economics/_chapter_overviews.md#chapter-1-overview).

### 1.1 The Intrinsic Rationality of Consumer Choice

The starting point of modern microeconomic theory is the **preference
relation** `≿` on a set of alternatives `X`. The two rationality axioms —
completeness (any two alternatives can be ranked) and transitivity
(consistent ranking across triples) — make the maximization rule
`C(B) = { x ∈ B : x ≿ y for all y ∈ B }` well-defined as a choice
procedure. **Source:** Mas-Colell et al. (1995) Ch.1 pp.5-12.

A utility function `u: X → R` represents `≿` if `x ≿ y ⇔ u(x) ≥ u(y)`.
For finite or countable `X`, rationality alone guarantees such a `u`
exists; continuous spaces require an additional continuity axiom. Utility
is ordinal: any strictly increasing transformation `v = f(u)` represents
the same preferences. The Weak Axiom of Revealed Preference (WARP)
imposes consistency on observed choice: if `x` is chosen when `y` is
available, then `y` cannot be chosen when `x` is available in another
choice set. **Source:** Mas-Colell et al. (1995) Ch.1 pp.5-16.

### 1.2 Demand from Utility — Walrasian, Hicksian, Slutsky

The **Walrasian (Marshallian) demand** `x(p, w)` solves the consumer's
utility-maximization problem: maximize `u(x)` subject to the budget
constraint `p · x ≤ w` and non-negativity `x ≥ 0`. The dual problem,
**expenditure minimization** (minimize `p · x` subject to `u(x) ≥ u`),
gives the **Hicksian (compensated) demand** `h(p, u)`. **Source:**
Mas-Colell et al. (1995) Ch.3 pp.40-104.

The Slutsky decomposition splits the Marshallian own-price effect into
a substitution effect (always negative for normal goods, holding utility
constant) and an income effect (negative for normal goods, positive for
inferior goods). The decomposition `∂x_i / ∂p_j = ∂h_i / ∂p_j − x_j · (∂x_i
/ ∂w)` is the canonical identity that justifies why elastic-vs-inelastic
classifications hold in the elastic regime where substitution dominates.
**Source:** Mas-Colell et al. (1995) Ch.3 pp.40-104.

### 1.3 Expected Utility Under Uncertainty

Choice under uncertainty extends utility theory by introducing
**lotteries** — probability distributions over outcomes. The von
Neumann-Morgenstern (vNM) expected-utility theorem says a preference
relation over lotteries satisfying the four vNM axioms (completeness,
transitivity, continuity, independence) admits an expected-utility
representation `U(L) = ∑ p_i · u(x_i)` where `u` is the Bernoulli utility
over outcomes. **Source:** Mas-Colell et al. (1995) Ch.6 pp.167-216.

The bridge to portfolio theory and asset pricing is the foundation under
which 09 portfolio-management cards derive the CAPM. The vNM framework's
independence axiom is what gets violated empirically (Allais paradox,
Ellsberg paradox) and is the entry point for the behavioral-finance
extensions deferred to future-10. The 02 card supplies the vNM
foundation; the asset-pricing derivations and the behavioral overlays
sit elsewhere. **Source:** Mas-Colell et al. (1995) Ch.6 pp.167-216.

### 1.4 Risk Aversion — Arrow-Pratt and the Risk Premium

Risk aversion is the property that the agent prefers the certain outcome
`E[x]` to the lottery yielding `x` with the same expectation. The Arrow-
Pratt absolute risk-aversion coefficient `A(c) = −u''(c) / u'(c)`
characterizes the curvature of the Bernoulli utility; the relative risk-
aversion coefficient `R(c) = c · A(c)` rescales it relative to wealth.
**Source:** Mas-Colell et al. (1995) Ch.6 pp.167-216.

The **CRRA family** `u(c) = c^(1-γ) / (1 - γ)` has constant relative risk-
aversion `R(c) = γ`. The **CARA family** `u(c) = -exp(-αc) / α` has
constant absolute risk-aversion `A(c) = α`. For small risks the **risk
premium** is approximately `(1/2) · A(c) · σ²` — the agent is willing to
pay this much to avoid a small fair gamble of variance `σ²`. **Source:**
Mas-Colell et al. (1995) Ch.6 pp.167-216.

### 1.5 Production Functions and the Firm

The production function `Y = F(K, L)` maps capital `K` and labor `L` to
output `Y`. The canonical specifications are **Cobb-Douglas** `Y = A · K^α
· L^(1-α)` (constant elasticity of substitution `σ = 1`), **CES** (CES
general form), **Leontief** `Y = A · min(K/v, L/u)` (`σ = 0`), and
**linear** `Y = A · (K + L)` (`σ = ∞`). **Source:** Mas-Colell et al.
(1995) Ch.5 pp.127-166.

The marginal-product functions `MPK = ∂Y/∂K` and `MPL = ∂Y/∂L` measure
the output response to small changes in each input. Diminishing marginal
products (`∂MPK/∂K < 0` for CRS Cobb-Douglas with `α < 1`) generate the
downward-sloping input demands that underlie market equilibrium. The
returns-to-scale property of the production function (CRS, IRS, or DRS)
drives long-run firm-size determinacy and the existence-of-equilibrium
conditions in general equilibrium. **Source:** Mas-Colell et al. (1995)
Ch.5 pp.127-166.

### 1.6 Firm Profit Maximization

The competitive firm's profit-max problem is the dual of consumer utility-
maximization. Given output price `p` and input prices `(w, r)`, the firm
chooses `(Y, K, L)` to maximize `π = p · Y − w · L − r · K` subject to
the production constraint `Y ≤ F(K, L)`. **Source:** Mas-Colell et al.
(1995) Ch.5 pp.135-152.

**Hotelling's lemma** derives the supply function as the gradient of the
profit function with respect to output price: `∂π* / ∂p = Y*(p, w, r)`.
The envelope argument also gives `∂π* / ∂w = −L*` and `∂π* / ∂r = −K*`.
These derived demand functions characterize the firm's optimal input mix
as a function of factor prices. The comparative-statics result that profit
is convex in output price (Hessian positive-semidefinite by the envelope
argument) justifies the upward-sloping supply curve. **Source:** Mas-Colell
et al. (1995) Ch.5 pp.135-152.

### 1.7 The Rental Rate of Capital — Microeconomic Foundation

The rental rate `r = MPK − δ` derives from the firm's break-even condition
for hiring capital: the firm rents one unit of capital this period at
gross price `R`, uses it to produce `MPK` units of output, and ends with
`(1 − δ)` units of physical capital that can be resold (frictionless
capital market). The break-even condition is `R = MPK`; defining net
rental rate `r = R − δ` gives `r = MPK − δ`. **Source:** Mas-Colell et al.
(1995) Ch.5 pp.135-152.

This identity is the production-theory foundation for the discount rate
used in WACC mechanics in the 05 equity vertical. The 02 card stops at
the microeconomic foundation; downstream cost-of-capital frameworks add
tax adjustments, leverage weighting, and equity-risk-premium machinery
from CAPM. Per AC-11 BOUNDARY-DISCIPLINE, the 02 card cross-links via
Repo touchpoints rather than re-deriving WACC. **Source:** Mas-Colell et
al. (1995) Ch.5 pp.135-152.

### 1.8 Perfect Competition and Walrasian Equilibrium

A **Walrasian (competitive) equilibrium** is a price-allocation pair
`(p*, x*)` such that (a) every consumer maximizes utility subject to the
budget constraint at `p*`, (b) every firm maximizes profit at `p*`,
(c) all markets clear: aggregate demand equals aggregate supply for every
good. Existence requires continuous preferences, non-empty consumption
sets, and standard regularity conditions. **Source:** Mas-Colell et al.
(1995) Ch.10 pp.311-349.

The **First Welfare Theorem** states that every Walrasian equilibrium is
Pareto-efficient: there is no alternative allocation that makes every
consumer at least as well off and at least one consumer strictly better
off. The theorem holds under local nonsatiation; it fails under
externalities, public goods, or non-convexities. The Second Welfare
Theorem provides a partial converse: every Pareto-efficient allocation
can be supported as a Walrasian equilibrium given appropriate lump-sum
transfers and convex preferences. **Source:** Mas-Colell et al. (1995) Ch.10 pp.311-349.

### 1.9 Monopoly Pricing and the Lerner Index

A monopolist facing the entire market demand curve `Q(P)` chooses `(P, Q)`
to maximize profit. The first-order condition is `MR = MC` where marginal
revenue `MR = P · (1 + 1/ε)` with `ε` the demand elasticity. The **Lerner
index** `(P* − MC) / P* = 1 / |ε|` characterizes the markup as the
inverse demand elasticity. **Source:** Mas-Colell et al. (1995) Ch.12
pp.383-410.

The deadweight loss of monopoly is the triangle between the demand curve
and the marginal-cost curve, between the monopoly quantity `Q*` and the
competitive quantity `Q_c`. Under linear demand and constant marginal
cost, this triangle equals `(P* − MC) · (Q_c − Q*) / 2`. The DWL is the
welfare cost the social planner would pay to eliminate the monopolist's
output restriction. **Source:** Mas-Colell et al. (1995) Ch.12 pp.383-410.

### 1.10 Externalities and Public Goods

An **externality** is an uncompensated spillover from one agent's action
to another agent's payoff (e.g., a factory's pollution harming a
neighboring fishery). Under externalities, the First Welfare Theorem
fails: the market equilibrium is not Pareto-efficient because the price
system does not internalize the external cost. The **Pigovian tax** at
rate equal to the marginal external cost restores efficiency. **Source:**
Mas-Colell et al. (1995) Ch.11 pp.350-382.

A **public good** is non-rival (one agent's consumption doesn't reduce
another's) and non-excludable (cannot prevent free-riding). The
**Samuelson condition** for efficient provision is `∑_i MRS_i = MRT` —
the sum of agents' marginal-rates-of-substitution must equal the marginal-
rate-of-transformation. Markets undersupply public goods relative to the
Samuelson condition because each agent free-rides on others' contributions.
The Coase theorem provides an alternative: under low transaction costs and
well-defined property rights, private bargaining can restore efficiency
regardless of the initial allocation. **Source:** Mas-Colell et al. (1995)
Ch.11 pp.350-382.

### 1.11 The First and Second Welfare Theorems

The **First Fundamental Welfare Theorem (FFWT)** states that every
Walrasian equilibrium is Pareto-efficient under local nonsatiation. The
**Second Fundamental Welfare Theorem (SFWT)** provides the converse:
every Pareto-efficient allocation can be supported as a Walrasian
equilibrium given (a) convex preferences, (b) convex production sets, and
(c) appropriate lump-sum transfers. **Source:** Mas-Colell et al. (1995)
Ch.16 pp.545-577.

The welfare theorems are the formal justification for the laissez-faire-
plus-redistribution policy prescription that has dominated normative
economics since Arrow-Debreu. The theorems fail under externalities, public
goods, or non-convexities — each of which motivates a distinct policy-
intervention literature. The information-economics extensions (asymmetric
information, signaling, mechanism design) are out of v10 scope. **Source:**
Mas-Colell et al. (1995) Ch.16 pp.545-577.

### 1.12 Aggregation and the Representative Consumer

The aggregate-demand function `x_agg(p, W)` aggregates individual demand
functions `x_i(p, w_i)` over a population with wealth distribution
`{w_i}`. The MWG aggregation conditions ask: when does the aggregate
behave AS IF a single representative consumer with wealth `W = ∑ w_i`
solves the same utility-maximization problem? The answer: only under
restrictive conditions — the **Gorman polar form** of indirect utility
(parallel-linear Engel curves at fixed prices). **Source:** Mas-Colell
et al. (1995) Ch.4 pp.105-126.

The Gorman conditions are restrictive but the representative-consumer
device is widely used in macro modeling (Solow, Ramsey, RBC, NK) because
the alternative — explicit heterogeneity — is analytically intractable in
most contexts. The cost of the assumption is that aggregate behavior may
not match microeconomic empirics when the Gorman conditions fail.
**Source:** Mas-Colell et al. (1995) Ch.4 pp.105-126.

## Chapter 2 — Macroeconomic Foundations

This chapter builds on the production-theory and utility-theory foundations
of Chapter 1 to develop modern macroeconomic theory across nine Romer-
anchored cards spanning growth theory, business-cycle theory, consumption,
investment, and monetary/fiscal policy. [Backing card](../.claude/knowledge/02_economics/_chapter_overviews.md#chapter-2-overview).

### 2.1 The Solow Growth Model

The Solow model is the simplest dynamic macro framework with capital
accumulation. The economy saves a constant fraction `s` of output and
invests it as new capital; existing capital depreciates at rate `δ`; the
labor force grows at rate `n`. Per effective worker, capital `k̃ = K / (A
· L)` evolves toward the steady state `k̃*` where saving covers break-even
investment. **Source:** Romer (2019) Ch.1 pp.6-49.

The two big results: (i) **conditional convergence** — economies with
similar parameters but different starting capital levels converge to the
same steady state, with poorer economies growing faster on the transition
path; (ii) **the saving rate raises levels but not long-run growth rates**
— a permanent rise in `s` raises `k̃*` and `ỹ*` but leaves the per-capita
growth rate at the exogenous technology rate `g`. The Malthusian model
(pre-Industrial-Revolution baseline) is the population-driven antecedent
of Solow's capital-accumulation framework. **Source:** Romer (2019) Ch.1
pp.6-49.

### 2.2 Ramsey-Cass-Koopmans Optimal Savings

The Ramsey-Cass-Koopmans framework extends Solow by endogenizing savings
via an infinitely-lived representative household. The household maximizes
expected discounted utility over an infinite horizon, with discount rate
`ρ` (time preference) and CRRA utility `u(c) = c^(1-θ) / (1-θ)`.
**Source:** Romer (2019) Ch.2 pp.50-75.

The optimality condition is the **Euler equation** `c̊/c = (1/θ) · (r −
ρ)`: consumption grows when the return on saving exceeds the discount
rate. The **modified golden rule** `r* = ρ + θ · g` pins down the steady-
state interest rate. Saddle-path stability characterizes the dynamics:
the household chooses initial consumption to land on the saddle path,
and any other choice violates the transversality condition. **Source:**
Romer (2019) Ch.2 pp.50-75.

### 2.3 Endogenous Growth and Convergence

Endogenous growth theory relaxes Solow's exogenous-technology assumption.
The **AK model** `Y = A · K` (no diminishing returns) produces constant
growth `K̇ / K = sA − δ` that depends on the saving rate; the cost of the
assumption is that capital must include human capital and other
intangibles to be empirically plausible (the "broad capital" defense).
**Source:** Romer (2019) Ch.3 pp.99-149.

The **Romer-Lucas R&D model** derives long-run growth from the equilibrium
allocation of labor between final-goods production and R&D. Knowledge
accumulation `Ȧ / A = δ_A · L_A^γ · A^(θ-1)` admits a steady-state growth
rate when `θ < 1` (the "fishing-out" effect). The empirical literature
distinguishes **absolute convergence** (poor countries grow faster
regardless of fundamentals) from **conditional convergence** (poor
countries grow faster only conditional on fundamentals); broad samples
show conditional convergence at the often-cited "two-percent-per-year"
rate. **Source:** Romer (2019) Ch.3-4 pp.99-187.

### 2.4 Real Business Cycle Theory

The Real Business Cycle (RBC) framework explains short-run output
fluctuations as the equilibrium response of an otherwise-Ramsey economy
to stochastic productivity shocks. Households optimally reallocate labor
across time (intertemporal substitution) in response to temporary
productivity shocks. The cycle is a real-equilibrium phenomenon, not a
market failure — prices are flexible, markets clear, the economy is
always Pareto-efficient. **Source:** Romer (2019) Ch.5 pp.188-237.

The central RBC claim — that observed cycles are efficient equilibrium
responses to real shocks — is the methodological opposite of the
Keynesian / NK view that nominal rigidities make cycles inefficient. The
empirical critique is that productivity shocks alone cannot account for
the magnitude of cycles (Solow residuals are too small) and that the
model has trouble matching the cross-correlation between hours worked
and productivity. **Source:** Romer (2019) Ch.5 pp.188-237.

### 2.5 Nominal Rigidity and the New Keynesian Framework

The New Keynesian framework extends RBC with **sticky prices** via Calvo
pricing: each firm has a constant probability `1 − θ` of resetting its
price each period. The aggregation yields the **NK Phillips curve** `π_t
= β · E_t[π_{t+1}] + κ · ỹ_t` linking inflation to the output gap.
Inflation is forward-looking (depends on expected future inflation), in
contrast to the backward-looking accelerationist Phillips curve.
**Source:** Romer (2019) Ch.6-7 pp.238-367.

The three-equation NK system (dynamic IS + NK Phillips curve + Taylor
rule) is the modern macro workhorse. Under flexible prices, monetary
policy is neutral; under Calvo sticky prices, monetary policy has
temporary real effects until enough firms reset their prices to absorb
the nominal demand into inflation. This is the modern micro-foundation
for "monetary policy matters in the short run; prices are flexible in
the long run." **Source:** Romer (2019) Ch.6-7 pp.238-367.

### 2.6 Permanent Income Hypothesis and Consumption Under Uncertainty

The Permanent Income Hypothesis says rational consumers smooth consumption
over a long horizon by responding only to permanent changes in expected
lifetime income, ignoring transitory shocks. Under quadratic utility and
rational expectations, this implies **Hall's random walk result**:
consumption changes are unpredictable from any information dated `t` or
earlier. **Source:** Romer (2019) Ch.8 pp.368-419.

The empirical **excess-sensitivity puzzle** is that consumption *does*
respond to predictable income changes (against PIH); the **excess-
smoothness puzzle** is that the consumption response to large permanent
innovations is smaller than PIH predicts. The leading explanations are
liquidity constraints, myopia / hyperbolic discounting (behavioral), and
the Carroll-Deaton buffer-stock-saving extension. **Source:** Romer (2019)
Ch.8 pp.368-419.

### 2.7 Investment with Adjustment Costs and Tobin's q

The neoclassical investment theory introduces **adjustment costs**: the
firm pays a quadratic cost to install new capital quickly, so it cannot
jump immediately to the desired level. The optimal investment rate
equates the marginal value of installed capital (shadow price `q`) to
the marginal installation cost. At `q = 1` the long-run equilibrium pins
down the steady-state capital stock. **Source:** Romer (2019) Ch.9 pp.420-
459.

**Tobin's q** — the ratio of the firm's market value to the replacement
cost of its capital — is the modern foundation for empirical investment
regressions. Hayashi's theorem proves average q equals marginal q under
CRS + perfect competition. The user cost of capital `r + δ − π̇_K / P_K`
is the threshold rental rate at which firms hold capital. **Source:**
Romer (2019) Ch.9 pp.420-459.

### 2.8 Monetary Policy and Inflation

Modern central banks set nominal rates in response to inflation and the
output gap — the **Taylor rule** `i_t = ρ + φ_π · π_t + φ_y · ỹ_t`. The
**Taylor principle** (`φ_π > 1`) ensures real rates rise when inflation
rises, stabilizing inflation in the NK framework. **Source:** Romer (2019)
Ch.12 pp.578-659.

The **zero lower bound (ZLB)** constrains conventional monetary policy
when the desired Taylor-rule rate is negative, motivating unconventional
tools (QE, forward guidance, yield-curve control). The Eggertsson-Krugman
analysis shows fiscal policy becomes the active stabilization tool at the
ZLB. The **Barro-Gordon dynamic-inconsistency analysis** is the canonical
argument for rule-based vs discretionary policy: under discretion, a
positively-biased inflation emerges; under commitment (or a rule), no
bias. The modern resolution is conservative central-banking. **Source:**
Romer (2019) Ch.12 pp.578-659.

### 2.9 Fiscal Policy and Budget Deficits

The government **intertemporal budget constraint** says the present value
of future primary surpluses must equal current debt outstanding. Debt
sustainability is governed by `ḋ_t = (r − γ) · d_t − σ_t` where `d_t = B
/ Y` and `σ_t = s / Y`. Debt-to-GDP is stable if the primary surplus covers
the interest-rate-vs-growth wedge. **Source:** Romer (2019) Ch.13 pp.660-
708.

**Ricardian equivalence** (Barro 1974) states that under Ramsey households
with lump-sum taxes and perfect capital markets, tax timing is irrelevant
for aggregate consumption. The household internalizes the IBC: a bond-
financed tax cut today implies higher taxes later with equal present
value, so consumption does not respond. The result fails under finite
horizons, distortionary taxes, or liquidity constraints. The **fiscal
multiplier** is empirically below one in normal times and rises at the
ZLB. The **Fiscal Theory of the Price Level (FTPL)** — Cochrane supporting
depth — is an alternative regime in which the price level adjusts to make
the real value of nominal debt equal to expected future surpluses.
**Source:** Romer (2019) Ch.13 pp.660-708.

## Chapter 3 — L1-Core Economics

This chapter re-teaches the Chapter 1-2 foundations at CFA L1 exam depth
across seven L1-flavored mechanics cards. [Backing card](../.claude/knowledge/02_economics/_chapter_overviews.md#chapter-3-overview).

### 3.1 Elasticity and Demand Curves

Elasticity measures the responsiveness of one quantity to another in
unit-free percentage terms. The **price elasticity of demand** `ε_p =
(% ΔQ) / (% ΔP)` answers: when price rises by one percent, by how many
percent does quantity demanded fall? Because both numerator and
denominator are percent changes, the elasticity is unit-free — it compares
quantities and prices in different units on a common scale. **Source:**
CFA Institute (2022) Vol.2 pp.3-61.

The **total-revenue test** is the standard L1 exam check: if demand is
elastic (`|ε_p| > 1`), a price increase reduces total revenue; if
inelastic (`|ε_p| < 1`), a price increase raises total revenue; at unit
elasticity total revenue is locally maximized. The determinants of
elasticity (availability of substitutes, share of income spent, time
horizon) drive the directional reasoning the L1 exam tests. **Source:**
CFA Institute (2022) Vol.2 pp.3-61.

### 3.2 Aggregate Supply and Demand Mechanics

The CFA L1 AS-AD framework is the standard lens for short-run macro-
economic equilibrium. The downward-sloping AD curve reflects three effects
(wealth, interest-rate, exchange-rate); the upward-sloping SRAS reflects
sticky wages; the vertical LRAS at potential output `Y*` reflects long-
run wage flexibility. Short-run equilibrium is AD ∩ SRAS; long-run
equilibrium adds the constraint `Y = Y*`. **Source:** CFA Institute (2022)
Vol.2 pp.143-197.

The two inflation taxonomies the L1 exam tests are **demand-pull
inflation** (AD shifts right; both `P` and `Y` rise short-run; long-run
only `P` rises) and **cost-push inflation** (SRAS shifts left; `P` rises
and `Y` falls — stagflation; long-run wages adjust). The framework is
mechanical and the exam tests directional reasoning rather than numerical
computation. **Source:** CFA Institute (2022) Vol.2 pp.143-197.

### 3.3 Business Cycles and Output Gaps

The CFA L1 business-cycle framework identifies four canonical phases
(expansion, peak, contraction/recession, trough) and trains students to
recognize which macro variables lead, coincide with, or lag the cycle.
Leading indicators (new orders, building permits, stock returns, term
spread) turn before turning points; coincident indicators (industrial
production, employment, real personal income) turn with them; lagging
indicators (unemployment rate, CPI inflation, prime rate) turn after.
**Source:** CFA Institute (2022) Vol.2 pp.199-241.

The **output gap** `(Y − Y*) / Y*` is the single-number cyclical
diagnostic. Estimation is operationally hard because `Y*` is unobservable
— constructed from production-function decompositions, statistical
filters (HP, band-pass), or judgmental central-bank estimates. **Okun's
law** is the stylized empirical relationship between output-gap movements
and the unemployment-rate deviation from NAIRU. **Source:** CFA Institute
(2022) Vol.2 pp.199-241.

### 3.4 Monetary and Fiscal Policy Mechanics

The CFA L1 R12 monetary-policy framework identifies five transmission
channels: interest-rate (`Δr → ΔI, ΔC`), exchange-rate (`Δr → ΔFX → ΔNX`),
asset-price (`Δr → Δwealth → ΔC`), credit (bank-balance-sheet effects),
and expectations (forward guidance). The L1 exam tests channel
identification (which channel dominates in a given context) rather than
quantitative comparison. **Source:** CFA Institute (2022) Vol.2 pp.243-
341.

The **fiscal multiplier** closed-form is `dY / dG = 1 / (1 − MPC · (1 −
t))` in the simple Keynesian-cross model. Open-economy import leakage,
monetary-policy offset, and Ricardian equivalence each reduce the
multiplier; ZLB + sticky prices can push it above one. Monetary policy
has shorter outside lags than fiscal policy's inside lag (legislative
delay), motivating monetary policy as the first-line stabilization tool.
The policy-mix taxonomy (recession + low inflation → both expansionary;
overheating + high inflation → both contractionary; ZLB → fiscal
dominates) frames every policy-design discussion. **Source:** CFA
Institute (2022) Vol.2 pp.243-341.

### 3.5 Currency Exchange Rates and the Parity Framework

The CFA Notes Ch.9 collapses FX content into a single unified card. A
currency exchange rate `S(A/B)` is the relative price of one currency in
terms of another; the spot market has a bid-offer spread (dealer's
inventory + processing + markup); the forward market trades currency at
a future date. **Source:** CFA Notes Ch.9 pp.90-94.

The three canonical parity conditions: **CIRP** `F(A/B) / S(A/B) ≈ 1 +
(r_A − r_B) · T` holds exactly under arbitrage (riskless arbitrage
prevents deviation); **absolute PPP** `S(A/B) = P_A / P_B` and **relative
PPP** `(S2 − S1) / S1 = π_A − π_B` hold only as long-run statistical
regularities. The **Mundell-Fleming framework** characterizes how
monetary and fiscal policy work under fixed-vs-flexible FX regimes with
perfect-vs-imperfect capital mobility, leading to the **impossible
trinity**: at most two of {fixed FX, free capital mobility, independent
monetary policy} can hold simultaneously. **Source:** CFA Notes Ch.9
pp.90-94.

### 3.6 Commodity Price Forecasting

Commodity prices are driven by the interplay of cyclical demand (global
growth, business-cycle phase) and supply (production capacity, geopolitical
disruption, weather). The CFA L1 commodity-forecasting framework structures
the forecast around three lenses: macroeconomic cycle context, AS-AD
shifts, and commodity-specific factors. **Source:** CFA Institute (2022)
Vol.2 pp.143-197.

The business-cycle-to-commodity mapping: expansion/peak → growth-sensitive
commodities (industrial metals, energy) outperform; contraction →
defensive commodities (gold as safe haven) outperform; trough → rebound
in growth-sensitive commodities ahead of confirmed recovery. The framework
bridges to the 05 equity vertical's cycle-adjustment methodology
[`eq-cyclicality-and-cycle-adjustment`](../.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md) for valuing cyclical equities; per resolved DEC-6 this card closes
the prior `future-02 Economics` deferral in that 05 card. **Source:** CFA
Institute (2022) Vol.2 pp.143-197.

### 3.7 International Trade and Capital Flows

The CFA L1 R13 framework develops three core ideas: **comparative
advantage** (a country gains from trade by specializing in the good with
the lowest opportunity cost, even if absolutely worse at everything);
**trade-policy welfare costs** (tariffs / quotas / VERs / subsidies /
embargoes each create deadweight loss); **balance-of-payments accounting**
(CA + KA = 0 modulo statistical discrepancy). **Source:** CFA Institute
(2022) Vol.2 pp.343-441.

The Ricardian comparative-advantage condition `a_LX / a_LY < b_LX / b_LY`
is weaker than absolute advantage; the gains-from-trade theorem shows
that free trade weakly Pareto-dominates autarky for both countries. The
trade-policy taxonomy distinguishes the price/quantity equivalence of
tariffs and quotas from their welfare-impact differences (tariff revenue
to government vs quota rent to license holders). The BOP-identity
consequence is that a persistent CA deficit must be financed by a matching
KA surplus, structurally driven by national-saving-vs-investment
imbalances `CA = S − I`. **Source:** CFA Institute (2022) Vol.2 pp.343-
441.

## Chapter 4 — Cross-Cutting Extensions

This closing chapter develops the cross-cutting game-theoretic foundation
that underlies strategic interaction in microeconomics, macroeconomics,
and behavioral domains. [Backing card](../.claude/knowledge/02_economics/_chapter_overviews.md#chapter-4-overview).

### 4.1 Game Theory and Strategic Equilibrium

Game theory studies strategic interaction between rational agents whose
payoffs depend on each other's choices. The canonical solution concept is
the **Nash equilibrium (NE)**: a strategy profile where each player's
strategy is a best response to the others' strategies, so no player has
incentive to unilaterally deviate. Nash's (1950) existence theorem
guarantees that every finite game has at least one mixed-strategy NE,
making it the workhorse solution for all of modern microeconomics, IO,
mechanism design, and contract theory. **Source:** Mas-Colell et al.
(1995) Ch.7-8 pp.219-280.

The **subgame-perfect equilibrium (SPE)** refines NE for extensive-form
games by requiring the strategy profile to be a Nash equilibrium in every
subgame. This rules out non-credible threats. Solved by backward induction
for games of perfect information. The **Bayesian-game extension** handles
incomplete information via Bayesian Nash equilibrium; the extensive-form
generalization is perfect Bayesian equilibrium. Hart-MasColell adaptive
strategies (regret matching, level-k thinking) sit at the bridge to
future-10 Behavioral Finance. **Source:** Mas-Colell et al. (1995) Ch.9
pp.282-306.
