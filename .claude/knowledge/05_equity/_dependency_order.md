# Subcorpus 05 — Equity Dependency Order

This file orders subcorpus-05 cards by prerequisite. The skeleton is
authored as a planning artifact in Round 2 (AC-52); cards land in
batches under AC-56 (first batch + Codex calibration), AC-58 (CFA-core
remaining batches), and AC-59 (Damodaran-extension factor batch).

The linter's `--check-deps` mode reads `- card: <name>.md` lines to
build the prerequisite DAG and `- prerequisite: <name>.md` lines to
record edges. Per Round 14 of `BL-20260504-marker-resolution-check`,
DEP-004 is ungated: every `- card:` declaration must correspond to a
file on disk. Per Round 20 of the same lesson, DEP-005 is symmetric:
every on-disk `eq-*.md` card must be declared in this graph.

Round 3 [v4] of the M1 planning skeleton introduces a **`(planned)`
annotation** on `- card:` lines so the AC-52 graph contract can be
satisfied before any `eq-*.md` card exists on disk. The annotation
exempts a card from DEP-004 (declared-but-not-on-disk) specifically;
DEP-001 (cycle), DEP-002 (prereq-resolves-to-graph-node), DEP-003
(first-batch closure), and DEP-005 (on-disk-but-not-declared) all
still apply universally. Once a card lands on disk in M2, the round
that adds the file removes the `(planned)` annotation in lockstep,
and DEP-004 immediately catches drift if the file is missing or
renamed.

The annotation is parsed by `scripts/kb/lint_cards.py:check_deps`
(Round-3 extension) and is documented in
`BL-20260504-marker-resolution-check` as the Round-25 generalization
of the "controlled exemption with reversion path" pattern. Authors
adding a `eq-*.md` file MUST remove the `(planned)` annotation for
that card in the same commit.

The target card count is 24 (DEC-15) split as 19 CFA-core cards plus 5
extension cards. Lower-band fallback at 22 cards drops two cards
(`eq-equity-risk-premium-intuition` from Batch 1 and one of
`eq-share-count-and-per-share-effects.md` /
`eq-private-vs-public-equity-valuation-l1.md` from Batch 3) plus the
optional 5th extension card (`eq-industry-and-sector-factor-models.md`)
if first-batch Codex calibration recommends consolidation.

## Planned topic flow

The 24-card target unfolds in four planned batches. Each batch builds
on the prior; the topology mirrors the proven 06 / 07 / 08 / 09
sequencing (foundations roots first, then methodology / measurement,
then Damodaran-extension factor implementation).

### First batch (Round 5 — valuation foundations: intrinsic value, DDM, risk, multiples)

7 dependency-clean cards anchored on Damodaran Ch.1-2 (Introduction +
Approaches), Ch.4 (Risk), Ch.7 (Riskless Rates + Equity Risk Premium),
Ch.8 (Cost of Equity), Ch.11 + Ch.14 (Growth + DDM), Ch.17-19
(Relative Valuation + P/E + P/B). Every prerequisite is either `none`
or a card within the first batch (DEP-003 first-batch closure).

- card: `eq-intrinsic-value.md`
  - prerequisite: none
- card: `eq-discount-rate-and-required-return-foundations.md`
  - prerequisite: none
- card: `eq-equity-risk-premium-intuition.md`
  - prerequisite: `eq-discount-rate-and-required-return-foundations.md`
- card: `eq-dividend-discount-models.md`
  - prerequisite: `eq-intrinsic-value.md`
  - prerequisite: `eq-discount-rate-and-required-return-foundations.md`
- card: `eq-payout-policy-and-growth.md`
  - prerequisite: `eq-dividend-discount-models.md`
- card: `eq-pe-and-relative-valuation.md`
  - prerequisite: `eq-intrinsic-value.md`
- card: `eq-pb-and-multiples-taxonomy.md`
  - prerequisite: `eq-pe-and-relative-valuation.md`

### Second batch (Round 6 — valuation methodology: DCF, FCFE/FCFF, terminal value, comparables, SOTP, cyclicality)

6 cards built on first-batch foundations. Damodaran Ch.10 (Earnings
to Cash Flows), Ch.11 (Growth — including cyclicality), Ch.12
(Terminal Value), Ch.14-15 (Equity / Firm DCF), Ch.16 (Per-Share
Value), Ch.17-20 (Relative Valuation), Ch.22 (Money-Losing /
Cyclical Firms) are the primary anchors. Authored at AC-58 part 1
closure.

- card: `eq-dcf-mechanics.md`
  - prerequisite: `eq-dividend-discount-models.md`
  - prerequisite: `eq-discount-rate-and-required-return-foundations.md`
- card: `eq-fcfe-fcff-decomposition.md`
  - prerequisite: `eq-dcf-mechanics.md`
- card: `eq-terminal-value-and-sensitivity.md`
  - prerequisite: `eq-dcf-mechanics.md`
  - prerequisite: `eq-payout-policy-and-growth.md`
- card: `eq-comparable-company-analysis.md`
  - prerequisite: `eq-pe-and-relative-valuation.md`
  - prerequisite: `eq-pb-and-multiples-taxonomy.md`
- card: `eq-sum-of-parts-valuation.md`
  - prerequisite: `eq-dcf-mechanics.md`
  - prerequisite: `eq-comparable-company-analysis.md`
- card: `eq-cyclicality-and-cycle-adjustment.md`
  - prerequisite: `eq-fcfe-fcff-decomposition.md`
  - prerequisite: `eq-payout-policy-and-growth.md`

### Third batch (Round 6 — measurement and L1-process deepening)

6 cards extending the measurement and exposure vocabulary while
staying within Damodaran anchoring. Authored at AC-58 part 2 closure.

- card: `eq-implied-cost-of-capital-foundations.md`
  - prerequisite: `eq-dividend-discount-models.md`
  - prerequisite: `eq-dcf-mechanics.md`
- card: `eq-multiples-dispersion.md`
  - prerequisite: `eq-pb-and-multiples-taxonomy.md`
  - prerequisite: `eq-comparable-company-analysis.md`
- card: `eq-cross-sectional-multiples-distribution.md`
  - prerequisite: `eq-multiples-dispersion.md`
- card: `eq-equity-cost-of-capital-estimation.md`
  - prerequisite: `eq-discount-rate-and-required-return-foundations.md`
- card: `eq-private-vs-public-equity-valuation-l1.md`
  - prerequisite: `eq-dcf-mechanics.md`
  - prerequisite: `eq-comparable-company-analysis.md`
- card: `eq-share-count-and-per-share-effects.md`
  - prerequisite: `eq-dividend-discount-models.md`
  - prerequisite: `eq-fcfe-fcff-decomposition.md`

### Fourth batch (Round 7 — extension: security-level factor implementation)

5 extension cards declaring `CFA Relevance: extension` and
`Source Stance: primary-damodaran`. They specialize 09's
multifactor pricing extension into security-level Fama-French /
value+momentum / quality+low-vol scoring; reverse-DCF for
market-implied k; and industry/sector factor models. Per DEC-1, all
cards stay at signals + ranking + scoring intuition depth;
Fama-MacBeth regression / continuous-time econometrics defer to
future-01. Authored at AC-59 closure.

- card: `eq-fama-french-construction-at-security-level.md`
  - prerequisite: `eq-discount-rate-and-required-return-foundations.md`
  - prerequisite: `eq-pb-and-multiples-taxonomy.md`
- card: `eq-value-and-momentum-factor-scoring.md`
  - prerequisite: `eq-pe-and-relative-valuation.md`
  - prerequisite: `eq-pb-and-multiples-taxonomy.md`
  - prerequisite: `eq-fama-french-construction-at-security-level.md`
- card: `eq-quality-and-low-vol-factor-scoring.md`
  - prerequisite: `eq-equity-cost-of-capital-estimation.md`
  - prerequisite: `eq-fama-french-construction-at-security-level.md`
- card: `eq-implied-cost-of-capital-from-market-prices.md`
  - prerequisite: `eq-implied-cost-of-capital-foundations.md`
- card: `eq-industry-and-sector-factor-models.md`
  - prerequisite: `eq-multiples-dispersion.md`
  - prerequisite: `eq-fama-french-construction-at-security-level.md`

## Sequencing notes

- The first-batch declaration order is topological: roots
  (`eq-intrinsic-value`, `eq-discount-rate-and-required-return-foundations`)
  before nodes that depend on them. `eq-equity-risk-premium-intuition`
  depends on the discount-rate foundation; `eq-dividend-discount-models`
  depends on intrinsic-value + discount-rate; `eq-payout-policy-and-growth`
  depends on DDM; `eq-pe-and-relative-valuation` depends on
  intrinsic-value; `eq-pb-and-multiples-taxonomy` depends on P/E and
  relative-valuation foundation. Every first-batch prerequisite resolves
  to `none` or another first-batch member (DEP-003 closure).
- The four-batch topology mirrors 06 (4 batches across 22 cards),
  07 (4 batches across 20 cards), 08 (4 batches across 24 cards), and
  09 (4 batches across 24 cards). 05's 24-card target with 7 + 6 + 6 + 5
  distribution lands within the established band.
- DEC-7 split-pressure threshold is 28 cards; the planned 24 cards
  remain comfortably below the threshold. No subcorpus split is
  required.
- Lower-band fallback at 22 cards: if first-batch Codex calibration
  recommends consolidation, drop `eq-equity-risk-premium-intuition.md`
  from Batch 1 (its content folds into
  `eq-discount-rate-and-required-return-foundations.md`), one of
  `eq-share-count-and-per-share-effects.md` /
  `eq-private-vs-public-equity-valuation-l1.md` from Batch 3
  (whichever Codex calibration prefers), and the optional 5th
  extension card `eq-industry-and-sector-factor-models.md` from
  Batch 4.

## Cross-subcorpus boundary touchpoints

These are reference-only deferrals; no 05 card duplicates content
that lives in another subcorpus. The mapping is enforced by the
specialty SKILL (AC-61) and by per-card `Repo touchpoints:` /
`Out of scope:` declarations.

- **Multifactor-pricing intuition + CAPM/SML → existing 09.** When a 05
  card needs the asset-pricing-theory framing for multifactor pricing
  (Cochrane SDF, FF as APT special case) or CAPM/SML derivation, link
  to `pm-multifactor-asset-pricing-intuition.md`,
  `pm-anomalies-and-cross-sectional-pricing.md`,
  `pm-factor-models-intuition.md`, `pm-beta-and-factor-exposure.md`,
  `pm-capm-and-sml.md` rather than re-deriving. 05 covers the
  security-level implementation; 09 covers the theory.
- **M&A / spinoffs / LBOs / dividend-policy depth / buyback mechanics
  → future-04 (Corporate Finance).** Damodaran Ch.25 (Acquisitions and
  Takeovers) is referenced for boundary discipline only; no 05 card
  anchors there. `eq-payout-policy-and-growth.md` and
  `eq-share-count-and-per-share-effects.md` use the topics as
  valuation INPUTS only — the depth content is future-04 work.
- **Behavioral overlays → future-10 (Behavioral Finance).** Damodaran
  Ch.6 (Market Efficiency) discusses anomalies; the behavioral-causes
  framing is future-10's territory. 05 cards cite empirical anomaly
  evidence at intuition depth without behavioral causation depth.
- **Portfolio risk decomposition / sector exposure budgeting / stress /
  VaR / risk reporting → 11_risk_management (closed v11) (Risk Management).** 05 covers
  ONLY security-level industry/sector classification (Ch.20-21) and
  factor construction (Ch.4 + Ch.6 + Ch.8); portfolio-level
  aggregation, stress testing, VaR, and risk reporting belong in 11.
- **Tax-arbitrage / equity-execution spreads → future-14 (Microstructure
  & Trading).** Damodaran does not cover execution / tax-arbitrage at
  the depth 14 will; 05 cites valuation-relevant tax effects only at
  the L1-process level (Ch.10 cash-flow tax adjustments).
- **Fama-MacBeth cross-sectional regression / continuous-time pricing
  / academic-depth factor construction → future-01 (Quantitative
  Methods).** Per DEC-1, the 05 extension cards stay at signals +
  ranking + scoring intuition depth; the regression-estimation and
  pricing-econometrics machinery is the legitimate boundary line. The
  factor topics themselves (Fama-French construction, value/momentum/
  quality/low-vol scoring) REMAIN IN SCOPE for 05 at intuition depth
  per AC-59 / AC-65 / AC-66.
- **Performance attribution / GIPS → future-15 (Performance &
  Attribution).** 05 cards cover security-level valuation only; the
  attribution / GIPS framework belongs to future-15.

## Acceptance reference

This artifact satisfies AC-52 positive tests via the Round-3 graph-
form encoding:

- 24 `- card: <name>.md (planned)` entries enumerated across Batch 1
  (7) + Batch 2 (6) + Batch 3 (6) + Batch 4 (5) (mid-band per
  DEC-15).
- Every prerequisite resolves to `none` or another card in this file
  (DEP-002 closure).
- First-batch (7 cards) prerequisites resolve to `none` or another
  first-batch member (DEP-003 closure).
- Boundary-notes section explicitly defers to existing 09 (multifactor
  intuition, CAPM/SML), future-04 (M&A / dividend-policy depth /
  buyback mechanics), future-10 (behavioral overlays), 11_risk_management (closed v11)
  (portfolio risk decomposition), future-14 (tax-arbitrage /
  execution), future-01 (Fama-MacBeth regression / continuous-time
  econometrics), future-15 (attribution / GIPS).
- `python3 scripts/kb/lint_cards.py --check-deps` exits 0; the
  `(planned)` marker exempts each declared 05 card from DEP-004 only;
  DEP-001/002/003/005 still apply universally.

The corresponding negative tests:

- A planted cycle inside the planned graph fires DEP-001 with exit 1.
- A graph entry with a `prerequisite:` pointing at a card that is not
  declared in this file (and is not `none`) fires DEP-002 with exit 1.
- A first-batch card whose prerequisite is not in the first batch
  fires DEP-003 with exit 1.
- A `- card:` line WITHOUT the `(planned)` marker whose file does not
  exist on disk still fires DEP-004 with exit 1 — the marker is the
  only mechanism that exempts DEP-004.
- A new on-disk `eq-*.md` card not declared in this graph fires
  DEP-005 with exit 1.
