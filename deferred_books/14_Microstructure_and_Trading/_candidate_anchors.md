# 14 Microstructure and Trading — Candidate Anchor Books

**Status:** subcorpus 14 is empty on disk; no `.claude/knowledge/14_microstructure_and_trading/*` cards authored. CFA L2 R23 Trading Costs and Electronic Markets and CFA L3 R25 Trade Strategy and Execution are the principal curriculum touchpoints. CFA L2/L3 combined PDFs are matrix-registered as `supporting` for `subcorpora: 13, 15, 16` (NOT 14) per v9 AC-1; the next plan should extend the L2/L3 matrix rows to include `14`.

**Sourcing goal:** 1 theoretical microstructure anchor + 1 market-design / institutional anchor + 1 empirical-data anchor + 1 algorithmic-trading anchor.

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (Round 2, 2026-05-18). Foucault/Pagano/Röell 2013 is a better MODERN anchor than O'Hara 1995, but BOTH should be on disk (O'Hara owns the historical theoretical foundations, Foucault et al. owns the post-2010 literature). Also fold the Indexing/ETFs/Market Design niche under 14 (per Codex Round 2 niche-pruning).

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Foucault, Pagano, Röell — *Market Liquidity: Theory, Evidence, and Policy* | 1e 2013 (Oxford University Press, ISBN 9780199936243) | n/a | LOW (OUP 2013 era, clean PDF widely circulated) | **primary** (modern microstructure synthesis) | Equivalent role to Romer 5ed in 02 — modern academic synthesis spanning theory, evidence, and policy. **Redundancy:** none — modern-synthesis slot otherwise empty. |
| 2 | O'Hara — *Market Microstructure Theory* | 1995 (Blackwell / Wiley, ISBN 9781557864437) | n/a | LOW (Blackwell 1995 era, clean PDF widely circulated) | **primary** (theoretical foundations) | Equivalent role to MWG in 02 — canonical theoretical-microstructure textbook (Glosten-Milgrom model, Kyle model, inventory models). **Redundancy:** none — foundational-theory slot otherwise empty. |
| 3 | Harris — *Trading and Exchanges: Market Microstructure for Practitioners* | 2003 (Oxford University Press, ISBN 9780195144703) | n/a | LOW (OUP 2003 era, clean PDF widely circulated) | **primary** (practitioner / institutional anchor) | Operating-manual depth on market participants, order types, market design, transaction costs. **Redundancy:** none — practitioner slot otherwise empty. |
| 4 | Hasbrouck — *Empirical Market Microstructure: The Institutions, Economics, and Econometrics of Securities Trading* | 2007 (Oxford University Press, ISBN 9780195301649) | n/a | LOW (OUP 2007 era, clean PDF widely circulated) | **primary** (empirical / econometric anchor) | Empirical methods (VAR for price impact, signed-trade decomposition, intraday volatility patterns). **Redundancy:** none — empirical slot otherwise empty. |
| 5 | Cartea, Jaimungal, Penalva — *Algorithmic and High-Frequency Trading* | 2015 (Cambridge University Press, ISBN 9781107091146) | n/a | LOW (CUP 2015 era, clean PDF widely circulated) | **primary** (algo / HFT specialty) | Modern stochastic-control depth on execution algorithms (Almgren-Chriss, Bertsimas-Lo, market-making under inventory risk). **Redundancy:** none — algo/HFT slot otherwise empty. |

## Indexing / ETFs / Market Design sub-batch (folded in per Codex Round 2)

| Author / Title | Edition | Role |
|----------------|---------|------|
| Harris 2003 Ch.5-7, 15 | OUP 2003 | market-design and trading-mechanism chapters |
| CFA L2 R22 Exchange-Traded Funds: Mechanics and Applications | CFA 2023 L2 Vol.4 (Supporting per matrix) | ETF mechanics |
| Hasbrouck 2007 Ch.10-12 | OUP 2007 | empirical evidence on index pricing |

(No new acquisition needed for the Indexing/ETFs batch; the Harris + Hasbrouck combo plus CFA L2 cross-cite suffices.)

## Coverage map vs CFA curriculum

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L2 R23 — Trading Costs and Electronic Markets | Harris 2003 + Hasbrouck 2007 | Practitioner + empirical. |
| L3 R25 — Trade Strategy and Execution | Cartea / Jaimungal / Penalva 2015 + Harris 2003 | Algo execution + practitioner. |
| Theoretical foundations (Glosten-Milgrom, Kyle, inventory) | O'Hara 1995 Ch.3-5 | Theoretical anchor. |
| Post-2010 evidence (HFT, market quality) | Foucault / Pagano / Röell 2013 Pt.III-IV | Modern synthesis. |
| L2 R22 ETF mechanics | CFA L2 (Supporting) + Harris 2003 Ch.5 | Cross-link to 09 PM. |

## Acquisition action

1. **Foucault / Pagano / Röell (2013)** — primary modern synthesis. Drop in `14_Microstructure_and_Trading/Foucault_Pagano_Roell_2013_Market_Liquidity.pdf`.
2. **O'Hara (1995)** — primary theoretical foundations. Drop in `14_Microstructure_and_Trading/OHara_1995_Market_Microstructure_Theory.pdf`.
3. **Harris (2003)** — primary practitioner anchor. Drop in `14_Microstructure_and_Trading/Harris_2003_Trading_and_Exchanges.pdf`.
4. **Hasbrouck (2007)** — primary empirical anchor. Drop in `14_Microstructure_and_Trading/Hasbrouck_2007_Empirical_Market_Microstructure.pdf`.
5. **Cartea / Jaimungal / Penalva (2015)** — primary algo/HFT anchor. Drop in `14_Microstructure_and_Trading/Cartea_Jaimungal_Penalva_2015_Algorithmic_and_HF_Trading.pdf`.

After audit, register all GOOD/OK rows in `_corpus_planning/05_source_matrix.md` with `subcorpora: 14`. Extend the CFA L2 + L3 matrix rows to include `14`. Open the per-14 authoring plan.

## Do NOT acquire as primary

- **Patterson *Dark Pools*** — journalistic; not anchor.
- **Lewis *Flash Boys*** — journalistic; supporting context only.
- **Aldridge *High-Frequency Trading*** — practitioner survey; Cartea et al. covers the same ground with academic rigor.
- **Johnson *Algorithmic Trading and DMA*** — practitioner; Cartea et al. preferred for citable depth.

## Cross-links to closed verticals

- 09 PM — Pedersen 2015 (market efficiency / liquidity premia)
- 07 Derivatives — Hull / Glasserman (algo execution math overlap with Monte Carlo)
- 11 Risk Management — McNeil (intraday VaR, liquidity-adjusted VaR)
- 15 Performance & Attribution — Bacon / Christopherson (transaction-cost attribution; cross-link)
- 12 Alt Investments — Lhabitant (hedge-fund execution)
