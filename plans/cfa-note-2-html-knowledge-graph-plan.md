# Typed-Edges Knowledge Graph And HTML Cards For CFA Notes

## Goal Description

Distill `notes/CFA_note_2.pdf` into the CFA_reading knowledge base and ship a browsable typed-edge knowledge graph rendered as standalone HTML, anchored on the existing 7-step gate-first methodology. Delivery splits into two tracks. **Track A** (infrastructure) extends the canonical Markdown card schema with two optional frontmatter fields (`Node type:` and `edges:`), adds a new EDGE-* lint diagnostic family with deterministic syntax and cycle checks, mirrors the schema change into the manifest builder, and adds a new manifest-driven `scripts/kb/build_html_cards.py` that emits per-card `.html` plus a zero-JavaScript `INDEX.html` under `.claude/dist/`. Track A applies to the existing 138 deliverable-ready cards immediately and does not block on Track B. **Track B** (CFA_note_2.pdf content) OCRs the iOS-scanned PDF locally, re-audits to OK or GOOD, registers the OCR'd source in the source matrix, authors a fixed-column chapter ledger as an auxiliary `_*.md` file, and authors 15-30 canonical cards under appropriate existing 01..17 topic subcorpora that populate the new `Node type:` and `edges:` fields and inherit the same HTML render pipeline. The deliverable is a self-contained HTML graph view that opens via `file://`, respects all existing Critical Rules (no worked numerics; ASCII diagrams; OK/GOOD-only PDF citations; 17-area enum; no EPUB citations), and leaves the existing 138 cards gate-compliant.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: CFA_note_2.pdf source eligibility
  - Positive Tests (expected to PASS):
    - After local OCR, `tools/audit_pdf_quality.py notes/CFA_note_2.ocr.pdf` returns a rating of `OK` or `GOOD` with exit code 0.
    - A new row in `_corpus_planning/05_source_matrix.md` records the OCR'd file with a valid SHA-256, a `subcorpora` value subset of `01..17`, `quotable: yes`, and a `primary_or_supporting` role consistent with how cards cite it.
    - `python scripts/kb/check_source_matrix.py` exits 0 after the row is added.
  - Negative Tests (expected to FAIL):
    - Putting the original `notes/CFA_note_2.pdf` (SCAN, 0.4 cpp) in any card's `Primary raw source:` or `Supporting sources:` while the matrix row's `audit_rating` is `SCAN` emits a CITE diagnostic at ERROR and blocks `scripts/kb/lint_cards.py`.
    - Adding `subcorpora: 18` (or any value outside `01..17`) to any source-matrix row is rejected by `check_source_matrix.py` ("subcorpora value(s) outside the 17-area enum").

- AC-2: Placement validity within the 17-area enum
  - Positive Tests:
    - Every new card derived from CFA_note_2.pdf lives under `.claude/knowledge/<NN>_<topic>/` where `<NN>` is one of `01..17`.
    - The chapter-to-subcorpus mapping is recorded in `.claude/knowledge/_cfa_note_2_chapter_ledger.md`; every entry's `intended_subcorpus` column is in `01..17`.
  - Negative Tests:
    - Authoring a card under `.claude/knowledge/18_personal_notes/` is rejected by the linter (subcorpus enum violation).
    - A ledger entry pointing at a subcorpus not in `01..17` is rejected by the ledger lint task.

- AC-3: `edges:` syntax compatible with the existing line-prefix frontmatter parser
  - Positive Tests:
    - `edges:` is added to `OPTIONAL_FRONTMATTER` in `scripts/kb/lint_cards.py` and mirrored in `FRONTMATTER_FIELDS` in `scripts/kb/build_manifest.py`.
    - A card with `edges:` populated by bulleted lines of form `- <edge_type>:<target>` parses successfully; for same-subcorpus targets, `<target>` is a basename (`cb-foo.md`); for cross-subcorpus targets, `<target>` is a repo-relative path (`.claude/knowledge/06_fixed_income_and_credit/fi-bar.md`).
    - The edge re-parser consumes the `"; "`-joined string that `_split_frontmatter` emits and produces a list of `(edge_type, target, optional_note)` triplets.
  - Negative Tests:
    - A card declaring `edges:` as a YAML object-array (`- {type: depends_on, target: cb-foo.md}` or `[{type: ..., target: ...}]`) emits EDGE-001 (malformed syntax). The EDGE-001 check inspects the **raw frontmatter text before** `_split_frontmatter` flattens — both the linter pre-flatten pass and the manifest builder must apply this check.
    - An `edges:` entry whose target does not resolve to an existing `.md` file under `.claude/knowledge/` emits EDGE-002 (target not found).
    - An `edges:` entry whose `<edge_type>` is not in the registered set emits EDGE-004 (unknown edge type).

- AC-4: Edge semantics — DAG vs reciprocal
  - Positive Tests:
    - Cards may use reciprocal edges (`contrasts_with`, `applies_to`, `defines`, `cited_by`, `part_of`, `extends`, `motivates`) bidirectionally without triggering any diagnostic.
    - DAG cycle detection is scoped to `depends_on` and `prerequisite_for` only; direction normalization rewrites `A prerequisite_for B` as `B depends_on A` in the internal graph before cycle detection runs, so the normalized DAG is acyclic when the user's intent is acyclic.
    - A linter run with `--check-edges` (or whatever flag activates cross-corpus edge analysis) completes without false-positive cycles when the same pair appears as `contrasts_with` in both directions.
  - Negative Tests:
    - A `depends_on` cycle (`A → B → A` after normalization) emits EDGE-003.
    - A self-loop on `depends_on` or `prerequisite_for` emits EDGE-003.
    - A normalized cycle introduced by combining `prerequisite_for` and `depends_on` across the same pair is detected by EDGE-003.

- AC-5: Manifest integration
  - Positive Tests:
    - `scripts/kb/build_manifest.py` writes a `cards.edges TEXT` column containing JSON-encoded edge triplets (nullable) and a `cards.node_type TEXT` column containing a single scalar string (nullable, default `Concept` for cards missing the field).
    - `cards_fts` indexes `node_type` so `MATCH 'node_type:Formula'` returns the expected rows; `edges` is deliberately excluded from FTS5 with an in-code comment documenting the rationale (edges are structured link metadata, not search-relevant prose) and a pytest assertion verifying the FTS schema does not include `edges`.
    - Manifest publish is atomic: the `.tmp` file builds first, validates round-trip, and renames to canonical only on success; existing `smoke_manifest_scaling.py` continues to pass.
  - Negative Tests:
    - A card with malformed `edges:` JSON (corrupt after re-serialization) fails the round-trip validation and the canonical manifest file is never written.
    - A `node_type:` value not in `{Concept, Definition, Formula, Mnemonic, Example, Section}` is rejected by the linter at the FM-* (frontmatter) layer before the manifest builder ever sees it.

- AC-6: HTML rendering — manifest-driven, deliverable-gated, zero JavaScript
  - Positive Tests:
    - `scripts/kb/build_html_cards.py` reads `.claude/kb_manifest.sqlite` (not raw MD); for every row where `deliverable_ready` is truthy, it emits one `<basename>.html` under `.claude/dist/cards/` whose body is rendered via the `markdown` 3.10.2 library; the file `.claude/dist/INDEX.html` is emitted alongside.
    - Body text passes through `html.escape()` for all user-content sections; ASCII diagrams render inside `<pre>` blocks; pipe-tables render as `<table>`; no external images.
    - Neighbor links per card resolve: when `edges:` is present, links go to the typed targets; when `edges:` is absent, the renderer derives neighbor links from `Repo touchpoints:` and `## See Also` as a fallback so existing 138 cards retain navigation density.
    - Auxiliary file exclusion mirrors `scripts/kb/build_manifest.py`: basenames starting with `_`, `INDEX.md`, and `README.md` are skipped (the chapter ledger `_cfa_note_2_chapter_ledger.md` is itself excluded).
    - The renderer accepts a `--include-drafts` flag; when supplied, draft cards appear with a visible banner; when omitted (default), draft cards are absent from the output.
  - Negative Tests:
    - A grep across `.claude/dist/` matches zero `<script>` tags, zero `onclick=`/`onerror=`/`onload=`/`javascript:` substrings, and zero remote URLs (no CDN-loaded fonts, styles, or assets).
    - Any HTML special character in card body text (`<`, `>`, `&`, `"`, `'`) is escaped in the output; a card containing the literal string `<script>` in its body does not produce executable HTML in the rendered page.
    - A `deliverable-ready: false` card does not appear in the default `.claude/dist/INDEX.html`.

- AC-7: Existing corpus compatibility
  - Positive Tests:
    - After all schema additions, all 138 existing cards across the 6 completed subcorpora pass `python scripts/kb/lint_cards.py`, `--check-deps`, `--check-skills`, `--check-style-guide`, `--check-primitives`, `python scripts/kb/check_source_matrix.py`, `python scripts/kb/build_manifest.py --retraction-check`, `python scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md`, and the existing pytest entry points in `scripts/kb/tests/` and `tools/tests/`.
    - The aggregate deliverable count in the FTS5 manifest (deliverable_ready rows) is unchanged at 138 (no card is silently retired by the schema change).
  - Negative Tests:
    - Reverting the schema additions does not change any existing card's diagnostic output (the schema additions are strictly additive — old cards lacking `Node type:` and `edges:` continue to pass).

- AC-8: Typed node assignment
  - Positive Tests:
    - `Node type:` is an optional frontmatter field accepting one of `Concept | Definition | Formula | Mnemonic | Example | Section`; cards without the field default to `Concept` at the manifest layer.
    - The HTML INDEX's by-node-type view groups cards by `node_type` and shows the count per type.
  - Negative Tests:
    - A `Node type:` value not in the registry emits an FM-* diagnostic (re-uses the existing FM diagnostic family for frontmatter-field-value validation) and blocks the linter at ERROR severity.

- AC-9: Chapter ledger for CFA_note_2.pdf
  - Positive Tests:
    - `.claude/knowledge/_cfa_note_2_chapter_ledger.md` exists as an auxiliary `_*.md` file (skipped by `lint_cards.py` and `build_manifest.py`) and uses a fixed-column pipe-markdown table whose header is exactly `| chapter | pdf_pp | intended_subcorpus | intended_card_basename |`.
    - Every canonical card authored from the OCR'd PDF carries `Primary raw source: notes/CFA_note_2.ocr.pdf pp.<N-M>` whose page range parses (per the existing `pp.<N-M>` format) and is fully contained within the ledger's chapter entry for that card.
  - Negative Tests:
    - A canonical card citing the PDF whose pp range falls outside its registered chapter entry triggers a new lint task that compares the citation range against the ledger and emits a coverage diagnostic.
    - A ledger row with a missing `intended_card_basename` or an `intended_subcorpus` outside `01..17` is rejected by the ledger lint task.

- AC-10: Zero-JS HTML INDEX with three views
  - Positive Tests:
    - `.claude/dist/INDEX.html` renders three filterable views — by-topic (grouped by subcorpus `01..17`), by-node-type (grouped by the registered `Node type:` set), by-chapter (grouped by the CFA_note_2 chapter ledger plus other multi-PDF sources) — using only `<details>`/`<summary>` and anchor links.
    - Opening `.claude/dist/INDEX.html` via `file://` in a current browser produces no console errors and no failed network requests.
  - Negative Tests:
    - A grep for `<script` against `.claude/dist/INDEX.html` returns no matches.
    - A grep for `https://`, `http://`, `//cdn`, `googleapis`, `bootstrap`, `tailwind`, or any other CDN-style URL against `.claude/dist/` returns no matches.

- AC-11: Dependency disclosure
  - Positive Tests:
    - `README.md` and `CLAUDE.md` Active Stack list `python3 -m markdown` 3.10.2 as the HTML-rendering library; the rest of the build pipeline remains Python stdlib only.
    - A new smoke check (manual section in `README.md` or a small assertion in `scripts/kb/tests/`) verifies the build pipeline does not invoke `pandoc`, `pip install`, `pyyaml`, `networkx`, `graphviz`, or any HTTP client.
  - Negative Tests:
    - Introducing any of the prohibited dependencies in `scripts/kb/*.py` or `tools/*.py` causes the smoke check to fail.

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

Track A and Track B both complete. **Track A**: `Node type:` and `edges:` added to `OPTIONAL_FRONTMATTER` and `FRONTMATTER_FIELDS`; EDGE-001..004 + Node-type FM-* diagnostics implemented and registered in `_corpus_planning/06_rule_registry.md`; `cards.edges TEXT` (JSON) and `cards.node_type TEXT` (scalar) columns added to the manifest with `node_type` indexed in `cards_fts`; `scripts/kb/build_html_cards.py` reads the validated manifest and emits per-card HTML plus `INDEX.html` under `.claude/dist/`; pytest fixtures cover every new diagnostic, FTS behavior, HTML escape correctness, auxiliary exclusion, no-JavaScript invariant, and edge-fallback rendering for cards lacking `edges:`. **Track B**: `notes/CFA_note_2.pdf` is OCR'd locally to produce `notes/CFA_note_2.ocr.pdf` with audit rating OK or GOOD; the OCR'd file is registered in the source matrix; `.claude/knowledge/_cfa_note_2_chapter_ledger.md` is authored with fixed-column rows for every chapter; 15-30 canonical cards are authored under appropriate existing 01..17 subcorpora, populating `Node type:`, `edges:`, and `Primary raw source: notes/CFA_note_2.ocr.pdf pp.<N-M>`; the rendered `INDEX.html`'s by-chapter view exposes these cards. All 138 existing cards remain gate-compliant. `README.md` and `CLAUDE.md` document the `markdown` library dependency.

### Lower Bound (Minimum Acceptable Scope)

Track A completes (schema + diagnostics + manifest + HTML render pipeline + pytest fixtures + `markdown` dependency disclosure); all 138 existing cards remain gate-compliant; `INDEX.html` renders the existing corpus with at least the by-topic and by-node-type views; the by-chapter view exists but lists only the multi-PDF sources already in the source matrix. **Track B reaches only the auxiliary chapter ledger**: `.claude/knowledge/_cfa_note_2_chapter_ledger.md` enumerates the planned chapter-to-subcorpus mapping; no canonical CFA_note_2 cards are authored; `notes/CFA_note_2.pdf` remains SCAN-rated; no source row is added until remediation is completed.

> **Note on the user's DEC-1 choice**: The user selected "OCR locally + re-audit" (upper-bound Track B). The lower-bound is documented as a fallback in case local OCR proves infeasible (e.g. the iOS scan's deskew quality blocks `tools/audit_pdf_quality.py` from reaching OK). Track A is non-negotiable in both bounds.

### Allowed Choices

- Can use: Python 3.14 stdlib (`pathlib`, `re`, `sqlite3`, `json`, `hashlib`, `html` for escaping, `xml.etree.ElementTree` for any structured HTML emission); the `markdown` 3.10.2 library that is already importable on this system (verified by `python3 -c "import markdown"`); existing rule-registry / diagnostic-code patterns (FM, CITE, EPUB, NUM, SEC, DENS, SKILL, DEP, PRIM, STYLE, TRANS); `<details>` / `<summary>` HTML5 elements for the zero-JavaScript INDEX UI; basename-shorthand for same-subcorpus `edges:` targets and repo-relative paths for cross-subcorpus targets; the existing auxiliary-file convention (basename starts with `_`) for the chapter ledger; standard local OCR tools the user already has installed (e.g. `ocrmypdf`, `tesseract`) for the Track B remediation.
- Cannot use: `pandoc` (binary not installed); `PyYAML` (not installed; `pip` itself unavailable on this system); `networkx`, `graphviz`, `pydot` (not installed); JavaScript of any kind, including inline `<script>`, `onclick=`, or `javascript:` URLs; external CSS frameworks (Tailwind, Bootstrap, etc.); CDN-loaded fonts, scripts, or styles; any remote network call at build time; introducing a subcorpus 18 or otherwise widening the 17-area enum (rejected by `check_source_matrix.py`); citing `notes/CFA_note_2.pdf` in any card's `Primary raw source:` or `Supporting sources:` while its audit rating is SCAN; an EDGE-005 source-authorization diagnostic that conflates source-matrix authorization with cross-card link authorization (this was explored in Codex round 1 and dropped — source-matrix authorization stays scoped to citations).

> **Note on Deterministic Designs**: The original draft prescribes the typed-edges YAML field as the chosen direction and rules out JS frameworks; Generation Rule 9 says path boundaries should reflect such constraints. Within that fixed schema decision, the upper-vs-lower bound axis is whether CFA_note_2.pdf is remediated (upper) or stays SCAN (lower); the user selected the upper-bound path.

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

The plan is a two-track delivery riding the existing 7-step gate-first methodology. Conceptually:

```
                +---------------------------+
                | notes/CFA_note_2.pdf       |    SCAN  (current)
                |  → OCR → re-audit          |    OK/GOOD (Track B Milestone 1)
                +---------------------------+
                              |
                              v
+---------------------+   +---------------------------------+
| Track A             |   | Track B                         |
| (infrastructure)    |   | (CFA_note_2 content)            |
+---------------------+   +---------------------------------+
| 1. Schema additions |   | 1. OCR + re-audit               |
|    (Node type:,     |   | 2. Source matrix row            |
|     edges:)         |   | 3. Chapter ledger (_*.md aux)   |
| 2. EDGE-* checks    |   | 4. 15-30 canonical cards         |
|    (raw-FM EDGE-001;|   |    under existing 01..17        |
|     DAG check on    |   |    with Node type: + edges:     |
|     depends_on +    |   +---------------------------------+
|     prerequisite_for|                |
|     with direction  |                |
|     normalization)  |                |
| 3. Manifest schema  |                |
|    (edges JSON;     |                |
|     node_type FTS)  |                |
| 4. build_html_cards |   <-- Both tracks feed the same renderer
|    (.claude/dist/)  |
+---------------------+

Renderer reads .claude/kb_manifest.sqlite (validated by the gate stack), so
no SCAN-PDF-citing card can leak into HTML output by construction.
```

The `edges:` syntax is constrained by the existing line-prefix YAML-ish parser at `scripts/kb/lint_cards.py`'s `_split_frontmatter` — bulleted lines get joined with `"; "` after parsing. The proposed shape `- depends_on:cb-foo.md` becomes `"depends_on:cb-foo.md; contrasts_with:cb-bar.md"` after flattening; a small re-parser splits on `; ` and the first `:`. The pre-flatten EDGE-001 check rejects object-array syntax (`{...}` or `[{...}]`) by scanning the raw frontmatter text. Direction normalization rewrites `prerequisite_for` to `depends_on` (with sides swapped) before cycle detection so the DAG semantics match `_dependency_order.md`'s existing prerequisite model.

The HTML renderer is manifest-driven (Codex round-1 Alt-7) rather than raw-MD-driven so all source-quality gates apply implicitly: a card that fails any gate never reaches the manifest, so it never reaches HTML. Edge fallback for the existing 138 un-migrated cards reads `Repo touchpoints:` (repo-relative paths) and `## See Also` (basename links validated by DENS-002) so neighbor density is preserved without bulk migration.

### Relevant References
- `_corpus_planning/02_recommended_books.md` — canonical 17-area enum; reaffirms that `17_cross_cutting` is for genuinely-cross-topic cards, NOT a home for personal study notes.
- `_corpus_planning/05_source_matrix.md` — source registration pattern (path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora) where the `subcorpora` column enforces the `01..17` enum.
- `_corpus_planning/06_rule_registry.md` — registered Rule IDs (one row per shared diagnostic family); the home for `RULE-EDGE-*` and `RULE-NODE-TYPE` rows.
- `scripts/kb/lint_cards.py` — `REQUIRED_FRONTMATTER` and `OPTIONAL_FRONTMATTER` lists (target for `Node type` and `edges` additions); `_split_frontmatter` (the YAML-ish parser); `_check_citation` (the source-matrix authorization layer); `_check_uncited_placeholders` (CITE-013 / CITE-008 policy); `_find_cycle` (existing DAG cycle detection over `_dependency_order.md`, the model for cross-card DAG checks).
- `scripts/kb/build_manifest.py` — `cards` SQLite schema and `cards_fts` virtual table; auxiliary-file exclusion at the file-walk layer; atomic `.tmp` → canonical rename pattern.
- `scripts/kb/check_source_matrix.py` — `VALID_SUBCORPORA` set (the `01..17` enum gate).
- `tools/audit_pdf_quality.py` — PDF quality gate; ratings: SCAN, POOR, OK, GOOD.
- `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` — precedent for auxiliary `_*.md` chapter aggregator files referenced from volume drafts.
- `.claude/knowledge/08_convertible_bonds/cb-*.md` — reference cards demonstrating the current `Repo touchpoints:` (full paths) and `## See Also` (basename links) conventions that the new `edges:` field formalizes.
- `volumes/cb-volume-draft.md` — the completed volume pattern that the eventual CFA_note_2 volume (if authored) would mirror.
- `notes/CFA_note_2.pdf` — primary input (currently SCAN; will be replaced by `notes/CFA_note_2.ocr.pdf` after Milestone 1).

## Dependencies and Sequence

### Milestones

1. **Track B Milestone 1 — Source remediation (Track B precondition)**
   - Step A: OCR `notes/CFA_note_2.pdf` locally into `notes/CFA_note_2.ocr.pdf` using available tooling (`ocrmypdf` with `--deskew --clean` recommended, or `tesseract` via a custom script).
   - Step B: Re-run `python tools/audit_pdf_quality.py notes/CFA_note_2.ocr.pdf` and iterate (deskew passes, alternative OCR settings) until the rating is OK or GOOD; record the final rating in the ledger.
   - Step C: Register the OCR'd file as a new row in `_corpus_planning/05_source_matrix.md` with the computed SHA-256, `quotable: yes`, a chosen `primary_or_supporting` role, and a `subcorpora` cell listing the topic numbers the chapter ledger says will cite this PDF.

2. **Track A Milestone 2 — Schema, diagnostics, and manifest extension**
   - Step A: Append `Node type` and `edges` to `OPTIONAL_FRONTMATTER` in `scripts/kb/lint_cards.py` and to `FRONTMATTER_FIELDS` in `scripts/kb/build_manifest.py`.
   - Step B: Implement the EDGE-001 raw-frontmatter validator that runs **before** `_split_frontmatter` flattens — it scans the raw frontmatter text for `edges:` content and rejects object-array forms (`{...}`, `[{...}]`) and inline YAML. The check must run in both the linter pre-flatten pass and the manifest-builder frontmatter extraction.
   - Step C: Implement the edge re-parser that consumes the `"; "`-joined string emitted by `_split_frontmatter` and produces a list of `(edge_type, target, optional_note)` triplets.
   - Step D: Implement EDGE-002 (target not found), EDGE-004 (unknown edge type), and the `Node type:` registry validator (FM-* family extension for value validation).
   - Step E: Implement EDGE-003 cross-corpus DAG cycle detection, scoped to `depends_on` and `prerequisite_for` only, with direction normalization so `A prerequisite_for B` is internally stored as `B depends_on A` before cycle detection; reciprocal types are excluded from the DAG entirely.
   - Step F: Register `RULE-EDGE-SYNTAX`, `RULE-EDGE-TARGET`, `RULE-EDGE-CYCLE`, `RULE-EDGE-TYPE`, and `RULE-NODE-TYPE` rows in `_corpus_planning/06_rule_registry.md` with their respective diagnostic codes and severity.
   - Step G: Add `cards.edges TEXT` (JSON-encoded triplet list, nullable) and `cards.node_type TEXT` (scalar string, nullable) to the SQLite schema in `scripts/kb/build_manifest.py`; add `node_type` to the `cards_fts` virtual table column list; deliberately omit `edges` from `cards_fts` with a comment explaining the rationale.
   - Step H: Add pytest fixtures under `scripts/kb/tests/test_lint_cards.py` covering EDGE-001 (raw-text rejection of object-array syntax), EDGE-002 (unresolvable target, ambiguous basename), EDGE-003 (DAG cycle including a prerequisite-direction-normalized cycle; reciprocal types allowed bidirectionally), EDGE-004 (unknown edge type), Node-type registry rejection, manifest round-trip on `edges` and `node_type`, FTS5 `node_type` query, and FTS5 schema assertion that `edges` is NOT indexed.
   - Step I: Run the full existing gate stack on the 138 existing cards; resolve any regression caused by the schema additions.

3. **Track A Milestone 3 — HTML render pipeline**
   - Step A: Implement `scripts/kb/build_html_cards.py` that reads `.claude/kb_manifest.sqlite` and, for every row where `deliverable_ready` is truthy, emits a `<basename>.html` under `.claude/dist/cards/`. Body Markdown is converted via `markdown.markdown(body, extensions=["tables", "fenced_code", "attr_list"])`; all body text passes through `html.escape()` for any user-content interpolation outside the converted Markdown body.
   - Step B: Implement `.claude/dist/INDEX.html` with three views — by-topic (one `<details>` block per `01..17_<topic>`), by-node-type (one block per `Node type:` value), by-chapter (one block per source matrix path, including `notes/CFA_note_2.ocr.pdf` once Track B is complete) — all using `<details>` / `<summary>` for collapse-expand and anchor links for navigation. Zero `<script>` tags.
   - Step C: Implement auxiliary-file exclusion mirroring `scripts/kb/build_manifest.py`: skip basenames starting with `_`, `INDEX.md`, and `README.md`. The chapter ledger `_cfa_note_2_chapter_ledger.md` is excluded by this rule.
   - Step D: Implement `--include-drafts` CLI flag rendering `deliverable-ready: false` cards with a visible HTML banner (`<div class="draft-banner">DRAFT</div>` plus CSS) so they are clearly distinguishable.
   - Step E: For cards lacking `edges:`, the renderer derives neighbor links from `Repo touchpoints:` and `## See Also`, marking them visually as "untyped" so the user knows the fallback is in effect.
   - Step F: Add pytest fixtures under `scripts/kb/tests/test_build_html_cards.py` covering the deliverable-ready filter, no-`<script>` invariant, HTML escape correctness, auxiliary-file exclusion, edge-fallback rendering for un-migrated cards, INDEX three-view rendering, and a "no remote URL" assertion across the entire `.claude/dist/` output.
   - Step G: Add a paragraph to `README.md` (Active Stack section) and `CLAUDE.md` (Active Stack section) listing the `markdown` 3.10.2 library as the HTML-render dependency and explicitly forbidding `pandoc`, `pyyaml`, `networkx`, `graphviz`, and `pip install` in the build pipeline.

4. **Track B Milestone 4 — Chapter ledger and canonical cards**
   - Step A: Author `.claude/knowledge/_cfa_note_2_chapter_ledger.md` as a fixed-column pipe-markdown table whose header is `| chapter | pdf_pp | intended_subcorpus | intended_card_basename |`. Each row corresponds to one chapter / topic section of the OCR'd PDF and names the canonical subcorpus and card-basename it will produce.
   - Step B: Author 15-30 cards under the appropriate `<NN>_<topic>/` directories with `Primary raw source: notes/CFA_note_2.ocr.pdf pp.<N-M>`, populating the new `Node type:` field, the new `edges:` field (basename-shorthand within the subcorpus, repo-relative paths across), and all existing required frontmatter fields. Use the existing 7-step methodology for card authoring.
   - Step C: For each card, verify the `pp.<N-M>` range in `Primary raw source:` is contained within the ledger entry for that card's chapter; resolve any discrepancies before the linter run.
   - Step D: Re-run the full gate stack (lint, manifest, HTML build); confirm the new cards appear in `.claude/dist/INDEX.html`'s by-chapter view and that the by-node-type view's counts increase accordingly.

### Dependencies

- Milestone 1 (Track B source remediation) ⟶ Milestone 4 Step B: canonical cards cannot be authored until the OCR'd PDF is registered.
- Milestone 2 (Track A schema) ⟶ Milestone 3 (Track A HTML render) AND Milestone 4 (Track B cards).
- Milestone 3 (Track A HTML render) is independent of Milestone 1 and Milestone 4 — it ships over the existing 138 cards even if Track B is deferred.
- Milestone 4 depends on BOTH Milestone 1 (remediated source) AND Milestone 2 (schema accepts the new cards).

## Task Breakdown

Each task carries exactly one routing tag: `coding` (implemented by Claude) or `analyze` (executed via `/humanize:ask-codex`).

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task1 | OCR `notes/CFA_note_2.pdf` locally; iterate OCR options until `python tools/audit_pdf_quality.py` rates `notes/CFA_note_2.ocr.pdf` at OK or GOOD; record final rating. | AC-1 | coding | - |
| task2 | Register the OCR'd file in `_corpus_planning/05_source_matrix.md` with SHA-256, a `subcorpora` value subset of `01..17`, `quotable: yes`, and a chosen role; verify `python scripts/kb/check_source_matrix.py` exits 0. | AC-1, AC-2 | coding | task1 |
| task3 | Extend `OPTIONAL_FRONTMATTER` in `scripts/kb/lint_cards.py` and `FRONTMATTER_FIELDS` in `scripts/kb/build_manifest.py` with `Node type` and `edges`. | AC-3, AC-8 | coding | - |
| task4 | Implement EDGE-001 raw-frontmatter pre-flatten validator (rejects object-array `{...}` / `[{...}]` syntax) wired into both the linter and the manifest builder. | AC-3 | coding | task3 |
| task5 | Implement the `; `-joined-string edge re-parser producing typed `(edge_type, target, optional_note)` triplets. | AC-3 | coding | task3 |
| task6 | Implement EDGE-002 (target not found, including ambiguous-basename detection), EDGE-004 (unknown edge type), and the `Node type:` registry validator (FM-* family). | AC-3, AC-4, AC-8 | coding | task5 |
| task7 | Implement EDGE-003 cross-corpus DAG cycle detection scoped to `depends_on` + `prerequisite_for` with direction normalization (`A prerequisite_for B` → `B depends_on A` internally). | AC-4 | coding | task6 |
| task8 | Register `RULE-EDGE-SYNTAX`, `RULE-EDGE-TARGET`, `RULE-EDGE-CYCLE`, `RULE-EDGE-TYPE`, and `RULE-NODE-TYPE` rows in `_corpus_planning/06_rule_registry.md` with diagnostic codes and severities. | AC-3, AC-4, AC-8 | coding | task7 |
| task9 | Extend the `cards` SQLite table in `scripts/kb/build_manifest.py` with `edges TEXT` (JSON-encoded triplet list, nullable) and `node_type TEXT` (scalar, nullable); add `node_type` to `cards_fts`; deliberately exclude `edges` from FTS5 with an in-code rationale comment. | AC-5 | coding | task6 |
| task10 | Add pytest fixtures under `scripts/kb/tests/test_lint_cards.py` covering EDGE-001 (raw-text rejection of object-array), EDGE-002 (unresolved + ambiguous basename), EDGE-003 (DAG cycle including normalized prerequisite-direction cycle, reciprocal types allowed bidirectionally), EDGE-004 (unknown type), Node-type registry, manifest round-trip on `edges` and `node_type`, FTS5 `node_type` query, and FTS5 schema assertion that `edges` is NOT indexed. | AC-3, AC-4, AC-5, AC-8 | coding | task7, task9 |
| task11 | Run `python scripts/kb/lint_cards.py`, `--check-deps`, `--check-skills`, `--check-style-guide`, `--check-primitives`, `python scripts/kb/check_source_matrix.py`, `python scripts/kb/build_manifest.py --retraction-check`, `python scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md`, and `pytest scripts/kb/tests/ tools/tests/` against the 138 existing cards; resolve any regression caused by schema additions. | AC-7 | analyze | task10 |
| task12 | Author `.claude/knowledge/_cfa_note_2_chapter_ledger.md` as a fixed-column pipe-markdown table (`| chapter | pdf_pp | intended_subcorpus | intended_card_basename |`) covering every chapter of the OCR'd PDF. | AC-9 | analyze | task1 |
| task13 | Implement `scripts/kb/build_html_cards.py` reading `.claude/kb_manifest.sqlite`; emit per-card `.html` under `.claude/dist/cards/` (HTML escape body, ASCII diagrams in `<pre>`, `markdown` library for body rendering); mirror manifest's auxiliary-file exclusion; support `--include-drafts` flag with visible draft banner; for cards lacking `edges:` fall back to `Repo touchpoints:` + `## See Also` for neighbor links. | AC-6 | coding | task9 |
| task14 | Implement `.claude/dist/INDEX.html` with three views (by-topic, by-node-type, by-chapter) using `<details>` / `<summary>`; zero `<script>` tags; minimal embedded CSS; open via `file://` without errors. | AC-10 | coding | task13 |
| task15 | Add pytest fixtures under `scripts/kb/tests/test_build_html_cards.py` covering deliverable-ready filter, no-`<script>` invariant, no remote URL, HTML escape correctness, auxiliary-file exclusion, edge fallback for un-migrated cards, INDEX three-view rendering, draft-banner under `--include-drafts`. | AC-6, AC-10 | coding | task14 |
| task16 | Document `markdown` 3.10.2 as the HTML-render dependency in `README.md` and `CLAUDE.md` Active Stack sections; add a smoke check that the build pipeline does not invoke `pandoc`, `pip install`, `pyyaml`, `networkx`, `graphviz`, or any HTTP client. | AC-11 | coding | task15 |
| task17 | Author 15-30 cards under appropriate `<NN>_<topic>/` directories from `notes/CFA_note_2.ocr.pdf`, populating `Primary raw source:` (with pp range contained in the ledger), `Node type:`, `edges:` (basename in-subcorpus, repo-relative cross-subcorpus), and all required frontmatter fields. | AC-1, AC-2, AC-3, AC-8, AC-9 | coding | task2, task11, task12 |
| task18 | Re-run the full gate stack (linter, manifest, HTML build) after Track B cards are authored; verify the new cards appear in `.claude/dist/INDEX.html`'s three views; verify the by-chapter view groups them by ledger chapter. | AC-6, AC-9, AC-10 | analyze | task16, task17 |
| task19 | Final cross-vertical Codex review of plan compliance covering schema migration, gates, HTML pipeline, ledger correctness, OCR remediation outcome, and existing-corpus invariance. | All | analyze | task18 |

## Claude-Codex Deliberation

### Agreements
- The 17-area enum is a hard contract enforced by `scripts/kb/check_source_matrix.py`; a subcorpus 18 cannot ship without modifying gate code and CLAUDE.md.
- SCAN-rated PDFs cannot appear in any card's `Primary raw source:` or `Supporting sources:` (`scripts/kb/lint_cards.py` source-citation check fires on all cards, not only `deliverable-ready: true` cards).
- Auxiliary `_*.md` files are the canonical home for non-deliverable content; both the linter and the manifest builder skip them (the chapter ledger lives here).
- The frontmatter parser `_split_frontmatter` joins bulleted optional-field values with `"; "`; the `edges:` syntax is constrained to be compatible with that flattening, with EDGE-001 inspecting the raw frontmatter text BEFORE flattening to catch object-array forms.
- The HTML render pipeline is manifest-driven (Codex round-1 Alt-7), not raw-MD-driven, so all gate compliance is implicit.
- DAG cycle detection is scoped to `depends_on` and `prerequisite_for` only; other edge types (`contrasts_with`, `applies_to`, `defines`, `cited_by`, `part_of`, `extends`, `motivates`) may appear bidirectionally without diagnostic.
- The HTML INDEX is zero-JavaScript, using `<details>` / `<summary>` for filter views.
- `markdown` 3.10.2 (verified installed) is the rendering library; `pandoc`, `pyyaml`, `networkx`, `graphviz` are NOT permitted (not installed; `pip` itself unavailable on this system).
- Existing 138 cards are NOT migrated to `edges:` in this plan; the HTML renderer falls back to `Repo touchpoints:` + `## See Also` for un-migrated cards (Codex round-1 OPTIONAL_IMPROVEMENT 3 accepted).
- The chapter ledger is a fixed-column machine-readable table (Codex round-2 OPTIONAL_IMPROVEMENT 2 accepted).
- Direction normalization rewrites `A prerequisite_for B` as `B depends_on A` internally before cycle detection (Codex round-2 OPTIONAL_IMPROVEMENT 1 accepted).
- EDGE-001 raw-frontmatter validation runs in BOTH the linter pre-flatten pass AND the manifest builder's frontmatter extraction (Codex round-2 OPTIONAL_IMPROVEMENT 3 accepted).

### Resolved Disagreements
- **Subcorpus 18 vs canonical 01..17**: Claude v1 proposed `18_personal_notes`; Codex round-1 showed `check_source_matrix.py` rejects any value outside `01..17`. Resolution: cards land under existing `01..17` by topic; auxiliary content in `_*.md` files inside the relevant directory.
- **Lower-bound source policy**: Claude v1 proposed `[UNCITED — verify]` draft cards citing the SCAN PDF; Codex round-1 showed source-matrix gates fire on ALL cards, not only deliverable-ready. Resolution: SCAN PDF content stays in auxiliary `_*.md` files only until remediated; the user chose OCR-locally (DEC-1) to unlock canonical cards.
- **DAG cycle scope**: Claude v1 listed four DAG-required types (`depends_on, prerequisite_for, extends, motivates`); Codex round-1 warned `extends` and `motivates` are over-strict. Resolution: scope narrowed to `depends_on` + `prerequisite_for` only.
- **`edges:` syntax**: Claude v1 contemplated YAML object-array syntax; Codex round-1 showed `_split_frontmatter` flattens with `"; "`. Resolution: bulleted `- <edge_type>:<target>` lines re-parsed from the flattened `"; "`-joined string; EDGE-001 inspects raw text BEFORE flatten to reject object-array form.
- **EDGE-005 source authorization**: Claude v1 proposed extending source-matrix authorization to cross-card edges; Codex round-1 objected — conflates concerns. Resolution: EDGE-005 dropped; source-matrix authorization stays scoped to citations.
- **`edges` vs `node_type` storage**: Claude v1 said both JSON-encoded; Codex round-1 corrected — `edges` is JSON, `node_type` is scalar. Resolution: as Codex specified.
- **Migration of 138 existing cards**: Claude v1 left this open; Codex round-1 noted neighbor density depends on the answer. Resolution: defer (user DEC-3); HTML renderer falls back to `Repo touchpoints:` + `## See Also`.
- **Direction normalization for `prerequisite_for`**: Codex round-2 OPTIONAL_IMPROVEMENT 1 — normalize `A prerequisite_for B` to `B depends_on A` before cycle detection. Resolution: accepted into Milestone 2 Step E and task7.
- **Ledger machine-readability**: Codex round-2 OPTIONAL_IMPROVEMENT 2 — fixed-column table. Resolution: accepted into AC-9, Milestone 4 Step A, and task12.
- **EDGE-001 timing**: Codex round-2 OPTIONAL_IMPROVEMENT 3 — raw-frontmatter validation must run before lint flatten AND before manifest parsing. Resolution: accepted into Milestone 2 Step B and task4.

### Convergence Status
- Final Status: `converged`
- Rounds executed: 2 (round 1: first-pass critique → Claude candidate v1; round 2: Codex review → declared `CONVERGED.` with zero REQUIRED_CHANGES and no high-impact DISAGREE).

## Pending User Decisions

All decisions surfaced during Phase 6 dialogue have been resolved. Recorded below for traceability:

- DEC-1: PDF remediation strategy for `notes/CFA_note_2.pdf` (currently SCAN, 0.4 cpp, 119 pages, iOS-scanned)
  - Claude Position: Auxiliary-only ledger as lower-bound default, OCR-locally as upper-bound option.
  - Codex Position: Must be answered before card implementation; OCR / replace / no-canonical-cards.
  - Tradeoff Summary: Auxiliary-only ships fastest but leaves the user's notes content unreachable as canonical cards until later. OCR locally delivers the full upper-bound at the cost of OCR-tooling setup and re-audit iteration.
  - Decision Status: **User chose OCR locally + re-audit.** Track B is unlocked; tasks 1, 2, 12, 17, 18 are in scope.
- DEC-2: Edge target form for the new `edges:` field
  - Claude Position: Basename in-subcorpus / repo-relative path cross-subcorpus, mirroring `## See Also` (basename, DENS-002-validated) and `Repo touchpoints:` (repo-relative path) conventions.
  - Codex Position: Edge target canonicalization needs explicit resolution.
  - Tradeoff Summary: Mirroring existing conventions keeps authoring ergonomic; the EDGE-002 resolver also stays simple.
  - Decision Status: **User chose Basename in-subcorpus / path cross-subcorpus.**
- DEC-3: Migration of existing 138 cards to populate `edges:` as part of this plan
  - Claude Position: Defer; HTML renderer uses `Repo touchpoints:` + `## See Also` as fallback edges.
  - Codex Position: Can be deferred only if HTML has a fallback for existing links.
  - Tradeoff Summary: Deferring keeps the plan scope tight; fallback preserves neighbor density on existing cards.
  - Decision Status: **User chose Defer; HTML uses fallback.**
- DEC-4: Typed node delivery mechanism
  - Claude Position: Explicit `Node type:` field in `OPTIONAL_FRONTMATTER`.
  - Codex Position: Explicit `Node type:` is the cleaner path; inferred typing is brittle.
  - Tradeoff Summary: Explicit field is deterministic and machine-readable; inferred typing is heuristic.
  - Decision Status: **Resolved via Claude/Codex agreement** in round 2 (no user override; locked-by-default).
- DEC-5: HTML output location
  - Claude Position: `.claude/dist/` (gitignored), matching the existing `.claude/kb_manifest.sqlite` build-output pattern.
  - Codex Position: Must be resolved before writing output; gitignore policy needs explicit choice.
  - Tradeoff Summary: `.claude/dist/` keeps source-of-truth and derived artifacts cleanly separated; `docs/` enables GitHub Pages publishing at the cost of repo churn.
  - Decision Status: **User chose `.claude/dist/` (gitignored).**
- DEC-6: DAG-required edge set
  - Claude Position: `depends_on` + `prerequisite_for` only, with direction normalization.
  - Codex Position: Restrict DAG checks to `depends_on` and maybe `prerequisite_for`.
  - Tradeoff Summary: A narrow DAG set matches existing `_dependency_order.md` semantics and avoids false-positive cycles on reciprocal edges.
  - Decision Status: **Resolved via Claude/Codex agreement** in round 2 (locked-by-default).
- DEC-7: Auxiliary file home for SCAN-derived study notes
  - Claude Position: `.claude/knowledge/_cfa_note_2_chapter_ledger.md` matching the `_chapter_overviews.md` precedent in subcorpus 03.
  - Codex Position: Where SCAN-derived study notes may live if they cannot become gated cards.
  - Tradeoff Summary: Auxiliary `_*.md` inside the knowledge tree is closer to where cards live and is skipped by both the linter and the manifest builder. Alternative `notes/` keeps it alongside the source PDF.
  - Decision Status: **Resolved by default** to `.claude/knowledge/_cfa_note_2_chapter_ledger.md` (matches existing auxiliary precedent; user did not object).

## Implementation Notes

### Code Style Requirements
- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", "Track A", "Track B", or similar workflow markers. These terms belong to plan documentation only; the resulting codebase uses descriptive, domain-appropriate naming (function names, variable names, file names, log messages).
- Diagnostic codes (`EDGE-001`..`EDGE-004`) and rule IDs (e.g. `RULE-EDGE-SYNTAX`) ARE permitted in code and rule-registry rows; those are stable software identifiers, not workflow markers.
- Card frontmatter field names (`Node type:`, `edges:`) ARE permitted in cards, lint code, and manifest schemas; those are deliverable schema fields, not workflow markers.
- ASCII diagrams in HTML output are wrapped in `<pre>` and the surrounding card body passes through `html.escape()` for any literal text rendered outside the converted Markdown body.

--- Original Design Draft Start ---

# Typed-Edges Knowledge Graph And HTML Cards For CFA Notes

## Original Idea

Create a distilled, complete, comprehensive knowledge graph with proper knowledge cards in HTML format derived from the notes in /home/jakeshea/CFA_reading/notes/CFA_note_2.pdf. Goals: (1) extract every distinct concept / definition / formula / mnemonic from the PDF without losing coverage; (2) organize the concepts into an explicit knowledge graph with typed nodes (e.g. Concept, Formula, Definition, Mnemonic, Example, Section) and typed edges (defines, depends_on, contrasts_with, part_of, applies_to, etc.); (3) render each node as a self-contained HTML knowledge card with the card's primary fact, supporting context, citations back to the source PDF (page + section), and links to neighbor nodes in the graph; (4) emit a top-level INDEX/graph view (HTML) that lets the reader traverse the entire CFA_note_2.pdf corpus by topic, by chapter, and by node-type. Constraints: respect the project's Critical Rules — no worked numerical examples in deliverables (formulas + reasoning yes, plug-and-chug arithmetic no); every card must carry a PDF + page citation; ASCII / pipe-markdown diagrams inside the HTML body (no external images); the source is a single PDF so the EPUB-blacklist does not apply but the OK/GOOD-only PDF rule does; the HTML output should be standalone (no JS frameworks, minimal CSS), suitable for opening locally in a browser. Please brainstorm with Codex to produce a concrete idea document covering: scope and target audience, node/edge taxonomy, card template fields, graph-extraction methodology (how to walk the PDF and decide what becomes a node vs an edge), HTML rendering approach (static-site generator vs hand-rolled), directory layout, INDEX page design, and a phased rollout (pilot chapter → full corpus). Also propose how this fits into the existing .claude/knowledge/ topic-area layout — should CFA_note_2.pdf live in a new subcorpus, or be folded into an existing one?

## Primary Direction: Frontmatter Typed-Edges Extension

### Rationale

Stay Markdown-canonical and extend YAML frontmatter with a typed `edges:` field plus a new EDGE-* lint diagnostic family; HTML is a rendered view of the augmented source, not the source itself.

### Approach Summary

Extend the YAML frontmatter schema in `.claude/knowledge/<NN>_*/<card>.md` files with a new optional `edges:` field that explicitly declares typed relationships between cards. Keep Markdown as the canonical source; augment the linting and manifest infrastructure to consume the new field; emit HTML cards + an HTML INDEX as a derived view at build time.

1. **Parse the `edges:` field.** Add `edges` to `OPTIONAL_FRONTMATTER` in `scripts/kb/lint_cards.py` (alongside `LOS`, `Default skill`, etc.). Each entry is a `{type, target, [optional: note]}` triplet, either YAML array (`[{type: depends_on, target: cb-foo.md}]`) or semicolon-delimited shorthand.
2. **Define the typed edge taxonomy.** Introduce a fixed registry of edge types — `defines`, `depends_on`, `contrasts_with`, `part_of`, `applies_to`, `prerequisite_for`, `extends`, `motivates`, `cited_by`. The taxonomy is open for additions via the existing `_corpus_planning/06_rule_registry.md` workflow.
3. **Register EDGE-* diagnostics.** Add 4-5 lint codes to the existing 41-diagnostic surface in `scripts/kb/lint_cards.py`: EDGE-001 (malformed syntax), EDGE-002 (target card not found), EDGE-003 (cycle detected), EDGE-004 (edge type not in registry), and EDGE-005 (cross-subcorpus edge to a subcorpus not authorized by `_corpus_planning/05_source_matrix.md`). Mirrors the structure used by the recent `TRANS-001` work.
4. **Validate cross-references and detect cycles.** Reuse the DAG patterns already present in `_check_deps()` and `_find_cycle()` (currently scoped to `_dependency_order.md` within a single subcorpus) and extend them to global edge graphs across all subcorpora.
5. **Extend the manifest.** Add an `edges TEXT` column to the `cards` table in `scripts/kb/build_manifest.py` (nullable for backward compatibility). Capture typed edges as a JSON array per card. Optionally expose edges in `cards_fts` for search; defer if measured latency hurts.
6. **Author the new subcorpus.** Run the existing 7-step gate-first pipeline against `notes/CFA_note_2.pdf`: audit via `tools/audit_pdf_quality.py` → register one row in `_corpus_planning/05_source_matrix.md` → `_dependency_order.md` → 15-30 cards under `.claude/knowledge/18_personal_notes/` (or a topic-area subcorpus if the audit shows it fits one of the 17 existing slots) → manifest build → outline → volume draft. Cards now ship with the new `edges:` field populated alongside the existing `Repo touchpoints:`.
7. **Render HTML cards + INDEX (first-class derived view).** A new `scripts/kb/build_html_cards.py` (~150-200 LOC, Python stdlib + already-installed `markdown` 3.10.2) walks `.claude/knowledge/<NN>_*/*.md`, parses frontmatter, renders body MD to HTML, and emits:
   - `.claude/cards/<basename>.html` — per-card pages with `<meta>` tags for frontmatter, semantic `<section>` body, ASCII diagrams in `<pre>`, citation lines in `<span class="source">`, and `<nav>` neighbor links resolved from the typed `edges:` field.
   - `.claude/INDEX.html` — single-page navigator with three views: by-topic (subcorpus tree), by-node-type (filter on edge-derived classification), and by-chapter (PDF page ranges). Pure HTML5 + embedded CSS; zero JavaScript.
   - `.claude/kb_cards_index.json` — machine-readable per-card metadata sidecar.

### Objective Evidence

- **Existing frontmatter schema in `scripts/kb/lint_cards.py` lines 131-147.** `REQUIRED_FRONTMATTER = ["Use when", "Primary raw source", "Supporting sources", "Repo touchpoints", "Out of scope", "Version family", "CFA Relevance", "Source Stance"]` and `OPTIONAL_FRONTMATTER = ["LOS", "Default skill", "Also relevant skills", "Routing tags", "deliverable-ready"]`. Adding `edges` to the optional list is a one-line addition with parser continuation logic that already handles multi-line bullet fields.
- **Implicit edge patterns in 149 of 164 cards (~90% adoption).** Sampled cards in `.claude/knowledge/08_convertible_bonds/` and `.claude/knowledge/06_fixed_income_and_credit/` (e.g. `cb-conversion-feature-mechanics.md`, `fi-cash-bond-liquidity.md`) all carry prose-only `Repo touchpoints:` lists pointing to related cards. The typed `edges:` field formalizes what is already written informally.
- **Dependency infrastructure already enforces a DAG.** `_dependency_order.md` in each subcorpus, parsed by `scripts/kb/lint_cards.py` lines 1381-1505, declares prerequisite DAGs (`- card:` / `- prerequisite:` lines) with cycle detection via `_find_cycle()` (line 1478). The same machinery generalizes to cross-card edges.
- **Diagnostic registration pattern is well-trodden.** `_corpus_planning/06_rule_registry.md` + `scripts/kb/check_rule_registry.py` already document how new diagnostic codes are added. Recent `TRANS-001` work (commits `df69fe0`, `1a43bf8`, `54a725e`, `880d41a`) shows the exact pattern for adding a new diagnostic family.
- **Manifest architecture supports new columns.** `scripts/kb/build_manifest.py` lines 52-66 (frontmatter field list) and 701-738 (SQLite schema) make adding an `edges TEXT` column trivial; the manifest already stores other multi-value text fields (`repo_touchpoints TEXT`, `referenced_paths TEXT`).
- **Test precedent.** `scripts/kb/tests/test_lint_cards.py` (~3100 lines, fixture-driven, organized by `prohibited/` / `allowed/` / `ignored/` buckets) provides a low-friction harness for EDGE-* fixtures.
- **Stdlib sufficiency for HTML render.** Python `markdown` 3.10.2 is already installed; `pandoc` is NOT. Stdlib-only path uses `pathlib`, `re`, `html.escape()`, plus the `markdown` library for body conversion. No new external dependencies.
- **Volume of affected cards.** 138 existing cards across 6 completed subcorpora (08, 06, 07, 09, 05, 03) per `STATUS.md` and the FTS5 manifest; 90% already have `Repo touchpoints:` data ready to migrate to typed `edges:`.
- **CFA_note_2.pdf scope (preliminary).** 119 pages, ~110 MB raw, iOS-scanned. `pdftotext` first-page sample shows quantitative-methods content (ANOVA, AIC, BIC, regression assumptions, Chi-square test, VIF). OCR quality must be verified via `tools/audit_pdf_quality.py` before authoring begins.
- **No conflicting precedent.** Grep across `scripts/kb/` returns zero existing `edge`/`graph`/`relationship` infrastructure beyond the per-subcorpus `_dependency_order.md` files; nothing to retire.

### Known Risks

- **Manifest schema migration.** Adding the `edges` column requires consumers (KB search, downstream tools) to tolerate a new field. Mitigation: nullable column with empty-string default; the manifest builder already handles schema evolution (DEC-2 EPUB-blacklist was added the same way). Risk: low.
- **Cross-subcorpus cycle detection.** The existing `_find_cycle()` is subcorpus-scoped; cross-subcorpus edges (e.g. `08 → 07 → 08`) require a global DFS over the combined graph, with computational cost growing as O(V+E). Mitigation: run the global cycle check only under `--check-edges` or in the `--check-deps` pass, not on every lint invocation. Risk: medium.
- **`edges:` syntax design.** Two reasonable encodings (YAML array of triplets vs. semicolon-delimited shorthand) — author ergonomics vs. parser simplicity. Mitigation: pick semicolon shorthand for the pilot (lower author friction), upgrade to YAML array if note-fields become valuable. Risk: low.
- **Cross-subcorpus edge authorization.** Cards in subcorpus 08 should not be allowed to draw edges to cards in subcorpora not covered by their `Primary raw source:` matrix row. Mitigation: reuse the source-matrix authorization pattern already enforced by CITE-012. Risk: low.
- **OCR quality of CFA_note_2.pdf.** Preliminary `pdftotext` extraction shows encoding noise (Chinese watermarks garbled, statistical-table layout corrupted). If `tools/audit_pdf_quality.py` rates the PDF `SCAN` or `POOR`, citations become provisional (`[UNCITED — verify]`) until a clean publisher edition is sourced. Mitigation: audit FIRST; if quality is poor, scope the pilot to only the chapters with adequate OCR. Risk: medium and front-loaded.
- **HTML INDEX scaling.** A single `.claude/INDEX.html` covering 138+ existing cards plus the new ~15-30 from CFA_note_2.pdf is well within stdlib rendering limits. If the corpus grows past ~400 cards, the single-page INDEX may need pagination or progressive disclosure (CSS `<details>`-driven, no JS). Risk: low (deferred).

## Alternative Directions Considered

### Alt-1: Orthodox Pipeline + Pandoc HTML View
- Gist: Replay the existing 7-step gate-first methodology for `CFA_note_2.pdf` in a new `18_personal_notes` subcorpus and bolt on an 8th step that converts every MD card to a standalone HTML page plus an `INDEX.html`. Because `pandoc` is not installed on the system, the renderer substitutes Python's `markdown` library (3.10.2, already present). Estimated 150-200 LOC for `scripts/kb/build_html_cards.py`; reuses the 6-subcorpus authoring template verbatim.
- Objective Evidence:
  - `.claude/knowledge/08_convertible_bonds/` (24 cards) — exemplar pattern for a completed subcorpus authored end-to-end through the 7-step methodology.
  - `scripts/kb/lint_cards.py` (1187 LOC, 41 diagnostic codes across 12 categories) and `scripts/kb/build_manifest.py` (736 LOC) — gate infrastructure that the new HTML pass would slot beside, not replace.
  - Python `markdown` 3.10.2 is installed; `which pandoc` returns empty — substitution is mandatory.
  - 17 topic areas already defined in `_corpus_planning/02_recommended_books.md`; slot `18_personal_notes` is the natural new home if the PDF spans multiple existing topics.
  - No prior `.html` output anywhere in the repo; this would be greenfield rendering.
- Why not primary: Direction 1 delivers HTML cards but at higher implementation surface (~150-200 LOC vs. ~50-100 in the primary), lower declared confidence (medium, due to the pandoc-substitution caveat), and infers the typed graph from `Repo touchpoints:` + `_dependency_order.md` heuristics rather than capturing it explicitly — covering "~70% of the full graph" per the explorer's own estimate. The primary lifts that ceiling.

### Alt-2: Native HTML Cards + Sidecar Graph JSON
- Gist: Author cards directly as `.html` files with `<meta>` tags encoding the frontmatter and a sibling `*-meta.json` carrying the same metadata. Each subcorpus directory gains a `graph.json` enumerating typed nodes/edges, and a global `.claude/knowledge/graph_manifest.json` lists every subcorpus and its graph file. The build toolchain is rewritten end-to-end: `scripts/kb/parse_html_cards.py` replaces the MD parser; `lint_cards.py` branches between MD and HTML linting paths.
- Objective Evidence:
  - `scripts/kb/build_manifest.py` lines 120-153 (`_split_frontmatter` regex on `^([A-Za-z][A-Za-z\- ]+):\s*(.*)$`) and lines 156-168 (`_HEADING_RE` Markdown-heading regex) — both must be re-implemented for HTML structure parsing.
  - `scripts/kb/lint_cards.py` (~2445 LOC) — 20-30% of the 41-49 diagnostic codes (SEC-001..003 section ordering, DENS-001..003 citation density, PRIM-001..006 diagram primitives, NUM-001..002 numerical-example heuristics) rely on Markdown-specific regex patterns that would need parallel HTML implementations.
  - Zero existing `.html` files in the repo (`find ... -name "*.html"` returns empty); this is the most pattern-divergent of the surviving directions.
  - 138 cards across 6 completed subcorpora would need migration, OR the linter would need a per-card MD-vs-HTML format switch with feature-parity testing on both branches.
- Why not primary: Largest tooling refactor, breaks the Markdown-canonical pattern proven across 138 existing cards, introduces a sidecar-sync risk (HTML and `*-meta.json` can drift) with no enforcement mechanism, and offers no functional advantage over the primary's typed-edges-in-MD-plus-rendered-HTML approach — both produce HTML cards and an explicit typed graph; only the canonical-format axis differs.

### Alt-3: Topic-Distributed Across Existing 17 Subcorpora
- Gist: Don't create a new subcorpus. Audit `CFA_note_2.pdf` chapter-by-chapter, identify the matching CFA topic area for each chapter (quantitative-methods → 01, FRA → 03, etc.), and author cards into the appropriate existing subcorpus directories, all citing `notes/CFA_note_2.pdf` in their `Primary raw source:` field. Build a single source-filtered HTML index page that lists every card sourced from this PDF, grouped by subcorpus, with cross-links to sibling cards in the same subcorpus anchored on other sources.
- Objective Evidence:
  - `_corpus_planning/05_source_matrix.md` lines 154-174 — the `subcorpora` column already authorizes multi-topic PDFs across multiple subcorpora; the CFA combined PDF is cited across 6 (`03, 05, 06, 07, 08, 09`) and Hull across 3 (`06, 07, 08`).
  - `scripts/kb/build_manifest.py` line 331-335 — subcorpus is derived from the directory path; lines 704 and 722 already expose `subcorpus` and `cited_source_paths` columns, so a query `WHERE cited_source_paths LIKE '%CFA_note_2%'` is native.
  - 17 placeholder subcorpus directories already exist (`01_quantitative_methods/`, `02_economics/`, etc.) — no skeleton work needed before authoring.
  - `.claude/knowledge/INDEX.md` is hand-maintained Markdown; extending it with a "by-source" row is straightforward.
- Why not primary: Hinges on a manual chapter-by-chapter topic audit of all 119 pages before the first card can be authored; preliminary `pdftotext` evidence is inconclusive about how multi-topic the PDF actually is, and pre-committing to distribution may overengineer if it turns out to be a focused single-topic study aid (in which case a single subcorpus is cleaner). The primary direction sidesteps this binary by treating placement as a deferred decision — the same typed-edges work applies whether the cards land in `18_personal_notes` or in distributed existing subcorpora.

### Alt-4: Single-File Self-Contained HTML Book
- Gist: Skip per-card files entirely. Distill `CFA_note_2.pdf` into one Markdown intermediate volume draft following the pattern of `volumes/cb-volume-draft.md`, then convert it to ONE standalone `.html` file (~1.5-3 MB) with embedded TOC via `<details>`/`<summary>`, anchored sections, inline ASCII diagrams in `<pre><code>`, `**Source:**` markers preserved as `<span class="source">`, and a table-based "graph view" mapping concept → node-type → anchor. Validate citations on the MD intermediate via `scripts/kb/check_volume_citations.py`; HTML is derived and not separately linted.
- Objective Evidence:
  - `volumes/` directory holds six completed Markdown volume drafts (cb, fi, derivatives, fra, equity, pm; 538-1540 lines each) using the Preface → Chapter N (H2) → Section N.M (H3) → `**Source:**` inline pattern — proven template.
  - `scripts/kb/check_volume_citations.py` (295 LOC) accepts inline `**Source:**`, anchored relative-path links to `.md#section`, and footnotes; it's Markdown-native, so the intermediate MD can be linted with zero new code.
  - `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` and the TRANS-001 backing-card-link pattern show that single-file aggregations of per-chapter content are an active pattern.
  - File size analysis: 119-page PDF → ~3 MB self-contained HTML, well within browser comfort range for a `file://` URL.
- Why not primary: Produces one HTML document, not "self-contained HTML knowledge cards" per node as the user's requirement (3) literally specifies; degrades the "explicit knowledge graph with typed nodes and typed edges" to an embedded table and loses per-node URL addressability for sharing or linking. Higher delivery velocity but less faithful to the spec.

### Alt-5: Build-Time Static Graph SVG Viewer
- Gist: Card authoring stays in Markdown with no schema change. Add a graph-extraction phase to `scripts/kb/build_manifest.py` (or a separate `scripts/kb/build_graph.py`) that walks the manifest's `referenced_paths` and citation columns, derives typed nodes and edges heuristically from headings + `Repo touchpoints:` + `Supporting sources:`, lays them out via a deterministic DAG toposort, and emits a static SVG using Python stdlib `xml.etree.ElementTree`. Wrap the SVG in a single `graph.html` page with a sidebar card list and a heading-based filter. Zero JavaScript. Estimated 300-500 LOC.
- Objective Evidence:
  - `scripts/kb/build_manifest.py` lines 171-184 (`_extract_referenced_paths()`) already extracts cross-card paths during the manifest pass — the natural piggyback point.
  - Card schema is uniform: every card has `Primary raw source:`, `Supporting sources:`, `Repo touchpoints:` — structured enough to derive edges without a new authoring step.
  - `graphviz` (`dot`) is NOT installed; `networkx` is NOT installed in the environment — so the renderer must be pure stdlib. `xml.etree.ElementTree` is available in stdlib.
  - Zero existing `.svg` or `.html` output in the repo — greenfield rendering.
  - PDF preliminary scan suggests ~80-120 nodes after distillation, comfortably within DAG-layout readability.
- Why not primary: Focuses on the graph-view artifact, not the card-rendering deliverable; would need to be paired with another direction to produce the HTML cards the user explicitly asked for. The DAG layout is also brittle for dense card clusters and offers no advantage over the primary's typed `edges:` field once the structured edge data exists. A natural Phase-3 add-on once the primary lands.

## Synthesis Notes

The primary direction can absorb the strongest contributions of three alternatives without rework. From **Alt-1 (Orthodox Pipeline + Pandoc HTML View)**, the Python-`markdown` stdlib renderer described in its proposed Step 8 should be promoted from the primary's "secondary, non-canonical" HTML mention to a first-class deliverable — emitting `.claude/cards/<basename>.html` and `.claude/INDEX.html` from the edges-augmented MD cards is the user's stated output, and the new script (`scripts/kb/build_html_cards.py`, ~150 LOC) belongs in the primary plan, not behind a feature flag. From **Alt-3 (Topic-Distributed Across Existing 17)**, placement is a deferred decision: if the upfront `tools/audit_pdf_quality.py` pass plus a chapter-by-chapter topic skim reveals multi-topic content, the same edges-augmented cards land across existing subcorpora; if the PDF is single-topic, they live in `18_personal_notes`. The typed `edges:` schema works identically either way. From **Alt-5 (Build-Time Static Graph SVG)**, the typed `edges:` frontmatter introduced by the primary is exactly the structured input a future graph-SVG renderer would need; building the primary first makes Alt-5 a cheap follow-up if the user later wants a force-graph view alongside the table-based INDEX. **Alt-2 (Native HTML)** and **Alt-4 (Single-File Book)** are NOT folded in: Alt-2's MD-to-HTML format swap is a high-cost refactor that buys nothing over the primary's render-from-MD approach, and Alt-4's single-file form violates the user's explicit "self-contained HTML knowledge card per node" requirement.

--- Original Design Draft End ---
