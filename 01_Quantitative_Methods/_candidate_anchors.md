# 01 Quantitative Methods — Candidate Add-On Anchors (Closed Vertical Extension)

**Status:** subcorpus 01 is CLOSED (13 cards authored per `plans/cfa-quick-read-kb-plan-v7.md` Round 0; AGREE/COMPLETE). The 13 cards are anchored EXCLUSIVELY on `notes/CFA_note_2.ocr.pdf` pp.1-20 with CFA L1 Vol.1 as a `LOS:`-field-only supporting reference. The per-01 FM006 stance vocabulary admits `{primary-cfa, primary-cfa-notes}` only.

**Sourcing goal — CB-FOCUSED scope per CB-Relevance Review Round 2 (Codex AGREE_WITH_CHANGES, 2026-05-18):**

The 01 add-on is RETAINED at LOW priority. Justification narrowed to **factor modeling and signal validation for CB-arb strategies** — Hastie ESL provides the statistical-learning backbone for cross-sectional factor scoring on convertibles (cheapness / momentum / quality factors) and for validating CB-trading signals out-of-sample. Glasserman 2003 (already on disk in `Convertible_Bonds/classic_pricing_books_english/`) owns the Monte Carlo variance-reduction machinery — that is NOT the justification for ESL here.

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (CB-Relevance Round 2, 2026-05-18). KEEP — LOW priority. Broader L2 Quant ML / time-series / big-data extensions deferred post the user's CB-focus pivot.

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Hastie, Tibshirani, Friedman — *The Elements of Statistical Learning: Data Mining, Inference, and Prediction* | **2e 2009** (Springer, ISBN 9780387848570) | n/a (2e is the definitive) | **LOWEST (free clean PDF from Stanford ESL site: https://hastie.su.domains/Papers/ESLII.pdf)** | **primary** (statistical-learning backbone) | Equivalent role to McNeil 2015 in 11. Anchors L2 LM6 Machine Learning and LM7 Big Data Projects at academic depth. **Redundancy:** none — the only ML anchor; the v7-closed 01 vertical anchored on notes only. |
| 2 | James, Witten, Hastie, Tibshirani — *An Introduction to Statistical Learning* | 2e 2021 (Springer, ISBN 9781071614198) | 1e 2013 | **LOW (free clean PDF on ISLR website: https://www.statlearning.com)** | supporting (gentler ESL bridge) | Companion to ESL by the same authors — undergraduate-level treatment. **Redundancy:** broad overlap with ESL by design; supporting only as the L1-bridge. |
| 3 | Tsay — *Analysis of Financial Time Series* | 3e 2010 (Wiley, ISBN 9780470414354) | 2e 2005 | LOW (Wiley 2010 era, clean PDF widely circulated) | supporting (time-series specialty) | Definitive academic-practitioner reference for financial time-series. Anchors L2 LM5 Time-Series Analysis at academic depth. **Redundancy:** none — financial-time-series slot otherwise empty. |
| 4 | Wooldridge — *Econometric Analysis of Cross Section and Panel Data* | 2e 2010 (MIT Press, ISBN 9780262232586) | 1e 2002 | LOW (MIT Press 2010 era, clean PDF widely circulated) | supporting (panel / cross-section econometrics) | Graduate-level econometrics. **Redundancy:** partial overlap with ESL Ch.3-4 on regression; supporting only. |
| 5 | Greene — *Econometric Analysis* | 8e 2018 (Pearson, ISBN 9780134461366) | 7e 2012 (ISBN 9780131395381) | MED (Pearson eText era; 7e safer than 8e) | supporting (omnibus econometrics) | Comprehensive econometrics reference. **Redundancy:** broad overlap with Wooldridge + ESL; supporting only if MLE/GMM depth is needed. |

## Coverage map vs CFA curriculum (v7 closed + L2 extension)

> **CB-focus note (Codex Round 3, 2026-05-18):** Under the CB-focus pivot, only the CB-arb factor modeling / signal-validation use case justifies the Hastie ESL add-on. The broader L2 ML / time-series / big-data coverage rows below are **HISTORICAL / SUPPORTING-OUT-OF-SCOPE** — they are NOT load-bearing for any CB card and are NOT a target acquisition driver. Reactivate the broader L2 scope only if the user's focus reverts.

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.1 R1-R12 (TVM, descriptive stats, probability, distributions, sampling, hypothesis tests, regression intro) | notes/CFA_note_2.ocr.pdf pp.1-20 (existing) | v7-closed; per-01 FM006 narrow stance. |
| **CB-arb factor modeling / signal validation** (CB-focused use case) | **ESL 2e Ch.3-4 (linear models) + Ch.7 (model assessment) + Ch.10-11 (boosting / random forests for factor classifiers)** | **The only active CB-aligned use case.** |
| L2 LM1-4 (broad regression) | ESL 2e Ch.3-4 | HISTORICAL / out-of-scope under CB-pivot. |
| L2 LM5 (Time-Series Analysis) | Tsay 3e Ch.2-3 + ESL 2e Ch.16 | HISTORICAL / out-of-scope under CB-pivot. |
| L2 LM6 (Machine Learning) | ESL 2e Ch.2-15 | HISTORICAL / out-of-scope under CB-pivot. |
| L2 LM7 (Big Data Projects) | ESL 2e Ch.18 + ISL 2e Ch.6 | HISTORICAL / out-of-scope under CB-pivot. |

## Acquisition action

1. **Hastie / Tibshirani / Friedman ESL 2e (2009)** — primary add-on anchor. Drop in `01_Quantitative_Methods/Hastie_Tibshirani_Friedman_2009_Elements_of_Statistical_Learning_2ed.pdf` (download from https://hastie.su.domains/Papers/ESLII.pdf — Stanford's official free PDF).
2. (Optional) ISL 2e (2021) — supporting bridge. Drop in `01_Quantitative_Methods/James_Witten_Hastie_Tibshirani_2021_Introduction_to_Statistical_Learning_2ed.pdf`.
3. (Optional) Tsay 3e (2010) — supporting time-series specialty.

After audit, add an `01_Quantitative_Methods/...ESL_2ed.pdf` row to `_corpus_planning/05_source_matrix.md` with `subcorpora: 01` and `primary_or_supporting: primary`. Extend the per-01 FM006 stance branch to admit `primary-esl` (cf. v7 mechanism for narrow per-subcorpus vocabularies). Open a 01-extension authoring plan if/when L2-depth cards are desired.

## Do NOT acquire as primary

- **Murphy *Probabilistic Machine Learning*** Vol.1-2 — too ML-research-deep for the CFA syllabus; Hastie ESL covers the active L2 LOS.
- **Bishop *Pattern Recognition and Machine Learning*** — overlap with ESL; ESL preferred because of stronger statistical-inference framing.
- **Goodfellow / Bengio / Courville *Deep Learning*** — too deep-learning-focused; L2 LM6 only requires shallow ML.
- **Hayashi *Econometrics*** — graduate econometrics; useful but Greene 7e is the standard CFA-aligned alternative.
- **Hamilton *Time Series Analysis*** — academic depth but predates the GARCH/CCC literature that Tsay covers more cleanly.

## Cross-links to closed verticals

- 02 Economics — Romer 5ed (DSGE estimation; cross-link to time-series cards)
- 06 Fixed Income — Brigo + Mercurio (time-series rate-model calibration)
- 09 PM & Asset Pricing — Cochrane 2005 (GMM estimation of asset-pricing models)
- 11 Risk Management — McNeil 2015 (statistical foundations of VaR backtesting; cross-link Ch.4 GARCH)
