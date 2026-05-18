# Per-02 Source-Role Map — Subcorpus 02 Economics

## Per-02 Stance Vocabulary

Per the v10 plan FRA-mirror tri-anchor design, cards under `.claude/knowledge/02_economics/` MUST declare `Source Stance:` from this 4-element set:

- `primary-cfa` — card anchors on the CFA L1 combined PDF (Vol.2 economics readings R8-R14, plus Vol.1 economics-adjacent quant material when applicable)
- `primary-mwg` — card anchors on `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf`
- `primary-romer` — card anchors on `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf`
- `primary-cfa-notes` — card anchors on `notes/CFA_note_2.ocr.pdf` (specifically Chapters 9-10 spanning pp.90-99: currency/CIRP/PPP/Mundell-Fleming + MPK/production-function/Solow growth/convergence)

The per-02 FM006 branch in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py` rejects all other values, including `supporting-only` (excluded for FRA-pattern parity with the v5 per-03 vocabulary), legacy `{theoretical, practitioner, mixed}` (admissible globally for 06/07/08), `{primary-cochrane, primary-pedersen}` (admissible globally for 09), `primary-damodaran` (admissible globally for 05), `primary-penman` (admissible globally for 03), and all per-06/07/08 anchor stances. Defense-in-depth coupling: every `primary-mwg` card MUST cite `MWG_PDF` in its `Primary raw source:`; every `primary-romer` card MUST cite `ROMER_PDF`; every `primary-cfa` card MUST cite the CFA L1 combined PDF with a `Vol.<N>/pp.<P-Q>` span; every `primary-cfa-notes` card MUST cite `notes/CFA_note_2.ocr.pdf`.

The supporting sources (Cochrane FTPL, MWG GE+Game-Theory compilation, Hart+MasColell adaptive-strategies) are matrix-`supporting`, so cards in this vertical may cite them only in `Supporting sources:`, never as `Primary raw source:`. Upgrading any of these to `primary` for 02 is a future-plan scope expansion that requires a matrix-row role change followed by a per-02 vocabulary extension (out-of-scope for v10).

## CFA L1 Vol.2 Economics Reading-Table

Extracted via `pdftotext -layout -f 575 -l 1080 CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` (Vol.2 TOC + verified reading boundaries). All `pp.<N-M>` spans below are Vol.2 internal page numbers (the printed Vol.2 page number as it appears in the PDF, not the combined-PDF offset). The combined-PDF citation convention requires `Vol.2/pp.<N-M>` form per the matrix preamble AC-2.1.

| Study Session | Reading | Title | Vol.2 page span | LOS (approx) |
|---------------|---------|-------|------------------|--------------|
| 3 (Economics 1) | R8 | Topics in Demand and Supply Analysis | pp.3-61 | ~6 |
| 3 (Economics 1) | R9 | The Firm and Market Structures | pp.63-141 | ~7 |
| 3 (Economics 1) | R10 | Aggregate Output, Prices, and Economic Growth | pp.143-197 | ~9 |
| 3 (Economics 1) | R11 | Understanding Business Cycles | pp.199-241 | ~7 |
| 4 (Economics 2) | R12 | Monetary and Fiscal Policy | pp.243-341 | ~10 |
| 4 (Economics 2) | R13 | International Trade and Capital Flows | pp.343-441 | ~7 |
| 4 (Economics 2) | R14 | Currency Exchange Rates | pp.443-473 | ~7 |

**Total: 7 distinct CFA L1 econ readings, ~53 LOS.** (Matches the draft's "40-55 LOS" estimate.) Vol.1 also contains adjacency content (quant statistical concepts used by econometric reasoning), but Vol.1 econ-specific readings are absent — the CFA L1 2022 curriculum places all economics readings in Vol.2 under Study Sessions 3-4. Vol.1 is QM-only (R1-R7).

## MWG (Mas-Colell+Whinston+Green) Chapter Index

Extracted via `pdftotext -layout -f 1 -l 30 02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf`. Spans are MWG internal page numbers (the printed page number that appears in the PDF text layer). Chapters relevant to 02 cards:

| Chapter | Title | Page span | Role in 02 |
|---------|-------|-----------|------------|
| Ch.1 | Preference and Choice | pp.5-16 | Foundation for consumer-theory cards |
| Ch.2 | Consumer Choice | pp.17-39 | Foundation for `ec-consumer-utility-and-demand` |
| Ch.3 | Classical Demand Theory | pp.40-104 | Foundation for `ec-consumer-utility-and-demand` |
| Ch.4 | Aggregate Demand | pp.105-126 | Foundation for `ec-aggregate-demand-representative-consumer` |
| Ch.5 | Production | pp.127-166 | Foundation for `ec-production-functions-and-firm`, `ec-firm-profit-maximization`, `ec-rental-rate-of-capital-microeconomic-foundation` (bridge per resolved DEC-4) |
| Ch.6 | Choice Under Uncertainty | pp.167-216 | Foundation for `ec-utility-and-choice-under-uncertainty` + `ec-risk-aversion-utility-derivation` (both bridge cards per resolved DEC-4) |
| Ch.7-9 | Game Theory (Basic / Simultaneous / Dynamic) | pp.219-306 | Foundation for `ec-game-theory-and-strategic-equilibrium` (Batch 3 cross-cutting) |
| Ch.10 | Competitive Markets | pp.311-349 | Foundation for `ec-perfect-competition-equilibrium` |
| Ch.11 | Externalities and Public Goods | pp.350-382 | Foundation for `ec-externalities-and-public-goods` |
| Ch.12 | Market Power (Monopoly) | pp.383-435 | Foundation for `ec-monopoly-pricing` |
| Ch.16 | Equilibrium and Welfare Theorems | pp.545-577 | Foundation for `ec-welfare-theorems` |

## Romer (Advanced Macroeconomics 5ed) Chapter Index

Extracted via `pdftotext -layout -f 1 -l 30 02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf`. Spans are Romer internal page numbers. Chapters relevant to 02 cards:

| Chapter | Title | Page span | Role in 02 |
|---------|-------|-----------|------------|
| Ch.1 | The Solow Growth Model | pp.6-49 | Foundation for `ec-solow-growth-model` (subsumes notes Ch.10 Solow content) |
| Ch.2 | Infinite-Horizon and Overlapping-Generations / Ramsey-Cass-Koopmans | pp.50-98 | Foundation for `ec-ramsey-cass-koopmans-savings` |
| Ch.3 | Endogenous Growth | pp.99-149 | Foundation for `ec-endogenous-growth-and-convergence` |
| Ch.4 | Cross-Country Income Differences | pp.150-187 | Foundation for `ec-endogenous-growth-and-convergence` (subsumes notes Ch.10 convergence content) |
| Ch.5 | Real-Business-Cycle Theory | pp.188-237 | Foundation for `ec-real-business-cycle-theory` |
| Ch.6 | Nominal Rigidity | pp.238-294 | Foundation for `ec-nominal-rigidity-and-NK-monetary` |
| Ch.7 | Dynamic Stochastic General-Equilibrium Models | pp.295-367 | Foundation for `ec-nominal-rigidity-and-NK-monetary` (extension) |
| Ch.8 | Consumption | pp.368-419 | Foundation for `ec-permanent-income-consumption` |
| Ch.9 | Investment | pp.420-469 | Foundation for `ec-investment-cost-of-capital` |
| Ch.12 | Monetary Policy | pp.578-659 | Foundation for `ec-monetary-policy-and-inflation` |
| Ch.13 | Budget Deficits and Fiscal Policy | pp.660-708 | Foundation for `ec-fiscal-policy-and-budget-deficits` |

## Per-Card Row Table (29 planned `ec-*` cards across 4 dependency-clean batches)

The 29-card slate sits at the upper bound of the resolved DEC-5 range as extended by Codex Round-1 REQUIRED_CHANGE 1 (effective range 25-29; +1 from the R13 coverage card `ec-international-trade-and-capital-flows`). Final count may collapse 1-3 cards during M2 per-batch authoring if Codex calibration deems coverage too granular; AC-7 floor is 25, ceiling 29.

**Format note**: in the per-card table below, column 1 (Card) intentionally uses **bold-only** card names (no backticks) so the SCOPE-001/002/003 parser does NOT interpret these PLANNED card names as on-disk-card declarations during M1. As cards are authored in M2 (per-batch), the row's column-1 entry will be promoted to a backticked filename (e.g., `ec-consumer-preference-and-choice.md`) so SCOPE symmetry can validate the actual on-disk card against the role-map row. The supporting / anchor columns (paths in monospace) preserve backticks throughout since they are not card-name targets.

| Card | Stance | CFA Relevance | Primary anchor + span | Supporting anchors + spans | Coverage verdict | Reason |
|------|--------|---------------|------------------------|----------------------------|-------------------|--------|
| **Batch 0 — Micro Foundations (12 cards, primary-mwg)** | | | | | | |
| `ec-consumer-preference-and-choice.md` | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.5-16` | CFA L1 Vol.2/pp.3-30 (R8) for L1-depth bridge | sufficient | MWG Ch.1 builds the rationality + preference-relation foundation that demand curves inherit |
| `ec-consumer-utility-and-demand.md` | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.17-104` | CFA L1 Vol.2/pp.5-30 (R8 elasticity) | sufficient | MWG Ch.2-3 (Consumer Choice + Classical Demand Theory); utility maximization → Walrasian demand → comparative statics |
| `ec-utility-and-choice-under-uncertainty.md` (bridge per DEC-4) | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.167-182` | CFA L1 Vol.6/pp.96-150 (PM portfolio choice) for cross-link | sufficient | Bridge card per resolved DEC-4; vNM expected-utility foundation that underlies CAPM in 09 (without re-deriving CAPM here) |
| `ec-risk-aversion-utility-derivation.md` (bridge per DEC-4) | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.183-202` | — | sufficient | Bridge card per resolved DEC-4; Arrow-Pratt risk aversion + concave utility characterization; sets up SDF intuition in 09 |
| `ec-production-functions-and-firm.md` | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.127-148` | `notes/CFA_note_2.ocr.pdf pp.95-97` (MPK + production function) | sufficient (collapse notes Ch.10 MPK/production-function content here) | MWG Ch.5 production sets + cost minimization; notes Ch.10 MPK content collapses into this card's foundation section |
| `ec-firm-profit-maximization.md` | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.135-152` | CFA L1 Vol.2/pp.63-141 (R9) | sufficient | MWG Ch.5 firm objective; Hotelling's lemma; comparative statics of supply |
| `ec-rental-rate-of-capital-microeconomic-foundation.md` (bridge per DEC-4) | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.135-165` | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.420-440` (Romer Ch.9 supporting for depreciation-net convention per Codex Round-2 REQUIRED_CHANGE 1); `notes/CFA_note_2.ocr.pdf pp.95-96` (MPK = rental price) | sufficient | Bridge card per resolved DEC-4; rental rate of capital from production-theory first principles (microeconomic foundation explicitly distinct from 05 WACC mechanics and 09 portfolio-optimization derivation per AC-11 BOUNDARY-DISCIPLINE) |
| `ec-perfect-competition-equilibrium.md` | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.311-349` | CFA L1 Vol.2/pp.63-141 (R9) | sufficient | MWG Ch.10 partial equilibrium + welfare theorems for the perfectly competitive market |
| `ec-monopoly-pricing.md` | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.383-410` | CFA L1 Vol.2/pp.63-141 (R9 market structures) | sufficient | MWG Ch.12 uniform-pricing monopoly proper (MR=MC, Lerner index, DWL); price-discrimination taxonomy (MWG pp.420-435) is explicitly out of primary scope and only referenced in Escalate-to-Raw per Codex Round-2 REQUIRED_CHANGE 2 |
| `ec-externalities-and-public-goods.md` | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.350-382` | — | sufficient | MWG Ch.11 externalities + Pigovian taxation + free-rider problem |
| `ec-welfare-theorems.md` | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.545-577` | `02_Economics/MasColell_General_Equilibrium_and_Game_Theory.pdf` pp.50-100 | sufficient | MWG Ch.16 First + Second Welfare Theorems; Pareto efficiency characterization |
| `ec-aggregate-demand-representative-consumer.md` | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.105-126` | CFA L1 Vol.2/pp.143-197 (R10) | sufficient | MWG Ch.4 aggregation conditions; when does a representative consumer exist; bridge to macro AS-AD framework |
| **Batch 1 — Macro Foundations (9 cards, primary-romer)** | | | | | | |
| `ec-solow-growth-model.md` | primary-romer | extension | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.6-49` | `notes/CFA_note_2.ocr.pdf pp.97-98` (notes Solow content), CFA L1 Vol.2/pp.143-197 (R10 growth) | sufficient (collapse notes Ch.10 Solow content here) | Romer Ch.1 Solow growth model + balanced growth path + steady state; notes Ch.10 Solow content collapses here |
| `ec-ramsey-cass-koopmans-savings.md` | primary-romer | extension | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.50-75` | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf` pp.167-216 | sufficient | Romer Ch.2 Part A Ramsey-Cass-Koopmans optimal-savings problem + Euler equation (Part B / Diamond OLG explicitly out of scope per Codex Round-3 boundary tightening) |
| `ec-endogenous-growth-and-convergence.md` | primary-romer | extension | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.99-187` | `notes/CFA_note_2.ocr.pdf pp.98-99` (notes absolute/conditional convergence) | sufficient (collapse notes Ch.10 convergence content here) | Romer Ch.3-4 endogenous growth + convergence types (absolute vs conditional); notes convergence content collapses here |
| `ec-real-business-cycle-theory.md` | primary-romer | extension | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.188-237` | CFA L1 Vol.2/pp.199-241 (R11 business cycles) | sufficient | Romer Ch.5 RBC framework; productivity shocks as cycle driver; intertemporal labor substitution |
| `ec-nominal-rigidity-and-NK-monetary.md` | primary-romer | extension | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.238-367` | CFA L1 Vol.2/pp.243-341 (R12) | sufficient | Romer Ch.6-7 nominal rigidity + DSGE; sticky-price NK model; Phillips curve micro-foundation |
| `ec-permanent-income-consumption.md` | primary-romer | extension | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.368-419` | — | sufficient | Romer Ch.8 Permanent Income Hypothesis + Random Walk + Lifecycle / OLG consumption |
| `ec-investment-cost-of-capital.md` | primary-romer | extension | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.420-459` | — | sufficient | Romer Ch.9 investment with adjustment costs + Tobin's q (microeconomic-foundation framing distinct from 05 WACC); Ch.10 financing-frictions material framed as out-of-scope per Codex Round-3 boundary tightening |
| `ec-monetary-policy-and-inflation.md` | primary-romer | extension | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.578-659` | CFA L1 Vol.2/pp.243-341 (R12) | sufficient | Romer Ch.12 monetary policy + inflation; Taylor rule; zero lower bound; dynamic inconsistency |
| `ec-fiscal-policy-and-budget-deficits.md` | primary-romer | extension | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.660-708` | `02_Economics/Cochrane_Fiscal_Theory_of_the_Price_Level.pdf` pp.1-100 (supporting only; FTPL framing as extension) | sufficient | Romer Ch.13 Ricardian equivalence + budget deficits + government solvency; Cochrane FTPL is supporting depth (not primary; matrix is `supporting`) |
| **Batch 2 — L1-Core + Notes (7 cards, primary-cfa + primary-cfa-notes)** | | | | | | |
| `ec-elasticity-and-demand-curves.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.3-61` | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.40-104` (MWG Ch.3 supporting) | sufficient | CFA L1 R8 elasticity at full reading-boundary depth (pp.3-61 per Codex Round-4 boundary alignment); price/income/cross-price elasticity computations stay symbolic |
| `ec-aggregate-supply-demand-mechanics.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.143-197` | — | sufficient | CFA L1 R10 AS-AD; short-run vs long-run AS; demand-pull vs cost-push inflation |
| `ec-business-cycles-and-output-gaps.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.199-241` | `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf pp.188-237` (RBC supporting) | sufficient | CFA L1 R11 phases of business cycle + leading/lagging indicators + output-gap measurement |
| `ec-monetary-fiscal-policy-mechanics-l1.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.243-341` | — | sufficient | CFA L1 R12 transmission mechanisms + policy mix + limitations at exam depth (no plug-and-chug rate calculations) |
| `ec-currency-exchange-rates-and-parity.md` | primary-cfa-notes | core | `notes/CFA_note_2.ocr.pdf pp.90-94` (Chapter 9 currency content) | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.443-473` (R14 CFA L1 supporting) | sufficient (notes Chapter 9 collapses entirely into this card: currency exchange, bid-offer spread, CIRP, abs/rel PPP, capital flows, Mundell-Fleming) | Notes Ch.9 (pp.90-94) gives the canonical condensed parity-framework; R14 is supporting depth |
| `ec-commodity-price-forecasting.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.143-197` (R10 aggregate output + commodity-channel) | `05_Equity/Damodaran_Investment_Valuation_4ed.pdf` (Damodaran cycle-adjustment context) — replaces the active future-02 deferral in eq-cyclicality-and-cycle-adjustment.md per resolved DEC-6 | sufficient | Commodity-price forecasting framework; closes the active `future-02 Economics` reference in 05 per AC-11 |
| `ec-international-trade-and-capital-flows.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.2/pp.343-441` (R13) | — | sufficient | CFA L1 R13 trade policy + comparative advantage + restrictions + BOP / current-account / capital-account framework at L1 exam depth; Codex Round-1 flagged R13 as underrepresented; this card closes the coverage gap |
| **Batch 3 — Cross-Cutting (1 card, primary-mwg)** | | | | | | |
| `ec-game-theory-and-strategic-equilibrium.md` | primary-mwg | extension | `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf pp.219-306` | `02_Economics/Hart_MasColell_Simple_Adaptive_Strategies_Regret_Matching.pdf` pp.1-50 (supporting; matrix dual-listed 02, 10), `02_Economics/MasColell_General_Equilibrium_and_Game_Theory.pdf` pp.100-200 (supporting depth) | sufficient | MWG Ch.7-9 game theory (normal-form + extensive-form + Nash equilibrium + Bayesian games); Hart+MasColell adaptive strategies is supporting only (per resolved DEC-3, Hart+MasColell is matrix-`supporting`; cross-link to future-10 Behavioral) |

**Card-count breakdown: 12 + 9 + 7 + 1 = 29 cards** (DEC-5 ceiling extended by Codex Round-1 REQUIRED_CHANGE to absorb `ec-international-trade-and-capital-flows`; effective range now 25-29 with the +1 R13 card landing in Batch 2). Per the DEC-5 resolution, final count emerges from per-batch Codex calibration within 25-29. Per-batch lower bounds: Batch 0 ≥ 11 (8 micro + 3 bridge per DEC-4), Batch 1 ≥ 8, Batch 2 ≥ 6 (including `ec-commodity-price-forecasting` per DEC-6 + `ec-international-trade-and-capital-flows` per Codex Round-1), Batch 3 ≥ 0.

## Notes-Ledger `ec-*` Alias Closure (AC-7.1)

The 11 `ec-*` card basenames declared in `.claude/knowledge/_cfa_note_2_chapter_ledger.md` Chapters 9-10 (pp.90-99) each have a disposition in this role map. The list below is intentionally prose-form (not a markdown table) so the SCOPE-001/002/003 parser does NOT interpret these notes-ledger candidate names as on-disk-card declarations — the canonical 29-card slate is the per-card row table above; the names here are CANDIDATE aliases from the ledger that are EITHER subsumed by an authored slate card (collapse-into) OR deferred entirely.

- **ec-currency-exchange-rate-mechanics** (notes pp.90): collapse-into → `ec-currency-exchange-rates-and-parity`. Currency mechanics is the lead topic of Notes Ch.9; subsumed into the unified Ch.9 collapse card.
- **ec-bid-offer-spread** (notes pp.91): collapse-into → `ec-currency-exchange-rates-and-parity`. Bid-offer spread is a sub-topic of FX market structure; collapses into the unified currency card.
- **ec-covered-interest-rate-parity** (notes pp.92): collapse-into → `ec-currency-exchange-rates-and-parity`. CIRP is one of three parity conditions covered in the unified card.
- **ec-absolute-and-relative-ppp** (notes pp.92-93): collapse-into → `ec-currency-exchange-rates-and-parity`. PPP is one of three parity conditions covered in the unified card.
- **ec-capital-flows-and-fx** (notes pp.93-94): collapse-into → `ec-currency-exchange-rates-and-parity`. Capital flow effects on FX rates; collapses into the unified currency card.
- **ec-mundell-fleming-monetary-and-fiscal** (notes pp.94): collapse-into → `ec-currency-exchange-rates-and-parity`. Mundell-Fleming framework under capital mobility; collapses into the unified currency card (or alternatively into `ec-monetary-fiscal-policy-mechanics-l1` if Codex calibration prefers; defaulting to currency card to keep the parity / mobility content together).
- **ec-marginal-product-of-capital** (notes pp.95-96): collapse-into → `ec-rental-rate-of-capital-microeconomic-foundation`. MPK = rental price is the canonical content of the utility-theory bridge card (DEC-4); notes content provides L1-flavored depth.
- **ec-production-function-inputs** (notes pp.96): collapse-into → `ec-production-functions-and-firm`. Production function specification (Cobb-Douglas, CES) collapses into the MWG-anchored production-theory card.
- **ec-classical-malthus-growth-model** (notes pp.97): collapse-into → `ec-solow-growth-model` (per Codex Round-1 REQUIRED_CHANGE; was previously deferred, but Codex flagged that omission is riskier than a brief subsection because the topic appears in the notes ledger and is adjacent to CFA R10 growth theory). The Solow card will carry a short "Historical Contrast: Malthusian Trap" subsection (≤30 lines) noting that classical Malthus is the population-driven antecedent of Solow's capital-accumulation framework; the contrast clarifies why Solow's per-capita-output framework is the modern lens.
- **ec-solow-growth-model** (notes pp.97-98): collapse-into → the canonical Romer-anchored Solow card with the same basename (this row in the per-card table is the same card; the notes content fills the L1-bridge section of that card's body).
- **ec-absolute-and-conditional-convergence** (notes pp.98-99): collapse-into → `ec-endogenous-growth-and-convergence`. Convergence types are the canonical content of the Romer Ch.4-anchored convergence card.

**Coverage**: All 11 notes-ledger `ec-*` candidate names are now collapsed into authored slate cards (per Codex Round-1: the unified currency card absorbs 6 candidate names; the rental-rate bridge card absorbs 1; the production-functions card absorbs 1; the Solow card absorbs 2 — its canonical content plus the Malthusian-trap historical contrast subsection; the convergence card absorbs 1). 0 deferred names.

## Round Provenance

| Round | Action |
|-------|--------|
| 0 (M0 preflight) | Stub file authored to satisfy SCOPE-001 activation gate |
| 1 (M1 content scaffolding) | Replaced stub with full per-card content per AC-2 + AC-3 + AC-7.1 specifications |
