# Subcorpus 02 — Economics Dependency Order

Subcorpus 02 (Economics) targets 29 authored cards per the v10 plan's
resolved DEC-5 ceiling, extended by Codex Round-1 REQUIRED_CHANGE 1 to
absorb `ec-international-trade-and-capital-flows.md` covering CFA L1 R13
(effective range 25-29; floor 25 = 22 base + 3 utility-theory bridge per
DEC-4; current target 29 reflects DEC-6 commodity-forecasting + the
resolved DEC-4 bridge cards + the Codex Round-1 R13 coverage card). The
DAG below lists every planned card and its prerequisite edges; every
basename declared in `.claude/knowledge/02_economics/_source_role_map.md`
appears here. Cards are added in lockstep with each batch landing
(DEP-005 symmetry).

The linter's `--check-deps` mode reads `- card: <name>.md` lines to build
the prerequisite DAG and `- prerequisite: <name>.md` lines to record edges.
The graph is acyclic; every declared node must exist on disk (DEP-004) and
every on-disk card must be declared (DEP-005). All Batch 0 cards declare
`prerequisite: none` (DEP-003 first-batch closure).

## Cards

### Batch 0 — Micro Foundations (12 cards, `primary-mwg`)

8 pure micro foundations + 3 utility-theory bridge cards per resolved DEC-4 + 1 aggregation-bridge card (`ec-aggregate-demand-representative-consumer`). All Batch 0 cards have `prerequisite: none` to satisfy DEP-003.

- card: `ec-consumer-preference-and-choice.md`
  - prerequisite: none

- card: `ec-consumer-utility-and-demand.md`
  - prerequisite: none

- card: `ec-utility-and-choice-under-uncertainty.md`
  - prerequisite: none

- card: `ec-risk-aversion-utility-derivation.md`
  - prerequisite: none

- card: `ec-production-functions-and-firm.md`
  - prerequisite: none

- card: `ec-firm-profit-maximization.md`
  - prerequisite: none

- card: `ec-rental-rate-of-capital-microeconomic-foundation.md`
  - prerequisite: none

- card: `ec-perfect-competition-equilibrium.md`
  - prerequisite: none

- card: `ec-monopoly-pricing.md`
  - prerequisite: none

- card: `ec-externalities-and-public-goods.md`
  - prerequisite: none

- card: `ec-welfare-theorems.md`
  - prerequisite: none

- card: `ec-aggregate-demand-representative-consumer.md`
  - prerequisite: none

### Batch 1 — Macro Foundations (9 cards, `primary-romer`)

9 macro cards anchored on Romer chapters. Some cards depend on Batch 0 foundations: macroeconomic aggregation (`ec-aggregate-demand-representative-consumer`) and capital-rental-rate microeconomic-foundation (`ec-rental-rate-of-capital-microeconomic-foundation`) are conceptual prerequisites for the Romer-anchored growth and investment cards.

- card: `ec-solow-growth-model.md`
  - prerequisite: `ec-production-functions-and-firm.md`
  - prerequisite: `ec-rental-rate-of-capital-microeconomic-foundation.md`

- card: `ec-ramsey-cass-koopmans-savings.md`
  - prerequisite: `ec-solow-growth-model.md`
  - prerequisite: `ec-utility-and-choice-under-uncertainty.md`

- card: `ec-endogenous-growth-and-convergence.md`
  - prerequisite: `ec-solow-growth-model.md`

- card: `ec-real-business-cycle-theory.md`
  - prerequisite: `ec-ramsey-cass-koopmans-savings.md`
  - prerequisite: `ec-aggregate-demand-representative-consumer.md`

- card: `ec-nominal-rigidity-and-NK-monetary.md`
  - prerequisite: `ec-real-business-cycle-theory.md`

- card: `ec-permanent-income-consumption.md`
  - prerequisite: `ec-utility-and-choice-under-uncertainty.md`

- card: `ec-investment-cost-of-capital.md`
  - prerequisite: `ec-firm-profit-maximization.md`

- card: `ec-monetary-policy-and-inflation.md`
  - prerequisite: `ec-nominal-rigidity-and-NK-monetary.md`

- card: `ec-fiscal-policy-and-budget-deficits.md`
  - prerequisite: `ec-ramsey-cass-koopmans-savings.md`

### Batch 2 — L1-Core + Notes (7 cards, `primary-cfa` + `primary-cfa-notes`)

L1-flavored mechanics cards that re-teach the Batch-0/Batch-1 content at CFA L1 exam depth (intuition + symbolic algebra, no plug-and-chug). Each depends on its anchor card in Batch 0 or Batch 1.

- card: `ec-elasticity-and-demand-curves.md`
  - prerequisite: `ec-consumer-utility-and-demand.md`

- card: `ec-aggregate-supply-demand-mechanics.md`
  - prerequisite: `ec-aggregate-demand-representative-consumer.md`

- card: `ec-business-cycles-and-output-gaps.md`
  - prerequisite: `ec-real-business-cycle-theory.md`

- card: `ec-monetary-fiscal-policy-mechanics-l1.md`
  - prerequisite: `ec-monetary-policy-and-inflation.md`
  - prerequisite: `ec-fiscal-policy-and-budget-deficits.md`

- card: `ec-currency-exchange-rates-and-parity.md`
  - prerequisite: none

- card: `ec-commodity-price-forecasting.md`
  - prerequisite: `ec-aggregate-supply-demand-mechanics.md`
  - prerequisite: `ec-business-cycles-and-output-gaps.md`

- card: `ec-international-trade-and-capital-flows.md`
  - prerequisite: `ec-currency-exchange-rates-and-parity.md`
  - prerequisite: `ec-monetary-fiscal-policy-mechanics-l1.md`

### Batch 3 — Cross-Cutting (1 card, `primary-mwg`)

Game-theory & adaptive-strategies card per resolved DEC-3 (MWG-anchored; FTPL and Hart+MasColell-primary content deferred to a future plan). Depends on Batch 0 micro foundations.

- card: `ec-game-theory-and-strategic-equilibrium.md`
  - prerequisite: `ec-consumer-preference-and-choice.md`
  - prerequisite: `ec-monopoly-pricing.md`

## Boundary Notes

Deferred topics, with explicit deferral targets (per resolved DEC-3 + AC-11 BOUNDARY-DISCIPLINE):

- **FTPL (Cochrane Fiscal Theory of the Price Level) as a primary anchor**: deferred to future plan. The Cochrane FTPL row is matrix-`supporting` (not `primary`); cards in this vertical cite Cochrane FTPL only as a `Supporting source:` (specifically `ec-fiscal-policy-and-budget-deficits.md` references it for depth). A future plan that upgrades the Cochrane FTPL matrix row to `primary` could add `ec-fiscal-theory-of-the-price-level.md` to Batch 3.
- **Hart+MasColell adaptive strategies as a primary anchor**: deferred to future plan. The Hart+MasColell row is matrix-`supporting` (cross-listed `02, 10`); the v10 Batch 3 game-theory card cites it as `Supporting source:` only. v12 Behavioral Finance (subcorpus 10) is the natural place for a primary-Hart+MasColell card.
- **Classical Malthus growth model** (notes Ch.10 pp.97): collapse-into `ec-solow-growth-model.md` as a brief Historical Contrast subsection (≤30 lines) per Codex Round-1 REQUIRED_CHANGE 2 (was previously documented as deferred; now consistently treated as a Solow-card subsection across role-map AC-7.1 alias closure and this dep_order boundary notes section).
- **Industrial organization beyond perfect competition** (oligopoly / cartels / strategic price-setting): deferred to future-04 (Corporate Finance, when authored). Game-theoretic content in Batch 3 covers strategic interaction at MWG depth, but L1 CorpFin / IO is out-of-scope.
- **Behavioral overlays on rational-agent models**: deferred to future-10 (Behavioral Finance, when authored). v10 cards assume rational agents.
- **Financial-sector macro** (banking, financial intermediation, credit cycles): deferred to future-06 extension (06 Fixed Income & Credit already authored 22 cards; deeper financial-sector macro would be a future extension batch).
- **CAPM derivation from utility theory**: 02 cards `ec-utility-and-choice-under-uncertainty` and `ec-risk-aversion-utility-derivation` (bridge cards per DEC-4) provide the foundational vNM expected-utility + Arrow-Pratt machinery WITHOUT re-deriving CAPM here. The CAPM derivation lives in 09 (`pm-capm-and-sml.md`, `pm-stochastic-discount-factor-intuition.md`); 02 cards cross-link via `Repo touchpoints:` but do not duplicate.
- **Cost-of-capital / WACC mechanics**: 02 card `ec-rental-rate-of-capital-microeconomic-foundation` (bridge per DEC-4) gives the production-theory foundation (rental rate of capital = MPK net of depreciation). The WACC mechanics live in 05 (`eq-equity-cost-of-capital-estimation.md`, `eq-implied-cost-of-capital-foundations.md`, `eq-implied-cost-of-capital-from-market-prices.md`, `eq-discount-rate-and-required-return-foundations.md`); 02 cross-links via `Repo touchpoints:` but does not duplicate.

## Dependency-Graph Properties

- **Acyclic**: yes (all edges flow Batch 0 → Batch 1 → Batch 2 → Batch 3, with Batch 0 internal having no prerequisites)
- **First-batch closure (DEP-003)**: yes, all 12 Batch 0 cards declare `prerequisite: none`
- **Symmetric (DEP-004 + DEP-005)**: every declared card has a matching basename in `_source_role_map.md` per-card table; bidirectionally consistent
- **Edge accounting** (computed from the listed DAG; corrected per Codex Round-2 REQUIRED_CHANGE 3):
  - **Cross-batch edges: 13 total**
    - Batch 1 → Batch 0: 6 edges (Solow → production-functions + rental-rate; Ramsey → utility-uncertainty; RBC → aggregate-demand-rep-consumer; permanent-income-consumption → utility-uncertainty; investment-cost-of-capital → firm-profit-max)
    - Batch 2 → Batch 0: 2 edges (elasticity → consumer-utility-and-demand; aggregate-supply-demand-mechanics → aggregate-demand-representative-consumer)
    - Batch 2 → Batch 1: 3 edges (business-cycles → RBC; monetary-fiscal-policy-l1 → monetary-policy + fiscal-policy)
    - Batch 3 → Batch 0: 2 edges (game-theory → consumer-preference + monopoly-pricing)
  - **Internal-batch edges**: 6 internal Batch 1 edges (Ramsey→Solow; endogenous-growth→Solow; RBC→Ramsey; NK→RBC; monetary-policy→NK; fiscal→Ramsey) + 4 internal Batch 2 edges (commodity-forecasting depends on aggregate-supply-demand-mechanics + business-cycles; international-trade depends on currency-parity + monetary-fiscal-policy-l1)
  - All edges unidirectional forward (later-batch cards depend on earlier-batch prerequisites; never reverse)
