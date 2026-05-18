# 03 Financial Reporting & Analysis — Candidate Add-On Anchors (Closed Vertical Extension)

**Status:** subcorpus 03 is CLOSED (24 cards authored across continuation plan v5 + v6 closure loop; AGREE/COMPLETE). Anchored on Penman FSAV 5ed (14 `primary-cfa` cards) + CFA L1 Vol.2 R15-R16 + Vol.3 R17-R26 (10 `primary-penman` cards). The per-03 FM006 stance vocabulary admits `{primary-cfa, primary-penman}` only.

**Sourcing goal — CB-CAPPED scope per CB-Relevance Review Round 2 (Codex AGREE_WITH_CHANGES, 2026-05-18):**

The 03 add-on is RETAINED but scope is now narrowly capped to:

> **Issuer-side CB accounting: compound financial instruments, liability/equity split, effective-interest amortization, conversion/extinguishment mechanics under IAS 32 / IFRS 9.**

Kieso IFRS 4e Ch.16-17 (financial instruments — compound-instrument split / effective-interest amortization / equity-component allocation) is the targeted content. Everything else in Kieso (revenue recognition, inventory, pension, multinational ops, fraud detection) is OUT OF SCOPE for the CB-focused corpus. L1 financial-instrument cards alone are insufficient for issuer-side CB mechanics (IAS 32 explicitly treats a CB as a compound instrument that must be split between liability and equity components at issuance); Kieso fills this exact gap.

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (CB-Relevance Round 2, 2026-05-18). KEEP-CAPPED — admission is conditional on the scope cap above. Broader L2 LM1-LM6 FRA depth (intercorporate investments, pension accounting, multinational operations, etc.) is DEFERRED post the user's CB-focus pivot.

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Kieso, Weygandt, Warfield — *Intermediate Accounting: IFRS Edition* | 4e 2020 (Wiley, ISBN 9781119607519) | 3e 2018 | MED (Wiley 2020 era; safer to confirm clean PDF) | **primary** (IFRS-mechanics depth) | Equivalent role to BMA in 04 — definitive IFRS-by-LOS reference. Anchors L2 FRA readings (LM1-LM6). **Redundancy:** complements Penman 5ed — Penman owns the FSA/valuation framework, Kieso owns the IFRS-mechanics rules. |
| 2 | Robinson, Henry, Pirie, Broihahn (CFA Institute) — *International Financial Statement Analysis* | 4e 2020 (Wiley / CFA Institute, ISBN 9781119628057) | 3e 2015 | MED-HIGH on 4e; LOW on 3e | supporting (CFA-aligned FSA textbook) | CFA Institute's own L1/L2 FRA textbook. **Redundancy:** broad overlap with the CFA L1 combined-PDF (already on disk); supporting only. |
| 3 | White, Sondhi, Fried — *The Analysis and Use of Financial Statements* | 3e 2003 (Wiley, ISBN 9780471375944) | 2e 1998 | LOW (Wiley 2003 era, clean PDF widely circulated) | supporting (classic FSA reference) | Pre-Penman FSA classic. Useful for pre-IFRS 16 lease-classification mechanics. **Redundancy:** broad overlap with Penman 5ed; supporting only. |
| 4 | Schilit & Perler — *Financial Shenanigans: How to Detect Accounting Gimmicks and Fraud in Financial Reports* | 4e 2018 (McGraw-Hill, ISBN 9781260117264) | 3e 2010 | MED (McGraw-Hill 2018 era) | supporting (earnings-quality forensic) | Forensic-FSA standard reference. **Redundancy:** complements Penman Ch.18-20 — Penman owns the academic earnings-quality framework, Schilit owns the practitioner red-flag catalog. |
| 5 | Stickney, Brown, Wahlen — *Financial Reporting, Financial Statement Analysis, and Valuation* | 8e 2013 (Cengage, ISBN 9781285190907) | 7e 2010 | LOW-MED (Cengage 2013 era) | supporting (textbook breadth) | Comprehensive FRA + valuation textbook. **Redundancy:** broad overlap with Penman 5ed; cross-cite only for cards needing Stickney's ROE decomposition. |

## Coverage map vs CFA curriculum (v6 closed + L2 extension)

> **CB-focus note (Codex Round 3, 2026-05-18):** Under the CB-focus pivot, ONLY the issuer-side CB compound-instrument accounting row is in scope. The broader L2 LM1-LM6 rows below are **HISTORICAL / SUPPORTING-OUT-OF-SCOPE** — they describe what the un-capped 03 add-on would have covered. They are NOT load-bearing for any CB card and are NOT target acquisition drivers under the CB pivot. Reactivate the broader L2 scope only if the user's focus reverts.

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.2 R15-R16 + Vol.3 R17-R26 (closed) | Penman 5ed + CFA L1 | v6-closed; 24 cards. |
| **Issuer-side CB accounting** (CB-focused use case — compound financial instruments / liability-equity split / effective-interest amortization / conversion-extinguishment mechanics under IAS 32 / IFRS 9) | **Kieso IFRS 4e Ch.16-17** (financial instruments — restricted to compound-instrument sections) | **The only active CB-aligned use case.** |
| L2 Vol.2 LM1 (Intercorporate Investments) | Kieso IFRS 4e Ch.17 | HISTORICAL / out-of-scope under CB-pivot. |
| L2 Vol.2 LM2 (Pension + Share-Based Comp) | Kieso IFRS 4e Ch.20-21 | HISTORICAL / out-of-scope under CB-pivot. |
| L2 Vol.2 LM3 (Multinational Operations) | Kieso IFRS 4e Ch.18 | HISTORICAL / out-of-scope under CB-pivot. |
| L2 Vol.2 LM4 (Analysis of Financial Institutions) | Kieso IFRS 4e + Penman Ch.20 | HISTORICAL / out-of-scope under CB-pivot. |
| L2 Vol.2 LM5 (Evaluating Quality of Financial Reports) | Penman 5ed Ch.18-20 (closed) + Schilit & Perler 4e | HISTORICAL / out-of-scope under CB-pivot. |
| L2 Vol.2 LM6 (Integration of FSA Techniques) | Robinson et al. CFA-FSA 4e | HISTORICAL / out-of-scope under CB-pivot. |

## Acquisition action

1. **Kieso / Weygandt / Warfield IFRS 4e (2020)** — primary add-on anchor. Drop in `03_Financial_Reporting_Analysis/Kieso_Weygandt_Warfield_2020_Intermediate_Accounting_IFRS_4ed.pdf`.
2. (Optional) Robinson et al. CFA-FSA 3e (2015) — supporting CFA-aligned reference.
3. (Optional) Schilit & Perler 4e (2018) — supporting forensic-FSA reference.

After audit, add the Kieso row to `_corpus_planning/05_source_matrix.md` with `subcorpora: 03` and `primary_or_supporting: primary`. Extend the per-03 FM006 branch to admit `primary-kieso` if/when L2-extension cards are authored.

## Do NOT acquire as primary

- **Robinson et al. CFA-FSA 4e (2020)** as primary — CFA Institute publication is already covered by the CFA L1 combined-PDF row; CFA-FSA 4e duplicates that scope.
- **Schweser / Kaplan / Wiley Practice FRA prep books** — exam prep.
- **Higgins *Analysis for Financial Management*** — undergrad-level; Penman 5ed covers the same ground at depth.
- **Beaver *Financial Reporting: An Accounting Revolution*** — academic; useful supporting but predates the modern earnings-quality literature.

## Cross-links to closed verticals

- 04 Corporate Finance — BMA / Tirole (capital-structure ↔ leverage ratios)
- 05 Equity — Damodaran 4ed (DCF inputs from FSA)
- 06 Fixed Income — credit-analysis section of Penman + Kieso (working capital, debt covenants)
- 09 PM — Pedersen 2015 (factor exposures from accounting fundamentals)
- 11 Risk Management — McNeil 2015 Ch.10 (credit risk from accounting fundamentals)
