# Subcorpus 11 — Risk Management Dependency Order

Subcorpus 11 (Risk Management) targets 24 authored cards across 4 dependency-clean batches: Foundations (6 cards under `primary-mcneil` + `primary-cfa`), Notes-anchored Mechanics (5 cards under `primary-cfa-notes`, ledger-pre-mapped basenames), Market-Risk Depth (6 cards under `primary-mcneil`), and Credit + Operational Extension (7 cards under `primary-mcneil`, including 3 operational-risk cards per the resolved per-11 operational-risk-depth default plus 1 v13a Round-10 cross-vertical Chinese-CB companion). The DAG below lists every planned card and its prerequisite edges; every basename declared in `.claude/knowledge/11_risk_management/_source_role_map.md` per-card table appears here.

The linter's `--check-deps` mode reads `- card: <name>.md` lines to build the prerequisite DAG and `- prerequisite: <name>.md` lines to record edges. The graph is acyclic (DEP-001); every declared node must exist on disk (DEP-004) and every on-disk card must be declared (DEP-005). All Batch 0 cards declare `prerequisite: none` to satisfy DEP-003. Cross-batch prerequisite edges are unidirectional (later batches may depend on earlier batches; never reverse).

## Cards

### Batch 0 — Foundations (6 cards, `primary-mcneil` + `primary-cfa`)

Foundation slate covering coherent-risk-measure axioms, VaR-vs-ES taxonomy, sensitivity-vs-simulation classification, risk-type taxonomy, the L1 risk-objective + risk-tolerance bridge, and loss-distribution anatomy. All Batch 0 cards declare `prerequisite: none`.

- card: `rm-risk-measure-axioms.md`
  - prerequisite: none

- card: `rm-var-and-es-taxonomy.md`
  - prerequisite: none

- card: `rm-sensitivity-versus-simulation.md`
  - prerequisite: none

- card: `rm-risk-type-taxonomy.md`
  - prerequisite: none

- card: `rm-risk-objectives-and-tolerance.md`
  - prerequisite: none

- card: `rm-loss-distribution-anatomy.md`
  - prerequisite: none

### Batch 1 — Notes-anchored Mechanics (5 cards, `primary-cfa-notes`)

Five ledger-pre-mapped cards anchored on `notes/CFA_note_2.ocr.pdf` pp.81-88 (basenames fixed by `.claude/knowledge/_cfa_note_2_chapter_ledger.md` line 44). Each Batch 1 card depends on at least one Batch 0 foundation card (typically `rm-loss-distribution-anatomy.md` or `rm-var-and-es-taxonomy.md`).

- card: `rm-value-at-risk-notes.md`
  - prerequisite: rm-var-and-es-taxonomy.md
  - prerequisite: rm-loss-distribution-anatomy.md

- card: `rm-delta-gamma-vega-pl-decomposition.md`
  - prerequisite: rm-sensitivity-versus-simulation.md
  - prerequisite: rm-loss-distribution-anatomy.md

- card: `rm-backtesting-investment-strategies.md`
  - prerequisite: rm-var-and-es-taxonomy.md

- card: `rm-real-rate-policy-rate-notes.md`
  - prerequisite: rm-loss-distribution-anatomy.md

- card: `rm-value-added-active-return.md`
  - prerequisite: rm-risk-objectives-and-tolerance.md

### Batch 2 — Market-Risk Depth (6 cards, `primary-mcneil`)

Six market-risk cards anchored on McNeil Ch.2 / Ch.8 / Ch.9 covering parametric / historical / Monte Carlo VaR, expected shortfall mechanics, scenario analysis, and stress testing. Each Batch 2 card depends on at least the Batch 0 taxonomy + axioms cards plus the Batch 1 notes-VaR card for cross-link continuity.

- card: `rm-parametric-var.md`
  - prerequisite: rm-var-and-es-taxonomy.md
  - prerequisite: rm-value-at-risk-notes.md

- card: `rm-historical-simulation-var.md`
  - prerequisite: rm-var-and-es-taxonomy.md
  - prerequisite: rm-value-at-risk-notes.md

- card: `rm-monte-carlo-var.md`
  - prerequisite: rm-var-and-es-taxonomy.md
  - prerequisite: rm-value-at-risk-notes.md

- card: `rm-expected-shortfall-mechanics.md`
  - prerequisite: rm-risk-measure-axioms.md
  - prerequisite: rm-var-and-es-taxonomy.md

- card: `rm-scenario-analysis.md`
  - prerequisite: rm-loss-distribution-anatomy.md
  - prerequisite: rm-risk-type-taxonomy.md

- card: `rm-stress-testing.md`
  - prerequisite: rm-scenario-analysis.md
  - prerequisite: rm-expected-shortfall-mechanics.md

### Batch 3 — Credit + Operational Extension (7 cards, `primary-mcneil`)

Seven credit + operational cards anchored on McNeil Ch.10 / Ch.11 / Ch.12 / Ch.13 / Ch.17, including three operational-risk cards (`rm-operational-risk-basics`, `rm-integrated-firm-wide-risk-aggregation`, `rm-operational-risk-quantification`) and one v13a Round-10 cross-vertical Chinese-CB companion (`rm-chinese-cb-default-cohort-attribution`). Crepey-Bielecki-Brigo appears as a Supporting source on `rm-portfolio-xva-aggregation.md` only (matrix authorizes `Crepey: 06, 11`; per-11 stance vocabulary excludes `primary-crepey`).

The v13a Round-10 cross-vertical companion `rm-chinese-cb-default-cohort-attribution.md` extends Batch 3 with a Chinese-CB-specific portfolio-credit-risk-attribution card anchored on McNeil Ch.10 §10.4-§10.6 pp.425-470. NAFMII Dajia 2024 + Lianhe 2025 + SPC 2020 appear in `Supporting sources:` only (matrix authorizes those Chinese-CB-research PDFs as `primary` for `08, 11, 06` per Round-10 matrix subcorpora extension; per-11 stance vocabulary excludes `primary-nafmii-dajia` and `primary-lianhe-research`, mirroring the Crepey precedent — Chinese-CB practitioner sources are Supporting on 11, not Primary).

- card: `rm-credit-risk-metrics-restatement.md`
  - prerequisite: rm-loss-distribution-anatomy.md
  - prerequisite: rm-risk-type-taxonomy.md

- card: `rm-credit-var-portfolio.md`
  - prerequisite: rm-credit-risk-metrics-restatement.md
  - prerequisite: rm-var-and-es-taxonomy.md

- card: `rm-portfolio-xva-aggregation.md`
  - prerequisite: rm-credit-risk-metrics-restatement.md
  - prerequisite: rm-credit-var-portfolio.md

- card: `rm-operational-risk-basics.md`
  - prerequisite: rm-risk-type-taxonomy.md
  - prerequisite: rm-loss-distribution-anatomy.md

- card: `rm-integrated-firm-wide-risk-aggregation.md`
  - prerequisite: rm-risk-measure-axioms.md
  - prerequisite: rm-operational-risk-basics.md
  - prerequisite: rm-credit-var-portfolio.md

- card: `rm-operational-risk-quantification.md`
  - prerequisite: rm-operational-risk-basics.md
  - prerequisite: rm-loss-distribution-anatomy.md

- card: `rm-chinese-cb-default-cohort-attribution.md`
  - prerequisite: rm-credit-risk-metrics-restatement.md
  - prerequisite: rm-credit-var-portfolio.md
  - prerequisite: rm-loss-distribution-anatomy.md
