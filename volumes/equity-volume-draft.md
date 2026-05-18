# Equity Valuation — Quick-Read Volume

## Preface

This volume distills the equity-valuation surface that a CFA Level 1
candidate working on practitioner-aligned valuation fluency wants
in one place. The synthesis reads in six chapters: equity intrinsic
value foundations, dividend discount models / growth / multiples
taxonomy, DCF methodology and cash-flow construction, comparable-
company analysis with sum-of-parts and cyclicality adjustments,
the measurement-and-process surface (implied cost of capital,
multiples dispersion, cost-of-equity estimation, private-vs-public
valuation, share-count effects), and the security-level factor-
implementation extension. **Source:** CFA L1 Curriculum (2022)
Vol.4/pp.361-416.

The taste mirrors the convertible-bonds, fixed-income,
derivatives, and portfolio-management volumes: intuition first,
mathematically rigorous second. We give the DDM Gordon-growth
identity, the cash-flow / discount-rate dispatch (FCFE-cost-of-
equity → equity value; FCFF-WACC → enterprise value, subtract
gross debt), the Hamada-style bottom-up beta quotient, and the
Damodaran Ch.16 three-stage `V_operating → Firm Value → Equity
Value` sum-of-parts bridge as named results. We do not work
numerical examples or invent proofs Damodaran does not present.
**Source:** Damodaran (2012) Ch.1 pp.41-79.

Every claim in this volume is anchored on one of the two sources
authorized for subcorpus 05 by the matrix at
`_corpus_planning/05_source_matrix.md`: Damodaran *Investment
Valuation* 4ed (the primary anchor for ALL 24 cards — both CFA-
core and extension — under the per-05-subcorpus FM006 branch's
single allowed `primary-damodaran` Source Stance), and CFA L1
Vol.4 Equity Readings R36 (Overview of Equity Securities), R37
(Industry / Company Analysis), and R38 (Equity Valuation Concepts
and Basic Tools) which together supply the supporting anchor for
the nineteen CFA-core cards. Extension cards (the
security-level factor-implementation Batch in Chapter 6) anchor
on Damodaran only; CFA L1 Vol.4 supporting cites are not required
on extension cards. **Source:** Damodaran (2012) Ch.2 pp.80-119.

The boundary discipline routes deeper subject matter to other
verticals. M&A / spinoffs / LBOs / dividend-policy depth /
buyback mechanics belong to future-04 (Corporate Finance); CDS /
CVA / counterparty-risk / fixed-income-credit machinery belongs
to existing-06 (Fixed Income & Credit); Greeks / vol surfaces /
option-pricing depth belongs to existing-07 (Derivatives &
Volatility); convertible-securities valuation belongs to
existing-08 (Convertible Bonds); CAPM / SML / multifactor-pricing
intuition belongs to existing-09 (Portfolio Management & Asset
Pricing) — 05 cites 09 cards rather than re-deriving; behavioral
overlays belong to future-10 (Behavioral Finance); portfolio
risk decomposition / sector exposure budgeting / VaR / stress /
risk reporting belongs to subcorpus 11 (Risk Management, closed via v11); tax-
arbitrage / equity-execution spreads / high-frequency signals
belong to future-14 (Microstructure); performance attribution /
GIPS belongs to future-15; Fama-MacBeth regression / continuous-
time econometrics / factor-premium estimation belongs to
future-01 (Quantitative Methods). When this volume references
those topics, it cross-links rather than duplicating. **Source:**
CFA L1 Curriculum (2022) Vol.4/pp.271-306.

The reader who is fluent in CFA L1 portfolio-management material
will recognize that the equity-valuation surface inherits the
asset-pricing primitives — discounting, present value of expected
cash flows, beta as the systematic-risk exposure measure — and
re-uses them on the cross-section of equity claims rather than on
the abstract portfolio. The DDM / DCF engines instantiate the
single-asset version of the multifactor pricing identity from 09;
the bottom-up beta construction inherits from 09's beta-and-
factor-exposure treatment; the cross-sectional multiples
distribution generalizes 09's anomaly catalogue to the universe
of multiples ratios. **Source:** Damodaran (2012) Ch.4 pp.120-155.

The volume's structure also honors the boundary discipline: every
chapter notes where the L1 valuation surface ends and the deeper
subject matter belongs to a different vertical. Chapter 1 stops
at the required-return decomposition; the multifactor pricing
derivation lives in 09. Chapter 2 stops at the Gordon-growth
justified-multiple identities; cross-sectional regression-based
fundamentals-to-multiples links live in Chapter 5 at intuition
depth, with deeper econometric estimation deferred to future-01.
Chapter 3 stops at the equity-FCFE / firm-FCFF dispatch and the
matched-assumption identity; APV depth and capital-structure
choice belong to future-04. Chapter 4 stops at peer-set
construction and the Damodaran Ch.16 three-stage SOTP bridge;
M&A premium-on-control mechanics and breakup-arbitrage analytics
belong to future-04 / future-12. Chapter 5 stops at illiquidity-
discount intuition and the basic share-count consistency rule;
deep restricted-stock-discount empirical research belongs to
future-12. Chapter 6 stops at signals + ranking + scoring
intuition per DEC-1; Fama-MacBeth two-pass machinery and
post-Damodaran-2012 QMJ / BAB factor-premium research belong to
future-01 Quantitative Methods. **Source:** Damodaran (2012)
Ch.6 pp.183-245.

Each chapter section below names a backing card under
`.claude/knowledge/05_equity/`; the section's text inherits that
card's primary-source anchor and the mathematical reasoning lives
in the card's `## Mathematical Reasoning` section. The volume
draft therefore reads as a guided narrative through the 24-card
surface, leaving the per-card detail to the cards themselves and
the deeper work to the cited primary sources. **Source:** CFA L1
Curriculum (2022) Vol.4/pp.361-416.

## Chapter 1 — Equity Intrinsic Value Foundations

This first chapter assembles the vocabulary needed to discuss
equity valuation mathematically: the intrinsic-value frame as
the present value of expected cash flows discounted at a rate
reflecting the risk of those flows; the required return as the
sum of a riskless rate and a risk premium; CAPM as Damodaran's
foundational pricing model; and the equity risk premium as the
per-unit price of equity-market risk. Three sections; each
builds on the prior; together they produce the algebraic
machinery that the DDM and DCF engines in Chapter 2 and 3 take
as their starting point. **Source:** Damodaran (2012) Ch.1
pp.41-79.

### 1.1 The Intrinsic Value Frame

Intrinsic value is the present value of an asset's expected
future cash flows, discounted at a rate appropriate to the risk
of those cash flows. Damodaran's framing distinguishes intrinsic
value (what an asset is worth based on its own cash-flow
generation) from observed market price (what the market is
willing to pay for it); the gap between the two is the analyst's
mispricing diagnostic. **Source:** Damodaran (2012) Ch.1
pp.41-79.

The fundamental equation `V_0 = sum CF_i / (1 + r)^i` consumes
two analyst inputs — the cash-flow forecast and the discount
rate — and produces a single value that the analyst compares
against the observed price. Each component of the valuation
chain (cash-flow forecasting, terminal-value modeling, discount-
rate estimation, share-count denominator) is a separate
modeling choice that the analyst defends independently. [Backing
card](../.claude/knowledge/05_equity/eq-intrinsic-value.md#mathematical-reasoning)

Damodaran's `valuation-waterfall` diagram primitive captures the
fundamentals build: starting from segment operating value, the
analyst adds non-operating assets (cash, marketable securities,
non-operating stakes), subtracts gross debt and other claims
senior to common equity, and divides by the diluted share count
to recover intrinsic value per share. The observed market price
is a comparison point AFTER the fundamental build, not an input
that gets adjusted into intrinsic value. **Source:** Damodaran
(2012) Ch.2 pp.80-119.

The cross-vertical implication is that intrinsic value unifies
analysis across asset classes. A bond's intrinsic value
discounts contractual cash flows at the bond's required yield;
a derivative's intrinsic value applies risk-neutral expectation
under the no-arbitrage measure; an equity's intrinsic value
discounts uncertain cash flows at the equity's required return.
The 05 surface specializes the equity case while the upstream
subcorpora (06 / 07 / 09) handle their respective claim
structures. [Backing card](../.claude/knowledge/05_equity/eq-intrinsic-value.md#mathematical-reasoning)

### 1.2 Discount Rate and Required Return Foundations

The discount rate `r` in the intrinsic-value formula is the
return an investor REQUIRES to bear the risk of the asset's
cash flows — not an external market quote. The required return
decomposes into a riskless rate (the time-value-of-money price
under no risk) and a risk premium (the compensation for bearing
the asset's risk). Different asset-pricing models differ in HOW
they decompose the risk premium; they share the additive
structure. **Source:** Damodaran (2012) Ch.4 pp.120-155.

CAPM is Damodaran's foundational single-factor decomposition:
`r_i = Rf + beta_i · (E[Rm] - Rf)`. The slope `(E[Rm] - Rf)`
is the equity risk premium; beta measures the asset's exposure
to market risk — the only risk that is not diversifiable in
CAPM's framing. The equation operationalizes the risk-premium
component of the required return as a beta-times-ERP product.
**Source:** Damodaran (2012) Ch.4 pp.120-155.

Beta itself is the covariance of the asset's return with the
market portfolio's return divided by the market portfolio's
variance: `beta_i = Cov(R_i, Rm) / Var(Rm)`. By construction
the market portfolio has beta one and the riskless asset has
beta zero. Estimation routes are top-down regression (long
trading history, stable business mix) or bottom-up segment-
weighted construction (firm has changed business mix or has
insufficient history). [Backing card](../.claude/knowledge/05_equity/eq-discount-rate-and-required-return-foundations.md#mathematical-reasoning)

CAPM is one of several equity-risk models. Multifactor models
such as Arbitrage Pricing Theory (APT) and the Fama-French
three-factor model generalize the single-beta decomposition to
a sum of factor-beta-times-factor-premium contributions. The
multifactor framing is covered upstream in 09 (`pm-multifactor-
asset-pricing-intuition.md`); 05's security-level construction
of value / momentum / quality / low-vol factor scores is
covered in Chapter 6 of this volume. **Source:** Damodaran
(2012) Ch.4 pp.120-155.

The CFA L1 frame at intuition depth presents required return as
a sum of nominal-riskless rate plus an equity-risk premium; the
elaborated CAPM derivation lives in CFA Vol.6 (Portfolio
Management), which 05 cites only via 09 cross-references. The
05 boundary-discipline note: 05 owns the security-level
construction of bottom-up beta and the L1-process discipline
for sourcing the three CAPM inputs (Rf, beta, ERP); 09 owns
the asset-pricing-theory framing. **Source:** CFA L1 Curriculum
(2022) Vol.4/pp.361-416.

### 1.3 Equity Risk Premium Intuition

The equity risk premium `ERP = E[Rm] - Rf` is the excess return
the market portfolio is expected to earn over the riskless rate
— the per-unit price of equity-market risk. ERP is estimated
from historical excess returns over a long sample, from market-
implied inversions of current prices, or from country-risk-
premium adjustments when the relevant equity market is not a
mature default-risk-free benchmark. Historical and implied
estimates can differ substantially, so the analyst must align
the ERP choice with the risk-free-rate convention and valuation
mission. **Source:** Damodaran (2012) Ch.7 pp.246-278.

The historical-ERP estimate is the time-series average of
`(Rm_t - Rf_t)` over a long sample. Damodaran's preferences:
long sample (since 1928 for U.S. data) for noise reduction;
geometric mean for long-horizon valuation (matches the
compounding of cash flows over the horizon); arithmetic mean
only when the analyst is estimating a one-period unbiased mean
under uncorrelated returns. The arithmetic-vs-geometric choice
is not arbitrary — Damodaran's long-horizon valuation mission
favors geometric averages because realized terminal wealth
compounds multiplicatively. [Backing card](../.claude/knowledge/05_equity/eq-equity-risk-premium-intuition.md#mathematical-reasoning)

The implied-ERP estimate inverts the DDM/DCF: given an observed
aggregate index price and a forecast of aggregate cash flows,
solve for the discount rate that equates the model's value to
the observed price; subtract the riskless rate to recover the
implied ERP. Damodaran maintains a monthly implied-ERP series
on his website using exactly this method; the time series moves
with prices and forecast revisions, providing a real-time
market-derived alternative to historical-average ERP. The full
data-pipeline mechanics are covered in Chapter 6 of this
volume (the implied-cost-from-prices extension). **Source:**
Damodaran (2012) Ch.7 pp.246-278.

The country-risk-premium (CRP) adjustment supplements the
mature-market ERP for non-mature-market exposures. For a USD
cash-flow stream from an emerging-market firm, the analyst
either uses the U.S. ERP plus a CRP add-on capturing the
sovereign default risk, or uses the local default-risk-free
yield plus the local equity risk premium when those inputs are
available. Damodaran Ch.7 develops the CRP construction in
detail. [Backing card](../.claude/knowledge/05_equity/eq-equity-risk-premium-intuition.md#mathematical-reasoning)

The historical-vs-implied ERP comparison framework is the
analyst's choice mechanism. Use historical when the valuation
mission is steady-state (long-run firm value, generic cost-of-
equity estimation); use implied when the valuation mission is
current-conditions (mark-to-market, real-time portfolio
construction). Mixing across missions — using a steady-state
ERP estimate against a current-condition cash-flow forecast —
introduces a regime-mismatch bias that Damodaran's framework
warns against. **Source:** CFA L1 Curriculum (2022)
Vol.4/pp.361-416.

## Chapter 2 — Dividend Discount Models, Growth, and Multiples Taxonomy

This chapter develops the DDM as the canonical equity intrinsic-
value formula (Gordon-growth, multi-stage, H-model variants),
the sustainable-growth identity that links payout and ROE / ROC
to long-run growth, and the multiples-relative-valuation
taxonomy (P/E, P/B, EV/EBITDA, P/Sales, sector-specific
families) that supplies the alternative to discounted-cash-flow
valuation. The Gordon-growth justified-multiple identities
derived here anchor the multiples-dispersion analysis in
Chapter 5. **Source:** Damodaran (2012) Ch.14 pp.487-537.

### 2.1 Dividend Discount Models

The DDM is the canonical equity intrinsic-value formula: the
value of an equity claim today is the present value of the
dividends the holder expects to receive over the holding
horizon, discounted at a rate reflecting the riskiness of those
dividends. Dividends are the cash flows that actually accrue
to the equity holder; everything else (earnings, free cash
flow) is either a candidate dividend or a measure of dividend-
paying capacity. **Source:** Damodaran (2012) Ch.14 pp.487-537.

The Gordon growth model is the DDM specialized to a stable
perpetual dividend stream growing at a constant rate `g`
strictly less than the cost of equity `r`. The closed-form
expression is `V_0 = D_1 / (r - g)`, where `D_1` is the next-
period expected dividend. Gordon growth applies to mature,
stable-growth firms — the assumption breaks down for firms in
transition or with growth that exceeds long-run sustainable
rates. [Backing card](../.claude/knowledge/05_equity/eq-dividend-discount-models.md#mathematical-reasoning)

The two-stage and three-stage DDM extensions handle firms in
transition: an explicit-forecast period of high or transitional
growth (where dividends and growth are forecast year by year)
followed by a Gordon-growth terminal phase capturing the stable
mature state. The terminal value at horizon `T` is `TV_T =
D_{T+1} / (r_stable - g_stable)` and is itself discounted back
to today at the same `r` used in the explicit period. The
H-model is a third specialization that linearly interpolates
between an initial high-growth rate and a stable terminal
growth rate over an extraordinary-growth transition assumed to
last `2H` periods, with constant payout and cost of equity.
**Source:** Damodaran (2012) Ch.14 pp.487-537.

The convergence condition `g < r` is structural, not arbitrary.
If `g >= r` the geometric series defining the perpetuity
diverges and the model breaks; in practice `g < r` is enforced
as a sustainability constraint — a firm cannot grow its
dividend forever at a rate exceeding its cost of equity (which
is bounded below by the riskless rate). The convergence
condition's near-boundary sensitivity (small upward shifts in
`g_stable` near `r` produce disproportionate jumps in the
perpetuity value) is the analytical core of terminal-value
sensitivity covered in Chapter 3.3. [Backing card](../.claude/knowledge/05_equity/eq-dividend-discount-models.md#mathematical-reasoning)

The DDM specializes the general intrinsic-value formula by
setting `CF_i = D_i` (the period dividend); FCFE-based
valuation substitutes potential dividends (FCFE) for actual
dividends — the two models agree when actual payout equals
potential payout, and diverge when the firm distributes less or
more than its potential. The cost of equity `r` in the DDM
denominator comes from the asset-pricing model in use (CAPM,
multifactor); Damodaran defaults to CAPM as the foundational
pricing model. **Source:** CFA L1 Curriculum (2022)
Vol.4/pp.361-416.

### 2.2 Payout Policy and Growth

Sustainable growth is the rate at which a firm can grow its
dividends — and, more fundamentally, its earnings per share —
without raising new equity capital and without changing its
capital structure. The sustainable-growth identity says that
long-run earnings growth equals the fraction of earnings
reinvested (the retention ratio `b = 1 - payout`) times the
return on those reinvested earnings (ROE): `g = b · ROE`.
**Source:** Damodaran (2012) Ch.11 pp.384-428.

The retention ratio is one minus the payout ratio; ROE is the
return the firm earns on the equity capital it retains. The
identity is bookkeeping at the per-period level: retained
earnings grow next period's book equity, which (assuming
constant ROE) generates incrementally larger profits. The
sustainable-growth rate is the fastest the firm can grow
without external equity issuance or leverage change. [Backing
card](../.claude/knowledge/05_equity/eq-payout-policy-and-growth.md#mathematical-reasoning)

The DuPont leverage bridge connects ROE to the operating
return on capital (ROC) and the firm's leverage: `ROE = ROC +
(D/E) · (ROC - kd_at)`, where `kd_at = i · (1 - t)` is the
after-tax cost of debt. ROE rises with leverage when ROC
exceeds `kd_at` (operating profitability beats the after-tax
cost of borrowing) and falls with leverage when ROC is below
`kd_at`. Substituting into the sustainable-growth identity
yields `g = b · [ROC + (D/E) · (ROC - kd_at)]`, with the
leverage-benefit condition `ROC > kd_at`. **Source:** Damodaran
(2012) Ch.11 pp.384-428.

The 05 boundary-discipline note: payout policy is treated here
as a VALUATION INPUT — the analyst takes the firm's current
and expected payout policy as given, and uses the resulting
sustainable-growth rate to feed the DDM denominator. Dividend-
policy CHOICE (irrelevance / clientele / signaling models, the
buyback-vs-dividend decision, optimal payout choice) is a
corporate-finance question deferred to future-04. The 05 card
operationalizes the input; future-04 will operationalize the
choice. [Backing card](../.claude/knowledge/05_equity/eq-payout-policy-and-growth.md#mathematical-reasoning)

The CFA L1 frame presents the sustainable-growth identity as
the canonical link between payout and growth, the DuPont leverage
bridge as the corporate-finance route to ROE decomposition, and
the warning that growth assumptions in valuation models must
be reconcilable with the firm's economically feasible
reinvestment / ROE / leverage configuration. Models that assume
growth without checking the implied reinvestment-rate / ROC
configuration produce internally inconsistent valuations.
**Source:** CFA L1 Curriculum (2022) Vol.4/pp.361-416.

### 2.3 P/E and Relative Valuation

The price-to-earnings ratio `P/E = price / earnings-per-share`
is the most-used equity multiple. It expresses what the market
pays for one currency unit of earnings — high P/E means the
market expects strong future growth, low P/E means it does
not. Relative valuation values a firm by comparing its multiple
to peers (within-sector benchmark) or to the universe-wide
cross-sectional distribution (cross-sectional benchmark).
**Source:** Damodaran (2012) Ch.18 pp.635-689.

The justified-P/E identity derives from the Gordon-growth DDM
by dividing both sides by the next-period earnings: `(P/E_1)_
justified = payout · (1 + g) / (r - g)` for trailing earnings,
or `(P/E_1)_justified = payout / (r - g)` for forward earnings.
The justified P/E expresses what the multiple SHOULD be given
the firm's payout, growth, and cost-of-equity inputs. Comparing
the actual P/E to the justified P/E separates relative-
valuation findings from fundamental-valuation findings. [Backing
card](../.claude/knowledge/05_equity/eq-pe-and-relative-valuation.md#mathematical-reasoning)

Trailing vs forward P/E is a denominator-choice question. The
trailing P/E uses the most recent four quarters' realized
earnings — observable but stale. The forward P/E uses the
analyst's next-period earnings forecast — informative but
forecast-dependent. Damodaran's recommendation is forward P/E
for valuation work (the multiple should reflect the cash flows
the analyst expects to discount) and trailing P/E for
historical comparisons. **Source:** Damodaran (2012) Ch.17
pp.616-634.

The peer-set vs cross-sectional benchmark choice is the analyst's
relative-valuation strategy. Peer-set benchmarks compare the
target's P/E against a set of named comparable firms (sector,
size, business-model, profitability matched); cross-sectional
benchmarks compare the target's P/E against the regression-
based prediction from a universe-wide regression of P/E on
fundamental drivers (growth, payout, cost of equity, leverage,
profitability). The two benchmarks disagree when the target's
sector trades systematically rich or cheap relative to the
universe; Damodaran recommends running both and triangulating.
[Backing card](../.claude/knowledge/05_equity/eq-pe-and-relative-valuation.md#mathematical-reasoning)

The CFA L1 frame presents P/E as the foundational equity
multiple, the justified P/E as the bridge between intrinsic-
value and relative-valuation, and the peer-set vs cross-
sectional choice as the analyst's relative-valuation strategy.
The deeper depth — regression-based fundamentals-to-multiples
estimation at the universe level — is in Chapter 5.3 of this
volume at intuition depth, with Fama-MacBeth two-pass
regression machinery deferred to future-01 per DEC-1.
**Source:** CFA L1 Curriculum (2022) Vol.4/pp.361-416.

### 2.4 P/B and Multiples Taxonomy

The price-to-book ratio `P/B = price / book-value-per-share`
is the second-most-used equity multiple. It expresses what the
market pays for one currency unit of accounting book equity —
high P/B means the market values the firm above its accounting
basis (often interpreted as growth-firm or franchise-value
flag), low P/B means it values the firm at or below book
(value-firm or distressed flag). **Source:** Damodaran (2012)
Ch.19 pp.690-725.

The equity-vs-enterprise-value distinction divides the multiples
taxonomy into two families. Equity-value multiples (P/E, P/B,
P/Sales for equity-claim sales) divide a price-per-share by
an equity-claim metric. Enterprise-value multiples (EV/EBIT,
EV/EBITDA, EV/Capital, EV/Sales for firm-claim revenue) divide
the firm's enterprise value by a firm-claim metric. The
distinction matters because equity-claim multiples are
sensitive to capital structure (high-leverage firms have
suppressed equity numerators relative to firm-level operating
performance), while enterprise-value multiples are capital-
structure-neutral by construction. [Backing card](../.claude/knowledge/05_equity/eq-pb-and-multiples-taxonomy.md#mathematical-reasoning)

The justified-P/B derivation parallels the justified P/E: from
Gordon-growth and the sustainable-growth identity, `(P/B)_
justified = (ROE - g) / (r - g)` where ROE is the firm's
return on equity and `g = b · ROE` is the sustainable growth
rate. Firms with ROE above their cost of equity trade above
book value; firms with ROE below cost of equity trade below
book. The identity makes the value-vs-growth distinction
operational — high P/B reflects high ROE relative to cost of
equity, NOT high growth in isolation. **Source:** Damodaran
(2012) Ch.19 pp.690-725.

The justified P/Sales identity (forward-sales form) is `(P_0
/ Sales_1)_justified = (margin · payout) / (r - g)`, with the
trailing-sales form gaining a `(1 + g)` factor in the
numerator. The form reveals that P/Sales bakes in a margin
assumption — a sector with low operating margins should trade
at low P/Sales even if revenue growth is strong. This is the
algebraic basis for using P/Sales primarily on firms with
unprofitable / volatile / distorted earnings, rather than as a
universal multiple. [Backing card](../.claude/knowledge/05_equity/eq-pb-and-multiples-taxonomy.md#mathematical-reasoning)

EV/EBITDA is the most-used enterprise-value multiple. It
divides enterprise value by earnings before interest, taxes,
depreciation, and amortization — a capital-structure-neutral
operating-asset multiple that allows clean comparison across
firms with different leverage. The CFA L1 frame and Damodaran
both treat EV/EBITDA as the primary enterprise-value multiple
for capital-intensive industries; sector-specific multiples
(EV/Subscriber for telecom, EV/Reserves for energy, EV/ARR for
software-as-a-service) extend the family for industries with
specialized cash-flow drivers (covered in Chapter 6.5 of this
volume). **Source:** CFA L1 Curriculum (2022) Vol.4/pp.361-416.

## Chapter 3 — DCF Methodology and Cash-Flow Construction

This chapter develops the discounted-cash-flow valuation engine
that the DDM specializes — the equity-FCFE-discount-at-cost-of-
equity and firm-FCFF-discount-at-WACC dispatches with the
matched-assumption identity that the two recover the same
equity value under coherent assumptions, the symbolic-form
construction of FCFE and FCFF from accounting line items in the
consolidated reinvestment / net-CapEx form (no D&A double-
count), and the terminal-value mechanics (Gordon-growth
perpetuity vs exit-multiple) that close the explicit-forecast
horizon. **Source:** Damodaran (2012) Ch.14 pp.487-537.

### 3.1 DCF Mechanics

A discounted-cash-flow valuation says: the value of a claim
today is the present value of the cash flows the claimant
expects to receive over the holding horizon, each discounted
at a rate that reflects the risk of that flow. The DDM is a
special case in which the cash flow is the dividend; firm-
level DCF generalizes the cash flow to the free cash flow
available to ALL capital providers. The DCF engine has three
working parts: (a) a forecast of cash flows out to a finite
horizon, (b) a discount rate matched to the risk of those
cash flows and the identity of the claimant, and (c) a
terminal value that summarizes everything beyond the explicit-
forecast horizon. **Source:** Damodaran (2012) Ch.14 pp.487-537.

The cash-flow / discount-rate pairing is mandatory: equity-
claim cash flows (dividends or FCFE) are discounted at the
cost of equity to recover equity value directly; firm-level
cash flows (FCFF) are discounted at the weighted-average cost
of capital (WACC) to recover enterprise value, from which
equity value is derived by subtracting net debt and other non-
equity claims. Mixing levels (e.g., FCFF discounted at the
cost of equity) double-counts or omits the financing effect
and is forbidden. [Backing card](../.claude/knowledge/05_equity/eq-dcf-mechanics.md#mathematical-reasoning)

The Damodaran `dcf-bridge` diagram primitive captures the
present-value decomposition: explicit-period FCF cash flows
discounted at `r` for each forecast horizon, plus a terminal
value covering all flows beyond the explicit horizon. The total
enterprise value equals the sum of explicit-period present
values plus the present value of the terminal value; equity
value follows by subtracting net debt. The figure makes the
explicit-period vs terminal-value split visible without
committing to specific dollar amounts. **Source:** Damodaran
(2012) Ch.15 pp.538-582.

The adjusted-present-value (APV) decomposition is an
alternative firm-level DCF that separates the unlevered firm
value from the value of the financing-side tax shield: discount
unlevered free cash flows at the unlevered cost of equity,
then add the present value of the expected interest tax shield.
APV and WACC-DCF agree under matching assumptions; APV is
preferred when the capital structure is changing materially
over the forecast horizon. The deeper APV depth and capital-
structure-choice dynamics belong to future-04 Corporate Finance.
[Backing card](../.claude/knowledge/05_equity/eq-dcf-mechanics.md#mathematical-reasoning)

The matched-assumption identity links the equity-FCFE and firm-
FCFF DCF routes: under coherent growth, reinvestment, leverage,
and tax assumptions, the equity value computed by discounting
FCFE at the cost of equity equals the equity value computed by
discounting FCFF at WACC and subtracting net debt. Damodaran's
identity proof shows the financing-side terms cancel when the
discount-rate side absorbs them through WACC's debt-weight
component. Divergence in practice reveals an inconsistency in
the underlying assumptions, not a preference between the
models. **Source:** Damodaran (2012) Ch.15 pp.538-582.

### 3.2 FCFE / FCFF Decomposition

Free cash flow is the cash a firm generates after paying for
the investments needed to sustain and grow its operations. The
free cash flow available to equity holders (FCFE) is what is
left after the firm has serviced debt; the free cash flow
available to the firm (FCFF) is what is generated before any
payment to capital providers — equity or debt. The two
definitions answer different questions and feed different DCF
engines. **Source:** Damodaran (2012) Ch.10 pp.359-383.

FCFE is the cash flow available to equity holders after the
firm has made all necessary reinvestments and serviced its
debt. The Damodaran construction starts from net income,
subtracts net capital expenditures (CapEx less depreciation —
the reinvestment beyond maintaining existing assets), subtracts
the change in non-cash working capital, and adjusts for net
debt issuance: `FCFE = Net Income - Net CapEx - ΔNWC + Net
Debt Issued`. The net-CapEx form already absorbs the non-cash
depreciation reversal, so no separate D&A add-back is required
in this notation. [Backing card](../.claude/knowledge/05_equity/eq-fcfe-fcff-decomposition.md#mathematical-reasoning)

FCFF is the cash flow available to all capital providers
before any debt-service payments. The Damodaran construction
starts from after-tax operating income, subtracts net capital
expenditures, and subtracts the change in non-cash working
capital: `FCFF = EBIT · (1 - t) - Net CapEx - ΔNWC`. FCFF
excludes all financing-side effects (interest, debt repayment,
debt issuance); those effects appear in the discount-rate
side via WACC. The equivalent gross-CapEx form `FCFF = EBIT ·
(1 - t) + D&A - CapEx - ΔNWC` is algebraically identical
because `Net CapEx = CapEx - D&A`; the two notations must not
be mixed because doing so double-counts depreciation.
**Source:** Damodaran (2012) Ch.10 pp.359-383.

The reconciliation identity links FCFE and FCFF through the
financing-side bridge: `FCFE = FCFF - Interest · (1 - t) +
Net Debt Issued`. Starting from FCFF (cash available to all
capital providers), subtract the after-tax interest paid to
debt holders (the cash that goes to debt service), then add
back any net new debt the firm issued (cash inflow from
financing). The remainder is FCFE — what is left for equity
holders. [Backing card](../.claude/knowledge/05_equity/eq-fcfe-fcff-decomposition.md#mathematical-reasoning)

In the DDM-vs-FCFE comparison, the gap between FCFE and actual
dividends measures the firm's distribution discipline. A firm
that distributes substantially less than its FCFE accumulates
cash on its balance sheet (or invests in non-operating assets);
a firm that distributes more than its FCFE is borrowing or
issuing equity to sustain the payout. The DDM uses actual
dividends as the cash flow; the FCFE model uses potential
dividends. The two converge when distribution equals capacity.
**Source:** CFA L1 Curriculum (2022) Vol.4/pp.361-416.

### 3.3 Terminal Value and Sensitivity

A discounted-cash-flow valuation cannot forecast cash flows
forever. Beyond a finite explicit-forecast horizon `N`, the
analyst summarizes all subsequent cash flows in a single
terminal value `TV_N`. The terminal value is itself a present-
value computation done as of date `N`, then discounted back to
today at the same rate used through the explicit period.
**Source:** Damodaran (2012) Ch.12 pp.429-457.

Terminal value almost always dominates the headline valuation,
especially for growth firms or firms with short explicit-
forecast horizons. A small change in the assumed terminal
growth rate or the assumed exit multiple can produce a large
change in present value because the terminal value is the
longest-duration component of the valuation. The two main
forms are Gordon-growth perpetuity (the firm reaches a stable-
growth state and grows forever at `g_stable`) and exit
multiple (the firm is valued at `N` using a relative-
valuation multiple applied to a `N`-period earnings or cash-
flow measure). [Backing card](../.claude/knowledge/05_equity/eq-terminal-value-and-sensitivity.md#mathematical-reasoning)

The Gordon-growth perpetuity formula `TV_N = CF_{N+1} / (r -
g_stable)` derives from the geometric-series collapse of an
infinite stable-growth cash-flow stream evaluated at date
`N`. The convergence condition `g_stable < r` is identical to
the DDM Gordon-growth special case. The sensitivity of TV to
`g_stable` is governed by the partial derivative `d(TV_N) /
d(g_stable) = CF_{N+1} / (r - g_stable)^2`, which grows
quadratically as `g_stable` approaches `r`. The denominator
shrinks rapidly near the convergence boundary, so a small
upward shift in `g_stable` produces a disproportionate jump in
TV. **Source:** Damodaran (2012) Ch.12 pp.429-457.

The exit-multiple form values the firm at horizon `N` using a
relative-valuation multiple applied to an `N`-period earnings,
cash-flow, sales, or book-value measure: `TV_N = multiple_N ·
X_N`. The multiple is selected from comparable companies'
multiples or from the firm's own historical multiples; the
choice of `X_N` (EBITDA, EBIT, revenue, book value) determines
which multiple family applies. The exit-multiple form imports
a relative-valuation judgement into a DCF framework, mixing
the two valuation paradigms — useful when the stable-growth
assumption is implausible. [Backing card](../.claude/knowledge/05_equity/eq-terminal-value-and-sensitivity.md#mathematical-reasoning)

The reinvestment-consistency check writes the stable-growth
cash flow as `CF_{N+1} = CF_N · (1 + g_stable)` with the
implied reinvestment rate `RR_stable = g_stable / ROC_stable`
(where `ROC` is the stable-growth return on capital). If
reinvestment in the stable phase is too low to sustain the
assumed growth, the model has an internal inconsistency
between the cash flow and the growth rate. The cycle-
adjustment discipline carries through: explicit period
reflects the cycle; terminal value reflects mid-cycle.
**Source:** Damodaran (2012) Ch.15 pp.538-582.

## Chapter 4 — Comparable-Company, Sum-of-Parts, Cyclicality

This chapter pairs the relative-valuation methodology
(comparable-company analysis with peer-set selection and
multiple-family choice judgements) with the multi-business and
through-the-cycle adjustments that extend the basic DCF /
multiples engines: sum-of-parts valuation as the three-stage
`V_operating → Firm Value → Equity Value` bridge for
diversified firms, and cyclicality / cycle adjustment as the
normalization framework for firms whose earnings are dominated
by a multi-year economic or commodity cycle. **Source:**
Damodaran (2012) Ch.17 pp.616-634.

### 4.1 Comparable-Company Analysis

Comparable-company analysis values a target firm by reading off
the prices that the market currently assigns to similar firms.
A target that trades at a lower multiple than its peers is, in
relative terms, cheap; a target that trades at a higher
multiple is, in relative terms, rich. The valuation gives an
answer relative to the sector's current pricing — it does not
tell the analyst whether the entire sector is mispriced.
**Source:** Damodaran (2012) Ch.17 pp.616-634.

Peer-set construction is the central judgement. Damodaran
identifies several criteria: industry / sector classification,
business-line mix, scale, growth profile, profitability,
capital structure, and risk profile. A peer set selected only
by sector code (SIC, GICS) is weaker than one selected by
underlying business comparability; mismatched leverage in
particular biases equity multiples (P/E, P/B) even when the
underlying operations are similar. [Backing card](../.claude/knowledge/05_equity/eq-comparable-company-analysis.md#mathematical-reasoning)

The Damodaran `multiples-map` diagram primitive organizes
peer-multiple evidence as a strike-by-tenor-style grid: rows
are named comparables (peers, sector median, sector mean),
columns are price-multiple metrics (P/E, P/B, EV/EBITDA,
EV/Sales). Cells encode whether each peer trades rich, in
line, or cheap versus the target. The figure communicates the
cross-sectional spread without committing to numeric multiples.
**Source:** Damodaran (2012) Ch.17 pp.616-634.

Cross-multiple comparison turns disagreement into a diagnostic.
If the target appears cheap on EV/EBITDA but rich on P/E, the
gap is explained by the firm's capital structure or tax
position (the two multiples differ in how they treat interest
and depreciation). If cheap on P/Sales but rich on P/E, the
firm's margin profile differs from peers. Damodaran develops
the algebraic bridges between multiples in Ch.18 and Ch.19 to
support this kind of cross-diagnostic. [Backing card](../.claude/knowledge/05_equity/eq-comparable-company-analysis.md#mathematical-reasoning)

The fundamental version of comparable analysis writes the
multiple as a function of fundamentals (the justified-multiple
identity from Chapter 2). Comparing the actual multiple to the
justified multiple separates relative-valuation findings from
fundamental-valuation findings — a peer set that all trades
above fundamentals shows that the entire sector is rich on
fundamentals, not that the target is cheap relative to peers.
The CFA L1 frame presents comparable-company analysis as the
relative-valuation methodology used alongside DCF, identifies
peer-set selection and multiple-family choice as the two
central judgements, and emphasizes that relative valuation
answers a relative question — not an absolute mispricing
question. **Source:** CFA L1 Curriculum (2022) Vol.4/pp.361-416.

### 4.2 Sum-of-Parts Valuation

A multi-business firm — a conglomerate, a holding company, a
diversified industrial — has segments with different
economics: different growth rates, different margins, different
risk profiles, different capital intensities. An aggregate DCF
that uses a single discount rate and a single growth assumption
blurs those differences. Sum-of-parts (SOTP) valuation values
each segment separately and adds the pieces, preserving the
per-segment economics. **Source:** Damodaran (2012) Ch.16
pp.583-615.

The Damodaran Ch.16 three-stage SOTP bridge is: `V_operating =
sum over segments of (operating Value_segment_i) + PV(synergies)
- PV(corporate overhead) - holding-company discount`; `Firm
Value = V_operating + cash + marketable securities + other
non-operating assets`; `Equity Value = Firm Value - gross
debt - preferred - minority interests - other nonequity
claims`. The three-stage form respects both Damodaran's
textbook decomposition and the established 05-subcorpus
definition of "non-operating assets" as including cash. By
isolating cash in the firm-value stage and using gross debt
in the equity-value stage, the cash-double-count error of a
2-stage form (which mixes non-operating assets and net debt)
is structurally avoided. [Backing card](../.claude/knowledge/05_equity/eq-sum-of-parts-valuation.md#mathematical-reasoning)

The per-segment methodology can be DCF (discounting segment-
level cash flows at a segment-specific cost of capital),
comparable-company multiples (applying peer multiples for the
segment's industry to the segment's matching scale variable),
or asset-based (book value or net asset value for asset-heavy
segments). Damodaran's recommendation is to choose the
methodology that best matches the segment's economics, not to
force a single methodology across all segments. The segment-
cost-of-capital adjustment mirrors the bottom-up beta
construction: each segment carries the cost of capital
appropriate to a pure-play firm in that industry. **Source:**
Damodaran (2012) Ch.16 pp.583-615.

The parent-level adjustments are SOTP-specific machinery that
an aggregate DCF avoids by construction: corporate overhead
(present value of unallocated headquarters expenses); holding-
company discount (markdown applied when the market historically
values diversified holding companies below NAV, attributed to
governance frictions or capital-allocation inefficiency);
cross-segment synergies (present value of revenue or cost
benefits from combined ownership); consolidated debt allocation
(attributing the firm's debt across segments by value-weighted
or business-judgement rule). [Backing card](../.claude/knowledge/05_equity/eq-sum-of-parts-valuation.md#mathematical-reasoning)

The CFA L1 frame presents SOTP as a complement to aggregate DCF
for multi-business firms, identifies segment-specific cost of
capital as the methodological core, and emphasizes that parent-
level adjustments (overhead, holding-company discount) are the
SOTP-specific machinery. The deeper depth — spinoff /
carve-out transaction mechanics, breakup-arbitrage spread
analytics, M&A premium-on-control — belongs to future-04 /
future-12. **Source:** CFA L1 Curriculum (2022) Vol.4/pp.361-416.

### 4.3 Cyclicality and Cycle Adjustment

A cyclical firm's reported earnings swing dramatically over a
multi-year cycle: high during the upswing, low or negative
during the trough. Reading a current-year multiple off these
swinging earnings gives a misleading picture — a low P/E
during a peak earnings year is not cheap, and a high P/E
during a trough year is not expensive. The market knows this;
the multiple compresses at peaks and expands at troughs to
compensate. The analyst's job is to value the firm THROUGH
the cycle, not at a moment in the cycle. **Source:**
Damodaran (2012) Ch.11 pp.384-428.

Cycle adjustment normalizes the cyclical input — earnings,
margins, return on capital — to a mid-cycle level reflecting
the firm's average performance over the full cycle. The
three normalization routes in Damodaran's frame: (a) average
historical earnings over a full cycle (Shiller-style smoothing);
(b) average historical margin applied to current revenues
(preserves current scale, normalizes profitability); (c) mid-
cycle return on capital combined with current invested capital
(preserves current capital base, normalizes profitability). The
same DCF and multiples machinery operates on the normalized
inputs. [Backing card](../.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md#mathematical-reasoning)

The DCF-cycle dispatch carries through to the cyclical case.
The explicit-forecast period should span at least one full
cycle so the model captures both peak and trough years; a
forecast that spans only the upswing or only the downswing
inherits the bias of the selected window. The terminal-value
form should use mid-cycle profitability — applying peak
margins to a perpetuity terminal value embeds peak-cycle
conditions forever, and applying trough margins does the
opposite. **Source:** Damodaran (2012) Ch.22 pp.808-844.

The cycle-adjusted multiple — applying a peer-multiple central
tendency to a cycle-adjusted scale variable — bridges relative
valuation to through-the-cycle thinking. The Shiller cyclically-
adjusted P/E (CAPE) is the canonical instance: P/E computed on
a ten-year average of inflation-adjusted earnings rather than
current earnings. The same logic generalizes to EV/EBITDA on
smoothed EBITDA, P/B on cycle-adjusted book value, and
sector-mean-reversion diagnostics. [Backing card](../.claude/knowledge/05_equity/eq-cyclicality-and-cycle-adjustment.md#mathematical-reasoning)

The reinvestment-rate identity from sustainable-growth applies
cycle-adjusted as well: stable-state growth in the terminal
year requires reinvestment consistent with mid-cycle ROC, not
peak or trough ROC. Mismatching cycle-position assumptions
between the growth rate and the reinvestment rate produces an
internal inconsistency that no amount of explicit-forecast
detail can repair. The CFA L1 frame addresses cyclicality in
the industry-and-company analysis reading: cyclical industries
are characterized by demand sensitivity to the business cycle,
the analyst should distinguish secular from cyclical drivers,
and forecasting through the cycle requires explicit treatment
of cycle position. **Source:** CFA L1 Curriculum (2022)
Vol.4/pp.307-360.

## Chapter 5 — Cost of Capital, Multiples Dispersion, Per-Share, and Private Valuation

This chapter develops the measurement-and-process surface — the
inversion of DDM/DCF to recover the implied cost of capital
from observed prices; the cross-firm spread of multiples within
a peer set decomposed into fundamentals-explained and
idiosyncratic components; the universe-wide cross-sectional
multiples distribution with Damodaran's regression-based
fundamentals-to-multiples link at intuition depth; the L1-
process discipline for estimating the cost of equity; the
private-vs-public valuation adjustments anchored on the
illiquidity discount; and the share-count-and-per-share-effect
mechanics that bridge aggregate equity value to per-share
intrinsic value. **Source:** Damodaran (2012) Ch.8 pp.279-332.

### 5.1 Implied Cost of Capital — Foundations

Every intrinsic-value model has the form `V_0 = sum CF_i / (1
+ r)^i`. The implied-cost-of-capital approach inverts the
model: given an observed price `P_0` and a forecast of
expected cash flows, solve for the discount rate `r*` that
makes the model's value equal the observed price. The market's
price is treated as the output of an unobserved investor-
required-return computation; the analyst recovers that
required return by inverting the pricing machinery. **Source:**
Damodaran (2012) Ch.8 pp.279-332.

The implied cost of capital is the alternative to the CAPM-
input approach. Where CAPM constructs `r` from a riskless rate
and a beta-times-equity-risk-premium term, the implied
approach reads `r*` off market prices directly. The two
methods are complementary: CAPM gives a model-based required
return the analyst supplies as input; the implied approach
gives a market-based required return the analyst recovers as
output. Comparing the two is itself a diagnostic — a material
gap suggests either CAPM input mis-specification or market
mispricing. [Backing card](../.claude/knowledge/05_equity/eq-implied-cost-of-capital-foundations.md#mathematical-reasoning)

The Gordon-growth special case admits a closed-form inversion.
The DDM Gordon-growth equation `P_0 = D_1 / (r* - g)`
rearranges to the dividend-yield-plus-growth identity: `r* =
D_1 / P_0 + g`. Interpreted: the implied cost of equity equals
the forward dividend yield plus the perpetual growth rate.
For a stable-growth mature firm, the cost of equity is the
dividend yield the investor receives plus the growth rate the
dividend is expected to deliver. **Source:** Damodaran (2012)
Ch.14 pp.487-537.

The firm-DCF inversion replaces dividends with FCFF and the
cost of equity with WACC: `EV_0 = sum FCFF_i / (1 + WACC*)^i
+ TV_N / (1 + WACC*)^N`. The implied WACC is then decomposed
into implied cost of equity and after-tax cost of debt by
holding the capital-structure weights and the after-tax cost
of debt fixed. The aggregate-market analogue — inverting an
index price plus aggregate forecast cash flows — produces the
implied equity risk premium time series covered in Chapter
6.4. [Backing card](../.claude/knowledge/05_equity/eq-implied-cost-of-capital-foundations.md#mathematical-reasoning)

The CFA L1 frame presents the dividend-yield-plus-growth
identity as the canonical implied-cost-of-equity intuition;
the multi-stage iterative inversion and the implied-WACC
decomposition are discussed at higher CFA levels. The 05
extension card in Chapter 6.4 develops the data-pipeline
mechanics for the aggregate-market inversion at intuition
depth, with deeper econometric estimation deferred to future-01.
**Source:** CFA L1 Curriculum (2022) Vol.4/pp.361-416.

### 5.2 Multiples Dispersion

Even within a tight peer set — same industry, similar scale,
comparable business model — multiples scatter substantially
across firms. Dispersion is the cross-firm spread of multiples
around the sector central tendency, and its width is a
diagnostic of how much information the central tendency loses.
**Source:** Damodaran (2012) Ch.18 pp.635-689.

The first question dispersion answers is structural: how much
of the spread reflects differences in fundamentals (growth,
payout, risk, leverage, profitability) versus how much is
idiosyncratic noise that should mean-revert. A high-dispersion
sector with fundamentals-explained spread is not a signal that
any single peer is mispriced — it is a signal that the peer
set is heterogeneous on fundamentals and the comparable-
company exercise should price each peer on its own
fundamentals, not on the sector mean. A high-dispersion
sector with idiosyncratic-noise spread is the opposite signal:
the central tendency carries information and outliers likely
revert. [Backing card](../.claude/knowledge/05_equity/eq-multiples-dispersion.md#mathematical-reasoning)

The fundamentals-explained component comes from cross-firm
differences in the drivers of justified multiples. The
justified P/E identity `(P/E_1)_justified = payout / (r - g)`
expresses what the multiple should be given the firm's payout,
growth, and cost-of-equity inputs; firms with higher growth,
higher payout, or lower risk should trade at higher P/E.
Cross-firm spread that aligns with cross-firm spread in these
drivers is fundamentals-explained — rational heterogeneity,
not mispricing. **Source:** Damodaran (2012) Ch.18 pp.635-689.

The book-value family (P/B, EV/Capital) tends to show wider
dispersion than the earnings family (P/E, EV/EBIT) because book
values reflect accumulated investment under varying accounting
treatments (depreciation policies, impairment timing,
acquisition goodwill), and the cross-firm comparability of
book values is weaker. The revenue family (P/Sales, EV/Sales)
shows different dispersion patterns because cross-firm margin
variation drives the spread. [Backing card](../.claude/knowledge/05_equity/eq-multiples-dispersion.md#mathematical-reasoning)

The CFA L1 frame presents multiples dispersion as the cross-
firm spread within a sector, identifies fundamentals-driven
heterogeneity as the primary source, and emphasizes that the
sector central tendency loses information when dispersion is
wide. The deeper depth — Damodaran's regression-based
fundamentals-to-multiples link at intuition level — is in
Chapter 5.3 of this volume; the further depth (Fama-MacBeth
two-pass machinery, errors-in-variables corrections) belongs
to future-01 per DEC-1. **Source:** CFA L1 Curriculum (2022)
Vol.4/pp.361-416.

### 5.3 Cross-Sectional Multiples Distribution

When the analyst widens the lens from a tight peer set to a
full sector or full-market universe of many firms, the
distribution of multiples becomes a population-level object.
The cross-sectional distribution of P/E across all listed
equities at any point in time is not a tight cluster around a
sector mean — it is a long-tailed right-skewed distribution
with substantial mass of negative-P/E firms (loss-makers), a
wide bulk near the sector medians, and a thin tail of very
high P/E firms. **Source:** Damodaran (2012) Ch.17 pp.616-634.

The cross-sectional perspective answers a different question
than within-peer dispersion. The within-peer question is:
among similar firms, how much do multiples spread? The cross-
sectional question is: across the universe, what explains why
some firms trade at much higher multiples than others?
Damodaran's empirical observation is that, at L1 intuition
depth, the relationship is approximately linear in the right
transformations of fundamental drivers. [Backing card](../.claude/knowledge/05_equity/eq-cross-sectional-multiples-distribution.md#mathematical-reasoning)

The fundamentals-to-multiples cross-sectional regression in
symbolic form expresses each firm's multiple as a linear
combination of fundamental drivers plus a firm-specific
residual: `P/E_j = alpha + beta_g · g_j + beta_payout ·
payout_j + beta_r · r_j + beta_leverage · leverage_j + e_j`.
The expected coefficient signs are positive on growth, positive
on payout, negative on cost of equity. The residual `e_j` is
the firm-specific deviation from the universe-wide
fundamentals-to-multiples mapping. **Source:** Damodaran (2012)
Ch.18 pp.635-689.

The cross-sectional benchmark is an alternative to the within-
peer benchmark. The within-peer approach values a target
against the median of a tight set of similar firms; the cross-
sectional approach values the target against the universe-wide
regression line: `predicted multiple_target = intercept +
slopes · fundamentals_target`. The two benchmarks disagree
when the target's sector trades systematically rich or cheap
relative to the universe; the within-peer view says "the
target is in line with peers" while the cross-sectional view
says "the entire peer set is rich relative to the universe."
Damodaran recommends running both and triangulating. [Backing
card](../.claude/knowledge/05_equity/eq-cross-sectional-multiples-distribution.md#mathematical-reasoning)

The CFA L1 frame presents the cross-sectional fundamentals-to-
multiples link at intuition depth, identifies regression as
the empirical tool that recovers it, and emphasizes that the
regression is a one-snapshot benchmark, not a time-series
prediction. The deeper depth — Fama-MacBeth two-pass
machinery, panel-vs-cross-section choice, errors-in-variables
corrections — is deferred to future-01 per DEC-1. Short-
horizon return predictability and forecasting econometrics
also belong to future-01. **Source:** CFA L1 Curriculum
(2022) Vol.4/pp.361-416.

### 5.4 Equity Cost of Capital Estimation

Estimating a firm's cost of equity is not a single calculation
— it is a sequence of input choices, each of which the analyst
must defend. CAPM says `r_e = Rf + beta · ERP`; that equation
hides three input questions: which riskless rate proxy to use,
which beta estimate to use, and which ERP estimate to use. The
answers depend on the firm being valued, the cash-flow horizon
being discounted, and the analyst's mission. **Source:**
Damodaran (2012) Ch.8 pp.279-332.

The L1-process discipline is to make each input choice
explicit and internally consistent: match the riskless rate
to the cash-flow currency and tenor; use a beta that reflects
the firm's forward-looking business mix (top-down regression
beta only when the firm is stable, bottom-up beta otherwise);
use an ERP that is consistent with the riskless rate's
currency and the analyst's historical-vs-implied estimation
choice. Failure to align these inputs produces a cost of
equity that is internally inconsistent. [Backing card](../.claude/knowledge/05_equity/eq-equity-cost-of-capital-estimation.md#mathematical-reasoning)

Bottom-up beta construction in symbolic form unlevers each
peer's regression beta by removing the peer's financial-
leverage effect (Hamada-style): `beta_unlevered_peer_k =
beta_levered_peer_k / (1 + (1 - t) · (D/E)_peer_k)`. Aggregate
to industry / segment unlevered beta (median or revenue-
weighted across peers in the industry). Aggregate firm
unlevered beta across the firm's business segments (value- or
revenue-weighted). Relever to the firm's target capital
structure: `beta_relevered_firm = beta_unlevered_firm · (1 +
(1 - t) · (D/E)_target_firm)`. The unlever step is a
quotient (REMOVES leverage), not a product. **Source:**
Damodaran (2012) Ch.8 pp.279-332.

The internal consistency rule pairs the inputs: USD cash flows
discounted at a U.S. cost of equity should pair a U.S.
Treasury riskless rate with a U.S.-equity-market-derived ERP
and a beta referenced to a U.S. market-portfolio proxy. Mixing
across currencies or markets requires explicit translation
(currency forward parity on cash flows; CRP add-ons for
emerging-market exposure). The historical-vs-implied ERP
comparison framework is the analyst's choice mechanism (see
1.3 of this volume). [Backing card](../.claude/knowledge/05_equity/eq-equity-cost-of-capital-estimation.md#mathematical-reasoning)

The CFA L1 frame presents CAPM as the canonical cost-of-
equity formula, identifies the three inputs (Rf, beta, ERP) as
the required estimates, and emphasizes internal consistency
across the inputs. The bottom-up beta construction is covered
as a "when to use" alternative — the L1 default is regression
beta on a stable firm, with bottom-up reserved for firms with
business-mix changes or insufficient trading history.
**Source:** CFA L1 Curriculum (2022) Vol.4/pp.361-416.

### 5.5 Private vs Public Equity Valuation — L1

A private firm's intrinsic value follows the same DCF /
multiples machinery as a public firm — present-value expected
cash flows, benchmark against peer multiples — but four
practical differences make private valuation harder. The firm
has no observed market price, no continuously updated trading
history, looser accounting standards, and an owner whose
wealth is concentrated in the firm rather than diversified.
Each affects either the cash-flow forecast or the discount
rate. **Source:** Damodaran (2012) Ch.24 pp.870-906.

The single most distinctive feature is illiquidity. A buyer of
a private equity stake cannot sell quickly into a continuous
secondary market; the only exits are negotiated sales, IPO,
or holding to maturity. Damodaran's intuition: the absence of
liquid exit imposes a cost on the buyer that should be
reflected as either a higher discount rate or a discount
applied directly to the intrinsic value computed under public-
firm assumptions. The illiquidity discount is the bridge
between the public-firm valuation methodology and the private-
firm answer. [Backing card](../.claude/knowledge/05_equity/eq-private-vs-public-equity-valuation-l1.md#mathematical-reasoning)

The valuation motive matters because each motive identifies a
different buyer with a different ability to mitigate
illiquidity. A sale to another private buyer carries the full
illiquidity discount because the new owner inherits the same
illiquidity problem. A sale to a publicly traded firm via
acquisition reduces or eliminates the illiquidity discount
because the acquirer can absorb the asset into its own
publicly traded equity. An initial public offering also
reduces the discount, with the residual reflecting the IPO-
period restriction and the post-IPO trading float. **Source:**
Damodaran (2012) Ch.24 pp.870-906.

The owner-concentration adjustment is a second L1 distinction.
The owner of a private firm typically holds a large fraction
of personal wealth in the firm, so the relevant risk measure
is total risk (not just systematic-market-risk beta). For a
sale to a private buyer who will also be undiversified, the
cost of equity may be adjusted upward to reflect total-risk
pricing. For a sale to a publicly traded firm or a diversified
institutional buyer, the standard CAPM beta-based cost of
equity applies. The total-risk adjustment in Damodaran's frame
uses an `R-squared`-based scaling: `r_e_total = Rf + (beta /
sqrt(R-squared)) · ERP`. [Backing card](../.claude/knowledge/05_equity/eq-private-vs-public-equity-valuation-l1.md#mathematical-reasoning)

The illiquidity discount in the L1 frame is calibrated against
restricted-stock studies. The intuition: restricted-stock
issues trade at observed discounts to the unrestricted-share
price during the restriction period; those observed discounts
are a market-derived estimate of the cost of holding a public
equity that cannot be quickly sold. The Damodaran calibration
varies with firm size, profitability, business stability, and
the specific motive for the valuation. The deeper restricted-
stock empirical research — and detailed exit-horizon
adjustments — belongs to future-12 Alternative Investments at
higher CFA levels. **Source:** Damodaran (2012) Ch.24
pp.870-906.

### 5.6 Share Count and Per-Share Effects

Equity valuation produces an aggregate value — the value of
all equity claims combined. To get the per-share value the
investor cares about, the analyst divides aggregate value by
share count. The choice of share count is not mechanical: a
firm with employee stock options, convertible bonds, warrants,
or restricted stock units has a basic share count smaller
than the share count that would result if all in-the-money or
expected-to-be-exercised contingent claims were settled. Per-
share value computed against the wrong share count overstates
value. **Source:** Damodaran (2012) Ch.16 pp.583-615.

Per-share intrinsic value in symbolic form bridges aggregate
equity value to per-share value via the appropriate share
count. The diluted share count adjusts the basic count for the
effect of contingent claims using the standard accounting
treatment (treasury-stock method for options and warrants;
if-converted method for convertibles). Diluted shares are at
least as large as basic shares, with the gap reflecting the
dilution attributable to contingent claims. [Backing card](../.claude/knowledge/05_equity/eq-share-count-and-per-share-effects.md#mathematical-reasoning)

The cash-flow / share-count match matters: the cash flows
being valued must be consistent with the share count being
divided by. If cash flows are projected after deducting
expected stock-based compensation expense (which captures the
cost of issuing shares to employees), then the share count
should be the current diluted count without further adjustment
for future issuance. If cash flows are projected without
deducting stock-based compensation, then the share count must
increase over the forecast horizon to reflect future issuance.
The double-counting and under-counting errors that arise from
mismatching are the primary defect Damodaran warns against.
**Source:** Damodaran (2012) Ch.16 pp.583-615.

The buyback-and-issuance bridge for forward-looking share
count: expected future buybacks reduce the share count over
the forecast horizon (the firm uses cash to retire shares);
expected future issuance (for stock-based compensation, for
acquisitions, for equity raises) increases the share count.
The forward-looking share count at horizon `T` is `share count
at T = share count today - expected net buybacks (1..T) +
expected net issuance (1..T)`. Per-share value at horizon `T`
divides forward equity value at `T` by this forward share
count. [Backing card](../.claude/knowledge/05_equity/eq-share-count-and-per-share-effects.md#mathematical-reasoning)

The 05 boundary-discipline note: share-count-and-per-share-
effects are treated here as VALUATION INPUTS — the analyst
takes the firm's current and expected share-count trajectory
as given, and uses the resulting forward share count to bridge
aggregate equity value to per-share intrinsic value. Share-
count-policy CHOICE (buyback-vs-dividend decision, optimal
payout choice, capital-structure interaction with share-count
policy) is a corporate-finance question deferred to future-04.
The CFA L1 frame presents basic and diluted share count as
the two denominators, treasury-stock and if-converted methods
as the standard dilution adjustments, and the cash-flow /
share-count consistency rule. **Source:** CFA L1 Curriculum
(2022) Vol.4/pp.271-306.

## Chapter 6 — Security-Level Factor Implementation (Extension)

The closing chapter specializes 09's multifactor-pricing
extension into security-level factor implementation: the
canonical Fama-French construction of HML and SMB portfolio-
factor returns and their multivariate factor-beta regression;
security-level value and momentum scoring with low-P/E /
low-P/B value signals and trailing-12-minus-1-month momentum;
security-level quality and low-vol scoring as risk / scoring
INPUTS anchored on Damodaran's distress-cost and risk-
parameter framework; the aggregate-market analogue of the
implied-cost-of-capital inversion that produces Damodaran's
monthly implied-ERP series; and industry / sector factor
models with sector-specific multiples linkages and the
financial-service-firms exemplar. **Source:** Damodaran (2012)
Ch.4 pp.120-155.

Per DEC-1, all extension cards stay at signals + ranking +
scoring intuition depth; Fama-MacBeth two-pass regression
machinery, errors-in-variables corrections, panel-vs-cross-
section choice, IC estimation, factor-timing econometrics,
Sharpe-ratio-targeting machinery, and time-series estimation
depth belong to future-01 Quantitative Methods. Standalone
low-volatility anomaly and quality-outperformance / QMJ / BAB
premium claims are post-Damodaran-2012 research outside Ch.6
coverage and are explicitly out of scope for this chapter.
**Source:** Damodaran (2012) Ch.6 pp.183-245.

### 6.1 Fama-French Construction at Security Level

CAPM predicts that a single market-beta factor explains the
cross-section of equity expected returns. Damodaran's Ch.6
market-efficiency evidence shows this prediction is empirically
incomplete: firms with high book-to-market ratios (low P/B,
"value") have historically earned excess returns relative to
firms with low book-to-market ratios ("growth"); firms with
small market capitalization have historically earned excess
returns relative to firms with large market capitalization.
**Source:** Damodaran (2012) Ch.6 pp.183-245.

The Fama-French construction takes these patterns and
operationalizes them as PORTFOLIO FACTORS at the security
level: long a portfolio of high-B/M securities and short a
portfolio of low-B/M securities constructs the value factor;
long small-cap and short large-cap constructs the size factor.
Each factor is itself a portfolio return series that the
analyst can use to estimate a security's exposure (its beta on
that factor) by regression. The single-beta CAPM generalizes
to a multi-beta model with one beta per factor. [Backing
card](../.claude/knowledge/05_equity/eq-fama-french-construction-at-security-level.md#mathematical-reasoning)

The Fama-French three-factor cost-of-equity equation in
symbolic form expresses required return as a sum of factor-
beta-times-factor-premium contributions: `r_i = Rf + beta_i_M
· (E[Rm] - Rf) + beta_i_HML · E[HML_premium] + beta_i_SMB ·
E[SMB_premium]`. The market-beta factor uses the same single-
factor exposure CAPM uses; HML and SMB are constructed by
sorting the universe on B/M and market cap respectively,
taking top and bottom quantiles, and computing the long-short
spread. **Source:** Damodaran (2012) Ch.6 pp.183-245.

The factor-beta estimation runs a multivariate regression of
the security's excess return on the three factor return
series: `(R_i_t - Rf_t) = alpha_i + beta_i_M · (Rm_t - Rf_t)
+ beta_i_HML · HML_t + beta_i_SMB · SMB_t + e_i_t`. Slope
estimates are the security's exposures; alpha is the residual
return not explained by the three factors; the residual `e_i_t`
is the firm-specific random component at time t. The deeper
estimation theory belongs to future-01 per DEC-1. [Backing
card](../.claude/knowledge/05_equity/eq-fama-french-construction-at-security-level.md#mathematical-reasoning)

The cross-vertical bridge to 09 is direct: 09's
`pm-multifactor-asset-pricing-intuition.md` covers the asset-
pricing-theory framing of multifactor models at the portfolio
level; this chapter supplies the security-level construction
that 09 deferred. The Fama-French model is one specific
multifactor instantiation; the broader multifactor framework
includes APT (Arbitrage Pricing Theory), which Damodaran
discusses in Ch.4 alongside CAPM as the alternative single-
vs-multifactor decomposition. **Source:** Damodaran (2012) Ch.4
pp.120-155.

### 6.2 Value and Momentum Factor Scoring

Damodaran's Ch.6 market-efficiency evidence documents two
persistent cross-sectional return patterns: value securities
(low P/E, low P/B, high B/M) have outperformed growth
securities over long horizons, and momentum securities (those
with positive recent price returns or positive post-earnings-
announcement drift) have outperformed those with negative
recent returns. The factor-scoring exercise turns these into
security-level signals an analyst can use to rank the cross-
section. **Source:** Damodaran (2012) Ch.6 pp.183-245.

A factor score is a security's standardized position on a
signal relative to the cross-section: a high value score means
the security is among the cheapest in the universe by P/E or
P/B; a high momentum score means the security has had the
strongest recent price performance. Scoring is the
intermediate step between raw signals (P/E, trailing-12-month
return) and portfolio construction (long high-score, short
low-score). [Backing card](../.claude/knowledge/05_equity/eq-value-and-momentum-factor-scoring.md#mathematical-reasoning)

The momentum scoring in symbolic form computes the security's
trailing return over a chosen horizon, excludes the most
recent month to remove short-horizon-reversal contamination,
ranks securities by this windowed return, and standardizes:
`trailing_return_j_T = product of (1 + monthly_return_j_t)
for t in [T-12, T-1]`. The excluded last month captures the
short-horizon-reversal component documented in Damodaran Ch.6:
at horizons under one month, prices revert; the exclusion
removes the reversal noise from the longer-horizon momentum
signal. **Source:** Damodaran (2012) Ch.6 pp.183-245.

The composite scoring aggregates per-factor scores into a
single ranking. The simplest equal-weight composite takes the
per-factor average; the IC-weighted composite weights each
factor by its historical predictive power; the risk-adjusted
composite weights inversely to factor volatility. Damodaran's
Ch.6 evidence supports these constructions at intuition /
signals + ranking depth; the deeper question of WHEN to weight
each factor differently (factor-timing) and HOW to estimate
factor IC (information coefficient) is in the econometric
machinery deferred to future-01. [Backing card](../.claude/knowledge/05_equity/eq-value-and-momentum-factor-scoring.md#mathematical-reasoning)

The portfolio-implementation bridge uses the composite ranking
to construct a long-short portfolio: long the top quantile,
short the bottom quantile (or long-only the top quantile if
shorting is not permitted). The per-period return of the
long-short portfolio is the realized factor premium for the
analyst's specific construction; the long-run mean of these
returns is the analyst's estimate of the expected factor
premium. **Source:** Damodaran (2012) Ch.6 pp.183-245.

### 6.3 Quality and Low-Vol Factor Scoring

Damodaran's Ch.4 risk-models and distress-cost discussion plus
Ch.8 risk-parameter / beta-construction discussion together
support two cross-sectional SCORING INPUTS that extend the
value+momentum scoring framework: quality (firms scored by
financial-condition signals — profitability, earnings
stability, distress proxies — that feed into cost-of-equity
adjustments) and low-volatility (firms scored by realized
return variability and market-beta as risk-input signals that
feed into bottom-up beta construction). **Source:** Damodaran
(2012) Ch.4 pp.120-155.

A quality signal captures the cross-firm spread in financial-
condition characteristics: profitability (return on capital,
return on equity), stability (low earnings variability, low
cash-flow variability), and balance-sheet strength (low
leverage, high interest-coverage). Damodaran Ch.4's discussion
of distress costs in the cost-of-capital framing is the primary
anchor: firms with higher distress probability bear additional
costs that erode value and that the market should price as a
higher required return. The quality scoring use case is as an
INPUT to the cross-sectional ranking framework — analysts who
use the four-factor composite extend it from value+momentum
to value+momentum+quality+low-vol. [Backing card](../.claude/knowledge/05_equity/eq-quality-and-low-vol-factor-scoring.md#mathematical-reasoning)

A low-volatility signal captures the cross-firm spread in
realized return variability or in market-beta. The two
canonical low-vol signals are trailing realized volatility
(the standard deviation of the security's daily or weekly
returns over a multi-year window) and market-beta (the
security's regression-beta on the market portfolio over the
same window). The signals are anchored on Damodaran's risk-
input framework — Ch.4 alternative risk models for the
realized-volatility input and Ch.8 beta and risk-parameter
estimation for the market-beta input. **Sources:** Damodaran
(2012) Ch.4 pp.120-155 + Ch.8 pp.279-332.

The signals are NOT anchored on any Ch.6-documented low-vol
anomaly. Damodaran's Ch.6 anomaly catalogue covers size,
low-P/E, low-P/B, momentum, reversal, and post-earnings-
announcement drift; standalone low-vol anomaly and quality-
outperformance / QMJ / BAB premium claims are post-Damodaran-
2012 research outside Ch.6 coverage and out of scope for this
chapter. **Source:** Damodaran (2012) Ch.6 pp.183-245.

The four-factor composite extends the value+momentum two-
factor composite by adding quality and low-vol scores. The
weighting choice (equal-weight, IC-weighted, risk-adjusted) is
the same as in the value+momentum framework; adding quality
and low-vol diversifies the cross-sectional return sources and
reduces the composite's exposure to any single factor's
volatility. The bottom-up beta construction from 5.4 supplies
the beta input for the low-vol signal; the consistency
discipline is to use the same beta construction across the
universe (all top-down regression betas, or all bottom-up
segment-weighted betas), not a mix. [Backing card](../.claude/knowledge/05_equity/eq-quality-and-low-vol-factor-scoring.md#mathematical-reasoning)

The cross-vertical bridge: the quality signals tie back to
Damodaran Ch.4's distress-cost framing of the cost of equity;
the low-vol signals tie back to the bottom-up beta construction
from 5.4. The upstream asset-pricing framing for multifactor
models including quality and low-vol extensions to the FF
three-factor canonical specification is in 09's
`pm-factor-models-intuition.md`. **Source:** Damodaran (2012)
Ch.4 pp.120-155.

### 6.4 Implied Cost of Capital from Market Prices

The implied-cost-of-capital foundations from 5.1 invert a
single firm's DDM/DCF to back out the firm's implied cost of
equity. The aggregate-market analogue inverts an INDEX's
DDM/DCF: given the observed S&P 500 level (or any equity
index level) and a forecast of aggregate index-level cash
flows (dividends plus net buybacks expected over the explicit-
forecast horizon, plus a terminal-value tail), the inversion
solves for the discount rate that equates the model's index-
level value to the observed level. **Source:** Damodaran (2012)
Ch.14 pp.487-537.

The aggregate inversion is repeated monthly to produce a TIME
SERIES of implied-ERP estimates. The series moves with market
prices and with forecast revisions: a market drawdown holding
cash-flow forecasts roughly constant will INCREASE the implied
ERP (the lower price implies a higher required return); an
upward revision to forecast cash flows holding prices constant
will also INCREASE the implied ERP (the higher cash-flow
forecast at the same price requires a higher discount rate to
keep the present-value equation in balance). The series is a
real-time
market-derived alternative to historical-average ERP and to
country-risk-premium-adjusted ERP. Damodaran maintains the
canonical monthly implied-ERP series on his website,
calibrated using this exact procedure. [Backing card](../.claude/knowledge/05_equity/eq-implied-cost-of-capital-from-market-prices.md#mathematical-reasoning)

The aggregate-market implied cost of capital equation in
symbolic form parallels the firm-level inversion with index-
level cash flows replacing single-firm dividends: `P_index_t =
sum_{i=1..N} CF_index_t+i / (1 + r*_market)^i + TV_index_t+N
/ (1 + r*_market)^N`. The implied ERP is the spread of
`r*_market` over the matched-tenor government-bond yield at
the same valuation date. The forecast cash-flow construction
is itself a non-trivial estimation problem; the intuition-
depth construction aggregates constituent-firm forecast
dividends + net buybacks into an index-level cash-flow
forecast at each horizon. **Source:** Damodaran (2012) Ch.14
pp.487-537.

The implied-ERP estimate has three primary use cases: (a) as
an input to firm-level cost-of-equity estimation that updates
with market conditions rather than the historical-average ERP
that ages slowly; (b) as a market-timing diagnostic — periods
of unusually high implied ERP suggest equity is cheap relative
to required-return assumptions, and unusually low implied ERP
suggests the opposite; (c) as a regime-shift detector — large
discrete jumps in implied ERP (e.g., during 2008-style events)
signal regime change in the market's required return.
[Backing card](../.claude/knowledge/05_equity/eq-implied-cost-of-capital-from-market-prices.md#mathematical-reasoning)

The historical-vs-implied ERP comparison framework uses the
implied-ERP series at the analyst's valuation date as the
forward-looking market-derived estimate, and the long-run
historical average of realized excess returns as the steady-
state historical estimate. The two estimates diverge during
regime shifts; the analyst's choice between them depends on
whether the valuation mission is steady-state (historical) or
current-conditions (implied). **Source:** Damodaran (2012)
Ch.14 pp.487-537.

### 6.5 Industry and Sector Factor Models

The Fama-French canonical three factors (market, value, size)
plus the quality and low-vol extensions describe cross-
sectional return spread that is invariant to which sector or
industry a security belongs to. But Damodaran Ch.20's sector-
specific multiples and Ch.21's industry-exemplar (financial
service firms) discussions show that significant cross-
sectional return spread comes from SECTOR-SPECIFIC structures:
a firm's industry classification itself carries a return
signal that the academic factors do not capture. **Source:**
Damodaran (2012) Ch.20 pp.726-770.

Sector- and industry-factor models treat a security's sector
membership as a categorical exposure — the security has a
non-zero exposure to its sector's factor and zero (or near-
zero) exposure to other sectors. The factor return is the
sector-portfolio return spread vs the broad market: long the
sector portfolio, short the market. Aggregating across sectors
produces a sector-factor model parallel to the FF factor model
but indexed by sector rather than by value/size/momentum.
[Backing card](../.claude/knowledge/05_equity/eq-industry-and-sector-factor-models.md#mathematical-reasoning)

A security's sector exposure is the security's sensitivity to
its sector factor, estimated as the regression slope of the
security's excess return on the sector factor's return. For a
pure-play firm the sector exposure is close to one for the
firm's own sector and near zero for other sectors; for a
diversified firm the sector exposures distribute across the
segments according to the firm's revenue mix (the same
revenue-share weighting used in bottom-up beta construction
from 5.4). **Source:** Damodaran (2012) Ch.21 pp.771-807.

The sector-specific-multiples link from Damodaran Ch.20 in
symbolic form expresses each sector's per-firm valuation in
terms of its sector-specific cash-flow driver: `EV_telecom =
multiple · subscriber_count`; `EV_energy = multiple ·
reserves`; `EV_software = multiple · annual_recurring_revenue`;
`P_REIT = multiple · book_value_or_FFO`; `EV_marketplace =
multiple · gross_merchandise_volume`. Each sector's multiple
is the per-firm cross-sectional median or mean within that
sector, with the dispersion structure inheriting from 5.2's
sector-conditional form. [Backing card](../.claude/knowledge/05_equity/eq-industry-and-sector-factor-models.md#mathematical-reasoning)

The industry-exemplar treatment in Damodaran Ch.21 (Valuing
Financial Service Firms) shows what makes an industry a
distinct factor: financial service firms' debt is a raw
material rather than a financing choice, regulatory capital
constraints replace market-driven capital structure, mark-to-
market accounting distorts trailing earnings, and reinvestment-
rate measurement is not standard. These structural differences
are not captured by the academic factors; they are captured
only by an industry-specific factor or by a separate industry-
specific valuation treatment. The depth of regression-
estimation econometrics for the sector-factor specification
— clustered standard errors, panel-vs-cross-section choice,
time-varying sector weights — is deferred to future-01 per
DEC-1. **Source:** Damodaran (2012) Ch.21 pp.771-807.

The 05 surface closes here. The 24-card deliverable spans
foundations (Chapter 1), DDM and multiples (Chapter 2), DCF
methodology (Chapter 3), comparable / sum-of-parts /
cyclicality (Chapter 4), measurement / per-share / private-
firm valuation (Chapter 5), and security-level factor
implementation (Chapter 6). Each chapter section traces back
to a backing card under `.claude/knowledge/05_equity/`; each
card's mathematical reasoning lives in its `## Mathematical
Reasoning` section; each card's primary anchor is Damodaran
Investment Valuation 4ed under the `primary-damodaran` Source
Stance. The 19 CFA-core cards cite CFA L1 Vol.4 Readings 36-38
as supporting evidence; the 5 extension cards (Chapter 6) are
Damodaran-only at intuition depth per DEC-1. The boundary
discipline against the other 16 subcorpora is documented in
the per-card `Out of scope:` declarations and in this
volume's chapter-overview boundary notes. **Source:** CFA L1
Curriculum (2022) Vol.4/pp.361-416.
