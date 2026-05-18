# CFA Exam-Focused Cheatsheet — Compressed-Notes Knowledge Map Plan

## Goal Description

Produce a SECOND HTML output target at `.claude/dist_summary/` that distils the
CFA Level 1 review-notes scan (`notes/CFA_note_2.pdf`, OCR-remediated to
`notes/CFA_note_2.ocr.pdf`) into a vivid, exam-focused **compressed notebook**
for graduate students — a clear knowledge map where each topic the exam will
cover is paired with a representative note/problem reference from the original
notes, so the deliverable replaces the original handwritten notes for study.

The cheatsheet has TWO authored source-of-truth inputs:

1. `.claude/knowledge/_cfa_note_2_chapter_ledger.md` — the 18-chapter
   coarse structure (chapter title, pp range, intended subcorpus,
   intended card basenames). Sequence defining.
2. `.claude/knowledge/_cfa_note_2_topic_taxonomy.json` — the fine
   structure: per-chapter topic decomposition (~88 topics), each with
   - `topic_label` — pedagogically clear short label.
   - `note` — an AUTHORED 1-3 sentence summary that EXPLAINS the
     concept (not just a verbatim fragment). Critical Rule 1
     compliant: no worked numerical calculations.
   - `anchor_pdf_pp` — the PDF page where the topic dominates.
   - `excerpts` — 1-4 VERBATIM OCR lines from `rec_texts`, each
     categorised as `formula` / `header` / `prose`. The build
     verifies every `raw_text` byte-for-byte against
     `rec_texts[rec_text_index]` in the underlying OCR JSON.
   - `worked_example_pages` — list of integers; pages where the
     original notes contain plug-and-chug calculations. These are
     NOT reproduced (Critical Rule 1); a per-chapter placeholder
     paragraph notes the page numbers.

The existing `.claude/dist/` full per-card HTML knowledge graph (139 cards) is
untouched. The cheatsheet build is deterministic, zero-JS, zero-remote URL,
print-friendly via `@media print` 2-column layout, and uses only the Python
standard library.

## Acceptance Criteria

- AC-1: Independent output target
  - `python3 scripts/kb/build_html_summary.py` creates
    `.claude/dist_summary/INDEX.html` and `.claude/dist_summary/summary_manifest.json`.
  - The cheatsheet build does NOT modify any file under
    `.claude/dist/` (byte-hash compared before vs after).
  - `--output-dir` inside `.claude/dist/` is rejected with `BuildError`
    (case-insensitive comparison).

- AC-2: Ledger anchoring + same-count reorder protection
  - Every renderable ledger row (canonical `01..17` subcorpus +
    parseable `pdf_pp`) pairs 1:1 with a curated `CHAPTERS` entry and
    a taxonomy chapter (by position).
  - Each `Chapter` declares `expected_subcorpus` + `anchor_basename`;
    build raises `BuildError` if either disagrees with the ledger row.
  - The taxonomy must also agree with the ledger on
    `chapter_title`, `pdf_pp`, and `intended_subcorpus` per chapter.

- AC-3: Pedagogical content (curated layer)
  - Each chapter emits 3 – 9 bullets, each a complete sentence or
    structural formula.
  - Math uses HTML `<sub>` / `<sup>` (e.g. `b<sub>0</sub>`, `R<sup>2</sup>`);
    no raw LaTeX `$$ … $$` or `\frac{…}{…}` leaks through.
  - At least one ASCII diagram per chapter where one is illustrative.

- AC-4: Compressed-notes layer (taxonomy)
  - Each chapter renders a `<section class="from-notes">` containing
    1+ `<section class="topic">` blocks, each with an `<h4>`,
    a `<p class="topic-note">` authored summary, and a
    `<dl class="excerpts">` description list of verbatim OCR pairs.
  - Every topic has a non-empty `note` field; rendered HTML contains
    the note text (escaped).
  - Every excerpt's `raw_text` byte-equals `rec_texts[rec_text_index]`
    in the matching OCR JSON (`_verify_excerpt_verbatim` enforces).
  - Worked-numeric pages collapse to a single `<p class="worked-note">`
    paragraph listing the page numbers (Critical Rule 1 compliant).

- AC-5: Critical Rule 1 — no worked numerical calculations
  - `_is_worked_numeric` rejects `= <decimal>.<decimal>`,
    `$<decimal>.<decimal>` (2+ decimal places to exclude `$12.5M`
    magnitude notation), `equals/results in <decimal>`,
    `given <var> = <num>`, `compute/calculate/find/determine the X`,
    `solve for X`, `consider a <N>-year ...`, `if this <N>-year, <N>%
    bond ...`, inline arithmetic chains `86.26 - 3.15`, and
    percentage chains `3% - 1% = 2%`.
  - Classifier is invoked as a build-time precondition guard on
    every bullet, ASCII diagram, topic `note`, and excerpt
    `raw_text`. Mismatch raises `BuildError`.
  - 19 positive fixtures + 14 negative fixtures pin the classifier.

- AC-6: Strict taxonomy schema validation
  - `_load_taxonomy` validates types (int / str / list / dict),
    list cardinality (1-10 topics per chapter; 1-4 excerpts per topic),
    page-range invariants (each `pdf_pp` and `anchor_pdf_pp` lies
    inside the chapter's range), `category` enum membership, and
    `intended_subcorpus` matches the canonical `01..17` enum.
  - Defense-in-depth: `_verify_excerpt_verbatim` re-reads each OCR
    JSON and rejects taxonomy drift before render.

- AC-7: Citation discipline
  - Each chapter ends with `**Source:** notes/CFA_note_2.ocr.pdf pp.<N-M>`.
  - The OCR-derivative PDF is `GOOD`-audited and quotable per
    `_corpus_planning/05_source_matrix.md`.

- AC-8: Zero JS / zero remote URLs
  - No `<script>`, no event-handler attributes, no `javascript:` URLs.
  - No `https?://` URLs in `href` / `src`, no `//cdn`, no `@import`,
    no `url("https://…")`.

- AC-9: Semantic DOM
  - Topics render as `<section class="topic"><h4>...</h4>...</section>`.
  - Excerpts render as `<dl class="excerpts"><dt class="excerpt-pp">...</dt>
    <dd class="excerpt excerpt-{formula|header|prose}">...</dd></dl>`.
  - The "From your notes" section has `aria-label`.

- AC-10: Print-friendly two-column layout
  - `@media print` rule present; sets `column-count: 2`.
  - Compact font sizing (`9.5px` body, `8px` ASCII, `7.5px` excerpts).
  - Per-topic `break-inside: avoid` (NOT whole-chapter, so long
    chapters can flow across columns / pages).
  - All content always visible (no JS-only show/hide).

- AC-11: Deterministic and stdlib-only
  - Two back-to-back builds produce byte-identical output.
  - No `pip install`, no remote network call at build time, no
    `markdown` / `pyyaml` / `pandoc` dependencies.

- AC-12: Existing gate stack unchanged
  - `python3 scripts/kb/lint_cards.py` (+ all flags),
    `check_source_matrix.py`, `build_manifest.py --retraction-check`,
    `check_volume_citations.py`, and `pytest scripts/kb/tests/ tools/tests/`
    all exit 0 after this work.
  - The build NEVER writes into `.claude/knowledge/`,
    `_corpus_planning/`, `volumes/`, or `.claude/dist/`.

## Conceptual Approach

```
.claude/knowledge/_cfa_note_2_chapter_ledger.md          ─┐
       │  (18 renderable rows: chapter, pdf_pp,           │
       │   subcorpus, basenames)                          │
       │                                                  │
.claude/knowledge/_cfa_note_2_topic_taxonomy.json        ─┤
       │  (~88 topics with authored notes,                │
       │   verbatim excerpts, worked-page lists)          ▼
       │                                  scripts/kb/build_html_summary.py
       │                                          │
       ▼                                          ├─ pre-pass: anchor validation
notes/CFA_note_2_ocr/CFA_note_2_<N>_res.json     │
       (verbatim verification of every            ├─ taxonomy schema
        excerpt's raw_text)                       │   validation (strict types,
                                                  │   list cardinality,
                                                  │   page-range invariants)
                                                  │
                                                  ├─ taxonomy ↔ ledger
                                                  │   cross-check (chapter_title,
                                                  │   pdf_pp, subcorpus)
                                                  │
                                                  ├─ _verify_excerpt_verbatim
                                                  │
                                                  └─ render → INDEX.html +
                                                       summary_manifest.json
       │
       ▼
.claude/dist_summary/
       ├─ INDEX.html             (zero-JS, print-friendly, semantic DOM)
       └─ summary_manifest.json  (per-chapter audit trail with topics + notes)
```

## Path Boundaries

### Upper Bound

The build script + taxonomy file are the deliverables. Tests pin the AC list.
Authoring of the `note` fields and the verbatim-excerpt selection happens
out-of-band (an Explore agent did the initial pass; subsequent edits go
directly to the taxonomy JSON).

### Lower Bound

Same as upper. The compressed-notes layer is the differentiating contract.

### Allowed Choices

- Python stdlib only.
- No JS, no remote URLs in output.
- No `pandoc` / `pyyaml` / `markdown` / `networkx`.

## Task Breakdown

| Task | Description | Target AC | Tag | Depends On |
|------|-------------|-----------|-----|------------|
| t1 | Author / curate the chapter ledger (18 rows). | AC-2 | docs | - |
| t2 | Deep-read OCR JSONs and build the topic taxonomy with authored notes. | AC-4, AC-6 | docs | t1 |
| t3 | Implement `_is_worked_numeric`, `_load_taxonomy`, `_verify_excerpt_verbatim`, `_verify_taxonomy_against_ledger`, `_render_topic_excerpts`, `_render_from_notes`, `_guard_output_dir`, `build`. | AC-1 – AC-11 | coding | t2 |
| t4 | Pytest suite — 45 tests covering pairing, citation, no-worked-numerics, ASCII pre blocks, math sub/sup, no JS / no remote, byte-identical `.claude/dist/` before vs after, deterministic rebuild, output-path guard, count-mismatch BuildError, ledger / pp / renderable / CHAPTERS unit tests, taxonomy schema validation (empty topics, empty excerpts, missing note, wrong type, out-of-range pp, chapter-title drift, worked-numeric note). | AC-1 – AC-9 | coding | t3 |
| t5 | Update plan + README. | AC-12 | docs | t4 |
| t6 | Run full gate stack. | AC-12 | analyze | t5 |

## Claude-Codex Deliberation

### Round 1 — verbatim-OCR cheatsheet

Codex flagged: first-N OCR line picker produced unreadable fragments, worked
numerics leaked, no semantic DOM. Verdict REVISE.

### Round 2 — curated-pedagogy-with-ASCII

Codex flagged: same-count reorder could silently mis-pair, `is/are` pattern
caught legitimate definitional values, missing FRA settlement formula,
nested `<sub>` markup awkward. Verdict REVISE.

### Round 3 — compressed-notes knowledge-map (current)

Codex flagged: auto-generated topic groupings were accidental
("Decision trees" included unit-root excerpts; "Private equity strategy
taxonomy" included "Population growth"), excerpts without authored notes
do not teach, worked-example stems leaked ("Consider a 2-year loan…"),
taxonomy/ledger alignment incomplete. Verdict REVISE.

### Resolution

- Topic taxonomy re-authored by Explore agent with stricter pedagogical
  discipline: every excerpt must be conceptually relevant to its topic
  label; every topic carries an authored 1-3 sentence `note` field.
- `_is_worked_numeric` extended with patterns for `calculate/find/
  determine`, `consider a N-year`, `if this N-year, N% bond`,
  `example: N`, percentage arithmetic chains.
- `_load_taxonomy` schema validation hardened (strict types, list
  cardinality, page-range invariants, category enum, worked-numeric
  guard on both `note` and `raw_text`).
- Taxonomy ↔ ledger cross-check now compares `chapter_title`,
  `pdf_pp`, AND `intended_subcorpus` (not just count + subcorpus).
- DOM made semantic (`<section class="topic">`, `<h4>`, `<dl>`).
- Print rule moved from whole-chapter `break-inside: avoid` to
  per-topic, so long chapters reflow across columns.

## Implementation Notes

### Code Style Requirements

- No `pip install`, no remote network call at build time.
- HTML-escape all dynamic content via `html.escape(..., quote=True)`,
  including integer fields cast to string.
- Trust the hand-authored curated bullet HTML (`<sub>`, `<sup>`,
  `<strong>`, `<em>`, `<code>`) but reject ledger-derived raw HTML
  via the escape pass.
- ASCII diagrams must use Unicode box-drawing characters.

### Style Guide Compliance

- Diagnostic codes (`EDGE-*`, `FM*`, `TRANS-*`) belong in lint code.
- Workflow markers (`AC-*`, `Milestone`, `Step`, `Phase`, `Track A/B`)
  belong in this plan document.
- The build script must NEVER write to `.claude/knowledge/`,
  `_corpus_planning/`, `volumes/`, or `.claude/dist/`.
