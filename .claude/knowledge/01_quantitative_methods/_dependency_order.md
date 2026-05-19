# Subcorpus 01 — Quantitative Methods Dependency Order

Subcorpus 01 has reached its v7 13-card authoring target. The DAG
below lists every authored card and its prerequisite edges; every
basename declared in
`.claude/knowledge/01_quantitative_methods/_source_role_map.md` is
on disk and declared here.

The linter's `--check-deps` mode reads `- card: <name>.md` lines to
build the prerequisite DAG and `- prerequisite: <name>.md` lines to
record edges. The graph below is acyclic; every declared node exists
on disk (DEP-004) and every on-disk card is declared (DEP-005).

## Cards

- card: `qm-multiple-linear-regression-foundations.md`
  - prerequisite: none

- card: `qm-anova-table.md`
  - prerequisite: `qm-multiple-linear-regression-foundations.md`

- card: `qm-goodness-of-fit-r2-adj-r2.md`
  - prerequisite: `qm-multiple-linear-regression-foundations.md`
  - prerequisite: `qm-anova-table.md`

- card: `qm-aic-bic-model-selection.md`
  - prerequisite: `qm-anova-table.md`
  - prerequisite: `qm-goodness-of-fit-r2-adj-r2.md`

- card: `qm-regression-hypothesis-tests.md`
  - prerequisite: `qm-multiple-linear-regression-foundations.md`
  - prerequisite: `qm-anova-table.md`

- card: `qm-regression-assumption-violations.md`
  - prerequisite: `qm-multiple-linear-regression-foundations.md`
  - prerequisite: `qm-regression-hypothesis-tests.md`

- card: `qm-influence-analysis-leverage.md`
  - prerequisite: `qm-multiple-linear-regression-foundations.md`
  - prerequisite: `qm-regression-assumption-violations.md`

- card: `qm-time-series-foundations.md`
  - prerequisite: `qm-multiple-linear-regression-foundations.md`
  - prerequisite: `qm-regression-assumption-violations.md`

- card: `qm-arch-conditional-heteroskedasticity.md`
  - prerequisite: `qm-time-series-foundations.md`
  - prerequisite: `qm-regression-assumption-violations.md`

- card: `qm-penalized-regression-lasso.md`
  - prerequisite: `qm-multiple-linear-regression-foundations.md`
  - prerequisite: `qm-goodness-of-fit-r2-adj-r2.md`
  - prerequisite: `qm-aic-bic-model-selection.md`

- card: `qm-decision-trees-and-roots.md`
  - prerequisite: `qm-multiple-linear-regression-foundations.md`

- card: `qm-projection-and-dimensionality-reduction.md`
  - prerequisite: `qm-multiple-linear-regression-foundations.md`

- card: `qm-structured-data-ml.md`
  - prerequisite: `qm-multiple-linear-regression-foundations.md`

- card: `qm-cb-arb-factor-construction.md`
  - prerequisite: none

- card: `qm-signal-validation-oos-discipline.md`
  - prerequisite: `qm-cb-arb-factor-construction.md`

- card: `qm-volatility-model-garch-multivariate.md`
  - prerequisite: `qm-cb-arb-factor-construction.md`

- card: `qm-panel-cb-factor-inference.md`
  - prerequisite: `qm-cb-arb-factor-construction.md`
  - prerequisite: `qm-signal-validation-oos-discipline.md`
