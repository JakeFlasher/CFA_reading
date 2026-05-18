# 16 ESG — Candidate Anchor Books

**Status:** subcorpus 16 is empty on disk; no `.claude/knowledge/16_esg/*` cards authored. CFA L1 has ESG considerations woven into equity/PM/corporate-finance readings; CFA L2 has a dedicated reading (Vol.3 LM3 ESG Considerations in Investment Analysis); CFA L3 ESG appears in asset-allocation and equity-portfolio-management readings. CFA L2/L3 PDFs are matrix-registered as `supporting` for `subcorpora: 13, 15, 16`.

**Sourcing goal:** 1 sustainable-finance textbook + 1 corporate-ESG textbook + 1 academic research synthesis + 1 responsible-investment handbook + 1 green-finance reference. The 16 vertical is unique because the literature is fragmented across textbooks, CFA Institute Research Foundation publications, regulatory disclosures (TCFD/ISSB/SASB), and IPCC reports.

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (Round 2, 2026-05-18). Do NOT make Edmans *Grow the Pie* primary — too soft vs Schoenmaker/Schramade. Climate-finance content forks off to subcorpus 18 (per Codex Round 2 niche-pruning).

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Schoenmaker & Schramade — *Principles of Sustainable Finance* | 1e 2019 (Oxford University Press, ISBN 9780198826606) | n/a | LOW-MED (OUP 2019; whole-book PDF less certain than chapter access) | **primary** (sustainable-finance textbook) | Equivalent role to Penman 5ed in 03 — the graduate-textbook anchor. Frameworks for integrating long-term value into corporate decisions; ESG taxonomy; SDG-aligned investing. **Redundancy:** none — sustainable-finance-textbook slot otherwise empty. |
| 2 | Schoenmaker & Schramade — *Corporate Finance for Long-Term Value* | 2023 (Springer, ISBN 9783031350085) | n/a | **LOW (Springer Open Access; clean PDF available)** | **primary** (corporate-ESG anchor) | Springer Open Access — clean PDF is the SAFEST acquisition target on this list. Modern corporate-finance pedagogy with explicit ESG integration. Anchor for L2 LM3 ESG cards. **Redundancy:** partial overlap with BMA 12e (04) on corporate-finance basics; differs in explicit ESG/long-term-value framing. |
| 3 | Matos — *ESG and Responsible Institutional Investing Around the World: A Critical Review* | 2020 (CFA Institute Research Foundation, ISBN 9781944960971) | n/a | **LOW (CFA Institute publishes free clean PDF at cfainstitute.org)** | **primary** (research-literature synthesis) | Definitive cross-jurisdiction synthesis of the ESG-investing academic literature. Free clean PDF from CFA Institute. **Redundancy:** none — research-synthesis slot otherwise empty. |
| 4 | Hebb, Hawley, Hoepner, Neher, Wood eds. — *The Routledge Handbook of Responsible Investment* | 2016 (Routledge, ISBN 9781138385795) | n/a | MED (Routledge 2016 era) | supporting (responsible-investment atlas) | Multi-author handbook spanning UNPRI principles, fiduciary duty, stewardship, impact investing. **Redundancy:** broad overlap with Schoenmaker+Schramade 2019 on principle / framework chapters; supporting only. |
| 5 | Sachs, Woo, Yoshino, Taghizadeh-Hesary eds. — *Handbook of Green Finance: Energy Security and Sustainable Development* | 2019 (Springer / ADBI, ISBN 9789811302268) | n/a | LOW (Springer 2019, clean PDF circulated) | supporting (green-finance reference) | Asian Development Bank Institute / Springer co-publication on green finance, sustainable infrastructure, financing the energy transition. **Redundancy:** partial overlap with 18 Climate Finance candidates; 16 uses for ESG-framing, 18 uses for climate-quantitative. |

## Coverage map vs CFA curriculum

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.3 ESG considerations in Corporate Finance | Schoenmaker + Schramade *Corp Fin LTV* 2023 | Cross-link to 04. |
| L1 Vol.4 ESG considerations in Equity Analysis | Matos 2020 Pt.II | Cross-link to 05. |
| L1 Vol.6 ESG considerations in Portfolio Management | Schoenmaker + Schramade *Principles of Sustainable Finance* Ch.4-6 | Cross-link to 09. |
| L2 Vol.3 LM3 — ESG Considerations in Investment Analysis | Schoenmaker + Schramade 2019 + Matos 2020 | Headline L2 ESG reading. |
| L3 Asset Allocation with ESG constraints | Schoenmaker + Schramade 2023 + Hebb et al. 2016 Ch.20-25 | Cross-link to 09 / 13. |
| TCFD / ISSB / SASB / EU SFDR disclosure context | (Regulatory PDFs — supporting only) | NOT textbook-anchorable; treat as primary-cfa-aligned supporting cites only. |
| UN PRI principles | Hebb et al. 2016 Pt.I | Responsible-investment foundations. |

## Acquisition action

1. **Schoenmaker + Schramade *Principles of Sustainable Finance* (2019)** — primary textbook anchor. Drop in `16_ESG/Schoenmaker_Schramade_2019_Principles_of_Sustainable_Finance.pdf`.
2. **Schoenmaker + Schramade *Corporate Finance for Long-Term Value* (2023)** — primary corporate-ESG anchor (Springer OA, lowest acquisition risk). Drop in `16_ESG/Schoenmaker_Schramade_2023_Corporate_Finance_for_Long_Term_Value.pdf`.
3. **Matos (2020)** — primary research synthesis (CFA Institute Research Foundation free PDF). Drop in `16_ESG/Matos_2020_ESG_and_Responsible_Institutional_Investing_CFA_Research_Foundation.pdf`.
4. **Hebb et al. (2016)** — supporting responsible-investment handbook. Drop in `16_ESG/Hebb_et_al_2016_Routledge_Handbook_of_Responsible_Investment.pdf`.
5. **Sachs et al. (2019)** — supporting green-finance reference. Drop in `16_ESG/Sachs_et_al_2019_Handbook_of_Green_Finance.pdf`.

After audit, register all GOOD/OK rows in `_corpus_planning/05_source_matrix.md` with `subcorpora: 16`. Open the per-16 authoring plan.

## Do NOT acquire as primary

- **Edmans *Grow the Pie*** (CUP 2020) — narrative academic; too soft vs Schoenmaker/Schramade. Supporting only.
- **CFA Institute *Certificate in ESG Investing Workbook*** — exam prep; not anchor depth.
- **Krosinsky + Robins *Sustainable Investing: The Art of Long-Term Performance*** (Earthscan 2008) — useful supporting reference but predates the modern ESG taxonomy.
- **TCFD final report 2017** / **ISSB IFRS S1/S2 standards 2023** / **EU SFDR regulation 2019** — these are REGULATORY DISCLOSURES, not textbooks. Cite from a primary textbook (Schoenmaker) that references them.
- **Bogle *Common Sense on Mutual Funds*** — retail-level.

## Cross-links to closed verticals

- 04 Corporate Finance — Tirole / Brealey-Myers-Allen (cost-of-capital under ESG constraints)
- 05 Equity — Damodaran (ESG-adjusted DCF; cost-of-equity premium)
- 09 PM — Pedersen 2015 (ESG factor investing)
- 11 Risk Management — McNeil 2015 (climate VaR; transition risk)
- 18 Climate Finance — dedicated niche subcorpus; cross-link for carbon-pricing / transition-scenario depth

## Note on regulatory framework citations

The 16 vertical may need to cite regulatory disclosure frameworks (TCFD, ISSB, SASB, EU SFDR, UN PRI) that are NOT textbooks. Per the matrix convention, these are admitted only as `Supporting sources:` cites IF they exist as clean publisher PDFs. The PRIMARY anchor on every 16 card must be one of the 5 textbook candidates above.
