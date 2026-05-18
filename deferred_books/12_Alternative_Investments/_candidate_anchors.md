# 12 Alternative Investments — Candidate Anchor Books

**Status:** subcorpus 12 is empty on disk; no `.claude/knowledge/12_alternative_investments/*` cards authored. CFA L1 Vol.6 R57 introduces alt investments at a high level; CFA L2 deepens (real estate, PE, commodities); CFA L3 covers Hedge Fund Strategies (R19) and Asset Allocation to Alts (R20). CAIA Association produces the most authoritative cross-vertical asset-allocator literature for this slot.

**Sourcing goal:** 1 omnibus alt-investment allocator anchor (CAIA) + 3 sub-asset-class primaries (VC/PE, real estate, hedge funds, commodities) at graduate-textbook depth.

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (Round 2, 2026-05-18). Add Geman 2005 for commodity-modeling depth; Demaria is supporting only if CAIA + Metrick + Geltner exist. Per Codex's pruning, **also fold private-markets / illiquidity sub-corpus into 12** (rather than splitting off a 22).

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Chambers, Black, Kazemi, Lhabitant et al (CAIA Association) — *Alternative Investments: An Allocator's Approach* | **3e 2015** (Wiley, ISBN 9781118241127) | 2e 2012 if needed | MED on 4e 2020 (NOT a target per Codex R2 unless independently verified clean PDF); LOW-MED on 3e 2015 (widely circulated) | **primary** (allocator taxonomy) | Equivalent role to McNeil in 11 — broad omnibus across hedge funds / PE / real estate / commodities / infrastructure / structured products. Anchor for the L1 Reading 57 "alts overview" cards AND the L3 R20 asset-allocation-to-alts cards. **Redundancy:** none — sole allocator-omnibus slot in 12. (Note: 4e 2020 is admissible ONLY if independently verified as a clean publisher PDF; otherwise 3e 2015 is the locked target.) |
| 2 | Metrick & Yasuda — *Venture Capital and the Finance of Innovation* | **2e 2010** (Wiley, ISBN 9780470454701) | 3e 2021 (Wiley, ISBN 9781119490111) only if clean PDF verified | LOW on 2e; MED-HIGH on 3e (Wiley 2021 era) | **primary** (VC / PE specialty) | Equivalent role to DeSpiegeleer 2014 in 08 — graduate-level VC/PE mechanics. Anchor for L2 R16 Private Equity Investments. **Redundancy:** none — VC/PE-specialty slot otherwise empty. |
| 3 | Geltner, Miller, Clayton, Eichholtz — *Commercial Real Estate Analysis and Investments* | 3e 2014 (Cengage, ISBN 9781133108825) | 2e 2007 | LOW-MED (Cengage 2014 era) | **primary** (real estate specialty) | Graduate real-estate textbook — anchors L2 R12-15 (Overview of Real Estate Investment + Private/Publicly-Traded Vehicles). **Redundancy:** none — real-estate specialty slot otherwise empty. |
| 4 | Lhabitant — *Handbook of Hedge Funds* | 1e 2006 (Wiley, ISBN 9780470026632) | n/a (1ed authoritative) | LOW (Wiley 2006 era, clean PDF widely circulated) | **primary** (hedge-fund specialty) | Hedge-fund strategy depth — anchors L3 R19 Hedge Fund Strategies. **Redundancy:** partial overlap with CAIA omnibus on hedge-fund taxonomy; Lhabitant adds depth on strategy mechanics. |
| 5 | Geman — *Commodities and Commodity Derivatives: Modeling and Pricing for Agriculturals, Metals and Energy* | 2005 (Wiley, ISBN 9780470012185) | n/a (1ed authoritative) | LOW (Wiley 2005 era, clean PDF widely circulated) | **primary** (commodity modeling) | Anchor for L2 R17 Introduction to Commodities and Commodity Derivatives. Models contango/backwardation/storage-cost frameworks at grad depth. **Redundancy:** none — commodity-modeling slot otherwise empty. |
| 6 | Demaria — *Introduction to Private Equity, Debt and Real Assets* | 3e 2020 (Wiley, ISBN 9781119537403) | 2e 2013 | MED (Wiley 2020 era) | supporting (private-markets breadth) | Per Codex Round 2: NOT essential if CAIA + Metrick + Geltner exist. Acquire as supporting-only for the private-debt cards. **Redundancy:** broad overlap with CAIA + Metrick; supporting only. |
| 7 | Anson — *Handbook of Alternative Assets* | 3e 2009 (Wiley, ISBN 9780470098264) | 2e 2006 | LOW (Wiley 2009 era, clean PDF widely circulated) | supporting (allocator breadth) | Alternative omnibus to CAIA — useful for non-CAIA-canonical hedge-fund taxonomies. **Redundancy:** broad overlap with CAIA Allocator's Approach 3e; supporting only if CAIA is on disk. |

## Coverage map vs CFA curriculum

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.6 R57 — Intro to Alt Investments | CAIA 3e Pt.1 | Allocator-overview anchor. |
| L2 R12-13 — Overview / Private Real Estate Vehicles | Geltner et al 3e Pt.II | Private real-estate mechanics. |
| L2 R14 — Real Estate via Public Securities (REITs) | Geltner et al 3e Pt.III | Public real-estate vehicles. |
| L2 R15 — Private Equity Investments | Metrick + Yasuda 2e/3e Pt.I-III | LBO / VC valuation mechanics. |
| L2 R16 — Introduction to Commodities | Geman 2005 Pt.I | Commodity-spot dynamics. |
| L2 R17 — Commodity Derivatives | Geman 2005 Pt.II + Hull (Supporting from 07/08) | Forward-curve modeling. |
| L3 R19 — Hedge Fund Strategies | Lhabitant 2006 Pt.II-IV | Strategy taxonomy + risk. |
| L3 R20 — Asset Allocation to Alts | CAIA 3e Pt.IV + Maginn MIP 3e (Supporting from 13) | Asset-allocation framework. |

## Acquisition action

1. **CAIA Allocator's Approach 3e (2015)** primary — drop in `12_Alternative_Investments/CAIA_2015_Alternative_Investments_Allocators_Approach_3ed.pdf`.
2. **Metrick + Yasuda 2e (2010) or 3e (2021)** primary — drop in `12_Alternative_Investments/Metrick_Yasuda_2010_Venture_Capital_and_Finance_of_Innovation_2ed.pdf`.
3. **Geltner et al 3e (2014)** primary — drop in `12_Alternative_Investments/Geltner_et_al_2014_Commercial_Real_Estate_Analysis_3ed.pdf`.
4. **Lhabitant Handbook of Hedge Funds (2006)** primary — drop in `12_Alternative_Investments/Lhabitant_2006_Handbook_of_Hedge_Funds.pdf`.
5. **Geman Commodities and Commodity Derivatives (2005)** primary — drop in `12_Alternative_Investments/Geman_2005_Commodities_and_Commodity_Derivatives.pdf`.
6. (Optional) Demaria 3e (2020) and Anson 3e (2009) as supporting.

After audit, register all GOOD/OK rows in `_corpus_planning/05_source_matrix.md` with `subcorpora: 12` (CFA L1 already pre-authorized via v12 Track-B (a)). Open the v14 plan (subcorpus 12 authoring) per the STATUS.md roadmap.

## Do NOT acquire as primary

- **Schwager *Market Wizards* / *Hedge Fund Market Wizards*** — qualitative interviews; not citable for math.
- **Mallaby *More Money Than God*** — journalistic; not anchor.
- **CAIA L1+L2 Workbooks / Practice problems** — exam prep, not anchor depth.
- **Mauboussin *The Success Equation*** — narrative; supporting only.

## Cross-links to closed verticals

- 06 Fixed Income — high-yield credit (CDS / structured credit overlap with PE-debt)
- 07 Derivatives — Glasserman Monte Carlo (commodity-derivatives Monte Carlo)
- 09 PM — Pedersen 2015 (efficient-inefficient framing for hedge-fund alpha)
- 11 Risk Management — McNeil 2015 (alt-investment tail-risk modeling)
- 13 Wealth & Institutional — Maginn MIP (institutional alt allocation)
- 16 ESG — Schoenmaker (sustainable real-estate / infrastructure)
- 22 (folded in here per Codex Round 2) — Private Markets & Illiquidity treated as a Batch under 12, not a separate subcorpus
