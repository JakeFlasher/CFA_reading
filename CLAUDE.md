# CLAUDE.md — CFA_reading Project Context

A personal CFA Level 1 study corpus and quick-read book factory. The goal is to distill
the canonical 17-area CFA Level 1 curriculum, plus a focused convertible-securities
sub-corpus, into vivid-yet-rigorous quick-read books with ASCII diagrams and traceable
PDF citations.

The active deliverable is the **CFA Level 1 Quick-Read Series** — one slim volume per
topic area, intuition-first but mathematically rigorous, with the convertible-bonds
volume serving as the deepest specialty drill.

> **Current state (2026-05-18 post-v11 Round 9):** **ten Codex-verified-complete verticals** with v11 Risk Management closure verified by GT-AC-7 final cross-vertical Codex review in Round 9 (verdict AGREE_WITH_CHANGES_APPLIED, one README.md skill-router-count hygiene fix applied directly by Codex) on top of v10 Economics closure: 31 matrix rows, per-subcorpus `_source_role_map.md` files across all 10 closed verticals (11 newly authored in v11 with the McNeil + CFA L1 + notes hybrid design and per-11 FM006 stance branch `{primary-cfa, primary-mcneil, primary-cfa-notes}`; 02 newly authored in v10 with the tri-anchor MWG/Romer/CFA/CFA-notes design; 06/07/08 authored in v9; 09 extended; 01/03/05/17 unchanged), per-02/06/07/08/11 FM006 stance vocabularies enforced in both validators, legacy `{theoretical, practitioner, mixed}` stance vocabulary removed from `ALLOWED_SOURCE_STANCE`, and SCOPE-001/002/003 lint diagnostics enforcing role-map ↔ card-set symmetry. v11 status follows. —
> subcorpus 08 (Convertible Bonds, specialty drill, 24 cards, AGREE/COMPLETE in v1
> Round 4), subcorpus 06 (Fixed Income & Credit, 22 → 36 cards after v13a Crepey
> cross-vertical companion + v15 06 FI extension Round 4 AGREE sign-off, anchored on
> Tuckman+Serrat 3e + Davidson+Levin 2014 + the existing v2 CFA L1 Vol.5 spine),
> subcorpus 07
> (Derivatives & Volatility, 20 cards, v2 Round 21), subcorpus 09 (Portfolio Management
> & Asset Pricing, 24 cards, v3 Round 7), subcorpus 05 (Equity, 24 cards, v4 Round 29),
> subcorpus 03 (Financial Reporting & Analysis, 24 cards, v6 Round 1), subcorpus 01
> (Quantitative Methods, 13 cards, v7 Round 0), subcorpus 17 (Ethics & Professional
> Standards, 16 cards, v8 Round 1), subcorpus 02 (Economics, 29 cards, v10 Round 6),
> and subcorpus 11 (Risk Management, 23 cards, v11 Round 9 GT-AC-7 final cross-vertical
> Codex review AGREE_WITH_CHANGES_APPLIED: 6 Foundations + 11 Market Risk + 3 Credit
> Risk + 3 Operational Risk, anchored on McNeil-Frey-Embrechts QRM 2015 + CFA L1 Vol.6
> R51 + notes Ch.11 pp.81-88; Crepey-Bielecki-Brigo as Supporting source on
> rm-portfolio-xva-aggregation only per matrix Crepey: 06, 11 extension).
> 258 cards total in the aggregate FTS5 manifest after v13a/v13b Chinese-CB, v14 QM,
> v15 06 FI, and v16 03 FRA Kieso CB-cap + Round-2 HKICPA standards extensions. The
> 03 closure used the post-Option-D backing-card-link pattern: each chapter lead in
> `volumes/fra-volume-draft.md` ends with
> `[Backing card](.../_chapter_overviews.md#chapter-N-overview)` resolving to a per-
> chapter section in the new auxiliary file
> `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md`, whose 7
> sections cover all 29 fra-* card basenames 1:1 by topic-paragraph correspondence
> (v6 base 24 + v16 Kieso CB-cap 3 + v16 Round-2 HKICPA standards 2); the
> new `TRANS-001` diagnostic in `scripts/kb/lint_cards.py` enforces this one-level
> backing-card-transitivity coverage. The v16 03 FRA extension imports 3 Kieso-primary
> issuer-side convertible-bond compound-instrument-accounting cards anchored on Kieso
> IFRS 4e Ch.16 pp.1253-1258 plus re-authors 2 cards (IAS-32-vs-IFRS-9 boundary +
> IFRS 7 disclosure baseline) directly from HKICPA HKAS 32 + HKFRS 9 + HKFRS 7
> standards in Round 2 per Codex Round-1 directive (DEC-11 deferral RESOLVED). The 17 closure anchors on CFA L1 Vol.6 Readings
> 56-60 (the matrix-confirmed ethics location; the original draft's Vol.1 anchor was
> corrected per Codex Round-1 verification) and introduces the ethics source-marker set
> (REQUIRES / RECOMMENDS / PERMITS / PROHIBITS / APPLIES / ASSERTS) in place of the
> math-flavored PROVES / DECOMPOSES / ASSERTS used in 01. GIPS scope is bounded to R59
> claim-compliance basics per DEC-4; attribution depth is deferred to future-15. The
> per-17 FM006 stance branch admits `{primary-cfa, primary-cfa-notes}` only.
> The v10 closure also added `ec-commodity-price-forecasting` per resolved DEC-6, which
> closes the prior 05 equity `future-02 Economics` deferral via cross-link rewrite in
> `eq-cyclicality-and-cycle-adjustment.md`; 3 utility-theory bridge cards per resolved
> DEC-4 (`ec-utility-and-choice-under-uncertainty`,
> `ec-rental-rate-of-capital-microeconomic-foundation`, `ec-risk-aversion-utility-
> derivation`); 6 ASCII diagram primitives (supply-demand-equilibrium, indifference-
> and-budget, solow-accumulation-steady-state, phillips-curve-inflation-unemployment,
> aggregate-supply-aggregate-demand, exchange-rate-parity-framework); and the
> `understanding-economics` skill router. v10 extended the manifest scaling smoke
> test to `MIN_CARDS = 192` with 10 economics-required FTS5 predicates; v11 bumped
> the floor to `MIN_CARDS = 214` and added 10 risk-required FTS5 predicates (VaR,
> expected shortfall, backtesting, coherent risk, stress test, scenario analysis,
> hazard rate, default probability, value-added, active return); v13a/v13b
> Chinese-CB extension bumped the floor to `MIN_CARDS = 231` and added 8
> cb_required predicates; v14 QM extension bumped the floor to `MIN_CARDS = 235`
> and added 4 qm-required predicates; v15 06 FI extension bumped the floor to
> `MIN_CARDS = 248` and added 12 fixed_income_required predicates (MBS,
> OAS, prepayment, CMO, burnout, swap spread, repo, butterfly, Treasury futures,
> PCA, arbitrage-free, implied repo); v16 03 FRA Kieso CB-cap extension bumped
> the floor to `MIN_CARDS = 256` and added 8 fra_compound_required
> predicates (compound financial instrument, liability component, equity
> component, effective interest, IAS 32, convertible bond, induced conversion,
> extinguishment); v16 03 FRA Round-2 HKICPA standards extension bumped
> the floor to `MIN_CARDS = 258` (current) and added 3 more
> fra_compound_required predicates (embedded derivative, bifurcation,
> disclosure) for the HKICPA-anchored classification-boundary and
> disclosure-baseline cards, with the combined required-predicate sets
> plus the older required-kind sets.
> Named follow-on plans remain queued: v12 Behavioral Finance (subcorpus 10;
> Shleifer 2000 + Gennaioli-Shleifer anchors registered), Aggregate-HTML-Book-Bundle
> infrastructure (multi-volume orchestrator generalizing the 08 cb-book.html pattern
> to all 10 closed verticals), broader-PDF-matrix-registration cleanup. The other
> 7 subcorpora remain pending (04 Corporate Finance, 10 Behavioral Finance, 12
> Alternative Investments, 13 Wealth & Institutional, 14 Microstructure & Trading,
> 15 Performance & Attribution, 16 ESG). See
> **`STATUS.md`** for the detailed progress report, reusable methodology, and roadmap.
> **Memory snapshot:** durable user-level memory is mirrored at
> `.claude/memory/snapshot/` for portability across machines.

## Critical Rules

1. **No worked numerical calculations in deliverable books.** Mathematical reasoning
   (definitions, derivations, inequalities, asymptotic arguments, payoff diagrams)
   is required. Plug-and-chug arithmetic ("compute YTM given price = 95.50, coupon
   = 4%, n = 10") is forbidden. The aim is intuition + rigor, not exam drill.
2. **Every distilled fact must carry a PDF + page citation.** Cards under
   `.claude/knowledge/` populate `Primary raw source:` and `Supporting sources:`
   frontmatter with `<pdf-path> pp.<N-M>` references. Book sections end with a
   `**Source:**` line. Uncited paraphrases are prohibited.
3. **Diagrams are ASCII, not images.** Box-and-arrow flowcharts, payoff diagrams,
   T-accounts, decision trees, etc., are hand-drawn in monospace. Tables use
   pipe-markdown. No external image dependencies.
4. **Only `OK` / `GOOD`-rated PDFs are quotable. EPUBs are entirely
   non-quotable (DEC-2 EPUB-blacklist).** Run `tools/audit_pdf_quality.py`
   before citing a new PDF (see `_corpus_planning/04_pdf_quality_audit.md`). PDFs
   rated `SCAN` or `POOR` must be replaced with a clean publisher edition before
   their pages can be cited; until then mark facts `[UNCITED — verify]`. EPUB
   files do not have stable page anchors, so they MUST NOT appear in any card's
   `Primary raw source:` OR `Supporting sources:` frontmatter, AND no card body
   may inline-cite an EPUB. Currently blacklisted: the Maitland 2022 EPUB and
   the 攻守 EPUB. Both remain in the corpus as future-research assets; if a
   clean publisher PDF edition is sourced later, the source-eligibility matrix
   row is re-opened. The card linter (`scripts/kb/lint_cards.py`) and manifest
   builder (`scripts/kb/build_manifest.py`) enforce this policy with
   defense-in-depth: any card citing a `.epub` path is rejected.
5. **Topic-first directory layout is the source of truth.** The 17 topic areas in
   `_corpus_planning/02_recommended_books.md` define the `topic_area` enum;
   `.claude/knowledge/<subcorpus>/` mirrors it. The pending renames in
   `_corpus_planning/03_directory_structure_proposal.md` are not yet executed; do
   not move PDFs without updating the corresponding card frontmatter in lockstep.
6. **No paraphrase of math beyond the source's own rigor.** If the source proves a
   result, the card may state the result and sketch the proof; if the source only
   asserts, the card asserts and labels the gap. Do not invent proofs.
7. **Archived pre-canonical scaffolding informs topic inventory only.** The
   directory `.archive/pre-canonical-scaffolding-20260503/` preserves an
   earlier, never-committed scaffolding scheme (lowercase `use_when:` schema,
   web-source citations, broad one-card-per-topic granularity). It MUST NOT
   be copied into `.claude/knowledge/<NN>_<topic>/`, mechanically split on
   H2 headings into derived canonical cards, rewritten in place against the
   canonical schema, or used as citation support for any active card. It MAY
   be consulted as a "did we miss a concept?" checklist, but only AFTER the
   target subcorpus's `_dependency_order.md` exists. Web-source IDs from the
   archive are mirrored in `_corpus_planning/nonquotable_web_source_leads_20260503.md`,
   which is explicitly non-quotable: only audited PDFs in
   `_corpus_planning/05_source_matrix.md` satisfy `Primary raw source:`.
8. **Deferred-folder hard-block (2026-05-21).** Any PDF residing under
   `deferred_books/` is **non-citable** by any card under
   `.claude/knowledge/<NN>_*/` and **non-referenceable** by any volume
   draft / SKILL / `_source_role_map.md` / `_chapter_overviews.md` /
   `_dependency_order.md` / `_style_guide.md` / `INDEX.md` / `STATUS.md` /
   any project documentation. The block applies to two defer cohorts:
   (a) the 2026-05-18 CB-focus-pivot defers (whole subfolders moved into
       `deferred_books/`: `04_Corporate_Finance/`,
       `12_Alternative_Investments/`, `13_Wealth_and_Institutional/`,
       `14_Microstructure_and_Trading/`, `15_Performance_and_Attribution/`,
       `16_ESG/`, `18_Climate_Finance/`, `19_Digital_Assets_and_DeFi/`);
   (b) the 2026-05-21 Chinese-CB-filter defers
       (`deferred_books/21_SOTA_Acquisitions_2026_Non_China/` — 36 PDFs +
       1 HTML covering BIS Basel docs, FSB/Switzerland/Fed crisis docs,
       FASB US-GAAP, US-focused practitioner manuals, global academic
       papers, India/Korea regulatory, etc.).
   Defense-in-depth enforcement:
   - **`scripts/kb/lint_cards.py` DEFER-001** rejects any
     `Primary raw source:` / `Supporting sources:` referencing a
     `deferred_books/*` path (ERROR).
   - **`scripts/kb/lint_cards.py` DEFER-002** rejects any card body
     inline-reference to a `deferred_books/*` path (ERROR).
   - **`scripts/kb/build_manifest.py` `_validate_rows`** mirrors both
     checks as a defense-in-depth gate during manifest assembly.
   - SKILL routers, `_source_role_map.md` files, and READMEs must not
     mention deferred items as available sources. If a future need
     surfaces for content covered only by a deferred PDF, the correct
     action is **either** find an admitted alternative source **or**
     re-activate the PDF (move it out of `deferred_books/`, audit, add
     a `_corpus_planning/05_source_matrix.md` row, then cite). The
     re-activation procedure is in
     `deferred_books/README.md` and
     `deferred_books/21_SOTA_Acquisitions_2026_Non_China/README.md`.
   - Future Claude sessions encountering an apparent need for a
     deferred source MUST acknowledge this hard-block and either pivot
     to an admitted alternative or recommend re-activation to the user
     before citing. Silently working around the block (e.g., by citing
     a duplicate copy of the deferred PDF found elsewhere) is forbidden.

## Active Stack

- **Source corpus**: PDFs (English) and EPUBs (Chinese) under topic-numbered
  directories at the repo root (see `_corpus_planning/03_directory_structure_proposal.md`
  for the target layout).
- **Knowledge base**: distilled cards under `.claude/knowledge/<subcorpus>/<card>.md`
  with strict YAML frontmatter (`Use when`, `Primary raw source`, `Supporting
  sources`, `Repo touchpoints`, `Out of scope`, `Version family`).
- **Skills**: task-shaped routers under `.claude/skills/<task-skill>/SKILL.md`.
- **PDF quality audit**: `tools/audit_pdf_quality.py` — scans `*.pdf` for
  extractable text density, gates citations.
- **Workflow plugin**: `humanize` (`/humanize:gen-idea` →
  `/humanize:gen-plan` → `/humanize:start-rlcr-loop`) for iterative
  Claude+Codex collaboration on plans and rounds.
- **Reference template**: `~/NVIDIA_Sims_Predict_NCU/` (read-only) is the
  layout prototype. Adapt structure, replace GPU vocabulary with finance terms.
- **HTML render pipeline** (new): `scripts/kb/build_html_cards.py`
  reads the validated SQLite manifest and emits standalone per-card
  HTML plus a zero-JavaScript `INDEX.html` under `.claude/dist/`.
  Depends on the [`markdown`](https://pypi.org/project/Markdown/)
  3.10.2 library (install via `uv tool install paddleocr ...` or
  `uv tool install markdown`); otherwise stdlib only. Output is
  HTML-sanitized via an allow-list `HTMLParser` (strips `<script>`,
  `javascript:` URLs, event-handler attributes, protocol-relative
  `//host/x` URLs).
- **OCR pipeline** (new, optional): `scripts/kb/build_ocr_pdf.py`
  consumes paddleocr per-page JSON output and assembles a
  searchable PDF via `pypdfium2` + `fpdf2` + `pillow`. Invoke via
  `uv run --python 3.13 --with pypdfium2 --with fpdf2 --with pillow
  python3 scripts/kb/build_ocr_pdf.py ...`. OCR engine itself is
  `paddleocr` 3.5.0 installed via
  `uv tool install paddleocr --with paddlepaddle --with "paddlex[ocr]"
  --python 3.13`.
- **Forbidden** in any build script: `pandoc`, `PyYAML`, `networkx`,
  `graphviz`, `pydot`, JavaScript frameworks, remote network calls,
  CDN-loaded assets.

## Topic Areas

Mirrors `_corpus_planning/02_recommended_books.md`:

| # | Code | Display Name |
|---|------|--------------|
| 01 | `quantitative_methods` | Quantitative Methods |
| 02 | `economics` | Economics |
| 03 | `financial_reporting_analysis` | Financial Reporting and Analysis |
| 04 | `corporate_finance` | Corporate Finance |
| 05 | `equity` | Equity |
| 06 | `fixed_income_and_credit` | Fixed Income and Credit |
| 07 | `derivatives_and_volatility` | Derivatives and Volatility |
| 08 | `convertible_bonds` | Convertible Bonds (targeted application) |
| 09 | `portfolio_management_and_asset_pricing` | Portfolio Management and Asset Pricing |
| 10 | `behavioral_finance` | Behavioral Finance |
| 11 | `risk_management` | Risk Management |
| 12 | `alternative_investments` | Alternative Investments |
| 13 | `wealth_and_institutional` | Wealth and Institutional |
| 14 | `microstructure_and_trading` | Microstructure and Trading |
| 15 | `performance_and_attribution` | Performance and Attribution |
| 16 | `esg` | ESG |
| 17 | `cross_cutting` | Ethics & Professional Standards + Cross-cutting Synthesis |

## Key Paths

- `_corpus_planning/02_recommended_books.md` — canonical 17 topic areas list.
- `_corpus_planning/03_directory_structure_proposal.md` — pending topic-first renames
  with path-independence invariant.
- `_corpus_planning/04_pdf_quality_audit.md` — PDF quality audit tool docs.
- `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` — primary curriculum source.
- `Convertible_Bonds/classic_books_CB_english/` — English-language convertibles
  classics (Calamos, Philips, Thorp+Kassouf, Zubulake, DeSpiegeleer et al., Maitland
  et al.).
- `Convertible_Bonds/classic_pricing_books_english/` — quantitative pricing
  references (Hull, Lando, Koziol, Glasserman).
- `Convertible_Bonds/targeted_books_Chinese/` — Chinese-market convertibles practice
  (饕餮海/优美/定风波, 安道全).
- `.claude/knowledge/INDEX.md` — knowledge-base inventory (to be created).
- `.claude/skills/<name>/SKILL.md` — task-shaped skill routers (to be created).

## Citation Format

Cards and book sections use this format:

- **Frontmatter**: `Primary raw source: 08_Convertible_Bonds/DeSpiegeleer_2014_Handbook.pdf pp.42-58`
- **Inline**: `**Source:** DeSpiegeleer et al. (2014) §3.2 pp.42-58`
- **Multiple sources**: `**Sources:** Calamos (2003) §1 pp.3-12; Hull (2021) §27 pp.602-615`

## When in doubt

Open `.claude/knowledge/INDEX.md` for the topic router. If the file does not yet
exist, the project is in initialization phase — see the active plan under `plans/`
or run `/humanize:gen-plan` against the relevant draft.
