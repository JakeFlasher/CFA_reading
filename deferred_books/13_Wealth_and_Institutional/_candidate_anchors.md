# 13 Wealth and Institutional — Candidate Anchor Books

**Status:** subcorpus 13 is empty on disk; no `.claude/knowledge/13_wealth_and_institutional/*` cards authored. CFA L1 has IPS basics (Vol.6 R51); CFA L2 covers Private Wealth Management context; CFA L3 is heavy on this topic (R5-R7 Asset Allocation, R21-R22 Private Wealth Management, R23 Risk Management for Individuals, R24 Portfolio Management for Institutional Investors). CFA L2 and L3 combined PDFs are matrix-registered as `primary_or_supporting: supporting` for `subcorpora: 13, 15, 16` (matrix rows 226-227 from v9 AC-1 batch); no current 13 card may declare a CFA L2/L3 row as Primary, only Supporting.

**Sourcing goal:** 1 institutional-PM canon + 1 long-horizon AA + 1 private-wealth process + 1 endowment-model (qualitative primary).

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (Round 2, 2026-05-18). Maginn MIP 3e and Campbell+Viceira are the headline primaries; Swensen 2009 admitted as a **qualitative primary candidate, NOT sole anchor** (use with at least one quantitative primary). Folded into 13: Insurance & ALM + SWF/Family Office (Codex Round 2 niche-pruning recommendation).

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Maginn, Tuttle, Pinto, McLeavey eds. — *Managing Investment Portfolios: A Dynamic Process* | **3e 2007** (CFA Institute Investment Series / Wiley, ISBN 9780470080146) | n/a | LOW (Wiley 2007 era, clean PDF widely circulated) | **primary** (CFA-endorsed institutional canon) | Equivalent role to MWG in 02 — comprehensive IPS-process anchor. Covers investor types, LLTTU constraints, individual + institutional IPS (pension, endowment, foundation, insurance, SWF, bank), ALM, performance attribution. **Redundancy:** none — 13 has no on-disk anchor. (Cross-link to CFA L1 Vol.6 R51 — Maginn extends to L3 depth.) |
| 2 | Campbell & Viceira — *Strategic Asset Allocation: Portfolio Choice for Long-Term Investors* | 2002 (Oxford University Press, ISBN 9780198296942) | n/a | LOW (OUP 2002 era, clean PDF widely circulated) | **primary** (long-horizon AA) | Equivalent role to Cochrane 2005 in 09 — graduate-theory anchor for intertemporal portfolio choice, hedging-demand decomposition, term-structure-aware AA. **Redundancy:** partial overlap with Cochrane 2005 (09) on the intertemporal-asset-pricing theory side; Campbell+Viceira specializes in AA, Cochrane in SDF. |
| 3 | Evensky, Horan, Robinson — *The New Wealth Management: The Financial Advisor's Guide to Managing and Investing Client Assets* | 3e 2011 (Wiley, ISBN 9780470624005) | 2e 2006 | LOW-MED (Wiley 2011 era) | **primary** (private-wealth process) | Private-client process anchor — anchors L3 R21-22 Private Wealth Management. Horan is also a co-author of Maginn MIP 3e so methodological continuity is good. **Redundancy:** complements Maginn — Maginn is institutional-leaning, Evensky+Horan+Robinson is private-wealth-leaning. |
| 4 | Litterman et al. (Goldman Sachs Quantitative Resources Group) — *Modern Investment Management: An Equilibrium Approach* | 2003 (Wiley, ISBN 9780471124108) | n/a | LOW (Wiley 2003 era, clean PDF widely circulated) | supporting (Black-Litterman institutional bridge) | Definitive Black-Litterman reference — practitioner-academic. Use for the BL-augmented institutional cards. **Redundancy:** BL section partially overlaps Maginn MIP Ch.5; Litterman provides the deeper theory. Same physical file can also serve 09 (matrix `subcorpora: 09, 13`). |
| 5 | Swensen — *Pioneering Portfolio Management: An Unconventional Approach to Institutional Investment* | Fully Revised and Updated 2009 (Free Press / Simon & Schuster, ISBN 9781416544692) | 1e 2000 | LOW-MED (S&S 2009 era; clean PDF circulated) | qualitative primary (NOT sole anchor) | Yale endowment model — the institutional-endowment-allocation canon. Per Codex Round 2: admit as qualitative primary candidate alongside Maginn / Campbell+Viceira, **NEVER the sole anchor** on a card. **Redundancy:** complements Maginn's endowment-IPS chapter with Swensen's Yale-specific qualitative case. |

## Insurance & ALM sub-batch (folded in per Codex Round 2)

| Author / Title | Edition | Role |
|----------------|---------|------|
| Maginn MIP 3e (above) Ch.9-11 | 2007 | institutional-ALM canonical chapters |
| Brigo + Mercurio 2ed (on disk in 06) | 2006 | rate-curve / liability-driven discounting (cross-link) |
| McNeil + Frey + Embrechts QRM 2015 (on disk in 11) | 2015 | insurance loss-distribution / actuarial methodology |

(No new acquisition needed for the Insurance & ALM batch — existing 06/11 anchors plus the Maginn ALM chapters cover the L3 R23 Risk Management for Individuals reading.)

## SWF / Family Office sub-batch (folded in per Codex Round 2)

| Author / Title | Edition | Role |
|----------------|---------|------|
| Maginn MIP 3e Ch.4 / Ch.5 | 2007 | individual + institutional IPS (covers SWF, foundation, endowment) |
| Brunel — *Goals-Based Wealth Management* | Wiley 2015 (ISBN 9781118995907) | (optional acquisition) goals-based / family-office framework |
| Reichenstein — *Investing for Goals* (CFA RF) | CFA Institute Research Foundation | (optional) supporting CFA RF research |

(No new mandatory acquisition; Brunel optional for a single family-office card.)

## Coverage map vs CFA curriculum

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.6 R51 — IPS basics | Maginn MIP 3e Ch.2 | Already covered by 17/09 cross-link. |
| L3 SS3 R5-R7 — Overview / Principles / Real-World AA | Maginn MIP 3e Ch.5 + Campbell + Viceira | Strategic + tactical AA. |
| L3 SS10 R21-R22 — Overview / Topics in Private Wealth | Evensky / Horan / Robinson 3e | Private-client process. |
| L3 SS11 R23 — Risk Management for Individuals | Maginn MIP 3e Ch.11 + McNeil 2015 (cross-link from 11) | Insurance + ALM for individuals. |
| L3 SS12 R24 — Portfolio Management for Institutional Investors | Maginn MIP 3e Ch.7-10 | Pension / endowment / foundation / insurance / SWF / bank. |
| Endowment-model context | Swensen 2009 | Qualitative primary; cross-link with Maginn. |

## Acquisition action

1. **Maginn MIP 3e (2007)** — primary institutional canon. Drop in `13_Wealth_and_Institutional/Maginn_Tuttle_Pinto_McLeavey_2007_Managing_Investment_Portfolios_3ed.pdf`.
2. **Campbell + Viceira (2002)** — primary long-horizon AA. Drop in `13_Wealth_and_Institutional/Campbell_Viceira_2002_Strategic_Asset_Allocation.pdf`.
3. **Evensky / Horan / Robinson 3e (2011)** — primary private-wealth process. Drop in `13_Wealth_and_Institutional/Evensky_Horan_Robinson_2011_The_New_Wealth_Management_3ed.pdf`.
4. **Litterman (2003)** — supporting BL anchor. Drop in `13_Wealth_and_Institutional/Litterman_2003_Modern_Investment_Management.pdf`.
5. **Swensen (2009)** — qualitative primary endowment-model. Drop in `13_Wealth_and_Institutional/Swensen_2009_Pioneering_Portfolio_Management.pdf`.

After audit, register all GOOD/OK rows in `_corpus_planning/05_source_matrix.md` with `subcorpora: 13`. Open the per-13 authoring plan (post-v14).

## Do NOT acquire as primary

- **Bernstein *The Intelligent Asset Allocator* / *Four Pillars of Investing*** — retail-level; supporting only.
- **Bogle *Common Sense on Mutual Funds*** — too retail-level.
- **Reichenstein papers** — useful supporting research but not a textbook anchor.

## Cross-links to closed verticals

- 09 PM — Cochrane 2005 / Pedersen 2015 (intertemporal AA theory; cross-link to Campbell + Viceira)
- 11 Risk Management — McNeil 2015 (insurance & ALM)
- 12 Alt Investments — Lhabitant / CAIA (alts in institutional portfolios)
- 06 Fixed Income — Brigo + Mercurio (LDI / ALM rate curves)
- 17 Ethics — IPS / Loyalty Prudence and Care
