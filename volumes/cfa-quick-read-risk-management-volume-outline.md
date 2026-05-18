# CFA Quick-Read — Risk Management Volume Outline

## About This Outline

This outline maps each chapter section in the risk-management volume to one or more authored cards under `.claude/knowledge/11_risk_management/`. Each leaf section either:

1. names ≥1 backing card by relative path, **or**
2. is explicitly marked `stub — needs card <name>` (the card needs to be authored before draft assembly), **or**
3. is explicitly marked `out-of-scope for this volume` (the topic is acknowledged but reserved for a different volume).

Every backing card in the map exists on disk (verified by `scripts/kb/lint_cards.py --check-deps` and `--check-outline`). The volume draft at `volumes/rm-volume-draft.md` inherits citations from these backing cards via the chapter-overview anchors at `.claude/knowledge/11_risk_management/_chapter_overviews.md`.

The four required chapters are topical (per plan AC-13): Foundations, Market Risk, Credit Risk, Operational Risk. They are listed below in the order they will appear in the assembled draft, matching the prerequisite topology in `.claude/knowledge/11_risk_management/_dependency_order.md` (verified by `--check-outline-topological`). The H3 subsection count totals 23 (6 + 11 + 3 + 3) to match the 23 authored 11 cards 1:1 per AC-13.

The volume preamble carries the per-11 symbolic-only discipline note: the volume anchors on McNeil-Frey-Embrechts QRM 2015 Revised + CFA L1 2022 Vol.6 + notes/CFA_note_2.ocr.pdf Ch.11; mathematical content is symbolic-only with no worked numerical examples and no concrete regulatory rule numerics (specific Basel III FRTB / IRB schedules belong to authorized regulatory text).

## Chapter 1 — Foundations: Coherent Risk Measures, VaR/ES, and Loss-Distribution Anatomy

This chapter establishes the axiomatic foundation of modern risk management (coherent and convex risk-measure axioms), the two canonical tail summaries (VaR and ES with the subadditivity coherence contrast), the sensitivity-vs-simulation dichotomy that frames all downstream estimation, the six-type risk taxonomy, the IPS risk-objective + risk-tolerance bridge from CFA L1, and the loss-distribution machinery that every downstream chapter consumes.

### 1.1 Risk-Measure Axioms (Coherence and Convexity)

- Backing: [`.claude/knowledge/11_risk_management/rm-risk-measure-axioms.md`](../.claude/knowledge/11_risk_management/rm-risk-measure-axioms.md)

### 1.2 VaR and Expected Shortfall — Side-by-Side Taxonomy

- Backing: [`.claude/knowledge/11_risk_management/rm-var-and-es-taxonomy.md`](../.claude/knowledge/11_risk_management/rm-var-and-es-taxonomy.md)

### 1.3 Sensitivity-Based vs Simulation-Based Risk Measurement

- Backing: [`.claude/knowledge/11_risk_management/rm-sensitivity-versus-simulation.md`](../.claude/knowledge/11_risk_management/rm-sensitivity-versus-simulation.md)

### 1.4 Risk-Type Taxonomy

- Backing: [`.claude/knowledge/11_risk_management/rm-risk-type-taxonomy.md`](../.claude/knowledge/11_risk_management/rm-risk-type-taxonomy.md)

### 1.5 Risk Objectives and Risk Tolerance (IPS Bridge)

- Backing: [`.claude/knowledge/11_risk_management/rm-risk-objectives-and-tolerance.md`](../.claude/knowledge/11_risk_management/rm-risk-objectives-and-tolerance.md)

### 1.6 Loss-Distribution Anatomy

- Backing: [`.claude/knowledge/11_risk_management/rm-loss-distribution-anatomy.md`](../.claude/knowledge/11_risk_management/rm-loss-distribution-anatomy.md)

## Chapter 2 — Market Risk: Notes-Anchored Mechanics + McNeil Estimator Depth

This chapter combines two perspectives on market risk. The first five sections develop the L1-notes-anchored risk-management mechanics from `notes/CFA_note_2.ocr.pdf` Ch.11 pp.81-88: VaR at L1-notes depth (three-estimator-route taxonomy), Greek-based P&L decomposition for risk-reporting, exceedance-counting backtesting framework, the Fisher real-rate / policy-rate decomposition as risk-management discount-rate inputs, and the active-return / tracking-error / information-ratio framing as risk-budget consumption. The remaining six sections develop the McNeil Ch.2 / Ch.8 / Ch.9 market-risk depth: parametric / historical-simulation / Monte Carlo VaR, ES mechanics, scenario analysis, and stress testing. Topological order across the chapter places notes-anchored mechanics first because the Batch 2 market-risk-depth cards depend on `rm-value-at-risk-notes` and `rm-var-and-es-taxonomy`.

### 2.1 Value-at-Risk — L1 Notes Definition and Estimation Framework

- Backing: [`.claude/knowledge/11_risk_management/rm-value-at-risk-notes.md`](../.claude/knowledge/11_risk_management/rm-value-at-risk-notes.md)

### 2.2 Delta-Gamma-Vega P&L Decomposition

- Backing: [`.claude/knowledge/11_risk_management/rm-delta-gamma-vega-pl-decomposition.md`](../.claude/knowledge/11_risk_management/rm-delta-gamma-vega-pl-decomposition.md)

### 2.3 Backtesting Investment Strategies

- Backing: [`.claude/knowledge/11_risk_management/rm-backtesting-investment-strategies.md`](../.claude/knowledge/11_risk_management/rm-backtesting-investment-strategies.md)

### 2.4 Real Rate vs Policy Rate as Risk Inputs

- Backing: [`.claude/knowledge/11_risk_management/rm-real-rate-policy-rate-notes.md`](../.claude/knowledge/11_risk_management/rm-real-rate-policy-rate-notes.md)

### 2.5 Value-Added and Active Return as Risk-Budget Consumption

- Backing: [`.claude/knowledge/11_risk_management/rm-value-added-active-return.md`](../.claude/knowledge/11_risk_management/rm-value-added-active-return.md)

### 2.6 Parametric (Variance-Covariance) VaR

- Backing: [`.claude/knowledge/11_risk_management/rm-parametric-var.md`](../.claude/knowledge/11_risk_management/rm-parametric-var.md)

### 2.7 Historical-Simulation VaR

- Backing: [`.claude/knowledge/11_risk_management/rm-historical-simulation-var.md`](../.claude/knowledge/11_risk_management/rm-historical-simulation-var.md)

### 2.8 Monte Carlo VaR

- Backing: [`.claude/knowledge/11_risk_management/rm-monte-carlo-var.md`](../.claude/knowledge/11_risk_management/rm-monte-carlo-var.md)

### 2.9 Expected Shortfall Mechanics

- Backing: [`.claude/knowledge/11_risk_management/rm-expected-shortfall-mechanics.md`](../.claude/knowledge/11_risk_management/rm-expected-shortfall-mechanics.md)

### 2.10 Scenario Analysis

- Backing: [`.claude/knowledge/11_risk_management/rm-scenario-analysis.md`](../.claude/knowledge/11_risk_management/rm-scenario-analysis.md)

### 2.11 Stress Testing

- Backing: [`.claude/knowledge/11_risk_management/rm-stress-testing.md`](../.claude/knowledge/11_risk_management/rm-stress-testing.md)

## Chapter 3 — Credit Risk: PD/LGD/EAD, Portfolio Credit-VaR, XVA

This chapter develops the McNeil Ch.10 / Ch.11 / Ch.12 / Ch.17 credit-risk surface at portfolio-aggregation depth. The three cards cover the PD/LGD/EAD restatement at portfolio-aggregation depth (boundary against 06 single-counterparty derivation), portfolio credit-VaR construction via threshold and mixture models including the Basel IRB asymptotic formula, and the portfolio-XVA aggregation framework (CVA/DVA/FVA/KVA over netting sets with the Euler-principle capital-allocation distributing portfolio-level XVA back to per-trade contributions; Crepey-Bielecki-Brigo as Supporting source for the joint funding-and-default framework).

### 3.1 Credit Risk Metrics Restatement (PD / LGD / EAD)

- Backing: [`.claude/knowledge/11_risk_management/rm-credit-risk-metrics-restatement.md`](../.claude/knowledge/11_risk_management/rm-credit-risk-metrics-restatement.md)

### 3.2 Portfolio Credit-VaR

- Backing: [`.claude/knowledge/11_risk_management/rm-credit-var-portfolio.md`](../.claude/knowledge/11_risk_management/rm-credit-var-portfolio.md)

### 3.3 Portfolio XVA Aggregation (CVA / DVA / FVA / KVA)

- Backing: [`.claude/knowledge/11_risk_management/rm-portfolio-xva-aggregation.md`](../.claude/knowledge/11_risk_management/rm-portfolio-xva-aggregation.md)

## Chapter 4 — Operational Risk: Basics, Quantification, and Firm-Wide Aggregation

This chapter develops the McNeil Ch.8 / Ch.13 operational-risk + firm-wide aggregation surface. The three cards cover the operational-risk basics (BIA/SA/AMA tier structure + Basel-II 7-event-type taxonomy), the integrated firm-wide aggregation across market / credit / operational silos (modular vs integrated trade-off via copula + Euler-principle capital allocation), and the operational-risk quantification depth (compound frequency × severity model + Panjer recursion + one-large-loss tail asymptotic).

### 4.1 Operational Risk Basics

- Backing: [`.claude/knowledge/11_risk_management/rm-operational-risk-basics.md`](../.claude/knowledge/11_risk_management/rm-operational-risk-basics.md)

### 4.2 Integrated Firm-Wide Risk Aggregation

- Backing: [`.claude/knowledge/11_risk_management/rm-integrated-firm-wide-risk-aggregation.md`](../.claude/knowledge/11_risk_management/rm-integrated-firm-wide-risk-aggregation.md)

### 4.3 Operational Risk Quantification

- Backing: [`.claude/knowledge/11_risk_management/rm-operational-risk-quantification.md`](../.claude/knowledge/11_risk_management/rm-operational-risk-quantification.md)
