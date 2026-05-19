# CFA Quick-Read — Fixed Income and Credit: A Curriculum-Core Volume

## Preface

Fixed-income and credit are the curriculum-core counterparts to the
convertible-bonds specialty volume: where convertibles synthesize
debt and equity, this volume builds the debt-only foundation and
extends it through credit-derivative pricing and counterparty-risk
machinery. The volume's backing material is the curated card layer
at
[`.claude/knowledge/06_fixed_income_and_credit/`](../.claude/knowledge/06_fixed_income_and_credit/fi-bond-anatomy-and-cashflows.md#intuition);
every claim in the chapters below carries either an inline
`**Source:**` to a primary PDF or an anchored relative-path link to
the backing card. **Source:** CFA L1 Curriculum (2022) Vol.5/pp.5-30.

This volume is intuition-first but mathematically rigorous. The
governing taste is "definitions and asymptotic arguments yes,
plug-and-chug arithmetic no" — see the project's
[`CLAUDE.md`](../CLAUDE.md#critical-rules) for the deliberate
exclusion of worked numerical examples, which forces the reader's
mental model to track what changes with `c`, `T`, `y`, `D_mod`,
`s`, `h`, and `R` rather than confirming a single point estimate.
**Source:** CFA L1 Curriculum (2022) Vol.5/pp.110-150.

The nine chapters below mirror the volume outline at
[`volumes/cfa-quick-read-fi-volume-outline.md`](./cfa-quick-read-fi-volume-outline.md).
Each chapter synthesizes a small group of backing cards into a
coherent narrative; readers wanting more depth open the linked
cards directly. The v15 06-FI extension folded eight
Tuckman+Serrat 3e cash-bond practitioner cards into Chapters 6 and
8 and introduced Chapter 9 (MBS Specialty) anchored on
Davidson+Levin 2014; the v13a Round-10 cross-vertical
companion `fi-chinese-cb-recovery` appears in Chapter 4 as the
Chinese-CB-recovery extension to the reduced-form default
machinery. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.5-30.

## Chapter 1 — Bond Anatomy and Yield Mathematics

This first chapter assembles the conceptual primitives the rest
of the volume invokes: the bullet-cashflow structure of a vanilla
bond, the yield-to-maturity / price relationship, the spot / par
/ forward triplet that decomposes the curve, the duration /
convexity sensitivities that compress price-yield exposure into
two numbers, and the classical term-structure theories
(expectations, liquidity preference, segmented markets). These
five foundations underwrite every embedded-option, securitization,
and credit construct later in the volume; the per-section primary
sources are recorded in the chapter overview index.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md#chapter-1-overview)

### 1.1 What a Vanilla Bond Is at Issuance

A vanilla fixed-coupon bond is a contractual stream: the issuer
borrows `F` (the face value) at issuance and promises the holder a
periodic coupon `(c / freq) · F` plus the principal `F` at legal
maturity `T`. The indenture also fixes seniority in the capital
structure and may add issuer-call or holder-put rights as
side-options.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-bond-anatomy-and-cashflows.md#definition).

The pre-default cashflow stream is `{(c / freq) · F at each coupon
date, F + (c / freq) · F at T}` for a bullet bond with annual
coupon rate `c` paying at frequency `freq`. Default risk is
parameterized separately by the issuer's credit quality and only
enters the cashflow analysis through the recovery branching of
Chapter 4.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-bond-anatomy-and-cashflows.md#mathematical-reasoning).

### 1.2 Yield and Price Mechanics

A bond's price is the discounted sum of its contractual cashflows;
its yield-to-maturity (YTM) is the single discount rate that
flattens the term structure to that single value, equating the
present-value sum to the observed price. Price and YTM are
inverse representations of the same information. **Source:** CFA
L1 Curriculum (2022) Vol.5/pp.110-150.

Discount-factor invariance means any pricing formula expressed in
discount factors `D(t)` admits both a zero-rate representation
`D(t) = exp(-z(t) · t)` and a yield representation
`D(t) = (1 + y/m)^(-m·t)`. The two coincide only for a flat term
structure; the zero-rate view is closed under linear combinations
of bonds while the YTM view is not. **Source:** CFA L1 Curriculum
(2022) Vol.5/pp.130-150; Hull §4 pp.84-95.

The flat (clean) price excludes accrued interest since the last
coupon date; the full (dirty) price includes it. Markets quote
flat prices and exchange dirty prices at settlement.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md#definition).

### 1.3 Spot, Par, and Forward Curves

Three rate curves describe the same term-structure surface: the
spot rate `z(t)` discounts a single cashflow at horizon `t`; the
par rate `c(T)` is the coupon rate that prices a fixed-coupon
bond at par for tenor `T`; the forward rate `f(t_1, t_2)` is the
no-arbitrage rate implied between two future horizons. They are
three views of the same discount-factor function `D(t)`.
**Source:** CFA L1 Curriculum (2022) Vol.5/pp.130-160.

Given any of the three curves, the others are recoverable by
no-arbitrage algebra. The spot curve is the additive primitive;
the forward curve is the marginal rate; the par curve is the
practitioner-quoted form. When the spot curve is upward-sloping,
the forward curve lies above it; flat curves coincide; inverted
curves push forwards below spots.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md#mathematical-reasoning).

### 1.4 Duration and Convexity

Duration is the first-order sensitivity of bond price to yield:
modified duration `D_mod` measures the percentage price change
per unit yield change, and Macaulay duration is the cashflow-
weighted average time to receive each cashflow. Convexity is the
second-order correction: the actual price-yield curve is convex,
so a linear duration estimate under-prices large yield moves in
either direction. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.250-300.

The first-order Taylor expansion gives
`ΔP / P ≈ -D_mod · Δy + (1/2) · C · (Δy)^2`; the second term is
the convexity correction, always non-negative for vanilla bonds.
For a bullet bond with a positive coupon, longer maturity, lower
coupon, and lower yield each push duration upward; embedded
options break the symmetric expansion and require effective
duration via shock.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-duration-and-convexity.md#mathematical-reasoning).

### 1.5 Term-Structure Theories

The yield curve's shape is interpreted by three classical
theories. Pure-expectations says forwards equal expected future
spots; liquidity-preference adds a positive term premium because
holders demand compensation for long-bond risk; segmented-markets
/ preferred-habitat says supply and demand at each tenor anchor
the curve locally. The three theories make different testable
predictions about the relationship between forward rates and
realized future short rates. **Source:** Hull §4 pp.95-110.

Under pure-expectations, the forward curve identifies expected
future spots. Liquidity-preference adds a non-negative term
premium `λ(t)` so `f(t_1, t_2) = E[z(t_2 - t_1)] + λ(t_2 - t_1)`.
Segmented-markets is the weakest claim: each tenor's curve is
locally determined and need not satisfy a global expectations or
premium structure. Modern arbitrage-free models absorb these
theories as parameter restrictions on a stochastic short-rate or
forward-rate process.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-term-structure-theories.md#mathematical-reasoning).

## Chapter 2 — Embedded Options and Floating-Rate Notes

This chapter extends vanilla bond mechanics with two structural
twists: callable / putable optionality on the indenture and
floating-rate coupon resets. The embedded option asymmetrically
truncates the price-yield curve and motivates option-adjusted
yield measures; the floater's reset schedule recasts the bond's
duration onto the rate-reset frequency rather than the maturity.
Both constructs reappear in later chapters as MBS prepayment
options and callable-tranche tranching mechanisms; the per-section
primary sources are recorded in the chapter overview index.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md#chapter-2-overview)

### 2.1 Callable and Putable Bonds

A callable bond grants the issuer the right to redeem at a
pre-specified call price; a putable bond grants the holder the
right to sell back at a pre-specified put price. The embedded
option truncates the price-yield curve asymmetrically: the
callable's upside is capped (when yields fall, the issuer calls),
and the putable's downside is bounded (when yields rise, the
holder puts).
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-callable-and-putable-bonds.md#definition).

The callable's price-yield curve flattens above the call price,
producing the negative-convexity signature near at-the-money:
falling yields would otherwise raise the bond's price, but the
truncated upside reverses the convexity correction relative to
the vanilla curve. Effective duration via shock is the only
reliable measure because the closed-form Macaulay derivation
does not accommodate the call boundary. The putable's symmetric
behavior reinforces positive convexity near at-the-money and
shrinks effective duration toward the put-truncated horizon.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-callable-and-putable-bonds.md#mathematical-reasoning).

### 2.2 Floaters and Reset Mechanics

A floating-rate note (FRN) pays a coupon that resets periodically
against a reference rate plus a fixed quoted margin. Between
reset dates the FRN behaves like a short-tenor instrument; at
reset the coupon adjusts so the FRN's price reverts toward par.
This makes FRNs less sensitive to yield-curve shifts than fixed-
rate bonds of the same final maturity. **Source:** CFA L1
Curriculum (2022) Vol.5/pp.130-150.

The interest-rate sensitivity (modified duration) of an FRN is
small between resets and resets to a low value at each reset
date; the empirical duration over a multi-period horizon is
bounded by the reset frequency, not the final-maturity tenor.
The credit-sensitivity (spread duration) is roughly the final-
maturity tenor, because the discount margin captures issuer-
credit risk and reprices over the full life. So a floater can
be duration-light and spread-duration-heavy simultaneously, with
portfolio-construction implications: a fund that wants credit
exposure without rate exposure can hold FRNs from a credit-
diverse issuer set.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-floaters-and-reset-mechanics.md#mathematical-reasoning).

## Chapter 3 — Rate Models

This chapter installs the stochastic-rate machinery that makes
no-arbitrage pricing of embedded-option bonds tractable. Section
3.1 covers single-state short-rate models (Vasicek, CIR,
Hull-White) and their affine bond-price closed forms; section 3.2
generalizes to the HJM forward-rate framework, where the entire
forward curve is the state and the drift is fixed by no-
arbitrage. HJM is the natural home for caps, floors, and
swaptions; both frameworks feed directly into the callable-bond
pricing of Chapter 6's L2-aligned binomial-tree extension. The
per-section primary sources are recorded in the chapter overview
index.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md#chapter-3-overview)

### 3.1 Short-Rate Models

A short-rate model parameterizes the entire term structure with
one stochastic state variable: the instantaneous risk-free rate
`r(t)`. Once `r(t)` is specified as a stochastic process under
the risk-neutral measure, every bond's price follows by no-
arbitrage. Vasicek specifies mean-reverting Gaussian dynamics;
CIR replaces the diffusion with `σ · sqrt(r(t))` to bound rates
below by zero; Hull-White extends Vasicek with a time-dependent
mean to fit today's curve exactly. **Source:** Brigo+Mercurio
(2006) Ch.3 pp.55-130.

The Markovian short-rate state implies bond prices admit the
affine form `P(t, T) = exp(A(t, T) - B(t, T) · r(t))` with
deterministic `A` and `B`. Calibration reduces to fitting model
parameters to observed bond prices. Term-premium effects from
classical theories are absorbed into the model's risk-neutral
drift; the physical drift differs by the market price of risk.
The classical-theory predictions survive as parameter
restrictions on the calibrated model. **Source:** Brigo+Mercurio
(2006) Ch.3 pp.55-130.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-short-rate-models.md#mathematical-reasoning).

### 3.2 HJM Forward-Rate Framework

The Heath-Jarrow-Morton (HJM) framework treats the entire
forward-rate curve `f(t, T)` as the state, not the single short
rate. The drift of each forward-rate process is fixed by no-
arbitrage; the modeler chooses only the volatility structure
`σ(t, T)`. HJM is the natural home for caps / floors / swaptions
because their payoff references a forward rate at a future date.
**Source:** Brigo+Mercurio (2006) Ch.5 pp.155-190.

The no-arbitrage drift condition `α(t, T) = σ(t, T) · ∫_t^T
σ(t, u) · du` follows from requiring discounted bond prices to
be martingales under the risk-neutral measure. Short-rate models
are special cases of HJM with specific volatility-function
choices. The general HJM model is non-Markovian, which is why
short-rate models retain closed-form bond prices and HJM does
not. The Brace-Gatarek-Musiela (BGM) / LIBOR market model
applies HJM to discrete LIBOR forward rates and is the
practitioner's tool for cap and swaption pricing.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-hjm-forward-rate-framework.md#mathematical-reasoning).

## Chapter 4 — Credit Risk and Default Modeling

This chapter develops the credit-risk decomposition into default
probability, recovery rate, and risk-premium spread, then drills
into spread mechanics (Z-spread, asset-swap-spread, CDS-bond
basis) and reduced-form default models in the Lando hazard-rate
formalism. The v13a Chinese-CB recovery card extends the Lando
framework to the post-2014 Chinese convertible-bond default
cohort, anchoring senior-unsecured recovery rates with a
two-branch theoretical mixture supported by Chinese-market
practitioner data. The per-section primary sources are recorded
in the chapter overview index.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md#chapter-4-overview)

### 4.1 Credit-Risk Fundamentals

Credit risk on a bond decomposes into three primitives: the
probability that the issuer defaults over a given horizon (`p`),
the fraction of face value the holder recovers in default
(recovery `R`, with loss `1 - R`), and the spread (`s`) over the
riskless yield that compensates for expected loss plus a risk
premium. Rating-agency labels (AAA through D) summarize expected
default frequency over a multi-year horizon and anchor regulatory
and indexing frameworks. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.330-370.

The first-order spread approximation `s ≈ p · (1 - R)` follows
from equating the risk-neutral expected payoff
`(1 - p) · F + p · R · F` to a Treasury-discounted formulation
for short tenors. Empirical spreads usually sit above this
first-order estimate because the risk premium term — compensation
for default-rate variability and recovery uncertainty — is
absent. Recovery is correlated with seniority (senior secured
bonds recover materially more than subordinated) and with the
macroeconomic state (recoveries fall in distressed cycles).
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-credit-risk-fundamentals.md#mathematical-reasoning).

### 4.2 Credit-Spread Machinery

The quantitative extension parameterizes default through a hazard
rate `h(t)` — the conditional default rate per unit time given
survival to `t` — and recovers the credit-triangle relation
`s ≈ h^Q · (1 - R)` as a continuous-time first-order
approximation. Survival probability is
`S(t) = exp(-∫_0^t h(u) · du)`; for flat hazard, survival is
exponential. **Source:** Lando (2004) §2 pp.20-60.

The risk-neutral hazard rate `h^Q(t)` differs from the physical
hazard rate by the credit risk premium; market spreads are
driven by `h^Q`, not the historical default rate. The wedge
absorbs default-rate variability and recovery uncertainty
premia. Empirical credit-spread term structures upward-slope for
investment-grade issuers and can be hump-shaped or downward-
sloping near distress for high-yield issuers ("credit-spread
inversion").
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-credit-spread-machinery.md#mathematical-reasoning).

### 4.3 Default Models and Recovery

Two model families dominate credit pricing. Structural models
(Merton 1974 and successors) treat default as the event when
issuer asset value falls below a debt threshold; default
probability is a function of leverage and asset volatility.
Reduced-form (intensity) models treat default as an unpredictable
jump governed by a hazard rate; calibration targets observed
spreads directly. **Source:** Lando (2004) §2-§3 pp.60-130.

Structural models predict short-tenor spreads that are too low
because default probability is near zero when the issuer is far
from the debt threshold; reduced-form models side-step the
asset-value identification problem at the cost of being silent
on the economic mechanism of default. Recovery conventions split
into Recovery of Face Value (RFV, `R · F` paid at default),
Recovery of Market Value (RMV, `R · P_pre-default`), and
Recovery of Treasury Value (RTV, `R · P_treasury`). RFV with
`R ≈ 0.4` is the standard practitioner default for unsecured
corporate references.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-default-models-and-recovery.md#mathematical-reasoning).

### 4.4 Chinese-CB Recovery (v13a Cross-Vertical Companion)

Senior-unsecured Chinese convertible bonds in the post-2014
default cohort apply the Lando reduced-form recovery framework
with structural-seniority treatment. Recovery `R(τ) = E[recovery
/ face value | default at τ]` is decomposed across two recovery
branches — going-concern restructuring vs liquidation. The
practitioner literature (Lianhe 2025, NAFMII Dajia 2024, SPC
2020) appears as Supporting only per the Crepey precedent;
per-06 stance vocabulary keeps `primary-lando` for the
methodological backbone. **Source:** Lando (2004) Ch.6
pp.130-200.

The Chinese-CB context contrasts with US senior-unsecured
recovery in two ways: investor-base composition (retail-heavy
secondary market amplifies covenant-renegotiation churn) and
court-judicial precedent (SPC's bond-disputes symposium
operationalizes seniority claims). Back-links to
`[[cb-china-distressed-workouts]]` connect the 06 reduced-form
framing to the 08 specialty workout treatment.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-chinese-cb-recovery.md#mathematical-reasoning).

## Chapter 5 — Securitization

This chapter introduces the cashflow-pool / tranched-claim
construct that underwrites mortgage-backed, auto-loan, and
credit-card securitizations. Section 5.1 covers the structural
machinery (special-purpose entity, senior / junior tranching,
prepayment vs default risk allocation); section 5.2 gives
intuitive prepayment-risk treatment focused on PSA, CPR, and the
S-curve relationship between rate-incentive and prepayment speed.
Chapter 9 returns to MBS specialty depth with the Davidson+Levin
agency-pool models; the per-section primary sources are recorded
in the chapter overview index.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md#chapter-5-overview)

### 5.1 Securitization Fundamentals

Securitization pools cashflow-generating assets (mortgages, auto
loans, credit-card receivables, lease payments) into a special-
purpose entity and issues tranched claims against the pool.
Senior tranches take losses last and earn a low coupon; junior /
equity tranches take losses first and earn a higher coupon. The
economic effect is that diversified underlying pools support
investment-grade-rated senior debt even when individual loans
are sub-investment-grade. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.181-220.

The pool's loss distribution drives tranche-rating mathematics.
With diversified underlyings, default correlation determines the
loss-distribution tail: low correlation produces a thin tail and
supports investment-grade senior tranches; high correlation
fattens the tail and forces ratings down. Tranching is
loss-allocation rather than asset allocation: the senior tranche
has first claim on cashflows but bears losses last (the equity
tranche absorbs first). RMBS, CMBS, and ABS generalize this
mechanic to different underlying asset classes; commercial
mortgages typically have prepayment penalties so credit risk
dominates over prepayment risk.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-securitization-fundamentals.md#mathematical-reasoning).

### 5.2 Prepayment Risk

Mortgage borrowers can prepay their loan early — refinancing into
a lower-rate mortgage when rates fall, selling the home, or
paying down faster than required. For an MBS holder, prepayments
arrive as unexpected principal payments that must be reinvested
at the prevailing (lower) rate. The MBS holder is effectively
short a prepayment option: prepayments accelerate when they are
most costly to the holder. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.190-220.

Conditional prepayment rate (CPR) is the annualized fraction of
the remaining mortgage pool that prepays in a given period. The
PSA convention defines a benchmark prepayment ramp; empirical
pools are quoted as multiples of PSA. Extension risk is the risk
of slower-than-expected prepayments when rates rise; contraction
risk is the symmetric risk of accelerated prepayments when rates
fall. The structural similarity to a callable bond is
intentional: an MBS is functionally a portfolio of callable
instruments. PAC tranches receive a smoothed principal stream
within a target prepayment band; support tranches absorb the
prepayment variability.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-prepayment-risk-intuition.md#mathematical-reasoning).

## Chapter 6 — Curve Risk and Practitioner Extensions

This chapter integrates the three curriculum-core curve-risk
machineries (key-rate / partial duration, yield-curve
construction, OAS / effective-duration) with five Tuckman-
anchored practitioner extensions covering Treasury-futures basis
mechanics, butterfly / curve trades, principal-component term-
structure factor models, the L2-aligned binomial-tree callable
pricing, and arbitrage-free valuation depth. The combined surface
matches the CFA L2 fixed-income syllabus and equips the reader to
read a dealer-desk relative-value memo or a sell-side curve-trade
idea; the per-section primary sources are recorded in the chapter
overview index.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md#chapter-6-overview)

### 6.1 Key-Rate and Partial Duration

Modified duration assumes a parallel yield-curve shift — all
rates change by the same `Δy`. Real curves rarely move that way:
the front end and the back end can move differently (twist), or
the middle can move opposite to the wings (butterfly). Key-rate
duration measures sensitivity to a shift at one specific tenor
while holding others fixed; partial duration is the
generalization to portfolios. **Source:** CFA L1 Curriculum
(2022) Vol.5/pp.275-310.

The sum of key-rate durations equals the modified duration under
a parallel shift: `D_mod = ∑_i KRD_i`. A duration-matched
portfolio is NOT immunized against twist or butterfly shifts;
immunization across non-parallel shifts requires matching the
entire key-rate-duration vector. The forward-curve algebra makes
the response asymmetric: a 5y key-rate shock raises forward
rates only in the local 4y-6y band, leaving adjacent forwards
roughly unchanged.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-key-rate-and-partial-duration.md#mathematical-reasoning).

### 6.2 Yield-Curve Construction

The market doesn't quote a continuous zero curve — it quotes a
vector of bond prices (or par-rate / swap-rate quotes). Curve
construction is the inverse problem: given the price vector,
find a discount-factor function `D(t)` such that the implied
bond prices match the market. The inverse is under-determined,
so the modeler chooses an interpolation rule. **Source:**
Brigo+Mercurio (2006) §1.4 pp.1-30.

Bootstrapping recovers zero rates iteratively from the shortest
to the longest tenor. Interpolation choices range from
linear-in-zero (simple but produces non-smooth forwards) through
cubic spline on zero rates to monotone cubic splines on
log-discount factors (the practitioner standard for smooth
forwards). Different interpolation choices produce materially
different forward-rate shapes even when the zero curve looks
similar, because the forward rate is a difference of zero-rate
cumulants. Multi-currency / collateralized discounting
introduces basis spreads between curves and breaks the single-
curve view; post-2008 practitioner calibration uses an OIS /
collateralized curve for discounting and a separate forwarding
curve per reference rate.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-yield-curve-construction.md#mathematical-reasoning).

### 6.3 OAS and Effective Duration

A vanilla bond's Z-spread is the constant spread over the zero
curve that prices the bond. For an option-embedded bond, the
Z-spread double-counts the option's value because the spread
absorbs both credit risk and embedded-option asymmetry. Option-
Adjusted Spread (OAS) strips out the option value first and
reports the residual spread as the credit / liquidity premium
proper. **Source:** CFA L1 Curriculum (2022) Vol.5/pp.290-310.

OAS is computed from a stochastic interest-rate model: simulate
the short-rate path, apply the option's exercise rule at each
state, and find the constant spread that prices the option-aware
cashflow stream to the observed price. By construction,
`s_OAS < s_Z` for short-call bonds because the option value
contributes positively to `s_Z`. Effective duration via shock
handles the option's non-linearity that the analytical Macaulay
derivation cannot. Effective duration of a callable bond is
bounded above by the call-truncated horizon; for an MBS at par
it can be materially shorter than the maturity-aligned vanilla
analog because prepayment acceleration absorbs part of the rate
sensitivity.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-oas-and-effective-duration.md#mathematical-reasoning).

### 6.4 Treasury Futures Basis

A Treasury bond futures contract delivers a specific bond from
a deliverable basket; the short controls which bond delivers
(the cheapest-to-deliver, CTD). The basis = (cash bond invoice
price) − (futures price × conversion factor) measures the
arbitrage wedge between cash and futures. The conversion factor
normalizes deliverable bonds to a notional 6% coupon, but a
non-flat term structure makes the normalization imperfect, so
the CTD shifts with the level and shape of the curve. **Source:**
Tuckman & Serrat 3e (2011) Ch.13-14 pp.351-399.

The implied repo rate is the financing rate that makes the cash-
and-carry trade break even: borrow at this rate to fund the
cash bond, deliver it into the futures at expiration, and earn
zero. The CTD is the bond with the highest implied repo rate.
Switching options arise because the short can re-select the CTD
late in the delivery cycle as rates change; the short's
optionality reduces the no-arb futures price below the
deterministic cash-and-carry level.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-treasury-futures-basis.md#mathematical-reasoning).

### 6.5 Butterfly and Curve Trades

A barbell-bullet butterfly trade goes long the 2y and 30y (the
wings) and short the 10y (the body) in DV01-neutral proportions.
The trade is duration-neutral by construction so a parallel
shift produces zero first-order PnL; it profits when the curve
curvature changes. Curve-steepener trades (long short-tenor
+ short long-tenor) profit when the slope rises; curve-flattener
trades are the mirror. **Source:** Tuckman & Serrat 3e (2011)
§5 pp.153-169.

DV01-neutrality is the linear constraint
`N_w1 · D_w1 + N_w2 · D_w2 = N_b · D_b` on the wing and body
face values. Key-rate-neutrality further constrains the trade's
exposure to individual tenor shocks; a properly hedged butterfly
is neutral to level and slope but exposed to curvature. Carry
and roll-down are the standalone return components: positive
carry rewards the wings (steeper curves), and roll-down rewards
positions held through curve normalization.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-butterfly-and-curve-trades.md#mathematical-reasoning).

### 6.6 Term-Structure Factor Models

Empirical PCA on historical yield-curve changes decomposes
curve moves into three orthogonal factors with descending
variance contribution: the dominant level factor (parallel
shift), a slope factor (steepening / flattening), and a
curvature factor (butterfly motion). The eigenvectors are
stable across decades within a given currency-rate regime.
Factor-model risk reporting expresses positions in
level-slope-curvature space, complementary to key-rate DV01.
**Source:** Tuckman & Serrat 3e (2011) §6 pp.171-199.

PCA on `Δy = (Δy_1, ..., Δy_N)` produces orthogonal factor
loadings `L`, `S`, `C` such that `Δy ≈ L · ε_1 + S · ε_2 + C · ε_3
+ residual` with `ε_i` independent and decreasing-variance. The
factor loadings are the eigenvectors of the empirical covariance
matrix of yield changes; their eigenvalues quantify each factor's
explained variance. Practitioner curve trades reduce to bets on
specific `ε_i` realizations: butterfly trades hedge `ε_1` and
`ε_2` exposures and isolate the curvature factor.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-term-structure-factor-models.md#mathematical-reasoning).

### 6.7 Binomial-Tree Callable Pricing (L2)

The practitioner L2 framework prices callable / putable bonds by
backward induction on a binomial short-rate tree calibrated to
the current zero curve. At each terminal node, the bond's
no-option value is computed; at each interior node, the option
exercise rule (call: redeem at call price if the option-free PV
exceeds it) is applied; rolling backward yields the option-
embedded price. OAS is the constant spread added to the tree's
short-rate nodes that prices the option-embedded bond to the
observed market price. **Source:** Tuckman & Serrat 3e (2011)
Ch.7-10 pp.207-285.

The Black-Derman-Toy or Hull-White-extended short-rate tree
parameters are calibrated to match the term structure of zero
rates and volatilities. The backward-induction step at each
non-terminal node t < T computes
`V_t = max(K_call, (1/(1 + r_t · Δt)) · (p · V_{t+1}^up + (1-p) · V_{t+1}^down))`
for a callable bond. OAS pricing solves for the constant
spread `s` such that the option-aware backward induction at the
spread-shifted rates `r_t + s` reproduces the observed price. The
OAS is the practitioner's normalized residual spread on
embedded-option securities.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-binomial-tree-callable-pricing-l2.md#mathematical-reasoning).

### 6.8 Arbitrage-Free Valuation (L2)

The L2-aligned arbitrage-free framework prices fixed-income
securities as no-arbitrage portfolios of zero-coupon bonds: a
coupon bond is a linear combination of zeros at each cashflow
date weighted by the cashflow amount, so its price is the
sum-product of zeros and amounts. The framework's primitive is
the spot-rate curve, and every other rate (par, forward) follows
by no-arbitrage algebra. **Source:** Tuckman & Serrat 3e (2011)
§7 pp.207-227.

Replication is the construction principle: any cashflow stream
is uniquely priced as `P = ∑_i CF_i · D(t_i)` where `D(t_i)` is
the spot-discount factor at tenor `t_i`. Multi-curve frameworks
extend the single-curve framework by introducing separate
discount and forwarding curves indexed by collateral type and
reference-rate tenor (OIS vs LIBOR vs SOFR), which is the
post-2008 practitioner standard. The tree-replication intuition
of Section 6.7 is the discrete analog of this continuous-time
no-arbitrage framework.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-arbitrage-free-valuation-l2.md#mathematical-reasoning).

## Chapter 7 — Credit Derivatives and Counterparty Risk

This chapter covers the credit-derivative complement to Chapter
4's cash-bond credit treatment: CDS basics (premium leg vs
protection leg, par CDS spread, CDS-bond basis), counterparty-risk
machinery (exposure profile, CVA, default contingency), and
collateralization-and-CSA mechanics (initial margin, variation
margin, threshold + minimum-transfer-amount). The Crepey+Bielecki+
Brigo treatment is the practitioner reference; XVA aggregation
(DVA, FVA, KVA) feeds into the cross-vertical risk-management
treatment under subcorpus 11. The per-section primary sources are
recorded in the chapter overview index.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md#chapter-7-overview)

### 7.1 CDS Basics

A credit default swap (CDS) is a bilateral contract: the
protection buyer pays a periodic premium; the protection seller
pays the loss-given-default if the reference entity defaults.
The CDS isolates credit risk from interest-rate risk — pricing
the premium leg vs the protection leg yields the par CDS spread,
the rate-of-return for credit exposure as a stand-alone
instrument. **Source:** Crepey+Bielecki+Brigo (2014) §2 pp.20-60.

The premium-leg present value is a survival-probability-weighted
sum of premium payments; the protection-leg PV integrates the
loss payment over the default-time density `f^Q(t) = h^Q(t) ·
S(t)`. Equating the two yields the par CDS spread `s`. For flat
hazard and recovery, this recovers the credit-triangle
approximation `s ≈ h^Q · (1 - R)`. The CDS-bond basis is the
difference between the par CDS spread and the bond's Z-spread
or asset-swap spread; persistent positive basis arises from CDS
demand-supply dynamics and bond-side funding costs.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-cds-basics.md#mathematical-reasoning).

### 7.2 Counterparty Risk and CVA

When two parties trade an OTC derivative, each carries the
credit risk that the other defaults before settling. The Credit
Valuation Adjustment (CVA) is the market price of that risk: the
discount applied to a derivative position to reflect potential
loss from counterparty default. DVA mirrors CVA from the
counterparty's perspective; FVA captures funding-cost
asymmetries between assets and liabilities. **Source:**
Crepey+Bielecki+Brigo (2014) §3 pp.60-150.

CVA scales the loss-given-default `(1 - R_C)` by the
counterparty's default-time density
`f^Q_C(t) = h^Q_C(t) · S_C(t)` and the expected positive
exposure profile EPE(t). The integral aggregates expected-loss
contributions over the position's life. EPE is the unconditional
expected positive mark-to-market under the risk-neutral measure;
the standard formula assumes exposure and counterparty default
are independent, and wrong-way risk is the violation case where
they are positively correlated. Collateralization through CSA
agreements reduces EPE: perfect daily collateral exchange with
zero threshold reduces CVA toward the operational delay window.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-counterparty-risk-cva.md#mathematical-reasoning).

### 7.3 Collateralization and CSA

A Credit Support Annex (CSA) is the legal addendum that governs
collateral exchange between OTC-derivative counterparties. CSAs
specify collateral threshold `T`, minimum-transfer-amount `MTA`,
eligible collateral types, haircut schedule for non-cash
collateral, and remuneration rate for posted collateral. Daily
mark-to-market plus collateral exchange means the unsecured
portion of the position is the running excess of MTM above the
threshold. **Source:** Crepey+Bielecki+Brigo (2014) §4
pp.200-300.

The CSA's specified collateral remuneration rate defines the
appropriate discount curve for the position's MTM. Posting cash
that earns OIS aligns the discount curve with OIS; posting bonds
whose repo rate differs from OIS introduces a basis. The single-
currency single-curve view of pre-2008 pricing breaks under
non-OIS collateral. Wrong-way collateral risk arises when
collateral value correlates negatively with the counterparty's
solvency; ISDA standard CSAs typically exclude such collateral
choices explicitly.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-collateralization-and-csa.md#mathematical-reasoning).

## Chapter 8 — Market Structure and Relative Value

This chapter assembles the cash-bond microstructure that drives
day-to-day relative-value trading. Two curriculum-core cards
treat liquidity premia and relative-value screening; three
Tuckman-anchored extensions cover the on-the-run / off-the-run
wedge (benchmark rotation), swap-spread / LIBOR-curve mechanics
(asset-swap spread, Z-spread, fitted vs swap curves), and repo-
and-specials mechanics (financing-rate dispersion, fails-charge,
implied repo). Together they explain why the Treasury benchmark
rolls, why off-the-run bonds trade rich or cheap to the fitted
curve, and how dealer financing affects relative-value PnL; the
per-section primary sources are recorded in the chapter overview
index.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md#chapter-8-overview)

### 8.1 Cash-Bond Liquidity

Liquidity in cash-bond markets is not uniform: a current
on-the-run Treasury benchmark trades at tight bid-ask spreads
with deep dealer inventory; an off-the-run bond of similar
maturity trades wider; high-yield corporate bonds can show
spreads exceeding 50 basis points. The liquidity premium is the
additional yield investors demand for holding the less-liquid
bond and is one component of the total credit-spread risk
premium. **Source:** CFA L1 Curriculum (2022) Vol.5/pp.50-100.

The liquidity component varies cyclically — it widens in
stressed markets when dealer balance sheets shrink and buy-side
de-leveraging forces fire-sales of less-liquid bonds. Repo
specialness affects the cash bond's yield: a Treasury that is in
high demand for short-covering trades commands a "special" repo
rate below general collateral, and a holder who can lend the
bond out at the special rate effectively earns the specialness
as additional carry. The yield observed in the cash market is
therefore not the pure credit + tenor yield but a composite that
includes the funding-side subsidy.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-cash-bond-liquidity.md#mathematical-reasoning).

### 8.2 Relative-Value Screens

Every cash bond can be summarized by a vector of yield
components: rate (zero curve), credit (Z-spread), option (Z
minus OAS), and liquidity (residual). A relative-value screen
compares one bond's component vector to a peer group of similar
bonds and flags the outliers — bonds whose components diverge
from the peer median. Cheap bonds are buy candidates; rich
bonds are sell candidates. **Source:** CFA L1 Curriculum (2022)
Vol.5/pp.350-380.

The z-score relative to the peer median is the standard
cheapness metric. The metric assumes peer-group spreads are
roughly Gaussian, which is approximately true for investment-
grade and breaks down for high-yield where the right tail
fattens during credit cycles. The asset-swap spread isolates
pure credit / liquidity by swapping the bond's fixed coupon for
a floating reference + spread; persistent deviation between the
asset-swap spread and the CDS-implied spread surfaces relative-
value opportunities in the cash-or-CDS direction.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-relative-value-screens.md#mathematical-reasoning).

### 8.3 On-the-Run / Off-the-Run Mechanics

Treasury auction cycles create a wedge between the most-
recently-auctioned (on-the-run) bond and earlier-auctioned (off-
the-run) bonds of similar maturity. On-the-run bonds trade at
tight bid-ask spreads with deep dealer inventory and benchmark
status. Off-the-run bonds trade at wider spreads with thinner
inventory. The yield wedge `y_otr − y_off` is the on-the-run
liquidity premium, which oscillates with the auction cycle and
widens in distressed markets. **Source:** Tuckman & Serrat 3e
(2011) Ch.12 pp.327-349.

Specialness in the repo market is the financial link between
auction status and yield: an on-the-run bond is in high demand
for short-covering trades and commands a "special" repo rate
below general collateral. A holder who can lend the bond at the
special rate effectively earns the repo specialness as
additional carry, which compresses the cash-market yield. The
on-the-run wedge therefore decomposes into two components: the
auction-status liquidity premium and the funding-side repo
subsidy.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-on-the-run-off-the-run-mechanics.md#mathematical-reasoning).

### 8.4 Swap Spreads and the LIBOR Curve

The swap spread `s_swap = y_swap − y_Treasury` measures the
wedge between the swap rate and the Treasury yield at the same
tenor. Pre-2008, swap rates were viewed as reflecting LIBOR-bank
credit; post-2008 multi-curve discounting, swap rates reflect
OIS-collateralized funding plus LIBOR-fix exposure. Swap spreads
turned negative for long-tenor swaps in the post-crisis era as
balance-sheet constraints on dealer carry-trades widened. The
LIBOR-OIS basis itself is a market-stress indicator. **Source:**
Tuckman & Serrat 3e (2011) Ch.16-17 pp.435-481.

The carry trade that historically anchored positive swap spreads
— long Treasury + pay fixed in the swap — earns
`y_Treasury − y_swap` plus the funding-rate wedge. When dealer
balance-sheet costs rise (regulatory capital, leverage ratio),
the trade's required return rises and the cash leg widens, which
pushes Treasury yields up relative to swaps and can produce
negative swap spreads at long tenors. Multi-curve discounting
makes the swap curve a discount-curve abstraction (OIS) plus a
forwarding curve (LIBOR or SOFR); each currency has its own
multi-curve structure.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-swap-spreads-and-libor-curve.md#mathematical-reasoning).

### 8.5 Repo and Specials Mechanics

A repurchase agreement (repo) is short-term collateralized
borrowing: the cash borrower delivers a bond as collateral and
agrees to repurchase it at a slightly higher price the next day.
The repo rate is the implied interest rate over the term. General
collateral (GC) repo is the rate for any acceptable Treasury;
specials are the lower rates that high-demand bonds command.
The failure-to-deliver penalty (the "fail charge") sets the
ceiling on specialness because a market participant facing
specials below this ceiling rationally fails-to-deliver. **Source:**
Tuckman & Serrat 3e (2011) Ch.12 pp.327-349.

Decomposing the repo rate gives `repo = OIS + repo-OIS spread`,
with the repo-OIS spread driven by GC vs specials supply / demand.
The on-the-run security typically goes special after auction;
specialness fades as the auction cycle rotates the on-the-run
status to a newer bond. Repo specialness creates a wedge between
cash-market yields and the no-arbitrage yield implied by the OIS
discount curve; this wedge feeds back into the on-the-run
premium of Section 8.3 and the relative-value screens of
Section 8.2.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-repo-and-specials-mechanics.md#mathematical-reasoning).

## Chapter 9 — MBS Specialty

This chapter installs the specialty-depth treatment of agency
mortgage-backed securities anchored on the Davidson+Levin 2014
reference. The five cards cover agency-pool prepayment models
(refinancing, turnover, S-curve), the burnout and seasoning
modulators that drive deviations from the baseline curve, OAS
Monte-Carlo calculation depth with stochastic rate paths and
prepayment-model integration, CMO tranching mechanics (sequential,
PAC, support, IO/PO), and the option-adjusted MBS duration
measures (key-rate, effective duration, partial durations). The
per-section primary sources are recorded in the chapter overview
index.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md#chapter-9-overview)

### 9.1 MBS Prepayment Models

Agency-pool MBS prepayment models decompose conditional
prepayment rate (CPR) into a refinancing component
(driven by rate-incentive `r_mortgage − r_market`), a turnover
component (driven by housing-market activity, age, seasonality),
and pool-state modulators (burnout, seasoning). The S-curve
functional form maps rate incentive to refi propensity: small
incentive yields negligible refi, large incentive saturates
refi, and the steepness measures the household's refinancing
responsiveness. **Source:** Davidson & Levin (2014) Ch.7
pp.121-144.

The active/passive decomposition `λ(t) = ψ(t) · λ_a(t) + (1
− ψ(t)) · λ_p(t)` separates rate-responsive ("active") borrowers
from non-responsive ("passive") borrowers. As cumulative refi
exposure depletes the active cohort, `ψ(t)` decays — the burnout
effect of Section 9.2. Turnover is modeled separately as
`f(age, rate, hpa) · Seasonality(month)` and is the floor
prepayment rate that survives even when rates rise. The CPR
schedule is the empirical input that propagates into MBS
cashflow projection and OAS calculation.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-mbs-prepayment-models.md#mathematical-reasoning).

### 9.2 MBS Burnout and Seasoning

Burnout is the empirical phenomenon that pools with high
cumulative prepayment exposure refinance less than fresh pools
at the same rate incentive. The mechanism: borrowers who would
respond to a rate drop have already refinanced, leaving behind
a less-responsive residual cohort. Seasoning is the related
phenomenon that new pools (1-12 months old) have lower
prepayment rates than seasoned pools — household relocation and
default-driven prepayments need time to ramp. **Source:**
Davidson & Levin (2014) Ch.7 pp.121-144.

The burnout modulator `ψ(t)` in the active/passive model evolves
as a function of historical refi opportunity: each rate decline
that would have triggered a refi removes some active borrowers
from the cohort. Seasoning is modeled by the multiplicative
ramp `Seasoning(age)` peaking at ~30 months for typical pools.
The combined burnout-seasoning surface explains why the same
rate-incentive trigger produces different prepayment rates on
otherwise-similar pools.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-mbs-burnout-and-seasoning.md#mathematical-reasoning).

### 9.3 MBS OAS Calculation Depth

MBS OAS is computed via Monte-Carlo simulation: simulate `N`
short-rate paths from a calibrated arbitrage-free model;
project the prepayment-aware CPR schedule along each path;
discount path-wise cashflows by the path-wise short-rate plus a
constant spread `s`; average across paths; find the spread `s`
that prices the option-aware bond to its observed market price.
The constant-spread `s` is the OAS. **Source:** Davidson & Levin
(2014) Ch.9-10 pp.174-220.

Path-wise discounting is the key step: the prepayment-aware
cashflow on path `i` is `CF_i(t)` driven by the path's rate
trajectory's interaction with the borrower's refi decision; the
discount factor is `D_i(t, s) = exp(-∫_0^t (r_i(u) + s) du)`.
Monte-Carlo OAS converges at rate `1/√N`, and variance-reduction
techniques (antithetic variates, control variates, importance
sampling on the rate-incentive tail) materially accelerate
convergence. The OAS converges to the Z-spread minus the
embedded prepayment-option value.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-mbs-oas-calculation-depth.md#mathematical-reasoning).

### 9.4 CMO Tranching Mechanics

Collateralized Mortgage Obligations (CMOs) re-tranche an
underlying MBS pool's cashflow into bonds with different
prepayment-risk profiles. Sequential tranches receive principal
in order (A, B, C, ...); the A tranche absorbs all early
prepayments and pays down first. PAC (Planned Amortization Class)
tranches receive a smoothed principal stream within a target
PSA band; the support tranches absorb prepayment variability
inside and outside the band. Z-tranches accrue principal until
the senior tranches pay off. **Source:** Davidson & Levin
(2014) Ch.2 pp.22-38.

The PAC band defines the prepayment-rate envelope (e.g., 100-300
PSA) over which the PAC tranche receives its scheduled principal.
The support tranche absorbs variability inside the band and the
full prepayment risk outside the band, producing materially
higher negative convexity for the support tranche when
prepayments accelerate beyond the band's upper edge. CMO
structuring is loss-allocation engineering: the pool's
prepayment-distribution tail is reallocated across tranches
without changing the aggregate cashflow stream.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-cmo-tranching-mechanics.md#mathematical-reasoning).

### 9.5 MBS Effective and Key-Rate Duration

MBS duration measures interest-rate sensitivity under the
option-adjusted prepayment surface. Empirical duration via
shock: shift the input rate curve by `±Δy`, re-simulate the
prepayment-aware cashflows, and divide the price change by the
shock magnitude. Effective duration captures the prepayment
option's truncation of the bond's price-yield curve and is
materially shorter than the maturity-aligned vanilla duration
for an MBS at par. **Source:** Davidson & Levin (2014) Ch.10
pp.200-220.

Key-rate effective duration applies the shock to one tenor at a
time and measures the per-tenor sensitivity. The sum of MBS
key-rate effective durations equals the MBS effective duration
under a parallel shift. The prepayment-option asymmetry produces
characteristic shapes: high duration when the borrower's refi
incentive is low (out-of-the-money option) and low duration
when refi incentive is high (in-the-money option). At-the-money
is where duration changes most rapidly — the negative-convexity
region.
[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-mbs-key-rate-and-effective-duration.md#mathematical-reasoning).

## Closing

The nine chapters above cover the L1-aligned core of fixed
income (Chapter 1) plus its extension into embedded options
(Chapter 2), arbitrage-free rate models (Chapter 3), credit risk
and default modeling including the v13a Round-10 Chinese-CB
cross-vertical companion (Chapter 4), securitization (Chapter 5),
curve risk and practitioner extensions including the v15
Tuckman+Serrat 3e curve-trade and L2 arbitrage-free framework
(Chapter 6), credit derivatives and counterparty risk
(Chapter 7), market structure / relative value including the
v15 Tuckman microstructure cluster (Chapter 8), and the v15
Davidson+Levin 2014 MBS specialty depth (Chapter 9). Readers
wanting more depth open the linked backing cards directly.
Readers wanting the convertible-bond synthesis of these
primitives — equity-coupled hazard, hybrid security pricing,
double-signed gamma — open the specialty volume at
[`volumes/cb-volume-draft.md`](./cb-volume-draft.md). **Source:**
CFA L1 Curriculum (2022) Vol.5/pp.5-30.
