# CFA Quick-Read — Economics Volume Outline

## About This Outline

This outline maps each chapter section in the economics volume to one
or more authored cards under `.claude/knowledge/02_economics/`. Each
leaf section names ≥1 backing card by relative path.

Every backing card in the map exists on disk (verified by
`scripts/kb/lint_cards.py --check-outline`). The companion volume
draft at `volumes/economics-volume-draft.md` inherits citations from
these backing cards.

The four chapters below are listed in the order they will appear in
the assembled draft. Total backing-card coverage: 29 of 29 02 cards
(no orphans). Chapter ordering respects the dependency DAG declared
in `_dependency_order.md`: every card's leaf appears after the
leaves containing its declared prerequisites.

## Chapter 1 — Microeconomic Foundations

This opening chapter develops the microeconomic-theory foundations
under which every macroeconomic and CFA-L1-mechanics chapter sits:
rational preferences and choice, demand theory (Walrasian /
Hicksian / Slutsky), expected-utility theory under uncertainty,
Arrow-Pratt risk-aversion measures, production theory, firm profit
maximization, the rental rate of capital as production-theory
foundation, market equilibrium under perfect competition and
monopoly, externalities and public goods as market-failure cases,
the welfare theorems, and the aggregation conditions that bridge
individual to aggregate demand.

### 1.1 Consumer Preference and Choice

- Backing: [`.claude/knowledge/02_economics/ec-consumer-preference-and-choice.md`](../.claude/knowledge/02_economics/ec-consumer-preference-and-choice.md)

### 1.2 Consumer Utility and Demand

- Backing: [`.claude/knowledge/02_economics/ec-consumer-utility-and-demand.md`](../.claude/knowledge/02_economics/ec-consumer-utility-and-demand.md)

### 1.3 Utility and Choice Under Uncertainty

- Backing: [`.claude/knowledge/02_economics/ec-utility-and-choice-under-uncertainty.md`](../.claude/knowledge/02_economics/ec-utility-and-choice-under-uncertainty.md)

### 1.4 Risk Aversion and the Arrow-Pratt Framework

- Backing: [`.claude/knowledge/02_economics/ec-risk-aversion-utility-derivation.md`](../.claude/knowledge/02_economics/ec-risk-aversion-utility-derivation.md)

### 1.5 Production Functions and the Firm

- Backing: [`.claude/knowledge/02_economics/ec-production-functions-and-firm.md`](../.claude/knowledge/02_economics/ec-production-functions-and-firm.md)

### 1.6 Firm Profit Maximization

- Backing: [`.claude/knowledge/02_economics/ec-firm-profit-maximization.md`](../.claude/knowledge/02_economics/ec-firm-profit-maximization.md)

### 1.7 The Rental Rate of Capital — Microeconomic Foundation

- Backing: [`.claude/knowledge/02_economics/ec-rental-rate-of-capital-microeconomic-foundation.md`](../.claude/knowledge/02_economics/ec-rental-rate-of-capital-microeconomic-foundation.md)

### 1.8 Perfect Competition and Walrasian Equilibrium

- Backing: [`.claude/knowledge/02_economics/ec-perfect-competition-equilibrium.md`](../.claude/knowledge/02_economics/ec-perfect-competition-equilibrium.md)

### 1.9 Monopoly Pricing and the Lerner Index

- Backing: [`.claude/knowledge/02_economics/ec-monopoly-pricing.md`](../.claude/knowledge/02_economics/ec-monopoly-pricing.md)

### 1.10 Externalities and Public Goods

- Backing: [`.claude/knowledge/02_economics/ec-externalities-and-public-goods.md`](../.claude/knowledge/02_economics/ec-externalities-and-public-goods.md)

### 1.11 The First and Second Welfare Theorems

- Backing: [`.claude/knowledge/02_economics/ec-welfare-theorems.md`](../.claude/knowledge/02_economics/ec-welfare-theorems.md)

### 1.12 Aggregation and the Representative Consumer

- Backing: [`.claude/knowledge/02_economics/ec-aggregate-demand-representative-consumer.md`](../.claude/knowledge/02_economics/ec-aggregate-demand-representative-consumer.md)

## Chapter 2 — Macroeconomic Foundations

This chapter builds on the production-theory and utility-theory
foundations of Chapter 1 to develop modern macroeconomic theory:
the Solow growth model (the workhorse aggregate framework), the
Ramsey-Cass-Koopmans extension that endogenizes savings, the
endogenous-growth literature that endogenizes technological
progress, real-business-cycle theory as the stochastic-equilibrium
foundation for short-run dynamics, the New Keynesian framework that
adds sticky-price dynamics, permanent-income consumption theory,
Tobin's-q investment theory, and the canonical Taylor-rule
monetary-policy and Ricardian-equivalence fiscal-policy frameworks.

### 2.1 The Solow Growth Model

- Backing: [`.claude/knowledge/02_economics/ec-solow-growth-model.md`](../.claude/knowledge/02_economics/ec-solow-growth-model.md)

### 2.2 Ramsey-Cass-Koopmans Optimal Savings

- Backing: [`.claude/knowledge/02_economics/ec-ramsey-cass-koopmans-savings.md`](../.claude/knowledge/02_economics/ec-ramsey-cass-koopmans-savings.md)

### 2.3 Endogenous Growth and Convergence

- Backing: [`.claude/knowledge/02_economics/ec-endogenous-growth-and-convergence.md`](../.claude/knowledge/02_economics/ec-endogenous-growth-and-convergence.md)

### 2.4 Real Business Cycle Theory

- Backing: [`.claude/knowledge/02_economics/ec-real-business-cycle-theory.md`](../.claude/knowledge/02_economics/ec-real-business-cycle-theory.md)

### 2.5 Nominal Rigidity and the New Keynesian Framework

- Backing: [`.claude/knowledge/02_economics/ec-nominal-rigidity-and-NK-monetary.md`](../.claude/knowledge/02_economics/ec-nominal-rigidity-and-NK-monetary.md)

### 2.6 Permanent-Income Hypothesis and Consumption Under Uncertainty

- Backing: [`.claude/knowledge/02_economics/ec-permanent-income-consumption.md`](../.claude/knowledge/02_economics/ec-permanent-income-consumption.md)

### 2.7 Investment with Adjustment Costs and Tobin's q

- Backing: [`.claude/knowledge/02_economics/ec-investment-cost-of-capital.md`](../.claude/knowledge/02_economics/ec-investment-cost-of-capital.md)

### 2.8 Monetary Policy and Inflation

- Backing: [`.claude/knowledge/02_economics/ec-monetary-policy-and-inflation.md`](../.claude/knowledge/02_economics/ec-monetary-policy-and-inflation.md)

### 2.9 Fiscal Policy and Budget Deficits

- Backing: [`.claude/knowledge/02_economics/ec-fiscal-policy-and-budget-deficits.md`](../.claude/knowledge/02_economics/ec-fiscal-policy-and-budget-deficits.md)

## Chapter 3 — L1-Core Economics

This chapter re-teaches the Chapter 1-2 foundations at CFA L1 exam
depth, supplying the directional-reasoning frameworks the exam
tests: elasticity vocabulary and the total-revenue test, the AS-AD
framework with demand-pull vs cost-push inflation, the business-
cycle phases with leading/coincident/lagging indicators, monetary
and fiscal policy transmission mechanics with closed-form fiscal
multiplier, the currency exchange-rate framework with parity
conditions and the Mundell-Fleming policy-mix taxonomy, the
commodity-price forecasting framework that bridges to equity
valuation, and the international-trade comparative-advantage and
balance-of-payments accounting.

### 3.1 Elasticity and Demand Curves

- Backing: [`.claude/knowledge/02_economics/ec-elasticity-and-demand-curves.md`](../.claude/knowledge/02_economics/ec-elasticity-and-demand-curves.md)

### 3.2 Aggregate Supply and Demand Mechanics

- Backing: [`.claude/knowledge/02_economics/ec-aggregate-supply-demand-mechanics.md`](../.claude/knowledge/02_economics/ec-aggregate-supply-demand-mechanics.md)

### 3.3 Business Cycles and Output Gaps

- Backing: [`.claude/knowledge/02_economics/ec-business-cycles-and-output-gaps.md`](../.claude/knowledge/02_economics/ec-business-cycles-and-output-gaps.md)

### 3.4 Monetary and Fiscal Policy Mechanics

- Backing: [`.claude/knowledge/02_economics/ec-monetary-fiscal-policy-mechanics-l1.md`](../.claude/knowledge/02_economics/ec-monetary-fiscal-policy-mechanics-l1.md)

### 3.5 Currency Exchange Rates and the Parity Framework

- Backing: [`.claude/knowledge/02_economics/ec-currency-exchange-rates-and-parity.md`](../.claude/knowledge/02_economics/ec-currency-exchange-rates-and-parity.md)

### 3.6 Commodity Price Forecasting

- Backing: [`.claude/knowledge/02_economics/ec-commodity-price-forecasting.md`](../.claude/knowledge/02_economics/ec-commodity-price-forecasting.md)

### 3.7 International Trade and Capital Flows

- Backing: [`.claude/knowledge/02_economics/ec-international-trade-and-capital-flows.md`](../.claude/knowledge/02_economics/ec-international-trade-and-capital-flows.md)

## Chapter 4 — Cross-Cutting Extensions

This closing chapter develops the cross-cutting game-theoretic
foundation that underlies strategic interaction in microeconomics
(monopoly's strategic pricing variants, oligopoly applications),
macroeconomics (Barro-Gordon discretion-vs-commitment monetary-
policy game), and the broader behavioral-economics literature (level-
k thinking, regret matching — supporting-only here, primary content
deferred to future-10 Behavioral Finance per resolved DEC-3).

### 4.1 Game Theory and Strategic Equilibrium

- Backing: [`.claude/knowledge/02_economics/ec-game-theory-and-strategic-equilibrium.md`](../.claude/knowledge/02_economics/ec-game-theory-and-strategic-equilibrium.md)
