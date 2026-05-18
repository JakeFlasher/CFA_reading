# 19 Digital Assets and DeFi — Candidate Anchor Books (Cross-Vertical Niche)

**Status:** NEW cross-vertical subcorpus identified in Codex Round 2 niche-pruning. Spans 02 (crypto macro / monetary economics), 05 (digital-asset valuation), 07 (crypto derivatives), 09 (crypto in portfolios), 11 (crypto risk / smart-contract risk), 14 (crypto microstructure / on-chain order books). CFA 2026 curriculum has begun integrating digital assets at L1/L2 level.

**Sourcing goal:** 1 academic-foundations anchor + 1 quantitative-pricing anchor + 1 DeFi-mechanics anchor + supporting institutional / market-structure references. The literature is THIN compared to other verticals; only academic-grade textbooks (not whitepapers, not magazine books) qualify as primary.

**Codex review verdict:** AGREE (Round 2, 2026-05-18). Digital Assets / DeFi is the second of the two niche subfolders Codex recommended creating. Constraint: "use tight academic/book candidates only" — be conservative.

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Narayanan, Bonneau, Felten, Miller, Goldfeder — *Bitcoin and Cryptocurrency Technologies: A Comprehensive Introduction* | 2016 (Princeton University Press, ISBN 9780691171692) | n/a | LOW (Princeton 2016 era + free draft PDF at lopp.net/pdf/princeton_bitcoin_book.pdf) | **primary** (academic foundations) | Princeton's canonical crypto textbook. **Redundancy:** none — crypto-foundations slot otherwise empty. |
| 2 | Antonopoulos & Wood — *Mastering Ethereum: Building Smart Contracts and DApps* | 2018 (O'Reilly, ISBN 9781491971949) | n/a | LOW-MED (O'Reilly + free GitHub HTML at github.com/ethereumbook/ethereumbook) | **primary** (Ethereum / smart contracts) | Canonical Ethereum and smart-contract reference. **Redundancy:** none — Ethereum/smart-contract slot otherwise empty. |
| 3 | Schär — *Decentralized Finance: On Blockchain- and Smart Contract-based Financial Markets* | 2021 (Federal Reserve Bank of St. Louis Review, Vol.103(2), pp.153-174) — open-access academic article | n/a | **LOW (FRBSL open-access PDF at research.stlouisfed.org)** | **primary** (DeFi academic synthesis) | Most-cited academic synthesis of DeFi mechanics. **Redundancy:** none — DeFi-synthesis slot otherwise empty. |
| 4 | Catalini & Gans — *Some Simple Economics of the Blockchain* | 2020 (Communications of the ACM, Vol.63(7), pp.80-90) — open-access academic article | n/a | LOW (ACM / NBER WP open access) | supporting (blockchain economics) | Canonical academic framing of blockchain-as-economic-institution. **Redundancy:** partial overlap with Schär on token economics; supporting only. |
| 5 | Werner, Perez, Gudgeon, Klages-Mundt, Harz, Knottenbelt — *SoK: Decentralized Finance (DeFi)* | 2022 (Proceedings of ACM AFT 2022) — open-access academic paper | n/a | LOW (ACM open-access PDF) | supporting (DeFi systematization-of-knowledge) | Definitive SoK on DeFi vulnerabilities, exploits, smart-contract risk. **Redundancy:** complements Schär — Schär describes DeFi mechanics, Werner SoK catalogs failure modes. |
| 6 | Roukny — *Decentralized Finance: Information Frictions and Public Policies* | 2022 (European Commission JRC Technical Report, ISBN varies) | n/a | LOW (EC JRC open-access PDF) | supporting (regulatory / policy) | EU JRC technical report on DeFi regulation. **Redundancy:** complements Schär + Werner with the EU regulatory perspective. |

## Coverage map vs CFA 2026+ readings

| CFA / industry context | Anchor candidate | Notes |
|------------------------|------------------|-------|
| CFA L1 Vol.6 (2026+) Digital Asset Investments | Narayanan et al. 2016 Ch.1-3 | Cryptography + Bitcoin protocol. |
| CFA L1 Vol.6 (2026+) Investments in Crypto Assets and Tokens | Schär 2021 (FRBSL) | DeFi as financial-market alternative. |
| CFA L2 / L3 Digital Asset Allocation | Pedersen 2015 (existing, supporting from 09) + Narayanan Ch.13 | Crypto in portfolios. |
| Smart-contract risk / DeFi exploits | Werner et al. 2022 SoK | Cross-link to 11 Risk Management. |
| Crypto microstructure / AMM mechanics | Schär 2021 + Antonopoulos+Wood 2018 Ch.6 | Cross-link to 14. |
| Tokenomics / token-design economics | Catalini + Gans 2020 + Schär 2021 | Cross-link to 02 monetary economics. |

## Acquisition action

1. **Narayanan et al. *Bitcoin and Cryptocurrency Technologies* (2016)** — primary academic-foundations anchor. Download free Princeton-authored draft PDF from https://lopp.net/pdf/princeton_bitcoin_book.pdf and drop in `19_Digital_Assets_and_DeFi/Narayanan_et_al_2016_Bitcoin_and_Cryptocurrency_Technologies.pdf`.
2. **Antonopoulos + Wood *Mastering Ethereum* (2018)** — primary Ethereum / smart-contract anchor. Acquire from O'Reilly OR convert the free CC-BY-SA GitHub HTML to PDF if no clean publisher PDF.
3. **Schär *Decentralized Finance* (2021 FRBSL Review)** — primary DeFi academic synthesis. Download free PDF from research.stlouisfed.org and drop in `19_Digital_Assets_and_DeFi/Schar_2021_Decentralized_Finance_FRBSL_Review.pdf`.
4. **Werner et al. *SoK: DeFi* (2022 ACM AFT)** — supporting DeFi SoK.
5. (Optional) Catalini + Gans + Roukny — supporting policy / blockchain-economics.

After audit, register all GOOD/OK rows in `_corpus_planning/05_source_matrix.md` with `subcorpora: 19`. Add row in `_corpus_planning/02_recommended_books.md` for the 19 topic code. Open the per-19 authoring plan only AFTER 18 Climate Finance is established.

## Do NOT acquire as primary

- **Nakamoto *Bitcoin: A Peer-to-Peer Electronic Cash System*** (whitepaper 2008) — too short; cite as supporting only.
- **Buterin *Ethereum Whitepaper*** (2013) — whitepaper; cite as supporting only.
- **Tapscott & Tapscott *Blockchain Revolution*** — popular non-fiction; not anchor.
- **Casey & Vigna *The Truth Machine*** — journalistic; not anchor.
- **Lewis *The Bitcoin Standard*** (Saifedean Ammous) — polemical; not anchor.
- **Crypto exchange whitepapers / Binance Academy / Investopedia** — promotional; not citable.
- **Schweser / Kaplan crypto exam-prep** — exam prep.

## Cross-links to closed / planned verticals

- 02 Economics — Romer 5ed (monetary economics; cross-link for crypto-as-money)
- 05 Equity — Damodaran (digital-asset valuation models)
- 07 Derivatives — Hull / Glasserman (crypto derivatives; perpetual futures)
- 09 PM — Pedersen 2015 (crypto in portfolios)
- 11 Risk Management — McNeil 2015 (crypto tail-risk; smart-contract operational risk)
- 14 Microstructure & Trading — Foucault / Pagano / Röell (AMM vs CLOB market design)
- 16 ESG — Schoenmaker + Schramade (crypto-energy intensity; sustainable digital assets)

## Note on legal acquisition

Crypto / DeFi literature is unusual in that the highest-quality references are OFTEN free-access (NBER WPs, FRB reviews, SSRN, ACM open-access). Prefer those over commercial textbooks when the depth is equivalent. The academic SoK literature is more authoritative than any commercial crypto book.
