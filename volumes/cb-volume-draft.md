# CFA Quick-Read — Convertible Bonds: A Specialty Volume

## Preface

A convertible bond (CB) is a hybrid security: a corporate bond that
embeds the holder's right to convert into the issuer's common shares
on a contracted schedule. The hybrid nature places the convertible at
the intersection of fixed income, derivatives, and credit risk; that
intersection is exactly what gives the instrument its analytic
richness and what motivates this specialty volume. The volume's
backing material is the curated card layer at
[`.claude/knowledge/08_convertible_bonds/`](../.claude/knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md#intuition);
every claim in the chapters below carries either an inline `**Source:**`
to a primary PDF or an anchored relative-path link to the backing card.
**Source:** Calamos (2003) §1 pp.3-30.

This volume is intuition-first but mathematically rigorous. The
governing taste is "definitions and asymptotic arguments yes, plug-
and-chug arithmetic no" — see the project's
[`CLAUDE.md`](../CLAUDE.md#critical-rules) for the deliberate exclusion
of worked numerical examples, which forces the reader's mental model
to track what changes with `S`, `σ`, `r`, `δ`, `K_c`, `T`, and `h`,
rather than confirming a single point estimate.
**Source:** Calamos (2003) §1 pp.3-30.

## Chapter 1 — Structure and Mechanics

This chapter develops the structural primitives of a convertible bond as a hybrid bond-plus-option instrument: anatomy and the cash-flow ladder, the mechanics of the embedded conversion right, issuer call and holder put protection, mandatory and exotic structures that flip option ownership, plus the issuer-motives and investor-clientele framing that anchors the secondary market. The per-section primary sources are aggregated in the chapter overview index. [Backing card](../.claude/knowledge/08_convertible_bonds/_chapter_overviews.md#chapter-1-overview).

### 1.1 What a Convertible Is at Issuance

A convertible bond is a corporate bond with a fixed face `F`, a
coupon rate `c`, a maturity `T`, and an embedded conversion right
that lets the holder exchange the bond for `q = F / K_c` shares of
the issuer's common stock at the conversion strike `K_c` from the
conversion-eligible date until maturity (or earlier exercise). The
prospectus also records the call schedule, the put schedule (if any),
the dividend protection convention, and the anti-dilution adjustment
rules.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md#definition).

The holder's cash-flow stream consists of periodic coupons until the
earlier of conversion or default, plus one of (a) face redemption at
`T` if the bond is held to maturity unconverted, (b) `q · S(τ)` worth
of shares if the holder converts at time `τ`, (c) the call price
`K(τ_call)` if the issuer calls and the holder accepts the cash, or
(d) the recovery PV `R · F` if the issuer defaults at `τ_default`
before either option-related exit.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md#mathematical-reasoning).

### 1.2 The Conversion Feature

The holder's conversion right is an embedded **American call** on
`q · S(t)` with strike `F`. The continuation value comparison is the
free-boundary problem: convert when the immediate exchange value
`q · S(t)` exceeds the convertible's continuation value
`V_continue(S, t)`, otherwise hold. The conversion ratio `q = F / K_c`
is held constant at issuance but is adjusted by anti-dilution
provisions for stock splits, share issuance below `K_c`, and (in
some prospectuses) cash dividend payments above a threshold.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md#definition).

The early-conversion threshold is **not** unconditional: the rational
holder converts when `q · S(t) ≥ V_continue(S, t)`, where
`V_continue` is the convertible's continuation value computed under
the issuer-call / holder-put / credit-spread / volatility constraints.
The threshold is the smooth-pasting point of the underlying
continuation-value PDE — value matching plus slope matching jointly
pin the boundary. The dividend-vs-coupon comparison
`δ · S > c · F / q` is a leading-order practitioner heuristic for the
no-call / no-put / stable-credit / European-style baseline, but it is
a heuristic, not the boundary condition itself.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md#mathematical-reasoning).

### 1.3 Issuer Call and Holder Put Provisions

A typical convertible adds two extra embedded options: the issuer's
right to call the bond at price `K(t)` after a non-call period (a
**hard call**) or after a parity-trigger condition (a **soft call**),
and the holder's right to put the bond back at `P_put(t_put)` on a
contracted put-eligible date.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-call-and-put-protection.md#definition).

The bond-plus-call decomposition then carries two extra option terms:
the issuer's call is a short call on the convertible's continuation
value `V_continue` (struck at `K`); the holder's put is a long put on
`V_continue` (struck at `P_put`). The joint exercise boundary is
solved by the credit-aware tree because the embedded options are
written on `V_continue` rather than on `q · S` directly.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-call-and-put-protection.md#mathematical-reasoning).

### 1.4 Mandatory vs Optional Convertibles

The convertibles introduced above are **optional**: holder discretion
governs conversion. A separate family of **mandatory convertibles**
(PEPS, ACES, DECS, ELKS) forces conversion at maturity into a
variable number of shares, defined by a piecewise rule on `S(T)`
against two thresholds `L < U`. The decomposition flips: the holder
is short the upside above `U` (a short call to the issuer) and long
exposure below `L` (a long put from the issuer).
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-mandatory-vs-optional-conversion.md#definition).

The mandatory's coupon `c_mand` is higher than the optional's `c_opt`
for the same issuer because the holder must be compensated for
selling the upside. The instrument exhibits **maximum concavity**
within `[L, U]` rather than the convexity that defines optional
convertibles in the balanced regime.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-mandatory-vs-optional-conversion.md#mathematical-reasoning).

### 1.5 Mandatory and Exotic Structures

The mandatory family extends well beyond the basic two-threshold
PEPS / DECS payoff: ACES adds a contingent-conversion gate, ELKS
adjusts the participation rate within `[L, U]`, exchangeable
convertibles convert into a third-party issuer's shares, and bank-
issued **contingent capital instruments (CoCos)** force conversion
when a regulatory-capital trigger is breached. Each variant adds a
named option position on top of the base structure.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-mandatory-and-exotic-structures.md#definition).

The optional family also has exotic variants: **refix / reset**
structures periodically reset the conversion strike to the
prevailing share price (clamped to a contractual floor and ceiling);
**contingent-conversion** structures gate the holder's option on a
parity threshold (typically 130% of `K_c`); and **cap-and-floor**
structures explicitly bound the conversion-ratio adjustment.
Pricing each variant reduces to the canonical optional-CB tree
with the named option-position adjustment layered on top.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-mandatory-and-exotic-structures.md#mathematical-reasoning).

### 1.6 Issuer Motives

Why issue a convertible rather than straight debt or equity? Four
practitioner motives appear in the literature: **coupon savings**
(below-straight-bond coupons in exchange for potential dilution),
**delayed-equity issuance** (selling shares at a future-higher price
via the conversion premium), **information-asymmetry signaling**
(under Stein-style models, convertibles signal moderate confidence in
future cash flow), and **distressed funding access** (mandatory
convertibles are issuable when the straight-bond market is gated).
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-issuer-motives.md#definition).

The structuring problem is to minimize the issuer's all-in funding
cost subject to investor demand for a specific risk/reward profile.
The implicit embedded-call premium is the PV of the coupon savings
between straight-debt and convertible coupons over the bond's life.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-issuer-motives.md#mathematical-reasoning).

### 1.7 Investor Clientele

The convertible market is **clientele-segmented**: arbitrage funds
hedge gamma against a delta-hedged stock leg, dedicated long-only
funds buy for the asymmetric upside-with-bond-floor profile, real-
money buy-and-hold investors source convertible exposure as a
balanced fixed-income / equity hybrid, and retail buyers (especially
in China) chase coupon income and conversion optionality at
exchange-listed prices.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-investor-clientele.md#definition).

Each clientele's flow elasticity is qualitatively different —
arbitrage funds respond quickly to borrow tightness and vol crashes,
real-money rebalances on calendar intervals, retail tracks share-
price moves and strong-call announcements. Practitioners read
secondary-market discounts to fundamental value as clientele-flow
imbalance signals; the empirical regularity is that arbitrage-fund
unwinds in stress regimes widen the discount while dedicated long-
only inflows in stable bulls narrow it.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-investor-clientele.md#mathematical-reasoning).

## Chapter 2 — Valuation Models

This chapter develops the valuation lower bounds (parity, bond floor, conversion premium gap), the special-case bond-plus-call decomposition identity that closes the European non-default case, and the three production pricing engines that handle the general case — the credit-augmented binomial tree, the PDE with three free boundaries, and the Longstaff-Schwartz Monte Carlo. The per-section primary sources are aggregated in the chapter overview index. [Backing card](../.claude/knowledge/08_convertible_bonds/_chapter_overviews.md#chapter-2-overview).

### 2.1 Parity, Bond Floor, and the Conversion Premium

Two natural lower bounds anchor the convertible's value: the
**parity** (or conversion value) `q · S(t)`, which is the equity-side
exit value; and the **bond floor** (or investment value) `B(t)`,
which is the credit-risky straight-bond PV of the contracted coupons
and face. The convertible's price `V(S, t)` is bounded below by the
maximum of the two: `V(S, t) ≥ max(q · S(t), B(t))`.
[Backing card on parity](../.claude/knowledge/08_convertible_bonds/cb-parity-and-conversion-value.md#definition);
[backing card on bond floor](../.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md#definition).

The **conversion premium** is the practitioner-quoted gap
`V(S, t) − q · S(t)`, expressed as a percentage of parity. It is
positive in the balanced and bond-floor-dominated regimes and
collapses toward zero as `S → ∞` (deep-ITM, where the embedded call
is worth its intrinsic value plus negligible time value) or as the
issuer-call gate approaches.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-conversion-premium.md#definition).

### 2.2 Bond-Plus-Call Decomposition

In the special case of a non-callable, non-puttable, non-defaultable,
**European-conversion** convertible, the price decomposes into a
straight-bond floor plus a Black-Scholes-Merton call on `q · S` with
strike `F`: `V(S, t) = B(t) + q · c(S(t), K_c, σ, r, δ, T-t)`. This
is the canonical identity that practitioners reach for first, even
though real convertibles satisfy it only approximately because of
American conversion, callable provisions, and credit risk.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-payoff-decomposition-bond-plus-call.md#definition).

The decomposition fails for callable / credit-risky convertibles
because the embedded options must be evaluated against the
convertible's own continuation value `V_continue` rather than against
`q · S` directly. The fix is the credit-aware tree (Section 2.3) or
the equivalent PDE with free boundaries (Section 2.4).
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-payoff-decomposition-bond-plus-call.md#mathematical-reasoning).

### 2.3 Credit-Aware Binomial Tree

The standard CRR (Cox-Ross-Rubinstein) tree for the underlying share
is augmented with a third **default branch** at each node, with
risk-neutral probability `h(t) · Δt` per step (where `h(t)` is the
hazard rate), absorbing the convertible to its recovery PV `R · F`.
The remaining two branches (up and down) carry the surviving
risk-neutral probabilities `p · (1 − h Δt)` and `(1 − p) · (1 − h
Δt)` respectively.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-binomial-tree-valuation.md#definition).

Backward induction at each non-terminal node computes the
continuation value as the discounted expected next-step value, then
takes the maximum against immediate-conversion `q · S_k` and the
holder-put floor `P_put(t_k)`, then takes the minimum against the
issuer-call cap `K(t_k)`. The decision at each node mirrors the
free-boundary problem and replaces the special-case bond-plus-call
identity with a credit-aware fixed-point iteration.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-binomial-tree-valuation.md#mathematical-reasoning).

### 2.4 PDE and Free Boundaries

As `Δt → 0` and `N → ∞`, the credit-aware CRR tree converges to a
credit-augmented Black-Scholes-Merton PDE for `V(S, t)` with three
free boundaries: holder-conversion at `S^*_conv(t)`, issuer-call at
the call-price-binding boundary, and holder-put at the put-price-
binding boundary. The PDE adds a `−(r + h) · V` discount term and a
`+h · R · F` recovery-accrual term to the standard BSM operator.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-pde-and-free-boundary.md#definition).

The smooth-pasting condition at `S^*_conv(t)` enforces continuity of
both value and slope: `V(S^*_conv, t) = q · S^*_conv` and
`∂V/∂S |_{S = S^*_conv} = q`. Together value matching and smooth
pasting pin the boundary; `S^*_conv(t)` shifts with issuer calls,
holder puts, credit spreads, volatility, and the dividend-vs-coupon
trade-off. In the simplified no-call / no-put / stable-credit
European setting, the dividend-yield-vs-coupon-yield comparison is
a leading-order intuition for early conversion, but it is a heuristic,
not the boundary condition itself.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-pde-and-free-boundary.md#mathematical-reasoning).

### 2.5 Monte Carlo for Path-Dependent Triggers

Soft-call triggers and other path-dependent provisions are awkward
in the tree because each node collapses paths; the standard fix is
to augment each node with a trailing-window count, at quadratic
state-size cost. Monte Carlo simulation handles path dependence
naturally — each simulated path carries its own trigger history —
at the cost of harder American-exercise pricing, which is solved
by the **Longstaff-Schwartz regression-on-paths** algorithm.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-monte-carlo-pricing.md#definition).

The MC pricer simulates `M` paths forward, then sweeps backward
regressing next-step discounted continuation values on basis
functions of the current state; on in-the-money paths the
regression-implied continuation is compared to immediate exercise.
Default events are handled by an independent Bernoulli draw per
step, terminating the path at recovery PV. The tradeoff against
the tree is convergence rate — `O(1/√M)` for MC vs `O(1/N)` for
the tree on European payoffs — but MC dominates when path
dependence or stochastic vol is in play.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-monte-carlo-pricing.md#mathematical-reasoning).

## Chapter 3 — Credit Component

This chapter develops the credit machinery a convertible inherits from being subordinated debt: the hazard-rate / credit-spread translation, the structural-versus-reduced-form choice of default model, the practitioner credit-vs-equity decomposition, the credit-side Greeks, and the stressed-credit erosion of the bond floor. The per-section primary sources are aggregated in the chapter overview index. [Backing card](../.claude/knowledge/08_convertible_bonds/_chapter_overviews.md#chapter-3-overview).

### 3.1 Credit-Spread Machinery and the Hazard Rate

The hazard rate `h(t)` is the instantaneous risk-neutral default
intensity; the survival probability is
`P^Q(τ > t) = exp(− ∫_0^t h(u) du)`. The practitioner-quoted credit-
triangle approximation `s ≈ h · (1 − R)` lets pricing systems map
between observed bond yield spreads `s` and the hazard rate
consumed by the credit-aware tree.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-credit-spread-machinery.md#definition).

The hazard rate may itself be modeled as **equity-coupled**:
`h(t) = h_0 · (S_0 / S(t))^η` for some positive elasticity `η`,
which produces the practitioner's empirical fingerprint of rising
default risk as the share price falls. This coupling is the
structural origin of the **double-signed gamma** dynamic discussed
in Section 3.4.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-credit-spread-machinery.md#mathematical-reasoning).

### 3.2 Default Models and Recovery Conventions

Two default-model families are in use: **structural** (Merton-style,
where default arises endogenously when the firm's asset value falls
below a debt-trigger barrier) and **reduced-form** (intensity-based,
where default is the first jump of a Poisson process with intensity
`h(t)`). Three recovery conventions are in use: **face-value**
(`R · F`), **market-value** (`R · V_pre-default`), and
**Treasury-value** (`R · D_rf · F`).
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-default-and-recovery.md#definition).

The face-value-recovery / reduced-form-intensity combination is the
most common production choice for convertible-bond pricing because
of its simplicity and direct compatibility with the credit-aware
tree's default branch. Practitioner-quoted convertible recovery
rates cluster at `R = 30%-40%` for senior unsecured issues; the
default of `R = 35%` is standard absent issuer-specific data.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-default-and-recovery.md#mathematical-reasoning).

### 3.3 Credit/Equity Decomposition and Regime Classification

Practitioners report a `credit_pct` / `equity_pct` split that
classifies the convertible as bond-floor-dominated, balanced, or
equity-dominated. The split is well-defined whenever the embedded-
option leg is non-negative and the bond leg is bounded below by
recovery PV; together these guarantee `0 ≤ credit_pct ≤ 1`.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-credit-vs-equity-decomposition.md#definition).

The split's asymptotics mirror the parity-vs-bond-floor regime
analysis: as `S → ∞` the equity leg dominates and `credit_pct → 0`;
as `S → 0` with stable credit, the bond leg dominates and
`credit_pct → 1`; near `S ≈ K_c`, the split is roughly even and the
"balanced CB" classification applies. Stressed credit complicates
the split because both legs shrink simultaneously.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-credit-vs-equity-decomposition.md#mathematical-reasoning).

### 3.4 The Bond Floor in Stressed Credit

The straight-bond PV `B(t)` decomposes into a survival cashflow PV
and a recovery PV; when issuer credit deteriorates, `B(t)` collapses
toward the recovery PV. This collapse is what produces the
**double-signed gamma** dynamic: under joint share-price-and-credit
stress, the convertible's gamma can flip sign relative to a
constant-credit pricing model, because the bond-floor cushion and
the equity-side exposure shrink simultaneously.
[Backing card on bond floor](../.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md#mathematical-reasoning);
[backing card on credit-spread machinery](../.claude/knowledge/08_convertible_bonds/cb-credit-spread-machinery.md#mathematical-reasoning).

The arbitrageur's response is to purchase separate single-name
credit-default-swap protection or short the issuer's straight bonds,
sized to neutralize the residual bond-leg exposure to spread
widening. This is the practitioner's standard hedge against
double-signed gamma; without it, the delta-hedged convertible
position carries an unhedged credit term.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md#mathematical-reasoning).

## Chapter 4 — Equity Component

This chapter develops the equity-side machinery — the option Greeks viewed from the convertible's perspective with vega and theta dominant in the deep-equity regime, the implied-volatility surface that prices the embedded American call across the convertible's strike-and-maturity profile, and the equity-asymptote behavior of the credit-vs-equity allocation. The per-section primary sources are aggregated in the chapter overview index. [Backing card](../.claude/knowledge/08_convertible_bonds/_chapter_overviews.md#chapter-4-overview).

### 4.1 Convertible Greeks

The convertible's first-order and second-order risk sensitivities
are the standard option Greeks specialized to the embedded-call leg
plus the bond-leg contribution: delta `Δ = ∂V/∂S`, gamma
`Γ = ∂²V/∂S²`, vega `ν = ∂V/∂σ`, rho `ρ = ∂V/∂r`, theta
`Θ = -∂V/∂(T-t)`, dividend epsilon `ε = ∂V/∂q_div`, and borrow psi
`ψ = ∂V/∂b`. Under the special-case bond-plus-call identity, the
Greeks decompose linearly into bond-leg and call-leg contributions.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md#definition).

The decomposition fails for callable / credit-risky issues; the
Greeks are then computed numerically from the credit-aware tree by
finite differences. The asymptotic behavior is consistent with the
dual-floor inequality: `S → ∞` gives `Δ → q`, `Γ → 0`, `ν → 0`;
`S → 0` with stable credit gives `Δ → 0`, `Γ → 0`, `ν → 0`;
`S ≈ K_c` puts all Greeks at peak magnitude.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md#mathematical-reasoning).

### 4.2 Volatility Surface as the Embedded-Call Input

A single-vol Black-Scholes input is incomplete because real-world
equity vol varies with strike (smile / skew) and with maturity (term
structure). The practitioner-quoted choice is to use the listed-
equity-option implied vol at the closest `(K_c, T)` point on the
surface, with linear interpolation as needed; historical realized
vol serves as a sanity check, and a credit-equity-coupled adjustment
addresses the equity-coupled-hazard regime.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-volatility-surface.md#definition).

The smile-aware extension of the bond-plus-call identity replaces
the single-vol call with an integrated price across strikes near
`K_c` weighted by a Carr-Madan / Breeden-Litzenberger replication
kernel. In production, the credit-aware tree consumes node-level
vols sliced from the calibrated surface, sidestepping the closed-
form integral.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-volatility-surface.md#mathematical-reasoning).

### 4.3 Asymptotic Equity Regimes

The three asymptotic regimes — bond-floor-dominated (`S ≪ K_c` with
stable credit), balanced (`S ≈ K_c`), and equity-dominated
(`S ≫ K_c`) — differ in which lower bound binds, which Greek is at
peak magnitude, and which embedded option is most valuable. The
dual-floor inequality `V ≥ max(q · S, B)` holds across all three
regimes; the conversion premium and the credit/equity ratios
classify which side is binding.
[Backing card on Greeks](../.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md#mathematical-reasoning);
[backing card on credit-equity decomposition](../.claude/knowledge/08_convertible_bonds/cb-credit-vs-equity-decomposition.md#mathematical-reasoning).

The volatility-surface chapter complements this asymptotic story:
the relevant surface point shifts as the share price moves, so the
convertible's effective vega is a moneyness-conditional quantity
rather than a constant. Practitioners track the moneyness-vol-curve
slice rather than a single-vol bump.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-volatility-surface.md#mathematical-reasoning).

## Chapter 5 — Arbitrage Strategies

This chapter develops the convertible-arbitrage playbook — the delta-hedged long-CB position, the gamma-scalp P&L generated by hedge rebalancing, the multi-leg P&L attribution across delta/gamma/vega/theta/borrow legs, and the relative-value screens that rank candidate names across an issuer universe. The per-section primary sources are aggregated in the chapter overview index. [Backing card](../.claude/knowledge/08_convertible_bonds/_chapter_overviews.md#chapter-5-overview).

### 5.1 The Delta-Hedged Long-CB Position

The canonical convertible-arbitrage trade is long a CB and short
`Δ_S = Δ × N / 100` shares of the underlying stock, where `N` is
the share count per face and `Δ` is the convertible's delta. The
short neutralizes the first-order equity exposure; the residual
exposure is dominated by the convertible's positive gamma, which
generates P&L through dynamic rebalancing as the share price
oscillates.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md#definition).

The strategy was first formalized by Thorp and Kassouf for warrants
in 1967 and adapted to convertible bonds throughout the 1980s-2000s
practitioner literature. The position is typically financed at the
arbitrage book's marginal funding rate `r_fund` and rebalanced as
`Δ_S` evolves; the rebalancing trades mechanically harvest gamma.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md#mathematical-reasoning).

### 5.2 P&L Attribution: Gamma, Vega, Theta, Borrow

Decomposing the position's instantaneous P&L using a Taylor
expansion of `V(S, σ, t)` and substituting the delta-cancellation
identity yields the canonical attribution: gamma scalp
`½ · Γ · σ² · S²`, vega P&L `ν · ∂σ/∂t`, theta drag `Θ`, coupon
income `c · F`, dividend leg `−q_div · M · Δ_S · S`, and borrow cost
`−b · M · Δ_S · S`. The break-even realized vol `σ_BE` solves the
zero-sum equation among these components.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md#mathematical-reasoning);
[Greeks card](../.claude/knowledge/08_convertible_bonds/cb-greeks-delta-gamma-vega.md#mathematical-reasoning).

When realized vol over the holding period exceeds `σ_BE` (and the
implied vol used to compute Greeks does not move adversely), the
trade earns positive expected P&L. The classical "long realized,
short implied" volatility trade is the practitioner's mental model,
adapted to the convertible setting.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md#mathematical-reasoning).

### 5.3 Credit-Stress Hedging and Double-Signed Gamma

Under double-signed-gamma stress, the realized gamma differs from
the constant-credit Greek used to set the hedge, and the
arbitrageur picks up an unhedged credit term. The standard fix is
to purchase single-name CDS or short the issuer's straight bonds,
sized to neutralize `B(t)` exposure to spread widening.
[Backing card on arbitrage strategy](../.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md#mathematical-reasoning);
[backing card on bond floor](../.claude/knowledge/08_convertible_bonds/cb-bond-floor-investment-value.md#mathematical-reasoning).

In the distressed regime (`S ≪ K_c`), the bond-floor exposure
dominates and the short-stock leg shrinks toward zero; the trade
becomes a credit play unless explicit credit hedges have been
booked. Practitioners typically unwind or add credit hedges before
reaching this regime to avoid the unhedged credit exposure.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-arbitrage-strategy.md#mathematical-reasoning).

### 5.4 Relative-Value Screens

Cross-issuer **relative-value screens** rank convertibles within a
peer group by deviation from a fundamental fair value. The four
practitioner-quoted screens are: adjusted conversion premium
(corrected for dividend protection, time-to-maturity, and call
schedule), credit/equity ratio comparison against peer-group mean,
implied-vs-realized vol gap, and the parity-spread to bond-floor
metric. Outliers (typically `|z| > 1.5` across the peer group)
become the shortlist for case-by-case fundamental review.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-relative-value-screens.md#definition).

The four screens are not orthogonal — adjusted conversion premium
and the IV-RV gap are highly correlated, and the credit/equity
ratio depends on parity, the bond floor, and the embedded-call
vega. The practitioner's mental model is to use them jointly,
within a peer group classified by credit rating, sector,
geography, and convertible-structure family. Crisis regimes
make screens noisy; stable bulls produce convergence across
peers and narrow z-scores.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-relative-value-screens.md#mathematical-reasoning).

## Chapter 6 — Chinese-Market Practice

This chapter develops the China-onshore (可转债) market's distinctive mechanics in 3 baseline sections (trading mechanics + strong-call rules + downward conversion) plus 10 v13a-authored sections covering the regulatory mechanics layer (CSRC disclosure timing, SSE/SZSE exchange-rulebook layer, exchange-rule-side settlement conventions), distressed-CB practice (workout taxonomy + post-2014 default cohort attribution), game-theoretic clause layer (不赎回承诺 / 强赎博弈 / 下修博弈 signaling), Chinese-onshore CB arbitrage strategy regimes (Zhang+Feng T/T+1 conversion-arbitrage under 融资融券), and the HKEX offshore listing regime (Ch.16 + Ch.28 convertible-securities chapters) contrasted against China-onshore CSRC/SSE/SZSE. The per-section primary sources are aggregated in the chapter overview index. [Backing card](../.claude/knowledge/08_convertible_bonds/_chapter_overviews.md#chapter-6-overview).

### 6.1 Onshore Trading Mechanics

China onshore convertibles (可转债) trade with three distinguishing
mechanics relative to US-listed CBs: T+0 settlement (a CB bought
today can be sold today, unlike T+1 stocks), face conventions (every
issued bond has a fixed RMB face; one lot is ten bonds at one-手 =
10-张), and intraday-suspension price-limit rules (no hard daily
cap, but suspensions trigger at practitioner-quoted thresholds).
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md#definition).

The T+0 vs T+1 settlement asymmetry between bond and stock changes
the arbitrageur's cash-flow timing but not the steady-state hedge
math. Same-day round-trip is allowed for the bond; the matching
short-stock leg cannot be unwound the same day.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md#mathematical-reasoning).

### 6.2 Strong-Call (强赎) Rules

The China onshore strong-call provision is gated on a parity-
trigger condition typically quoted as "15 of the last 30 trading
days at ≥130% of `K_c`". Once triggered, the issuer's announcement
gives holders a roughly month-long window to convert; remaining
bonds are redeemed at face. The clause is the structural
mechanism that mid-life converts the average China-onshore CB into
equity.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-call-redemption-rules.md#definition).

The post-trigger holder decision is the screw-clause comparison: if
parity exceeds the par redemption price, rational holders convert;
otherwise they accept par. With the trigger set at 130% of `K_c`,
parity is roughly 130% of face at trigger time, so conversion
dominates absent dividend, share-price collapse, or liquidity
distress during the notice window.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-call-redemption-rules.md#mathematical-reasoning).

### 6.3 Downward Conversion (下修)

The 下修 clause lets the issuer's board propose lowering `K_c`
after a stretch of share-price weakness; the proposal must pass a
shareholder vote (typically two-thirds majority excluding
convertible holders). The proposal is gated on a trigger threshold
(`30 of last 30 days closing < 80% × K_c` is typical) and the new
strike is floored at the maximum of the recent 20-day and 1-day
average share prices.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-downward-conversion.md#definition).

The board's first-order condition trades dilution at the margin
against the avoided-put PV. The empirical regularity is that 下修
votes pass when the issuer is approaching a put-eligible date and
the put strike is close to par — the board lowers the strike to
make conversion the equity-likely outcome rather than face cash-
redemption stress.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-downward-conversion.md#mathematical-reasoning).

### 6.4 Onshore Distressed-CB Practice

The post-2014 Chinese-CB distressed-workout taxonomy escalates
through 6 rungs: 条款博弈 (clause gaming) → 提前赎回 (early
redemption) → 引入战投 (strategic investor) → 债务重组 (debt
restructuring) → 破产清算 (bankruptcy liquidation) → 退市联动
(delisting linkage). Each rung carries distinct recovery
implications; the 退市新规 regime governs the delisting-trigger
mechanics that feed the post-2014 default cohort.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-distressed-workouts.md#definition).

The substantive public CB default cohort is concentrated in
2024-2025 named events (搜特转债, 鸿达转债, 蓝盾转债, 岭南转债,
中装2). The 4-stage life-cycle credit-risk taxonomy
(pre-issuance / issuance / monitoring / event-of-default)
provides the per-issuer attribution framework. The 2027
maturity-cliff projection of the early-2024 issuance vintage is
a forward-looking risk-attribution signal.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-default-cohort-attribution.md#definition).

### 6.5 Regulatory Mechanics — CSRC Disclosure + Exchange Rules + Settlement Conventions

CSRC Disclosure Standard No. 60 governs prospectus disclosure
cadence + disclosure-content standards for CB clause adjustments
(向下修正 / 强赎 / 回售). The standard sets the regulatory-filing
timing constraints that shape issuer behavior across the CB
lifecycle.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-csrc-disclosure-timing.md#definition).

The SSE / SZSE exchange-rulebook layer adds 4 components on top
of generic trading mechanics: intraday price-limit + temporary-
suspension triggers, investor-suitability gate, risk-disclosure
prerequisite, and algorithmic-trading reporting. The rulebook
layer is enforced at the matching engine.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-exchange-price-limit-suitability-rules.md#definition).

The exchange-rule-side settlement conventions codified by SSE +
SZSE rules cover: full-price quotation, same-day round-trip
trading and transfer, public-CB multilateral net settlement,
private-CB transaction-by-transaction gross settlement, and
ex-interest treatment. CSDC-side operational depository details
remain outside the cited PDFs' scope.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-csdc-settlement-mechanics.md#definition).

### 6.6 Game-Theoretic Clauses — 不赎回承诺 + 强赎博弈 + 下修博弈 Signaling

The 不赎回承诺 mechanism: when the strong-call trigger (15-of-30
at 130%) arms, the issuer may publicly commit not to call for a
stated window (3-6 months in practice). The disclosure is
enforceable through securities-disclosure law. The commitment
maps to a temporary cap on the issuer-call hazard rate.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-no-call-commitments.md#definition).

The 强赎博弈 strategic decision: when the trigger arms, the
issuer chooses between Option A (pull call) / Option B (commit
not to call) / Option C (silent let-trigger-pass). The decision
trades funding-need PV vs retained-optionality PV vs signaling
cost. The empirical 2021 57% no-call statistic indicates
Option-B dominance when issuers have adequate liquidity.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-strong-call-game-theory.md#definition).

The 下修博弈 strategic / signaling layer extends the mechanical
strike-lowering clause: issuer optimization over dilution-PV vs
coupon-savings-PV vs put-avoidance-PV; holder vote-window
decision; asymmetric-information signaling channel (the act of
proposing 下修 reveals issuer-side information about future
share-price trajectory).
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-downward-reset-signaling.md#definition).

### 6.7 T/T+1 Conversion-Arbitrage Strategy Regimes (Zhang+Feng 2014)

Zhang+Feng (2014) decompose Chinese CB investment strategy into 2
regime cases by 融资融券 short-borrow availability. Strategy A
(shortable underlying): T-day close buy CB + same-day convert +
same-day 融券 short stock + T+1 repay with converted shares;
same-day 融券 LOCKS the stock sale price at T-day P_s and removes
overnight stock-price risk. Strategy B (non-shortable underlying):
T-day close buy CB if spread > threshold λ + same-day convert +
T+1 sell converted stock; directional with T+1 overnight gap risk.
The clause-structure filter (no-put-back AND no-mandatory-下修
AND no-dividend-conversion-adjustment) identifies cohorts that
exhibit reliable mean-reversion.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-t-plus-zero-arbitrage.md#definition).

### 6.8 HKEX Offshore Listing Regime — Ch.16 + Ch.28

The HKEX Main Board Listing Rules carry two convertible-securities
chapters: Ch.16 (Convertible Equity Securities) and Ch.28
(Convertible Debt Securities). Both share a 3-component template:
Exchange-approval gate + underlying-shares-listed-or-recognised
constraint + alteration-of-terms approval. Ch.28 §28.02 adds the
debt-vs-equity conflict rule: convertible-debt securities must
comply with both debt-securities and underlying-equity-securities
requirements; equity rules prevail in conflict. The HKEX regime
contrasts with the China-onshore CSRC + SSE/SZSE + shareholder-
vote framework.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-hkex-offshore-cb-comparison.md#definition).

### 6.9 Topics Reserved for Future Expansions

Two Chinese-CB-adjacent topics are explicitly **out-of-scope** for
this volume and are flagged here so future expansions have a clear
referent. **Behavioral CB anomalies** — issuance-timing,
clientele-flow, and signaling treatments that draw on behavioral-
finance models — are deferred to subcorpus 10's future-10
behavioral-finance expansion. **Cross-border investor-access
mechanisms** (Bond Connect Southbound, Stock Connect cross-listings,
QFII / RQFII channels) span market-microstructure and regulatory
machinery beyond the listing-rule comparison treated in Section 6.8
and are deferred to a future cross-vertical extension; both items
remain out-of-scope at the v13a/v13b closure boundary per the
out-of-scope frontmatter on the cited HKEX card.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-hkex-offshore-cb-comparison.md#intuition)

### 6.10 SZSE 2025 Convertible-Bond Self-Regulation Update (v18)

The SZSE 上市公司自律监管指引第15号 (2025 年修订) narrows the issuer-side
discretion surface and disambiguates the holder-side same-day processing
order relative to the still-controlling 2022 SZSE trading rule: treasury /
repurchased shares are newly admitted as share-source for conversion
(alongside new-issue shares), interest-payment events require
3-5-trading-day pre-announcement, and §32 codifies the holder-side
fixed-sequence processing order for same-day CB applications on the
same position — `交易或者转让` (trading/transfer) FIRST, then `回售`
(put-back), then `转股` (conversion), then `转托管` (custody-transfer)
LAST, with redemption explicitly NOT in the sequence. The full
mechanics are in
[`cb-china-szse-2025-cb-self-regulation-update`](../.claude/knowledge/08_convertible_bonds/cb-china-szse-2025-cb-self-regulation-update.md#definition).
**Source:** SZSE Guideline 15 (2025) §1-§4 + §32 pp.1-12.

### 6.11 CSDC Settlement-Depth: Shanghai 2023 and Shenzhen 2025 Operational Layering (v18)

The depository-side CSDC operational layer adds two structurally
distinct depository-native mechanics that sit below the SSE/SZSE
exchange-rule layer covered in §6.6 — directional CB transfer
(定向 CB) for non-exchange-matched position moves, and restricted-
vs-unrestricted CB share-nature classification enforced at the
depository level — plus the depository's operational implementation
of the SZSE Guideline 15 §32 holder-application fixed-sequence
processing order (trading/transfer → put-back → conversion →
custody-transfer; redemption is NOT in the sequence and flows
through a separate issuer-account-to-holder-account channel). Full
treatment in
[`cb-china-csdc-settlement-depth-2023-2025`](../.claude/knowledge/08_convertible_bonds/cb-china-csdc-settlement-depth-2023-2025.md#definition).
**Source:** CSDC Shanghai (2023) §1-§3 pp.1-30; CSDC Shenzhen (2025-03) §1-§3 pp.1-30; SZSE Guideline 15 (2025) §32 pp.11-12.

### 6.12 Chinese CB Demand-Side: Asset-Management Regulation and Fund Suitability (v18)

The 2018 PBOC 资管新规 (银发〔2018〕106号) ended the implicit-guarantee
era of bank wealth-management products by mandating NAV-based product
valuation, which crystallized the 固收+ product class as the principal
incremental buyer of Chinese CBs. The 2025-10-29 中国银河证券
fund-suitability re-rating issued the first explicit allocator-side
reclassification of CB-heavy bond funds out of the medium-low risk
tier into the medium tier. Card surface in
[`cb-china-asset-management-regulation-and-fund-suitability`](../.claude/knowledge/08_convertible_bonds/cb-china-asset-management-regulation-and-fund-suitability.md#definition).
**Source:** 中国银河证券 (2025-10-29) §1-§3 pp.1-17; PBOC 资管新规 (Dec 2018) §1-§3 pp.1-8.

### 6.13 China vs Asian Equity-Linked Products Comparative (v18)

The Clifford Chance Guide to Equity-Linked Products in Asia Pacific
2e (Feb 2025) places the Chinese onshore CB alongside three other
Asia-Pacific equity-linked product regimes that all share the
embedded-option CB structural pattern: Japanese 新株予約権付社債
(structurally an embedded-option CB named per 会社法 Companies
Act convention; the 分離型 detachable-warrant variant is a
separate Japanese product line excluded from this comparison
per the backing card), Hong Kong convertible debt under HKEX
Listing Rules Ch.28 (Anglo-American pattern), and Singapore
convertible securities (SGX-ST listed). The Chinese CB is the
most issuer-friendly of the four with mandatory 下修 reset and
强赎 trigger features absent in the other three jurisdictions. Card
surface in
[`cb-china-vs-asian-equity-linked-comparative`](../.claude/knowledge/08_convertible_bonds/cb-china-vs-asian-equity-linked-comparative.md#definition).
**Source:** Clifford Chance APAC 2e (Feb 2025) §1-§4 pp.1-30.

## Chapter 7 — Chinese-CB Trading Strategy Playbook

This chapter pivots from Chapter 6's regulatory and corporate-action
mechanics to the strategist-side reasoning that retail and prosumer
Chinese-CB investors actually use to size, time, and rotate their
holdings under the post-2017 issuance regime. The six sections below
draw on two Snowball-KOL-tradition source streams admitted as
quotable primaries in the master matrix: 安道全's 三线—复式 framework
(2023 3ed) and 饕饕海 + 优美 + 定风波's 攻守 retail handbook (PDF
edition). The chapter covers issuance-class framing (CB vs EB),
buy-side / sell-side discipline at the per-CB level (三线—复式 +
复式兌现), defensive screening across the listed universe (双低),
event-driven game-theoretic tactics around 下修 events (下修博弈),
and portfolio-level diversification discipline (摊大饼). Each
strategy explicitly defers to the Chapter 6 mechanics card it sits
on top of, and the per-section Out-of-scope discipline keeps the
strategy/mechanics boundary clean.
[Backing card](../.claude/knowledge/08_convertible_bonds/_chapter_overviews.md#chapter-7-overview).

### 7.1 CB vs Exchangeable Bond — Asymmetric Down-Reset Incentive

The CB-vs-EB framing develops 攻守's "牛市都一样，熊市大不同"
observation: convertible bonds and exchangeable bonds trade nearly
indistinguishably during bull regimes when both instruments behave
as bond-plus-call hybrids, but they diverge sharply in bear regimes
because of a structural asymmetry in shareholder incentives on
downward conversion. A CB's controlling shareholder is the issuing
firm itself, which benefits from a lower conversion strike because
the resulting equity dilution displaces a put-back cash outflow.
**Source:** 攻守 (2020) Ch.3 §11 pp.61-62.

An EB's controlling shareholder is the holding parent that pledged
shares of an operating subsidiary; this party prefers NOT to convert
because conversion reduces their controlling stake. The shareholder-
incentive asymmetry produces a population-level pattern: most CBs
eventually trigger downward conversion or strong-call exit, while
most EBs run to maturity without conversion, even when economically
out-of-the-money. The card lays out the operational consequences
(typical put-back periods, two-thirds vote thresholds, settlement
conventions) and frames the asymmetry as a structural input to
issuer-class expected-value comparison.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-cb-vs-eb-comparison.md#definition).
**Source:** 攻守 (2020) Ch.3 §10-§11 pp.58-62.

### 7.2 三线—复式 Per-CB Buy and Sell Discipline

安道全's 三线—复式 framework collapses per-CB position management to
three buy-side **price** lines and one sell-side trigger line, all
derived from a 安全—弹性 (safety-elasticity) reading of the
prospectus and credit profile. The three buy-side thresholds —
建仓线 (initial entry), 加仓线 (add-on), 重仓线 (heavy load) —
descend monotonically and partition the price axis into four
regions where the prescribed action is buy little / buy more / buy
much more / buy all-in. A sell-side line near the strong-call
trigger (typically near 130 RMB) collapses the decision space to
three states (买买买 / 等等等 / 卖卖卖) per CB.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-three-line-duplex-strategy.md#definition).
**Source:** 安道全 (2023 3ed) Ch.3 pp.97-115.

The per-CB capital cap is split into thirds across the three buy-
side lines; 安全—弹性双佳 (safety-and-elasticity-both-good) CBs may
receive larger allocations within the cap, while 弹性差 (low-
elasticity) names are capped tightly. The total-portfolio band
across all positions follows the same three-region structure: many
positions in the 建仓 region keep total deployed capital low; many
positions in the 加仓 region drive deployed capital into the middle
band; many in the 重仓 region push toward fully deployed. The 复式
overlay (Ch.5 §10) explicitly suppresses intraday over-trading by
collapsing the 等等等 region to a no-action default — the framework
trades fewer decisions for clearer ones.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-three-line-duplex-strategy.md#mathematical-reasoning).
**Source:** 安道全 (2023 3ed) Ch.3 pp.115-149; Ch.5 §10 pp.200-213.

### 7.3 复式兌现 Holder-Side Sell-and-Buy-Back Around 强赎

The 复式兌现 (duplex realization) tactic operationalizes the three-
line framework's sell-side line at the strong-call trigger. The
discipline rests on three elements: selling at the trigger price
(typically near 130 RMB) to lock in the strong-call cash-out;
re-entering at a lower cost on below-trigger dips if the same CB
retains structural appeal; and rebuilding the position at a higher
unit cost if a more attractive candidate appears after commitment.
The asymmetry in the empirical distribution of Chinese-CB price
paths (most CBs eventually touch the trigger) makes the rule
robust without requiring issuer-specific forecasts.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-forced-redemption-tactics-2020s.md#definition).
**Source:** 安道全 (2023 3ed) Ch.5 §10 pp.198-213.

The 2018-2022 周报撷英 (weekly-note retrospective) entries in Ch.5
provide the historical record from which the tactic is induced.
Each entry covers a named CB's life-cycle through the trigger
window and assesses the realized P&L of the sell-at-trigger + buy-
back-on-dip rule against alternative disciplines (hold-through-
strong-call, hold-and-convert-and-sell-stock). The retrospectives
are illustrative, not prescriptive; the card explicitly defers
specific per-CB worked tactics to the source per Critical Rule 1.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-forced-redemption-tactics-2020s.md#mathematical-reasoning).
**Source:** 安道全 (2023 3ed) Ch.5 pp.171-220.

### 7.4 双低 Defensive Screen on Price ∩ Premium

The 双低 (double-low) screen is 攻守's defensive composite-score
ranking on (price ∩ premium). The base form computes a per-CB score
`双低数值 = 价格 + 溢价率 × 100` where price is the CB's market
price and premium is the conversion premium as a decimal fraction;
the ×100 scaling balances the units so that both inputs contribute
comparably to the composite. The author picks the smallest 5–20
names by 双低数值 as the basket, which structurally places the
selected names in 象限 3 (low-price ∩ low-premium) of the price-
premium plane — the defensive quadrant.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-double-low-strategy.md#definition).
**Source:** 攻守 (2020) Ch.4 §7 pp.74-75.

A swap-discipline rule replaces a held name when a candidate name's
双低数值 is at least 5 units lower, which keeps turnover low while
the screen still tracks the universe. An adjustable form
`转债价格 × X + 100 × 转债溢价率 × Y` lets a user tilt toward
defensive (higher X, lower Y) or aggressive (lower X, higher Y);
the default `(X, Y) = (1, 1)` recovers the base form. The cited
2017-12-29 → 2020-03-06 backtest window reports the 双低 前十指数
(top-10-双低 index) outperforming both the 国证转债 and 沪深 300
benchmarks; the card defers specific per-name returns to the source
per Critical Rule 1. The strategy is a defensive screen — not a
cross-issuer relative-value arbitrage, which lives in
cb-relative-value-screens.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-double-low-strategy.md#mathematical-reasoning).
**Source:** 攻守 (2020) Ch.4 §7 pp.75-76.

### 7.5 下修博弈 Event-Driven 3-Category Taxonomy

The 下修博弈 (downward-revision-game) strategy taxonomy
complements Chapter 6's mechanics card (cb-china-downward-
conversion) and signaling-game card (cb-china-downward-reset-
signaling) with a 3-category event-driven framework for selecting
candidates. Category 1 — 被动下修 (passive downward revision) —
targets issuers facing put-back pressure on long-out-of-the-money
CBs nearing put-eligibility; the issuer revises down to displace
the put-back cash outflow. The candidate filter requires the CB to
be at least 4 years since listing AND conversion value below 70 RMB.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-downward-revision-game-strategy.md#definition).
**Source:** 攻守 (2020) Ch.4 §6 pp.71-73.

Category 2 — 主动下修 (active push-to-conversion) — targets issuers
whose controlling shareholder benefits from converting CB to
equity at a lower strike; bank CBs with PB > 1 are the prototypical
case, where the conversion improves the issuer's capital ratio
without requiring fresh capital raise. Selection criteria filter
on age (≥ 4 years), share-price proximity to the 下修 trigger,
正股 PB > 1 (ideally > 1.3), and controlling-shareholder absence
of incentive conflicts. Category 3 — 特殊事件博弈 (special events)
— targets PRC Company Law Article 177 capital-reduction events
that trigger put-back rights the issuer settles via 下修. The
strategy reads cleanly as a state-space taxonomy of who-initiates-
why, with per-category selection criteria; it does NOT replace the
mechanics or signaling-game machinery — it sits on top of them.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-downward-revision-game-strategy.md#mathematical-reasoning).
**Source:** 攻守 (2020) Ch.4 §6 pp.71-73.

### 7.6 摊大饼 Multi-Strategy Retail Basket Discipline

摊大饼 ("spreading the pancake") is 攻守's portfolio-level
diversification discipline that folds multiple per-CB screens
into one combined basket rather than committing to a single
screen. The rule has three structural caps known as 三个尽可能
(three "as-many-as-possibles"): maximum strategy types within one
basket (combine 双低 with 下修博弈 with 强赎博弈 etc.), maximum
name count tied to a capital tier, and single-name weight cap
generally ≤ 5% of basket capital.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-basket-diversification-strategy.md#definition).
**Source:** 攻守 (2020) Ch.4 §9 pp.83-84.

The four governing principles tighten the discipline: 筛选分散
(screen-then-diversify), 不做预测 (no forecasting), 低频轮动 (low-
frequency rotation), 小步调仓 (small-step rebalancing). These
principles distinguish 摊大饼 from a Calamos-style cross-issuer
desk-arbitrage: 摊大饼 is a long-only retail basket with
explicit name-count and single-name caps, NOT a cross-sectional
mispricing screen looking for fair-value gaps. The boundary
discipline matters because the structural distribution of
Chinese CBs concentrates on strong-call exit (most CBs touch
the trigger eventually), so a basket of many low-price-low-premium
names captures the right-tail terminal payoff while diversifying
issuer-specific tail risk.
[Backing card](../.claude/knowledge/08_convertible_bonds/cb-china-basket-diversification-strategy.md#mathematical-reasoning).
**Source:** 攻守 (2020) Ch.4 §9 pp.84-86.

## Closing Note

The convertible's analytic richness comes from its hybrid nature:
the bond floor sets a credit-risky lower bound, the parity sets an
equity-side lower bound, and the embedded options (American
conversion, issuer call, holder put, possibly mandatory conversion
or downward conversion) layer on top. The card layer at
[`.claude/knowledge/08_convertible_bonds/`](../.claude/knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md#intuition)
captures each piece in dependency order; the chapters above weave
the cards into a single narrative without restating their
derivations.
**Source:** DeSpiegeleer et al. (2014) §1-§4 pp.20-200.

This volume is intentionally a quick-read: a reader who has
internalized the cards and the asymptotic regimes should be able to
diagnose any new convertible's regime from `(S, K_c, F, c, T, σ, h,
R)` alone, without computing a single price. Plug-and-chug
arithmetic adds nothing to the mental model; the rigor lives in the
definitions, the inequalities, and the asymptotic arguments.
**Source:** Calamos (2003) §1 pp.3-30.
