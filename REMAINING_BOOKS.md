# REMAINING_BOOKS.md — SOTA Acquisition Tracking (Chinese-CB Filter Applied)

**Last updated**: 2026-05-21 (post-defer + post-merge). **Filter**: items must have strong relations to Chinese convertible bond market and investment. **Acquisition status**: 10 unique Chinese-CB-direct items (post-dedup) **merged into `20_Chinese_Convertible_Bonds_Research/`** alongside the existing 9 PDFs (19 unique total); 37 items deferred to `deferred_books/21_SOTA_Acquisitions_2026_Non_China/` (hard-blocked per **CLAUDE.md Critical Rule 8** — enforced by `scripts/kb/lint_cards.py` DEFER-001/002 + `scripts/kb/build_manifest.py` `_validate_rows` mirror); 78 items remain (paid books + login-walled + manual retries). The standalone `21_SOTA_Acquisitions_2026/` folder has been **deleted**; references throughout this file to that path should be read as historical (the actual files now live under `20_Chinese_Convertible_Bonds_Research/<subfolder>/`).

---

## §0 — DEFERRED-FROM-DOWNLOAD-PASS (2026-05-21)

37 items were successfully downloaded by the 2026-05-21 SOTA pass but moved to `deferred_books/21_SOTA_Acquisitions_2026_Non_China/` because they lack strong relations to Chinese CB market/investment. They remain on disk for zero-cost re-activation. See `deferred_books/21_SOTA_Acquisitions_2026_Non_China/README.md` for the full inventory.

**Defer categories**: 10 BIS Basel docs · 6 FSB/FINMA/Fed crisis docs · 3 FASB/IRS US-GAAP/tax · 4 NAFMII Q-reports + CCXI sample (non-CB-focused Chinese rating-agency content) · 2 Mayer Brown + RSM US-practitioner · 6 academic papers (López de Prado primer + Sîrbu-Pikovsky-Shreve + FEDS CoCo + Kang-Kim-Park-Stulz Japan + Mitchell-Pedersen-Pulvino + Asquith) · 2 OA books (SVB and Beyond + Signature Methods) · 1 Damodaran CRP global dataset · 2 India/Korea regulatory · 1 SSGA CB Bonnet global

---

## §1 — PAID BOOKS still to acquire (user has institutional access)

Books are now grouped by Chinese-CB relevance. **Tier-S** = direct Chinese-CB; **Tier-A** = global CB-pricing/theory applicable to Chinese; **Tier-B** = adjacent (lower-priority under Chinese-CB filter).

### §1-S — Tier S (direct Chinese-CB or critical CB-core; HIGH priority)

| # | Title | Edition | ISBN | Why critical for Chinese-CB |
|---|-------|---------|------|------------------------------|
| N1 | **Maitland + Nelson + Partlow** "Convertible Securities: A Complete Guide" | 2022 (McGraw-Hill) | 9781260462906 | **HIGHEST CB-KB MARGINAL VALUE.** Modern Zubulake-replacement covering Chinese-CB-boom developments. Acquire via **McGraw-Hill AccessEngineering institutional** — lifts the DEC-2 EPUB blacklist. |

### §1-A — Tier A (global CB-pricing/theory directly applicable to Chinese-CB cards; MED-HIGH priority)

| # | Title | Edition | ISBN | Why applicable to Chinese-CB |
|---|-------|---------|------|------------------------------|
| N2 | **De Spiegeleer + Marquet + Schoutens** "The Risk Management of Contingent Convertible (CoCo) Bonds" | 2018 (SpringerBriefs) | 9783030019716 | Implied CET1 Volatility + Distance-to-Trigger + Heston-skew CoCo pricing (Chinese banks issue increasing AT1; methodology applicable) |
| N3 | **Björk** "Arbitrage Theory in Continuous Time" | 4e 2019 | 9780198851615 (OUP) | Foundational rigor for any CB BS pricing, Greeks, free-boundary — used by Chinese-CB cards `cb-pde-and-free-boundary` + `cb-monte-carlo-pricing` |
| N4 | **Bayer + Friz + Fukasawa + Gatheral + Jacquier + Rosenbaum** "Rough Volatility" | 2024 | 9781611977776 (SIAM) | Vol-surface dynamics for Chinese-CB underlying-equity vega (A-share + H-share) |
| N5 | **Bergomi** "Stochastic Volatility Modeling" | 2016 | 9781482244069 (CRC) | Practitioner SV for Chinese-CB embedded-option calibration |
| N6 | **Belomestny + Schoenmakers** "Advanced Simulation-Based Methods for Optimal Stopping and Control" | 2018 | 9781137033512 (Palgrave) | Post-Longstaff-Schwartz LSM for Chinese-CB conversion-decision pricing (T+0 mechanics) |
| U1 | **Hull** "Options, Futures, and Other Derivatives" | 11e 2021 | 9780136939979 (Pearson) | Foundational derivatives; cited by virtually every cb-* card. **UPGRADE** on-disk untagged edition. |

### §1-B — Tier B (CB-adjacent but lower priority under Chinese-CB filter — defer to a later acquisition phase)

| # | Title | Edition | ISBN | Note |
|---|-------|---------|------|------|
| U2 | Hull "Risk Management and Financial Institutions" | 6e 2023 | 9781119932482 (Wiley) | Climate + cyber risk; not Chinese-CB-specific. **DEFER decision** to user. |
| U3 | Kieso + Weygandt + Warfield "Intermediate Accounting IFRS" | 5e Oct 2024 | 9781394276028 (Wiley) | Already on disk 4e 2020 covers IAS 32 / IFRS 9 for Chinese-issuer CB accounting (CAS ≈ IFRS). Upgrade nice-to-have. |
| U4 | Damodaran "Investment Valuation" | 4e 2025 | 9781394254613 (Wiley) | Generic valuation — applies to any CB. |
| U5 | Wooldridge "Introductory Econometrics" | 8e 2025 refresh | 9780357900161 (Cengage) | Generic econometrics. |
| U6 | Wooldridge "Cross Section and Panel Data" | 2e 2010 clean PDF | 9780262232197 (MIT) | Same edition on disk SCAN-blocked; clean PDF needed if QM panel work expands. |
| U7 | Gregory "The xVA Challenge" | 5e 2024 | 9781394354450 (Wiley) | XVA/counterparty; not Chinese-CB-specific. |
| N7 | Crepey "XVA Analysis: ML Issues" | 2024 | 9781041014201 (CRC) | XVA depth; not Chinese-CB. |
| N8 | Skiadas "Theoretical Foundations of Asset Pricing" | Feb 2025 | 9781009439039 (Cambridge UP) | Generic asset-pricing theory. |
| N9 | Paleologo "The Elements of Quantitative Investing" | Apr 2025 | 9781394265459 (Wiley) | Quant portfolio construction. |
| N10 | Grinold + Kahn "Active Portfolio Management" | 2e 1999 | 9780070248823 (McGraw-Hill) | Fundamental Law of Active Management. Free via Internet Archive CDL. |
| N11 | Grinold + Kahn "Advances in Active Portfolio Management" | 2019 | 9781260453713 (McGraw-Hill) | Companion to 2e. |
| N12 | López de Prado "Causal Factor Investing" (Cambridge Elements) | 2023 | 9781009397292 (Cambridge UP) | Causal-FI methodology. (Free CFA Primer already deferred.) |
| N13 | Bishop + Bishop "Deep Learning" | 2024 | 9783031454677 (Springer) | Generic deep learning. |
| N14 | Murphy "Probabilistic ML Vol.1" | 2022 | 9780262046824 (MIT) | Generic ML. |
| N15 | Murphy "Probabilistic ML Vol.2" | 2023 | 9780262048439 (MIT) | Generic ML. |
| N16 | Stowell + Stowell "Investment Banks, Hedge Funds, and PE" | 4e 2023 | 9780323884518 (Elsevier) | Has CB-securities chapter; non-Chinese focus. |
| N17 | Stefanini "Investment Strategies of Hedge Funds" | 2006 | 9780470026274 (Wiley) | Only HF strategy book with dedicated CB-arb chapter (US-focused). |
| N18 | Kieso US-GAAP | 19e Dec 2024 | 9781394254439 (Wiley) | ASC 470-20 — US-GAAP, not Chinese. |
| N19 | Lundholm + Sloan "Equity Valuation and Analysis" | 7e March 2026 | (digital direct) | Generic FSA-valuation. |
| N20 | Wahlen + Baginski + Bradshaw "FSA and Valuation" | 10e 2023 | 9780357722091 (Cengage) | Generic FSA. |
| N21 | Damodaran "Little Book of Valuation" Updated Edition | 2024 | 9781394244409 (Wiley) | Generic. |
| N22 | Crouhy + Galai + Mark "Essentials of Risk Management" | 3e 2023 | 9781264258864 (McGraw-Hill) | Post-Credit-Suisse practitioner risk-management. |
| N23 | Admati + Hellwig "Bankers' New Clothes" New & Expanded | Jan 2024 | 9780691251707 (Princeton) | Capital adequacy critique. |
| N24 | Neisen + Röth "Basel IV" | 2e 2018 | 9783527821402 (Wiley) | FRTB context. |
| N25 | Andersen + Piterbarg "Interest Rate Modeling" Vols I-III | 2010 | 9780984422104/2111/2128 | Rate models; not Chinese-CB-specific. |

---

## §2 — LOGIN-WALLED PDFs (free with academic/institutional login)

### §2A — SSRN papers (require SSRN login)

| # | Paper | Chinese-CB relevance | URL |
|---|-------|---------------------|-----|
| L1 | Bolton + Kartasheva + Jiang (2023) "The Credit Suisse CoCo Wipeout" SFI 23-32 | LOW (Swiss bank) | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4450098 |
| L2 | Allen + Golfari + Won (2024) "Pecking Order in CoCo Financing" | LOW (global CoCo) | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4496833 |
| L3 | Kapoor (2023) "FCCB India Critical Analysis" | LOW (India) | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4642589 |
| L4 | Hillion + Vermaelen (2004) "Death Spiral Convertibles" JFE | LOW (US + Japan + Korea) | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=294464 |
| L5 | Damodaran "ERP 2026 Edition" SSRN | LOW (global ERP) | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6361419 |

### §2B — Chinese CB Academic Papers 2024-2026 (Tier-S priority — institutional Springer/Elsevier/MDPI)

| # | Paper | Journal | Chinese-CB relevance |
|---|-------|---------|----------------------|
| A1 | **Cen + Huang + Le + Xu** (2024) "Pricing a resettable CB based on decomposition + PDE" | *Results Appl. Math.* 21:100423 | HIGH — Chinese-resettable CB (下修) |
| A2 | **Zhu + Wen + Li** (2024) "Pricing Chinese CBs with learning-based MC" | *Axioms* MDPI 13(4):218 | HIGH — explicit Chinese CB |
| A3 | **Kazbek + Erlangga + Amanbek + Wei** (2024) "Pricing CBs with penalty TF FEM" | *Comput. Econ.* | MED-HIGH (PDE methodology applies to Chinese CB) |
| A4 | **Grundy + Verwijmeren + Yang** (2024) "Intermediary frictions and CB pricing" | *J. Financ. Intermediation* 58:101085 | MED (global with Chinese applicability) |
| A8 | **Dong + Jiang** (2025) "Financial Traits and CB Motives: China's Evidence" | *J. Risk Financial Mgmt.* 13(4):240 | HIGH — explicit China issuance evidence |
| A9 | **Sîrbu + Shreve (2006)** "Two-person game for pricing CBs" SIAM | LOW (generic game theory) | — |

### §2C — IFRS / HKICPA members area

| # | Document | Chinese-CB relevance |
|---|----------|---------------------|
| L8 | IASB IFRS 9 + IFRS 7 Amendments (30 May 2024) | MED (HKICPA mirrors IASB; Chinese-listed-on-HK issuers use HKAS/HKFRS) |
| L9 | IASB FICE Exposure Draft (Nov 2023) | MED (compound-instrument framework) |
| L10 | HKICPA HKFRS 9 + HKFRS 7 Amendments Aug 2024 Update No. 315 | HIGH (Hong Kong-listed Chinese issuers) |

### §2D — Big-4 Subscription Platforms

| # | Title | Chinese-CB relevance |
|---|-------|---------------------|
| L12 | EY International GAAP 2026 (free EY Atlas) | MED (Chinese-CB issuers under IFRS / HKICPA) |
| L13 | PwC Manual of Accounting IFRS + Financing Transactions Dec 2025 | MED |
| L14 | KPMG Insights into IFRS 22nd Edition | MED |
| L15 | KPMG Debt and Equity Financing Handbook Oct 2025 | MED |
| L16-L18 | Deloitte iGAAP / DART + RSM other | LOW-MED (US-GAAP focused) |

### §2E — Suzlon FCCB Case Study

- **Bhatia + Dhamija** "Suzlon Energy Limited: Debt Restructuring for Survival, Once Again" — Case Centre — Indian FCCB; LOW Chinese-CB relevance

---

## §3 — FAILED-PUBLIC-PDF RETRIES (transient 403 / 502 / CDN block)

All LOW Chinese-CB relevance — manual retry only if user wants:

- EBA AT1 Monitoring Jun 2024 + EBA Risk Assessment Dec 2025 + EBA Annual Report 2024 + EBA MDA Opinion Dec 2015 + European Parliament IPOL_BRI(2016)574399
- GAO-24-106974 + Allianz Convertible Dec 2025 + Calamos 2025 Outlook + GAM + S&P AT1 + Resonanz
- ECB Dec 2025 simplification framework

---

## §4B — Codex-discovered Chinese-CB nominations (v18 Round 1 — deferred to future acquisition pass)

5 Chinese-CB-direct sources surfaced by Codex Round-1 RLCR Discovery (`/humanize:ask-codex`); recorded here as nominated-but-deferred-to-future-acquisition per the v18 Round 0 contract boundary. All would extend the Chinese-CB knowledge base; acquisition + audit + matrix-row + card-authoring is a separate cycle.

| Source | Type | URL | Note |
|--------|------|-----|------|
| SSE 上市公司自律监管指引第12号 (2025年3月修订) | Chinese regulatory | https://www.sse.com.cn/lawandrules/sselawsrules2025/bond/convertible/listing/c/c_20250516_10787557.shtml | SSE-side parallel to SZSE 2025 Guideline 15 already in v18 |
| 胡宇辰 2024 《可转债投资笔记：市场策略、行业比较和个券分析》 | Chinese practitioner monograph | https://www.tup.tsinghua.edu.cn/upload/books/yz/107389-01.pdf (Tsinghua UP free PDF) | ISBN 9787302674719; closes cross-asset strategy / industry comparison / individual-bond analysis gap |
| 张继强 + 殷超 + 张劭文 2024 《可转债投资实战》 | Chinese sell-side handbook | https://www.megbook.com.hk/mall/detail.jsp?proID=4025857 | ISBN 9787111760153 (Mech. Industry Press); top Chinese CB strategist 张继强 (Huatai Securities); valuation / clause-game / risk-pitfall |
| 郑振龙 + 竺添晟 + 陈蓉 et al. 2025 《中国可转债定价模型比较研究》 | Chinese academic paper | https://nsd.pku.edu.cn/docs/20250227142513335689.pdf (PKU NSD free) | Chinese-CB-specific empirical pricing-model comparison; alpha evidence gap |
| Zhu + Chen + Langrené 2026 "A deep learning approach for pricing convertible bonds with path-dependent reset and call provisions" | Academic arXiv preprint | https://arxiv.org/abs/2605.12189 | PPDE / deep-learning pricing of reset/call clauses; uses CITIC Bank CB test case |

## §4 — CHINESE-CB REGULATORY UPDATES (Tier-S priority — manual retrieval)

| # | Document | Chinese-CB priority | URL / Source |
|---|----------|---------------------|--------------|
| C1 | SSE 自律监管指引第12号 (CB) 2025年3月修订 (PDF, not landing page) | HIGH | http://www.sse.com.cn/lawandrules/sselawsrules2025/stocks/mainipo/c/c_20250516_10779148.shtml |
| C2 | SSE 可转债交易实施细则 2025年3月修订 | HIGH | http://www.sse.com.cn/lawandrules/sselawsrules2025/bond/trading/currency/c/c_20250606_10781040.shtml |
| C3 | CSRC 2025-03-28 bundled-revision + CSRC 公告6号 2026-04-17 | HIGH | http://www.csrc.gov.cn/csrc/c101953/c7547341/7547341/files/ |
| C4 | CSI/SSE "上证细分信用等级可转债及可交换债券指数系列" methodology (2025-06-27) | HIGH | https://english.sse.com.cn/markets/indices/indexnews/c/c_20250626_10783138.shtml |
| C5 | CSI 中证可转债指数 (000832) methodology + monthly constituents | HIGH | https://www.csindex.com.cn/zh-CN/indices/index-detail/000832 |
| C6 | CSDC 京业〔2025〕2号 (June 2025) 债券登记结算业务指南 | HIGH | http://tfcjtax.com/upload/cjsw/202512/9vnkush4j5yi/9vnkush4j5yi.pdf |
| C7 | CSRC Disclosure Standard No. 60 (current revision) | HIGH | Manual via csrc.gov.cn |
| C8 | SSE 可转换公司债券相关规定汇编 (latest update beyond 2022) | HIGH | Manual via sse.com.cn |
| C9 | CSDC General Rules Revision March 2025 | HIGH | http://www.chinaclear.cn/zdjs/gszb/202503/831aa16286e5496d90885d30607a5eb8.shtml |

---

## §5 — CONDITIONAL ITEMS

| # | Item | Chinese-CB relevance | Condition |
|---|------|---------------------|-----------|
| K1 | **Maitland 2022 EPUB → clean PDF** | HIGH | User has McGraw-Hill AccessEngineering institutional access. Lifts DEC-2 EPUB blacklist for the modern worldwide-CB anchor (includes Chinese-CB-boom developments). **Action**: log in to https://www.accessengineeringlibrary.com/ and search "Convertible Securities Maitland Nelson Partlow"; per-page PDF download permitted; stable page anchors. |
| K2 | 饕餮海 / 优美 / 定风波 newer editions of 攻守 | HIGH | Verify whether 2e published 2024-2026 (search Dangdang/JD/Amazon CN). |
| K3 | 安道全 4e | HIGH | Verify whether 安道全 published a 4e post-2023 (3e is on disk). |
| K4 | Japanese CB English-language books 2024-2026 | LOW | None confirmed exist. |
| K5 | Sustainability-linked Convertible (SLC) monograph | LOW | None exists in book form. |
| K6 | CoCo book post-DeSpiegeleer 2018 | LOW | None exists 2024-2026. |

---

## §6 — SKIPPED (verified low value, even with paid access)

DeSpiegeleer 2011 Handbook of CBs (superseded by 2014 Van Hulle on disk) · Schoutens 2003 Lévy Processes in Finance (no CB content) · Connolly 1998 Pricing CBs (28 years stale; pre-TF) · Lhabitant "Quantitative Insights" 2004 (no dedicated CB-arb chapter) · Arzac 2007 2e (no mandatory-CB chapter verified) · Wilmott 2e 2006 (superseded) · Joshi 2e 2008 (author deceased; terminal) · CAIA 2026 Curriculum (no CB-depth gain) · Savine 2018 (no 2e through 2026) · Mallaby 2010 (no successor) · Litterman 2003 · Ilmanen 2011 · Ang 2014 · Sinclair "Positional Option Trading" · DeSpiegeleer 2014 2e (DNE) · Andersen+Piterbarg 2e (DNE) · Wystup 3e (DNE) · Bouzoubaa 2e (DNE) · "Hindy CB-arb book" (DNE — hallucinated)

---

## §7 — ALREADY ON DISK (no acquisition needed)

DeSpiegeleer 2014 Hybrid Securities · Lando 2004 · Glasserman 2003 · Calamos 2003 · Koziol 2004 · Philips 1997 · Thorp+Kassouf 1967 · Zubulake 1991 · Brigo+Mercurio 2e 2006 · McNeil+Frey+Embrechts 2015 Revised · ESL 2e 2009 · Tsay TSA 3e + Multivariate 1e · Greene 8e 2018 · ISLP 2e 2023 · Pedersen 2015 · Cochrane 2005 Revised · Penman 5e 2013 · Schilit+Perler 4e 2018 · Robinson 4e 2020 · White+Sondhi+Fried 3e 2003 · HKAS 32 2022 rev · HKFRS 9 2024 · HKFRS 7 2018 · 安道全 2e 2014 + 3e 2023 · 攻守 1ed 2020 (PDF) · Mas-Colell 1995 · Romer 5e

**Plus** the 13 items in `21_SOTA_Acquisitions_2026/` (filtered to Chinese-CB only): PBOC 资管新规 + CSDC Shanghai + CSDC Shenzhen + SZSE Guideline 15 + 4 Lianhe reports + NAFMII Annual Reform + NAFMII 2024 #142 + China Galaxy Securities suitability + Clifford Chance Asia-Pacific.

---

## §8 — RECOMMENDED USER ACTIONS (Chinese-CB focused)

1. **HIGHEST PRIORITY — K1 + N1**: Acquire Maitland 2022 via AccessEngineering. Single largest CB-KB uplift; lifts DEC-2 EPUB blacklist. Covers Chinese-CB-boom developments post-2008.
2. **Chinese-CB regulatory completion**: C1-C9 manual retrieval (~3 hours total, mostly direct PDF extraction from landing pages).
3. **Chinese-CB academic papers via institutional access**: A1, A2, A3, A4, A8 (Cen/Zhu/Kazbek/Grundy/Dong — all 2024-2025 Chinese-CB-specific).
4. **Tier-A paid book buy** (CB-pricing core applicable to Chinese-CB): N3 Björk 4e 2019 + N4 Rough Volatility 2024 + N5 Bergomi 2016 + N6 Belomestny-Schoenmakers 2018 + N2 DeSpiegeleer 2018 CoCo SpringerBriefs.
5. **Hull edition upgrade**: U1 Hull 11e 2021 — verify on-disk edition first.
6. **Hong Kong amendments**: L10 HKICPA HKFRS 9 + HKFRS 7 Aug 2024 (Chinese H-share issuers use HKICPA).
7. **Tier-B paid books**: defer indefinitely; re-evaluate if CB-KB expands beyond Chinese-CB focus.
8. **§3 failed retries**: optional unless specific items needed.

---

## §9 — STATS

| Metric | Value |
|--------|------:|
| Total items in compiled 2026 SOTA list | 128 |
| Successfully downloaded (in `21_SOTA_Acquisitions_2026/`, Chinese-CB only) | **13** PDFs |
| Downloaded but deferred (in `deferred_books/21_SOTA_Acquisitions_2026_Non_China/`) | **37** items (36 PDFs + 1 HTML) |
| Tier-S paid (must acquire — Chinese-CB direct) | 1 (Maitland 2022) |
| Tier-A paid (CB-core applicable to Chinese-CB) | 6 (U1, N2, N3, N4, N5, N6) |
| Tier-B paid (lower priority under Chinese-CB filter) | 25 (U2-U7, N7-N25 except those above) |
| Login-walled SSRN papers (LOW Chinese-CB relevance) | 5 (L1-L5) |
| Login-walled Chinese-CB academic (HIGH Chinese-CB) | 5 (A1, A2, A3, A4, A8) |
| Login-walled IFRS/HKICPA (MED-HIGH Chinese-CB) | 3 (L8, L9, L10) |
| Login-walled Big-4 manuals | 7 (L12-L18) |
| Chinese-CB regulatory updates (manual) | 9 (C1-C9) |
| Failed public retries | 13 (all LOW Chinese-CB) |
| Conditional | 6 (K1-K6) |
| Already on disk | 27 books + 13 new acquisitions |
| Skipped (verified low value) | ~25 |

After all Tier-S + Tier-A + HIGH-relevance manual acquisitions complete (~20 items), total CB-KB resource footprint focused on Chinese-CB: **~50 quotable PDFs** across `Convertible_Bonds/`, `20_Chinese_Convertible_Bonds_Research/`, `21_SOTA_Acquisitions_2026/`, plus IFRS/HKICPA + new paid acquisitions.

---

## §10 — MAINTENANCE

When acquiring an item from this file:
1. Move/download into the appropriate location:
   - Chinese-CB items → `21_SOTA_Acquisitions_2026/` (existing subfolders 05/06/12 or new subfolder if needed)
   - Non-Chinese-CB items → `deferred_books/21_SOTA_Acquisitions_2026_Non_China/<appropriate-subfolder>/`
2. Run `python tools/audit_pdf_quality.py <path>` to confirm OK/GOOD rating.
3. If activating for matrix-registered citation: add row to `_corpus_planning/05_source_matrix.md` with full schema.
4. Update the relevant subfolder `README.md`.
5. **Delete the row from this file** (move it from §1-§5 to §7 "already on disk").
6. Refresh §9 stats.

When un-deferring an item from `deferred_books/21_SOTA_Acquisitions_2026_Non_China/`:
1. Move PDF back to `21_SOTA_Acquisitions_2026/<appropriate-subfolder>/`
2. Recreate / update the destination subfolder README
3. Update both READMEs (deferred + active) accordingly
4. Update §0 + §9 stats in this file
