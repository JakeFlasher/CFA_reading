<!-- CHAPTER_OVERVIEW_MAP_V1
{
  "schema_version": 1,
  "subcorpus": "11_risk_management",
  "chapters": [
    {"n": 1, "title": "Foundations: Coherent Risk Measures, VaR/ES, and Loss-Distribution Anatomy", "cards": [
      "rm-risk-measure-axioms",
      "rm-var-and-es-taxonomy",
      "rm-sensitivity-versus-simulation",
      "rm-risk-type-taxonomy",
      "rm-risk-objectives-and-tolerance",
      "rm-loss-distribution-anatomy"
    ]},
    {"n": 2, "title": "Market Risk: Notes-Anchored Mechanics + McNeil Estimator Depth", "cards": [
      "rm-value-at-risk-notes",
      "rm-delta-gamma-vega-pl-decomposition",
      "rm-backtesting-investment-strategies",
      "rm-real-rate-policy-rate-notes",
      "rm-value-added-active-return",
      "rm-parametric-var",
      "rm-historical-simulation-var",
      "rm-monte-carlo-var",
      "rm-expected-shortfall-mechanics",
      "rm-scenario-analysis",
      "rm-stress-testing"
    ]},
    {"n": 3, "title": "Credit Risk: PD/LGD/EAD, Portfolio Credit-VaR, XVA", "cards": [
      "rm-credit-risk-metrics-restatement",
      "rm-credit-var-portfolio",
      "rm-portfolio-xva-aggregation",
      "rm-chinese-cb-default-cohort-attribution"
    ]},
    {"n": 4, "title": "Operational Risk: Basics, Quantification, and Firm-Wide Aggregation", "cards": [
      "rm-operational-risk-basics",
      "rm-integrated-firm-wide-risk-aggregation",
      "rm-operational-risk-quantification"
    ]}
  ],
  "preface_cards": ["rm-risk-measure-axioms"],
  "closing_cards": ["rm-operational-risk-quantification"],
  "out_of_scope": [],
  "allow_duplicate_card_coverage": false
}
-->

# Subcorpus 11 — Chapter Overviews (Volume Backing Index)

This auxiliary file provides chapter-level backing-index entries for the risk-management volume draft at `volumes/rm-volume-draft.md`. Each chapter overview enumerates the chapter's cards with their primary anchor sources, so a chapter-lead paragraph in the volume that previews multiple cards can cite this file via `[Backing card](_chapter_overviews.md#chapter-N-overview)` and transitively inherit the per-card source markers below.

The file is auxiliary (filename starts with `_`) and is not a deliverable card; the card linter skips it. The volume citation checker accepts anchored backing-card links to it because each chapter section below contains `**Source:**` markers on every per-card paragraph; the TRANS-001 backing-card-link transitivity check enforces one paragraph per declared card so the chapter lead inherits the per-card sourced evidence.

The machine-readable explicit chapter→card mapping at the top of this file (the `CHAPTER_OVERVIEW_MAP_V1` HTML comment block) is the canonical source of truth for which cards belong to which chapter — consumed by the volume-rendering pipeline and the TRANS-002 chapter-count check. The 11 volume's chapters are topical (per plan AC-13: Foundations / Market Risk / Credit Risk / Operational Risk), dependency-ordered with no card duplication across chapters, so `allow_duplicate_card_coverage: false`.

## Chapter 1 Overview

The Foundations chapter develops six risk-management primitives that the rest of the volume invokes.

The `rm-risk-measure-axioms` material introduces the four coherence axioms (monotonicity, translation-invariance, positive-homogeneity, subadditivity) plus the convex / law-invariant extensions, with the Artzner-Delbaen-Eber-Heath dual-representation sketch. A measure satisfying all four axioms is **coherent**; subadditivity is the diversification axiom that VaR famously lacks and ES inherits under mild regularity. **Source:** McNeil et al. (2015) Ch.2 pp.72-78 + Ch.8 pp.275-285.

The `rm-var-and-es-taxonomy` material develops Value-at-Risk and Expected Shortfall side-by-side. VaR is the α-quantile of the loss distribution (frequency statement); ES is the tail-conditional expectation (severity statement). ES is coherent under continuity; VaR fails subadditivity in general. The Gaussian closed forms `VaR_α = μ_L + σ_L · Φ^{-1}(α)` and `ES_α = μ_L + σ_L · φ(Φ^{-1}(α)) / (1 − α)` provide tractable baselines. **Source:** McNeil et al. (2015) Ch.2 pp.64-72 + Ch.8 pp.286-292.

The `rm-sensitivity-versus-simulation` material frames the dichotomy between sensitivity-based methods (delta-gamma-vega Taylor expansion) and simulation-based methods (historical-simulation, Monte Carlo with full revaluation). Sensitivities are cheap but local; simulation is expensive but global. The hybrid delta-gamma-Monte-Carlo bridges the gap for non-linear payoffs. **Source:** McNeil et al. (2015) Ch.2 pp.61-64 + Ch.9 pp.327-329.

The `rm-risk-type-taxonomy` material partitions financial risk into six principal types (market / credit / liquidity / operational / business / regulatory) per McNeil's framing. Each quantifiable type feeds the loss-distribution machinery with a different factor-mapping; business and regulatory types are judgmental and feed scenario / stress tests instead. **Source:** McNeil et al. (2015) Ch.1 pp.5-7 + Ch.2 pp.44-46.

The `rm-risk-objectives-and-tolerance` material frames the CFA L1 IPS risk-objective + risk-tolerance + ability-vs-willingness structure as a risk-management input (not a portfolio-construction input). Ability is measurable (horizon, liquidity, regulatory capital); willingness is behavioural (stated preference, loss aversion); the lower of the two binds. The IPS tolerance calibrates `α`, the risk budget `B`, and per-desk limits. **Source:** CFA L1 2022 Vol.6 pp.5-25 + McNeil et al. (2015) Ch.2 pp.30-34.

The `rm-loss-distribution-anatomy` material defines the loss convention `L = −ΔV`, the factor-mapping `V = V(X)`, and the acceptance-set framing `A_ρ = {L : ρ(L) ≤ 0}`. Three structural decisions shape every loss distribution — horizon, factor mapping, and conditioning — and the acceptance-set framing provides the formal bridge between the loss distribution and the capital decision (`C ≥ ρ(L)` under translation invariance). **Source:** McNeil et al. (2015) Ch.2 pp.58-61 + Ch.8 pp.275-280.

## Chapter 2 Overview

The Market Risk chapter develops the L1-notes mechanics surface plus the McNeil Ch.2 / Ch.8 / Ch.9 estimator + scenario / stress-testing depth.

The `rm-value-at-risk-notes` material covers the VaR definition and 3-route estimator taxonomy at L1-notes depth: parametric (assume a distribution, read the closed-form quantile), historical-simulation (empirical quantile from past losses), Monte Carlo (simulate scenarios from a calibrated joint factor model). The notes flag the subadditivity caveat and forward-link to ES and the coherence apparatus for the formal treatment. **Source:** notes/CFA_note_2.ocr.pdf pp.81-83 + McNeil et al. (2015) Ch.2 pp.64-67.

The `rm-delta-gamma-vega-pl-decomposition` material develops the Greek-based P&L decomposition for risk reporting: split realised one-period P&L `ΔV` into delta + gamma + vega + residual contributions. The decomposition supports daily P&L attribution, risk-limit consumption, and hedge-effectiveness check. The boundary against 07 is sharp: 07 owns instrument-level Greek derivations; 11 owns portfolio-aggregation framing. **Source:** notes/CFA_note_2.ocr.pdf pp.83-85 + McNeil et al. (2015) Ch.9 pp.327-329.

The `rm-backtesting-investment-strategies` material frames the unconditional exceedance-counting backtest framework: over `T` periods, count exceedances `N`; under the i.i.d. Bernoulli null, `N ~ Binomial(T, 1−α)` with `E[N] = (1−α)·T`. Cluster and drift are the two named failure modes; the ES-elicitability gap defers to future-01. **Source:** notes/CFA_note_2.ocr.pdf pp.85-86 + McNeil et al. (2015) Ch.9 pp.351-365.

The `rm-real-rate-policy-rate-notes` material decomposes nominal yield into real-rate and inflation-expectation components via the Fisher identity; the policy rate flows through the term-structure. The 11 framing treats rates as discount-rate risk inputs only; the boundary against 02 is firm — 02 owns the macroeconomic derivation (Taylor rule, Mundell-Fleming), 11 owns the loss-distribution channel. **Source:** notes/CFA_note_2.ocr.pdf pp.86-87 + CFA L1 2022 Vol.6 pp.442-475.

The `rm-value-added-active-return` material frames active return / tracking error / information ratio as risk-budget consumption. Active return `R_active = R_p − R_B`; active risk `TE = σ(R_active)`; `IR = E[R_active] / σ(R_active)`. The IPS tracking-error bound `s` constrains the active-management problem; the boundary against 09 is firm — 09 owns manager-skill / capacity / alpha-decay framing under Pedersen, 11 owns risk-budget consumption framing. **Source:** notes/CFA_note_2.ocr.pdf pp.87-88 + CFA L1 2022 Vol.6 pp.555-572.

The `rm-parametric-var` material develops variance-covariance VaR under the elliptical (Gaussian / Student-t) factor assumption, using the closure-under-linear-combinations property: if `ΔX ~ N_d(μ, Σ)` and `L = −a^T ΔX`, then `L ~ N(μ_L, σ_L²)` with `μ_L = −a^T μ`, `σ_L² = a^T Σ a`, and `VaR_α = μ_L + σ_L · Φ^{-1}(α)`. The delta-only linearisation breaks under option non-linearity; Cornish-Fisher or delta-gamma-MC restore. **Source:** McNeil et al. (2015) Ch.9 pp.340-342 + Ch.2 pp.64-67.

The `rm-historical-simulation-var` material develops the empirical-quantile VaR estimator from a sorted historical loss sample, plus the dynamic-historical-simulation (DHS) volatility-rescaling extension. Glivenko-Cantelli gives consistency; the Bahadur-Kiefer representation gives `O(1/√T)` convergence with variance inflated when the loss density at the quantile is small. Window-edge and stationarity caveats apply. **Source:** McNeil et al. (2015) Ch.9 pp.342-345.

The `rm-monte-carlo-var` material develops simulation-based VaR via a joint factor model, with the delta-gamma Monte Carlo hybrid for non-linear-payoff books. Convergence is `O(1/√N)` by Bahadur-Kiefer; variance-reduction techniques (importance sampling, control variates, stratified sampling) accelerate deep-tail quantile estimation. The boundary against 07 is firm: 07 owns instrument-pricing MC; 11 owns portfolio-risk MC. **Source:** McNeil et al. (2015) Ch.9 pp.346-349.

The `rm-expected-shortfall-mechanics` material derives ES via the two equivalent forms (tail-CTE form `E[L | L ≥ q_α]` and quantile-average form `(1/(1−α)) · ∫_α^1 VaR_u du`), with the Jensen-type subadditivity argument and the dual representation as supremum-of-expected-losses over a scenario set with bounded Radon-Nikodym derivative. The Gaussian closed form `ES_α = μ_L + σ_L · φ(Φ^{-1}(α)) / (1 − α)` provides the tractable baseline. **Source:** McNeil et al. (2015) Ch.2 pp.69-72 + Ch.8 pp.286-292.

The `rm-scenario-analysis` material develops the designed-scenario framework that complements law-determined VaR / ES summaries. Scenarios are conditioned factor moves (historical replay, hypothetical construction, reverse stress) producing per-scenario losses `L_s` rather than a quantile. The scenario-pyramid primitive visualises the severity-vs-frequency spectrum from central case to reverse stress. **Source:** McNeil et al. (2015) Ch.2 pp.61-64 + Ch.8 pp.302-305.

The `rm-stress-testing` material formalises stress testing as the dual of a coherent risk measure: `ρ(L) = sup_Q E_Q[L]` over a scenario set `Q`. Reverse stress inverts the design (fix target loss, find most-plausible scenario producing it). EVT-tail intuition supports stress-loss consistency checks against generalised Pareto tail estimators; full EVT depth defers to future-01. **Source:** McNeil et al. (2015) Ch.8 pp.293-298 + Ch.5 pp.135-172.

## Chapter 3 Overview

The Credit Risk chapter develops the McNeil Ch.10 / Ch.11 / Ch.12 / Ch.17 portfolio-aggregation credit surface.

The `rm-credit-risk-metrics-restatement` material restates PD / LGD / EAD at portfolio-aggregation depth, with `L_i = EAD_i · LGD_i · 1_{default_i}` and `L_portfolio = Σ_i L_i`. The boundary against 06 is firm: 06 owns single-counterparty derivation (Merton-Lando, hazard-rate); 11 owns the cross-obligor aggregation pipeline including default correlation modelling and concentration adjustment. **Source:** McNeil et al. (2015) Ch.10 pp.372-374 + Ch.10 pp.367-372.

The `rm-credit-var-portfolio` material develops portfolio credit-VaR via the threshold-model decomposition `X_i = √ρ · Z + √(1−ρ) · ε_i` (one-factor Gaussian) and the Bernoulli mixture alternative. The Basel IRB asymptotic formula gives the closed-form conditional default probability `p_i(z) = Φ((Φ^{-1}(PD_i) − √ρ · z) / √(1−ρ))`; finite-portfolio corrections (granularity adjustment) restore concentration risk. **Source:** McNeil et al. (2015) Ch.11 pp.425-475.

The `rm-portfolio-xva-aggregation` material develops portfolio XVA aggregation across netting sets: CVA (counterparty default on positive exposure), DVA (own default on negative exposure), FVA (funding cost), KVA (capital cost). The Euler-principle allocation distributes portfolio-level XVA back to per-trade contributions: `allocation_k = (∂XVA_portfolio / ∂q_k) · q_k`. Crepey-Bielecki-Brigo provides the joint funding-and-default modelling framework as Supporting source (matrix `Crepey: 06, 11`). **Source:** McNeil et al. (2015) Ch.17 pp.603-624 + Crepey-Bielecki-Brigo (2014) Ch.1-2 pp.1-50.

The `rm-chinese-cb-default-cohort-attribution` material applies the McNeil portfolio-threshold + mixture-model framework to the post-2014 Chinese convertible-bond default cohort, treating per-issuer default indicators `1_{default_i} = 1{X_i ≤ d_i}` with latent ability-to-pay variables `(X_1, ..., X_N)` driven by Gaussian / t-copula dependence calibrated to sector and macro factors. Chinese-CB practitioner sources (Lianhe 2025, NAFMII Dajia 2024, SPC 2020) appear as Supporting only per the Crepey precedent that decouples cross-vertical citation from per-subcorpus stance churn; back-links to `[[cb-china-default-cohort-attribution]]` per AC-9 cross-vertical co-authoring. **Source:** McNeil et al. (2015) Ch.10 pp.425-470.

## Chapter 4 Overview

The Operational Risk chapter develops the McNeil Ch.8 / Ch.13 operational-risk + firm-wide aggregation surface.

The `rm-operational-risk-basics` material develops the BIA / SA / AMA tier structure and the Basel-II 7-event-type taxonomy (internal fraud, external fraud, employment practices, clients-products-business-practices, damage to physical assets, business disruption, execution-delivery-process management). AMA's frequency × severity decomposition feeds the compound-sum loss distribution that Panjer recursion evaluates. **Source:** McNeil et al. (2015) Ch.13 pp.503-509.

The `rm-integrated-firm-wide-risk-aggregation` material develops modular vs fully-integrated aggregation across market / credit / operational silos. Under subadditivity, `ρ(L_total) ≤ Σ ρ(L_silo)`; the inequality is strict whenever silo losses are not comonotone. The Euler-principle allocation distributes firm-wide capital back to silos by marginal contribution; copula choice (Gaussian vs Student-t vs Archimedean) determines tail-dependence assumptions. **Source:** McNeil et al. (2015) Ch.8 pp.299-322 + Ch.13 pp.503-512.

The `rm-operational-risk-quantification` material develops the compound-sum aggregate loss `L_c = Σ_n X_{c,n}` per cell, with frequency `N_c` typically Poisson and severity `X_{c,n}` typically heavy-tailed. The Panjer recursion computes the compound distribution when `N_c` is in the (a,b)-class (Poisson, binomial, negative binomial). The one-large-loss tail asymptotic `P(L_c > l) ~ E[N_c] · P(X_c > l)` shows that operational capital is dominated by rare large events, not by accumulation of small events. **Source:** McNeil et al. (2015) Ch.13 pp.512-525.
