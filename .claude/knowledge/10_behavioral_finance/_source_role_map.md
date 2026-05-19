# Per-10 Source-Role Map — Subcorpus 10 Behavioral Finance

## Status: Batch 0 Foundations populated (5 cards authored; Batch 1 + Batch 2 pending)

This file exists in skeleton form so the `_ROLE_MAP_ACTIVATED_SUBCORPORA` registry for `10_behavioral_finance` can activate without firing SCOPE-001. **Zero `be-*.md` rows** are mapped here yet — the per-card table below is intentionally empty pending behavioral-finance card authoring. As cards land, each card adds a new row to the per-card mapping table; the SCOPE-001 / SCOPE-002 / SCOPE-003 gates then enforce that the mapping stays one-to-one with the cards on disk.

## Per-10 Stance Vocabulary

Cards under `.claude/knowledge/10_behavioral_finance/` MUST declare `Source Stance:` from this 4-element set (per `_corpus_planning/08_subcorpus_10_stance_vocabulary.md`):

- `primary-shleifer` — card anchors on `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf` (Shleifer 2000 *Inefficient Markets*; matrix-recorded SHA `108518...`); the noise-trader / limits-of-arbitrage / sentiment-driven mispricing anchor for academic-theory cards; declared with `pp.<N-M>` citation form.
- `primary-gennaioli-shleifer` — card anchors on `10_Behavioral_Finance/Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf` (Gennaioli + Shleifer 2018 *A Crisis of Beliefs*; matrix-recorded SHA `fdcc6c...`); the diagnostic-expectations / belief-driven-crisis anchor for narrative-empirical crisis-postmortem cards; declared with `pp.<N-M>` citation form.
- `primary-cfa` — **admit-only-defensive**. Card anchors on the CFA L1 combined PDF (`CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf`) with the `Vol.<N>/pp.<P-Q>` citation form. No current `be-*.md` card declares this stance because no canonical behavioral-finance Vol/Reading has been mapped from the combined-PDF TOC; the slot is reserved for a future card that establishes a CFA-L1 behavioral-content anchor.
- `primary-cfa-notes` — **admit-only-defensive**. Card anchors on `notes/CFA_note_2.ocr.pdf`. The OCR audit (documented in the per-10 stance-vocabulary file under "OCR notes behavioral-content audit") found **zero anchorable behavioral chapters** in the OCR notes corpus; the slot is reserved for a future OCR top-up that surfaces behavioral pages OR an explicit ledger-row addition that maps a notes page span to subcorpus 10.

The per-10 FM006 branch in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` rejects all other values, including `supporting-only` (excluded for FRA-pattern parity with the per-03 / per-02 / per-11 vocabularies), legacy `{theoretical, practitioner, mixed}` (rejected globally under the closed-vertical stance policy), and every per-NN reservation from other closed verticals.

Defense-in-depth FM006-COUPLING: every admissible stance has a strict `startswith` coupling to its anchor PDF path (stricter than the per-mcneil substring containment used in other verticals). A stance / `Primary raw source` mismatch fires the `FM006-COUPLING` diagnostic naming both the expected PDF path and the actual `Primary raw source:` value.

## Supporting Sources

The Hart + Mas-Colell *Simple Adaptive Strategies / Regret Matching* PDF at `02_Economics/Hart_MasColell_Simple_Adaptive_Strategies_Regret_Matching.pdf` has matrix row `primary_or_supporting: supporting` with `subcorpora: 02, 10`. It MAY appear in `Supporting sources:` on future per-10 adaptive-strategies / regret-matching cards but MUST NOT appear in `Primary raw source:` (CITE-009 would reject the citation if it did; `primary-hart-mascolell` is not in the global enum).

## Per-Card Mapping Table

Each future `be-*.md` card added to `.claude/knowledge/10_behavioral_finance/` MUST register one row here. The SCOPE-001 / 002 / 003 gates enforce the one-to-one correspondence between this table and the on-disk card set:

- SCOPE-001 fires on (a) a card under `10_behavioral_finance/` that is not listed below OR (b) this file being missing entirely.
- SCOPE-002 fires on a row pointing to a non-existent card file.
- SCOPE-003 fires on duplicate rows for the same card.

| Card | Source Stance | Primary raw source | Supporting sources |
|------|----------------|--------------------|--------------------|
| `be-limits-of-arbitrage.md` | primary-shleifer | `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf` pp.89-111 (Ch.4 Professional Arbitrage — limits-of-arbitrage theory + four-condition activation gate; Ch.1 pp.1-27 EMH-critique setup) | — |
| `be-noise-trader-equilibrium.md` | primary-shleifer | `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf` pp.28-52 (Ch.2 Noise Trader Risk in Financial Markets — noise-trader-risk equilibrium + clientele-weighted price formation) | `02_Economics/Hart_MasColell_Simple_Adaptive_Strategies_Regret_Matching.pdf` pp.5-30 (regret-matching foundation for clientele-weight dynamics) |
| `be-two-model-mispricing.md` | primary-shleifer | `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf` pp.112-153 (Ch.5 A Model of Investor Sentiment — representativeness-overreaction / conservatism-underreaction taxonomy via BSV / DHS models) | — |
| `be-regret-matching-foundations.md` | primary-shleifer | `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf` pp.112-153 (Ch.5 A Model of Investor Sentiment — adaptive-strategies bridge for clientele-segmentation framework) | `02_Economics/Hart_MasColell_Simple_Adaptive_Strategies_Regret_Matching.pdf` pp.5-50 (Hart+Mas-Colell regret-matching algorithm + correlated-equilibrium convergence) |
| `be-sentiment-vs-fundamentals.md` | primary-shleifer | `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf` pp.112-174 (Ch.5 + Ch.6 Positive Feedback Investment Strategies — divergence-and-convergence case studies + bounded-deviation envelope; Ch.3 pp.53-88 Closed End Fund Puzzle for the canonical sentiment-divergence example) | `02_Economics/Hart_MasColell_Simple_Adaptive_Strategies_Regret_Matching.pdf` pp.30-50 (regret-matching dynamics for path-dependent clientele-weight evolution) |

## Anchor Disambiguation Notes

When cards are authored, the per-card row should record both the stance and the specific page-span the card anchors on. Topic ownership per anchor:

- **Shleifer 2000 *Inefficient Markets*** (~225 pages): limits-of-arbitrage theory (Ch.1-2), two-model mispricing taxonomy (Ch.4), noise-trader equilibrium (Ch.5), value/momentum anomalies (Ch.6-7), sentiment-driven mispricing case studies (Ch.8-10).
- **Gennaioli + Shleifer 2018 *A Crisis of Beliefs*** (~265 pages): diagnostic-expectations model (Ch.3-5), belief-driven crisis dynamics (Ch.6-8), credit-cycle feedback loops (Ch.9-10), neglected-risk underpricing case studies (Ch.11-12).
- **Hart + Mas-Colell *Simple Adaptive Strategies*** (supporting only): regret-matching crowd behavior, game-theoretic foundations of adaptive strategies; cited only on per-10 adaptive-strategies cards that bridge behavioral assumptions to equilibrium-theory framing.

## Cross-Vertical Boundaries

Per the cross-vertical deferral discipline, the following boundaries apply when behavioral cards land:

- **vs subcorpus 09 (Portfolio Management and Asset Pricing)**: 09 owns the active-management / market-efficiency cross-section (`pm-active-management-alpha`, etc.). Per-10 behavioral cards may cross-link to 09 cards that already exist, but per-10 must NOT re-derive efficiency-frontier or factor-model content.
- **vs subcorpus 02 (Economics)**: 02 owns the utility-theory / expected-utility / Arrow-Pratt foundations. Per-10 behavioral cards frame deviations FROM expected-utility (prospect theory, loss aversion) but anchor those deviations on Shleifer / Gennaioli-Shleifer rather than re-deriving from 02's micro-foundations.
- **vs subcorpus 11 (Risk Management)**: 11 owns the risk-aggregation / VaR / ES machinery. Per-10 behavioral cards may discuss biased risk perception (overconfidence, narrative framing) but per-10 must NOT re-derive risk-measure axioms or risk-aggregation aggregation.
- **vs subcorpus 17 (Cross-Cutting / Ethics & Professional Standards)**: 17 owns CFA Standards / Code / GIPS doctrine. Per-10 behavioral cards may discuss biased decision-making but must NOT redefine fiduciary-duty rules or ethics-applicable doctrine.
