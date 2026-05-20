<!-- CHAPTER_OVERVIEW_MAP_V1
{
  "schema_version": 1,
  "subcorpus": "08_convertible_bonds",
  "chapters": [
    {"n": 1, "title": "Structure and Mechanics", "cards": [
      "cb-bond-anatomy-and-cashflows",
      "cb-conversion-feature-mechanics",
      "cb-call-and-put-protection",
      "cb-mandatory-vs-optional-conversion",
      "cb-mandatory-and-exotic-structures",
      "cb-issuer-motives",
      "cb-investor-clientele"
    ]},
    {"n": 2, "title": "Valuation Models", "cards": [
      "cb-parity-and-conversion-value",
      "cb-bond-floor-investment-value",
      "cb-conversion-premium",
      "cb-payoff-decomposition-bond-plus-call",
      "cb-binomial-tree-valuation",
      "cb-pde-and-free-boundary",
      "cb-monte-carlo-pricing"
    ]},
    {"n": 3, "title": "Credit Component", "cards": [
      "cb-credit-spread-machinery",
      "cb-default-and-recovery",
      "cb-credit-vs-equity-decomposition",
      "cb-greeks-delta-gamma-vega",
      "cb-bond-floor-investment-value"
    ]},
    {"n": 4, "title": "Equity Component", "cards": [
      "cb-greeks-delta-gamma-vega",
      "cb-volatility-surface",
      "cb-credit-vs-equity-decomposition"
    ]},
    {"n": 5, "title": "Arbitrage Strategies", "cards": [
      "cb-arbitrage-strategy",
      "cb-relative-value-screens",
      "cb-greeks-delta-gamma-vega",
      "cb-bond-floor-investment-value"
    ]},
    {"n": 6, "title": "Chinese-Market Practice", "cards": [
      "cb-china-trading-mechanics",
      "cb-china-call-redemption-rules",
      "cb-china-downward-conversion",
      "cb-china-csrc-disclosure-timing",
      "cb-china-exchange-price-limit-suitability-rules",
      "cb-china-csdc-settlement-mechanics",
      "cb-china-distressed-workouts",
      "cb-china-default-cohort-attribution",
      "cb-china-no-call-commitments",
      "cb-china-strong-call-game-theory",
      "cb-china-downward-reset-signaling",
      "cb-china-t-plus-zero-arbitrage",
      "cb-china-hkex-offshore-cb-comparison",
      "cb-china-szse-2025-cb-self-regulation-update",
      "cb-china-csdc-settlement-depth-2023-2025",
      "cb-china-asset-management-regulation-and-fund-suitability",
      "cb-china-vs-asian-equity-linked-comparative"
    ]},
    {"n": 7, "title": "Chinese-CB Trading Strategy Playbook", "cards": [
      "cb-china-cb-vs-eb-comparison",
      "cb-china-three-line-duplex-strategy",
      "cb-china-forced-redemption-tactics-2020s",
      "cb-china-double-low-strategy",
      "cb-china-downward-revision-game-strategy",
      "cb-china-basket-diversification-strategy"
    ]}
  ],
  "preface_cards": ["cb-bond-anatomy-and-cashflows"],
  "closing_cards": ["cb-bond-anatomy-and-cashflows"],
  "out_of_scope": [
    {"section": "6.9", "title": "Behavioral CB Anomalies and Cross-Border Investor Access", "rationale": "behavioral-finance treatments deferred to subcorpus 10 future-10; Bond Connect Southbound / Stock Connect / QFII channels deferred to a future cross-vertical extension"}
  ],
  "allow_duplicate_card_coverage": true
}
-->

# Subcorpus 08 — Chapter Overviews (Volume Backing Index)

This auxiliary file provides chapter-level backing index entries for the
convertible-bond volume draft at `volumes/cb-volume-draft.md`. Each chapter
overview below enumerates the chapter's cards with their primary anchor
sources, so a chapter-lead paragraph in the volume that previews multiple
cards can cite this file via
`[Backing card](_chapter_overviews.md#chapter-N-overview)` and transitively
inherit the per-card source markers in the corresponding section body.

The file is auxiliary (filename starts with `_`) and is not a deliverable
card; the card linter skips it. The volume citation checker accepts
anchored backing-card links to it because each chapter section below
carries inline source citations in its body.

The machine-readable explicit chapter→card mapping at the top of this
file (the `CHAPTER_OVERVIEW_MAP_V1` HTML comment block) is the canonical
source of truth for which cards belong to which chapter. Because the CB
volume's chapters are topically organized rather than dependency-ordered,
some cards (`cb-greeks-delta-gamma-vega`, `cb-bond-floor-investment-value`,
`cb-credit-vs-equity-decomposition`, `cb-bond-anatomy-and-cashflows`)
appear in multiple chapter overviews — the explicit map's
`allow_duplicate_card_coverage: true` flag permits this many-to-many
coverage, which the planned `TRANS-002-EXPLICIT-MAP` linter diagnostic
will validate. The FRA-pattern `TRANS-001` diagnostic (which assumes 1:1
H3→card mapping derived from dependency-order slicing) does not apply
here.

## Chapter 1 Overview

The Structure-and-Mechanics chapter develops the structural primitives
of a convertible bond as a hybrid bond-plus-option instrument: its
anatomy as a coupon-paying claim with an embedded option, the mechanics
of the embedded conversion right, the issuer's call protection and the
holder's put protection that bracket the issuer–holder game, the
special-case mandatory and exotic structures that flip option
ownership, and finally the two-sided "why issue / who holds" questions
that frame the market.

The bond-anatomy material defines the convertible's cash-flow ladder —
face value, coupon stream, maturity, conversion ratio q, conversion
price K_c = F / q — and the prospectus fields a holder reads first to
understand what is owned. **Source:** DeSpiegeleer et al. (2014) §2.1-§2.2
pp.21-30; Calamos (2003) §1 pp.3-12.

The conversion-feature-mechanics material develops the embedded
American-call structure: the rational-conversion threshold q · S > V,
the dilution mathematics that distinguishes a CB exercise from a vanilla
listed-call exercise, and the continuation-value early-exercise rule
that governs when a rational holder converts before maturity.
**Source:** Hull §10.11 pp.241-242; DeSpiegeleer et al. (2014) §2.3
pp.30-44.

The call-and-put-protection material catalogs the issuer-side hard and
soft call provisions, the holder-side put options, the parity-based
trigger mechanics that condition exercisability on stock-price history,
and the screw-clause forced-conversion mechanism that lets the issuer
collapse the embedded option by calling and forcing holders to elect
between conversion and redemption. **Source:** DeSpiegeleer et al. (2014)
§2.5 pp.50-65; Calamos (2003) §5 pp.95-130.

The mandatory-vs-optional-conversion material distinguishes
optional-conversion holder-owned American calls from mandatory PEPS/DECS
family contracts where option ownership flips to the issuer and the
maturity payoff turns concave within the price band [L, U] that defines
the variable conversion ratio. **Source:** DeSpiegeleer et al. (2014)
§4.1-§4.2 pp.110-130; Calamos (2003) §6 pp.180-220.

The mandatory-and-exotic-structures material extends the structural
taxonomy beyond PEPS/DECS to the ACES/ELKS variants, the
contingent-capital CoCo family with regulatory capital triggers, the
refix/reset features that periodically reprice the conversion strike,
and the cap-and-floor exotic decompositions that introduce additional
embedded option positions. **Source:** DeSpiegeleer et al. (2014)
§4.1-§4.6 pp.110-200; Zubulake §2-§3 pp.50-150.

The issuer-motives material develops the four canonical reasons firms
issue convertible debt: the coupon savings versus straight debt, the
delayed-equity issuance at a premium to spot, the Stein-style asymmetric-
information signaling for growth-issuer contexts, and the distressed-
funding access for issuers locked out of vanilla debt markets.
**Source:** Calamos (2003) §10 pp.220-245; DeSpiegeleer et al. (2014)
§2.1 pp.20-30.

The investor-clientele material segments the secondary-market holders
into arbitrage funds, dedicated CB long-only funds, real-money buy-and-
hold accounts, and retail investors; it then introduces the clientele-
flow imbalance term and the price elasticity that drives short-horizon
mispricings when one clientele unwinds. **Source:** Calamos (2003) §10
pp.220-245; Philips (1997) §2-§3 pp.50-130.

## Chapter 2 Overview

The Valuation-Models chapter develops the valuation lower bounds (the
parity equity-floor and the credit-risky bond floor), the conversion-
premium gap between the convertible's price and its higher lower bound,
the special-case bond-plus-call decomposition identity that closes-form
the European non-default case, and the three production pricing engines
that handle the general case — the credit-augmented binomial tree, the
PDE with three free boundaries, and the Longstaff-Schwartz Monte Carlo.

The parity-and-conversion-value material defines parity
P(t) = q · S(t) as the equity-side lower bound on the convertible's
value V(t), with ratio asymptotics in the deep-out-of-the-money,
at-the-money, and deep-in-the-money regimes; the parity floor is the
"if-converted-now" valuation that anchors the equity leg. **Source:**
DeSpiegeleer et al. (2014) §2.3 pp.32-50; Calamos (2003) §4 pp.40-65.

The bond-floor-investment-value material defines B(t) as the credit-
risky straight-bond present value — the discount-the-surviving-cash-
flows-plus-discount-the-recovery lower bound — and identifies the
double-signed gamma that emerges in stressed regimes when the
underlying stock drops and credit spreads widen together, eroding both
the equity floor and the bond floor at once. **Source:** DeSpiegeleer
et al. (2014) §2.4 pp.40-58; Lando (2004) §3 pp.60-90.

The conversion-premium material defines the gap V(t) − q · S(t) as the
embedded-call time value plus the bond-floor cushion, with regime-
asymptotic compression toward zero in the deep-equity limit (where the
bond floor is irrelevant) and toward the bond-floor-minus-parity
distance in the deep-bond limit (where the embedded call has minimal
intrinsic). **Source:** Calamos (2003) §4 pp.50-80; DeSpiegeleer et al.
(2014) §3.1 pp.55-65.

The payoff-decomposition-bond-plus-call material derives the special-
case identity V = B + q · c(S, K_c, σ, r, δ, τ) valid for European,
non-default, non-callable convertibles, and labels the four failure
modes that break it: American early exercise, credit risk, issuer call
provisions, and dividend-modified replication; the identity is
pedagogically central even when it does not literally hold.
**Source:** Hull §10.11 pp.241-242; Hull §27.4 pp.650-653.

The binomial-tree-valuation material extends a CRR tree with a default
branch and a recovery-payoff R · F node, performs backward induction
with the American-conversion / issuer-call / holder-put boundaries
layered into the continuation value, and resolves the
continuation-value-versus-exercise circularity that defeats naive
recursion. **Source:** Hull §27.4 pp.650-653; DeSpiegeleer et al. (2014)
§3.6 pp.95-110.

The PDE-and-free-boundary material derives the credit-augmented Black-
Scholes-Merton partial differential equation, identifies the three
free boundaries (the conversion boundary S*_conv(t), the issuer-call
boundary S*_call(t), the holder-put boundary S*_put(t)), and states
the smooth-pasting condition at the optimal conversion boundary that
closes the variational inequality. **Source:** DeSpiegeleer et al.
(2014) §3.6-§3.8 pp.95-145; Hull §27.4 pp.650-653.

The monte-carlo-pricing material develops the Longstaff-Schwartz
regression-on-paths algorithm that approximates the American-conversion
early-exercise decision via regression of continuation value on path
basis functions, the soft-call trailing-window handling that requires
path memory, and the default-event Bernoulli draw per path that
implements the reduced-form intensity. **Source:** Glasserman (2003)
§8 pp.300-450; DeSpiegeleer et al. (2014) §3.6 pp.95-145.

## Chapter 3 Overview

The Credit-Component chapter develops the credit machinery a
convertible inherits from being subordinated debt: the hazard-rate /
credit-spread translation that lets practitioners move between
intensity-model and yield-model inputs, the structural-versus-
reduced-form choice of default model, the practitioner credit-vs-equity
decomposition that quotes a CB's allocation between the two legs, and
the credit-side Greeks that drive P&L in stressed regimes.

The credit-spread-machinery material defines the risk-neutral hazard
rate h(t), develops the credit-triangle approximation s ≈ h · (1 − R)
that connects the credit spread to the hazard intensity, and
introduces the equity-coupled doubly-stochastic intensity used in
production CB pricers to capture the empirical co-movement of stock
drops and spread widening. **Source:** Lando (2004) §3-§5 pp.60-130;
DeSpiegeleer et al. (2014) §3.2-§3.4 pp.95-130.

The default-and-recovery material contrasts the structural Merton-
style models (default endogenous to a firm-value process) with the
reduced-form intensity models (default exogenous via a Poisson trigger),
catalogs the three recovery conventions — Recovery-of-Face-Value (RFV),
Recovery-of-Market-Value (RMV), Recovery-of-Treasury (RTV) — and notes
the practitioner senior-unsecured recovery convention near one third of
face value that anchors the bond-floor calculation when no name-specific
recovery quote exists. **Source:** Lando (2004) §6-§9 pp.100-200;
DeSpiegeleer et al. (2014) §3.3-§3.4 pp.95-130.

The credit-vs-equity-decomposition material introduces the practitioner-
quoted credit_pct and equity_pct ratios that allocate a CB's price
between the bond-floor leg and the embedded-call leg, and characterizes
the regime-asymptotic limits these ratios approach in deep-bond
(equity_pct → 0) and deep-equity (credit_pct → 0) regimes.
**Source:** Calamos (2003) §7 pp.130-170; DeSpiegeleer et al. (2014)
§3.2 pp.65-78.

The Greeks material (introduced here from the credit-side perspective)
defines the convertible-specific Δ, Γ, ν, ρ, Θ, ε, ψ sensitivities and
develops the double-signed gamma that appears in stressed-credit
regimes where equity and credit move together, producing a gamma that
flips sign at the credit-stress boundary and confounds vanilla-option
hedging intuition. **Source:** DeSpiegeleer et al. (2014) §2.3 pp.40-58;
Calamos (2003) §8 pp.250-300.

The bond-floor-investment-value material (revisited from the credit-
side perspective) develops how the credit-risky straight-bond floor
B(t) erodes in stressed regimes: as hazard intensity rises, the
discounted survival probability falls and the recovery-weighted
discount factor on the recovery payoff also moves, so the floor
co-moves with the spread; the double-signed gamma diagnosed under the
Greeks material is the empirical signature of this co-movement at the
bond-floor level. **Source:** DeSpiegeleer et al. (2014) §2.4 pp.40-58;
Lando (2004) §3 pp.60-90.

## Chapter 4 Overview

The Equity-Component chapter develops the equity-side machinery — the
option Greeks viewed from the convertible's perspective with vega and
theta dominant, the implied-volatility surface that prices the embedded
American call across the convertible's strike-and-maturity profile, and
the credit-vs-equity allocation viewed from the equity asymptote where
the bond-floor cushion becomes irrelevant.

The Greeks material (revisited from the equity-side perspective)
emphasizes vega and theta — the volatility-input sensitivity and the
time decay — which dominate convertible-arbitrage P&L in the
deep-equity regime where the bond-floor cushion is thin and the
embedded call's time value is the principal source of return.
**Source:** DeSpiegeleer et al. (2014) §2.3 pp.40-58; Calamos (2003) §8
pp.250-300.

The volatility-surface material develops the implied-vol surface
σ(K, T), the smile/skew/term-structure features that single-vol Black-
Scholes cannot reproduce, the practitioner choice of input vol for the
American embedded call (typically the at-the-money implied vol for the
convertible's maturity), and the smile-aware decomposition that
respects the convertible's strike-and-maturity profile rather than
collapsing to a single vol input. **Source:** Hull §20 pp.450-510;
DeSpiegeleer et al. (2014) §3.7-§3.9 pp.130-180.

The credit-vs-equity-decomposition material (revisited from the
equity-side perspective) tracks the equity_pct ratio's approach to
100% as parity diverges from the call strike, the regime where the
bond-floor cushion becomes negligible and the convertible behaves
asymptotically like a long-call-on-equity position. **Source:**
Calamos (2003) §7 pp.130-170; DeSpiegeleer et al. (2014) §3.2
pp.65-78.

## Chapter 5 Overview

The Arbitrage-Strategies chapter develops the convertible-arbitrage
playbook from its Thorp-Kassouf 1967 origins to the modern delta-
hedged structure: the long-CB plus short-Δ_S underlying-stock position,
the gamma-scalping P&L generated by rebalancing through realized vol,
the multi-leg P&L attribution across delta / gamma / vega / theta /
borrow legs, and the relative-value screens that rank candidate names
across an issuer universe for portfolio construction.

The arbitrage-strategy material develops the long-CB plus short-Δ_S
shares structure, the gamma-scalp P&L from rebalancing the equity hedge
through realized stock moves (which generates positive P&L from
realized volatility when long gamma), the vega and theta legs that
respond to implied-vol changes and time decay, and the borrow-cost
attribution that subtracts the equity-hedge financing from the gross
return. **Source:** Thorp+Kassouf (1967) §3-§5 pp.50-130; Calamos
(2003) §1 pp.3-30.

The relative-value-screens material catalogs the practitioner ranking
screens used to identify cheap convertibles across a peer universe —
the adjusted conversion premium, the credit/equity allocation ratio,
the implied-versus-realized vol gap, and the parity-spread — plus the
peer-group z-score normalization that drives the names-list output of
a daily screen. **Source:** Calamos (2003) §7-§11 pp.130-300;
DeSpiegeleer et al. (2014) §3.2-§3.4 pp.65-110.

The Greeks material (revisited from the arbitrage perspective) maps
each Greek directly to a P&L leg in the daily attribution: Δ to the
underlying-stock drift not captured by the hedge, Γ to the realized-
vol scalping P&L, ν to the implied-vol level changes, Θ to the time
decay of the embedded call, and ρ/ε/ψ to the rates / dividend /
borrow-cost sensitivities that close the attribution. **Source:**
DeSpiegeleer et al. (2014) §2.3 pp.40-58; Calamos (2003) §8 pp.250-300.

The cb-bond-floor-investment-value material is invoked from the
arbitrage perspective in the credit-stress-hedging context: when the
stock falls toward distressed regimes, the convertible's bond floor
`B(t)` dominates the value and the delta-hedge shrinks, leaving the
position exposed to credit-spread widening that erodes the floor
itself. The arbitrageur sizes single-name CDS or a short straight-bond
leg against this residual `B(t)` exposure, converting the long-CB plus
short-Δ_S structure into a credit-neutralized convertible-arbitrage
position. **Source:** DeSpiegeleer et al. (2014) §2 pp.40-58; Calamos
(2003) §2-§3 pp.30-50.

## Chapter 6 Overview

The Chinese-Market-Practice chapter develops the China-onshore
(可转债) convertible market's distinctive mechanics. Post-v13a
expansion: the 3 baseline cards (trading mechanics + strong-call
rules + downward conversion) are now joined by 10 v13a-authored
cards covering CSRC disclosure timing, SSE/SZSE exchange-rulebook
price-limit + suitability rules, exchange-rule-side trading and
settlement conventions, distressed-CB workout taxonomy, post-2014
default-cohort attribution, 不赎回承诺 no-call commitments,
强赎博弈 strong-call game theory, 下修 downward-reset signaling,
Zhang+Feng's T/T+1 conversion-arbitrage strategy regimes under
融资融券 short-borrow availability, and the HKEX offshore listing
regime (Ch.16 + Ch.28 convertible-securities chapters) contrasted
against the China-onshore CSRC/SSE/SZSE regime. Post-v18
SOTA-distillation extension: four further cards are added in
sections 6.10-6.13 covering the SZSE 2025 issuer-self-regulation
update (treasury-share admission + interest-payment pre-
announcement + §32 holder-side same-day fixed-sequence
application processing order `交易或者转让 → 回售 → 转股 →
转托管`, redemption NOT in sequence), the CSDC depository-side
operational layer (directional CB transfer + restricted/
unrestricted classification + CSDC operational implementation
of the SZSE §32 holder-application fixed-sequence for Shanghai
2023 + Shenzhen 2025), the demand-side asset-management
regulation + fund-suitability framework (PBOC 2018 资管新规
NAV-mandate creating the 固收+ incremental buyer + 中国银河证券
2025-10-29 fund-suitability re-rating moving CB-heavy bond funds
out of medium-low tier), and the pan-Asian equity-linked
comparative legal taxonomy (Clifford Chance Asia-Pacific Equity-
Linked Products 2e Feb 2025 covering Japan 新株予約権付社債
(会社法-named embedded-option CB; 分離型 detachable variant out
of scope) + HKEX Ch.28 + Singapore SGX-ST + China onshore as
the four-jurisdiction embedded-option comparative differentiated
by the China-specific 下修 + 强赎 features).

The china-trading-mechanics material describes the Shanghai and
Shenzhen onshore exchanges' face/lot trading conventions (one lot is
ten bonds quoted at face), T+0 settlement (intraday round-tripping is
permitted), the intraday-suspension price-limit rules that halt
trading on extreme moves, and the short-stock-borrow gating that
distinguishes the onshore venue from US-market arbitrage norms.
**Source:** 安道全 (2014) §1-§3 pp.20-100; Zubulake §3 pp.50-90.

The china-call-redemption-rules material details the China strong-call
(强赎) `15-of-30` parity-trigger rule that lets the issuer call when
the underlying trades above 130% of the conversion strike on 15 of any
30 consecutive trading days, the screw-clause forced-conversion
mechanism the call triggers, the call-date announcement window and
its market impact, and the post-trigger liquidity dynamics that
compress the bid-ask spread as conversion certainty rises.
**Source:** 安道全 (2014) §3-§5 pp.80-150; Calamos (2003) §5
pp.95-130.

The china-downward-conversion material describes the issuer-board
(下修) strike-lowering proposal mechanism, the two-thirds shareholder-
vote requirement that approves the new strike, the recent-price floor
that constrains how far the new strike can drop, and the dilution-
versus-cash tradeoff that drives the issuer's decision to propose
downward conversion (typically to prevent a holder-put exercise that
would force a large cash outflow). **Source:** 安道全 (2014) §5-§7
pp.100-200; Koziol (2004) §2-§3 pp.50-100.

The china-csrc-disclosure-timing material covers CSRC Disclosure
Standard No. 60 (《公开发行证券的公司信息披露内容与格式准则第60号》)
prospectus disclosure cadence, the disclosure-content standards for
CB clause adjustments (向下修正 / 强赎 / 回售), the shareholder
pledge disclosure requirement, and the regulatory-filing timing that
constrains issuer behavior across the CB lifecycle. **Source:** CSRC
Disclosure Standard No. 60 pp.2-7 + pp.9-10.

The china-exchange-price-limit-suitability-rules material covers
the SSE / SZSE exchange-rulebook layer that sits on top of generic
trading mechanics: intraday price-limit and temporary-suspension
triggers, the investor-suitability gate restricting CB trading to
qualified participants, the risk-disclosure prerequisite mandating
signed disclosure documents prior to first CB trade, and the
algorithmic-trading reporting requirement. **Source:** SSE compilation
§三 pp.450-498; SZSE rule (2022 final) pp.1-14.

The china-csdc-settlement-mechanics material covers the exchange-
rule-side trading and settlement conventions codified in the SSE /
SZSE rulebooks: full-price quotation, same-day round-trip trading
and transfer, public-CB multilateral net settlement, private-CB
transaction-by-transaction gross settlement, ex-interest treatment
on interest-payment days, and the three public-CB trading methods
(matching / negotiated / after-hours-fixed-price). **Source:** SZSE
rule (2022 final) §五-§十 + §三十九-§四十 pp.1-14.

The china-distressed-workouts material covers the post-2014 Chinese-
CB distressed-workout taxonomy: the 6-rung escalation chain
(条款博弈 → 提前赎回 → 引入战投 → 债务重组 → 破产清算 → 退市联动),
the relationship between case-specific workout paths and the broader
退市新规 regime, and the 2024-2025 default-cluster cohort analysis
that feeds the v13a default-cohort-attribution paired card.
**Source:** Lianhe Ratings (2025) pp.1-15; SPC (2020) pp.1-10.

The china-default-cohort-attribution material covers the 4-stage
life-cycle credit-risk taxonomy for the post-2014 Chinese-CB default
cohort: pre-issuance qualification + issuance + early-life monitoring
+ event-of-default; the named 2024-2025 events (搜特转债 / 鸿达转债 /
蓝盾转债 / 岭南转债 / 中装2) as the substantive public-default
window; and the 2027 maturity-cliff projection of the
early-2024 issuance vintage. **Source:** NAFMII Dajia AM (2024)
pp.1-9; Lianhe Ratings (2025) pp.1-15.

The china-no-call-commitments material covers the 不赎回承诺
mechanism: when the strong-call trigger (15-of-30 at 130%) arms,
the issuer's discretionary choice to publicly commit not to exercise
the call for a stated window (typically 3-6 months), the disclosure
mechanics for the commitment via SSE / SZSE channels, and the
credible-commitment rationale rooted in securities-disclosure-law
enforceability. **Source:** 安道全 (2023 3ed) §3 pp.41-45.

The china-strong-call-game-theory material covers the strategic
(强赎博弈) decision layer on top of the mechanical strong-call clause:
the issuer's 3-option choice (pull strong-call / post no-call
commitment / silent let-trigger-pass), the funding-need vs retained-
optionality vs signaling-cost decomposition, the empirical post-2018
57% no-call practitioner statistic, and the asymmetric-information
separating-equilibrium framework that distinguishes high-quality
issuers (post commitments) from cash-distressed issuers (call).
**Source:** 安道全 (2023 3ed) §1.10 pp.32-34; Koziol (2004) §1-§2
pp.20-50.

The china-downward-reset-signaling material covers the strategic /
signaling layer of the 下修 mechanism on top of the mechanical
strike-lowering clause: the issuer's optimization over the
dilution-PV vs coupon-savings-PV vs put-avoidance-PV tradeoff, the
holder's response and abstention-vote dynamics, the asymmetric-
information signaling channel, and the empirical pre-put-eligible-
date timing pattern. **Source:** 安道全 (2023 3ed) §3-§5 pp.25-83;
Koziol (2004) §3 pp.50-100.

The china-t-plus-zero-arbitrage material covers Zhang+Feng's
T/T+1 conversion-arbitrage strategy regimes for Chinese CBs:
Strategy A (可以卖空) buy CB at T-day close + same-day convert +
same-day 融券 short stock + T+1 repay with converted shares (locks
the stock sale price at T-day P_s; no overnight risk); Strategy B
(不可以卖空) buy CB if spread > λ threshold + same-day convert +
T+1 sell at open (no 融券 leg; T+1 overnight gap risk). The card
intentionally separates the international gamma-scalping framework
(DeSpiegeleer / Calamos) from Zhang+Feng's Chinese-onshore T/T+1
mechanic. **Source:** Zhang+Feng (2014) §三 pp.6-12.

The china-hkex-offshore-cb-comparison material covers the HKEX
Main Board Listing Rules convertible-securities chapters Ch.16
(Convertible Equity Securities) and Ch.28 (Convertible Debt
Securities): the Exchange-approval gate for all CB issues, the
underlying-shares-listed-or-recognised constraint, the alteration-of-
terms approval requirement, and the Ch.28-specific debt-vs-equity
conflict rule. Contrasted against the China-onshore CSRC/SSE/SZSE
regime. **Source:** HKEX Ch.28 §28.01-§28.06 pp.1-2; HKEX Ch.16
§16.01-§16.04 pp.1-1.

The cb-china-szse-2025-cb-self-regulation-update material covers
the SZSE 上市公司自律监管指引第15号 (2025 年修订) issuer- and
holder-side rules: treasury / repurchased shares newly admitted
as share-source for conversion (alongside new-issue), interest-
payment events requiring 3-5-trading-day pre-announcement, and
§32 holder-side same-day fixed-sequence application processing
order `交易或者转让` (trading/transfer) → `回售` (put-back) →
`转股` (conversion) → `转托管` (custody-transfer), with
redemption explicitly NOT in the sequence. The rule narrows
issuer-side discretion and disambiguates the holder-side
processing order relative to the still-controlling 2022 SZSE
trading rule. **Source:** SZSE Guideline 15 (2025) §1-§4 + §32
pp.1-12.

The cb-china-csdc-settlement-depth-2023-2025 material covers the
depository-side operational mechanics that sit below the SSE/SZSE
exchange-rule layer treated in cb-china-csdc-settlement-mechanics:
two depository-native mechanics — the directional CB transfer
(定向 CB) mechanic for non-exchange-matched position transfers,
and the restricted-vs-unrestricted CB share-nature classification
enforced at the CSDC level — plus the depository's operational
implementation of the SZSE Guideline 15 §32 holder-application
fixed-sequence processing order (`交易或者转让` → `回售` →
`转股` → `转托管`; redemption is NOT in the sequence and flows
through a separate issuer-account-to-holder-account channel).
The Shanghai 2023 settlement business guide and Shenzhen 2025
issuer business guide codify the two depository-native mechanics.
**Source:** CSDC Shanghai (2023) §1-§3 pp.1-30; CSDC Shenzhen
(2025-03) §1-§3 pp.1-30; SZSE Guideline 15 (2025) §32 pp.11-12.

The cb-china-asset-management-regulation-and-fund-suitability
material covers the demand-side investor pipeline: the 2018
PBOC 资管新规 (银发〔2018〕106号) NAV-based asset-management
framework that ended implicit-guarantee bank wealth-management
and created the 固收+ product class as the principal incremental
CB buyer, and the 中国银河证券 fund-suitability rating
(2025-10-29 版) that issued the first explicit allocator-side
reclassification of CB-heavy bond funds from medium-low to medium
risk tier. **Source:** PBOC 资管新规 (Dec 2018) §1-§3 pp.1-8;
中国银河证券 (2025-10-29) §1-§3 pp.1-17.

The cb-china-vs-asian-equity-linked-comparative material covers
cross-Asian equity-linked product taxonomy from the Clifford
Chance Guide to Equity-Linked Products in Asia Pacific 2e
(Feb 2025): Japanese 新株予約権付社債 (structurally an embedded-
option CB named per 会社法 Companies Act convention; the 分離型
detachable-warrant variant is a separate Japanese product line
out of scope for this comparison), HKEX Main Board Ch.28
convertible debt (embedded-option, governed by HKEX Listing
Rules), Singapore convertible securities (SGX-ST listed,
embedded-option), and China onshore CB (embedded-option with
mandatory 下修 reset + 强赎 trigger as China-specific features
that make the Chinese product the most issuer-friendly of the
four). **Source:** Clifford Chance APAC 2e (Feb 2025) §1-§4
pp.1-30.

## Chapter 7 Overview

The Chinese-CB Trading Strategy Playbook chapter develops the
strategist-side counterpart to the Chapter 6 mechanics layer: how
retail and prosumer Chinese-CB investors actually decide what to buy,
when to sell, and how to construct a diversified holding under the
post-2017 issuance regime. The six strategy cards in this chapter are
drawn from two Snowball-KOL-tradition source streams that the master
matrix admits as quotable primaries — 安道全's 三线—复式 framework
(2023 3ed, matrix row 210) and 饕饕海 + 优美 + 定风波's 攻守 retail
handbook (PDF edition, matrix row 211) — and they collectively cover
issuance-class framing (CB vs EB), buy-side / sell-side discipline at
the per-CB level (三线—复式 + 复式兌现), defensive screening across
the listed universe (双低), event-driven game-theoretic tactics around
下修 events (下修博弈), and portfolio-level diversification discipline
(摊大饼).

The china-cb-vs-eb-comparison material develops the
"牛市都一样，熊市大不同" framing that 攻守 uses to explain why CBs
and exchangeable-bonds (EBs) trade similarly in bull regimes but
diverge sharply in bear regimes. The driver is the shareholder-
incentive asymmetry on 下修 willingness: a CB issuer's controlling
shareholder benefits from a downward conversion because dilution
issues equity to the holder at a lower strike (avoiding put cash
outflow), whereas an EB's controlling shareholder is the holding
parent that pledged shares — they prefer NOT to convert because
conversion reduces their stake in the underlying operating subsidiary.
The card lays out the operational consequences (typical put-back
periods, vote thresholds, settlement conventions) and frames the
asymmetry as a structural input to expected-value comparison.
**Source:** 攻守 (2020) Ch.3 §10-§11 pp.58-62.

The china-three-line-duplex-strategy material covers 安道全's
signature framework: per-CB analysis produces three decreasing
buy-side **price** thresholds (建仓线 / 加仓线 / 重仓线) derived from
安全—弹性 (safety-elasticity) reading of the prospectus and credit
profile, plus one sell-side line at the strong-call trigger
(typically near 130 RMB). The decision space collapses to three
states (买买买 / 等等等 / 卖卖卖) per CB, with per-CB capital caps
split into thirds across the three buy-side lines. The 复式 (duplex)
overlay adds the sell-side line so that the framework operates
symmetrically on both ends. **Source:** 安道全 (2023 3ed) Ch.3
pp.97-149; Ch.5 §10 pp.200-213.

The china-forced-redemption-tactics-2020s material covers the
holder-side 复式兌现 playbook that operationalizes the three-line
framework's sell-side line. The discipline has three elements:
selling at the trigger price (typically near 130 RMB) to lock in the
strong-call exit; re-entering at lower cost on below-trigger dips if
the same CB retains structural appeal; and rebuilding the holding at
a higher unit cost if a more attractive candidate appears after
commitment. The card draws on the 2018-2022 周报撷英 retrospective
entries that 安道全 cites and contextualizes the discipline against
the post-2020 forced-redemption-wave empirical record.
**Source:** 安道全 (2023 3ed) Ch.5 §10 pp.171-298.

The china-double-low-strategy material develops 攻守's defensive
screen on (price ∩ premium) implemented via the 双低数值 composite
score `价格 + 溢价率 × 100` (and its adjustable form
`转债价格 × X + 100 × 转债溢价率 × Y` for personalized risk tilt).
The screen ranks all actively-trading Chinese CBs by composite score
and picks the smallest 5–20 names by 双低数值 as the basket. A
swap-discipline rule replaces a held name when a candidate's score
is at least 5 units lower, with the cited backtest window
2017-12-29 → 2020-03-06 reporting the 双低 前十指数 outperforming the
国证转债 and 沪深 300 indices over the same span. The card classifies
the strategy as a defensive 象限 3 (low-price ∩ low-premium)
screen distinct from cross-issuer relative-value arbitrage.
**Source:** 攻守 (2020) Ch.4 §7 pp.74-76.

The china-downward-revision-game-strategy material develops the
3-category 下修博弈 event-driven framework that complements the
mechanics layer (cb-china-downward-conversion) and the signaling-
game layer (cb-china-downward-reset-signaling). The taxonomy
distinguishes 被动下修 (put-back avoidance: issuers facing redemption
pressure on long-out-of-the-money CBs nearing put-eligibility),
主动下修 (push-to-conversion: typically banks with PB > 1 whose
controlling shareholder benefits from converting CB to equity at a
lower strike), and 特殊事件博弈 (special events: PRC Company Law
Article 177 capital-reduction events triggering put-back rights that
the issuer settles via 下修). Each category carries selection
criteria (years-since-listing thresholds, conversion-value bands,
holdings concentration). **Source:** 攻守 (2020) Ch.4 §6 pp.71-73.

The china-basket-diversification-strategy material covers 攻守's
摊大饼 ("spreading the pancake") multi-strategy composite that 攻守
labels the "三个尽可能" rule: max strategy types within one basket
(double-low + 下修博弈 + 强赎博弈 + others), max name count tied to
capital tier (10-20 / 30-50 / 60+ names at ~10万 / ~100万 / ~1000万
RMB capital), single-name weight cap (≤ 5%). The strategy operates
under four governing principles: 筛选分散 (screen-and-diversify),
不做预测 (no forecasting), 低频轮动 (low-frequency rotation),
小步调仓 (small-step rebalancing). The card explicitly frames
摊大饼 as a long-only retail basket discipline that does NOT
replicate Calamos-style cross-issuer desk-arbitrage (see boundary
in cb-relative-value-screens). **Source:** 攻守 (2020) Ch.4 §9
pp.83-86.

