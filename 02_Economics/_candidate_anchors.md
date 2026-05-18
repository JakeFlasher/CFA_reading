# 02 Economics — Candidate Add-On Anchors (Closed Vertical Extension)

**Status:** subcorpus 02 is CLOSED (29 cards authored across continuation plan v10 Round 6; AGREE/COMPLETE). Anchored on Mas-Colell+Whinston+Green 1995 (micro foundations) + Romer 5ed (macro foundations) + CFA L1 (curriculum-aligned mechanics) + `notes/CFA_note_2.ocr.pdf` Ch.9 (currency-parity). The per-02 FM006 stance vocabulary admits `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` only. Supporting-only: Cochrane FTPL, MasColell GE+game-theory compilation, Hart+MasColell adaptive-strategies.

**Sourcing goal:** OPTIONAL add-on textbook to widen 02 from "MWG micro + Romer macro" to "open-economy / international macro depth", enabling future extension cards on the L2 R1 currency-and-parity reading and the L3 capital-market-expectations readings.

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (Round 2, 2026-05-18). 02 is "mostly complete"; the OPTIONAL add-on is **Obstfeld + Rogoff *Foundations of International Macroeconomics* (1996)**.

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Obstfeld & Rogoff — *Foundations of International Macroeconomics* | 1996 (MIT Press, ISBN 9780262150477) | n/a | LOW (MIT Press 1996 era, clean PDF widely circulated) | **primary** (optional; open-economy / FX depth) | Equivalent role to Romer 5ed for international macro. **Redundancy:** complements Romer 5ed (closed-economy macro) with open-economy depth. |
| 2 | Acemoglu — *Introduction to Modern Economic Growth* | 2008 (Princeton University Press, ISBN 9780691132921) | n/a | LOW (Princeton 2008 era, clean PDF widely circulated) | supporting (growth-theory depth) | Modern endogenous-growth canonical alternative to Romer 5ed's growth chapters. **Redundancy:** broad overlap with Romer 5ed Ch.1-4; supporting only. |
| 3 | Sargent & Ljungqvist — *Recursive Macroeconomic Theory* | 4e 2018 (MIT Press, ISBN 9780262038669) | 3e 2012 | LOW-MED (MIT Press 2018 era; 4e PDF availability varies) | supporting (recursive-macro depth) | Recursive-methods anchor. **Redundancy:** complements Romer 5ed for the DSGE-aware extension cards. |
| 4 | Krugman, Obstfeld, Melitz — *International Economics: Theory and Policy* | 11e 2018 (Pearson, ISBN 9780134519579) | 10e 2014 | MED (Pearson eText era) | supporting (international trade) | Standard international-trade-and-finance textbook. **Redundancy:** Obstfeld+Rogoff 1996 preferred for the academic FX depth; Krugman is L1-aligned undergrad treatment. |
| 5 | Mankiw — *Macroeconomics* | 11e 2022 (Worth, ISBN 9781319392956) | 10e 2018 | MED-HIGH (Worth/Macmillan eText era) | supporting (L1-bridge macro) | Undergraduate macro standard. **Redundancy:** broad overlap with Romer 5ed; supporting only as L1-bridge. |

## Coverage map vs CFA curriculum (v10 closed + L2 extension)

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.1 R8-R14 + Vol.2 R15 (closed) | MWG + Romer + CFA L1 + notes | v10-closed; 29 cards. |
| L2 Vol.1 LM1 (Currency Exchange Rates: Understanding Equilibrium Value) | **Obstfeld + Rogoff 1996 Ch.3-5** | CIRP / UIRP / PPP / Mundell-Fleming-Dornbusch at academic depth. |
| L2 Vol.1 LM2 (Economic Growth) | Romer 5ed (existing) Ch.1-4 | Already covered. |
| L2 Vol.1 LM3 (Economics of Regulation) | MWG (existing) Ch.17-23 | Externalities; already covered. |
| L3 Capital Market Expectations | Romer 5ed (existing) + Cochrane 2005 (cross-link from 09) | Macro-driven expected-return forecasting. |

## Acquisition action

1. **Obstfeld + Rogoff (1996)** — primary open-economy add-on. Drop in `02_Economics/Obstfeld_Rogoff_1996_Foundations_of_International_Macroeconomics.pdf`. ONLY acquire if a future 02-extension authoring plan wants open-economy depth.
2. (Optional) Acemoglu 2008 — supporting growth-theory depth.

After audit, add the Obstfeld+Rogoff row to `_corpus_planning/05_source_matrix.md` with `subcorpora: 02` and `primary_or_supporting: primary` IF the future-extension plan lands. Extend the per-02 FM006 branch to admit `primary-obstfeld-rogoff`.

## Do NOT acquire as primary

- **Acemoglu / Laibson / List *Microeconomics*** — undergrad textbook; MWG already covers the depth.
- **Acemoglu / Robinson *Why Nations Fail*** — narrative institutional econ; not anchor.
- **Schweser / Kaplan / Wiley Practice Economics prep** — exam prep.
- **Blanchard *Macroeconomics*** — undergrad-level; Romer 5ed preferred.

## Cross-links to closed verticals

- 05 Equity — Damodaran 4ed (country risk premium; cross-link to international macro)
- 06 Fixed Income — Brigo + Mercurio (rate-curve modeling under currency parities)
- 09 PM — Cochrane 2005 / Pedersen 2015 (cross-link for capital-market-expectations)
- 11 Risk Management — McNeil 2015 (FX-VaR; correlation under stress)
- 13 Wealth & Institutional — Campbell + Viceira (international intertemporal AA)
