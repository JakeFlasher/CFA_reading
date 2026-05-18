# Subcorpus 07 — Source-Role Map

This file maps every authored 07 card to its primary anchor source, its
supporting anchors, and explicit page or chapter spans, plus the per-card
`CFA Relevance` and `Source Stance` declarations enforced by the per-07
FM006 branch. The map is reverse-engineered from the 20 already-closed
`deriv-*.md` cards' frontmatter.

## Source-stance vocabulary

The four allowed values for `Source Stance:` on subcorpus 07 cards are:

- `primary-cfa` — `Primary raw source:` is
  `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` with a
  `Vol.5/pp.<N-M>` span (the Derivatives readings R45-R46).
- `primary-hull` — `Primary raw source:` substring-matches
  `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf`.
- `primary-glasserman` — `Primary raw source:` substring-matches
  `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf`.
- `supporting-only` — `Primary raw source:` is one of the three
  admissible 07 primaries above. Currently unused by any 07 card.

## CFA L1 Vol.5 reading scope (Derivatives readings)

| Reading | Title | Vol.5 publisher page span (approx.) |
|---|---|---|
| R45 | Derivative Markets and Instruments | pp.385-420 |
| R46 | Basics of Derivative Pricing and Valuation | pp.420-490 |

## Hull / Glasserman chapter indices (cards-cited subset)

- Hull (07 cards cite): §1-2 (intro / futures mechanics), §6 (forwards/futures), §10-11 (options mechanics / strategies / put-call parity), §13 (binomial trees), §15 (BSM), §17-19 (Greeks, delta-hedging, implied vol), §20-21 (vol smiles, local vol), §31 (interest-rate models for derivatives pricing).
- Glasserman: Ch.1 (foundations); Ch.4-5 (RNG, variance reduction); Ch.6 (discretization, Euler-Milstein); Ch.7 (sensitivity / pathwise / likelihood-ratio).

## Per-card source-role map (20 rows)

| Card | Stance | CFA Relevance | Primary anchor + span | Supporting anchors + spans | Coverage verdict |
|------|--------|----------------|------------------------|------------------------------|-------------------|
| `deriv-anatomy-and-instrument-types.md` | primary-cfa | core | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.380-410 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.1-40 | sufficient |
| `deriv-binomial-tree-valuation.md` | primary-hull | core | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.302-340 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.420-440 | sufficient |
| `deriv-bsm-formula.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.346-380 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.430-450 | sufficient |
| `deriv-delta-and-hedging.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.430-450 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.435-450 | sufficient |
| `deriv-discretization-and-bias.md` | primary-glasserman | extension | `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` pp.339-370 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.346-380 | sufficient |
| `deriv-forward-and-futures-payoff.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.40-110 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.380-395 | sufficient |
| `deriv-greeks-overview.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.430-460 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.435-455 | sufficient |
| `deriv-implied-volatility.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.460-475 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.440-450 | sufficient |
| `deriv-local-volatility.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.626-640 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.450-460 | sufficient |
| `deriv-mc-greek-estimation.md` | primary-glasserman | extension | `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` pp.377-420 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.430-460 | sufficient |
| `deriv-monte-carlo-pricing.md` | primary-glasserman | extension | `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` pp.1-50 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.346-380 | sufficient |
| `deriv-no-arbitrage-bounds.md` | primary-hull | core | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.250-275 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.420-440 | sufficient |
| `deriv-option-payoff-anatomy.md` | primary-hull | core | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.215-260 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.395-410 | sufficient |
| `deriv-put-call-parity.md` | primary-hull | core | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.260-275 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.410-425 | sufficient |
| `deriv-risk-neutral-measure.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.660-690 | `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` pp.1-30 | sufficient |
| `deriv-stochastic-vol-models.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.640-660 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.455-465 | sufficient |
| `deriv-swap-cashflow-mechanics.md` | primary-hull | core | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.156-205 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.405-410 | sufficient |
| `deriv-variance-reduction.md` | primary-glasserman | extension | `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` pp.182-260 | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.346-380 | sufficient |
| `deriv-vega-and-theta.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.445-460 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.440-455 | sufficient |
| `deriv-vol-surface-anatomy.md` | primary-hull | extension | `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` pp.460-485 | `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` Vol.5/pp.445-455 | sufficient |

Stance distribution: 1 `primary-cfa` + 15 `primary-hull` + 4 `primary-glasserman` + 0 `supporting-only` = 20 cards.

## Boundary deferrals

- **Hull §30 (advanced interest-rate model extensions, jump-diffusion)** — DEFER. 07 covers Hull §31 (risk-neutral measure intuition) at L1 depth via `deriv-risk-neutral-measure.md`; §30's deeper calibration material is out of L1 scope.
- **Hull §32-34 (credit derivatives, CVA pricing)** — CROSS-LINK to subcorpus 06 (`fi-cds-basics`, `fi-counterparty-risk-cva`, `fi-collateralization-and-csa`). 07 does NOT author CDS / CVA cards.
- **Hull §35 (energy / weather / insurance derivatives)** — OUT OF L1 SCOPE.
- **Hull §36 (real options)** — DEFER to future-04 Corporate Finance.
- **Hull §37 (derivatives mishaps and case studies)** — OUT OF L1 SCOPE.
- **Glasserman Ch.8+ (American options under different schemes)** — DEFER to a future specialty plan.
- **Glasserman Ch.9 (quasi-Monte Carlo, rare-event simulation)** — DEFER.
