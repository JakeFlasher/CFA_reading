# Source-Eligibility Matrix — Multi-Vertical Citation Scope

This matrix is the authoritative inventory of every source that any card
under `.claude/knowledge/<NN>_*/` may cite. Each row carries a `subcorpora`
column listing the two-digit topic numbers (`01..17`, mirroring
`_corpus_planning/02_recommended_books.md`) that are authorized to cite the
row. A card's subcorpus is read from the topic-prefixed directory under
`.claude/knowledge/`; a card under `.claude/knowledge/08_convertible_bonds/`
may cite a row only if the row's `subcorpora` set contains `08`. The
linter (`scripts/kb/lint_cards.py` CITE-012) and manifest builder
(`scripts/kb/build_manifest.py` `_validate_rows`) enforce this in
defense-in-depth.

### Per-subcorpus row scope

- Subcorpus 08 (Convertible Bonds) — complete vertical; all rows below
  authored by the AC-1..AC-13 closure carry `08`.
- Subcorpus 06 (Fixed Income & Credit) — opened by AC-20 (Round 5).
  Inherits CFA L1 (Vol.5 / combined PDF), Hull, and Lando from the 08
  cite-scope corpus by extending their `subcorpora` cells with `06`.
  Adds dedicated 06 rows for
  `06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf`
  (interest-rate model anchor) and
  `06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf`
  (counterparty-risk / CDS / XVA anchor; placement in 06 per DEC-12
  RESOLVED).
- Subcorpus 07 (Derivatives & Volatility) — opened by AC-28 (v2 Round 0);
  complete vertical as of v2 Round 21. Inherits the same shared anchors
  (Hull, Glasserman) from 06/08 by `subcorpora` extension. See the row
  cells below for the current authorized subcorpora list, which may
  have been extended further by later rounds.
- Subcorpus 09 (Portfolio Management & Asset Pricing) — opened by
  AC-34 (v3 Round 0). Inherits the CFA L1 combined-PDF (Vol.6 Readings
  48-51) by extending its `subcorpora` cell to `06, 07, 08, 09`. Adds
  dedicated 09 rows for
  `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf`
  (asset-pricing-theory anchor; primary only for cards declaring
  `CFA Relevance: extension` per DEC-16) and
  `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf`
  (market-efficiency / active-management anchor; primary only for
  efficient-markets / active-management extension cards per DEC-17;
  supporting role for CFA-core 09 cards).
- Subcorpus 05 (Equity) — opened by AC-50 (v4 Round 0). Inherits the
  CFA L1 combined-PDF (Vol.4 Equity readings) by extending its
  `subcorpora` cell to `05, 06, 07, 08, 09`; CFA Vol.4 plays the
  supporting role on every 05 card (the role is recorded in the 05
  source-role map, not on the matrix row, because the matrix row is
  the maximum slot a source may fill and the role-map narrows it
  per-card). Adds a dedicated 05 row for
  `05_Equity/Damodaran_Investment_Valuation_4ed.pdf` (valuation
  anchor; the sole `primary-damodaran` source for both CFA-core and
  extension cards under v4). The 05 source-role map mandates
  `Source Stance: primary-damodaran` on every 05 card; v3 stances
  (`primary-cfa` / `primary-cochrane` / `primary-pedersen` /
  `supporting-only`) and legacy stances (`theoretical` / `practitioner`
  / `mixed`) are rejected on 05 by the per-05-subcorpus FM006 branch
  in both validators (mirror of the v3 Round-12 per-09 branch).
- Subcorpus 03 (Financial Reporting & Analysis) — opened by AC-67
  (v5 Round 0). Inherits the CFA L1 combined-PDF (Vol.2 R15-R16 +
  Vol.3 R17-R26 per the on-disk Vol/Reading boundary verified in
  `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md`)
  by extending its `subcorpora` cell to `03, 05, 06, 07, 08, 09`. The
  matrix row's `primary_or_supporting: primary` cell records the
  maximum slot the CFA combined PDF may fill; the 03 source-role
  map narrows the role per-card. Under the v5 DEC-2 hybrid policy,
  the CFA combined PDF plays the **Primary** role on cards that
  declare `Source Stance: primary-cfa` (CFA-curriculum-anchored
  standards / mechanics cards, e.g. IFRS / US GAAP framework,
  inventory cost methods, depreciation, deferred tax, non-current
  liabilities), and the **Supporting** role on cards that declare
  `Source Stance: primary-penman` (analytical / extension cards
  whose Primary anchor is Penman 5ed but which still cite CFA Vol.2
  or Vol.3 readings to ground L1-LOS-aligned claims). Both role
  assignments are admissible against the matrix-level `primary`
  cell.

  Adds a dedicated 03 row for
  `03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf`
  (financial-statement-analysis anchor with `cfa_relevance_hint:
  core,extension` because Penman supports BOTH CFA-core analytical
  cards in Batches 2-3 AND extension valuation re-teach cards in
  Batch 4 per DEC-3). The per-03 FM006 branch in both validators
  admits exactly the v5 DEC-2 hybrid set (`primary-penman` /
  `primary-cfa`) and rejects all other stances on 03 cards: legacy
  `theoretical` / `practitioner` / `mixed` (admissible globally for
  06/07/08), v3 `primary-cochrane` / `primary-pedersen` /
  `supporting-only` (admissible globally for 09), v4
  `primary-damodaran` (admissible globally for 05).
- Subcorpus 01 (Quantitative Methods) — opened by v7 Round 0; complete
  vertical (13 cards). Anchored on `notes/CFA_note_2.ocr.pdf` pp.1-20
  with CFA L1 Vol.1 as supporting. The per-01 FM006 branch admits
  `primary-cfa` and `primary-cfa-notes` only.
- Subcorpus 17 (Cross-Cutting / Ethics & Professional Standards) —
  opened by v8 Round 0; complete vertical (16 cards). Anchored on
  CFA L1 Vol.6 Readings 56-60 with `notes/CFA_note_2.ocr.pdf` as a
  supporting source for the ethics-applicable pp.115-117 span. The
  per-17 FM006 branch admits `primary-cfa` and `primary-cfa-notes` only.
- Subcorpus 02 (Economics) — opened by v10 Round 0; complete vertical
  (29 cards). Tri-anchor inheritance: Mas-Colell+Whinston+Green (micro),
  Romer (macro), CFA L1 Vol.1+Vol.2 economics readings, plus
  `notes/CFA_note_2.ocr.pdf` pp.90-99. The per-02 FM006 branch admits
  `primary-mwg`, `primary-romer`, `primary-cfa`, and `primary-cfa-notes`.
- Subcorpus 11 (Risk Management) — opened by v11 Round 0; complete
  vertical (23 cards). Hybrid anchor: McNeil+Frey+Embrechts 2015 as
  the academic primary, CFA L1 Vol.6 Reading 51 as the curriculum
  primary, and `notes/CFA_note_2.ocr.pdf` pp.81-88 as the notes primary.
  The per-11 FM006 branch admits `primary-mcneil`, `primary-cfa`, and
  `primary-cfa-notes`. Crepey+Bielecki+Brigo at row 172 is shared
  supporting for 06 and 11 (only on the portfolio-XVA / aggregation card).
- Subcorpus 10 (Behavioral Finance) — opened by v12 Round 0;
  vertical-in-progress. Tetra-anchor inheritance per DEC-1 RESOLVED:
  Shleifer 2000 *Inefficient Markets* (row 223) and Gennaioli+Shleifer
  2018 *A Crisis of Beliefs* (row 224) as the academic primaries;
  CFA L1 combined PDF (row 210, extended in v12 Track-B (a) to add
  10) as admit-only-defensive primary; `notes/CFA_note_2.ocr.pdf`
  (row 217, extended in v12 Track-B (a') to add 10) as
  admit-only-defensive primary (per the Track-B (a'') OCR audit
  documented in `_corpus_planning/08_subcorpus_10_stance_vocabulary.md`).
  Hart+Mas-Colell at row 222 is shared supporting for 02 and 10
  (only on the 2-3 adaptive-strategies / regret-matching cards).
  The per-10 FM006 branch (lands in v12 M1) admits `primary-shleifer`,
  `primary-gennaioli-shleifer`, `primary-cfa`, and `primary-cfa-notes`.
- The remaining 6 subcorpora are empty as of v12 Round 0: `04`
  (Corporate Finance — v13 target), `12` (Alternative Investments —
  v14 target), `13` (Wealth and Institutional), `14` (Microstructure
  and Trading), `15` (Performance and Attribution), `16` (ESG). The
  v12 Track-B (a) CFA L1 row extension pre-authorizes `04` and `12`
  so v13 / v14 can launch without an additional matrix-edit round.
  The remaining 4 (13/14/15/16) require sourcing-design rounds that
  are deferred to a post-v14 phase.

## Matrix preamble

### Path conventions

- `path` is repo-relative, recorded exactly as the file appears on disk
  (Unicode-preserving, including non-ASCII Chinese filenames).
- `audit_rating` is the most-recent verdict from
  `tools/audit_pdf_quality.py`. Re-run after any source replacement.
- `quotable` ∈ {`yes`, `no`}. A `no` value is binding: the card linter and
  manifest builder reject any card citing a `no`-row source.
- `primary_or_supporting` records what role the source may play in a card:
  `primary` (allowed in `Primary raw source:`), `supporting` (allowed only in
  `Supporting sources:`), or `n/a` for non-quotable rows.
- `cfa_relevance_hint` is advisory: it suggests the most likely
  `CFA Relevance:` value for cards anchored on this source. Cards still
  declare their own value; the hint is not authoritative.
- `source_sha256` is the SHA256 of the on-disk file at row-creation time. The
  matrix-build script flags mismatches on re-run; mismatched rows trigger the
  AC-9.2 retraction policy when the manifest pipeline lands.

### CFA L1 combined-PDF disambiguation (AC-2.1)

The combined `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` is a
4353-page concatenation of six volumes from a single iLovePDF merge job. Cards
MUST cite this source with a volume-qualified page reference using the
`Vol.<N>/pp.<P-Q>` convention, e.g.:

    Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.5/pp.123-145

A bare `pp.123-145` against this combined PDF is REJECTED by the linter as
ambiguous (cf. AC-2.1 negative test). Volume-internal page numbers refer to
the volume's own front-matter-relative pagination as printed in the PDF, not
to the combined-document offset.

Volume scopes (for orientation; the linter does not enforce these — citations
record the publisher-printed volume page number):

| Volume | Topic Areas |
|--------|-------------|
| Vol.1  | Quantitative Methods; Economics |
| Vol.2  | Economics (cont.); Financial Reporting and Analysis |
| Vol.3  | Financial Reporting and Analysis (cont.); Corporate Finance |
| Vol.4  | Equity; Fixed Income (intro) |
| Vol.5  | Fixed Income (full); Derivatives |
| Vol.6  | Alternative Investments; Portfolio Management; Ethics |

(Convertible bonds are introduced in Vol.5 within the Fixed Income coverage and
referenced again in Vol.5/Derivatives.)

### EPUB-blacklist provenance

Per **DEC-2** (recorded in `plans/cfa-quick-read-kb-plan.md`), EPUBs are
entirely non-quotable. Both EPUB rows below are recorded with `quotable: no`
and a "EPUB-blacklist per DEC-2" rationale. This is reflected in `CLAUDE.md`
Critical Rule 4 (extended) and enforced by `scripts/kb/lint_cards.py` (AC-4.2)
and `scripts/kb/build_manifest.py` (AC-9 defense-in-depth). EPUBs remain in
the corpus as future-research assets; replacement by a clean publisher PDF
edition is a future-research task that, when complete, would re-open the
matrix row to `quotable: yes`.

---

## Matrix

| path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
|------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
| `Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf` | PDF | Calamos 2003 1ed | GOOD (1462.1 cpp) | `pp.<N-M>` | yes | primary | extension | `451d42bb0af94463ff9d6fc7c5b51255f5e679f04881bc2c79ecfabbd2b4ce44` | 08, 06 |
| `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf` | PDF | DeSpiegeleer 2014 1ed | GOOD (1599.8 cpp) | `pp.<N-M>` | yes | primary | extension | `77fa249333c62f3adeea85ed06c590b501c7ef23a2ff643d06d170a73c290931` | 08 |
| `Convertible_Bonds/classic_books_CB_english/Maitland_Nelson_Partlow_2022_Convertible_Securities.epub` | EPUB | Maitland 2022 1ed | FORMAT_NOT_AUDITABLE | n/a | no | n/a | n/a | `65bd8c5d2f128aba34772dbc81c279de9d89156c113136665a492dd41bec1622` | 08 |
| `Convertible_Bonds/classic_books_CB_english/Philips_1997_Convertible_Bond_Markets.pdf` | PDF | Philips 1997 1ed | GOOD (1109.5 cpp) | `pp.<N-M>` | yes | supporting | extension | `f6250d54fc5d7524bc6ef4e0a53b16dcbe99515ef35dd70eea2af2f0bd549000` | 08 |
| `Convertible_Bonds/classic_books_CB_english/Thorp_Kassouf_1967_Beat_the_Market.pdf` | PDF | Thorp+Kassouf 1967 1ed | GOOD (1008.4 cpp) | `pp.<N-M>` | yes | supporting | extension | `eaa956dcf45bf5c6cae4843526fe4cd349eb83ef110209696690cfe8d954560b` | 08 |
| `Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf` | PDF | Zubulake 1ed | GOOD (1008.0 cpp) | `pp.<N-M>` | yes | supporting | extension | `04a9ab7722e902bb3da53dcdce57dbc80d341b4643973943792b64fdc88bd5b2` | 08 |
| `Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` | PDF | Glasserman 2003 1ed | GOOD (1704.1 cpp) | `pp.<N-M>` | yes | primary | extension | `0412e55b00cbdd5c314d243b6b5ac2f18b68ed6c8cfbc2cf234e8369b0dadb97` | 07, 08 |
| `Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf` | PDF | Hull (no edition tag in filename; treat as Hull recent) | GOOD (2026.8 cpp) | `pp.<N-M>` | yes | primary | core | `8bc6e2f04fad95e4eeb40d0526219ba5f9228ee3d2ea3eaaf80870bdf7ccb482` | 06, 07, 08 |
| `Convertible_Bonds/classic_pricing_books_english/Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf` | PDF | Koziol 2004 1ed | GOOD (2009.3 cpp) | `pp.<N-M>` | yes | primary | extension | `3419783935dc7f769f1923f15bda18624ffa9b36c6c62d11a5fbe14c811b0dd6` | 08 |
| `Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf` | PDF | Lando 2004 1ed | GOOD (1745.9 cpp) | `pp.<N-M>` | yes | primary | adjacent | `e2dce9ce7aa66a57f33ffe8f5639dcca7cd2ca453536c67fda58307e61e974ac` | 06, 08 |
| `Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf` | PDF | 安道全 2014 2ed | OK (594.4 cpp) | `pp.<N-M>` | yes | primary | extension | `905fddd62ffb656f6f1004e768054d8dd96b4c6095acb1ee2a0c102df2680f46` | 08 |
| `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.epub` | EPUB | 攻守 1ed | FORMAT_NOT_AUDITABLE | n/a | no | n/a | n/a | `962e7e67574832cf9a3f54c63374e8930d478b1034e7d38e8de47bdd88be5886` | 08 |
| `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf` | PDF | 安道全 2023 3ed | OK (529.8 cpp) | `pp.<N-M>` | yes | primary | extension | `94a072d2f9fd8e6aded27a7b4d44b4967b49407b09ff9898ca756c9f1e9aee49` | 08 |
| `Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf` | PDF | 攻守 1ed (PDF; EPUB-derived, Stage-B canary passed v13a Round 0) | OK (668.6 cpp) | `pp.<N-M>` | yes | primary | extension | `e714e7459f99dfac9076ebc90a3ed5cffa3970e1bce1d3896b11fea94b58bffb` | 08 |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSRC/csrc-disclosure-standard-no-60.pdf` | PDF | CSRC Disclosure Standard No. 60 (上市公司向不特定对象发行证券募集说明书) | OK (479.3 cpp) | `pp.<N-M>` | yes | primary | extension | `f07427fb1f9f6cb700dbda4f61b604fb882b4b919f41d808aa20c60a412b80f7` | 08 |
| `20_Chinese_Convertible_Bonds_Research/court_judicial/spc-bond-disputes-symposium-2020.pdf` | PDF | Supreme People's Court 全国法院审理债券纠纷案件座谈会纪要 (2020) | GOOD (1025.5 cpp) | `pp.<N-M>` | yes | supporting | extension | `908248eb7306865b4ad658177c154c27a64614aa4af35ed2b74659044acd0b2e` | 08, 11, 06 |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` | PDF | Dajia AM Credit Eval, NAFMII journal 2024 Vol.142 (李苍慧, 李志博, 刘德元, 张承刚) | GOOD (1298.1 cpp) | `pp.<N-M>` | yes | primary | extension | `ef6ef91663d4e9beb9cdad93975e4c9c98c324365a3e0f1d5535f5ad65bdc719` | 08, 11, 06 |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` | PDF | Lianhe Ratings 2025 (杨学慧, 王阳) 可转债风险重构与应对 | GOOD (998.2 cpp) | `pp.<N-M>` | yes | primary | extension | `05ecb97d302d570cb47596126df2230309399433fd4643d931fd213973e759af` | 08, 11, 06 |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/SSE/sse-cb-rules-compilation.pdf` | PDF | SSE 可转换公司债券相关规定汇编 (2022-) | OK (588.7 cpp) | `pp.<N-M>` | yes | primary | extension | `8143ac4584cce5ddf5a299f4e1432f4037cd431799ac6ac7b53d1cba602d98cf` | 08 |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf` | PDF | SZSE 可转换公司债券交易实施细则 (2022 final, 深证上[2022]719号) | OK (478.3 cpp) | `pp.<N-M>` | yes | primary | extension | `f6ace7794ec6471905cd150048115eda3b1b7e5bc34c56dec223a568128fd183` | 08 |
| `20_Chinese_Convertible_Bonds_Research/academic_papers/SJTU_Antai/zhang-feng-cb-investment-strategy-2014.pdf` | PDF | SJTU Antai 张宁+冯芸 2014 《可转换债券投资策略研究分析》 | GOOD (1152.9 cpp) | `pp.<N-M>` | yes | primary | extension | `1470b04d3bc7cc960e89c795596d54fff491d67fca7564ac6ca445382dd855e3` | 08 |
| `20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch28-convertible-debt.pdf` | PDF | HKEX Main Board Listing Rules Ch.28 Convertible Debt Securities (current PDF) | GOOD (1044.5 cpp) | `pp.<N-M>` | yes | primary | extension | `5ccaa1dc05076a0973d381bb4128239970317086003c301cf851e50a8afdf74f` | 08 |
| `20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch16-convertible-equity.pdf` | PDF | HKEX Main Board Listing Rules Ch.16 Convertible Equity Securities (current PDF) | GOOD (1167.0 cpp) | `pp.<N-M>` | yes | primary | extension | `9bbf231f3ccf238ae900d6f03860937d4800b38d304896429c9f40d234bc69b9` | 08 |
| `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` | PDF (combined) | CFA 2022 L1 | GOOD (2178.9 cpp) | `Vol.<N>/pp.<P-Q>` (per AC-2.1) | yes | primary | core | `ea788e3c4d0f2538c3424643f2478b1b78a8478c5217e28d2d2df73364254580` | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 17 |
| `03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf` | PDF | Penman 2013 5ed | GOOD (2406.0 cpp) | `pp.<N-M>` | yes | primary | core,extension | `70f51ee693949a6810f3f42960ae162505723040267bbf4ab1f7d7720d673522` | 03 |
| `03_Financial_Reporting_Analysis/Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf` | PDF | Kieso+Weygandt+Warfield 2020 4ed IFRS (Wiley, ISBN 9781119607519) | GOOD (1676.6 cpp) | `pp.<N-M>` | yes | primary | extension | `1d1fe248aeff5c44e1850c3477ab769b030bfdb10471a8a022bb98f64f348788` | 03 |
| `03_Financial_Reporting_Analysis/HKICPA_HKAS_32_Financial_Instruments_Presentation_2022.pdf` | PDF | HKICPA HKAS 32 Financial Instruments: Presentation, revised July 2019/August 2022 (Hong Kong Institute of Certified Public Accountants; contains IFRS Foundation copyright material — Hong Kong-aligned with IAS 32) | GOOD (2765.6 cpp) | `pp.<N-M>` | yes | primary | extension | `8768bf5dcafb4c3e1e3ea33db9d62aab4af4b2a4d2fc69885a2fa644e1051b9d` | 03 |
| `03_Financial_Reporting_Analysis/HKICPA_HKFRS_9_Financial_Instruments_2024.pdf` | PDF | HKICPA HKFRS 9 Financial Instruments, revised August 2022/May 2024 (Hong Kong Institute of Certified Public Accountants; contains IFRS Foundation copyright material — Hong Kong-aligned with IFRS 9) | GOOD (3395.6 cpp) | `pp.<N-M>` | yes | supporting | extension | `05c44088860193959ddf87daf6f409ebbd0804d9ad34d7f13abf3cd201c0c81e` | 03 |
| `03_Financial_Reporting_Analysis/HKICPA_HKFRS_7_Financial_Instruments_Disclosures_2018.pdf` | PDF | HKICPA HKFRS 7 Financial Instruments: Disclosures, revised December 2016/September 2018 (Hong Kong Institute of Certified Public Accountants; contains IFRS Foundation copyright material — Hong Kong-aligned with IFRS 7) | GOOD (2882.6 cpp) | `pp.<N-M>` | yes | primary | extension | `ddf96dc8aa9cec955f9a93159155dd790257bc3c7cb0af0c8ad48dd6dd6638f6` | 03 |
| `03_Financial_Reporting_Analysis/Robinson_Henry_Pirie_Broihahn_2020_International_FSA_4ed.pdf` | PDF | Robinson+Henry+Pirie+Broihahn 2020 4ed (Wiley/CFA Institute, ISBN 9781119628057) | GOOD (2284.5 cpp) | `pp.<N-M>` | yes | supporting | extension | `a54c1a2f19bcb4beb860f7eaa2b31bb1ae572d5e7cc296b5847f389255e2af9a` | 03 |
| `03_Financial_Reporting_Analysis/White_Sondhi_Fried_2003_Analysis_and_Use_of_Financial_Statements_3ed.pdf` | PDF | White+Sondhi+Fried 2003 3ed (Wiley, ISBN 9780471375944) | GOOD (2970.3 cpp) | `pp.<N-M>` | yes | supporting | extension | `90d289911c2f3040e68481d9e813952e487b458e39e95b5e4d2c31ef92820315` | 03 |
| `03_Financial_Reporting_Analysis/Schilit_Perler_2018_Financial_Shenanigans_4ed.pdf` | PDF | Schilit+Perler 2018 4ed Financial Shenanigans (McGraw-Hill, ISBN 9781260117264) | GOOD (1553.0 cpp) | `pp.<N-M>` | yes | supporting | extension | `f0c7a7442e7d3c27ce8db507f3bb311146525295399c70579376580eeeb91dbd` | 03 |
| `03_Financial_Reporting_Analysis/Stickney_Brown_Wahlen_2013_FRA_and_Valuation_8ed.pdf` | PDF | Stickney+Brown+Wahlen 2013 8ed FRA and Valuation (Cengage, ISBN 9781285190907) | GOOD (3592.1 cpp) | `pp.<N-M>` | yes | supporting | extension | `a156a4956170c366ec34f5d55fbcbb67e7d11d6aba7cffc6340e528030c729e9` | 03 |
| `05_Equity/Damodaran_Investment_Valuation_4ed.pdf` | PDF | Damodaran 2012 4ed | GOOD (1639.6 cpp) | `pp.<N-M>` | yes | primary | core | `0d68f0e02293970c2e104bb7662becbd8f04d322382b572b358cb1c5944b8869` | 05 |
| `06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf` | PDF | Brigo+Mercurio 2006 2ed | GOOD (1612.0 cpp) | `pp.<N-M>` | yes | primary | core | `80fb83bae476a24b2c924353db0a359b7da13419b9cb36f1e27aa7ffb6a9921a` | 06 |
| `06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf` | PDF | Crepey+Bielecki+Brigo 2014 1ed | GOOD (1011.0 cpp) | `pp.<N-M>` | yes | primary | adjacent | `e3b85399739c9eb9f6a735d1abe1653af5d66dccc824c74689c110433f9fd319` | 06, 11 |
| `09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf` | PDF | Cochrane 2005 Revised | GOOD (1575.4 cpp) | `pp.<N-M>` | yes | primary | extension | `f0be9ff29eee782b5e5bc23b6e27083f1d1df5ecb4707ce430923f26ab54defb` | 09 |
| `09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf` | PDF | Pedersen 2015 1ed | GOOD (2009.2 cpp) | `pp.<N-M>` | yes | primary | extension | `a614f7e5919482c80cad4374c4648629ff91d5ade9279f9489c52a5ed08c93a7` | 09 |
| `notes/CFA_note_2.ocr.pdf` | PDF | CFA_note_2 personal study notes (iOS scan, OCR'd 2026-05-14 via paddleocr PP-OCRv5, full 119pp) | GOOD (1683.2 cpp) | `pp.<N-M>` | yes | primary | core | `e1dd88c9c0311dda138f9c6dd492adc04a45881e962426139d6b1e0fdd2610ec` | 01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 17 |
| `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf` | PDF | Mas-Colell+Whinston+Green 1995 1ed | GOOD (2588.5 cpp) | `pp.<N-M>` | yes | primary | extension | `5f844e2683afb94534c89a98a88c0540bfecaeeb45f3d91dac953a62858d1cde` | 02 |
| `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf` | PDF | Romer 5ed (©2019, McGraw-Hill) | GOOD (2029.0 cpp) | `pp.<N-M>` | yes | primary | extension | `06471711321a8ddf27d0cffccbea08ba460f08f7f5739039a209466e0887329d` | 02 |
| `02_Economics/Cochrane_Fiscal_Theory_of_the_Price_Level.pdf` | PDF | Cochrane 2023 1ed | GOOD (2398.8 cpp) | `pp.<N-M>` | yes | supporting | extension | `ced5c9e26633eca1c673c4c734e8a945f44ab186cd81bee1ba3d42c077dc14af` | 02 |
| `02_Economics/MasColell_General_Equilibrium_and_Game_Theory.pdf` | PDF | Mas-Colell collected lectures / GE+game-theory compilation (publisher edition not in filename) | GOOD (1967.2 cpp) | `pp.<N-M>` | yes | supporting | extension | `969eb3333a6711b7e5f63bc6c20899050681e3f544652d78041ff0469e3d69e7` | 02 |
| `02_Economics/Hart_MasColell_Simple_Adaptive_Strategies_Regret_Matching.pdf` | PDF | Hart+Mas-Colell game-theory collected papers (regret-matching anchor) | GOOD (1515.3 cpp) | `pp.<N-M>` | yes | supporting | extension | `13b02d76041ee7c8aedcec1b5a4ac458062808b0f0926d1433979bb7c0614e83` | 02, 10 |
| `10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf` | PDF | Shleifer 2000 1ed | GOOD (1831.8 cpp) | `pp.<N-M>` | yes | primary | extension | `108518d6509734b08c988b87adc91e762a6fd7a3a406ec3d8e024ef44990680f` | 10 |
| `10_Behavioral_Finance/Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf` | PDF | Gennaioli+Shleifer 2018 1ed | GOOD (1499.0 cpp) | `pp.<N-M>` | yes | primary | extension | `fdcc6c9a4167824c0a5282b1d69e74680da9c016daacfc42eeae5071e77c33f2` | 10 |
| `11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf` | PDF | McNeil+Frey+Embrechts 2015 Revised Edition | GOOD (2220.8 cpp) | `pp.<N-M>` | yes | primary | extension | `75ad995464da51e83023d08886c3325c22de8bd2cd6d5cf27da32329882c4205` | 11 |
| `CFA_Program_Curriculum/CFA_2023_Level_II_Volumes_1-6.pdf` | PDF (combined) | CFA 2023 L2 | GOOD (2405.8 cpp) | `Vol.<N>/pp.<P-Q>` (per AC-2.1) | yes | supporting | extension | `8012cd0cc29d6976defac87db8dc972125042311df8a76a638ff5fcd96285a6e` | 13, 15, 16 |
| `CFA_Program_Curriculum/CFA_2022_Level_III_Volumes_1-6.pdf` | PDF (combined) | CFA 2022 L3 | GOOD (1172.0 cpp) | `Vol.<N>/pp.<P-Q>` (per AC-2.1) | yes | supporting | extension | `983d0efd263e4f681f920ede32914cdb53a95a06b51820de4a63c0f6a745c974` | 13, 15, 16 |
| `notes/CFA_note_2.pdf` | PDF | CFA_note_2 raw iOS scan (pre-OCR; iOS 18.6.2 Quartz PDFContext; SCAN 0.4 cpp; use `notes/CFA_note_2.ocr.pdf` for citations) | SCAN (0.4 cpp) | n/a | no | n/a | n/a | `71fdb651d89ec9798a73bc45fe1c2c371e0e6aef90570f2a0e03033a22d92bef` | 01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 17 |
| `01_Quantitative_Methods/ESLII_print12_toc.pdf` | PDF | Hastie+Tibshirani+Friedman ESL 2e 2009 *The Elements of Statistical Learning* (Springer; Stanford free PDF) | GOOD (1589.8 cpp) | `pp.<N-M>` | yes | primary | extension | `8d098d65cf53925ba0fc13a52a2790d48a32433223cbd876d0a527cd1afe2e0f` | 01 |
| `01_Quantitative_Methods/Analysis of Financial Time Series.pdf` | PDF | Tsay 3e 2010 *Analysis of Financial Time Series* (Wiley) | GOOD (1691.2 cpp) | `pp.<N-M>` | yes | primary | extension | `74aa0ed304b19db6149b78b1b1586c1d56e1b14430fb6aa7e3dfa84dd4d37c33` | 01 |
| `01_Quantitative_Methods/Multivariate Time Series Analysis (Ruey S. Tsay) (z-library.sk, 1lib.sk, z-lib.sk).pdf` | PDF | Tsay 1e 2014 *Multivariate Time Series Analysis: With R and Financial Applications* (Wiley) | GOOD (1345.8 cpp) | `pp.<N-M>` | yes | supporting | extension | `1ff6ca943532e358de2f6a231d5e05d3d8a51eff2f38e40849ff598c6c8cb380` | 01 |
| `01_Quantitative_Methods/Introductory Econometrics A Modern Approach, 8e (Jeffrey M. Wooldridge) (z-library.sk, 1lib.sk, z-lib.sk).pdf` | PDF | Wooldridge Intro Econometrics 8e (Cengage) | GOOD (3508.5 cpp) | `pp.<N-M>` | yes | primary | extension | `18f66568ebd1d18dbd849c38f418cd5e628422fddc91809bd3ae1961478a50c9` | 01 |
| `01_Quantitative_Methods/William H. Greene - Econometric Analysis Global Edition (2019, Pearson-prentice Hall) - libgen.li.pdf` | PDF | Greene Econometric Analysis 8e Global Edition 2019 (Pearson-prentice Hall) | GOOD (2175.8 cpp) | `pp.<N-M>` | yes | primary | extension | `1f26823a974d3256488d36bfdf290042fb7e257ad82880579418355546ec642a` | 01 |
| `01_Quantitative_Methods/ISLP_website.pdf` | PDF | James+Witten+Hastie+Tibshirani+Taylor ISLP 2e 2023 *Introduction to Statistical Learning with Python* (Springer; statlearning.com free PDF; DEC-6: Python edition canonical, R-edition citations excluded) | GOOD (1834.1 cpp) | `pp.<N-M>` | yes | primary | extension | `278d3bdd49a8a480c2ff8e03245822caad8a3a48e81afd6d039c52c8fc13ad60` | 01 |
| `01_Quantitative_Methods/Econometric Analysis of Cross Section and Panel Data, 2ed (Wooldridge J.M.) (z-library.sk, 1lib.sk, z-lib.sk).pdf` | PDF | Wooldridge Cross/Panel 2e 2010 (MIT Press); REPLACE-PENDING: SCAN 0.0 cpp (Network ScanGear Ver.2.21); sourcing clean MIT Press 2010 publisher PDF required before citation | SCAN (0.0 cpp) | n/a | no | n/a | n/a | `0637f1f78f1d32fc4a56cb3209657ae2090b81ab1a299b1f2bb151bf39de1ce6` | 01 |
| `06_Fixed_Income_and_Credit/Wiley Finance  Fixed Income Securities  Tools for Todays Markets (University Edition) (3rd Edition) (Tuckman, Bruce(Author)) (z-library.sk, 1lib.sk, z-lib.sk).pdf` | PDF | Tuckman+Serrat 2011 3ed (Wiley University Edition) | GOOD (1669.3 cpp) | `pp.<N-M>` | yes | primary | core,extension | `c56dabe0a9be2711ecf363864305d0787ed26b8ab1d2e8991071961bd4a235df` | 06 |
| `06_Fixed_Income_and_Credit/Fixed income securities  valuation, risk, and risk management (Veronesi, Pietro) (z-library.sk, 1lib.sk, z-lib.sk).pdf` | PDF | Veronesi 2010 1ed (Wiley) | GOOD (1654.8 cpp) | `pp.<N-M>` | yes | supporting | extension | `3184c72bf1f1fce4c3e7cdc3ac914df7f9794b3dc5b993c017e0c0e2de575e2b` | 06 |
| `06_Fixed_Income_and_Credit/The handbook of fixed income securities..pdf` | PDF | Fabozzi (ed.) 2012 8ed (McGraw-Hill Handbook) | GOOD (1928.1 cpp) | `pp.<N-M>` | yes | supporting | core,extension | `ece05686d3cfbf45c2239ab0966bdfc0cf002b20d04c7f3964afd664a3f8b19f` | 06, 04, 12 |
| `06_Fixed_Income_and_Credit/[Financial Management Association Survey and Synthesis] Andrew Davidson, Alexander Levin - Mortgage Valuation Models_ Embedded Options, Risk, and Uncertainty (2014, Oxford University Press) - libgen.li.pdf` | PDF | Davidson+Levin 2014 1ed (Oxford University Press, FMA Survey and Synthesis Series) | GOOD (1742.6 cpp) | `pp.<N-M>` | yes | primary | extension | `8be0f4b0ba0729c303f93180e44938d96ec83b4e577108888c538b7c71f70d40` | 06 |
| `06_Fixed_Income_and_Credit/Darrell Duffie_ Kenneth J. Singleton - Credit Risk_ Pricing, Measurement, and Management (2012, Princeton University Press) [10.1515_9781400829170] - libgen.li.pdf` | PDF | Duffie+Singleton 2003 1ed (Princeton; 2012 reprint with DOI 10.1515/9781400829170) | GOOD (1787.9 cpp) | `pp.<N-M>` | yes | supporting | extension | `63ff55632b1c02e2a91423c2a18d52e06087a05190a73c1b9f81fb1e267eda60` | 06, 11 |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/PBOC/pboc-asset-management-guiding-opinions-2018.pdf` | PDF | PBOC 资管新规 银发〔2018〕106号 (hffunds.cn text mirror; same banfa[2018]106号 doc) | GOOD (808.8 cpp) | `pp.<N-M>` | yes | supporting | extension | `12268147ec675bcc7ae36587e901d4c4d3917c96094a77b28203d6bf5271df10` | 08 |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf` | PDF | CSDC Shanghai 结算账户管理及资金结算业务指南 (Nov 2023) | OK (553.6 cpp) | `pp.<N-M>` | yes | primary | extension | `38c473be5d39224f6cb493381a85c964addb48e761c7dc9748d78616a8ddbd47` | 08 |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf` | PDF | CSDC Shenzhen 证券发行人业务指南 (Mar 2025) | OK (484.3 cpp) | `pp.<N-M>` | yes | primary | extension | `7b29723f2963aaf895ee15daa056367c08a80f9c4a4e817fdad89febb0162292` | 08 |
| `20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf` | PDF | SZSE 上市公司自律监管指引第15号——可转换公司债券 (2025年修订) | OK (501.5 cpp) | `pp.<N-M>` | yes | primary | extension | `5a8886f38655f8c05833d1ffd6ebd76096c0b055226cd4789d800f4115536813` | 08 |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-2025-annual-bond-market-development-report.pdf` | PDF | 联合资信 2025 年债券市场发展报告 | GOOD (856.7 cpp) | `pp.<N-M>` | yes | supporting | extension | `3a7f1484a440713cadf423dde2447830c6aa2ab390784a88a0708b993db6f9d8` | 08, 11 |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-2025-h1-default-review-h2-outlook.pdf` | PDF | 联合资信 2025 H1 中国债券市场违约回顾与下半年展望 | GOOD (912.6 cpp) | `pp.<N-M>` | yes | supporting | extension | `4a3c9f4162f0cb85476a0f32d5df58699e1de7ea0756d70287cf661ab44bc8e5` | 08, 11 |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-credit-risk-analysis-and-resolution-research.pdf` | PDF | 联合资信 可转债信用风险分析与化解研究 | GOOD (1027.9 cpp) | `pp.<N-M>` | yes | supporting | extension | `f2ee485894a27faf4707a5536fde2296dfee5ce110419e60600a6e3eaf808d5c` | 08 |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII/nafmii-2025-china-bond-market-reform-development-report.pdf` | PDF | NAFMII 中国债券市场改革发展报告 (2025) | OK (511.1 cpp) | `pp.<N-M>` | yes | supporting | extension | `b5b9fc5acf6cda26807473c00dd04840b45b2ac914e2016cd79beb5c7a15d918` | 08 |
| `20_Chinese_Convertible_Bonds_Research/sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf` | PDF | 中国银河证券 公募基金产品适当性风险等级 (2025-10-29 版) | OK (556.6 cpp) | `pp.<N-M>` | yes | primary | extension | `6768f067aad63e3e34630c182a078ed2f4ab32c87a76ce6dbcb6ada44aaa8c9d` | 08 |
| `20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf` | PDF | Clifford Chance Guide to Equity-Linked Products in Asia Pacific 2e (Feb 2025) | GOOD (2510.4 cpp) | `pp.<N-M>` | yes | primary | extension | `baa4ea45898c4da199a4fe89f9b2ec7ac70759520fc5444a203abb51a21c47f5` | 08 |

## Notes

- Hull edition: filename does not record the edition. The DeSpiegeleer book
  references Hull 6ed/7ed (2009/2014 era); citations should record `Hull (Yyyy)
  §<N>` based on the in-text title-page edition when first opened. Update this
  row's `edition` field after first inspection.
- Calamos / DeSpiegeleer / Koziol are the deepest convertible-vertical
  primaries; Hull and Lando are the theoretical anchors for the embedded-option
  and credit-spread machinery respectively.
- Philips, Thorp+Kassouf, Zubulake serve as historical and cross-jurisdictional
  supporting references — useful for context but rarely the primary anchor.
- 安道全 is the sole quotable Chinese-market source after the EPUB-blacklist
  decision (DEC-2). Its `OK` rating reflects two-column layout that confuses
  `pdftotext`; the text layer is intact, just less dense per page.
- **Round 4 role upgrades** (Codex Round-4 final-review REQUIRED_CHANGE 1):
  Glasserman, Lando, and 安道全 were upgraded from `supporting` to `primary`
  because the deepest specialty cards anchor on them: `cb-monte-carlo-pricing.md`
  uses Glasserman as its definitional anchor for path simulation and the
  Longstaff-Schwartz regression; `cb-credit-spread-machinery.md` and
  `cb-default-and-recovery.md` use Lando as the canonical reduced-form-credit
  reference; the three China cards
  (`cb-china-trading-mechanics.md`, `cb-china-call-redemption-rules.md`,
  `cb-china-downward-conversion.md`) anchor on 安道全 as the only quotable
  Chinese-market practitioner source. The matrix's `Primary raw source:`-vs-
  `Supporting sources:` convention from line 20-22 still holds; these three
  rows are now legitimately `primary` for the specialty cards that depend on
  them.
- **v3 AC-34 09 rows** (Cochrane and Pedersen role policy): both rows are
  recorded as `primary` in the `primary_or_supporting` column because the
  matrix-level role records the maximum slot a source may fill, but the
  effective role for a given 09 card is constrained by the source-role map
  (`.claude/knowledge/09_portfolio_management_and_asset_pricing/_source_role_map.md`)
  and the 09 style guide's SOURCE-ROLE-POLICY (`primary-cfa` for L1-core
  cards; `primary-cochrane` only for asset-pricing-theory extension cards;
  `primary-pedersen` only for market-efficiency / active-management
  extension cards). A 09-card declaring CFA Relevance `core` and Source
  Stance `primary-cochrane` or `primary-pedersen` is rejected by AC-35
  closure review even though the matrix permits the role; the source-role
  map narrows the matrix's permissive row to a per-card constraint.
- **v9 AC-1 batch (11 new rows)**: Registers the 8 substantive Tier-1 anchors
  on disk plus the CFA L2 / L3 combined PDFs plus the raw-scan
  `notes/CFA_note_2.pdf`. Matrix grows from 20 → 31 data rows. Per v9 DEC-2,
  the CFA L2 (2023) and L3 (2022) combined PDFs are registered as
  `primary_or_supporting: supporting` with `subcorpora: 13, 15, 16` only
  (the verticals where L2 / L3 is natural curriculum context); no current
  L1 card may cite them — CITE-012 enforces this when a card outside
  {13, 15, 16} declares a `Primary raw source:` matching either L2 / L3
  row. The raw-scan `notes/CFA_note_2.pdf` is `quotable: no` per the
  iOS-Quartz SCAN audit (0.4 cpp); CITE-003 enforces non-citation. The
  OCR-derivative `notes/CFA_note_2.ocr.pdf` row remains the only quotable
  CFA-notes source. The 5 economics anchors (Mas-Colell Micro and GE +
  Romer 5ed + Cochrane FTP + Hart+Mas-Colell adaptive-strategies) and
  the 2 behavioral anchors (Shleifer 2000 + Gennaioli+Shleifer) and
  the 1 risk-management anchor (McNeil+Frey+Embrechts QRM) are registered
  ahead of subcorpus 02 / 10 / 11 vertical authoring planned for v11 +.

## Re-running

To re-validate this matrix on demand:

    python3 tools/audit_pdf_quality.py Convertible_Bonds/ --audit-epub
    python3 tools/audit_pdf_quality.py CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf

After any PDF replacement (e.g. sourcing a clean Hull edition from the
publisher), re-run audit, recompute SHA256, and update both the
`audit_rating` and `source_sha256` columns. The card linter (`AC-4`) and
manifest retraction policy (`AC-9.2`) trigger from this matrix.
