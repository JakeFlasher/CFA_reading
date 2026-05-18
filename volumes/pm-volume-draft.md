# Portfolio Management & Asset Pricing — Quick-Read Volume

## Preface

This volume distills the portfolio-management-and-asset-pricing
surface that a CFA Level 1 candidate working on practitioner-aligned
investor-process fluency wants in one place. The synthesis reads in
six chapters: portfolio anatomy and risk-return foundations,
mean-variance geometry through CAPM and SML, factor models and
multifactor pricing, the IPS-driven allocation process, active vs
passive in light of market efficiency, and the performance-and-
anomaly closing surface. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.405-441.

The taste mirrors the convertible-bonds, fixed-income, and
derivatives volumes: intuition first, mathematically rigorous
second. We give the CAPM expected-return-beta equation, the linear
multifactor pricing identity, the basic SDF pricing equation, and
the portfolio-variance covariance form as named results; we do not
work numerical examples or invent proofs the sources do not state.
**Source:** Cochrane (2005) pp.3-31.

Every claim in this volume is anchored on one of three sources
authorized for subcorpus 09 by the matrix at
`_corpus_planning/05_source_matrix.md`: CFA L1 Vol.6 Readings 48-51
(the L1-process surface and the asset-pricing-theory anchor on
which CAPM, SML, and the efficient-frontier geometry sit), Cochrane
*Asset Pricing* (the multifactor and SDF extension anchor; primary
only on extension cards declaring `CFA Relevance: extension`), and
Pedersen *Efficiently Inefficient* (the active-management /
market-efficiency extension anchor; primary only on extension
cards). The wealth-IPS detail boundary stays in future-13 per
DEC-12 RESOLVED, attribution / GIPS in future-15, equity-factor
implementation in future-05, and behavioral overlays in future-10
— when this volume references those topics it cross-links rather
than duplicating. **Source:** Pedersen (2015) pp.3-7.

The reader who is fluent in CFA L1 fixed-income / derivatives
material will recognize that the portfolio-management surface
inherits the same mathematical primitives — discounting, expected
value under a measure, no-arbitrage replication — and re-uses them
on the cross-section of risky assets rather than on a single
instrument's cashflows. The CAPM tangency portfolio is the asset-
pricing analog of the no-arbitrage forward price; the SDF is the
discount-factor analog of the risk-free zero-coupon bond; the
multifactor pricing identity generalizes the single-state
contingent-claim valuation to the cross-section of correlated risky
assets. **Source:** Cochrane (2005) pp.3-31.

The volume's structure also honors the boundary discipline: every
chapter notes where the L1 surface ends and the deeper subject
matter belongs to a different vertical. Chapter 1 stops at
mean-variance vocabulary; the higher-moment risk machinery (VaR,
expected shortfall, tail dependence) lives in subcorpus 11
(closed via v11; see `.claude/knowledge/11_risk_management/`). Chapter
2 stops at the single-factor SML; the multifactor pricing
derivation lives in Chapter 3 (Cochrane extension). Chapter 3 stops
at multifactor-pricing intuition; security-level Fama-French
implementation belongs to future-05. Chapter 4 stops at the
L1-process IPS surface; private-wealth lifecycle and institutional-
mandate templates belong to future-13. Chapter 5 stops at the
efficiency-vs-active-vs-passive choice rule; Pedersen-style
fundamental-law-of-active-management depth and behavioral
explanations live in the AC-42 extension cards and future-10.
Chapter 6 stops at performance-ratio definitions and active-risk
vocabulary; Brinson attribution and GIPS compliance belong to
future-15. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.405-441.

Each chapter section below names a backing card under
`.claude/knowledge/09_portfolio_management_and_asset_pricing/`; the
section's text inherits that card's primary-source anchor and the
mathematical reasoning lives in the card's `## Mathematical
Reasoning` section. The volume draft therefore reads as a guided
narrative through the 24-card surface, leaving the per-card detail
to the cards themselves and the deeper work to the cited primary
sources. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.442-475.

## Chapter 1 — Portfolio Anatomy and Risk-Return Foundations

This first chapter assembles the vocabulary needed to discuss
portfolios mathematically: weights, returns, risk measures,
covariance, and the diversification benefit that pairwise
correlations below `1` produce. The three sections are sequential
— each builds on the prior — and together produce the algebraic
machinery that mean-variance optimization in Chapter 2 takes as its
starting point; the systematic / idiosyncratic decomposition that
the diversification argument hints at is developed in §2.5 once
beta has been introduced. The L1 framing keeps the discussion at
the level of moments (mean, variance, covariance) and treats
higher-moment considerations (skewness, kurtosis, tail dependence)
as cross-vertical links to subcorpus 11 (closed via v11; see
`.claude/knowledge/11_risk_management/`). **Source:** CFA L1
Curriculum (2022) Vol.6/pp.405-441.

### 1.1 The Portfolio Perspective

A portfolio is a single decision unit — a basket of holdings that
the investor evaluates together rather than security by security.
The portfolio perspective shifts attention from any one asset's
return distribution to the joint distribution of the basket, where
co-movements between holdings determine aggregate risk. **Source:**
CFA L1 Curriculum (2022) Vol.6/pp.405-441.

The portfolio's expected return is the weighted average of
constituent expected returns by linearity of expectation; the
portfolio's variance is NOT a weighted average — it depends on
covariances among the holdings. When pairwise covariances are
non-positive or correlations strictly less than `1`, portfolio
variance falls below the weighted-average variance, which is the
algebraic core of the diversification benefit. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-perspective.md#mathematical-reasoning)

The portfolio-management process is the cyclical sequence: planning
(client analysis, IPS authoring), execution (asset allocation,
security selection, trade implementation), and feedback (performance
measurement, rebalancing, IPS revision). Each step constrains the
next; the IPS sets the boundary conditions under which execution
and feedback operate. The cyclical structure is non-trivial because
realized performance feeds back into IPS revision when the investor
discovers ability or willingness deviating from the originally
stated objective; the portfolio process therefore co-evolves with
the investor's situation. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.405-441.

The cross-vertical implication is that the portfolio perspective
unifies analysis across asset classes. A bond's contribution to a
portfolio is measured by its yield curve sensitivity (duration,
convexity) interacting with the rest of the basket — the
single-bond fixed-income analysis from subcorpus 06 feeds the
portfolio's yield-curve risk decomposition. A derivative's
contribution is measured by its Greek-decomposed sensitivity
(delta, gamma, vega) — the option-Greeks framework from subcorpus
07 supplies the partial-derivative inputs. A convertible bond's
contribution decomposes into bond-floor and equity-call components
— subcorpus 08's payoff decomposition. The portfolio perspective is
the lens through which all these single-instrument analyses
combine. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-perspective.md#mathematical-reasoning)

The implication for the investor is that a holding's contribution
to portfolio risk depends on its covariances with the rest of the
basket, not on its own variance in isolation. A high-variance asset
that is uncorrelated with the rest of the portfolio may add little
aggregate risk; a moderate-variance asset that moves in lockstep
with existing holdings may add disproportionately. This insight
upends the single-asset framing in which the variance of the
holding is the relevant risk measure — at the portfolio level the
relevant measure is the covariance contribution. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.405-441.

### 1.2 Return and Risk Fundamentals

Returns split into the holding-period return for a single period
and the multi-period aggregations: the arithmetic average suits
forward-looking expected-return forecasts; the geometric average
captures realized terminal wealth growth; the difference between
them is approximately half the variance, a Jensen-inequality
manifestation that grows with volatility. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.442-475.

Risk measures parallel returns. Variance and standard deviation
treat upside and downside symmetrically; semi-variance and downside
deviation treat only deviations below a target as risk. The CFA L1
framing uses standard deviation as the default risk measure and
introduces semi-variance as an asymmetric alternative for
investor-objective formulation. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-return-and-risk-fundamentals.md#mathematical-reasoning)

The arithmetic-versus-geometric distinction has direct consequences
for compounding. Over a multi-period horizon, the realized terminal
wealth of an investor who reinvests gains and losses is `(1 +
r_geometric)^N`; the arithmetic mean of one-period returns
overstates this terminal wealth whenever volatility is nonzero
because positive and negative arithmetic deviations of equal
magnitude do not cancel under multiplicative compounding. The
geometric / arithmetic gap is approximately `0.5 · sigma^2` for
small returns; this approximation is the L1 form of the Itô
correction familiar from the stochastic-calculus treatment of
geometric Brownian motion in subcorpus 07. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.442-475.

The choice of risk measure interacts with the investor's preference
for symmetric versus asymmetric loss treatment. An investor who
treats upside variance as desirable and downside variance as
undesirable prefers semi-variance over standard deviation; an
investor who is symmetric in their preferences uses variance. At
L1 framing, both measures are recognized; the choice is documented
in the IPS risk objective. The CFA L1 reading also introduces the
Sharpe-ratio family of performance measures, which are studied
formally in Chapter 6 of this volume. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-return-and-risk-fundamentals.md#mathematical-reasoning)

A specific implication for the investor: forecasting and
realizing-and-reporting use different mean conventions, and
conflating them is a common error. Forward-looking expected
returns use the arithmetic mean (because expectation is a linear
operator); backward-looking realized terminal-wealth claims use
the geometric mean (because compounding is multiplicative). A
manager pitching a strategy with an arithmetic average return
that exceeds its geometric average return by a noticeable margin
is implicitly pitching high volatility — the gap is the
Jensen-inequality penalty paid by realized wealth. **Source:**
CFA L1 Curriculum (2022) Vol.6/pp.442-475.

### 1.3 Diversification and Correlation

Covariance and correlation are the inputs that determine portfolio
variance. The two-asset portfolio variance is `var(r_p) = w_A^2 ·
sigma_A^2 + w_B^2 · sigma_B^2 + 2 · w_A · w_B · rho · sigma_A ·
sigma_B`; the cross-term carries the diversification effect. When
`rho < 1`, portfolio variance lies strictly below the weighted-
average variance of the constituents. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.460-500.

The diversification benefit grows as correlation falls, reaching
maximal benefit at `rho = -1` (perfect hedge: the two assets'
shocks cancel exactly with appropriate weights). For a broad
portfolio of `N` holdings with bounded pairwise correlation,
average correlation matters more than any single pairwise
covariance — the variance approximately equals the average
pairwise covariance as `N` grows. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-diversification-and-correlation.md#mathematical-reasoning)

The covariance matrix `Sigma` is the central object of mean-
variance analysis. It is symmetric (`Sigma_ij = Sigma_ji`) and
positive-semidefinite (`w' Sigma w >= 0` for any weight vector `w`,
because portfolio variance is non-negative). These two algebraic
properties are non-trivial empirical constraints on any plug-in
estimator of `Sigma`: a sample covariance matrix from too few
observations may have spurious negative eigenvalues, which would
imply a portfolio with negative variance. The L1 framing introduces
the issue without developing the estimator-side cure (shrinkage
estimators, factor-model collapse), which belongs to future-01
quantitative methods. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.460-500.

The asymptotic argument for diversification is informative. For an
equally-weighted portfolio of `N` holdings with identical variance
`sigma^2` and identical pairwise correlation `rho`, the portfolio
variance simplifies to `var(r_p) = (sigma^2 / N) + ((N - 1) / N) ·
rho · sigma^2`. The first term decays as `1/N` and represents
idiosyncratic risk; the second term approaches `rho · sigma^2` as
`N` grows and represents the correlation-induced systematic floor.
The asymptotic floor is non-zero whenever `rho > 0`; this is the
algebraic origin of the systematic-risk concept developed
formally in section 1.4. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-diversification-and-correlation.md#mathematical-reasoning)

The cross-vertical implication is that the diversification logic
applies across asset classes. A portfolio of bonds and equities
benefits from diversification whenever the bond-equity correlation
is below `1`; the realized correlation has been negative in some
historical regimes (flight-to-quality scenarios) and positive in
others (inflation-driven stress where bonds and equities both
lose). The bond-equity correlation is therefore a regime-dependent
parameter rather than a universal constant; the IPS risk objective
must account for the possibility of regime change. **Source:** CFA
L1 Curriculum (2022) Vol.6/pp.460-500.

## Chapter 2 — Mean-Variance Geometry: Frontier, CML, CAPM, SML

This chapter develops the geometric core of modern portfolio
theory. The mean-variance efficient frontier sets the boundary of
attainable risk-return combinations; introducing a riskless asset
produces the Capital Market Line and the tangency market portfolio;
the CAPM derives the equilibrium pricing implication; the Security
Market Line is the same equation in `(beta, E[R])` space; beta
itself is the single-factor systematic exposure measure; and the
systematic / idiosyncratic decomposition shows why beta-priced
exposure earns a premium while residual risk does not, bridging
the single-factor CAPM into the multifactor pricing structure that
Chapter 3 develops. The five sections are tightly coupled — each
builds the next. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.490-572.

### 2.1 The Efficient Frontier

The mean-variance efficient frontier is the locus of portfolios
that maximize expected return for a given variance, traced out as
weights vary across the constituent universe. The frontier curves
upward in `(sigma, E[R])` space; the global minimum-variance
portfolio sits at its left edge. Inefficient portfolios lie strictly
below the frontier — they are dominated by a frontier portfolio
with the same risk and higher return. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.490-519.

The frontier's existence and shape follow from the constrained
optimization `min w' Σ w` subject to `w' μ = R̄` and the budget
constraint. Negative correlations between any two assets shift the
frontier upward and to the left because the diversification
benefit becomes large; assets that are highly correlated with the
already-included set add limited frontier improvement. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-frontier.md#mathematical-reasoning)

The frontier's curvature in `(sigma, E[R])` space is convex: a
straight line between any two frontier portfolios lies strictly
below the frontier itself, except at the endpoints. This convexity
is the algebraic mark of the diversification benefit — combining
two efficient portfolios produces a third whose risk-return profile
is strictly better than the linear combination of the two. The
hyperbolic shape is the standard mean-variance frontier geometry
familiar from CFA L1 illustrations and reproduces from the
constrained quadratic optimization without requiring any specific
distributional assumption. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.490-519.

The global minimum-variance portfolio is the frontier point with
the smallest possible variance among all weight vectors satisfying
the budget constraint. It is uniquely defined when the covariance
matrix is positive-definite and is the unique frontier portfolio
that is also a "minimum-variance portfolio." Above the GMV the
frontier is monotonically increasing in expected return; below the
GMV the frontier is mirrored (every point below GMV is dominated by
the corresponding mirror point above with the same variance). The
L1 framing focuses exclusively on the upper portion of the frontier
because investors prefer higher expected return for a given
variance. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-frontier.md#mathematical-reasoning)

A specific implication for asset allocation: the strategic asset
allocation chosen by the IPS sits on the efficient frontier given
the investor's expected-return forecasts and covariance estimates
plus any IPS constraints. The constraint set `W_IPS` shrinks the
frontier — a no-shorts constraint, a maximum-sector exposure, or
a liquidity floor each restrict the feasible portfolios and shift
the constrained frontier inward from the unconstrained version.
The strategic allocation is therefore the constrained frontier's
intersection with the investor's utility-maximizing point.
**Source:** CFA L1 Curriculum (2022) Vol.6/pp.490-519.

### 2.2 The Capital Market Line

Adding a riskless asset transforms the frontier. Combinations of
the riskless asset with any single risky portfolio trace a straight
line in `(sigma, E[R])` space; the straight line tangent to the
efficient frontier at a single point — the market portfolio `M` —
is the Capital Market Line. Every CML portfolio is a leveraged or
de-leveraged combination of `Rf` and `M`; the CML's slope is the
market Sharpe ratio. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.520-545.

Two-fund separation follows directly: every investor with mean-
variance preferences holds a combination of two funds — the
riskless asset and the market portfolio — regardless of risk
tolerance. Higher risk tolerance shifts the optimum further up the
CML toward and past `M` (with leverage); lower tolerance shifts it
toward `Rf`. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capital-market-line.md#mathematical-reasoning)

The two-fund separation result is mathematically powerful because
it reduces the high-dimensional portfolio-selection problem to a
single scalar: the leverage choice along the CML. The risky-asset
weights within `M` are common across all investors with mean-
variance preferences and homogeneous expectations; only the split
between `M` and `Rf` varies. This is the algebraic origin of
"market portfolio" as a meaningful object in CAPM theory — it is
not just a benchmark, it is the single risky portfolio every
investor holds in some proportion. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.520-545.

The CML's slope `(E[r_M] - Rf) / sigma_M` is the maximum Sharpe
ratio attainable from any portfolio in the universe under the
no-arbitrage and no-frictions assumptions. Any portfolio off the
CML has a strictly lower Sharpe ratio — adding the riskless asset
to it produces a CML portfolio with the same expected excess return
and lower volatility. The CML is therefore both a geometric object
(the tangent line) and a practical performance benchmark: the
maximum Sharpe ratio defines the cost-of-active risk-taking that
any active strategy must clear to justify itself relative to a
passive CML allocation. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capital-market-line.md#mathematical-reasoning)

A specific implication for investor positioning: a high-risk-
tolerance investor who lacks access to leverage (because of
borrowing constraints, regulatory limits, or operational
considerations) cannot reach the CML segment beyond `M`. They
must either accept the bounded risk of the leverage-free CML
segment or invest in higher-volatility risky-only portfolios that
sit off the unconstrained frontier. The L1 framing notes the
constraint without developing the constrained-CAPM derivation,
which lives in extension territory. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.520-545.

### 2.3 CAPM and the Security Market Line

CAPM is the equilibrium implication of two-fund separation: in a
world where every investor holds the same tangency portfolio `M`,
each individual asset's expected excess return is proportional to
its covariance with `M`. The single-factor pricing equation is
`E[r_i] = Rf + beta_i · (E[r_M] - Rf)`, where `beta_i = cov(r_i,
r_M) / var(r_M)`. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.540-565.

The Security Market Line is the geometric expression of CAPM in
`(beta, E[R])` space: a straight line through `(0, Rf)` and
`(1, E[R_M])` whose slope is the market risk premium. Assets
plotting above the SML are underpriced relative to CAPM
equilibrium; below the SML they are overpriced. The SML applies to
every asset, not just to well-diversified portfolios — its
denominator is systematic risk only, in contrast to the CML's
total-volatility denominator. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capm-and-sml.md#mathematical-reasoning)

The CML and SML are different geometric objects with the same
algebraic content. The CML lives in `(sigma, E[R])` space and
applies only to portfolios on the efficient frontier (well-
diversified combinations of `Rf` and `M`). The SML lives in
`(beta, E[R])` space and applies to every asset, well-diversified
or not. The SML uses beta — the systematic-risk component — rather
than total volatility, because under CAPM equilibrium only
systematic risk earns a premium. The dual representation is
informative: the same equilibrium relation projects differently
into different risk-measure spaces. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.540-565.

The CAPM rests on assumptions that are model-defining rather than
empirically realistic. Investors are risk-averse utility
maximizers; markets are frictionless; borrowing and lending at the
risk-free rate is possible; investors share a single-period
horizon; investors have homogeneous expectations; investments are
infinitely divisible; and investors are price takers. Empirical
violations of these assumptions motivate APT and practical
multifactor models, which Chapter 3 develops at intuition level
and the AC-42 extension card develops further. The L1 framing
treats the CAPM equation as an equilibrium reference point against
which empirical anomalies are measured. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-capm-and-sml.md#mathematical-reasoning)

A specific implication for the discount-rate use of CAPM: any
investment project's cost of capital can be computed by reading
its CAPM-implied expected return off the SML. For a project with
beta `beta_p` to the market, the discount rate is `Rf + beta_p ·
(E[r_M] - Rf)`. This is the L1 form of the cost-of-equity
calculation that corporate-finance practice uses; it embeds the
two-fund-separation logic that the project's cost of capital
depends only on its systematic exposure, not on its idiosyncratic
risk. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.540-565.

### 2.4 Beta and Factor Exposure

Beta in CAPM is the coefficient on the market factor when an
asset's excess return is regressed on the market's. Beta `> 1`
amplifies market moves; beta `< 1` dampens them; beta `= 0`
identifies a market-uncorrelated asset (priced at the riskless
rate at equilibrium). The single-factor structure decomposes the
asset return into a systematic market-driven term and an
uncorrelated residual: `r_i - Rf = beta_i · (r_M - Rf) +
epsilon_i`. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.536-572.

Beta as a factor exposure measure generalizes naturally to multiple
factors: an asset has a vector of betas, one per factor, each
measuring its loading on the corresponding source of systematic
co-movement. The single-factor CAPM is the special case `J = 1`
of the multifactor structure developed in Chapter 3. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-beta-and-factor-exposure.md#mathematical-reasoning)

The beta of a portfolio is the weighted average of the constituent
asset betas: `beta_p = sum_i w_i · beta_i`. This linearity is a
direct consequence of the linearity of expectation and covariance
operators applied to a portfolio's return. A portfolio with a
target beta can therefore be constructed as a weighted combination
of assets with various betas. The market portfolio has `beta = 1`
by construction; the riskless asset has `beta = 0`; a leveraged
position in `M` (financed by `Rf` borrowing) has `beta > 1`. The
geometric implication is that the CML in `(beta, E[R])` space
collapses to a special case of the SML, which is the single-asset
generalization. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.536-572.

Beta is a regime-dependent parameter, not a universal constant.
The realized beta of an asset depends on the time period over
which it is estimated, the choice of market proxy, and the return
frequency. CFA L1 introduces the practical issue of beta
instability without developing the time-series-econometric cure,
which belongs in future-01 quantitative methods. The L1 framing
recommends interpreting reported betas in light of the estimation
period and proxy choice; an asset's beta is more stable when the
underlying business model and asset-class membership are stable.
[Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-beta-and-factor-exposure.md#mathematical-reasoning)

A specific implication for cross-vertical analysis: the bond-
duration concept from subcorpus 06 is a fixed-income analog of
beta. Modified duration measures yield sensitivity per unit yield
change; beta measures return sensitivity per unit market return.
The two are projection coefficients onto different risk axes
(yield-curve level for duration; market portfolio for beta) and
both serve as the systematic-risk denominator in their respective
performance-ratio calculations. The conceptual symmetry is
useful for cross-asset-class portfolio construction. **Source:**
CFA L1 Curriculum (2022) Vol.6/pp.536-572.

### 2.5 Systematic vs Idiosyncratic Risk

Total return variance decomposes into a systematic component driven
by exposure to common factors (the market and any priced extension
factors) and an idiosyncratic component specific to the asset. The
two have different fates: systematic risk adds across holdings and
cannot be diversified away; idiosyncratic risk averages toward zero
in a broad portfolio because residual shocks are independent in
expectation. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.500-540.

The CAPM partition writes asset variance as `var(r_i) = beta_i^2 ·
var(r_M) + var(epsilon_i)`. The first term is unavoidable in any
broad portfolio sharing the same beta; the second decays as `1/N`
under residual independence. Only systematic risk earns a premium
because only systematic risk cannot be eliminated for free. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-systematic-vs-idiosyncratic-risk.md#mathematical-reasoning)

The variance decomposition generalizes to multiple factors. For a
multifactor model with uncorrelated factors `F_1, ..., F_J`, the
asset variance becomes `var(r_i) = sum_j beta_(i,j)^2 · var(F_j)
+ var(epsilon_i)`; with correlated factors a cross-product
covariance term appears. In every case the partition into "factor
risk" (priced) and "residual / idiosyncratic risk" (unpriced) is
preserved. The dimension of the systematic component is the only
variable across pricing-model specifications. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.500-540.

The diversifiability of the residual is what makes idiosyncratic
risk unpriced under CAPM. An investor who holds a single asset
bears both its systematic and idiosyncratic risk; the market does
not pay them a premium for the second component because a
broader portfolio achieves the same systematic exposure without
the idiosyncratic load. The economic equilibrium argument
underlying CAPM rests precisely on this no-free-lunch logic:
expected returns are bid up only on risks that cannot be
eliminated for free. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-systematic-vs-idiosyncratic-risk.md#mathematical-reasoning)

A specific implication for portfolio construction: a "well-
diversified" portfolio is one whose idiosyncratic variance is
small relative to its systematic variance — the convergence has
substantially completed. The first holdings deliver the bulk of
the asymptotic floor approach because the `1/N` decay is steepest
at small `N`; further additions yield rapidly diminishing variance
reduction once the systematic floor is approached. The L1 framing
emphasizes the qualitative shape of the convergence rather than a
specific holding-count threshold; the boundary between
"diversified" and "concentrated" is a continuous spectrum, not a
sharp cutoff. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.500-540.

## Chapter 3 — Factor Models and Multifactor Pricing

This chapter extends the single-factor CAPM into the multifactor
pricing structure that empirical work uses, then steps through the
asset-pricing-theory extension on multifactor pricing and the
stochastic discount factor as the unifying object of asset pricing.
The L1-core multifactor intuition is in the first section; the
remaining two sections develop the Cochrane-anchored extension
material on the linear factor pricing identity and the SDF
representation. The boundary with the L1-core surface is
deliberately surface-only at the L1-core section and depth-only
at the extension sections; the Cochrane GMM machinery and the
Hansen-Jagannathan bound stay in extension territory. **Source:**
Cochrane (2005) pp.77-183.

### 3.1 Factor Models — Intuition

CAPM uses one factor (the market). Empirically, single-factor
pricing leaves systematic patterns in the residuals: portfolios
sorted on size, value, or momentum show average returns that the
market beta alone does not explain. A multifactor model preserves
the linear-in-betas pricing structure but allows multiple factors
to enter, each with its own price of risk. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.560-572.

The realized return decomposition writes `r_i = Rf + sum_j
beta_(i,j) · F_j + epsilon_i`, with `F_j` the realized return of
factor `j` net of `Rf` and `epsilon_i` the residual uncorrelated
with all factors by construction. A "well-diversified" portfolio
in single-factor terms may carry concentrated exposures along
non-market factors; the multifactor frame surfaces these
exposures explicitly. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-factor-models-intuition.md#mathematical-reasoning)

The key contrast with CAPM is that the model accommodates multiple
systematic return sources rather than collapsing them into a single
market beta. Each factor `F_j` represents a distinct source of
co-movement in the cross-section; each price of risk `lambda_j`
represents the equilibrium compensation per unit of exposure to
that factor. The multifactor identity therefore generalizes the
SML from a one-dimensional line to a `J`-dimensional hyperplane:
expected return is a linear function of the beta vector. **Source:**
CFA L1 Curriculum (2022) Vol.6/pp.560-572.

The empirical literature documents three or four factors as the
core extension at L1 framing: size (small-cap minus large-cap),
value (high book-to-market minus low book-to-market), momentum
(past-winners minus past-losers), and sometimes profitability /
quality. Each factor is a long-short portfolio whose realized
return loads onto a documented anomaly. The factor model frames
the anomaly as a priced systematic exposure rather than as
mispricing. The interpretation question — risk-based versus
behavioral — is left to Chapter 5's efficient-markets discussion
and Chapter 6's anomaly survey. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-factor-models-intuition.md#mathematical-reasoning)

A specific implication for portfolio construction: if the
investor's portfolio loads on size and value factors with positive
betas, the portfolio earns the size and value risk premia in
expectation, but bears the size and value factor risks. A
"diversified" portfolio in single-factor CAPM terms (matching
market beta) may carry concentrated factor exposures in
multifactor terms. The multifactor frame surfaces these exposures
explicitly so the investor can compare them to the IPS-stated
risk objective. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.560-572.

### 3.2 Multifactor Asset Pricing — Intuition

Cochrane Ch.5 and Ch.9 present the multifactor pricing structure
as a linear-in-betas equilibrium relation `E[R_i] = gamma + sum_j
beta_(i,j) · lambda_j`. The betas are regression coefficients (not
characteristics), and the lambdas are common cross-sectional prices
of risk. The CAPM is the special case `J = 1` with the market
portfolio as the single factor. **Source:** Cochrane (2005)
pp.77-97.

Three derivation paths produce factors from economic primitives
rather than statistical fishing: the CAPM derives the market as the
unique factor under consumption-equals-market-wealth assumptions;
the ICAPM produces additional state-variable factors when
investment opportunities vary stochastically; the APT produces
factors as the few common-variance directions in a large cross-
section under no-arbitrage alone. The expected-return-beta
representation is dual to the linear-discount-factor `m = a + b' ·
f` representation under Cochrane Ch.6 equivalence. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-multifactor-asset-pricing-intuition.md#mathematical-reasoning)

The regression-coefficient discipline on betas is what prevents
trivial reframings of characteristic-based observed patterns from
looking like genuine pricing structure. A small-cap stock has a
high size-factor beta because its returns covary with the size
factor's returns; not because it carries the label "small". Two
otherwise-different assets with the same factor-loading vector
earn the same expected return under the model. Cochrane emphasizes
this point repeatedly because it is the algebraic check on
characteristic-based fishing — only the regression-coefficient
side of the relation can drive expected returns. **Source:**
Cochrane (2005) pp.77-97.

The mean-variance-frontier connection extends the CAPM tangency
geometry into a higher-dimensional analog. The mean-variance
frontier with `J` factors is spanned by the riskless asset plus
`J` factor-mimicking portfolios; any factor risk premium
`lambda_j` equals the expected excess return on a properly
normalized factor-mimicking portfolio. The single-factor CML
reappears as the `J = 1` slice of this higher-dimensional frontier,
which provides a clean geometric interpretation of why the
multifactor extension nests the CAPM rather than replacing it.
[Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-multifactor-asset-pricing-intuition.md#mathematical-reasoning)

A specific implication for L1 / extension boundary: the L1-core
section 3.1 above frames factor models as linear pricing
structures with multiple systematic risks. The Cochrane extension
section here adds the regression-coefficient discipline, the three
derivation paths, and the mean-variance-frontier geometric
extension. Beyond this, Cochrane Pt.II develops cross-sectional
regression machinery (GMM, Fama-MacBeth, time-series tests) that
estimates the factor-pricing model. That estimation territory is
out of scope for this volume; it is implementation territory in
the Cochrane treatment that future-05 may engage with at security
level. **Source:** Cochrane (2005) pp.149-183.

### 3.3 Stochastic Discount Factor — Intuition

The stochastic discount factor `m` is the single object from which
every asset price is derived under no-arbitrage. The basic pricing
equation reads `p_i = E[m · x_i]` for any asset `i`; for an excess
return the moment condition is `0 = E[m · r_i_excess]`. Different
asset-pricing theories — CAPM, multifactor models, consumption-
based models — differ only in what they assume about `m`. **Source:**
Cochrane (2005) pp.3-31.

The consumption-based motivation produces an explicit form for `m`:
the marginal rate of substitution scaled by the time-preference
factor, `m = beta · u'(c_(t+1)) / u'(c_t)`. The SDF interpretation
is that `m` measures the investor's marginal value of payoff in
each future state — high `m` in consumption-poor states. Existence
of a strictly positive `m` follows from the law of one price under
no-arbitrage; the SDF lens lets analysts diagnose anomalies as
"missing factors in the SDF specification" rather than as
unmodelable mysteries. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-stochastic-discount-factor-intuition.md#mathematical-reasoning)

The expected-return implication of the basic pricing equation is
the covariance decomposition `E[r_i_excess] = - cov(m,
r_i_excess) / E[m]`. Assets whose excess returns covary negatively
with `m` (positive in good states where `m` is low, negative in
bad states where `m` is high) earn positive expected excess return
— the investor must be paid to hold risk concentrated in bad
states. Assets whose excess returns covary positively with `m`
(hedging assets) earn negative expected excess return — the
investor pays to hold a state-claim that delivers in bad times.
The expected-return premium is the negative covariance with the
SDF, scaled. **Source:** Cochrane (2005) pp.3-31.

The CAPM as a special case follows by substituting a linear `m =
a + b · R_M` into the basic pricing equation and solving for the
expected-return-beta form. The substitution machinery generalizes
to APT, ICAPM, and Fama-French models when `m` is set to the
appropriate linear function of those factors. The SDF
representation absorbs all of these under the same pricing
equation; the lens reframes the comparison between asset-pricing
theories as a comparison between linear specifications of `m`.
[Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-stochastic-discount-factor-intuition.md#mathematical-reasoning)

A specific implication for the L1 framing: CAPM-violating
anomalies are equivalent to a misspecified `m`. If `m_CAPM = a +
b · R_M` fails to price small-cap value stocks correctly, an
alternative `m_FF3 = a' + b1 · R_M + b2 · F_size + b3 · F_value`
may price them. The SDF lens lets the analyst diagnose anomalies
as "missing factors in the SDF specification" rather than as
unmodelable mysteries. The Hansen-Jagannathan bound on `var(m)`
quantifies the volatility a candidate SDF must possess to price
the equity premium; this bound and the equity premium puzzle
literature live in Cochrane Pt.IV and are out of scope here.
**Source:** Cochrane (2005) pp.61-75.

## Chapter 4 — Investment Policy and the Allocation Process

This chapter develops the L1-process surface — the IPS as the
governing document, the return / risk objective and ability-vs-
willingness decomposition, the LLTTU constraint families, the
investor-type taxonomy, the strategic and tactical allocation
choices, and the rebalancing mechanics that maintain the policy
target through market drift. The six sections together constitute
the operational discipline that translates the theoretical
mean-variance / CAPM / factor-pricing structure into a portfolio
that can be implemented and maintained by an investor. The boundary
with future-13 is sharp: L1 IPS structure here, private-wealth and
institutional-mandate detail there. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.5-48.

### 4.1 The Investment Policy Statement

The Investment Policy Statement is the contract between the
investor and the manager that fixes the rules of engagement before
any holding is bought. It records who the investor is, what they
want from the portfolio, what risk they can absorb, and what
constraints bind the allocation choice. Once signed, the IPS is
the reference document that downstream decisions answer to.
**Source:** CFA L1 Curriculum (2022) Vol.6/pp.5-25.

The IPS contains four standard sections at L1 depth: a statement
of purpose, the investor's objectives, the binding constraints,
and governance / review provisions. The IPS does not by itself
encode an optimization but it specifies the constraint set
`W_IPS` inside which the strategic asset allocation operates;
changing the IPS changes `W_IPS`, which can move the optimal
allocation discontinuously even when no market parameter has
changed. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investment-policy-statement.md#mathematical-reasoning)

The IPS protects against two failure modes simultaneously. First,
it disciplines the investor against ad-hoc reaction to short-run
market noise — a stated risk objective and rebalancing rule make
panic-selling visibly out-of-policy and recoverable through
governance review rather than silent abandonment. Second, it
protects the manager against client drift — a documented
constraint set means a client request to deviate is checkable
against the original mandate, and the manager can either decline
or document the IPS revision. Both protections rest on the IPS
being a written document with well-defined sections. **Source:**
CFA L1 Curriculum (2022) Vol.6/pp.5-25.

The governance / review cadence sets a discrete schedule on which
the IPS itself is re-examined. Annual review is typical for
individuals and quarterly or upon mandate change for institutions.
Between reviews, the IPS is treated as fixed; deviations are
recorded as exceptions rather than silent policy drift. The
discipline forces material allocation revisions to be preceded by
IPS revisions, which establishes an audit trail the investor and
manager can both reference. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investment-policy-statement.md#mathematical-reasoning)

A specific implication for the cross-vertical analysis: the IPS
sits at the head of the portfolio-management process and the
discipline it imposes carries through to every later step. The
strategic-allocation step in section 4.5 below operates inside
`W_IPS`; the rebalancing rule in section 4.6 must respect the
band tolerances recorded in the IPS; the active-vs-passive choice
in section 5.1 is constrained by the IPS-stated tracking-error
budget. The IPS is therefore not a one-time document but a
framework that re-anchors the portfolio decisions at each
governance review. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.5-25.

### 4.2 Risk Tolerance and Objectives

The investor's objectives are stated in two pieces: what the
portfolio must earn (return objective) and what variability the
investor can absorb in earning it (risk objective). The two
objectives are coupled — a high return objective is achievable
only by accepting high risk under any sensible risk-return frontier
— so they cannot be set independently. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.5-25.

Risk tolerance decomposes into ability and willingness. Ability
is a financial fact (how much loss can be absorbed without
compromising the goal); willingness is a psychological fact (how
much loss can be absorbed without behavioral failure). The binding
risk tolerance is the minimum of the two — a high-ability low-
willingness investor should not be sold a high-risk portfolio
because behavioral failure (panic selling at the trough) destroys
ability; a high-willingness low-ability investor should not be
sold one because the financial buffer is insufficient. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-risk-tolerance-and-objectives.md#mathematical-reasoning)

The objective specification feeds directly into the strategic
asset allocation. In a mean-variance formulation, the investor's
utility takes the canonical form `U = E[r_p] - 0.5 · A · var(r_p)`,
where `A` is the risk-aversion parameter that summarizes the
tolerance. Higher `A` corresponds to lower tolerance. The IPS-
specified return objective and risk objective together pin down
the required risk-return point on the efficient frontier; the
implied `A` is the value that makes that point the utility
maximum. The mathematical machinery of mean-variance optimization
therefore operates on parameters elicited by the IPS interview.
**Source:** CFA L1 Curriculum (2022) Vol.6/pp.5-25.

The probability-of-shortfall framing connects the return and risk
objectives more tightly. Approximating the portfolio return as
normally distributed with mean `E[r_p]` and standard deviation
`sigma_p`, the shortfall probability is `Pr(r_p < R_required) =
Phi((R_required - E[r_p]) / sigma_p)`. The IPS shortfall
constraint translates to a minimum z-score requirement; tightening
the constraint forces a larger gap between expected return and
required return relative to volatility. The probability-of-
shortfall framing is a useful unifier when the IPS specifies both
return and risk objectives — the joint feasibility is a hard
inequality rather than a soft preference. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-risk-tolerance-and-objectives.md#mathematical-reasoning)

A specific implication for objective consistency: a return
objective that requires earning above the maximum-Sharpe-portfolio
return forces a leveraged-or-concentrated allocation that exceeds
the IPS risk objective. The two objectives are then jointly
infeasible. The IPS revision in this case must either lower the
return objective (accept less spending power), raise the risk
objective (accept higher volatility), or extend the time horizon
(longer compounding can lower the per-period return target). The
review-and-revise discipline is the core mechanism for handling
the discovered infeasibility. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.5-25.

### 4.3 Portfolio Constraints (LLTTU)

A portfolio is feasible only inside the intersection of five
constraint families: liquidity, time horizon, taxes, legal /
regulatory, and unique circumstances (the LLTTU mnemonic). Each
family bounds the allocation in a different dimension; the
strategic asset allocation operates only within the intersection
of all five. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.10-35.

The five families combine multiplicatively into the feasible set
`W_IPS = W_liquidity ∩ W_horizon ∩ W_tax ∩ W_legal ∩ W_unique`.
When the constraint families are mutually consistent, `W_IPS` is
non-empty and the allocation step operates within it; when they
conflict, the IPS itself must be revised. The interaction with
risk tolerance is not additive — a short time horizon both lowers
ability and constrains the feasible allocation directly, so the
two effects compound rather than substitute. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-constraints.md#mathematical-reasoning)

The liquidity family specifies the minimum fraction of the
portfolio that must be readily convertible to cash without
material loss in value. Spending needs over the planning horizon
plus a contingency buffer set the floor; higher floors exclude
illiquid asset classes (private equity, direct real estate,
hedge funds with lockups). The time-horizon family specifies the
planning period over which the portfolio is held before withdrawal
or repurposing; a long horizon supports return-seeking allocations
because realized drawdowns have time to recover. The tax family
reframes the return objective into after-tax terms and constrains
the trading style. The legal / regulatory family specifies binding
restrictions on permitted holdings, maximum exposures, and
operational requirements. The unique-circumstances family covers
everything specific to the investor that does not fit the prior
four. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.10-35.

The LLTTU framework operationalizes the IPS-as-policy contract by
turning soft preferences into hard constraints. Anything important
enough to act on goes into `W_IPS`; soft language ("prefer to keep
some cash on hand") is unsuitable because the manager cannot
operationalize it. The IPS-revision discipline requires turning
soft preferences into hard constraints before the policy is
binding — this turns objective elicitation into a structured
process rather than a free-form discussion. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-portfolio-constraints.md#mathematical-reasoning)

A specific implication for L1 / future-13 boundary: the LLTTU
framework here is the L1-process surface. Wealth-IPS detail —
private-wealth lifecycle planning, defined-benefit asset-liability
management, endowment / foundation mandate detail, and behavioral-
finance integration with IPS — belongs in future-13. The L1 framing
recognizes the boundary by listing each constraint family at
intuition level without developing the mandate-specific templates
that future-13 will populate. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.10-35.

### 4.4 Investor Types

Investors come in two broad categories at L1 framing: retail
(individuals and households) and institutional (pension funds,
foundations, endowments, insurance companies, banks, sovereign
wealth funds). The categories differ in asset-base size, liability
or spending structure, and regulatory regime. Each category
produces a typical IPS profile — characteristic ability and
willingness, characteristic horizon, and characteristic constraint
families that bind. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.420-441.

The institutional subtypes differ enough that a specialist IPS
template applies to each. DB pensions are shaped by the actuarial
discount rate and liability duration; endowments by perpetual
horizon and spending rate plus inflation; foundations by mandate
and possible limited life; insurance general accounts by liability-
matching and solvency capital; banks by net-interest-margin and
liquidity-coverage; sovereign wealth funds by mandate (stabilization
vs savings vs development). [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investor-types.md#mathematical-reasoning)

The L1 framing produces typical IPS-objective profiles for each
type. For DB pensions, the return objective is shaped by the
actuarial discount rate applied to the liability stream; the risk
objective is shaped by the funding-status volatility tolerance.
For endowments, the return objective is shaped by the spending
rate plus expected long-run inflation; the risk objective is
shaped by the spending-stream-stability tolerance and the
horizon is perpetual. For insurance general accounts, the return
objective is shaped by the policy-liability discount rate plus
the desired margin; the risk objective is shaped by solvency
capital requirements; the horizon matches the liability-stream
duration. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.420-441.

For retail investors, the L1 typology distinguishes by life-cycle
stage. Early-career retail investors typically have long horizons,
high human-capital share of total wealth, and high ability to bear
risk; near-retirement investors have short horizons, small human-
capital share, and low ability. The life-cycle progression
generates a glide path connecting the two endpoints; the L1
framing introduces the concept and defers the specific glide-path
construction to future-13. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investor-types.md#mathematical-reasoning)

A specific implication for IPS construction: the type identifies
which template applies. A retail IPS uses life-cycle objectives
and personal-preference questionnaires; a DB-pension IPS uses
asset-liability matching and funding-status risk objectives; an
endowment IPS uses spending-rule construction and inflation-
adjusted return objectives; an insurance IPS uses solvency-
capital-constrained construction. The type does not change the
four-pillar IPS structure (purpose, objectives, constraints,
governance); it changes the population of each pillar. **Source:**
CFA L1 Curriculum (2022) Vol.6/pp.420-441.

### 4.5 Asset Allocation Process

Asset allocation is the choice of how much capital sits in each
broad asset class. The strategic layer is the long-run answer:
target weights chosen so the portfolio sits on the efficient
frontier given the IPS-stated objectives and constraints. The
tactical layer is short-run deviation around those targets in
response to market views or relative-value signals; it must remain
within IPS-set bands. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.20-40.

The dominant empirical finding cited by the curriculum is that
strategic allocation explains the bulk of cross-portfolio return
variation; security selection and tactical timing are secondary at
L1 framing. The strategic optimum is the projection of the
unconstrained mean-variance optimum onto `W_IPS` under the mean-
variance objective; the tactical deviation is bounded above by the
IPS-permitted band. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-allocation-process.md#mathematical-reasoning)

The allocation step distinguishes asset classes from securities.
An asset class is a group of holdings with internally homogeneous
risk-return characteristics that differ meaningfully from other
classes — public equity, fixed income, real estate, commodities,
cash. Selection within an asset class (which equity, which bond)
is a downstream step deferred to equity / fixed-income verticals.
The L1 framing focuses on the asset-class choice because the
empirical finding is that this is where the largest fraction of
return variation is explained; lower-level choices are second-
order in the cross-portfolio variance decomposition. **Source:**
CFA L1 Curriculum (2022) Vol.6/pp.20-40.

The tactical-allocation deviation expresses an active view on
relative asset-class attractiveness. The expected incremental
contribution from a tactical deviation `delta(time)` is linear in
the manager's expected-return forecast: `E[r_TAA] - E[r_SAA] =
delta' · (mu_forecast - mu_SAA)`. The incremental risk is
quadratic in `delta(time)`; for small `delta` the first-order risk
term dominates and the tactical deviation acts like an active bet
against the strategic benchmark. The Information Ratio framework
in section 6.1 measures whether the tactical bet delivers
expected return per unit of incremental tracking risk. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-allocation-process.md#mathematical-reasoning)

A specific implication for the manager-investor contract: the
tactical band `band_IPS` recorded in the IPS bounds the realized
tactical deviation. A band that is too wide turns the strategic
allocation into an advisory anchor rather than a binding policy;
a band that is too narrow eliminates the manager's ability to
express any view at all. The L1 framing treats band-setting as
part of IPS construction, with the bands chosen so that fully-
utilized tactical deviations are still within the IPS-risk-
objective tolerance. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.20-40.

### 4.6 Rebalancing Mechanics

Market drift erodes the strategic asset allocation: if equity
outperforms fixed income over a quarter, the equity weight rises
and the fixed-income weight falls without any decision being made.
Rebalancing is the corrective action that returns the realized
weight vector to the policy target. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.35-48.

Two rebalancing-trigger families dominate the L1 framing. Calendar
rebalancing acts on a fixed schedule independent of drift;
threshold rebalancing acts whenever a class's weight deviates from
target by more than a tolerance band. Threshold rules are more
efficient when transaction costs dominate but their realized
trading frequency rises in volatile markets when costs are
typically higher; a hybrid threshold-with-calendar-safety-net rule
captures most of each rule's strength. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-rebalancing-mechanics.md#mathematical-reasoning)

The cost-benefit calculus for a rebalancing decision compares the
expected reduction in tracking variance against the deterministic
trading cost. Tracking variance grows over the holding horizon
whenever no rebalancing occurs because correlated drift accumulates
— the covariance structure of the asset classes does not preserve
the target weights. Rebalancing collapses the cumulative drift
back to zero. The rule's optimal frequency is the point at which
the marginal benefit (variance reduction) equals the marginal
cost (transaction costs, tax drag, market impact). **Source:**
CFA L1 Curriculum (2022) Vol.6/pp.35-48.

The threshold rule is more efficient than the calendar rule when
transaction costs dominate and asset-class volatility is
heterogeneous. The threshold rule avoids forced trades on dates
when weights happen to be near target; the calendar rule trades
the whole portfolio on every fixed date. The threshold rule has a
downside the calendar rule lacks: the trigger condition depends
on observed drift, so realized trading frequency rises in
volatile markets when transaction costs are typically higher.
The hybrid rule — threshold trigger with an outer calendar safety
net — captures most of each rule's strength. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-rebalancing-mechanics.md#mathematical-reasoning)

A specific implication for IPS-recorded discipline: the IPS
records the chosen rule (calendar / threshold / hybrid), the
trigger parameters (`tau_cal` and per-class `band_i`), and the
target policy (full rebalance versus rebalance to band edge).
Without these records, rebalancing decisions become discretionary;
the IPS discipline removes that discretion. The choice of full-
rebalance versus band-edge target trades simplicity for trading
cost: the full-rebalance target is conceptually cleaner; the
band-edge target reduces trading volume per event. **Source:** CFA
L1 Curriculum (2022) Vol.6/pp.35-48.

## Chapter 5 — Active vs Passive and Market Efficiency

This chapter pairs the L1-core active-vs-passive choice rule and
the three Fama-style forms of market efficiency with the Pedersen
efficiently-inefficient extension that recasts efficiency as an
equilibrium between active and passive. The three sections are
sequential: the choice rule produces the active hurdle, the
efficiency forms determine the expected alpha that must clear the
hurdle, and the Pedersen framing reinterprets the equilibrium as
a balance between liquidity-provision compensation and arbitrage-
capital constraints. The boundary with future-10 is sharp: L1
efficiency taxonomy here, behavioral-finance accounts of
mispricing there. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.420-441.

### 5.1 The Active vs Passive Decision

Active management bets that a manager can earn return above a
benchmark net of costs; passive management buys the benchmark and
accepts its return. The active-vs-passive choice is rational only
when expected after-cost active return exceeds zero, which requires
both that mispricings exist (so alpha is available) and that the
chosen manager has the skill to capture it net of fees. **Source:**
CFA L1 Curriculum (2022) Vol.6/pp.420-441.

The choice rule reduces to the symbolic comparison `choose active
iff E[alpha] > cost_active - cost_passive`. The cost-difference
threshold is the active hurdle, sized by the fee gap, transaction-
cost gap, tax-drag gap, and tracking-risk-concentration gap. The
investor's belief about market efficiency determines `E[alpha]`:
under semi-strong-or-stronger efficiency, the average manager's
expected alpha is zero and the hurdle is impossible to clear in
expectation. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-active-vs-passive-decision.md#mathematical-reasoning)

The L1 framing is asymmetric. Passive is the default fallback
because its expected return matches the benchmark and its costs
are low and observable. Active is the deviation that must justify
itself: the manager must clear a hurdle equal to the cost
difference plus the tracking-risk penalty. The asymmetry reflects
the realization that net-of-cost average active performance is
zero by construction — winners and losers split the alpha pie
evenly, but the active investor pays fees that passive does not.
**Source:** CFA L1 Curriculum (2022) Vol.6/pp.420-441.

The cost components of the active hurdle each have a structural
origin. Higher fees compensate the manager for research and
implementation effort; higher trading costs reflect the active
manager's higher turnover; higher tax drag reflects the higher
realized capital gains from frequent trading; the tracking-risk
concentration premium reflects the active investor's deviation
from the diversified benchmark in the trade-weighted dimension.
The four components are positive in expectation across active
strategies; the hurdle is therefore strictly positive. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-active-vs-passive-decision.md#mathematical-reasoning)

A specific implication for retail-vs-institutional differentiation:
tax-exempt institutional investors face a lower hurdle than
retail investors with after-tax accounts because tax drag drops
out for the former. The conventional retail-investor conclusion
follows: in broadly-followed segments (large-cap U.S. equity,
developed-market sovereign debt) the efficiency hurdle is high
enough that passive wins on average; in less-covered segments
(small-cap international equity, emerging-market high yield,
micro-cap distressed) the inefficiency hurdle is lower and active
is more often defensible. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.420-441.

### 5.2 The Three Forms of Market Efficiency

A market is informationally efficient if prices reflect all
available information so quickly and completely that no consistent
profit can be made from acting on that information. The CFA L1
framing distinguishes three forms by the information set assumed
to be incorporated. The weak form claims past prices and trading
data are reflected; the semi-strong form claims all public
information; the strong form claims even private information.
**Source:** CFA L1 Curriculum (2022) Vol.6/pp.420-441.

The three forms are nested: strong implies semi-strong implies
weak. Empirical tests show weak-form efficiency approximately
holds for liquid major markets with documented anomalies at the
boundary; semi-strong efficiency is approximately accepted with
post-announcement-drift exceptions; strong-form efficiency is
rejected by insider-trading evidence. The relationship to CAPM is
that the CAPM equilibrium derivation assumes implicit semi-strong
efficiency: documented anomalies are simultaneously evidence
against semi-strong efficiency and evidence against the single-
factor CAPM specification. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-market-efficiency-core.md#mathematical-reasoning)

The empirical evidence cited in the L1 framing is graded rather
than binary. Weak-form efficiency is approximately correct for
liquid major markets — past-price-based strategies deliver returns
close to but not perfectly equal to the unconditional benchmark,
with documented short-horizon momentum and long-horizon reversal
patterns sitting at the boundary. Semi-strong tests use event
studies — examining how prices respond to public news
announcements (earnings surprises, M&A, regulatory rulings); the
broad finding is that prices adjust rapidly (often within minutes)
to public news, with post-announcement drift documented in some
categories. Strong-form tests examine the performance of corporate
insiders and exchange specialists; the broad finding is that
insiders' trades earn excess returns that are economically
significant before transaction costs, falsifying the strong form.
**Source:** CFA L1 Curriculum (2022) Vol.6/pp.420-441.

The weak-form-implies-no-technical-analysis claim is the
practical takeaway for most retail investors: chart patterns,
momentum signals, and mean-reversion plays based on price history
should not earn expected returns above the unconditional
benchmark in liquid markets where the weak form holds. The
semi-strong-form-implies-no-fundamental-analysis claim is
partially borne out empirically — fundamental analysis based on
public information cannot earn expected excess returns when
semi-strong holds, but the post-announcement-drift exceptions
suggest the form is not strictly true. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-market-efficiency-core.md#mathematical-reasoning)

A specific implication for the active-vs-passive decision: under
semi-strong-or-stronger efficiency, expected alpha for a
representative manager is zero, the active hurdle cannot be
cleared in expectation, and passive dominates. Under weak-form
efficiency only, alpha may be available from fundamental analysis
but not from technical analysis. The active manager's job is to
identify segments where even semi-strong efficiency does not hold
— typically less-followed segments with high information
acquisition costs. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.420-441.

### 5.3 Efficiently Inefficient Markets

The Pedersen view is that markets sit between the perfectly-
efficient and chaotically-inefficient extremes at a specific
equilibrium. Prices are inefficient just enough that money managers
can be compensated for the cost and risk of providing liquidity to
the market, and efficient enough that no manager earns excessive
returns. The framing is named "efficiently inefficient" — a
deliberately paradoxical label that captures the equilibrium
nature. **Source:** Pedersen (2015) pp.3-7.

The equilibrium argument decomposes a money manager's expected
gross return into a passive benchmark component and an alpha
component compensating for liquidity provision and risk-bearing
capacity. In equilibrium, fund flows push every active manager to
the capacity edge where net-of-fees alpha is zero, leaving the
manager-investor surplus captured entirely by fees. Documented
anomalies (size, value, momentum, low-vol, quality) are reframed
as risk premia paid to investors who bear the corresponding factor
risks under capital and capacity constraints. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-markets-and-anomalies.md#mathematical-reasoning)

The Grossman-Stiglitz paradox underlies the equilibrium argument.
If prices fully reflected all information, no investor would have
incentive to gather costly information — but then prices could not
actually reflect that information. Pedersen extends the paradox
with the observation that money managers are paid for the service
of providing liquidity and bearing risk, not just for collecting
information. Their profits reflect the equilibrium price of
liquidity — high enough to sustain manager activity, low enough to
deter additional entry. The mechanism that produces the
equilibrium is the demand-pressure / institutional-friction
landscape Pedersen catalogs (commodity producer hedging,
liquidation by capital-constrained funds, regulatory rebalancing,
clientele aversion to illiquid securities). **Source:** Pedersen
(2015) pp.3-7.

The empirical implication Pedersen highlights is that average-
manager underperformance and the existence of skilled managers
are not contradictory — they are simultaneously implied by the
equilibrium. The average manager is capacity-bound and expense-
laden; the skilled manager outperforms net of costs by enough to
justify their fees. The cross-sectional spread of manager skill
generates the empirically observed dispersion in fund returns
even when the average return matches the benchmark net of fees.
The framework also reframes the joint-hypothesis problem: anomaly
tests are simultaneous tests of efficiency and the asset-pricing
model, and the efficiently-inefficient framing accepts the
ambiguity rather than trying to resolve which interpretation is
correct. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-efficient-markets-and-anomalies.md#mathematical-reasoning)

A specific implication for the L1 / extension boundary: the L1-
core efficiency taxonomy in section 5.2 above asks "which form is
empirically supported?" The Pedersen extension here asks "what
equilibrium level of inefficiency is sustained by the cost of
providing liquidity?" The two framings are complementary — Fama's
taxonomy describes the information set; Pedersen's framing
describes the equilibrium that absorbs it. **Source:** Pedersen
(2015) pp.3-7.

## Chapter 6 — Performance Measurement, Active Risk, Anomalies

The closing chapter pairs the symbolic-form definitions of the
Sharpe / Treynor / Information ratios with the active-risk and
tracking-error measurement framework, then closes with the
Pedersen-anchored treatment of active management under capacity
constraints and the empirical cross-sectional anomalies that
populate the multifactor pricing structure. The four sections
together produce the evaluation surface on which the manager-
investor contract is judged ex post. The boundary with future-15
is sharp: ratio definitions and active-risk vocabulary here,
Brinson attribution and GIPS compliance there. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.555-572.

### 6.1 Performance Ratios — Sharpe, Treynor, Information

A performance ratio scales realized excess return by a risk
measure in the denominator. The choice of denominator carries an
implicit assumption about which risk the investor cares about. The
Sharpe ratio uses total volatility (`Sharpe_p = (E[r_p] - Rf) /
sigma_p`); the Treynor ratio uses market beta (`Treynor_p =
(E[r_p] - Rf) / beta_p`); the Information Ratio uses tracking
error against a benchmark (`IR_p = (E[r_p] - E[r_b]) /
sigma_(r_p - r_b)`). **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.555-572.

The Sharpe and Treynor ratios are proportional but not equal on
the CML: `sigma_p = beta_p · sigma_M` there, so substituting
gives `Treynor_p = sigma_M · Sharpe_p`. The two ratios share
the same rank ordering of CML portfolios (since `sigma_M` is a
positive constant) but their values differ by the market-
volatility scale factor. They diverge further when the portfolio
carries idiosyncratic risk: `sigma_p > beta_p · sigma_M` and the
Sharpe ratio falls relative to Treynor. The three ratios are
not interchangeable rankings — the appropriate ratio is picked
by the investor's evaluation question (stand-alone risk vs
systematic-only vs benchmark-relative). [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-performance-ratios-definitions.md#mathematical-reasoning)

The choice of denominator carries an implicit assumption about
the investor's portfolio context. A retail investor putting all
their wealth in one fund cares about total volatility — the
Sharpe ratio is the right tool. An institutional investor blending
many diversified building blocks cares about each building block's
systematic exposure within a CAPM-style framework — Treynor
reframes the same portfolio with beta in the denominator. An
investor comparing an active manager to a passive benchmark cares
about deviation from that benchmark — the Information Ratio
captures exactly that. **Source:** CFA L1 Curriculum (2022)
Vol.6/pp.555-572.

The Information Ratio is the corresponding measure when the
investor's reference is not the risk-free asset but a tracked
benchmark. The active-return numerator and tracking-error
denominator decompose the portfolio's behavior relative to the
benchmark. Under standard assumptions, the maximum achievable IR
governs the manager's value-add net of tracking-error budget.
This is the L1 form of the Grinold-Kahn fundamental-law-of-
active-management framework `IR = IC · sqrt(BR)` (where `IC` is
information coefficient and `BR` is breadth of independent bets);
the deeper formal derivation lives in extension territory.
[Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-performance-ratios-definitions.md#mathematical-reasoning)

A specific implication for ratio comparison: the three ratios are
not interchangeable rankings. A portfolio with low total
volatility but high market correlation may rank well on Sharpe
and Treynor together; a portfolio with low tracking error against
a niche benchmark but high standalone risk may rank well on IR
and poorly on Sharpe. The investor's evaluation question — stand-
alone risk vs systematic-only risk vs benchmark-relative risk —
picks the appropriate ratio. The L1 framing presents all three
simultaneously and leaves the choice to the investor's evaluation
context. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.555-572.

### 6.2 Tracking Error and Active Risk

When a portfolio is evaluated against a benchmark rather than
against the risk-free rate, two new quantities matter: the active
return (portfolio minus benchmark) and the active risk (the
standard deviation of the active-return series, equivalently called
tracking error). Tracking error decomposes as `var(r_p - r_b) =
sigma_p^2 + sigma_b^2 - 2 · rho_(p,b) · sigma_p · sigma_b`.
**Source:** CFA L1 Curriculum (2022) Vol.6/pp.560-572.

A useful identity splits tracking error into a systematic-tilt
component and a residual / selection component: `TE^2 = (beta_p -
1)^2 · var(r_b) + var(epsilon_p)`. The first term is the cost of
loading at a beta different from `1` against the benchmark; the
second is the cost of stock-picking choices within asset-class
allocations. The IPS records a tracking-error budget `TE_max` that
the manager must respect; the budget choice reflects the investor's
belief about manager skill. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-tracking-error-and-active-risk.md#mathematical-reasoning)

The two components of tracking error correspond to two distinct
active-management decisions. Allocation risk arises from a
systematic deviation in beta (or factor loadings more generally)
relative to the benchmark — a tactical equity overweight, a
duration tilt, a credit-quality bias. Selection risk arises from
within-class security choices that introduce idiosyncratic
deviation from the benchmark's holdings — picking specific stocks
inside an equity allocation, picking specific bonds inside a
fixed-income allocation. Each component carries its own expected-
return contribution and its own variance budget; the IPS
tracking-error budget bounds the sum. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.560-572.

When the portfolio is identical to the benchmark, the correlation
is `1` and the volatilities are equal, so the tracking error is
exactly zero. Tracking error is monotonically decreasing in
`rho_(p,b)`: at `rho = 0` it equals the quadrature sum
`sqrt(sigma_p^2 + sigma_b^2)`; at `rho = -1` it reaches the
maximum simple sum `sigma_p + sigma_b`, applicable to inverse /
short benchmark-relative positions where the portfolio is
constructed to move against the benchmark. Real long-only active
portfolios sit near the `rho ≈ +1` corner — high positive
correlation with the benchmark but a small leftover deviation
that drives tracking error nonzero. The choice of benchmark is
therefore decisive: the same portfolio has different tracking
errors against different benchmarks. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-tracking-error-and-active-risk.md#mathematical-reasoning)

A specific implication for evaluation: tracking error and total
volatility are not interchangeable. The tracking error depends on
the correlation between portfolio and benchmark returns, so it
cannot be obtained by subtracting the benchmark's volatility from
the portfolio's volatility. The two-volatility-difference
heuristic is wrong whenever the correlation is below `1`, which
is always the case in practice. The L1 framing emphasizes this
distinction because conflating the two leads to systematic
mis-evaluation of active managers. **Source:** CFA L1 Curriculum
(2022) Vol.6/pp.560-572.

### 6.3 Active Management and Alpha

Evaluating an active manager requires a performance measure sized
to a relevant benchmark, adjustment for risk so high-volatility
strategies are not flattered, and a capacity check so a strategy
that outperforms at small size is not assumed to outperform at
large size. Skill exists, but skill is bounded — a manager who
runs a small strategy profitably may dilute the same edge to
break-even at much larger size. **Source:** Pedersen (2015)
pp.27-38.

The factor-adjusted alpha decomposition writes `r_p - Rf = alpha_p
+ sum_j beta_(p,j) · F_j + epsilon_p`. Genuine skill is measured
by `alpha_p`; factor loadings are passive and replicable by factor
ETFs at low cost. The capacity-bounded alpha relation means
expected after-cost alpha decreases with fund size up to a
saturation point; in equilibrium, fund flows push every manager to
the capacity edge where net-of-fees alpha is zero. The active
hurdle from the L1-core sibling card sharpens to "expected after-
cost-and-after-capacity alpha must beat the cost gap, and the
manager must have unused capacity to deploy the investor's
incremental dollar." [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-active-management-and-alpha.md#mathematical-reasoning)

The Sharpe-IR distinction is sharper than the L1 framing implies.
Sharpe rewards low standalone volatility; IR rewards low tracking
error against the benchmark. A market-neutral strategy that earns
modest returns at low volatility may have high Sharpe but low IR
against a benchmark whose factor exposure differs from the
strategy's. A benchmark-tilted strategy with the same modest
returns and low tracking error may have lower Sharpe (because
volatility is higher) but higher IR. The investor's evaluation
question picks the appropriate ratio, but the Pedersen framework
adds the capacity dimension that neither Sharpe nor IR captures
alone. **Source:** Pedersen (2015) pp.27-38.

The portfolio-construction discipline Pedersen presents in Ch.4
embeds capacity discipline in the optimization itself. Each
position is sized so that the marginal alpha contribution exceeds
the marginal market-impact cost. The `alpha_(i)_per_unit_size`
declines with weight (large positions move the market against the
trader); the `transaction_cost` rises with size and turnover; the
`factor_risk` grows with position concentration. The result is a
position-by-position capacity check: each candidate trade is
sized to its own capacity. The aggregate portfolio's alpha is
bounded by the sum of per-position capacities. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-active-management-and-alpha.md#mathematical-reasoning)

A specific implication for the manager-selection problem: a
manager who is skilled but capacity-saturated cannot benefit the
investor's marginal allocation. The active-vs-passive decision
must therefore include not only "is this manager skilled" but
also "does this manager have unused capacity for my dollar."
Both conditions are necessary for the manager to clear the
investor's hurdle. The L1 framing introduces the hurdle without
the capacity dimension; the Pedersen extension adds it as a
sharpening. **Source:** Pedersen (2015) pp.54-62.

### 6.4 Anomalies and Cross-Sectional Pricing

The cross-sectional anomaly literature documents systematic
average-return differences across stocks sorted on observable
characteristics. Five anomalies receive the most attention: value
(high book-to-market beats low), momentum (medium-term past
winners beat losers), quality (high-profitability low-leverage
firms beat their opposites), low-volatility (low-vol stocks beat
high-vol per unit risk), and size (small-cap beats large-cap with
period-dependent variation). **Source:** Pedersen (2015) pp.87-164.

Each anomaly admits the same algebraic treatment under the
multifactor pricing structure. The factor-mimicking portfolio is a
long-short construction that goes long the high-characteristic
side of the cross-section and short the low-characteristic side;
the factor risk premium `lambda_j` is the realized average of the
long-short return. Specific quantile breakpoints, weighting
schemes, and rebalancing cadences are equity-implementation
choices deferred to future-05. Two interpretive camps exist —
rational-risk-based (anomaly captures a priced macro / state
risk) and behavioral / limits-to-arbitrage (anomaly reflects
systematic mispricing persisting because arbitrage capital is
bounded) — and Pedersen's efficiently-inefficient framing notes
that the empirical implications are similar regardless of which
interpretation is taken. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-anomalies-and-cross-sectional-pricing.md#mathematical-reasoning)

The Fama-French 3-factor model uses market, size, and value as
its three factors; the Carhart 4-factor model extends FF3 by
adding momentum. The post-Cochrane Fama-French 5-factor model
adds profitability and investment factors to the FF3 triple
(omitting momentum; the Carhart 4-factor is the alternative that
retains momentum). Each is a specific specification of the
multifactor pricing structure with the corresponding factors;
each can be expressed in either the expected-return-beta form or
the linear-discount-factor form via the Cochrane Ch.6
equivalence developed in section 3.3. **Source:** Pedersen
(2015) pp.133-158.

The interpretation of the anomaly factor risk premium divides the
asset-pricing literature into two camps. The rational-risk-based
camp treats each anomaly factor as capturing a priced macro /
state-variable risk; the factor return is compensation for
bearing that risk; positive factor premium reflects fundamental
risk premium. Examples in this camp: value as recession risk;
quality as bankruptcy risk; momentum as macro-state-aligned risk.
The behavioral / limits-to-arbitrage camp treats each anomaly as
reflecting systematic mispricing that persists because arbitrage
capital is bounded; the factor premium reflects the cost of
arbitrage rather than risk. Examples: value as overreaction-
correction; momentum as under-reaction; low-vol as lottery-
preference distortion. [Backing card](../.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-anomalies-and-cross-sectional-pricing.md#mathematical-reasoning)

A specific implication for portfolio construction: explicit factor
exposures replace the binary active-vs-passive choice with a
continuum of factor-weighted portfolios. A "smart-beta" portfolio
targets known factor premia at low cost via systematic
construction, sitting between pure passive (market-cap-weighted)
and pure active (manager-discretionary). The L1-core
`pm-active-vs-passive-decision.md` framing treats these as a
hybrid case; the multifactor structure here makes the hybrid
explicit. The boundary with future-05 stays clear: factor-
exposure intuition here, security-level construction (signal
definitions, weighting schemes, rebalancing cadences) there.
**Source:** Pedersen (2015) pp.87-164.

## Closing Note

This volume's six chapters traverse the L1 portfolio-management
surface from anatomy to asset pricing to process to performance
evaluation, supplemented by the Cochrane and Pedersen extension
cards. The 24 backing cards collectively populate the volume's
chapter-section leaves; the per-card frontmatter records every
primary anchor with the appropriate `Vol.6/pp.<N-M>` qualifier
(CFA-core), Cochrane page span (multifactor / SDF extension), or
Pedersen page span (efficient-markets / active-management
extension). Re-open the cards (or the raw PDFs they cite) when a
specific paragraph above warrants the deeper treatment that the
quick-read format necessarily abstracts. **Source:** CFA L1
Curriculum (2022) Vol.6/pp.405-441.

The boundary discipline preserved across the chapters reflects the
v3 plan's explicit deferrals. Equity-factor implementation at the
security level (signal construction, weighting schemes,
rebalancing cadences for the factor-mimicking portfolios) belongs
to future-05; this volume covers the factor-exposure intuition and
the multifactor pricing structure but stops at the implementation
boundary. CDS / CVA / XVA references route to subcorpus 06; Greeks
/ vol-surface / Monte Carlo references route to subcorpus 07;
hybrid-security references route to subcorpus 08; VaR / stress /
generic risk metrics route to subcorpus 11 (closed via v11); private-wealth and
institutional IPS detail defers to future-13; performance
attribution and GIPS defer to future-15; behavioral overlays
defer to future-10. Each boundary reference in the chapters above
points at the specific card or vertical that owns the deferred
content. **Source:** CFA L1 Curriculum (2022) Vol.6/pp.405-441.

The empirical question of which factor model best prices the
cross-section is not settled by the L1 framing or by this volume.
The CAPM is the default reference; documented anomalies suggest
multifactor extensions; Cochrane's SDF lens absorbs all of these
under a single pricing equation. Each model is a specification of
the same underlying mathematical structure. The investor's
practical task is to choose a model whose factor structure aligns
with the investor's risk tolerance and constraint set, then
construct a portfolio whose factor loadings deliver the desired
expected-return profile. The Cochrane and Pedersen extension cards
in Chapter 3 develop the asset-pricing-theory side of this choice;
the L1-process cards in Chapter 4 develop the implementation side.
**Source:** Cochrane (2005) pp.3-31.

A final synthesis note on the volume's structure: the six chapters
trace the portfolio-management surface in dependency order. The
risk-return primitives in Chapter 1 underlie the mean-variance
geometry of Chapter 2; the geometry produces the CAPM and SML;
CAPM and SML extend to multifactor pricing in Chapter 3; the
factor-pricing structure feeds the IPS-driven allocation process
in Chapter 4; the active-vs-passive choice rule in Chapter 5
operates against the multifactor benchmark; the performance
ratios and active-risk measurement in Chapter 6 evaluate the
realized portfolio against its IPS-stated objectives. Each
chapter's content is necessary for the next; together they
constitute the complete L1 portfolio-management surface plus the
Cochrane / Pedersen extension cards that round out the asset-
pricing-theory and active-management depth. **Source:** Pedersen
(2015) pp.3-7.
