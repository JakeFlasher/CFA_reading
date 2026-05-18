# 18 Climate Finance — Candidate Anchor Books (Cross-Vertical Niche)

**Status:** NEW cross-vertical subcorpus identified in Codex Round 2 niche-pruning. Spans 02 (climate macro), 04 (corporate climate strategy), 05 (climate-adjusted DCF), 06 (green-bond pricing), 09 (climate factor risk), 11 (climate VaR / transition risk), 16 (ESG umbrella). Distinct from 16 ESG by its quantitative depth on climate risk, carbon pricing, transition modeling, and scenario valuation.

**Sourcing goal:** 1 climate-economics anchor + 1 climate-finance textbook + 1 carbon-pricing reference + scenario-analysis reference + supporting IPCC / NGFS / TCFD context. Quantitative depth over policy narrative.

**Codex review verdict:** AGREE (Round 2, 2026-05-18). Climate Finance is one of the TWO niche subfolders Codex recommended creating (alongside 19 Digital Assets / DeFi).

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Nordhaus — *The Climate Casino: Risk, Uncertainty, and Economics for a Warming World* | 2013 (Yale University Press, ISBN 9780300189773) | n/a | LOW (Yale 2013 era, clean PDF widely circulated) | **primary** (climate economics anchor) | Nordhaus's Nobel-laureate framework — DICE-IAM lineage. **Redundancy:** none — climate-economics slot otherwise empty. |
| 2 | Pindyck — *Climate Future: Averting and Adapting to Climate Change* | 2022 (Oxford University Press, ISBN 9780197679180) | n/a | LOW-MED (OUP 2022 era; verify clean PDF) | **primary** (climate-risk valuation) | Modern academic synthesis on climate-risk valuation. **Redundancy:** complements Nordhaus on uncertainty / valuation side; Nordhaus owns the DICE framework. |
| 3 | Stern — *The Economics of Climate Change: The Stern Review* | 2007 (Cambridge University Press, ISBN 9780521700801) | n/a | LOW (CUP 2007 era, clean PDF widely circulated) | **primary** (policy-economics) | The Stern Review — headline policy-economics analysis. **Redundancy:** partial overlap with Nordhaus on damage cost / discount rate; Stern emphasizes policy. |
| 4 | Schoenmaker & Schramade — *Principles of Sustainable Finance* | 2019 (Oxford University Press, ISBN 9780198826606) | n/a | LOW-MED (OUP 2019; institutional chapter PDFs) | supporting (climate-finance frame; primary for 16 ESG) | Same book is PRIMARY in 16 ESG; SUPPORTING in 18 Climate Finance. Single physical file; matrix `subcorpora: 16, 18`. **Redundancy:** SHARED with 16; supporting only on 18. |
| 5 | Hong, Karolyi, Scheinkman eds. — *Climate Finance* (Review of Financial Studies special issue 2020) | RFS Vol.33 No.3 (2020), monograph reprint | n/a | LOW (RFS open access for the special issue) | supporting (academic research synthesis) | Most-cited academic special issue on climate finance. **Redundancy:** none — research-synthesis slot otherwise empty. |
| 6 | NGFS (Network for Greening the Financial System) — *Scenarios for central banks and supervisors* | Latest version (2024 NGFS Phase V) | 2022 NGFS Phase IV | LOW (NGFS publishes free PDFs at ngfs.net) | supporting (scenario reference) | Official scenarios used by central banks for climate stress testing. **Redundancy:** complements NGFS / TCFD regulatory-disclosure cross-cites. |

## Coverage map vs CFA L1-L3 + emerging readings

| CFA / industry context | Anchor candidate | Notes |
|------------------------|------------------|-------|
| Carbon pricing / SCC | Nordhaus 2013 + Stern 2007 | Climate-economics foundations. |
| Climate scenario analysis / stress testing | NGFS Phase V + Pindyck 2022 | Cross-link to 11 Risk Management. |
| Green bond pricing / climate factor | Hong/Karolyi/Scheinkman RFS 2020 + Schoenmaker+Schramade 2019 Ch.7-8 | Cross-link to 06 + 09. |
| Climate-adjusted DCF / valuation | Pindyck 2022 + Damodaran extension (existing 05) | Cross-link to 05. |
| Transition risk / regulatory exposure | Schoenmaker+Schramade 2019 Ch.5 + NGFS | Cross-link to 04 + 16. |
| TCFD disclosure framework | TCFD final report 2017 (supporting only) + Schoenmaker+Schramade 2019 Ch.11 | Cross-link to 16. |

## Acquisition action

1. **Nordhaus *Climate Casino* (2013)** — primary climate-economics anchor. Drop in `18_Climate_Finance/Nordhaus_2013_The_Climate_Casino.pdf`.
2. **Pindyck *Climate Future* (2022)** — primary climate-risk valuation. Drop in `18_Climate_Finance/Pindyck_2022_Climate_Future.pdf` IF a clean publisher PDF can be acquired; otherwise fall back to Pindyck's prior monograph chapters.
3. **Stern *Economics of Climate Change* (2007)** — primary policy-economics. Drop in `18_Climate_Finance/Stern_2007_The_Economics_of_Climate_Change.pdf`.
4. **Hong / Karolyi / Scheinkman RFS Climate Finance 2020** — supporting academic synthesis. Drop in `18_Climate_Finance/Hong_Karolyi_Scheinkman_2020_Climate_Finance_RFS_Special_Issue.pdf`.
5. **NGFS Phase V scenarios** — supporting scenario reference. Drop in `18_Climate_Finance/NGFS_Phase_V_Scenarios_2024.pdf`.

After audit, register all GOOD/OK rows in `_corpus_planning/05_source_matrix.md` with `subcorpora: 18`. Add a new row in `_corpus_planning/02_recommended_books.md` for the 18 topic code (an extension beyond the canonical 17). Open the per-18 authoring plan only AFTER the v13 (04 Corporate Finance) and v14 (12 Alt Investments) plans land.

## Do NOT acquire as primary

- **Klein *This Changes Everything*** — journalistic; not anchor.
- **Wallace-Wells *The Uninhabitable Earth*** — popular-science journalism; not anchor.
- **IPCC AR6 reports** as PRIMARY — they are policy reports, not textbooks. Cite as supporting only via Nordhaus / Pindyck.
- **EU SFDR / Taxonomy regulation** as PRIMARY — regulatory text; supporting only.
- **TCFD recommendations 2017** as PRIMARY — disclosure framework; supporting only.

## Cross-links to closed verticals

- 02 Economics — Romer 5ed (growth ↔ environmental damages; cross-link)
- 04 Corporate Finance — BMA / Tirole (corporate climate strategy)
- 05 Equity — Damodaran 4ed (climate-adjusted cost of capital)
- 06 Fixed Income — Brigo + Mercurio (green bond modeling)
- 09 PM — Pedersen 2015 (climate factor risk)
- 11 Risk Management — McNeil 2015 (climate VaR / transition risk)
- 16 ESG — Schoenmaker + Schramade (the umbrella vertical; 18 narrows to climate-quantitative)
