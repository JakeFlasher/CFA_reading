# Behavioral Finance Card Style Guide

Extends: ../_style_guide_common.md

This guide is the per-topic authoring standard for `.claude/knowledge/10_behavioral_finance/*.md`. Cross-cutting rules (rigor density, ASCII diagram complexity, citation density, prohibited patterns) live in the shared guide referenced above. This file carries 10-specific additions:

- the per-10 SOURCE-MARKER set `{ASSERTS, APPLIES, EXPLAINS, DOCUMENTS, PREDICTS}` (5 narrative-content markers) plus the explicit ban on math-flavored markers `{PROVES, DECOMPOSES, ESTABLISHES}` and ethics-normative markers `{REQUIRES, PROHIBITS, RECOMMENDS, PERMITS}`;
- the SYMBOLIC-FORMULAS-ONLY policy (behavioral content is overwhelmingly qualitative; the few formulas that appear — equilibrium identities, model definitions — must be symbolic, never numerically evaluated) per Critical Rule 1 in `CLAUDE.md`;
- the PROHIBITED-PATTERNS list specific to behavioral finance (concrete bias magnitudes, specific anomaly excess-return percentages, calibrated diagnostic-expectations parameters, named-investor numerical examples, dated crisis loss attributions);
- the SOURCE-ROLE-POLICY governing which 10 cards may use which primary anchor (per the tetra-anchor design: `primary-shleifer` for Shleifer 2000 noise-trader / limits-of-arbitrage theory, `primary-gennaioli-shleifer` for Gennaioli + Shleifer 2018 diagnostic-expectations + credit-cycle dynamics, `primary-cfa` and `primary-cfa-notes` for defensive admission only; `primary-hart-mascolell` excluded globally per CITE-009 because Hart+Mas-Colell is matrix-supporting-only);
- the BOUNDARY-DISCIPLINE specifying which content belongs in 10 vs adjacent existing subcorpora (existing-02 / existing-05 / existing-09 / existing-11 / existing-17);
- the DIAGRAM-INTERPRETATION rules (behavioral-bias-taxonomy shows categorization topology not specific bias magnitudes; arbitrage-activation-gate shows decision-flow not specific friction values; sentiment-vs-fundamentals shows divergence direction not specific price gaps; credit-cycle-feedback shows loop polarity not specific leverage levels; investor-clientele-tiers shows segmentation structure not specific clientele weights);
- positive / negative exemplars (populated as cards land and per-batch Codex calibration completes).

## Topic-specific additions

### SOURCE-MARKER set (5 narrative-content markers)

Behavioral-finance cards are interpretive / descriptive / case-study-driven. Their `**MARKER:**` source citations belong to a narrative-content family rather than the math-flavored or ethics-normative families used in other subcorpora. The per-10 admissible source-marker set is exactly:

- **`**ASSERTS:**`** — the cited source makes a claim that the card paraphrases. Example: `**ASSERTS:** Shleifer (2000) Ch.2 pp.15-28: arbitrage capacity is bounded by the agency-cost wedge between fund managers and outside capital providers.`
- **`**APPLIES:**`** — the card applies a source's framework to a specific instance or category. Example: `**APPLIES:** Gennaioli + Shleifer (2018) Ch.5 pp.85-103: the diagnostic-expectations model applies to credit-cycle belief revision after a fundamental shock.`
- **`**EXPLAINS:**`** — the card paraphrases the source's mechanism for an observed phenomenon. Example: `**EXPLAINS:** Shleifer (2000) Ch.5 pp.65-82: noise-trader risk creates a wedge between price and fundamental value because rational arbitrageurs hold bounded horizons and cannot guarantee convergence.`
- **`**DOCUMENTS:**`** — the card paraphrases the source's empirical or historical documentation. Example: `**DOCUMENTS:** Gennaioli + Shleifer (2018) Ch.7 pp.145-162: pre-2008 mortgage-credit expansion documented as a diagnostic-expectations-driven belief-reinforcement cycle.`
- **`**PREDICTS:**`** — the card paraphrases the source's directional prediction (sign of effect, not magnitude). Example: `**PREDICTS:** Shleifer (2000) Ch.7 pp.118-135: the momentum-anomaly literature predicts positive return continuation over 3-12 month horizons in cross-sectional momentum portfolios.`

**Banned source markers** (per the plan's per-10 source-marker calibration):

- **Math-flavored** (`**PROVES:**`, `**DECOMPOSES:**`, `**ESTABLISHES:**`) — used in 01 / 02 / 06 / 07 / 09 for derivations and decompositions. Behavioral content does not typically reduce to a closed-form derivation; using a math-flavored marker on a behavioral card mis-frames the citation. The per-10 style-guide enforcement (manual at Codex per-batch calibration) rejects these.
- **Ethics-normative** (`**REQUIRES:**`, `**PROHIBITS:**`, `**RECOMMENDS:**`, `**PERMITS:**`) — used in 17 for Standards / Code / GIPS doctrine that prescribes professional behavior. Behavioral content describes observed deviations from rationality and does NOT prescribe normative conduct rules; using an ethics-normative marker on a behavioral card mis-frames the citation. The per-10 style-guide enforcement rejects these.

Rule ID: RULE-10-SOURCE-MARKER-SET

### SYMBOLIC-FORMULAS-ONLY policy

Behavioral-finance content is predominantly qualitative. The few symbolic formulas that may appear (and are encouraged where the source provides them) include:

- The diagnostic-expectations weight `D = E[θ | x] · f(x|θ)/f(x|θ_normal)` (Gennaioli + Shleifer 2018 Ch.3 — the diagnostic-expectations operator that overweights states with rising likelihood ratios).
- The limits-of-arbitrage convergence condition `|P(t) − V(t)| ≤ K · (1/H)` where `H` is the arbitrageur's bounded horizon and `K` reflects noise-trader-risk variance (Shleifer 2000 Ch.5 — bounded-deviation arbitrage equilibrium).
- The two-model mispricing decomposition `P(t) = w · P_sentiment(t) + (1 − w) · V_fundamental(t)` where `w` is the clientele-weighted noise-trader share (Shleifer 2000 Ch.4 — clientele-weighted price formation).
- The credit-cycle feedback identity `dB/dt = α · (B − B^*) + β · dP/dt` where `B` is belief, `B^*` is the rational-expectations benchmark, `P` is the asset price, and the second term encodes price-driven belief reinforcement (Gennaioli + Shleifer 2018 Ch.6 — belief-revision dynamics under diagnostic expectations).

Plug-and-chug arithmetic is forbidden per the shared guide's PROHIBITED-PATTERNS section and Critical Rule 1 in `CLAUDE.md`. The per-10 style guide specifies the prohibited patterns concretely below.

Rule ID: RULE-10-SYMBOLIC-FORMULAS

### PROHIBITED-PATTERNS list

10 cards MUST NOT contain any of the following patterns. Each pattern is rejected by NUM-001 / NUM-002 (when arithmetic is detected) or by manual Codex review at per-batch calibration / final cross-vertical review.

- **Concrete bias magnitudes.** "Overconfidence inflates expected portfolio Sharpe by `0.4` units across the typical retail-investor sample." Symbolic statement that "overconfidence biases expected-Sharpe estimates upward" yes; numeric inflation magnitudes no.
- **Specific anomaly excess-return percentages.** "Value-anomaly premium = `4.8%` annualized across CRSP universe 1963-2024." Symbolic statement that "the value anomaly documents a positive cross-sectional excess return" yes; numeric percentage values no.
- **Calibrated diagnostic-expectations parameters.** "The diagnostic-expectations operator with calibrated `θ = 0.9` over-weights tail states by a factor of `1.6×` in the Gennaioli-Shleifer calibrated sample." Symbolic operator definition yes; numeric calibrated parameters no.
- **Named-investor numerical examples.** "Soros' 1992 GBP short returned `$1.1B`; Buffett's 2008 BAC convertible-preferred deal returned `19% IRR`." Symbolic narrative framing of these episodes as illustrative case studies yes; numeric P&L attribution no.
- **Dated crisis loss attributions.** "2008 financial crisis total US household-wealth loss = `$11T`; LTCM 1998 loss = `$4.6B`." Symbolic narrative framing yes; numeric loss-magnitude attributions no.
- **Behavioral-fund performance numeric examples.** "Behavioral-bias-aware fund X returned `12.4%` annualized over decade Y vs benchmark `8.7%`." Symbolic statement that "behavioral-bias-aware strategies have been documented to outperform benchmarks in certain horizons" yes; numeric performance comparison no.

Rule ID: RULE-10-PROHIBITED-PATTERNS

### SOURCE-ROLE-POLICY

Per the behavioral-finance tetra-anchor design, 10 cards admit exactly the per-10 FM006 vocabulary `{primary-shleifer, primary-gennaioli-shleifer, primary-cfa, primary-cfa-notes}` declared in `_source_role_map.md`. `supporting-only` is NOT admitted (FRA-pattern parity matching the per-03 / per-02 / per-11 vocabulary exclusion).

Per-card stance assignment is binding: a card declaring `Source Stance: primary-shleifer` MUST cite `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf` in `Primary raw source:`; a card declaring `Source Stance: primary-gennaioli-shleifer` MUST cite `10_Behavioral_Finance/Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf`; a card declaring `Source Stance: primary-cfa` MUST cite the CFA L1 combined PDF with a `Vol.<N>/pp.<P-Q>` qualifier; a card declaring `Source Stance: primary-cfa-notes` MUST cite `notes/CFA_note_2.ocr.pdf`. The per-10 FM006 branch in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` enforces both the vocabulary admission and the per-stance PDF `startswith` coupling (stricter than the per-mcneil substring containment, per the FM006-COUPLING diagnostic).

`primary-cfa` and `primary-cfa-notes` are **admit-only-defensive**: the OCR audit found zero anchorable behavioral chapters in `notes/CFA_note_2.ocr.pdf`, and no canonical CFA L1 behavioral Vol/Reading has been mapped. The slots are reserved for future-OCR-top-up or future-anchor-discovery cards. The behavioral-finance card slate authored at vertical opening anchors entirely on Shleifer 2000 + Gennaioli-Shleifer 2018.

Hart + Mas-Colell *Simple Adaptive Strategies / Regret Matching* is matrix-authorized for `02, 10`, but `primary-hart-mascolell` is explicitly EXCLUDED globally — the matrix row is `primary_or_supporting: supporting`, so admitting it as a primary stance anywhere would trip CITE-009. Hart+Mas-Colell appears ONLY in `Supporting sources:` on per-10 adaptive-strategies / regret-matching cards; the primary anchor on those cards is either Shleifer 2000 or Gennaioli + Shleifer 2018.

Per-card stance assignment is documented in `_source_role_map.md`'s per-card row table. Cards MUST match the role-map row's declared stance; deviations are caught by SCOPE-001/002/003 symmetry and manual review at per-batch calibration.

Rule ID: RULE-10-SOURCE-ROLE-POLICY

### BOUNDARY-DISCIPLINE

10 cards live in behavioral-finance: documented deviations from rational-expectations equilibrium, the cognitive / framing / emotional sources of those deviations, the institutional-channel conditions under which deviations propagate to price, the belief-driven crisis dynamics that follow. The following content belongs in adjacent subcorpora, NOT in 10:

- **02 Economics**: utility-theory derivation (expected-utility axiomatic foundation, Arrow-Pratt risk-aversion measures, Slutsky decomposition) and game-theoretic foundations (regret-matching algorithm formal definition, adaptive-strategies equilibrium concepts). 10 cards frame *deviations* from expected-utility (prospect theory, loss aversion) but anchor those deviations on Shleifer / Gennaioli-Shleifer rather than re-deriving from 02's micro-foundations. 10 cards may cite Hart+Mas-Colell in `Supporting sources:` to anchor the regret-matching reference, but the formal-derivation depth lives in 02's `ec-utility-and-choice-under-uncertainty.md`, `ec-consumer-preference-and-choice.md`, and adaptive-strategies cards.
- **05 Equity**: factor-based asset-pricing derivation (Fama-French construction, value/momentum/quality factor methodology, multi-factor cost-of-equity), valuation-multiples-style anomaly framing (anomaly excess returns attributed to factor exposures rather than to behavioral biases), equity-style classification. 10 cards may cross-link to 05's anomaly-style cards (`eq-anomalies-and-cross-sectional-pricing` if it exists, otherwise `pm-anomalies-and-cross-sectional-pricing` in 09) but MUST NOT re-derive factor construction or anomaly excess-return decomposition. 10 frames value/momentum/overreaction as behavioral-bias-driven; 05 / 09 frame the same anomalies as factor / efficient-markets-deviation.
- **09 Portfolio Management & Asset Pricing**: active-management manager-skill framing (`pm-active-management-and-alpha.md`), efficient-markets / anomalies under Pedersen-extension (`pm-efficient-markets-and-anomalies.md`, `pm-anomalies-and-cross-sectional-pricing.md`), the SDF / multifactor-asset-pricing framework (`pm-stochastic-discount-factor-intuition.md`, `pm-multifactor-asset-pricing-intuition.md`). 10 cards do NOT cover active-management manager-skill evaluation or SDF derivation; 10 frames mispricing as bias-driven rather than as systematic-risk-priced. The boundary against 09 is documented per-card in `_source_role_map.md` cross-vertical boundary notes.
- **11 Risk Management**: VaR / ES / coherent risk-measure axioms (`rm-risk-measure-axioms.md`, `rm-var-and-es-taxonomy.md`), portfolio-risk-aggregation machinery, sensitivity-vs-simulation classification. 10 cards may discuss biased risk perception (overconfidence inflating expected-Sharpe, neglected-tail-risk underpricing) but MUST NOT re-derive risk-measure axioms or risk-aggregation. The boundary against 11 is documented per-card; 11's `rm-loss-distribution-anatomy.md` and 10's `be-neglected-tail-risk.md` are complementary — 11 owns the distribution-shape machinery, 10 owns the behavioral-source-of-tail-neglect framing.
- **17 Cross-cutting Ethics + Professional Standards**: Code of Ethics, Standards I-VII, GIPS performance attribution, fiduciary duty. 10 cards do NOT cover ethics doctrine or fiduciary-duty rules. The line between "behavioral bias causes mispricing" (10) and "fiduciary obligation requires acting in client's best interest despite cognitive bias" (17) is hard — 10 cards stay in the descriptive / explanatory frame; ethics-normative framing belongs to 17 cards anchored on CFA L1 Vol.6 Readings 56-60.

Specific duplication-prohibited zones (enforcement at final cross-vertical Codex review):

- 10 cards MUST NOT duplicate 02's `ec-utility-and-choice-under-uncertainty.md` or `ec-consumer-preference-and-choice.md`. 10's behavioral-bias content frames deviations from these foundations; the formal-derivation depth remains in 02.
- 10 cards MUST NOT duplicate 09's `pm-active-management-and-alpha.md`, `pm-efficient-markets-and-anomalies.md`, or `pm-anomalies-and-cross-sectional-pricing.md`. 10's anomaly-framing cards (value, momentum, overreaction) frame the same anomalies under the behavioral-bias lens; the efficient-markets-deviation / factor-exposure framing remains in 09.
- 10 cards MUST NOT duplicate 11's `rm-loss-distribution-anatomy.md`, `rm-var-and-es-taxonomy.md`, or `rm-risk-measure-axioms.md`. 10's `be-neglected-tail-risk.md` frames the behavioral source of tail-risk neglect; the risk-measure / loss-distribution machinery remains in 11.

Rule ID: RULE-10-BOUNDARY-DISCIPLINE

### DIAGRAM-INTERPRETATION

Each of the 5 diagram primitives in `_diagram_primitives.md` carries an interpretation rule:

- **behavioral-bias-taxonomy**: shows the QUALITATIVE categorization of behavioral biases by cognitive source (heuristic-based, framing-based, emotional / social), with specific bias instances grouped under each category. The taxonomy nodes are labels (representativeness, anchoring, overconfidence, loss aversion, etc.), not numerical bias magnitudes. Cards using this primitive MUST NOT annotate specific bias-effect magnitudes or specific prevalence frequencies in named samples.
- **arbitrage-activation-gate**: shows the QUALITATIVE decision-tree logic for limits-of-arbitrage activation (mispricing identifiable → convergence horizon bounded → capital constraints OK → trading frictions below profit). Each gate is binary (Yes / No) with the No-branch labeled by the resulting friction category (fundamental risk / noise-trader risk / agency cost / transaction cost). Cards using this primitive MUST NOT annotate specific friction-cost magnitudes or specific time-horizon bounds.
- **sentiment-vs-fundamentals**: shows the QUALITATIVE divergence between a sentiment-driven price path `P(t)` and a stable fundamental anchor `V`, with the divergence opening before convergence at an indefinite horizon. Axes are `time t` (horizontal) and `price P` (vertical) symbolically. Cards using this primitive MUST NOT annotate specific price gaps (P − V), specific divergence durations, or specific horizon dates.
- **credit-cycle-feedback**: shows the QUALITATIVE four-stage belief-driven credit-cycle feedback loop (belief revision → credit expansion → asset-price rise → belief reinforcement) plus the tail-risk-neglect trigger that breaks the loop. Stages are labeled with bracketed step numbers ([1]..[4]), not by concrete leverage / spread / loan-to-value values. Cards using this primitive MUST NOT annotate specific leverage ratios, specific credit-spread compression magnitudes, or specific dated cycle episodes.
- **investor-clientele-tiers**: shows the QUALITATIVE table-driven segmentation of investor types (noise traders / arbitrageurs / fundamental holders) by horizon, risk tolerance, capital constraint, and price-formation role. Cells contain QUALITATIVE descriptors (Short / Medium / Long for horizon; Distorting / Restoring / Anchoring for price role), not numerical clientele weights or specific horizon-in-years magnitudes. Cards using this primitive MUST NOT annotate specific clientele-share percentages or specific tier-specific return / drawdown magnitudes.

Rule ID: RULE-10-DIAGRAM-INTERPRETATION
