---
use_when: Analyze default probability, recovery, credit spread, structural models, reduced-form models, ratings migration, CDS, counterparty risk, collateral, CVA/DVA/FVA, or XVA.
primary_raw_sources:
  - lando_credit_risk_modeling
  - crepey_bielecki_brigo_counterparty_risk
  - cfa_l2_2023
supporting_sources:
  - brigo_mercurio_interest_rate_models
  - mcneil_frey_embrechts_qrm
web_verified: 2026-05-03
web_sources:
  - bis_ccr_cva_basel3
  - fed_cecl_topic326_policy
out_of_scope: Current regulatory capital calculations, legal netting opinions, and live credit spreads; browse authoritative sources.
---

# Credit Risk, Structured Credit, And XVA

## Credit Spread Decomposition

A credit spread is not just expected loss. It can include expected
default loss, default risk premium, liquidity premium, tax effects,
capital charges, downgrade risk, and market technicals. Avoid treating
spread = PD x LGD without checking horizon, risk-neutral vs real-world
probabilities, and discounting.

## Model Families

- **Structural models:** default occurs when firm value cannot support
  liabilities. Useful for equity-credit intuition and capital-structure
  links.
- **Reduced-form models:** default is modeled through intensity or
  hazard-rate processes. Useful for credit curves, CDS, and calibration
  to market spreads.
- **Ratings-transition models:** useful for portfolio credit migration
  and rating-based risk systems.
- **Copula/factor credit models:** useful for portfolio default
  dependence, but sensitive to tail dependence assumptions.

## Probability Measure Discipline

Real-world probabilities support forecasting and risk management.
Risk-neutral probabilities support pricing. Mixing them without
adjustment creates wrong valuations and wrong risk interpretation.

## Counterparty Risk And XVA

Counterparty exposure is path-dependent and bilateral. CVA reflects
counterparty default risk; DVA reflects own default risk; FVA and other
XVAs reflect funding, collateral, capital, and margin effects depending
on institution and convention. Netting, collateral, thresholds, margin
period of risk, wrong-way risk, and closeout rules can dominate.

Basel's current public summaries frame counterparty credit risk as a
hybrid of credit and market risk, with capital coverage for both
counterparty default and CVA. Use Basel/BCBS sources for current capital
language and local texts for model mechanics.

## Structured Credit Checklist

- collateral pool quality and correlation;
- tranche attachment/detachment;
- waterfall and trigger mechanics;
- servicer/manager behavior;
- liquidity and mark-to-market risk;
- model sensitivity to default timing and recovery;
- legal structure and bankruptcy remoteness.

## Escalate To Raw Sources When

The question needs hazard-rate derivation, CDS bootstrapping, CVA
formulae, collateral mechanics, wrong-way risk, or regulatory capital
language.
