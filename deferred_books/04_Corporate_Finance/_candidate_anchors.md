# 04 Corporate Finance — Candidate Anchor Books

**Status:** subcorpus 04 is empty on disk; no `.claude/knowledge/04_corporate_finance/*` cards authored. CFA L1 Vol.3-Vol.4 covers corporate governance, capital budgeting, cost of capital, leverage, working capital, dividends, mergers; CFA L2 deepens (financial modeling, dividends & repurchases, ESG in CG, cost of capital advanced, corporate restructuring).

**Sourcing goal:** 1 MBA-canonical primary + 1 graduate-theory primary + 1 M&A specialty primary. CFA L1 combined PDF is already matrix-registered as `primary` for `04` per v12 Track-B (a); these textbooks become the per-04 stance anchors (e.g., `primary-bma`, `primary-tirole`, `primary-bruner`).

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (Round 2, 2026-05-18). Drop Berk+DeMarzo as redundant with BMA; admit Bruner Applied M&A as primary; Welch is supporting-only (free PDF online).

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Brealey, Myers, Allen — *Principles of Corporate Finance* | **12e 2017** (McGraw-Hill, ISBN 9781259144387) | 11e 2014 (ISBN 9780078034763) | HIGH on 14e 2023 / 13e 2020 (McGraw eBook/ReadAnywhere/Connect, no clean PDF — NOT targets per Codex R2); LOW on 12e 2017 | **primary** | Canonical MBA corporate-finance anchor; the BMA pedagogy underlies most CFA L1/L2 corporate-finance LOS. Equivalent role to Hull in 07. **Redundancy:** none — Tirole provides the academic-theory complement; Bruner provides the M&A complement. (Note: Edmans joined as co-author only in 14e 2023, which is NOT a target per Codex R2 PDF-availability constraint; the 12e 2017 author roster is Brealey/Myers/Allen.) |
| 2 | Tirole — *The Theory of Corporate Finance* | 2006 1ed (Princeton University Press, ISBN 9780691125565) | n/a (only one edition) | LOW (academic Princeton, clean PDF historically circulated) | **primary** (graduate theory) | Equivalent role to MWG in 02 / Cochrane Asset Pricing in 09. Use as primary anchor for incentive-theory, capital-structure-with-asymmetric-information, payout-policy theory cards. **Redundancy:** none — graduate-theory slot is otherwise empty in 04. |
| 3 | Bruner — *Applied Mergers and Acquisitions* | 2004 1ed (Wiley, ISBN 9780471395058) | n/a (definitive 1ed) | LOW (Wiley 2004 era, clean PDF likely) | **primary** (M&A specialty) | Equivalent role to DeSpiegeleer 2014 in 08 — practitioner-academic depth for the L2 corporate-restructuring reading. Bruner's framework dominates CFA M&A LOS. **Redundancy:** none. |
| 4 | Grinblatt & Titman — *Financial Markets and Corporate Strategy* | 2e 2002 (McGraw-Hill Irwin, ISBN 9780072294330) | 1e 1998 | LOW (2002 era, clean PDF widely circulated) | supporting (capital-markets bridge) | Bridges corporate finance to asset pricing; useful for cards that need both perspectives (e.g., cost-of-capital ↔ CAPM). **Redundancy:** partial overlap with Cochrane 2005 (09) on the asset-pricing side. |
| 5 | Welch — *Corporate Finance* | 5e 2022 (Ivo Welch self-published; free PDF at book.ivo-welch.info) | 4e 2017 | LOW (Welch publishes free PDF officially) | supporting (free open-source teaching text) | Useful pedagogical cross-reference, but supporting only. Welch is the L1-level cross-check; BMA owns the L2 depth. **Redundancy:** L1-level coverage of BMA chapters. |

## Coverage map vs CFA curriculum

| CFA L1 / L2 reading | Anchor candidate | Notes |
|---------------------|------------------|-------|
| L1 Vol.3 Corporate Governance + Capital Budgeting | BMA Ch.1-9 / Tirole Pt.1 | BMA covers WACC, NPV, IRR, payback at L1 depth; Tirole adds incentive framing. |
| L1 Vol.4 Cost of Capital / Working Capital / Dividends | BMA Ch.10-17 / Tirole Pt.4-5 | Tirole's payout-with-asymmetric-info framing for advanced cards. |
| L2 Financial Statement Modeling | BMA Ch.4-6 + Penman 5ed (Supporting from 03) | Cross-link to 03 FRA cards. |
| L2 Analysis of Dividends & Share Repurchases | BMA Ch.16 / Damodaran 4ed Ch.10 (Supporting from 05) | Damodaran already on disk for 05; cross-cite OK. |
| L2 ESG Considerations | Schoenmaker + Schramade 2023 Corp Fin LTV (from 16 ESG) | Cross-vertical; primary anchor lives in 16. |
| L2 Cost of Capital: Advanced Topics | BMA Ch.15-18 + Damodaran 4ed | Cross-link to 05. |
| L2 Corporate Restructuring | **Bruner Applied M&A** | Anchored here. |

## Acquisition action

1. Search for a clean, text-layer-extractable PDF of BMA 12e 2017 (ISBN 9781259144387). Audit with `tools/audit_pdf_quality.py`. If GOOD/OK, drop in `04_Corporate_Finance/Brealey_Myers_Allen_Principles_of_Corporate_Finance_12ed.pdf`.
2. Acquire Tirole *Theory of Corporate Finance* 2006 1ed. Drop in `04_Corporate_Finance/Tirole_2006_Theory_of_Corporate_Finance.pdf`.
3. Acquire Bruner *Applied Mergers and Acquisitions* 2004. Drop in `04_Corporate_Finance/Bruner_2004_Applied_Mergers_and_Acquisitions.pdf`.
4. (Optional) Acquire Grinblatt + Titman 2e 2002 as supporting.
5. (Optional) Welch *Corporate Finance* free PDF.
6. After audit: register all GOOD/OK rows in `_corpus_planning/05_source_matrix.md` with `subcorpora: 04`, then open the v13 plan (subcorpus 04 authoring) per the STATUS.md roadmap.

## Do NOT acquire

- **Damodaran *Applied Corporate Finance*** — partly duplicates `Damodaran_Investment_Valuation_4ed.pdf` already in 05; the ACF tilt is corporate-finance-oriented but the ROIC / cost-of-capital / dividend frameworks overlap heavily.
- **Schweser / Kaplan / Wiley Practice corporate-finance prep books** — exam-prep, not anchor depth.
- **Berk + DeMarzo *Corporate Finance*** (any edition) — DROPPED per Codex Round 2 as redundant with BMA (both occupy the MBA-corporate-finance slot); Pearson eText/MyLab also makes clean PDF acquisition very hard. Do not pursue.

## Cross-links to closed verticals

- 03 FRA — Penman 5ed (working-capital adjustments, ROE drivers)
- 05 Equity — Damodaran 4ed (DCF / WACC / FCFE-FCFF)
- 09 PM — Cochrane 2005 (cost-of-capital from SDF perspective)
- 11 Risk Management — McNeil 2015 (capital structure under regulatory capital constraints)
