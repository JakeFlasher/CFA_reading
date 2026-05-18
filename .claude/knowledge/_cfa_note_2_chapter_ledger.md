# CFA_note_2.pdf Chapter Ledger

Auxiliary `_*.md` artifact (skipped by `scripts/kb/lint_cards.py` and
`scripts/kb/build_manifest.py` per the underscore-prefix exclusion
convention, mirroring `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md`).

This ledger maps every chapter of `notes/CFA_note_2.ocr.pdf` (the OCR'd
derivative of the original iOS-scanned `notes/CFA_note_2.pdf`) to:

- `pdf_pp` — the inclusive 1-based PDF page range the chapter occupies.
- `intended_subcorpus` — the canonical CFA L1 topic area where the
  chapter's distilled cards will live (must be in `01..17`).
- `intended_card_basename` — the planned card basename(s); multiple
  basenames are semicolon-separated.

The OCR'd derivative `notes/CFA_note_2.ocr.pdf` audits **GOOD (1683.2
cpp)** and is registered in `_corpus_planning/05_source_matrix.md`
with `subcorpora: 01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 17`.
Subcorpus `10` was added by v12 Track-B (a') as **admit-only-defensive**:
the matrix row authorizes per-10 `primary-cfa-notes` admission but zero
chapter rows in this ledger map to `10_behavioral_finance` (the v12
Track-B (a'') OCR audit found one incidental "Behavioral biases"
mention on PDF page 62 inside the equity ERP-estimation span,
which is not an anchorable behavioral chapter; see
`_corpus_planning/08_subcorpus_10_stance_vocabulary.md` for the
audit-finding documentation). The original SCAN
PDF (`notes/CFA_note_2.pdf`, 0.4 cpp) remains untouched and is NOT
quotable per Critical Rule 4.

## Ledger

OCR coverage: full 119 pages (paddleocr PP-OCRv5, run in two batches —
pages 1-88 on 2026-05-14 17:32 and pages 89-119 on 2026-05-14 18:32).
Pages 118-119 yielded empty `rec_texts` (OCR 0-indexed page_index 117
and 118) and are treated as blank in the OCR'd PDF; the page images
are preserved. The `pdf_pp` column below is 1-indexed PDF pages
matching the project's `pp.<N-M>` citation convention (1-indexed PDF
page = OCR 0-indexed page_index + 1).

| chapter | pdf_pp | intended_subcorpus | intended_card_basename |
|---------|--------|--------------------|------------------------|
| Quantitative Methods — multiple linear regression, ANOVA, R² / adjusted R², AIC, BIC, hypothesis testing, regression assumption violations, influence analysis | 1-10  | 01_quantitative_methods | qm-multiple-linear-regression-foundations; qm-anova-table; qm-goodness-of-fit-r2-adj-r2; qm-aic-bic-model-selection; qm-regression-hypothesis-tests; qm-regression-assumption-violations; qm-influence-analysis-leverage |
| Quantitative Methods — time-series analysis (trend, ARCH conditioning), penalized regression (LASSO), decision trees, projection / dimensionality reduction, structured-data ML | 11-20 | 01_quantitative_methods | qm-time-series-foundations; qm-arch-conditional-heteroskedasticity; qm-penalized-regression-lasso; qm-decision-trees-and-roots; qm-projection-and-dimensionality-reduction; qm-structured-data-ml |
| Equity Investment — dividend valuation, justified leading dividend yield, MV decomposition, residual income (RI) valuation, earnings normalization | 21-30 | 05_equity | eq-dividend-discount-valuation; eq-justified-leading-dividend-yield; eq-mv-decomposition-equity-debt-preferred; eq-residual-income-valuation; eq-earnings-normalization-and-non-recurring |
| Fixed Income — spot / par / forward curves, implied spot curve, parallel yield-curve movements, forward contract pricing, term-structure models, callable / putable bonds, Macaulay / effective duration, ratchet bond | 31-43 | 06_fixed_income_and_credit | fi-spot-par-forward-curves-notes; fi-implied-spot-curve-construction; fi-parallel-yield-curve-shifts; fi-forward-contract-pricing-notes; fi-term-structure-models-overview; fi-callable-and-putable-bonds-notes; fi-macaulay-and-effective-duration-notes; fi-ratchet-bond-mechanics |
| Fixed Income — expected loss (PD × LGD), VND − CVA fair-value, basis trade, protection-buyer / -seller (CDS) | 44-49 | 06_fixed_income_and_credit | fi-expected-loss-pd-lgd-notes; fi-vnd-minus-cva-fair-value; fi-cds-protection-roles-notes; fi-basis-trade-notes |
| Derivatives — derivative anatomy, FRA pricing (2×5), futures fair-value formula, swap payer / receiver mechanics, option payoff anatomy, call payoff diagrams, theta (time decay) | 50-58 | 07_derivatives_and_volatility | deriv-derivative-anatomy-notes; deriv-fra-pricing-notes; deriv-futures-fair-value-formula; deriv-swap-payer-receiver-notes; deriv-option-payoff-anatomy-notes; deriv-call-payoff-diagram-notes; deriv-theta-time-decay-notes |
| Corporate Finance — share repurchases, governance (say-on-pay), implied beta, defined-benefit pensions | 59-67 | 04_corporate_finance | cf-share-repurchases-notes; cf-governance-say-on-pay; cf-implied-beta; cf-defined-benefit-pension-notes |
| Financial Reporting & Analysis — IFRS vs US GAAP (employer contributions, pension presentation), currency translation (presentation currency), financial reporting quality | 68-75 | 03_financial_reporting_analysis | fra-ifrs-vs-us-gaap-employer-contributions; fra-pension-impact-on-statements; fra-currency-presentation-translation; fra-strengthens-currency-impact; fra-financial-reporting-quality-notes |
| Equity (cont.) — actual P/E vs. justified P/E | 76-77 | 05_equity | eq-actual-vs-justified-pe-notes |
| Portfolio Management — index vs fund tracking, asset class exposure management, benchmark factor sensitivities | 78-80 | 09_portfolio_management_and_asset_pricing | pm-index-vs-fund-tracking; pm-asset-class-exposure-mgmt; pm-benchmark-factor-sensitivities-notes |
| Risk Management — Value at Risk (VaR), delta-gamma-vega P&L decomposition, backtesting investment strategies, real rate, policy rate, value added / active return, forecasted outcomes | 81-88 | 11_risk_management | rm-value-at-risk-notes; rm-delta-gamma-vega-pl-decomposition; rm-backtesting-investment-strategies; rm-real-rate-policy-rate-notes; rm-value-added-active-return |
| Active Management — fundamental law of active management (IR = IC × √BR; full form IR = TC × IC × √BR), aggressiveness, transfer coefficient | 89    | 09_portfolio_management_and_asset_pricing | pm-fundamental-law-of-active-management |
| Economics — currency exchange rates, bid-offer spread, covered interest-rate parity, absolute and relative purchasing power parity (PPP), capital flows and currency appreciation, Mundell-Fleming framework (monetary and fiscal under capital mobility) | 90-94 | 02_economics | ec-currency-exchange-rate-mechanics; ec-bid-offer-spread; ec-covered-interest-rate-parity; ec-absolute-and-relative-ppp; ec-capital-flows-and-fx; ec-mundell-fleming-monetary-and-fiscal |
| Economics — marginal product of capital (MPK = rental price), production function specification, classical Malthus model (population-growth-driven), Solow growth model (capital per worker convergence), absolute convergence vs conditional convergence | 95-99 | 02_economics | ec-marginal-product-of-capital; ec-production-function-inputs; ec-classical-malthus-growth-model; ec-solow-growth-model; ec-absolute-and-conditional-convergence |
| Alternative Investments — commodities (six sectors), cash vs physical settlement, futures hedging, commodity swaps, private-equity strategies (highest-risk new-development opportunistic), direct capitalization (NOI / cap rate), real-estate appraisal aggregation, NAVPS for REITs / REOCs | 100-106 | 12_alternative_investments | ai-commodities-and-derivatives-overview; ai-commodity-settlement-mechanics; ai-commodity-futures-hedging; ai-private-equity-strategy-taxonomy; ai-direct-capitalization-method; ai-real-estate-appraisal-aggregation; ai-navps-for-reits-and-reocs |
| Alternative Investments — hedge-fund regulatory overview, accredited-investor income/net-worth gates, short-selling limits in extreme markets, soft-catalyst event-driven approach, convertible-arbitrage strategy (CB = bond + call decomposition), global macro, VIX volatility futures, life-settlement contracts, fund-of-funds benefits | 107-113 | 12_alternative_investments | ai-hedge-fund-regulatory-overview; ai-hedge-fund-shorting-limits; ai-event-driven-soft-catalyst; ai-convertible-arbitrage-strategy-notes; ai-global-macro-strategy; ai-vix-volatility-futures; ai-life-settlement-contracts; ai-fund-of-funds-benefits |
| Multifactor Returns — multi-factor regression of asset return on factor returns (R_i = α + β_1·F_1 + ... + β_K·F_K + ε) | 114    | 09_portfolio_management_and_asset_pricing | pm-multifactor-regression-foundations |
| Ethics — subordinating personal obligations to employer, material non-public information (Ghosh case), pension-fund-trustee advisory ethics | 115-117 | 17_cross_cutting | cc-personal-employer-obligations; cc-material-info-and-dissemination-delay; cc-pension-trustee-advisory-ethics |
| Blank / unindexed PDF pages | 118-119 | (n/a — no OCR content; pages preserved as images in `notes/CFA_note_2.ocr.pdf`) | (none) |

## OCR provenance

- Source PDF: `notes/CFA_note_2.pdf` (119 pp, iOS-scanned, audited
  `SCAN 0.4 cpp`).
- OCR engine: `paddleocr ocr` (PP-OCRv5, English, CPU, mkldnn off)
  installed via `uv tool install paddleocr --with paddlepaddle --with
  "paddlex[ocr]" --python 3.13`. The mkldnn flag must be off because
  PaddlePaddle 3.3.1 has a known `ConvertPirAttribute2RuntimeAttribute`
  bug under oneDNN on this hardware.
- OCR output: `notes/CFA_note_2_ocr/CFA_note_2_<page-index>_res.json`
  (one JSON per page; `rec_texts` holds the recognized text in reading
  order, `rec_polys` holds per-line bounding boxes).
- Searchable PDF: `notes/CFA_note_2.ocr.pdf` assembled by
  `scripts/kb/build_ocr_pdf.py` (uses `pypdfium2` to render each page
  image and `fpdf2` to overlay the OCR text invisibly above the
  image so `pdftotext` extracts it). The result audits **GOOD 1683.2
  cpp** via `tools/audit_pdf_quality.py`.
- SHA-256: `e1dd88c9c0311dda138f9c6dd492adc04a45881e962426139d6b1e0fdd2610ec`
  (refreshed 2026-05-14 18:45 after the 31-page OCR top-up was merged
  back into the canonical OCR output directory and the searchable PDF
  was rebuilt over all 119 pages).
- Matrix row: registered in `_corpus_planning/05_source_matrix.md`
  with `quotable: yes`, role `primary`, `cfa_relevance_hint: core`,
  `subcorpora: 01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 17`
  (subcorpus 10 added in v12 Track-B (a') as admit-only-defensive;
  see the preamble note above and
  `_corpus_planning/08_subcorpus_10_stance_vocabulary.md`).

## OCR limitations to be aware of when authoring cards

- The original handwriting includes mixed English + Chinese
  annotations; paddleocr was run with `--lang en`, so Chinese text
  fragments are partially corrupted in `rec_texts`. Mixed-language
  pages should be cross-checked against the page image before being
  cited.
- Single-letter strokes (`B`, `4`, `μ`, `σ`) are sometimes recognized
  as different glyphs; numerical examples drawn on the page should
  NOT be transcribed into cards (Critical Rule 1 — no worked
  numerical examples in deliverables).
- The OCR text layer in `notes/CFA_note_2.ocr.pdf` is offset to the
  text bounding boxes of the OCR output, not the original ink
  position; reading the PDF visually still requires looking at the
  background image.
