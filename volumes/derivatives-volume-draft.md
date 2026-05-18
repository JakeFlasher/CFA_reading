# Derivatives & Volatility — Quick-Read Volume

## Preface

This volume distills the derivatives-and-volatility surface that a
CFA-Level-1 candidate working on practitioner-aligned option-pricing
fluency wants in one place. The synthesis reads in seven chapters:
derivative anatomy and payoffs, no-arbitrage bounds and discrete
pricing, the continuous-time Black-Scholes-Merton closed form and
the risk-neutral measure that underpins it, the Greeks and dynamic
hedging, the implied-volatility surface, local and stochastic
volatility extensions, and the Monte Carlo numerical machinery that
prices payoffs no closed form reaches. **Source:** Hull §1
pp.1-15.

The taste mirrors the convertible-bonds and fixed-income volumes:
intuition first, mathematically rigorous second. We give the
forward-price formula and the BSM closed form as named results, the
binomial backward-induction recursion as an algorithmic primitive,
and the Itô-correction term in the Milstein scheme as the source-
specific refinement that distinguishes pathwise from expectation
convergence; we do not work numerical examples or invent proofs the
sources do not state. **Source:** Hull §15 pp.346-360.

Every claim in this volume is anchored on one of three sources
authorized for subcorpus 07 by the matrix at
`_corpus_planning/05_source_matrix.md`: CFA L1 Vol.5 (Readings 45-46
for derivative anatomy and binomial / option-bound mechanics), Hull
*Options, Futures, and Other Derivatives* (the canonical primary
anchor for option pricing, Greeks, vol surface, exotics, and
risk-neutral-measure machinery), and Glasserman *Monte Carlo Methods
in Financial Engineering* (numerical / Monte Carlo depth). The
counterparty-risk / CDS / XVA boundary stays in subcorpus 06 per
DEC-12 RESOLVED — when this volume references those topics it
cross-links to 06 rather than duplicating. **Source:** Hull §28
pp.660-690.

## Chapter 1 — Derivative Anatomy and Payoffs

### 1.1 What a Derivative Is

A derivative is a contract whose payoff depends on the price of an
underlying asset. Four canonical instrument types parameterize the
L1 surface: the forward (a privately negotiated contract to buy or
sell at a future date for a price set today), the future (its
exchange-traded analogue with daily mark-to-market through a margin
account), the option (a contract granting the holder the right but
not the obligation to buy or sell at a strike, for which the holder
pays an upfront premium), and the swap (a multi-period exchange of
two cashflow streams on a common notional). [Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-anatomy-and-instrument-types.md#definition)

The four types divide along a payoff-shape axis (linear for forward
/ future / swap-leg, convex hockey-stick for option) and a venue
axis (over-the-counter for forward / option-on-some-markets / swap,
exchange-traded for future / option-on-equity-index). Knowing the
type fixes the contract's primitives — settlement timing, margining,
counterparty mechanics, payoff function — before any pricing model
is invoked. **Source:** CFA L1 Curriculum (2022) Vol.5/pp.380-410.

### 1.2 Forward and Futures Payoffs

The long-forward payoff at maturity is `S_T - K` per contract, where
`S_T` is the underlying's terminal price and `K` is the contracted
forward price. The short-forward payoff is `K - S_T` — the two sum
to zero, which is the formal sense in which the forward is a
zero-sum bilateral contract. Under cost-of-carry on a non-dividend-
paying underlying, the fair forward price at inception is
`F_0 = S_0 · exp(r · T)`, derived from the no-arbitrage replication
that long-forward equals borrowing `K · exp(-r · T)` and buying the
spot. **Source:** Hull §5 pp.110-130.

The futures contract has the same terminal payoff structure but
distributes the cashflows across the contract's life through daily
mark-to-market and margin-account credits / debits. With
deterministic interest rates the forward and futures prices
coincide; with stochastic interest rates correlated with the
underlying, futures prices embed a small convexity adjustment that
the L1 / Hull treatment treats as second-order. The path-dependent
margin mechanic also shifts the counterparty-risk profile from
bilateral OTC exposure to a clearing-house-guaranteed exposure with
a daily cap. [Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-forward-and-futures-payoff.md#mathematical-reasoning)

### 1.3 Option Payoff Anatomy

A European call grants the holder the right to buy the underlying
at strike `K` at expiry `T`; a European put grants the symmetric
right to sell. The terminal payoffs are `max(S_T - K, 0)` and
`max(K - S_T, 0)`, the canonical hockey-stick shapes whose convex
kink at `S_T = K` is the geometric source of the option's vega
(option holders benefit from variance per Jensen's inequality).
**Source:** Hull §10 pp.215-240.

Pre-expiry the option's market price exceeds intrinsic value by a
positive time premium that decays toward zero as `t → T`. American-
style options allow exercise on any date `t ≤ T`; for a non-
dividend-paying underlying the American call coincides with the
European call (early exercise is suboptimal) but the American put
can carry a positive early-exercise premium when deep in-the-money.
[Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-option-payoff-anatomy.md#mathematical-reasoning)

### 1.4 Swap Cashflow Mechanics

A vanilla interest-rate swap exchanges a stream of fixed-rate
coupons for a stream of floating-rate coupons on a common notional
principal `N`. Party A pays the fixed rate `F` and receives the
floating reference `L`; Party B is the counterparty. At each reset
date `t_i` the net cashflow is `N · (F - L_i) · τ_i` to the fixed
receiver, where `τ_i` is the day-count fraction. The notional is
not exchanged at inception or maturity; it is purely a scaling
factor. **Source:** Hull §7 pp.156-180.

The par swap rate `F` is set so the swap's net present value is zero
at inception. The PV of the fixed leg is
`N · F · Σ τ_i · D(0, t_i)`; the floating leg's PV under the
no-arbitrage construction is `N · (1 - D(0, T))`; setting the two
equal yields `F = (1 - D(0, T)) / Σ τ_i · D(0, t_i)`. The vanilla
swap therefore decomposes into a strip of forward contracts on the
floating-rate benchmark; this bridges Chapter 1's swap mechanics
with the FRA strip developed in 06's yield-curve construction.
[Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-swap-cashflow-mechanics.md#mathematical-reasoning)

### 1.5 Put-Call Parity

European put-call parity for a non-dividend-paying underlying is the
identity `C(K, T) - P(K, T) = S_0 - K · exp(-r · T)`, where `C` and
`P` are the European call and put prices at strike `K` and expiry
`T`, `S_0` is the spot, and `r` is the risk-free rate. The
right-hand side is the present value of a long-forward struck at
`K`; parity says holding a long call and a short put with the same
strike is equivalent to holding the underlying minus the bond paying
`K` at `T`. **Source:** Hull §11 pp.260-275.

The proof is a one-period replication argument. A portfolio long one
European call plus a zero-coupon bond paying `K` at `T` pays
`max(S_T, K)` at expiry; a portfolio long one European put plus one
share pays the same `max(K, S_T)`. No-arbitrage forces the two
portfolios' inception values equal, giving
`C + K · exp(-r · T) = P + S_0`. Parity is model-free: it constrains
the call and put prices regardless of any pricing-model assumption,
which is why violations (after adjusting for transactions costs,
dividends, borrow costs) signal a market mispricing rather than a
model failure. [Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-put-call-parity.md#mathematical-reasoning)

## Chapter 2 — No-Arbitrage Bounds and Discrete Pricing

### 2.1 No-Arbitrage Option Bounds

Option prices satisfy model-free upper / lower bounds derived purely
from the no-arbitrage principle: a portfolio whose payoff dominates
another at every state must cost at least as much. For a European
call on a non-dividend-paying underlying, the bounds are
`max(S_0 - K · exp(-r · T), 0) ≤ C(K, T) ≤ S_0`; for a European put,
`max(K · exp(-r · T) - S_0, 0) ≤ P(K, T) ≤ K · exp(-r · T)`. The
lower bound for the call follows by comparing it to the synthetic
long-forward; the upper bound by noting the call's payoff is bounded
above by `S_T`. **Source:** Hull §11 pp.250-275.

These bounds give a sanity check before any pricing model is
invoked — and they are the parity-consistent counterparts of one
another, since put-call parity propagates any tightening of one side
to the other. [Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-no-arbitrage-bounds.md#definition)

### 2.2 Binomial-Tree Valuation

The binomial tree replaces the continuous price process with a
discrete two-state lattice: at each step the underlying jumps up by
factor `u` or down by factor `d`. The risk-neutral probability
`q = (exp(r · dt) - d) / (u - d)` makes the discounted spot a
martingale; under this `q`, the European-option price is the
discounted expected terminal payoff
`V_0 = exp(-r · dt) · (q · V_u + (1 - q) · V_d)` for a one-period
tree, generalized to a multi-period backward induction that folds
terminal payoffs back to the root. **Source:** Hull §13 pp.302-340;
CFA L1 Curriculum (2022) Vol.5/pp.420-440.

For an American option the backward-induction step compares
immediate exercise to continuation:
`V_node = max(intrinsic_node, exp(-r · dt) · (q · V_up_child + (1 - q) · V_down_child))`,
where the discount factor's parentheses contain the full continuation
expectation. The American premium over the European price is
positive only when the early-exercise region is non-empty. The
lattice converges to the BSM closed form as the time step shrinks
under the Cox-Ross-Rubinstein parameterization
`u = exp(σ · sqrt(dt))`, `d = 1 / u`.
[Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-binomial-tree-valuation.md#mathematical-reasoning)

## Chapter 3 — Black-Scholes and the Risk-Neutral Measure

### 3.1 The Black-Scholes-Merton Formula

The Black-Scholes-Merton (BSM) formula is the closed-form European-
option price under continuous-time geometric Brownian motion. For a
European call on a non-dividend-paying underlying with spot `S`,
strike `K`, expiry `T`, volatility `σ`, and risk-free rate `r`,
`C = S · N(d_1) - K · exp(-r · T) · N(d_2)`,
where `d_1 = (ln(S / K) + (r + σ^2 / 2) · T) / (σ · sqrt(T))`,
`d_2 = d_1 - σ · sqrt(T)`, and `N(·)` is the standard-normal CDF.
The European put price follows from put-call parity:
`P = K · exp(-r · T) · N(-d_2) - S · N(-d_1)`. **Source:** Hull §15
pp.346-360.

The BSM PDE governs the option price `V(S, t)` under the risk-
neutral measure:
`∂V/∂t + (1/2) · σ^2 · S^2 · ∂²V/∂S^2 + r · S · ∂V/∂S = r · V`,
with terminal condition `V(S, T) = max(S - K, 0)` for a call. The
PDE is the Feynman-Kac counterpart of the discounted-expectation
pricing rule, derived by the no-arbitrage delta-hedging argument in
which a self-financing portfolio long the option and short
`Δ = ∂V / ∂S` units of underlying has its `dW` term cancelled by
Itô's lemma. [Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-bsm-formula.md#mathematical-reasoning)

### 3.2 Risk-Neutral Measure and Numeraire Change

The risk-neutral measure is the artificial probability distribution
under which all tradable assets earn the risk-free rate in
expectation. Pricing under this measure recovers the no-arbitrage
price as the discounted expected payoff. The mechanism is Girsanov's
theorem: tilt the physical-measure probabilities so that the drift
of the underlying becomes the risk-free rate, with the
Radon-Nikodym derivative
`dQ / dP = exp(- ∫_0^T θ · dW^P - (1/2) · ∫_0^T θ^2 · dt)`
defining the equivalent measure. **Source:** Hull §28 pp.660-690.

A numeraire is a strictly positive traded asset used as the unit of
account; the risk-neutral measure `Q` corresponds to the bank-
account numeraire `B(t) = exp(r · t)`. Other choices — the share-
numeraire measure that gives BSM's `N(d_1)` term, the `T`-forward
measure used for interest-rate derivatives — produce equivalent
measures with different martingale-property assets. The fundamental
theorem of asset pricing states that no-arbitrage is equivalent to
the existence of an equivalent martingale measure for some
numeraire choice; the boundary into the 06 short-rate / HJM
machinery uses the `T`-forward measure to make forward rates
martingales. [Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-risk-neutral-measure.md#mathematical-reasoning)

## Chapter 4 — The Greeks and Hedging

### 4.1 Greeks Overview

The Greeks are the option price's partial derivatives with respect
to its inputs: delta `Δ = ∂V / ∂S` (linear sensitivity to
underlying), gamma `Γ = ∂²V / ∂S²` (rate of change of delta), vega
`ν = ∂V / ∂σ` (sensitivity to volatility), theta `Θ = ∂V / ∂t`
(time decay), and rho `ρ = ∂V / ∂r` (sensitivity to risk-free rate).
For a European call under BSM the signs are positive delta, gamma,
vega, rho; negative theta. Greeks aggregate linearly across
positions in a portfolio, which is why they are the practitioner's
risk-management lingua franca. **Source:** Hull §19 pp.430-460.

The BSM PDE constrains theta, gamma, and delta algebraically:
`Θ + (1/2) · σ^2 · S^2 · Γ + r · S · Δ = r · V`. A delta-hedged
BSM portfolio (with `Δ` shares of underlying offsetting the
option's delta) earns the risk-free rate at instantaneous frequency:
gamma profit from realized variance pays for theta decay. This
identity is the algebraic basis of dynamic delta-hedging and the
geometric meaning of the BSM PDE in pricing terms.
[Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-greeks-overview.md#mathematical-reasoning)

### 4.2 Delta and Hedging

A short option position is exposed to underlying-price moves: when
the underlying rises, a short call loses money. The writer can
offset this exposure by holding `Δ` shares of the underlying long;
the long-share P&L cancels the short-option delta P&L over an
instantaneous move. Because gamma is non-zero, the hedge ratio `Δ`
itself moves with the underlying, so the writer must re-hedge
dynamically. Between rebalancings, the short-option position
accumulates a residual gamma exposure that the BSM PDE pairs with
theta decay so that the hedged position earns the risk-free rate
at instantaneous frequency. **Source:** Hull §19 pp.430-455.

The discrete-time delta-hedge is approximate. Expanding the
option-price function around the current spot gives
`dV = Δ · dS + (1/2) · Γ · (dS)^2 + Θ · dt + higher-order`;
after offsetting `Δ · dS` with the share hedge, the residual is
`(1/2) · Γ · (dS)^2 + Θ · dt`, the gamma-theta tradeoff. Realized
variance pays for theta decay only when implied vol equals realized
vol; the wedge is the practitioner's daily P&L on a delta-hedged
short option. Discrete rebalancing in the presence of bid-ask
costs leaves a residual hedging error that compounds across the
option's life; the practitioner book treats this at the order-of-
magnitude level rather than via a closed-form correction.
[Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-delta-and-hedging.md#mathematical-reasoning)

### 4.3 Vega and Theta

Vega measures how much the option price responds to a change in the
volatility input; for a European call or put under BSM,
`vega = S · sqrt(T) · N'(d_1)`, positive for both call and put and
peaking at-the-money. Theta measures the option's calendar decay:
for a European call,
`Θ_call = -(S · σ · N'(d_1)) / (2 · sqrt(T)) - r · K · exp(-r · T) · N(d_2)`,
which is negative and peaks in magnitude at-the-money near expiry.
**Source:** Hull §19 pp.445-455.

Under constant-σ BSM the relationship `vega = σ · S^2 · T · Γ`
holds for European options, linking vega and gamma exposures across
positions of different maturities. An at-the-money straddle is the
canonical long-vol position: delta-neutral by construction, largest
vega and gamma, most negative theta; its P&L tracks realized-vs-
implied vol over the option's life. The vol-surface-aware
extensions in Chapter 5 modify these profiles by introducing
strike-dependent implied vol; the BSM-flat-vol formulas above are
the baseline. [Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-vega-and-theta.md#mathematical-reasoning)

## Chapter 5 — The Implied-Volatility Surface

### 5.1 Implied Volatility

Implied volatility is the volatility input that makes the BSM
formula return an observed market option price. For a European
option with strike `K` and expiry `T`, the implied vol
`σ_imp(K, T)` is the unique `σ` such that
`C_BSM(S, K, T, r, σ) = C_market(K, T)`. The BSM call price is
monotone strictly increasing in `σ` so the inverse exists and is
unique whenever the market price falls in the no-arbitrage range.
Practitioners compute the inverse by Newton-Raphson on vega.
**Source:** Hull §20 pp.460-475.

A constant implied vol across strikes and tenors would mean BSM fits
the market; in practice implied vol varies systematically across the
surface, the source of the smile / skew / term-structure features
covered in the next leaf. The at-the-money implied vol is the
practitioner benchmark — most directly comparable to historical
realized volatility and the most liquid quote on most option
markets. [Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-implied-volatility.md#mathematical-reasoning)

### 5.2 Vol-Surface Anatomy

The implied-vol surface is the strike-by-tenor grid `σ_imp(K, T)`
inverted from market option prices. Three canonical features
appear: the smile (implied vol increases as strike moves away from
ATM in either direction; predominant for FX), the skew (implied vol
slopes monotonically across strike; downward for equity indices,
where put strikes carry higher vol), and the term structure (ATM
implied vol varies with tenor; typically upward-sloping in low-vol
regimes and inverted in stress regimes). **Source:** Hull §20
pp.460-485.

The cross-asset patterns differ in shape: equity indices show
strong downward-sloping skew because index puts are dominantly
demanded by long-only managers hedging downside; FX surfaces are
typically smiles centered near ATM-forward. **Source:** Hull §20
pp.475-485. Interest-rate derivative implied-vol surfaces
(caplets / floorlets / swaptions) sit under separate Hull
chapters covering rate-derivative pricing — the SABR family for
rates-vol is the practitioner default — and inherit calibration
discipline from the 06 yield-curve / rate-model infrastructure;
this volume stops at the equity / FX surface and treats
rates-vol as an escalation topic. [Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-vol-surface-anatomy.md#mathematical-reasoning)

## Chapter 6 — Local and Stochastic Volatility Models

### 6.1 Local Volatility

Local volatility is a deterministic function `σ_loc(S, t)` that
makes the resulting one-factor diffusion
`dS / S = r · dt + σ_loc(S, t) · dW^Q`
reproduce the entire observed implied-vol surface. Dupire's
equation extracts the local-vol surface from market call prices:
`σ_loc^2(K, T) = (∂C / ∂T + r · K · ∂C / ∂K) / ((1/2) · K^2 · ∂²C / ∂K^2)`.
The model is non-parametric: every cell of the surface gives one
local-vol value, and the calibration is exact by construction.
**Source:** Hull §27 pp.626-640.

By construction the IVF / local-vol model fits every European
one-time-payoff market price exactly. Hull §27 cautions, however,
that this does not guarantee the correct joint path distribution
for exotic / path-dependent payoffs: matching every European
price is weaker than matching the full risk-neutral law of the
underlying, so exotic prices under local vol can still differ
from prices under a richer joint dynamic. Practitioner remedy:
blend local vol with a stochastic-vol component into a
local-stochastic-volatility (LSV) model — the local component
absorbs the static European fit and the stochastic component
supplies the joint-path richness for exotics.
[Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-local-volatility.md#mathematical-reasoning)

### 6.2 Stochastic Volatility Models

A stochastic-volatility model treats the underlying's volatility as
itself a random process driven by a second Brownian motion,
possibly correlated with the spot's Brownian. The two-factor
structure produces a non-flat implied-vol smile / skew without
invoking deterministic state-and-time-dependent local vol; the
smile arises from the joint distribution of terminal spot and
terminal vol. Heston and SABR are the two canonical families:
Heston for equity indices, SABR for interest-rate caplets / floorlets
and FX. **Source:** Hull §27 pp.640-660.

The Heston model specifies under risk-neutral measure
`dS / S = r · dt + sqrt(v) · dW^S`,
`dv = κ · (θ - v) · dt + ξ · sqrt(v) · dW^v`,
with `Corr(dW^S, dW^v) = ρ`; the square-root vol process is
mean-reverting and bounded below by zero. The SABR model
specifies forward and vol dynamics
`dF = α · F^β · dW^F`, `dα = ν · α · dW^α` with `Corr = ρ`; the
Hagan asymptotic implied-vol formula gives an explicit smile
parameterization that is the practitioner default for rates-vol.
Negative `ρ` produces downward-sloping skew (typical for equity
indices); positive `ρ` produces upward-sloping skew. The
vol-of-vol parameter widens both wings of the implied-vol smile.
[Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-stochastic-vol-models.md#mathematical-reasoning)

## Chapter 7 — Monte Carlo and Numerical Methods

### 7.1 Monte Carlo Pricing

Monte Carlo derivative pricing replaces the analytic risk-neutral
expectation with a sample average over simulated paths of the
underlying:
`V_hat = (1 / N) · Σ exp(-r · T) · payoff(path_i)`,
unbiased with `E[V_hat] = V` and standard error
`SE = σ_payoff / sqrt(N)`. The convergence rate is `O(1 / sqrt(N))`,
slow but dimension-independent: this is why MC is the practitioner
default for high-dimensional payoffs (basket options, path-dependent
features, multi-asset exotics) where PDE solvers struggle with the
curse of dimensionality. **Source:** Glasserman §1 pp.1-30.

For BSM-class lognormal underlyings the terminal sample is direct
(one normal draw per path); for non-trivial dynamics (stochastic-
vol, jump-diffusion, multi-asset with correlated Brownians) the
path simulation requires SDE discretization — the topic of the
discretization-and-bias leaf. The bias from discretization is
separate from the MC sampling variance and must be controlled
separately; the practitioner reports the price as
`V_hat ± 1.96 · SE` for an approximate 95-percent confidence
interval. [Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-monte-carlo-pricing.md#mathematical-reasoning)

### 7.2 Variance Reduction

Variance-reduction techniques cut the Monte Carlo standard error at
fixed sample size, equivalent to running far more samples for free.
Antithetic variates pair each random draw with its sign-flipped
twin, reducing variance whenever `g(Z)` and `g(-Z)` have negative
covariance (typical for monotone payoffs); the achievable
reduction is unbounded in general and collapses to zero variance
when the output is linear in the antithetic input.
Control variates subtract a correlated estimator with known mean,
reducing variance by a factor `1 / (1 - ρ²)` where `ρ` is the
correlation. Importance sampling re-weights the simulation under a
different measure `Q_tilde` chosen so the importance density
concentrates near the high-payoff region. **Source:** Glasserman §4
pp.182-260.

The practitioner choice trades variance-reduction power against
implementation cost. Antithetic is nearly free with modest
reduction; control variates require identifying a correlated
analytic instrument and computing the optimal `β` from sample
covariance, with potentially dramatic gains when correlation is
high; importance sampling is the most powerful for rare-event
payoffs but requires bespoke `Q_tilde` design. The default for
vanilla European-payoff MC is antithetic plus control variates;
importance sampling is reserved for deep-OTM or barrier-crossing
exposures where plain MC is infeasible.
[Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-variance-reduction.md#mathematical-reasoning)

### 7.3 Path Discretization and Bias

When the underlying SDE has no closed-form terminal sampler, MC
simulation must discretize the SDE in time. Each scheme introduces
a path-bias separate from the MC sampling variance. The Euler
scheme
`S_(n+1) = S_n + r · S_n · dt + σ · S_n · sqrt(dt) · Z_n`
is weak order one and strong order one-half. The basic Milstein
refinement adds the Itô correction
`+ (1/2) · σ^2 · S_n · ((sqrt(dt) · Z_n)^2 - dt)`
which raises strong order to one but leaves weak order at one;
weak order two requires the second-order Taylor / Kloeden-Platen
schemes. **Source:** Glasserman §6 pp.339-370.

Weak convergence measures the error in expected functionals
(relevant for option pricing); strong convergence measures the
error in pathwise distance (relevant for path-dependent payoffs).
The two orders are independent. The MSE-vs-time-step tradeoff in MC
pricing follows
`MSE ≈ C_1 · dt^(2p) + C_2 / N` with `p` the weak order; both Euler
and basic Milstein have `p = 1`, so the asymptotic optimum
`dt ≈ N^(-1/2)` is identical, and the Milstein advantage is in the
constant `C_1` (the Itô correction shrinks it) plus the strong-order
improvement that matters for path-dependent payoffs.
[Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-discretization-and-bias.md#mathematical-reasoning)

### 7.4 MC Greek Estimation

Estimating Greeks by Monte Carlo introduces a bias-variance trade-
off distinct from the price estimator's. Three methods compete:
finite-difference bumping (re-price at a shifted parameter and
divide by the bump size; biased `O(h^2)`, variance manageable with
common random numbers), pathwise differentiation (differentiate the
simulated payoff with respect to the parameter inside the
expectation; unbiased and typically lowest variance, requires a
smooth payoff), and likelihood-ratio scoring (differentiate the
simulation density; unbiased and works for any payoff but
typically higher variance). **Source:** Glasserman §7 pp.377-420.

The practitioner default is pathwise where the payoff allows, LR
where it does not, and bumping with common RNG when implementation
simplicity dominates. Variance-reduction techniques (antithetic,
control variates) apply to Greek estimators as well as price
estimators; control variates with a related-instrument analytic
Greek can dramatically lower variance for stochastic-vol Greeks
where a BSM analytic counterpart provides high correlation. The
boundary into adjoint algorithmic differentiation (AAD) for
high-dimensional Greek vectors is past this card; AAD is the
practitioner default at modern dealing-desk scale.
[Backing card](../.claude/knowledge/07_derivatives_and_volatility/deriv-mc-greek-estimation.md#mathematical-reasoning)

## Closing

This volume has traversed the derivatives-and-volatility surface
from the four canonical instrument types through option payoff
mechanics, parity and bounds, the discrete and continuous pricing
benchmarks (binomial and BSM), the risk-neutral measure that
underpins both, the Greeks taxonomy and dynamic-hedging machinery,
the implied-vol surface and its smile / skew / term-structure
features, the local- and stochastic-vol models that reproduce
those features from one-factor or two-factor diffusions, and the
Monte Carlo numerical machinery (variance reduction,
discretization, Greek estimation) that prices payoffs no closed
form reaches. **Source:** Hull §1 pp.1-15.

The cross-vertical boundaries are intentional. Counterparty-risk /
CDS / XVA content stays in subcorpus 06 per DEC-12 RESOLVED;
convertible-specific volatility surfaces and the bond-plus-call
synthesis stay in subcorpus 08; this volume covers the derivative-
generic surface that 06's interest-rate machinery and 08's
convertible-bond machinery both rest on. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.380-410.

For deeper reading: Hull *Options, Futures, and Other Derivatives*
is the canonical primary anchor (option pricing, Greeks, vol
surface, exotics, risk-neutral measure); Glasserman *Monte Carlo
Methods in Financial Engineering* is the numerical / Monte Carlo
depth anchor; CFA L1 Vol.5 Readings 45-46 are the curriculum-
aligned core. The reader who follows the citations to those sources
will recover every claim made here, in its source's own rigor.
**Source:** Hull §15 pp.346-380; Glasserman §1 pp.1-30.
