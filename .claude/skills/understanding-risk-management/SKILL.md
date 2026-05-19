---
name: understanding-risk-management
description: Routes risk-management questions to the distilled cards under .claude/knowledge/11_risk_management/. Use when tasks mention VaR, Value-at-Risk, ES, expected shortfall, coherent risk measures, subadditivity, monotonicity, translation invariance, positive homogeneity, convexity axioms, dual representation, law invariance, risk-measure axioms, sensitivity-based vs simulation-based risk, delta-gamma-vega P&L decomposition, parametric VaR, variance-covariance method, historical-simulation VaR, dynamic historical simulation, Monte Carlo VaR, delta-gamma Monte Carlo, expected shortfall mechanics, scenario analysis, stress testing, reverse stress, EVT extension intuition, loss distribution, P&L convention, factor mapping, acceptance set, risk-type taxonomy, market vs credit vs operational risk, risk objectives, risk tolerance, ability vs willingness, IPS risk-tolerance bridge, backtesting investment strategies, exceedance counting, value-added active return, tracking error, information ratio, real-rate vs policy-rate as risk inputs, credit-VaR portfolio, threshold model, Bernoulli mixture model, Basel IRB asymptotic formula, PD LGD EAD restatement, portfolio XVA, CVA DVA FVA KVA, Euler-principle capital allocation, operational risk basics, BIA SA AMA approach, frequency-severity model, Panjer recursion, one-large-loss principle, integrated firm-wide risk aggregation, modular vs integrated, or anything under .claude/knowledge/11_risk_management/. Forbids EPUB citations (DEC-2 EPUB-blacklist), worked numerical examples (Critical Rule 1), and concrete confidence-level / horizon / regulatory-specific numerics in card bodies (per-11 symbolic-only discipline). The 24 deliverables anchor on McNeil-Frey-Embrechts QRM 2015 Revised (primary-mcneil), CFA L1 Vol.6 (primary-cfa for R51 risk-objectives), notes/CFA_note_2.ocr.pdf Ch.11 (primary-cfa-notes for VaR/Greeks/backtesting/rates/active-return notes mechanics), and Lando 2004 (primary-lando on the v13a cross-vertical companion `rm-chinese-cb-default-cohort-attribution`).
---

# Understanding Risk Management

This skill owns every question about the CFA L1 + McNeil-extension Risk
Management surface: coherent and convex risk-measure axioms; VaR and
expected-shortfall taxonomy with the subadditivity contrast; sensitivity-
based vs simulation-based risk measurement; loss-distribution anatomy;
risk-type taxonomy across market / credit / liquidity / operational /
business / regulatory types; the L1 IPS risk-objective + risk-tolerance
+ ability-vs-willingness bridge; the notes-anchored mechanics suite
(VaR estimation, delta-gamma-vega P&L decomposition, backtesting,
real-rate vs policy-rate risk inputs, value-added / active return as
risk-budget consumption); market-risk-depth estimators (parametric /
historical-simulation / Monte Carlo VaR, expected-shortfall mechanics,
scenario analysis, stress testing); and credit + operational extension
(PD/LGD/EAD restatement, portfolio credit-VaR, portfolio XVA
aggregation, operational-risk basics + quantification, integrated
firm-wide risk aggregation). It is the tenth complete vertical in the
CFA Quick-Read Series alongside 01 (Quantitative Methods), 02
(Economics), 03 (Financial Reporting & Analysis), 05 (Equity), 06
(Fixed Income & Credit), 07 (Derivatives & Volatility), 08 (Convertible
Bonds), 09 (Portfolio Management & Asset Pricing), and 17 (Ethics &
Professional Standards).

The 11 surface decomposes 24 cards into four v11-closure batches plus the v13a Round-10 cross-vertical companion:
6 Foundations cards (coherent-axioms, VaR/ES taxonomy, sensitivity-vs-
simulation, risk-type taxonomy, IPS risk-objectives bridge, loss-
distribution anatomy), 5 notes-anchored Mechanics cards (VaR L1-notes,
delta-gamma-vega P&L, backtesting, real/policy-rate risk inputs,
value-added/active-return as risk-budget), 6 Market-Risk-Depth cards
(parametric VaR, historical-simulation VaR, Monte Carlo VaR, ES
mechanics, scenario analysis, stress testing), and 6 Credit + Operational
cards (credit-metrics restatement, portfolio credit-VaR, portfolio XVA,
operational-risk basics, integrated firm-wide aggregation, operational-
risk quantification). Stance vocabulary is `{primary-cfa, primary-mcneil,
primary-cfa-notes}` per the per-11 FM006 branch; Crepey-Bielecki-Brigo
appears only as a Supporting source on `rm-portfolio-xva-aggregation.md`.

## Cards (read in this order for unfamiliar tasks)

24 cards across four v11-closure dependency-clean batches plus the v13a Round-10 cross-vertical companion. Read in dependency order;
the prerequisite DAG lives in
[`_dependency_order.md`](../../knowledge/11_risk_management/_dependency_order.md).

### Batch 0 — Foundations (6 cards, primary-mcneil + primary-cfa)

1. [`.claude/knowledge/11_risk_management/rm-risk-measure-axioms.md`](../../knowledge/11_risk_management/rm-risk-measure-axioms.md)
   — Coherence axioms (monotonicity, translation-invariance, positive-
   homogeneity, subadditivity) + convex / law-invariant extensions;
   dual-representation intuition. Anchored on McNeil Ch.2 §2.3.5 + Ch.8
   §8.1.
2. [`.claude/knowledge/11_risk_management/rm-var-and-es-taxonomy.md`](../../knowledge/11_risk_management/rm-var-and-es-taxonomy.md)
   — VaR vs ES side-by-side with quantile-vs-tail-expectation framing
   and the subadditivity coherence contrast. Anchored on McNeil Ch.2
   §2.3.2-§2.3.4 + Ch.8 §8.2.
3. [`.claude/knowledge/11_risk_management/rm-sensitivity-versus-simulation.md`](../../knowledge/11_risk_management/rm-sensitivity-versus-simulation.md)
   — Sensitivity-based (delta / gamma / vega) vs simulation-based
   (historical / Monte Carlo) classification with the portfolio-mapping
   vs computational-cost trade-off. Anchored on McNeil Ch.2 §2.3.1 +
   Ch.9 §9.1.2.
4. [`.claude/knowledge/11_risk_management/rm-risk-type-taxonomy.md`](../../knowledge/11_risk_management/rm-risk-type-taxonomy.md)
   — Market / credit / liquidity / operational / business / regulatory
   risk taxonomy with the loss-distribution mapping framework. Anchored
   on McNeil Ch.1 §1.1.2 + Ch.2 §2.1.2.
5. [`.claude/knowledge/11_risk_management/rm-risk-objectives-and-tolerance.md`](../../knowledge/11_risk_management/rm-risk-objectives-and-tolerance.md)
   — IPS risk-objective + risk-tolerance + ability-vs-willingness
   structure framed as risk-management input (not portfolio-construction
   input). Anchored on CFA L1 2022 Vol.6 R51 pp.5-25 + McNeil Ch.1 §1.4.
6. [`.claude/knowledge/11_risk_management/rm-loss-distribution-anatomy.md`](../../knowledge/11_risk_management/rm-loss-distribution-anatomy.md)
   — P&L vs loss-distribution convention; one-period vs multi-period
   loss; factor-mapping; acceptance-set framing. Anchored on McNeil
   Ch.2 §2.2.3 + Ch.8 §8.1.1.

### Batch 1 — Notes-anchored Mechanics (5 cards, primary-cfa-notes)

7. [`.claude/knowledge/11_risk_management/rm-value-at-risk-notes.md`](../../knowledge/11_risk_management/rm-value-at-risk-notes.md)
   — VaR definition + estimation framework at L1-notes depth; 3-route
   estimator taxonomy (parametric / historical / Monte Carlo). Notes
   pp.81-83 + McNeil Ch.2 §2.3.2.
8. [`.claude/knowledge/11_risk_management/rm-delta-gamma-vega-pl-decomposition.md`](../../knowledge/11_risk_management/rm-delta-gamma-vega-pl-decomposition.md)
   — Greek-based P&L decomposition for risk-reporting; portfolio
   Greek-aggregation rule. Notes pp.83-85 + McNeil Ch.9 §9.1.2.
   Boundary: 07 owns instrument-level Greek derivations.
9. [`.claude/knowledge/11_risk_management/rm-backtesting-investment-strategies.md`](../../knowledge/11_risk_management/rm-backtesting-investment-strategies.md)
   — Exceedance-counting backtesting framework with cluster / drift
   caveats; ES-elicitability gap. Notes pp.85-86 + McNeil Ch.9 §9.3.
10. [`.claude/knowledge/11_risk_management/rm-real-rate-policy-rate-notes.md`](../../knowledge/11_risk_management/rm-real-rate-policy-rate-notes.md)
    — Fisher real-rate vs policy-rate decomposition as risk inputs
    (discount-rate sensitivity channel). Notes pp.86-87 + CFA L1 Vol.6
    R49. Boundary: 02 owns macroeconomic derivation.
11. [`.claude/knowledge/11_risk_management/rm-value-added-active-return.md`](../../knowledge/11_risk_management/rm-value-added-active-return.md)
    — Active return / tracking error / information ratio framed as
    risk-budget consumption. Notes pp.87-88 + CFA L1 Vol.6 R50.
    Boundary: 09 owns manager-skill framing under Pedersen.

### Batch 2 — Market-Risk Depth (6 cards, primary-mcneil)

12. [`.claude/knowledge/11_risk_management/rm-parametric-var.md`](../../knowledge/11_risk_management/rm-parametric-var.md)
    — Variance-covariance VaR under elliptical (Gaussian / Student-t)
    factor assumption + delta-only caveat. McNeil Ch.9 §9.2.2.
13. [`.claude/knowledge/11_risk_management/rm-historical-simulation-var.md`](../../knowledge/11_risk_management/rm-historical-simulation-var.md)
    — Empirical-quantile VaR from sorted historical losses + dynamic
    historical simulation (DHS) volatility-rescaling. McNeil Ch.9
    §9.2.3-§9.2.4.
14. [`.claude/knowledge/11_risk_management/rm-monte-carlo-var.md`](../../knowledge/11_risk_management/rm-monte-carlo-var.md)
    — Simulation-based VaR via joint factor model; full-revaluation vs
    delta-gamma MC hybrid; variance-reduction overview. McNeil Ch.9
    §9.2.5-§9.2.7.
15. [`.claude/knowledge/11_risk_management/rm-expected-shortfall-mechanics.md`](../../knowledge/11_risk_management/rm-expected-shortfall-mechanics.md)
    — Two equivalent ES forms + Jensen-type subadditivity argument +
    Gaussian closed form + dual-representation sketch. McNeil Ch.2
    §2.3.4 + Ch.8 §8.2.
16. [`.claude/knowledge/11_risk_management/rm-scenario-analysis.md`](../../knowledge/11_risk_management/rm-scenario-analysis.md)
    — Designed-scenario set + historical-vs-hypothetical-vs-reverse
    construction modes + scenario-coherent aggregation. McNeil Ch.2
    §2.3.1 + Ch.8 §8.4.2. Instantiates `scenario-pyramid` primitive.
17. [`.claude/knowledge/11_risk_management/rm-stress-testing.md`](../../knowledge/11_risk_management/rm-stress-testing.md)
    — Coherent-risk-measure dual representation + reverse-stress
    inversion + EVT-tail consistency check (extension intuition only).
    McNeil Ch.8 §8.3 + Ch.5.

### Batch 3 — Credit + Operational Extension (6 cards, primary-mcneil)

18. [`.claude/knowledge/11_risk_management/rm-credit-risk-metrics-restatement.md`](../../knowledge/11_risk_management/rm-credit-risk-metrics-restatement.md)
    — PD / LGD / EAD restatement at portfolio-aggregation depth.
    McNeil Ch.10 §10.1.5. Boundary: 06 owns single-counterparty
    derivation (Merton-Lando, hazard-rate).
19. [`.claude/knowledge/11_risk_management/rm-credit-var-portfolio.md`](../../knowledge/11_risk_management/rm-credit-var-portfolio.md)
    — Threshold-model + mixture-model portfolio credit-VaR + Basel IRB
    asymptotic formula. McNeil Ch.11 §11.1-§11.3.
20. [`.claude/knowledge/11_risk_management/rm-portfolio-xva-aggregation.md`](../../knowledge/11_risk_management/rm-portfolio-xva-aggregation.md)
    — Netting-set aggregation + CVA / DVA / FVA / KVA + Euler-principle
    allocation. McNeil Ch.17 §17.2-§17.3 + Crepey-Bielecki-Brigo Ch.1-2
    (Supporting source). Boundary: 06 owns single-counterparty CVA.
21. [`.claude/knowledge/11_risk_management/rm-operational-risk-basics.md`](../../knowledge/11_risk_management/rm-operational-risk-basics.md)
    — BIA / SA / AMA approach hierarchy + Basel-II 7-event-type taxonomy.
    McNeil Ch.13 §13.1.
22. [`.claude/knowledge/11_risk_management/rm-integrated-firm-wide-risk-aggregation.md`](../../knowledge/11_risk_management/rm-integrated-firm-wide-risk-aggregation.md)
    — Modular vs integrated firm-wide aggregation + Euler-principle
    capital allocation. McNeil Ch.8 §8.4-§8.5.
23. [`.claude/knowledge/11_risk_management/rm-operational-risk-quantification.md`](../../knowledge/11_risk_management/rm-operational-risk-quantification.md)
    — Compound frequency-severity model + Panjer recursion + one-large-
    loss tail asymptotic. McNeil Ch.13 §13.2.

### Batch 4 — Chinese-CB cross-vertical companion (v13a Round 10)

24. [`.claude/knowledge/11_risk_management/rm-chinese-cb-default-cohort-attribution.md`](../../knowledge/11_risk_management/rm-chinese-cb-default-cohort-attribution.md)
    — Operational + credit-risk attribution of post-2014 Chinese-CB
    defaults via McNeil portfolio-threshold + mixture-model framework
    (Ch.10 §10.4-§10.6). Back-links to `[[cb-china-default-cohort-attribution]]`
    per AC-9 cross-vertical co-authoring precedent. Chinese-CB
    practitioner sources (Lianhe 2025, NAFMII Dajia 2024, SPC 2020)
    appear as Supporting only per Crepey precedent — per-11 stance
    vocabulary excludes `primary-nafmii-dajia` / `primary-lianhe-research`.

## Cross-references to other skills

Risk-management cards naturally cross-reference adjacent verticals where
the boundary is principled:

- [`understanding-portfolio-management-and-asset-pricing`](../understanding-portfolio-management-and-asset-pricing/SKILL.md)
  — IPS framing is shared with 09 (`pm-risk-tolerance-and-objectives`);
  active-return framing is shared with 09 (`pm-active-management-and-
  alpha` under Pedersen extension); higher-moment / VaR / ES machinery
  was historically deferred to 11 from 09 content cards.
- [`understanding-fixed-income-and-credit`](../understanding-fixed-income-and-credit/SKILL.md)
  — Single-counterparty credit-risk derivation (Merton-Lando, CDS, CVA)
  lives in 06; 11 owns the portfolio-aggregation layer
  (`rm-credit-var-portfolio`, `rm-portfolio-xva-aggregation`).
- [`understanding-derivatives-and-volatility`](../understanding-derivatives-and-volatility/SKILL.md)
  — Instrument-level Greeks derivation and Monte Carlo pricing live in
  07; 11 owns the portfolio-risk-reporting framing of Greeks
  (`rm-delta-gamma-vega-pl-decomposition`) and the joint-factor Monte
  Carlo for portfolio VaR (`rm-monte-carlo-var`).
- [`understanding-economics`](../understanding-economics/SKILL.md) —
  Macroeconomic monetary-policy derivation (Taylor rule, Mundell-Fleming,
  Fisher identity) lives in 02; 11 frames rates as discount-rate risk
  inputs only (`rm-real-rate-policy-rate-notes`).
- [`navigating-cfa-kb`](../navigating-cfa-kb/SKILL.md) — the meta-router
  across all 10 closed subcorpora; use it when a question spans multiple
  specialty areas.

## Boundaries (out of scope)

- Single-counterparty credit-risk derivation (Merton-Lando, hazard-rate,
  single-name CDS pricing): owned by 06 Fixed Income.
- Instrument-level Greeks derivation (Black-Scholes Greeks, binomial-tree
  Greeks, automatic differentiation): owned by 07 Derivatives.
- Macroeconomic monetary-policy derivation: owned by 02 Economics.
- Manager-skill / alpha-capacity / alpha-decay framing: owned by 09
  Portfolio Management under the Pedersen extension.
- Full EVT machinery (POT estimators, GPD parameter fitting, threshold
  selection): deferred to future-01 Quantitative Methods.
- Full copula machinery (Sklar's theorem, Archimedean families, tail-
  dependence calibration): deferred to future-01.
- Detailed regulatory rules (specific Basel III FRTB internal-model
  approach numerics, α-rescaling schedules, liquidity-horizon mappings,
  IRB risk-weighted-asset computations, CCAR/DFAST stress packages,
  post-2023 SMA implementation depth): belong to authorized regulatory
  text; 11 cites the structural direction-of-travel only.
- GIPS attribution methodology, composite construction depth, return-
  computation worked drill: deferred to future-15 Performance &
  Attribution per the v8 17-vertical DEC-4.
- Worked numerical examples of any kind (CR1): including concrete
  confidence-level / horizon plug-ins, specific VaR / ES magnitudes,
  hypothetical default-loss numerics, hypothetical regulatory-capital
  computations.

## Critical rules (cite to confirm)

- CR1 (no worked numerical calculations) applies throughout; per-11
  symbolic-only discipline extends beyond fenced diagrams to all
  mathematical content in card bodies (no concrete confidence levels,
  horizons, percentages, calibration ranges, or magnitude examples).
- CR2 (PDF + page citations) applies to every card; risk cards carry
  `**Source:**` markers tied to McNeil pp.<N-M>, CFA L1 Vol.6 / pp.<N-M>,
  or notes pp.<N-M> spans.
- CR3 (ASCII diagrams) applies to every card; 11 primitives in
  `_diagram_primitives.md` are 5 qualitative diagrams (`var-tail-and-es`,
  `pl-distribution-decomposition`, `scenario-pyramid`, `risk-aggregation-
  tree`, `backtest-failure-cones`) instantiated verbatim across cards.
- CR4 (EPUB blacklist) applies; no risk card cites an EPUB.
- CR6 (no paraphrase of math beyond source rigor) reframed for risk:
  do not invent regulatory or actuarial obligations beyond McNeil's
  source rigor. Specific regulatory rules (FRTB, IRB, SMA) defer to
  authorized regulatory text.
