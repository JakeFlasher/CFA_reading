# Subcorpus 10 — Behavioral Finance Dependency Order

Subcorpus 10 (Behavioral Finance) targets 15 authored cards across 3 dependency-clean batches: Foundations (5 cards anchoring Shleifer 2000 noise-trader / limits-of-arbitrage theory plus Hart+Mas-Colell-supporting regret-matching), Mispricing Patterns (5 cards anchoring Shleifer 2000 value / momentum / sentiment anomalies), and Belief Dynamics + Crisis Narratives (5 cards anchoring Gennaioli + Shleifer 2018 diagnostic-expectations + credit-cycle + crisis dynamics). The DAG below lists every planned card and its prerequisite edges; every basename declared in `.claude/knowledge/10_behavioral_finance/_source_role_map.md` per-card table will appear here as cards are authored.

The linter's `--check-deps` mode reads `- card: <name>.md` lines to build the prerequisite DAG and `- prerequisite: <name>.md` lines to record edges. The graph is acyclic (DEP-001); every declared node either exists on disk (DEP-004) or carries the `(planned)` annotation (per BL-20260505-controlled-exemption-with-reversion-path); every on-disk card must be declared (DEP-005). All Batch 0 cards declare `prerequisite: none` to satisfy DEP-003. Cross-batch prerequisite edges are unidirectional (later batches may depend on earlier batches; never reverse).

## `(planned)` annotation semantics

Cards listed below with the `(planned)` annotation are not yet on disk. The annotation exempts the line from DEP-004 (declared-but-not-on-disk) ONLY; every other check (cycle detection via DEP-001, prerequisite closure via DEP-002, name uniqueness, schema validity) still applies. When a card-authoring round writes the `be-*.md` file under `.claude/knowledge/10_behavioral_finance/`, the same round MUST remove the `(planned)` annotation from this file in lockstep — at that point DEP-004's existence check resumes and catches any drift (file renamed, file deleted) immediately.

Round-author checklist when landing a be-card file:
1. Author the new `be-*.md` card.
2. Remove `(planned)` from the matching `- card: <name>.md (planned)` line in this file.
3. Add a row for the card in `.claude/knowledge/10_behavioral_finance/_source_role_map.md` per-card table.
4. Re-run `python3 scripts/kb/lint_cards.py` and `--check-deps` / `--check-role-maps` to verify the lockstep removal landed cleanly.

## Cards

### Batch 0 — Foundations (5 cards, `primary-shleifer`)

Foundation slate covering limits-of-arbitrage theory, noise-trader equilibrium, the two-model mispricing taxonomy, Hart+Mas-Colell-supporting regret-matching foundations, and the sentiment-vs-fundamentals divergence framing. All Batch 0 cards declare `prerequisite: none`. Three Batch 0 cards (`be-regret-matching-foundations`, `be-noise-trader-equilibrium`, `be-sentiment-vs-fundamentals`) cite Hart+Mas-Colell in `Supporting sources:` as the adaptive-strategies / regret-matching reference.

- card: `be-limits-of-arbitrage.md` (planned)
  - prerequisite: none

- card: `be-noise-trader-equilibrium.md` (planned)
  - prerequisite: none

- card: `be-two-model-mispricing.md` (planned)
  - prerequisite: none

- card: `be-regret-matching-foundations.md` (planned)
  - prerequisite: none

- card: `be-sentiment-vs-fundamentals.md` (planned)
  - prerequisite: none

### Batch 1 — Mispricing Patterns (5 cards, `primary-shleifer`)

Five cards covering the Shleifer 2000 anomaly inventory (value, momentum, overreaction) plus the institutional-channel framings (fund-flow pressure, investor-clientele segmentation). Each Batch 1 card depends on at least one Batch 0 foundation card. `be-investor-clientele-segmentation` cites Hart+Mas-Colell in `Supporting sources:` to anchor the clientele-segmentation game-theoretic foundation.

- card: `be-value-anomaly.md` (planned)
  - prerequisite: be-two-model-mispricing.md
  - prerequisite: be-limits-of-arbitrage.md

- card: `be-momentum-anomaly.md` (planned)
  - prerequisite: be-two-model-mispricing.md
  - prerequisite: be-limits-of-arbitrage.md

- card: `be-investor-overreaction.md` (planned)
  - prerequisite: be-two-model-mispricing.md
  - prerequisite: be-sentiment-vs-fundamentals.md

- card: `be-fund-flow-pressure.md` (planned)
  - prerequisite: be-noise-trader-equilibrium.md
  - prerequisite: be-limits-of-arbitrage.md

- card: `be-investor-clientele-segmentation.md` (planned)
  - prerequisite: be-regret-matching-foundations.md
  - prerequisite: be-noise-trader-equilibrium.md

### Batch 2 — Belief Dynamics + Crisis Narratives (5 cards, `primary-gennaioli-shleifer`)

Five cards covering the Gennaioli + Shleifer 2018 diagnostic-expectations model, belief-driven credit-cycle feedback, neglected-tail-risk underpricing, financial-crisis narrative dynamics, and extrapolation-from-recent-data bias. Each Batch 2 card depends on at least one Batch 0 foundation card plus at least one Batch 1 mispricing card for cross-anchor continuity.

- card: `be-diagnostic-expectations.md` (planned)
  - prerequisite: be-two-model-mispricing.md
  - prerequisite: be-sentiment-vs-fundamentals.md

- card: `be-extrapolation-from-recent-data.md` (planned)
  - prerequisite: be-diagnostic-expectations.md
  - prerequisite: be-investor-overreaction.md

- card: `be-belief-driven-credit-cycle.md` (planned)
  - prerequisite: be-diagnostic-expectations.md
  - prerequisite: be-limits-of-arbitrage.md

- card: `be-neglected-tail-risk.md` (planned)
  - prerequisite: be-diagnostic-expectations.md
  - prerequisite: be-noise-trader-equilibrium.md

- card: `be-financial-crisis-narrative.md` (planned)
  - prerequisite: be-belief-driven-credit-cycle.md
  - prerequisite: be-neglected-tail-risk.md

## Boundary Notes

The DAG above is intentionally non-cross-vertical: no per-10 card declares a prerequisite outside `10_behavioral_finance/`. Cross-vertical links (to cards under `02_economics`, `05_equity`, `09_portfolio_management_and_asset_pricing`, `11_risk_management`) appear inside card bodies as `[future-NN]` or `[See `pm-*.md`]` references but are NOT declared as DAG prerequisites here (the per-NN dependency orders are independent).

Hart+Mas-Colell-supporting cards (those that cite Hart+Mas-Colell in `Supporting sources:`) do not gain additional prerequisite edges from that citation — the supporting-source relationship is a frontmatter / role-map concern, not a DAG concern.

## `(planned)` lockstep removal protocol

Each card-authoring round MUST:

1. Author the new `be-*.md` card file under `.claude/knowledge/10_behavioral_finance/`.
2. Remove `(planned)` from the matching `- card: <name>.md (planned)` line above so the line reads `- card: <name>.md`.
3. Add a corresponding row to `.claude/knowledge/10_behavioral_finance/_source_role_map.md` per-card table.
4. Re-run `python3 scripts/kb/lint_cards.py --check-deps --check-role-maps`. Both gates must exit 0.

The negative control: a `- card:` line without the `(planned)` annotation whose file does not exist on disk MUST fire DEP-004. This is verified by the existing pytest fixtures `_check_deps_missing_first_batch_card_on_disk_rejected` and `_check_deps_missing_non_first_batch_card_on_disk_rejected` in `scripts/kb/tests/test_check_deps_primitives.py`.
