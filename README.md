# CFA_reading

A personal CFA Level 1 study corpus and quick-read book factory. The repo
distills the canonical 17-area CFA Level 1 curriculum, plus a focused
convertible-securities sub-corpus, into vivid-yet-rigorous quick-read books
with ASCII diagrams and traceable PDF citations.

> **Status:** **ten Codex-verified-complete verticals + v13a/v13b Chinese-CB extension + v14 QM extension + v15 06 FI extension merged** — **08 (Convertible Bonds, 34 cards — base 24 + v13a/v13b Chinese-CB 10)**, **06 (Fixed Income & Credit, 36 — base 22 + v13a companion `fi-chinese-cb-recovery` + v15 13 Tuckman/Davidson+Levin extension)**, 07 (Derivatives & Volatility, 20),
> 09 (Portfolio Management & Asset Pricing, 24), 05 (Equity, 24), 03
> **03 (Financial Reporting & Analysis, 29 — v6 base 24 + v16 Kieso CB-cap extension 3 + v16 Round-2 HKICPA standards extension 2)**, **01 (Quantitative Methods, 17 — v7 base 13 + v14 CB-arb synthesis 4)**,
> 17 (Ethics & Professional Standards, 16), 02 (Economics, 29), and
> **11 (Risk Management, 24 — v11 base 23 + v13a companion `rm-chinese-cb-default-cohort-attribution`)** per v11 Round 9 GT-AC-7 final cross-vertical Codex review (AGREE_WITH_CHANGES_APPLIED).
> 258 cards in the aggregate FTS5 manifest (post-v16-Round-2: MIN_CARDS=258). Per-vertical sum: 34+36+20+24+29+24+17+16+29+24+5 = 258. v16
> 03 FRA extension (`plans/cfa-quick-read-kb-plan-v16-merge-sibling-03-fra-extension.md`)
> imported 3 Kieso-primary issuer-side convertible-bond compound-instrument-accounting
> cards from sibling `../CFA_reading_03_addons` (Kieso IFRS 4e Ch.16 pp.1253-1258
> Convertible Debt sub-section) plus re-authored 2 cards (IAS-32-vs-IFRS-9
> boundary + IFRS 7 disclosure baseline) directly from HKICPA HKAS 32 +
> HKFRS 9 + HKFRS 7 standards in v16 Round 2 per Codex Round-1 directive
> (DEC-11 deferral RESOLVED); v16 Round 3 repaired Codex Round-2 semantic
> findings (derivative-liability P&L sign, unsupported HKFRS 7 cells) and
> pruned the orphan `primary-hkfrs9` stance, leaving per-03 FM006 with
> 6-value vocabulary
> `{primary-penman, primary-cfa, primary-cfa-notes, primary-kieso,
> primary-hkas32, primary-hkfrs7}` (HKFRS 9 retained as quotable supporting
> source on the boundary card); v13a/v13b CB + v14 QM +
> v15 FI closures preserved as authoritative via AC-3 quadruple SHA256
> diff-zero invariant (SEMANTIC for `_lint_fm006_dispatch.py` per DEC-5
> path-(a) generalised dispatch helper). v15
> 06 FI extension (`plans/cfa-quick-read-kb-plan-v15-merge-sibling-fi-extension.md`)
> imported 13 Fixed Income cards from sibling `../CFA_reading_06_addons` (8 Tuckman
> cash-bond practitioner + 5 Davidson+Levin MBS specialty) with per-06 FM006
> 8-value vocabulary `{primary-cfa, primary-hull, primary-lando, primary-brigo,
> primary-crepey, primary-tuckman, primary-davidson-levin, supporting-only}`;
> v13a/v13b CB and v14 QM closures preserved as authoritative via AC-3 dual
> SHA256 diff-zero invariant. v14
> QM extension (`plans/cfa-quick-read-kb-plan-v14-merge-sibling-qm-extension.md`)
> imported 4 CB-arb synthesis cards from sibling `../CFA_reading_01_addons` with
> per-01 FM006 7-value vocabulary `{primary-cfa, primary-cfa-notes, primary-esl,
> primary-tsay, primary-wooldridge, primary-greene, primary-isl}` under AC-5
> least-privilege coupling; v13a/v13b CB closure preserved as authoritative via
> AC-3 SHA256 diff-zero invariant. v10
> Economics ships under a **tri-anchor FRA-mirror hybrid** (per-02 FM006
> stance branch admits `{primary-cfa, primary-mwg, primary-romer,
> primary-cfa-notes}`): 12 cards under `primary-mwg` (Batch 0 Micro
> Foundations including 3 utility-theory bridge cards per resolved DEC-4),
> 9 cards under `primary-romer` (Batch 1 Macro Foundations), 7 cards
> under `primary-cfa` + `primary-cfa-notes` (Batch 2 L1-Core including
> `ec-commodity-price-forecasting` per resolved DEC-6 closing the prior
> 05 equity `future-02` deferral), and 1 cross-cutting game-theory card.
> Source matrix carries **31 data rows**; per-02 and per-11 FM006 stance
> vocabularies are enforced in both validators; SCOPE-001/002/003
> diagnostics enforce role-map ↔ card-set symmetry across the 10 closed
> verticals. The other 7 topic areas remain pending (04 Corporate
> Finance, 10 Behavioral Finance, 12 Alternative Investments, 13 Wealth
> & Institutional, 14 Microstructure & Trading, 15 Performance &
> Attribution, 16 ESG). See `STATUS.md` for the detailed progress +
> roadmap and the named follow-on plan inventory (v12 Behavioral
> Finance, Aggregate-HTML-Book-Bundle).

## Repository layout

```
CFA_reading/
├── CLAUDE.md                          ← project instructions for the agent
├── STATUS.md                          ← progress + roadmap (start here)
├── README.md                          ← this file
├── _corpus_planning/                  ← topic list, PDF audit doc, source matrix
├── .claude/
│   ├── knowledge/                     ← distilled cards, one subdir per topic area
│   │   ├── INDEX.md
│   │   ├── 01_quantitative_methods/   ← complete (17 cards + outline + draft; 13 v7 base + 4 v14 CB-arb synthesis)
│   │   ├── 02_economics/              ← complete (29 cards + outline + draft + chapter overviews)
│   │   ├── 03_financial_reporting_analysis/ ← complete (24 cards)
│   │   ├── 05_equity/                 ← complete (24 cards)
│   │   ├── 06_fixed_income_and_credit/ ← complete (36 cards + outline + draft; 22 v2 base + 1 v13a companion + 13 v15 Tuckman/Davidson+Levin)
│   │   ├── 07_derivatives_and_volatility/ ← complete (20 cards)
│   │   ├── 08_convertible_bonds/      ← complete (34 cards + outline + draft + interactive HTML book; 24 v1 base + 10 v13a/v13b Chinese-CB)
│   │   ├── 09_portfolio_management_and_asset_pricing/ ← complete (24 cards)
│   │   ├── 17_cross_cutting/          ← complete (16 ethics cards + outline + draft)
│   │   ├── 11_risk_management/        ← complete (24 risk cards + outline + draft, v11 Round 8 + v13a Round-10 companion)
│   │   └── 04_corporate_finance/, 10_behavioral_finance/,
│   │       12_alternative_investments/, 13_wealth_and_institutional/, 14_microstructure_and_trading/,
│   │       15_performance_and_attribution/, 16_esg/  ← empty placeholders for the remaining 7 topics
│   ├── skills/                        ← task-shaped routers (NVIDIA pattern); 11 routers total
│   │   ├── navigating-cfa-kb/
│   │   ├── understanding-convertible-bonds/
│   │   ├── understanding-derivatives-and-volatility/
│   │   ├── understanding-economics/
│   │   ├── understanding-equity-valuation/
│   │   ├── understanding-ethics-and-professional-standards/
│   │   ├── understanding-financial-reporting-analysis/
│   │   ├── understanding-fixed-income-and-credit/
│   │   ├── understanding-portfolio-management-and-asset-pricing/
│   │   ├── understanding-quantitative-methods/
│   │   └── understanding-risk-management/
│   └── memory/
│       ├── README.md                  ← layout for project-local agent memory
│       └── snapshot/                  ← portable mirror of user-level memory
├── plans/
│   ├── cfa-quick-read-kb-plan.md      ← original (subcorpus-08) plan
│   ├── cfa-quick-read-cb-volume-outline.md
│   └── cb-volume-draft.md             ← finished CB volume
├── scripts/kb/                        ← gate tooling (linter, manifest, validators)
├── tools/                             ← PDF audit
├── .humanize/                         ← humanize plugin state (RLCR loops, BitLessons)
├── CFA_Program_Curriculum/            ← CFA L1 Volumes 1-6 PDF
└── Convertible_Bonds/                 ← English + Chinese CB corpus + pricing classics
```

## How the methodology works

For every topic area, the same gate-first pipeline runs:

1. **Audit** PDF quality (`tools/audit_pdf_quality.py`).
2. **Register sources** in `_corpus_planning/05_source_matrix.md` (path,
   audit_rating, SHA256, quotable, primary-vs-supporting).
3. **Author the dependency graph** before any card.
4. **Author cards** under `.claude/knowledge/<NN>_<topic>/` with strict
   YAML frontmatter and `**Source:**` citations on every paragraph.
5. **Build the manifest** atomically (SQLite FTS5 + JSON), with retraction
   check on SHA mismatch / missing source / audit-rating downgrade.
6. **Author the volume outline** (every leaf section maps to ≥1 card).
7. **Assemble the volume draft** with traced citations.

The card linter (`scripts/kb/lint_cards.py`) enforces this pipeline with 41
diagnostic codes across 10 categories (FM, CITE, EPUB, NUM, SEC, DENS,
SKILL, DEP, PRIM, STYLE). The manifest builder mirrors every `CITE-*`
invariant for defense-in-depth.

## Critical rules

These are the project's non-negotiables, expanded in `CLAUDE.md`:

1. **No worked numerical calculations** in deliverable books. Mathematical
   reasoning yes (definitions, derivations, inequalities); plug-and-chug
   arithmetic no.
2. **Every distilled fact carries a PDF + page citation.** Cards populate
   `Primary raw source:` + `Supporting sources:` frontmatter; book sections
   end with `**Source:** <book> §<chapter> pp.<N-M>`.
3. **Diagrams are ASCII, not images.** Box-and-arrow flowcharts, payoff
   diagrams, T-accounts, decision trees — hand-drawn in monospace.
4. **Only `OK` / `GOOD`-rated PDFs are quotable.** EPUBs are entirely
   non-quotable per DEC-2 (the Maitland 2022 EPUB and the 攻守 EPUB are
   currently blacklisted).
5. **Topic-first directory layout** — the 17 topic areas in
   `_corpus_planning/02_recommended_books.md` define the `topic_area` enum
   and the `.claude/knowledge/<subcorpus>/` tree.
6. **No paraphrase of math beyond the source's own rigor.**

## Workflow

The project uses the **humanize plugin** for non-trivial work:

```
/humanize:gen-idea <loose idea>     →  draft at .humanize/ideas/
/humanize:gen-plan --input <draft>  →  structured plan at plans/
/humanize:start-rlcr-loop <plan>    →  Claude+Codex iterative review loop
```

`gen-idea` and `gen-plan` are draft-only / plan-only — they MUST NOT modify
source. Implementation happens inside the RLCR loop (one round = one full
attempt at the plan, then Codex review, repeat).

## Validation gates

Run from repo root (all pass at the migration snapshot):

```bash
# 9 deterministic gates
python scripts/kb/lint_cards.py
python scripts/kb/lint_cards.py --check-deps
python scripts/kb/lint_cards.py --check-skills
python scripts/kb/lint_cards.py --check-style-guide
python scripts/kb/lint_cards.py --check-primitives
python scripts/kb/check_source_matrix.py
python scripts/kb/build_manifest.py --retraction-check
python scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md
python scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md

# 6 pytest entry points / 80 fixture cases
pytest scripts/kb/tests/ tools/tests/
```

## Reference

- **Reference repo:** `~/NVIDIA_Sims_Predict_NCU/` — read-only KB-pattern
  prototype this repo mirrors (frontmatter schema, SKILL.md format,
  `scripts/kb/build_manifest.py` shape).
- **Curriculum source:**
  `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` (combined
  6-volume edition; cite with `Vol.<N>/pp.<N-M>` qualifier).
- **Memory:** durable cross-conversation memory lives in
  `~/.claude/projects/-home-jakeshea-CFA-reading/memory/`; a portable
  mirror is at `.claude/memory/snapshot/`.

## HTML deliverables

Three parallel HTML output targets, all gitignored:

- `.claude/dist/` — full HTML knowledge graph (139 per-card pages +
  `INDEX.html` with three views: by-topic, by-node-type, by-chapter).
  Built by `python3 scripts/kb/build_html_cards.py` from the validated
  SQLite manifest at `.claude/kb_manifest.sqlite`.
- `.claude/dist_summary/` — graduate-student CFA-Level-1 compressed
  notes, structurally anchored to two authored source-of-truth files
  (not the SQLite manifest):
  `.claude/knowledge/_cfa_note_2_chapter_ledger.md` (18 chapters,
  page ranges, intended subcorpora) and
  `.claude/knowledge/_cfa_note_2_topic_taxonomy.json` (~88 topics
  with authored 1-3 sentence pedagogical notes and 1-4 verbatim OCR
  excerpts per topic; worked-numeric pages collapse to per-chapter
  placeholders). Each chapter section carries 3 – 9 curated
  bullets, math rendered as HTML `<sub>` / `<sup>`, and
  optional Unicode box-drawing ASCII diagrams (payoff diagrams,
  ANOVA tables, CDS counterparty flows, pension T-accounts,
  IFRS-vs-GAAP comparisons, CIP triangles, Solow steady-state, etc.).
  Print-friendly via `@media print` 2-column layout. Built by
  `python3 scripts/kb/build_html_summary.py`; emits
  `INDEX.html` + `summary_manifest.json`. The build refuses to write
  inside `.claude/dist/` and is deterministic (byte-identical on
  repeat). Every chapter cites `notes/CFA_note_2.ocr.pdf pp.<N-M>`
  (the OCR-derivative GOOD-audited PDF). See
  `plans/cfa-cheatsheet-html-summary-plan.md` for the AC ledger.
- `.claude/dist_volumes/` — interactive single-page HTML volume book
  for the convertible-bond vertical (subcorpus 08), built from the
  topical volume draft `volumes/cb-volume-draft.md` plus the explicit-
  map auxiliary `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md`.
  Built by `python3 scripts/kb/build_html_volumes.py --volume
  volumes/cb-volume-draft.md --subcorpus 08_convertible_bonds --strict`.
  Emits `cb-book.html` (single-page with CSS Grid sticky TOC sidebar,
  `<details>/<summary>` chapter/section collapsibles, `:target`
  highlighting, `prefers-color-scheme` light/dark, zero JavaScript)
  plus `volume_manifest.json` (deterministic sidecar with sorted keys,
  SHA256s of source draft + chapter overviews, chapter→cards-resolved
  map, cross-subcorpus references appendix, sanitization checksum;
  no timestamps/author/host). The builder resolves each per-section
  `[Backing card]` link via `scripts/kb/_volume_resolver.py` (returns a
  structured `CardSection` dataclass), inlines first-occurrence card
  sections with namespaced section ids (e.g.
  `#cb-parity-and-conversion-value--definition`) and renders repeated
  card mentions as compact back-references. The card-body sanitizer
  (mirror of `build_html_cards.py:_HtmlSanitizer`) runs on each
  resolved card section BEFORE composition; the composite page is NOT
  re-sanitized so builder-generated `<details>` survive. A post-render
  invariant scanner re-greps the emitted HTML for `<script>`, `on*=`
  attrs, `javascript:` / `data:` / protocol-relative URLs, remote
  `href`, `<svg>`, `<canvas>`, `<iframe>`, `<form>`, `<input>`,
  `<button>`, `<math>`, and duplicate `id`s; any hit fails the build.
  Two consecutive builds from unchanged sources produce byte-identical
  output (SHA256 equality). The companion `TRANS-002-EXPLICIT-MAP`
  diagnostic in `scripts/kb/lint_cards.py` validates the explicit
  chapter→card JSON map (required keys, six chapters with unique
  numbers, no within-chapter duplicates, no missing/unknown cards,
  per-chapter paragraph-count match, chapter-link match, per-card
  identity coverage) for many-to-many overview files; the FRA-pattern
  `TRANS-001` path remains unchanged.

## External dependencies

The core gate stack (`scripts/kb/lint_cards.py`, `build_manifest.py`,
`check_source_matrix.py`, `check_volume_citations.py`,
`check_rule_registry.py`, plus `tools/audit_pdf_quality.py`) is Python
**stdlib only** — no `pip install`, no `pyyaml`, no `pandoc`, no
`networkx` / `graphviz`. The new HTML and OCR pipelines add the
following dependencies, installed via `uv tool install`:

- `scripts/kb/build_html_cards.py` uses the [`markdown`](https://pypi.org/project/Markdown/)
  3.10.2 library for body Markdown → HTML conversion. Install via
  `uv tool install paddleocr --with paddlepaddle --with "paddlex[ocr]"
  --python 3.13` (the same tool environment also pulls in `markdown`
  as a transitive dependency) or `uv tool install markdown`. Beyond
  this single library the HTML renderer is stdlib (`html.escape`,
  `html.parser.HTMLParser` for the allow-list sanitizer that strips
  `<script>` / `javascript:` URLs / event-handler attributes,
  `urllib.parse` for link rewriting, `sqlite3` for the manifest read).
- `scripts/kb/build_ocr_pdf.py` uses [`pypdfium2`](https://pypi.org/project/pypdfium2/),
  [`fpdf2`](https://pypi.org/project/fpdf2/), and [`pillow`](https://pypi.org/project/Pillow/);
  run it via `uv run --python 3.13 --with pypdfium2 --with fpdf2
  --with pillow python3 scripts/kb/build_ocr_pdf.py ...`.
- The OCR step itself uses [`paddleocr`](https://pypi.org/project/paddleocr/)
  3.5.0 with PaddlePaddle as the inference engine, installed via
  `uv tool install paddleocr --with paddlepaddle --with "paddlex[ocr]"
  --python 3.13`. Required: `--enable_mkldnn False` to work around a
  PaddlePaddle 3.3.1 oneDNN bug on this hardware.

Explicitly **not** permitted in any build script: `pandoc`, `PyYAML`,
`networkx`, `graphviz`, `pydot`, JavaScript frameworks, remote
network calls, CDN-loaded assets in the HTML output.

## Migrating to a new machine

```bash
# 1. Clone the repo
git clone <repo-url> ~/CFA_reading && cd ~/CFA_reading

# 2. Re-seed user-level memory from the in-repo snapshot
mkdir -p ~/.claude/projects/-home-jakeshea-CFA-reading/memory/
cp -v .claude/memory/snapshot/*.md ~/.claude/projects/-home-jakeshea-CFA-reading/memory/

# 3. Verify gates pass (no Python deps beyond stdlib + pdfinfo/pdftotext)
pytest scripts/kb/tests/ tools/tests/   # → 6 passed
python scripts/kb/lint_cards.py         # → exit 0

# 4. Open the active continuation plan and start a fresh RLCR loop
/humanize:start-rlcr-loop plans/<continuation-plan>.md
```
