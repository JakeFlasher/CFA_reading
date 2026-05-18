# Subcorpus 01 — Source-Role Map

This file maps every planned 01 card to its primary anchor source span and
records the per-card `CFA Relevance` and `Source Stance` declarations
required by the v7 plan's AC-1 evidence-rigor contract. Each row records:

- `card` — exact basename under `.claude/knowledge/01_quantitative_methods/`
- `primary_span` — exact `notes/CFA_note_2.ocr.pdf pp.<N-M>` page span;
  narrow (single page or 2-3 page micro-span), NOT a broad ledger band
- `topic_label` — verbatim topic label or OCR header from
  `.claude/knowledge/_cfa_note_2_topic_taxonomy.json` matching the span
- `vol1_span` — verified CFA L1 Vol.1 narrow span (e.g.,
  `Vol.1/pp.315-322`) OR the sentinel `Vol.1 SUPPORTING NOT VERIFIED`
- `verdict` — coverage verdict in {`sufficient`, `thin-defer`,
  `collapse-into:<other-card>`}
- `stance` — source stance in {`primary-cfa-notes`, `primary-cfa`}; per
  the AC-1 negative-test invariant, `stance: primary-cfa` is admissible
  ONLY when `vol1_span` is verified (not the sentinel)
- `reason` — one sentence noting whether the source PROVES, ASSERTS, or
  DECOMPOSES the card's core formulas/claims

> **Provenance (Round 0, 2026-05-16)**: this map is authored against the
> repo's `notes/CFA_note_2.ocr.pdf` topic-anchored taxonomy
> (`.claude/knowledge/_cfa_note_2_topic_taxonomy.json`) and the chapter
> ledger (`.claude/knowledge/_cfa_note_2_chapter_ledger.md`). The OCR'd
> notes audit GOOD at 1683.2 cpp; SHA256
> `e1dd88c9c0311dda138f9c6dd492adc04a45881e962426139d6b1e0fdd2610ec` per
> `_corpus_planning/05_source_matrix.md` row 175. CFA L1 Vol.1 is matrix-
> authorized for subcorpus 01 (row 168) but per-card narrow Vol.1 spans
> have not been verified by reading Vol.1 pages directly; until such
> verification lands, every non-prototype row carries the sentinel
> `Vol.1 SUPPORTING NOT VERIFIED` and stance `primary-cfa-notes`. The
> prototype card retains its broad-band Vol.1 supporting cite as the
> documented status quo; Batch 0 normalizes the prototype's body
> citations to the full-path form (see `_style_guide.md`
> body-citation policy) but does not re-verify the broad Vol.1 span in
> this round.

## Source-stance vocabulary

Two values are admissible on every 01 card:

- `primary-cfa-notes` — card's `Primary raw source:` is
  `notes/CFA_note_2.ocr.pdf` with a narrow `pp.<N-M>` span. Used by
  every 01 card whose Vol.1 supporting anchor has not been verified
  beyond the broad reading span; the AC-1 negative-test invariant
  requires this stance whenever `vol1_span` is the sentinel.

- `primary-cfa` — card's `Primary raw source:` is the CFA L1 combined
  PDF (`CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf`) with
  a verified `Vol.<N>/pp.<P-Q>` narrow span. Reserved for cards whose
  Vol.1 anchor has been verified at narrow-span granularity. No 01
  card currently qualifies; the stance is held in reserve for future
  rounds.

The per-01-subcorpus FM006 branch in the validator MUST reject every
other value (legacy `theoretical` / `practitioner` / `mixed` for
06/07/08; v3 `primary-cochrane` / `primary-pedersen` /
`supporting-only` for 09; v4 `primary-damodaran` for 05;
`primary-penman` for 03 only). The 01 source-role map narrows the
global enum to the two-value note-anchored set, mirroring the 03/05/09
per-subcorpus stance-enum discipline pattern.

## CFA L1 Vol.1 quantitative reading-table (provisional)

The prototype card cites `Vol.1/pp.300-360` as supporting. This is a
broad band covering the CFA L1 Vol.1 quantitative-methods readings.
Until narrow Vol.1 spans are verified by reading Vol.1 pages directly
(deferred to a future round; out of scope for v7), no card other than
the prototype declares a Vol.1 span. The prototype's broad span is
retained as status quo; Batch 0 normalizes its body citation phrasing
without renegotiating the span.

## Per-card source-stance map (13 rows)

The 13 rows cover the prototype (already on disk) plus the 12 sibling
candidates from `_dependency_order.md`. Page spans are narrow per the
AC-1 contract and match the `anchor_pdf_pp` field of the corresponding
topic in `_cfa_note_2_topic_taxonomy.json`. All non-prototype rows
declare `Vol.1 SUPPORTING NOT VERIFIED` and `stance: primary-cfa-notes`
per the audit-stance invariant.

| card | primary_span | topic_label | vol1_span | verdict | stance | reason |
|---|---|---|---|---|---|---|
| `qm-multiple-linear-regression-foundations.md` | notes/CFA_note_2.ocr.pdf pp.1-2 | Multiple linear regression model + Regression assumptions | Vol.1/pp.300-360 | sufficient | primary-cfa-notes | notes ASSERT the OLS regression equation, slope-coefficient meanings, and the Gauss-Markov assumption set; Vol.1 span retained as prototype status quo pending future narrow-span verification |
| `qm-anova-table.md` | notes/CFA_note_2.ocr.pdf pp.2-3 | ANOVA decomposition | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes DECOMPOSE SST into SSR + SSE and link MSR / MSE to the joint F-test ratio |
| `qm-goodness-of-fit-r2-adj-r2.md` | notes/CFA_note_2.ocr.pdf pp.3-4 | Goodness of fit (R² and adjusted R²) | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes ASSERT the R² and adjusted-R² formulas plus the added-regressor penalty logic |
| `qm-aic-bic-model-selection.md` | notes/CFA_note_2.ocr.pdf pp.5-6 | AIC and BIC model selection | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes ASSERT the AIC / BIC information-criterion formulas, the lower-is-better rule, and the contrast between the linear vs log-n penalty terms |
| `qm-regression-hypothesis-tests.md` | notes/CFA_note_2.ocr.pdf pp.7 | Regression hypothesis testing | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes ASSERT the coefficient t-test statistic with n−k−1 degrees of freedom plus the overall and partial F-test null hypotheses |
| `qm-regression-assumption-violations.md` | notes/CFA_note_2.ocr.pdf pp.7-9 | Assumption violations: heteroskedasticity, serial correlation, multicollinearity | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes ASSERT the Breusch–Pagan / Durbin–Watson / VIF diagnostic statistics and their effects on standard errors and t-statistics |
| `qm-influence-analysis-leverage.md` | notes/CFA_note_2.ocr.pdf pp.10 | Influence analysis: leverage, studentised residuals, Cook's distance | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes ASSERT the leverage threshold, studentised-residual outlier test, and Cook's-distance combined-influence rule |
| `qm-time-series-foundations.md` | notes/CFA_note_2.ocr.pdf pp.11-12 | Trend and autoregressive time-series models + Unit root and Dickey–Fuller test | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes ASSERT the linear / log-linear trend forms, the AR(p) recursion, the covariance-stationarity definition, and the Dickey–Fuller unit-root null |
| `qm-arch-conditional-heteroskedasticity.md` | notes/CFA_note_2.ocr.pdf pp.13 | ARCH conditional heteroskedasticity | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes ASSERT the ARCH(1) conditional-variance recursion and the GLS-vs-OLS estimator switch when ARCH is present |
| `qm-penalized-regression-lasso.md` | notes/CFA_note_2.ocr.pdf pp.16 | Penalised regression (LASSO) | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes ASSERT the L1-penalized objective `SSE + λ · Σ |bj|` and the simultaneous shrinkage / automatic-feature-selection effect |
| `qm-decision-trees-and-roots.md` | notes/CFA_note_2.ocr.pdf pp.16-17 | Classification and regression trees (CART) | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes DECOMPOSE CART into root / decision / terminal nodes with binary-split error minimization and majority-class vs mean-label terminal predictions |
| `qm-projection-and-dimensionality-reduction.md` | notes/CFA_note_2.ocr.pdf pp.17-18 | Principal components / dimensionality reduction | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes DECOMPOSE PCA into standardization, orthogonal principal-component extraction, and cumulative explained-variance stopping |
| `qm-structured-data-ml.md` | notes/CFA_note_2.ocr.pdf pp.14-15 | Supervised ML pipeline and bias–variance | Vol.1 SUPPORTING NOT VERIFIED | sufficient | primary-cfa-notes | notes ASSERT the train / validation / test pipeline, the bias-vs-variance in-sample / out-of-sample distinction, and K-fold cross-validation |

Total: 13 rows (1 prototype + 12 candidates). Every row is `verdict:
sufficient` per the Round-0 Codex-assisted audit; no Batch-2 candidate
is currently marked `thin-defer` or `collapse-into:`. Upper-bound scope
(12 new cards → 13 total → manifest 151) is recommended.

## CFA Relevance assignment

All 13 cards declare `CFA Relevance: core`. The 01 vertical is L1-core
material (Vol.1 quantitative readings); no card is `adjacent` or
`extension`. The FM004 contract requires `CFA Relevance: core` cards
to cite the CFA L1 combined PDF in `Supporting sources:` with the
`Vol.<N>/pp.<P-Q>` qualifier OR carry a `LOS:` field.

Per the audit discipline, only the prototype declares a Vol.1 cite
(its broad `Vol.1/pp.300-360` band predates AC-1's narrow-span rule
and is retained as status quo until narrow verification lands). Every
non-prototype card carries `vol1_span: Vol.1 SUPPORTING NOT VERIFIED`
in this map and therefore MUST satisfy FM004 by declaring a `LOS:`
frontmatter field naming the relevant CFA L1 Vol.1 reading and
learning-outcome statement (e.g., `LOS: CFA L1 Vol.1 R8 LOS a/b/c`).
The card body MUST NOT inline-cite any Vol.1 page span until narrow
Vol.1 verification lands for that card. Falling back to the
prototype's broad `Vol.1/pp.300-360` band on a non-prototype card is
prohibited because it propagates an unverified broad citation into
distilled card bodies and conflicts with the AC-1 narrow-span
invariant. The `_style_guide.md` body-citation rule mirrors this
prohibition.

## Authoring discipline anchored on this map

Every card body's `Primary raw source:` MUST match this map's
`primary_span` for that card exactly. The AC-1 negative-test invariant
rejects any card whose body cites a span outside the map's narrow
range. The `_style_guide.md` body-citation policy enforces the same
narrow-span rule on every `**Source:**` marker inside the card body
(no broader spans inside the body than declared in frontmatter).

The source-PROVES-vs-ASSERTS-vs-DECOMPOSES marker policy (per
`_style_guide.md`) requires each formula block in a card's Mathematical
Reasoning section to declare which mode the source operates in. The
`reason` cell above is the authoritative seed for those markers: a
`reason: notes ASSERT ...` row binds the card's formula blocks to the
`(source ASSERTS)` marker form. A `reason: notes DECOMPOSE ...` row
binds the card's formula blocks to the `(source DECOMPOSES)` marker
form.

## Re-running

To re-validate this map on demand:

    python3 scripts/kb/lint_cards.py
    python3 scripts/kb/lint_cards.py --check-style-guide
    python3 scripts/kb/lint_cards.py --check-deps
    python3 scripts/kb/build_manifest.py --quiet --retraction-check

After any CFA Vol.1 narrow-span verification round, update the
relevant rows here (lift the sentinel, declare the verified
`Vol.1/pp.<P-Q>` value, promote stance to `primary-cfa` if applicable)
and re-run the lint stack. The CFA-notes PDF row is shared with
02/03/04/05/06/07/09/11/12/17; an update to the matrix row affects
multiple verticals' role maps.
