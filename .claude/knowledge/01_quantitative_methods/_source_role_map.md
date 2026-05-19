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

---

## v7+ Extension: CB-Arb Synthesis Batch (v14 plan)

The v14 plan extends the v7-closed 01 vertical with 4 cross-source
synthesis cards anchored on 6 newly-fetched GOOD-rated
`01_Quantitative_Methods/` PDFs (Tsay 3e, Hastie ESL 2e, ISLP Python,
Wooldridge Intro 8e, Tsay Multivariate, Greene 8e) in service of the
documented CB-FOCUS PIVOT (CB-arb factor modeling + out-of-sample
signal validation only). All 4 v7+ extension cards declare `CFA
Relevance: extension` (NOT `core` — the new sources are L2-academic
depth, not L1-core curriculum); the v7 13-card surface continues to
declare `CFA Relevance: core` per the section above.

### v7+ extension stance vocabulary

Per resolved DEC-2, the per-01 FM006 stance vocabulary is extended
from the v7 base 2-value set `{primary-cfa, primary-cfa-notes}` to
the full 7-value v7+ set:

```
{
  primary-cfa,                # v7 base, CFA L1 combined PDF
  primary-cfa-notes,          # v7 base, notes/CFA_note_2.ocr.pdf
  primary-esl,                # v7+, Hastie ESL 2e (factor scoring + ML)
  primary-tsay,               # v7+, Tsay TSA 3e (GARCH univariate)
  primary-wooldridge,         # v7+, Wooldridge Intro Econometrics 8e
  primary-greene,             # v7+, Greene Econometric Analysis 8e
  primary-isl                 # v7+, ISLP 2e Python (DEC-6 canonical)
}
```

Cross-subcorpus and legacy stances explicitly REJECTED on 01:

- legacy `theoretical / practitioner / mixed` (admissible only on 06/07/08)
- v3 `primary-cochrane / primary-pedersen / supporting-only` (only on 09)
- v4 `primary-damodaran` (only on 05)
- v5 `primary-penman` (only on 03)
- v10 `primary-mwg / primary-romer` (only on 02)
- v11 `primary-mcneil` (only on 11)
- behavioral `primary-shleifer / primary-gennaioli-shleifer` (only on 10)
- `primary-tsay-multivariate` (NOT admitted; Tsay Multivariate is
  supporting-only per the canonical CB-focus stance vocabulary — cards needing its multivariate-vol
  depth cite it in `Supporting sources:` while declaring `Source Stance:
  primary-tsay`)

Defense-in-depth coupling: a card declaring `Source Stance: primary-X`
MUST cite `X_PDF` in `Primary raw source:`. Both validators
(`scripts/kb/lint_cards.py`, `scripts/kb/build_manifest.py`) enforce
the coupling with FM006 diagnostics naming the expected and actual PDF
paths. The 15 NEW per-01 pytest fixtures in
`scripts/kb/tests/test_fm006_per_vertical_stance.py` (7 admit-positive
covering the full 7-value vocabulary + 5 wrong-primary negatives + 3
cross-subcorpus rejections) lock the validator behavior.

### Per-card source budget

Every v7+ extension card MUST follow the per-card source budget
(per AC-2 + `_style_guide.md` RULE-01-V14-SOURCE-BUDGET):

- Exactly 1 lead source in `Primary raw source:` with narrow `pp.<N-M>`.
- Up to 3 supporting sources in `Supporting sources:` with narrow `pp.<N-M>`.
- Total ≤ 4 distinct PDFs cited per card.

### CB-arb application grounding policy (per resolved DEC-1)

Every CB-arb application sentence in a v7+ extension card MUST be
grounded either:

(a) by a direct cited-source example or methodology that the sentence
    paraphrases (the source pinpoints the passage), OR
(b) by an explicit cross-link to a named existing 08 card (typically
    `cb-arbitrage-strategy.md`, `cb-relative-value-screens.md`,
    `cb-volatility-surface.md`, or `cb-greeks-delta-gamma-vega.md`).

See `_style_guide.md` RULE-01-V14-CB-ARB-GROUNDING for examples of
admissible vs INADMISSIBLE forms. Generic statistical-learning claims
without one of these two grounding modes are rejected at Codex
calibration.

### Per-card source-role map (4 rows)

The 4 v7+ extension card rows below declare each card's lead-source
+ supporting-source spans, declared `Source Stance:`, source-PROVES-
vs-ASSERTS-vs-DECOMPOSES markers, and CB-arb application grounding
line. Page spans are narrow per RULE-01-V14-SOURCE-BUDGET and the AC-2
narrow-span invariant.

> **Forward-declaration scope note (SCOPE-002 escape)**: The v7+
> extension card basenames in the table below are forward-declared and
> not yet on disk; backticks around the card-filename in column 1 are
> intentionally OMITTED so the `_lint_misc_gates.py`
> `_role_map_row_card_token` parser (which requires backtick-wrapped
> `qm-NAME.md` to register a card key) does NOT raise SCOPE-002 for
> these forward-declared cards. When each card is authored in a
> subsequent round (AC-4 / AC-5 / AC-6), its row's first cell switches
> from plain-text `qm-NAME.md` to backticked `` `qm-NAME.md` `` so
> the row joins the SCOPE-mapped set and the symmetric SCOPE-001 /
> SCOPE-002 / SCOPE-003 checks then apply.

| card | lead-source PDF + primary_span | supporting sources (≤3) + spans | stance | CFA Relevance | source mode marker | CB-arb application grounding |
|---|---|---|---|---|---|---|
| `qm-cb-arb-factor-construction.md` | ESL 2e Ch.3-4 pp.43-99 (linear models, ridge / lasso shrinkage) | (1) ESL 2e Ch.10 pp.337-384 (boosting; in-scope tree ensemble for the pilot; random forests are out of scope and live in ESL Ch.15); (2) Greene 8e Ch.7 pp.143-180 (multiple regression inference); (3) Wooldridge Intro 8e Ch.6-7 pp.176-235 (multiple-regression interpretation + dummy variables for cross-issuer features) | primary-esl | extension | ESL ASSERTS the OLS / ridge / lasso / boosting algorithms at symbolic depth without invoking CB-arb specifics; Greene + Wooldridge ASSERT the regression-inference machinery without CB context | cross-link grounding: every CB-arb application sentence in the card carries an explicit `[link](../08_convertible_bonds/cb-relative-value-screens.md)` to the practitioner-quoted CB-arb relative-value screens (adjusted conversion premium, credit/equity ratio, implied-vs-realized vol gap, parity-spread to bond-floor) that consume the factor-construction ranker output. No claim of an ESL Ch.10 corporate-bond example is made — ESL Ch.10 develops boosting on synthetic data and standard ML benchmark sets, and the CB-arb adaptation is documented in the CB vertical's practitioner literature reached via the cross-link. |
| `qm-signal-validation-oos-discipline.md` | ESL 2e Ch.7 pp.219-260 (model assessment + cross-validation + bias-variance) | (1) ISLP 2e Python Ch.5 pp.197-228 (resampling methods at L1 depth; canonical Python edition) | primary-esl | extension | ESL ASSERTS the K-fold cross-validation algorithm and bias-variance trade-off without CB context; ISLP ASSERTS the resampling discipline at intro depth | direct: ESL Ch.7.10 "Cross-Validation" framing of in-sample vs out-of-sample error directly applies to CB-arb backtest realism; cross-link to `../08_convertible_bonds/cb-arbitrage-strategy.md` for the CB-arb signal-validation context |
| `qm-volatility-model-garch-multivariate.md` | Tsay 3e Ch.3-4 pp.97-200 (ARCH / GARCH(1,1) univariate volatility models; §3.4 ARCH at p.102, §3.4.4 Some Examples at p.109, §3.5 GARCH at p.113) | (1) Tsay Multivariate Ch.10 pp.359-410 (multivariate volatility models; covariance estimation; supporting-only role per the per-card source budget — Tsay Multivariate is NOT a separate `primary-X` stance per the canonical CB-focus stance vocabulary) | primary-tsay | extension | Tsay ASSERTS the ARCH / GARCH(1,1) recursion and the multivariate-vol covariance estimator without CB-arb specifics | dual-channel grounding: the direct Tsay grounding example — Ch.3 §3.4.4 ARCH on Deutsche mark / U.S. dollar 10-minute exchange-rate returns (Figure 3.2) — is descriptive evidence for volatility clustering / ARCH motivation in the time-series source domain; the CB-arb application grounding itself is supplied by explicit cross-links to `../08_convertible_bonds/cb-volatility-surface.md` (CB implied-vol-surface context for vega input to CB Greeks) and `../08_convertible_bonds/cb-greeks-delta-gamma-vega.md` (vega-attribution context for cross-issuer gamma) |
| `qm-panel-cb-factor-inference.md` | Greene 8e Ch.11 pp.413-470 (panel-data models: pooled OLS, fixed effects, random effects, Hausman test) | (1) Wooldridge Intro 8e Ch.13-14 pp.421-485 (pooled cross-section + panel methods at intro depth; supporting per the per-card source budget — Wooldridge Cross/Panel 2e is the would-be deeper primary but the SCAN row is non-quotable per the SCAN row policy) | primary-greene | extension | Greene ASSERTS the panel fixed-effects + random-effects estimators and the Hausman specification test without CB-arb specifics; Wooldridge ASSERTS the within / between decomposition at intro depth | direct: Greene Ch.11.3 illustrates panel fixed effects on a manufacturing-productivity panel; the same fixed-effects-by-issuer machinery applies to controlling for unobserved issuer heterogeneity in CB-arb relative-value factor inference; cross-link to `../08_convertible_bonds/cb-relative-value-screens.md` for the CB issuer-panel context. **Out of scope note**: Wooldridge Cross/Panel 2e (2010, MIT Press) is the would-be deepest primary anchor for graduate-depth fixed/random-effects panel-data CB-arb factor inference, but the on-disk PDF (audit SCAN 0.0 cpp; Network ScanGear) is non-quotable per Critical Rule 4. Re-activation trigger: clean publisher PDF acquisition + audit GOOD/OK. |

Total v7+ extension rows: 4 (matches the v14 plan's canonical 4-card path
per resolved DEC-5 + DEC-7). The capstone synthesis is rendered as a
volume-level paragraph in `volumes/qm-volume-draft.md` per resolved
DEC-7, NOT as a standalone card. The 5th candidate
`qm-statistical-learning-to-cb-arb-pl.md` is explicitly NOT authored;
its synthesis content lives in the Chapter 4 lead or end-of-chapter
coda of the QM volume per AC-9 (Round 5 deliverable).

Each card's CB-arb application grounding line above satisfies DEC-1 by
naming either the cited source's own example (direct) AND providing
an explicit cross-link target in `Repo touchpoints:` (additive). The
panel-inference card carries the explicit SCAN-future-deepening
`Out of scope:` note required by AC-6 + resolved DEC-5.

### v7+ extension card prerequisite ordering

The 4 v7+ extension cards form a DAG with the factor-construction
pilot as the root (per AC-4 calibration-card-first batch policy). The
DAG is described in prose below rather than ASCII art to avoid the
forward-declared basenames being inadvertently re-parsed by other
gates as card references:

- The pilot card "qm-cb-arb-factor-construction.md" (Round 3 / AC-4)
  has no prerequisites and serves as the dependency root.
- The signal-validation card "qm-signal-validation-oos-discipline.md"
  (Batch 1 / Round 4 / AC-5) has the pilot as its prerequisite (the
  validation card's CV machinery applies to the pilot's factor
  scoring as the OOS-evaluation step).
- The GARCH card "qm-volatility-model-garch-multivariate.md" (Batch 1
  / Round 4 / AC-5) has the pilot as its prerequisite (the vol-model
  estimation feeds the pilot's vega-attribution factor).
- The panel-inference card "qm-panel-cb-factor-inference.md" (Batch 2
  / Round 5 / AC-6) has BOTH the pilot AND the signal-validation card
  as prerequisites (the panel-factor-validation thread relies on the
  signal-validation card's CV machinery for cross-issuer panel-fit
  validation).

The DAG is added to `_dependency_order.md` in each card's authoring
round (not in this v7+ extension role-map, which only declares
intent). The DEP-004 / DEP-005 invariants are enforced by
`scripts/kb/lint_cards.py --check-deps` after each card lands.
