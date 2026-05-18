# Subcorpus 09 — Portfolio Management & Asset Pricing Dependency Order

This file orders subcorpus-09 cards by prerequisite. The skeleton was
authored as a planning artifact in Round 3 (AC-36); cards land in
batches under AC-39 (first batch + Codex calibration), AC-41 (CFA-core
remaining batches), and AC-42 (Cochrane / Pedersen extension batch).

The linter's `--check-deps` mode reads `- card: <name>.md` lines to
build the prerequisite DAG and `- prerequisite: <name>.md` lines to
record edges. The DAG is acyclic; every prerequisite resolves to
another previously-declared 09 card or `none`. Per-batch handling:

- **First batch (7 cards)** is declared in graph syntax (`- card:` /
  `- prerequisite:`) and the cards are deliverable-ready on disk
  (AC-39 closure, Round 4). The linter exercises DEP-003 first-batch
  closure on this set.
- **Second batch (6 cards)** and **third batch (6 cards)** are also
  declared in graph syntax following AC-41 closure (Round 5); the
  cards are deliverable-ready on disk. Together with the first batch
  they form the 19-card CFA-core surface.
- **Fourth batch (5 extension cards)** is also declared in graph
  syntax following AC-42 closure (Round 5 stretch); the cards are
  deliverable-ready on disk. The 24-card target (DEC-15) is fully
  on-disk in graph syntax.

The target card count is 24 (DEC-15) split as 19 CFA-core cards plus 5
extension cards. Lower-band fallback at 22 cards drops two third-batch
cards if first-batch Codex calibration recommends consolidation.

Boundary discipline (see `_source_role_map.md` for the full deferral
matrix): equity-factor implementation defers to future-05; CDS / CVA /
XVA references defer to existing 06 (cite `fi-*` cards); Greeks /
volatility references defer to existing 07 (cite `deriv-*` cards);
hybrid-security references defer to existing 08 (cite `cb-*` cards);
generic VaR / stress / risk metrics defer to 11_risk_management (closed v11); private-wealth
and institutional IPS detail defers to future-13; performance
attribution and GIPS defer to future-15.

## Planned topic flow

The 24-card target unfolds in four planned batches. Each batch builds
on the prior; the topology mirrors the proven 06 / 07 / 08
sequencing (anatomy roots first, then process / measurement, then
extension).

### First batch (Round 4 — return / risk fundamentals + CAPM + SML)

7 dependency-clean cards anchored on CFA L1 Vol.6 R48 / R49 / R50.
Every prerequisite is either `none` or a card within the first batch
(DEP-003 first-batch closure).

- card: `pm-portfolio-perspective.md`
  - prerequisite: none
- card: `pm-return-and-risk-fundamentals.md`
  - prerequisite: none
- card: `pm-diversification-and-correlation.md`
  - prerequisite: `pm-return-and-risk-fundamentals.md`
- card: `pm-efficient-frontier.md`
  - prerequisite: `pm-diversification-and-correlation.md`
  - prerequisite: `pm-return-and-risk-fundamentals.md`
- card: `pm-capital-market-line.md`
  - prerequisite: `pm-efficient-frontier.md`
- card: `pm-capm-and-sml.md`
  - prerequisite: `pm-capital-market-line.md`
  - prerequisite: `pm-return-and-risk-fundamentals.md`
- card: `pm-beta-and-factor-exposure.md`
  - prerequisite: `pm-capm-and-sml.md`

## Planned remaining batches

Batches 2-4 are described in prose at AC-36 closure (Round 3) and
acquire `- card:` graph syntax when their cards are authored. Each
entry documents the planned filename, primary anchor, and prerequisite
intent.

### Second batch (Round 5 — process side: IPS, allocation, performance, market efficiency)

6 cards built on first-batch foundations. CFA Vol.6 R48 (active vs
passive, market efficiency) and R51 (IPS, allocation, rebalancing) are
the primary anchors. Authored at AC-41 closure.

- card: `pm-investment-policy-statement.md`
  - prerequisite: `pm-portfolio-perspective.md`
- card: `pm-allocation-process.md`
  - prerequisite: `pm-investment-policy-statement.md`
  - prerequisite: `pm-efficient-frontier.md`
- card: `pm-rebalancing-mechanics.md`
  - prerequisite: `pm-allocation-process.md`
- card: `pm-performance-ratios-definitions.md`
  - prerequisite: `pm-capm-and-sml.md`
  - prerequisite: `pm-return-and-risk-fundamentals.md`
- card: `pm-active-vs-passive-decision.md`
  - prerequisite: `pm-portfolio-perspective.md`
  - prerequisite: `pm-capm-and-sml.md`
- card: `pm-market-efficiency-core.md`
  - prerequisite: `pm-portfolio-perspective.md`

### Third batch (Round 5 — measurement and exposure deepening)

6 cards extending the measurement and exposure vocabulary while
staying within CFA Vol.6 anchoring. Authored at AC-41 closure.

- card: `pm-factor-models-intuition.md`
  - prerequisite: `pm-beta-and-factor-exposure.md`
- card: `pm-systematic-vs-idiosyncratic-risk.md`
  - prerequisite: `pm-beta-and-factor-exposure.md`
  - prerequisite: `pm-diversification-and-correlation.md`
- card: `pm-tracking-error-and-active-risk.md`
  - prerequisite: `pm-active-vs-passive-decision.md`
  - prerequisite: `pm-performance-ratios-definitions.md`
- card: `pm-risk-tolerance-and-objectives.md`
  - prerequisite: `pm-investment-policy-statement.md`
- card: `pm-portfolio-constraints.md`
  - prerequisite: `pm-investment-policy-statement.md`
- card: `pm-investor-types.md`
  - prerequisite: `pm-portfolio-perspective.md`

### Fourth batch (Round 5 — extension cards on Cochrane and Pedersen)

5 extension cards declaring `CFA Relevance: extension`. Cochrane is
the asset-pricing-theory anchor (multifactor pricing, SDF intuition);
Pedersen is the active-management / efficient-markets anchor.
Authored at AC-42 closure (Round 5 stretch).

- card: `pm-multifactor-asset-pricing-intuition.md`
  - prerequisite: `pm-factor-models-intuition.md`
  - prerequisite: `pm-capm-and-sml.md`
- card: `pm-stochastic-discount-factor-intuition.md`
  - prerequisite: `pm-capm-and-sml.md`
- card: `pm-efficient-markets-and-anomalies.md`
  - prerequisite: `pm-market-efficiency-core.md`
- card: `pm-active-management-and-alpha.md`
  - prerequisite: `pm-active-vs-passive-decision.md`
- card: `pm-anomalies-and-cross-sectional-pricing.md`
  - prerequisite: `pm-efficient-markets-and-anomalies.md`
  - prerequisite: `pm-factor-models-intuition.md`

## Sequencing notes

- The first-batch declaration order is topological: roots
  (`pm-portfolio-perspective`, `pm-return-and-risk-fundamentals`)
  before nodes that depend on them. `pm-diversification-and-correlation`
  derives risk-decomposition geometry from return / risk fundamentals;
  `pm-efficient-frontier` requires the diversification / correlation
  geometry; `pm-capital-market-line` requires the efficient frontier;
  `pm-capm-and-sml` requires the CML; `pm-beta-and-factor-exposure`
  requires CAPM and SML.
- The four-batch topology mirrors 06 (4 batches across 22 cards),
  07 (4 batches across 20 cards), and 08 (4 batches across 24 cards).
  09's 24-card target with 7 + 6 + 6 + 5 distribution lands within
  the established band.
- DEC-7 split-pressure threshold is 28 cards; the planned 24 cards
  remain comfortably below the threshold. No subcorpus split is
  required.
- Lower-band fallback at 22 cards: if first-batch Codex calibration
  recommends consolidation, drop `pm-investor-types.md` and
  `pm-tracking-error-and-active-risk.md` from the third batch (these
  two have the most reasonable consolidation candidates because their
  topical scope can be folded into `pm-portfolio-constraints.md` and
  `pm-active-vs-passive-decision.md` respectively).

## Cross-subcorpus boundary touchpoints

These are reference-only deferrals; no 09 card duplicates content
that lives in another subcorpus. The mapping is enforced by the
specialty SKILL (AC-44) and by per-card `Repo touchpoints:` /
`Out of scope:` declarations.

- **Equity-factor implementation → future-05.** 09 covers
  factor-exposure intuition (`pm-beta-and-factor-exposure.md`) and
  multifactor-pricing theory (`pm-multifactor-asset-pricing-intuition.md`)
  but not security-level factor-model construction (Fama-French
  regression, value / momentum / quality scoring at the security
  level) — that is equity-vertical work.
- **CDS / CVA / XVA → existing 06.** When a 09 card needs counterparty
  or credit-derivative content, link to `fi-cds-basics.md`,
  `fi-counterparty-risk-cva.md`, `fi-credit-spread-machinery.md`
  rather than duplicating.
- **Greeks / volatility / Monte Carlo → existing 07.** When a 09 card
  needs option-Greeks, vol-surface, or simulation content, link to
  `deriv-greeks-overview.md`, `deriv-vol-surface-anatomy.md`,
  `deriv-monte-carlo-pricing.md` rather than duplicating.
- **Hybrid securities → existing 08.** When a 09 card discusses
  convertible bonds at allocation level, link to
  `cb-payoff-decomposition-bond-plus-call.md`,
  `cb-investor-clientele.md`, `cb-issuer-motives.md` rather than
  duplicating.
- **VaR / stress / generic risk metrics → 11_risk_management (closed v11).** 09's
  `pm-tracking-error-and-active-risk.md` and
  `pm-systematic-vs-idiosyncratic-risk.md` cover only the L1-process
  vocabulary needed for portfolio-management framing.
- **Private-wealth / institutional IPS detail → future-13.** 09's
  `pm-investment-policy-statement.md`, `pm-portfolio-constraints.md`,
  `pm-risk-tolerance-and-objectives.md`, and `pm-investor-types.md`
  cover only the L1-process content (purpose, objectives, the five
  constraint families, retail / institutional spectrum).
- **Performance attribution / GIPS → future-15.** 09's
  `pm-performance-ratios-definitions.md` covers Sharpe / Treynor /
  Information Ratio definitions only (per DEC-19); attribution and
  GIPS framework belong to future-15.
- **Quantitative methods (return mathematics) → future-01.** 09 cards
  may use return-and-risk vocabulary at L1 depth; deeper sample-stat
  treatment (variance estimators, bias / consistency, hypothesis
  testing) belongs in future-01 quantitative methods.

## Acceptance reference

This skeleton satisfies AC-36 / AC-41 / AC-42 positive tests:

- 22-24 card slots declared (24 here, mid-band per DEC-15); all 24
  in graph syntax (first / second / third batches + extension
  batch).
- Acyclic; every prerequisite in the graph resolves to another graph
  node or `none`.
- First-batch (7 cards) is closure-clean: every prerequisite is
  `none` or another first-batch member (DEP-003 contract).
- Second / third batches (12 cards) declare prerequisites that
  resolve only to first-batch nodes or to other already-declared
  second / third-batch nodes; no forward references to the extension
  batch.
- Extension batch (5 cards) declares prerequisites that resolve to
  CFA-core cards (batches 1-3) or to other already-declared
  extension cards.
- Boundary-notes section explicitly defers equity-factor implementation
  to 05, VaR / stress to 11, wealth IPS detail to 13, attribution /
  GIPS to 15, plus the existing-vertical deferrals to 06 / 07 / 08.

The corresponding negative tests are exercised at lint time:

- A first-batch card whose prerequisite is not in first batch fires
  DEP-003.
- A cycle in the DAG fires DEP-001.
- A declared card without a corresponding file on disk fires DEP-004
  (currently clean: all 24 cards exist on disk as deliverable-ready).
- An on-disk 09 card not declared in this graph fires DEP-005 (added
  by Round 20 of v2 per BL-20260504-marker-resolution-check).
