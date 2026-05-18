# 20 Chinese Convertible Bonds Research — Candidate Anchor Books

**Status:** NEW top-level folder per CB-Relevance Review Round 2 (Codex AGREE_WITH_CHANGES, 2026-05-18). Holds the China-CB-specialty acquisition queue (sell-side annual research, exchange-rule PDFs, settlement docs, HKEX offshore guides, academic dissertations on 可转债定价). Sits alongside the existing convertible-bonds materials at `Convertible_Bonds/targeted_books_Chinese/` (which is NOT moved or renamed — existing 08 cards' citations like `cb-china-trading-mechanics.md` depend on those paths).

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (CB-Relevance Round 2, 2026-05-18). Codex's recommended additions to Chinese-CB depth (in lieu of broad Western add-on books).

## On-disk Chinese CB sources (already present)

| Path | Source | Edition | Audit | Quotable | Role |
|------|--------|---------|-------|----------|------|
| `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` | 安道全 *可转债投资魔法书* | 第2版 (2014, 电子工业出版社) | OK (594.4 cpp; two-column layout) | yes | primary (matrix row line 208) — anchors `cb-china-trading-mechanics`, `cb-china-call-redemption-rules`, `cb-china-downward-conversion` |
| `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书"三线—复式"策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` | 安道全 *可转债投资魔法书"三线—复式"策略* | **第3版 (2023; ~April 2023 per Dangdang)** | NOT YET AUDITED — run `tools/audit_pdf_quality.py` to verify | TBD | TBD — primary candidate to supersede 2e once audited |
| `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册 ...pdf` | 攻守 (饕餮海+优美+定风波) *可转债投资实用手册* | 1ed | NOT YET AUDITED for the PDF (the EPUB version is blacklisted per DEC-2) | TBD | TBD — investigate whether the PDF version is text-layer-extractable (the EPUB is blacklisted; the PDF may be a clean publisher edition that can become primary or supporting) |

**Acquisition action #0 (immediate audit):**
1. Run `python tools/audit_pdf_quality.py Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书*第3版*.pdf` — if GOOD/OK, register in matrix and consider promoting to primary alongside or in place of the 2e.
2. Run `python tools/audit_pdf_quality.py Convertible_Bonds/targeted_books_Chinese/饕饕海*.pdf` (the PDF, not the EPUB) — if GOOD/OK, register as a SECOND Chinese-market practitioner primary.

## Sell-side annual CB strategy research (acquire as a research pack)

Chinese sell-side analysts publish dense annual / mid-year CB strategy decks that are the most up-to-date source for Chinese CB universe statistics, sector breakdowns, individual-bond cheapness rankings, and forced-call / downward-conversion event tracking. None of these are textbooks; they are 20-100 page PDFs published by the institutions below.

| Institution | Typical product name | Citation form | Acquisition |
|-------------|----------------------|----------------|-------------|
| 中金公司 (CICC) | "可转债年度策略" / "可转债中期策略" | Author institution + report title + date + pp.<N-M> | Sell-side research portals (Choice / Wind / iFinD); CICC public-research site for selected releases |
| 中信证券 (CITIC Securities) | "可转债策略" / "可转债深度专题" | Same | Same channels |
| 华泰证券 (Huatai Securities) | "可转债年度策略" | Same | Same channels |
| 广发证券 (GF Securities) | "可转债市场年度回顾" | Same | Same channels |
| 国泰君安 (Guotai Junan) | "可转债策略" | Same | Same channels |
| 海通证券 (Haitong Securities) | "可转债策略" | Same | Same channels |
| 兴业证券 (Industrial Securities) | "可转债年度策略" — particularly strong franchise | Same | Same channels |

**Acquisition action #1:** assemble a folder per institution under `20_Chinese_Convertible_Bonds_Research/sell_side_research/<institution>/` with the latest 2-3 annual reports + 2-3 highest-cited topic deep-dives. Audit each PDF.

## Exchange rules / regulatory PDFs

Chinese CB execution mechanics depend on specific regulatory documents that are NOT covered by 安道全 in full detail:

| Issuer | Document | Relevance |
|--------|----------|-----------|
| 中国证监会 (CSRC) | 《可转换公司债券管理办法》(latest revision; 2020 baseline + amendments) | Primary issuance / disclosure / conversion-period rules |
| 上海证券交易所 (SSE) | 《上海证券交易所可转换公司债券交易实施细则》(2022 revision) | Trading rules, daily limits, suitability, ex-trading-band rules |
| 深圳证券交易所 (SZSE) | 《深圳证券交易所可转换公司债券交易实施细则》(2022 revision) | Same for Shenzhen |
| 中国证券登记结算 (CSDC) | 《可转换公司债券登记结算业务实施细则》 | Settlement mechanics, registration, transfer |
| CSRC + SSE + SZSE | 《关于规范金融机构资产管理业务的指导意见》(asset-management 资管新规) | Suitability / investor-protection framework |

**Acquisition action #2:** download each as the latest official PDF from the issuing exchange's website (`www.sse.com.cn`, `www.szse.cn`, `www.csrc.gov.cn`, `www.chinaclear.cn`). These are FREE official publications. Drop in `20_Chinese_Convertible_Bonds_Research/exchange_rules/<issuer>/`.

## Issuer-disclosure primary sources (CNINFO + exchange filings)

These are the FREE official sources for individual CB term sheets, conversion mechanics, and corporate-action notices. They are NOT books but ARE primary citation targets for any Chinese CB pricing / event analysis.

| Source | What it contains | Citation form |
|--------|------------------|---------------|
| **巨潮资讯网 (CNINFO, www.cninfo.com.cn)** | Issuer prospectuses (募集说明书) for every Chinese A-share CB — term-sheet primary source for conversion price, reset (下修) trigger, soft-call / forced-redemption (强赎) trigger, put (回售) trigger, coupon schedule, rating, guarantee clauses | Issuer + 募集说明书 + filing date + pp.<N-M> |
| **SSE / SZSE issuer disclosure pages** | Event notices for 强赎 (forced redemption), 下修 (downward conversion-price reset), 回售 (investor put exercise), 终止上市 (delisting) — these drive day-to-day CB price action | Issuer + 公告标题 + 公告日期 + pp.<N-M> |

**Acquisition action #2a:** maintain an evergreen `20_Chinese_Convertible_Bonds_Research/issuer_disclosures/` subfolder keyed by ticker; download per-bond prospectus + key event notices. These are the highest-resolution primary sources for any specific Chinese CB analysis.

## Chinese CB index methodology + universe benchmark

| Issuer | Document | Relevance |
|--------|----------|-----------|
| **中证指数 (CSI)** | CSI Convertible Bond Index methodology document + monthly constituents list (中证转债指数 编制方案 + 成分券名单) | Market-universe benchmark; cite when discussing Chinese CB cross-section / market-wide cheapness measures |
| 上证指数 / 深证指数 | Exchange-published CB sub-indexes (if any) | Complementary benchmarks |

**Acquisition action #2b:** download the CSI Convertible Bond Index methodology + the latest monthly constituents PDF from www.csindex.com.cn.

## Chinese rating-agency CB reports

Bond-floor / credit-spread work for individual Chinese CBs depends on the issuer's credit rating, which is provided by Chinese rating agencies (the major-4 list below, ranked by approximate market share in CB ratings):

| Agency | Chinese name | Relevance |
|--------|--------------|-----------|
| 中诚信国际 (CCXI) | 中诚信国际信用评级 | Most-frequent CB rating agency; reports include rating rationale, financial-metrics summary, watchlist commentary |
| 联合资信 (Lianhe) | 联合资信评估 | Second-most-frequent; same content |
| 东方金诚 (Golden Credit Rating) | 东方金诚国际信用评估 | Third; same content |
| 大公国际 (Dagong Global) | 大公国际信用评级集团 | Fourth; same content (note: Dagong has historically had regulatory scrutiny — verify report integrity) |

**Acquisition action #2c:** for any specific Chinese CB under deep analysis, acquire the issuer's most recent rating-agency report from one of the four major agencies. These are typically free on the agency's website. Cite by agency + issuer + report date + pp.<N-M>.

## Hong Kong / offshore CB (if offshore in scope)

| Issuer | Document | Relevance |
|--------|----------|-----------|
| HKEX | Main Board Listing Rules Ch.15 (Convertible Securities) + Ch.13 (general continuing obligations) | Offshore CB issuance / listing framework |
| HKEX | Sample offering circulars for offshore Chinese-issuer USD CBs | Practitioner reference for cross-border CBs |

**Note:** HKEX content is OPTIONAL — only acquire if the user's CB-focus extends to USD-denominated offshore Chinese CBs (a sub-specialty within the broader Chinese-CB market).

## Academic / dissertation 可转债定价 references

| Author / Title | Source | Notes |
|----------------|--------|-------|
| 中国 PhD 可转债定价 dissertations | China National Knowledge Infrastructure (CNKI), 万方数据 | Search 可转债 + 定价 + 实证 — selected high-citation dissertations; cite individually after audit |
| 清华大学 五道口金融学院 / 北京大学 光华管理学院 master's theses | CNKI | Mid-depth Chinese-market empirical CB pricing studies |

**Acquisition action #3:** select 3-5 highest-cited (Google Scholar / CNKI) Chinese CB pricing dissertations, audit, and register.

## Acquisition priority

Ranked by combination of impact × ease of acquisition:

1. **Audit on-disk 安道全 3e (2023) PDF and 攻守 PDF** — immediate, no acquisition needed. Determines whether primary anchor list expands by 1 or 2.
2. **Exchange rule PDFs (SSE / SZSE / CSRC / CSDC)** — free, official, downloadable directly. Single afternoon's work.
3. **Sell-side annual CB strategy pack** — requires Choice/Wind subscription OR institution-public-research site access. Most CICC / CITIC reports are subscriber-only; some public releases are free.
4. **Chinese CB academic dissertations** — free via CNKI (requires institution subscription) or via author personal pages.
5. **HKEX listing rules** — free, downloadable. ONLY acquire if offshore CB in scope.

## Do NOT acquire as primary

- **易方达 / 中欧 / 富国 fund-house retail-investor CB education materials** — promotional content, not analytical depth.
- **可转债 microblog / wechat-public-account articles** — non-citable, ephemeral.
- **Schweser / Kaplan / Wiley CFA-prep CB sections** — exam prep, not anchor depth.
- **General Chinese fixed-income textbooks** (e.g., 央行金融研究所 textbooks) unless they contain a dedicated 可转债 chapter at academic-rigor depth.

## Cross-links to closed verticals

- 08 Convertible Bonds — the 24 CB cards already cite 安道全 2e; sell-side research + exchange rules deepen the China-specialty cards (`cb-china-trading-mechanics`, `cb-china-call-redemption-rules`, `cb-china-downward-conversion`) and may seed 3-5 NEW China-specialty cards.
- 06 Fixed Income — Chinese CB bond-floor reflects Chinese sovereign / corporate credit curves; cross-link to existing 06 cards on credit spreads.
- 07 Derivatives — Chinese CB embedded option uses A-share underlying with its own implied-vol surface and skew dynamics; cross-link to existing 07 Gatheral candidate.
- 03 FRA — Chinese GAAP (CAS 22 / CAS 37) mirrors IAS 32 closely on compound-instrument split; cross-link to the 03 CB-capped add-on.
- 01 Quant — CB cross-sectional factor scoring on Chinese A-share universe; cross-link to ESL extension.
- 09 PM — CB-arb portfolio construction on Chinese CB universe; cross-link to Grinold+Kahn 2e candidate.

## Records

- `.humanize/codex-cb-relevance-review/round-2-codex-output.md` — the Codex round that introduced this folder (see section D).
- `_corpus_planning/add_on_book_list_2026-05-18.md` — master roll-up.
- `Convertible_Bonds/targeted_books_Chinese/AGENTS.md` — original 安道全 + 攻守 metadata.

## Folder structure (proposed)

```
20_Chinese_Convertible_Bonds_Research/
├── _candidate_anchors.md            ← this file
├── sell_side_research/
│   ├── CICC/
│   ├── CITIC/
│   ├── Huatai/
│   ├── GF/
│   ├── Guotai_Junan/
│   ├── Haitong/
│   └── Industrial_Securities/
├── exchange_rules/
│   ├── CSRC/
│   ├── SSE/
│   ├── SZSE/
│   └── CSDC/
├── HKEX/                            ← only if offshore in scope
├── issuer_disclosures/              ← per-ticker prospectuses + event notices
│   └── <ticker>/
├── index_methodology/               ← CSI Convertible Bond Index methodology + constituents
├── rating_agency_reports/
│   ├── CCXI/                        ← 中诚信国际
│   ├── Lianhe/                      ← 联合资信
│   ├── Golden_Credit/               ← 东方金诚
│   └── Dagong/                      ← 大公国际
└── academic_dissertations/
```

(Subfolders are created lazily as PDFs are acquired.)
