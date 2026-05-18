# Risk Management Card Style Guide

Extends: ../_style_guide_common.md

This guide is the per-topic authoring standard for `.claude/knowledge/11_risk_management/*.md`. Cross-cutting rules (rigor density, ASCII diagram complexity, citation density, prohibited patterns) live in the shared guide referenced above. This file carries 11-specific additions:

- the SYMBOLIC-FORMULAS-ONLY policy (algebra allowed; numerical evaluation forbidden) per Critical Rule 1 in `CLAUDE.md`;
- the PROHIBITED-PATTERNS list specific to risk management (VaR numerical evaluations, ES numerical evaluations, delta-gamma-vega numerical P&L traces, backtest numeric exceedance counts, credit-VaR portfolio numeric examples, CVA aggregation numeric examples, stress-test numeric loss scenarios);
- the SOURCE-ROLE-POLICY governing which 11 cards may use which primary anchor (per the FRA-mirror bi-anchor design with notes-bridge extension: `primary-cfa` for CFA L1 Vol.6 risk-relevant readings, `primary-mcneil` for McNeil-anchored depth, `primary-cfa-notes` for ledger-mapped notes Ch.11 cards; `primary-crepey` explicitly excluded);
- the BOUNDARY-DISCIPLINE specifying which content belongs in 11 vs adjacent existing-or-future subcorpora (existing-02 / existing-06 / existing-07 / existing-09 / existing-17 / future-01 / future-15);
- the DIAGRAM-INTERPRETATION rules (VaR-tail-and-es shows structural distribution shape not specific VaR/ES values; risk-aggregation-tree shows aggregation topology not specific correlation values; scenario-pyramid shows severity layering not specific scenario probabilities);
- positive / negative exemplars (populated as cards land and per-batch Codex calibration completes).

## Topic-specific additions

### SYMBOLIC-FORMULAS-ONLY policy

Symbolic algebra is allowed and encouraged. The VaR quantile definition `VaR_α(L) = q_α(L) = inf{l : F_L(l) ≥ α}` may appear in any card. The expected-shortfall identity `ES_α(L) = E[L | L ≥ q_α(L)]` may appear, including the dual representation `ES_α(L) = (1/(1−α)) · ∫_α^1 VaR_u(L) du`. The coherent-risk-measure axioms (monotonicity `L_1 ≤ L_2 ⇒ ρ(L_1) ≤ ρ(L_2)`, translation-invariance `ρ(L + c) = ρ(L) + c`, positive-homogeneity `ρ(λL) = λρ(L)` for `λ ≥ 0`, subadditivity `ρ(L_1 + L_2) ≤ ρ(L_1) + ρ(L_2)`) may appear. The delta-gamma-vega P&L decomposition `ΔV ≈ Δ · ΔS + ½ · Γ · (ΔS)² + ν · Δσ + ε` may appear symbolically. The expected-exceedance count for backtesting `E[N] = (1 − α) · T` over `T` periods may appear. The CVA portfolio aggregation `CVA = Σ_c E[EE_c(t) · LGD_c · dPD_c(t)]` may appear symbolically. The Euler-principle capital allocation `ρ(L) = Σ_i ∂ρ(L)/∂λ_i · λ_i` at `λ = 1` may appear.

Plug-and-chug arithmetic is forbidden per the shared guide's PROHIBITED-PATTERNS section and Critical Rule 1 in `CLAUDE.md`. The 11 style guide specifies the prohibited patterns concretely below.

Rule ID: RULE-11-SYMBOLIC-FORMULAS

### PROHIBITED-PATTERNS list

11 cards MUST NOT contain any of the following patterns. Each pattern is rejected by NUM-001 / NUM-002 (when arithmetic is detected) or by manual Codex review at per-batch calibration / final cross-vertical review.

- **VaR numerical evaluations.** "Portfolio loss L is normal with `μ = 0`, `σ = 100`; one-day 99% VaR = `μ + σ · z_0.99` = `0 + 100 · 2.326` = `233`." Symbolic VaR-quantile identity yes; numeric VaR magnitudes no.
- **ES numerical evaluations.** "Same portfolio; 99% ES = `μ + σ · φ(z_0.99) / (1 − 0.99)` = `0 + 100 · 0.0267 / 0.01` = `267`." Symbolic ES identity yes; numeric ES magnitudes no.
- **Delta-gamma-vega numerical P&L traces.** "Long 100 calls, `Δ = 0.6`, `Γ = 0.02`, `ν = 0.15`; `ΔS = -5`, `Δσ = +0.02`; P&L = `100 · (0.6 · (−5) + ½ · 0.02 · 25 + 0.15 · 0.02)` = `100 · (-3 + 0.25 + 0.003)` = `-274.7`." Symbolic decomposition yes; numeric P&L computation no.
- **Backtest numeric exceedance counts.** "1000-day backtest at 99% VaR; expected exceedances = `1000 · 0.01` = `10`; observed = `15`; reject conservative model." Symbolic exceedance-count identity yes; numeric exceedance / chi-square test values no.
- **Credit-VaR portfolio numeric examples.** "100-name homogeneous portfolio; `PD = 0.02`, `LGD = 0.4`, `EAD = 1M each`; one-factor `ρ = 0.2`; 99.9% portfolio credit-VaR ≈ `100 · 1M · 0.4 · 0.04` = `1.6M`." Symbolic Bernoulli-mixture / Basel-IRB identity yes; numeric portfolio credit-VaR no.
- **CVA aggregation numeric examples.** "Counterparty `c`; `EE = 500K`, `LGD = 0.6`, `PD_y = 0.03`, 5-year discount = `0.86`; CVA = `500K · 0.6 · 0.03 · 0.86 · 5` = `38.7K`." Symbolic CVA identity yes; numeric CVA values no.
- **Stress-test numeric loss scenarios.** "2008-replica stress: equity `-40%`, credit-spread `+200bp`, rate `−150bp`; portfolio loss = `equity_exposure · -40% + credit_DV01 · 200 + rate_DV01 · -150` = `-$50M`." Symbolic stress-scenario framing yes; numeric loss attributions no.
- **Coherent-aggregation numeric examples.** "Market VaR = `$10M`, credit VaR = `$15M`, op VaR = `$5M`; modular sum = `$30M`; copula-aggregated firm-wide VaR = `$22M` (diversification benefit `$8M`)." Symbolic aggregation framing yes; numeric VaR / diversification values no.

Rule ID: RULE-11-PROHIBITED-PATTERNS

### SOURCE-ROLE-POLICY

Per the FRA-mirror bi-anchor design (extended with notes-bridge for ledger-mapped Batch 1 cards), 11 cards admit exactly the per-11 FM006 vocabulary `{primary-cfa, primary-mcneil, primary-cfa-notes}` declared in `_source_role_map.md`. `supporting-only` is NOT admitted (FRA-pattern parity matching the v5 per-03 vocabulary exclusion).

Per-card stance assignment is binding: a card declaring `Source Stance: primary-mcneil` MUST cite `11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf` in `Primary raw source:`; a card declaring `Source Stance: primary-cfa` MUST cite `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` with a `Vol.<N>/pp.<P-Q>` qualifier; a card declaring `Source Stance: primary-cfa-notes` MUST cite `notes/CFA_note_2.ocr.pdf`. The per-11 FM006 branch in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` enforces both the vocabulary admission and the per-stance PDF coupling.

Crepey-Bielecki-Brigo `Counterparty Risk and Funding` is matrix-authorized for `06, 11`, but `primary-crepey` is explicitly EXCLUDED from the per-11 stance vocabulary. Crepey may appear ONLY in `Supporting sources:` of 11 cards (specifically for portfolio-XVA / CVA / FVA / DVA aggregation cards such as `rm-portfolio-xva-aggregation.md`); declaring `Source Stance: primary-crepey` on an 11 card fails the per-11 FM006 check. The rationale: McNeil Ch.17 (Dynamic Portfolio Credit Risk Models and Counterparty Risk) covers integrated firm-wide CVA aggregation natively, so portfolio-XVA cards anchor on McNeil with Crepey as supporting depth for XVA-specific page-span citations.

Per-card stance assignment is documented in `_source_role_map.md`'s per-card row table. Cards MUST match the role-map row's declared stance; deviations are caught by SCOPE-001/002/003 symmetry and manual review at per-batch calibration.

Rule ID: RULE-11-SOURCE-ROLE-POLICY

### BOUNDARY-DISCIPLINE

11 cards live in risk-measurement + risk-aggregation + risk-management at the portfolio / firm-wide / regulatory-capital layer. The following content belongs in adjacent subcorpora, NOT in 11:

- **02 Economics**: Macroeconomic monetary-policy derivation (Taylor rule, Mundell-Fleming, real-rate vs policy-rate equation derivation). 11 frames real-rate and policy-rate variables as risk-management DISCOUNT-RATE inputs only — see `rm-real-rate-policy-rate-notes.md` (which describes rate-sensitivity in the loss-distribution mapping without re-deriving monetary-policy mechanics). 02 cards (`ec-monetary-policy-and-inflation.md`, `ec-monetary-fiscal-policy-mechanics-l1.md`, `ec-currency-exchange-rates-and-parity.md`) own the macroeconomic derivation.
- **06 FI**: Single-counterparty CVA / DVA / XVA derivation (`fi-counterparty-risk-cva.md`, `fi-collateralization-and-csa.md`); single-counterparty Merton-Lando default-model derivation (`fi-default-models-and-recovery.md`); CDS basics (`fi-cds-basics.md`); credit-risk fundamentals at single-name depth (`fi-credit-risk-fundamentals.md`); yield-curve construction; duration / convexity; rate models (HJM / Brigo). 11 cards do NOT cover single-counterparty CVA mechanics, single-counterparty Merton default derivation, or term-structure modeling. 11 cards Repo-touchpoint 06 cards (specifically `fi-counterparty-risk-cva.md`, `fi-default-models-and-recovery.md`, `fi-cds-basics.md`, `fi-credit-risk-fundamentals.md`) for cross-reference; 11 owns the portfolio-aggregation layer added on top.
- **07 Derivatives**: Instrument-level Greeks derivation (`deriv-greeks-overview.md`, `deriv-delta-and-hedging.md`, `deriv-vega-and-theta.md`); instrument-pricing Monte Carlo (`deriv-monte-carlo-pricing.md`, `deriv-mc-greek-estimation.md`); option payoff anatomy; BSM derivation; binomial trees; risk-neutral measure. 11 cards do NOT derive Greeks at the instrument level or price derivatives; 11 uses Greeks as INPUTS to portfolio-risk-reporting decomposition (`rm-delta-gamma-vega-pl-decomposition.md`) and uses Monte Carlo as a SIMULATION TECHNIQUE for portfolio-level VaR (`rm-monte-carlo-var.md`). 11 cards Repo-touchpoint 07 cards but do not duplicate the derivation.
- **09 PM & Asset Pricing**: Portfolio-construction primary anchoring of CFA L1 Vol.6 R48-R51 (`pm-portfolio-perspective.md`, `pm-return-and-risk-fundamentals.md`, `pm-diversification-and-correlation.md`, `pm-efficient-frontier.md`, `pm-capital-market-line.md`, `pm-capm-and-sml.md`, `pm-beta-and-factor-exposure.md`, `pm-systematic-vs-idiosyncratic-risk.md`, `pm-tracking-error-and-active-risk.md`, `pm-investment-policy-statement.md`, `pm-risk-tolerance-and-objectives.md`, `pm-performance-ratios-definitions.md`); active-management manager-skill framing (`pm-active-management-and-alpha.md` under Pedersen-extension); efficient-markets / anomalies (`pm-efficient-markets-and-anomalies.md`, `pm-anomalies-and-cross-sectional-pricing.md`); multifactor asset pricing (`pm-multifactor-asset-pricing-intuition.md`, `pm-stochastic-discount-factor-intuition.md`). 11 cards do NOT cover portfolio-optimization mechanics, mean-variance frontier construction, beta-as-systematic-risk-price derivation, or manager-skill evaluation. 11 cards re-anchor the same CFA L1 Vol.6 readings under risk-management framing (`rm-risk-objectives-and-tolerance.md` uses R51 risk-objective + risk-tolerance sections; `rm-value-added-active-return.md` uses R50 active-management vocabulary as risk-budget consumption framing). The boundary against 09 is documented per-card in `_source_role_map.md` cross-vertical boundary notes.
- **17 Cross-cutting Ethics + Professional Standards**: Code of Ethics, Standards I-VII, GIPS performance attribution, market manipulation, fiduciary duty. 11 cards do NOT cover ethics doctrine or GIPS attribution. GIPS performance-attribution depth (composite construction, return-computation methodology, performance-presentation drill) is bounded in 17 to R59 claim-compliance basics and explicitly defers to future-15 per the v8 plan; 11 stays out of GIPS / attribution / composite-construction territory entirely.
- **future-01 Quantitative Methods**: Empirical-econometrics methods — GARCH parameter estimation (McNeil Ch.4), EVT depth (Ch.5, including GPD / GEV parameter estimation and peaks-over-threshold), copula full machinery (Ch.7), full Panjer recursion (Ch.13). 11 cards cite these chapters only as "extension intuition only" boundaries; full estimation machinery defers to future-01 quantitative econometrics.
- **future-15 Performance & Attribution**: GIPS attribution methodology, composite construction, return-computation worked drill, performance-presentation discipline. 11 cards stay at risk-measurement-only depth; attribution mechanics defer to future-15.

Specific duplication-prohibited zones (enforcement at final cross-vertical Codex review):

- 11 cards MUST NOT duplicate the 2 single-counterparty CVA cards in 06: `fi-counterparty-risk-cva.md`, `fi-collateralization-and-csa.md`. 11's `rm-portfolio-xva-aggregation.md` covers portfolio-level CVA / DVA / FVA / KVA aggregation only; single-counterparty CVA mechanics remain in 06.
- 11 cards MUST NOT duplicate the 4 instrument-Greeks cards in 07: `deriv-greeks-overview.md`, `deriv-delta-and-hedging.md`, `deriv-vega-and-theta.md`, `deriv-implied-volatility.md`. 11's `rm-delta-gamma-vega-pl-decomposition.md` covers portfolio-risk-reporting framing only; instrument-Greeks derivation remains in 07.
- 11 cards MUST NOT duplicate the 7 portfolio-construction cards in 09 anchored on Vol.6 R48-R51 (listed above). 11's `rm-risk-objectives-and-tolerance.md` re-anchors R51 risk-objective + risk-tolerance under risk-management framing; portfolio-construction mechanics remain in 09.

Rule ID: RULE-11-BOUNDARY-DISCIPLINE

### DIAGRAM-INTERPRETATION

Each of the 5 diagram primitives in `_diagram_primitives.md` carries an interpretation rule:

- **var-tail-and-es**: shows the QUALITATIVE shape of a loss-distribution density with the VaR quantile `q_α` separating the body from the tail and ES labeled as the conditional expectation over the tail region. Axes are labeled `L` (loss; horizontal) and `f_L(l)` (density; vertical) symbolically. The `α` probability mass below `q_α` and the `1 − α` tail mass above `q_α` are shown as structural regions, not as numerical probabilities. Cards using this primitive MUST NOT annotate specific VaR or ES magnitudes.
- **pl-distribution-decomposition**: shows the QUALITATIVE additive decomposition of a portfolio's P&L distribution into delta + gamma + vega + residual contributions. Axes are labeled `ΔV` (P&L change; horizontal) and `f_ΔV(v)` (density; vertical) symbolically. The decomposition formula `ΔV ≈ Δ·ΔS + ½·Γ·(ΔS)² + ν·Δσ + ε` is shown as a symbolic identity; specific delta / gamma / vega values are forbidden.
- **scenario-pyramid**: shows the QUALITATIVE severity-vs-frequency layering of risk scenarios from base case (apex, high frequency / low severity) down through deterministic stress scenarios to reverse stress (base, low frequency / high severity). Layers are labeled qualitatively (central case / moderate stress / historical extreme / hypothetical extreme / reverse stress), not by concrete probabilities. Cards using this primitive MUST NOT annotate specific loss magnitudes per scenario layer or concrete probability bands.
- **risk-aggregation-tree**: shows the QUALITATIVE topology of firm-wide risk aggregation across market / credit / operational silos, with the modular-vs-fully-integrated trade-off implicit in the branching structure. Silo nodes are labeled `ρ(L_market)`, `ρ(L_credit)`, `ρ(L_op)` symbolically; the firm-wide aggregation is `ρ(L_total)` symbolic. The modular vs integrated relationships are shown as inequalities (super-additivity vs sub-additivity bounds), not as numerical aggregation results. Cards using this primitive MUST NOT annotate specific correlation matrices or specific aggregated VaR / capital values.
- **backtest-failure-cones**: shows the QUALITATIVE shape of expected-exceedance confidence bands around the observed cumulative exceedance count over `T` backtest periods. The horizontal axis is `period t (1..T)` symbolic; the vertical axis is `cumulative exceedances` symbolic. Upper / lower bands are Bernoulli `(1 − α)` confidence intervals shown as widening cones; the pass corridor is the region between them. Cards using this primitive MUST NOT annotate specific exceedance counts, specific `α` levels (e.g., 0.95 or 0.99 numeric labels), or specific `T` window sizes.

Rule ID: RULE-11-DIAGRAM-INTERPRETATION
