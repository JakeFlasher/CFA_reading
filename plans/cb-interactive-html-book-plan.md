# Convertible-Bond Interactive HTML Book With FRA-Pattern Vertical Closure

## Goal Description

Deliver an interactive zero-JavaScript HTML book covering all 24 distilled cards under `.claude/knowledge/08_convertible_bonds/`, bundled with the vertical-closure auxiliary that has been outstanding for subcorpus 08 since the FRA (03) v6 post-Option-D closure pattern landed.

The deliverable has three composable layers:

1. **Closure layer** — author `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` with a machine-readable EXPLICIT chapter→card mapping, add chapter-lead backing-card links to `volumes/cb-volume-draft.md`, and introduce a sibling `TRANS-002-EXPLICIT-MAP` diagnostic in `scripts/kb/lint_cards.py` that validates many-to-many overview files (a card may appear in multiple chapter sections) without disturbing the FRA-specific TRANS-001 code path.
2. **Builder layer** — implement `scripts/kb/build_html_volumes.py` (sibling to `build_html_cards.py` and `build_html_summary.py`) that reads the explicit map, parses the volume draft, resolves backing-card anchors, inlines card sections with builder-generated `<details>/<summary>` collapsibles, applies a tighter `_safe_href_volume()` than the per-card builder, and emits a single-page `cb-book.html` plus a deterministic `volume_manifest.json` sidecar under `.claude/dist_volumes/`.
3. **Gate layer** — preserve every existing deterministic gate, add new pytest fixtures for the diagnostic and the builder, and integrate the new build command into the documented gate stack.

The book must respect every CLAUDE.md Critical Rule: (1) no worked numerical examples, (2) PDF+page citations on every distilled fact, (3) ASCII-only diagrams, (4) only OK/GOOD-rated PDFs quotable + EPUB blacklist, (5) zero JavaScript / zero remote calls / zero CDN, (6) no invented proofs beyond source rigor, (7) `markdown` 3.10.2 + stdlib only.

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for deterministic verification.

- AC-1: `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` exists with a named HTML-comment block at file top carrying the explicit chapter→card mapping schema, and six `## Chapter N Overview` H2 sections in the body.
  - Positive Tests:
    - File exists at the canonical path; the HTML comment block contains a JSON payload matching `CHAPTER_OVERVIEW_MAP_V1` schema with required keys `schema_version`, `subcorpus`, `chapters[]`, `preface_cards`, `closing_cards`, `out_of_scope[]`, `allow_duplicate_card_coverage`.
    - Body contains exactly six H2 sections with anchor slugs `chapter-1-overview` through `chapter-6-overview`.
    - Filename is underscore-prefixed (`_chapter_overviews.md`) so `scripts/kb/build_manifest.py` skips it via the existing auxiliary-file filter.
  - Negative Tests:
    - A malformed JSON payload inside the named comment block causes the new diagnostic to fail with `MALFORMED_EXPLICIT_MAP`.
    - A missing H2 section (e.g., `chapter-3-overview` omitted) causes the diagnostic to fail with `MISSING_CHAPTER_SECTION`.
    - Embedding worked numerical examples in any paragraph fails `lint_cards.py` NUM-001/NUM-002.

- AC-2: Every card listed in `.claude/knowledge/08_convertible_bonds/_dependency_order.md` appears in at least one chapter section of `_chapter_overviews.md`; duplicate coverage across chapters is allowed because `allow_duplicate_card_coverage` is `true`; each per-card paragraph carries exactly one `**Source:**` marker resolving to a quotable PDF per `_corpus_planning/05_source_matrix.md`.
  - Positive Tests:
    - All 24 CB cards are reachable from the union of the six chapters' explicit-map `cards` arrays, the `preface_cards` array, and the `closing_cards` array.
    - Each per-card paragraph terminates with `**Source:** <quotable-PDF> pp.<N-M>` and the PDF is rated OK or GOOD in `_corpus_planning/05_source_matrix.md`.
    - Cards covered in multiple chapters (e.g., `cb-greeks-delta-gamma-vega` in chapters 3, 4, 5; `cb-bond-floor-investment-value` in chapters 2 and 3; `cb-bond-anatomy-and-cashflows` in preface and chapter 1 and closing) receive distinct paragraph entries in each section.
  - Negative Tests:
    - A card declared in `_dependency_order.md` but absent from the explicit map fails `TRANS-002-EXPLICIT-MAP` with `MISSING_CARD_COVERAGE`.
    - A card-paragraph citing an EPUB (Maitland 2022 EPUB or 攻守 EPUB) fails `lint_cards.py` EPUB-001..003.
    - A card-paragraph missing the `**Source:**` marker fails `DENS-001`.

- AC-3: `volumes/cb-volume-draft.md` chapter leads (one per Chapter 1 through Chapter 6) contain a single trailing `[Backing card](../.claude/knowledge/08_convertible_bonds/_chapter_overviews.md#chapter-N-overview)` link with the correct chapter number. The 38 existing per-section backing-card links are PRESERVED unchanged; the Preface and Closing Note paragraph structures are PRESERVED unchanged.
  - Positive Tests:
    - Six new backing-card links exist, one per chapter lead paragraph; each anchor matches the corresponding chapter section in `_chapter_overviews.md`.
    - `python3 scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md` passes (existing per-section evidence still resolves).
    - The diff against the prior version of `cb-volume-draft.md` shows only six chapter-lead-line insertions (plus optional whitespace) with no other edits.
  - Negative Tests:
    - A chapter-lead link whose anchor does not exist in `_chapter_overviews.md` fails `lint_cards.py --check-document` with `MISSING_TARGET_ANCHOR`.
    - A chapter-lead link in chapter N referencing `#chapter-M-overview` (M != N) fails with `CHAPTER_LINK_MISMATCH`.

- AC-4: A new diagnostic `TRANS-002-EXPLICIT-MAP` lives in `scripts/kb/lint_cards.py` as a SIBLING to `TRANS-001`, with its own positive and negative pytest fixtures. The original `TRANS-001` and its FRA fixtures remain unchanged.
  - Positive Tests:
    - Running `python3 scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md --strict` exits 0 with no errors.
    - Running the same command against the unmodified FRA volume draft (`volumes/fra-volume-draft.md`) exits 0 (FRA TRANS-001 path unchanged).
    - The pytest fixtures for `TRANS-002-EXPLICIT-MAP` execute and pass.
  - Negative Tests:
    - A modified CB explicit map that omits a `cb-*` card causes diagnostic failure with `MISSING_CARD_COVERAGE`.
    - A modified `_chapter_overviews.md` body whose chapter section has fewer paragraphs than the explicit map declares for that chapter causes `PARAGRAPH_COUNT_MISMATCH`.
    - An out-of-scope section listed in `out_of_scope` but missing the `<aside class="out-of-scope">` marker in the volume draft causes `OUT_OF_SCOPE_MARKER_MISSING` (warning, not error, in v1).
    - The original `TRANS-001` fixtures (FRA) continue to pass.

- AC-5: `scripts/kb/build_html_volumes.py` exists with an `argparse`-driven CLI accepting `--volume <path>` (required), `--subcorpus <NN>_<topic>` (required, full canonical form like `08_convertible_bonds`; rejects bare `08` or unknown forms), `--out-dir <path>` (default `.claude/dist_volumes/`), `--strict` (treat warnings as errors), `--no-cross-subcorpus` (suppress 06/07/09 link generation), and `--multi-page` (DEFERRED — flag accepted but emits warning and runs single-page only in v1).
  - Positive Tests:
    - Running `python3 scripts/kb/build_html_volumes.py --volume volumes/cb-volume-draft.md --subcorpus 08_convertible_bonds --strict` exits 0 and writes `.claude/dist_volumes/cb-book.html` and `.claude/dist_volumes/volume_manifest.json`.
    - The `--help` output documents each flag.
  - Negative Tests:
    - Invocation with `--subcorpus 08` (bare numeric) fails closed with non-zero exit and a clear error message.
    - Invocation with missing `--volume` flag fails closed.
    - Invocation against a volume draft whose chapter leads do not cite `_chapter_overviews.md` fails closed in `--strict` mode.

- AC-6: A new module `scripts/kb/_volume_resolver.py` (or extension of `check_volume_citations.py`) exposes `resolve_card_section(card_path, anchor) -> CardSection` returning a structured dataclass with fields `body_md`, `source_marker_line`, `card_basename`, `anchor_slug`, and `error` (None on success). Loud structured errors include `volume_path:line_number -> card_path:anchor`.
  - Positive Tests:
    - Resolving an existing card section returns a `CardSection` with non-empty `body_md` and a populated `source_marker_line`.
    - A pytest fixture validates the structured shape (dataclass with the declared fields).
  - Negative Tests:
    - Resolving a non-existent card path returns a `CardSection` with `error="CARD_FILE_NOT_FOUND"`.
    - Resolving an existing card with a non-existent anchor returns `CardSection(error="ANCHOR_NOT_FOUND")` with the anchor name in the message.
    - Resolving an anchor whose section body lacks a `**Source:**` marker returns `CardSection(error="SECTION_MISSING_SOURCE_MARKER")`.

- AC-7: The emitted HTML and CSS contain zero JavaScript and zero remote references. A NEW `_safe_href_volume()` function in the builder is TIGHTER than `_safe_href()` from `scripts/kb/build_html_cards.py:262-290`: allows only in-page fragments (`#...`), relative `.html` paths under the same dist subtree, and explicit `../dist/cards/<basename>.html` relative paths for cross-subcorpus targets; disallows `http`, `https`, `mailto`, `javascript:`, `data:`, and protocol-relative URLs. The build includes a post-render invariant scanner that greps the emitted HTML for forbidden patterns and fails the build on any hit.
  - Positive Tests:
    - The emitted `cb-book.html` parses with `html.parser.HTMLParser` and contains zero `<script>` tags, zero `on*=` attribute occurrences, zero `javascript:` or `data:` URIs, zero protocol-relative URLs (regex `^//`), zero remote `src`/`href` values, zero CDN domain references, zero `<svg>`, `<canvas>`, `<iframe>`, `<object>`, `<embed>`, or `<form>` tags.
    - All in-page `href` values either start with `#` or resolve relatively under `.claude/dist_volumes/` / `../dist/cards/`.
  - Negative Tests:
    - A card body that contains a raw `<script>foo</script>` injection is stripped by the existing `_HtmlSanitizer` (card-body path) before composition; the final composite still scans clean.
    - An invocation that synthesizes an HTML page containing an `onclick=` attribute (via a fixture) is rejected by the post-render scanner with `INVALID_OUTPUT_ATTR`.
    - A cross-subcorpus link with an absolute URL (`https://example.com/x`) is rejected by `_safe_href_volume()`.

- AC-8: ASCII diagrams from `.claude/knowledge/08_convertible_bonds/_diagram_primitives.md` (and per-card instantiated primitives) render inside `<pre>` blocks with monospace font. The `_mathify_code_blocks()` math post-processor SKIPS content inside `<pre>` (existing behavior in `scripts/kb/build_html_cards.py:477-546`). `lint_cards.py --check-primitives` remains clean.
  - Positive Tests:
    - A rendered card section containing a primitive (e.g., `call-payoff`) appears in the output as a `<pre>` block with the ASCII art intact (verbatim byte-for-byte modulo `<pre>` element wrapping).
    - The output's `<pre>` blocks do not contain `<sub>` or `<sup>` math substitutions (post-processor confirmed inactive inside `<pre>`).
    - All six primitives in `_diagram_primitives.md` (call-payoff, put-payoff, parity-and-floor, conversion-decision, cb-cashflow-ladder, cb-t-account) are referenced by at least one inlined card section in the rendered book.
  - Negative Tests:
    - A primitive whose ASCII width exceeds 80 columns triggers `PRIM-003` and the build fails.

- AC-9: Math fidelity for v1 is: inline math via `<sub>/<sup>` from the existing `_mathify_code_blocks()` post-processor (operates on `<code>`, NOT `<pre>`); display equations rendered as ASCII inside `<pre>` blocks. No MathML, no `latex2mathml`, no client-side math library, no remote font/icon assets.
  - Positive Tests:
    - A card body containing `` `σ²` `` renders as `<code>σ<sup>2</sup></code>` (existing post-processor behavior preserved).
    - A display equation written as ASCII in a fenced `<pre>` block (e.g., a PDE statement for `cb-pde-and-free-boundary`) renders intact without math substitution.
  - Negative Tests:
    - An attempt to import `latex2mathml` in `build_html_volumes.py` is caught by the dependency-policy check (the dependency must NOT appear in script imports).
    - An emitted HTML containing `<math>` or `<mrow>` (MathML elements) is rejected by the post-render scanner.

- AC-10: Builder-generated `<details>/<summary>` collapsibles (chapter / section / derivation drawer levels) appear DIRECTLY in the final composite HTML — they do NOT pass through the card-body `_HtmlSanitizer` allow-list (which omits both tags). Per-card body content DOES pass through `_HtmlSanitizer` before composition. The post-composition step does NOT re-sanitize the final composite.
  - Positive Tests:
    - The emitted `cb-book.html` contains `<details>` and `<summary>` tags for chapter, section, and derivation-drawer structures.
    - A card body containing a raw `<details>` is stripped by `_HtmlSanitizer` during the per-card sanitization step (existing behavior verified).
    - The `build_html_volumes.py` docstring states the sanitizer separation contract explicitly.
  - Negative Tests:
    - A unit-test fixture in which the composite is re-sanitized causes `<details>` and `<summary>` to be stripped — confirming the contract that re-sanitization MUST NOT be applied to the final composite.

- AC-11: The single-page canonical output `.claude/dist_volumes/cb-book.html` is the v1 default. Section element `id` attributes are prefixed with the card-basename slug to avoid anchor collision across inlined cards (e.g., `id="cb-parity-and-conversion-value--definition"` instead of `id="definition"`). The `--multi-page` flag is accepted but emits a deferral warning and runs single-page in v1.
  - Positive Tests:
    - Every `id` attribute in the emitted HTML is unique (validated by counting `id="..."` occurrences and comparing to the unique-set size).
    - No two inlined card sections share an `id` even if their source anchors are identical (e.g., both have `#definition`).
    - Anchor links within the book (e.g., back-references) resolve to existing prefixed `id`s.
  - Negative Tests:
    - A duplicate `id` in the output causes the build to fail in `--strict` mode with `DUPLICATE_ID`.
    - Running with `--multi-page` emits the deferral warning and STILL produces only the single-page output in v1.

- AC-12: Repeated card references handled by FIRST-occurrence inlining. Traversal order: Preface → Chapter 1 (H3 numeric order 1.1, 1.2, ..., 1.7) → Chapter 2 (2.1..2.5) → Chapter 3 (3.1..3.4) → Chapter 4 (4.1..4.3) → Chapter 5 (5.1..5.4) → Chapter 6 (6.1..6.3; 6.4 rendered as `<aside class="out-of-scope">` and treated as non-inlining) → Closing Note. The first occurrence of a card-anchor pair gets fully inlined; subsequent occurrences render as `<a class="back-reference" href="#<first-anchor-id>">→ §<first-section-number>: <title-snippet></a>`.
  - Positive Tests:
    - `cb-bond-anatomy-and-cashflows` is fully inlined in the Preface and rendered as a back-reference in Chapter 1.1 and Closing Note.
    - `cb-greeks-delta-gamma-vega` is fully inlined on its first appearance (Chapter 3 per traversal) and back-referenced in Chapter 4 and Chapter 5.
    - The back-reference link's `href` matches the actual prefixed `id` of the first-occurrence section.
  - Negative Tests:
    - A back-reference whose `href` does not match any `id` in the document fails the post-render link-integrity scanner.
    - Inlining the same card section twice causes a build warning `DUPLICATE_INLINE` in `--strict` mode.

- AC-13: Cross-subcorpus references from CB cards into 06/07/09 (e.g., `cb-greeks-delta-gamma-vega` references six `deriv-*` cards in `07_derivatives_and_volatility`) render as relative `../dist/cards/<basename>.html` links from the perspective of `.claude/dist_volumes/cb-book.html`. When the target card exists in `.claude/kb_manifest.sqlite` but `.claude/dist/cards/<basename>.html` has not yet been built, the link is still emitted but a build-time INFO log warns about the broken target. The `--no-cross-subcorpus` flag suppresses these links to a `[external: <basename>]` text marker. A "Cross-Subcorpus References" appendix lists every external link sorted by `(chapter_n, section_id, target_basename)` for deterministic diffs.
  - Positive Tests:
    - Cross-subcorpus links resolve to `../dist/cards/<basename>.html` when the manifest contains the target.
    - The appendix section appears at the end of `cb-book.html` (before the closing `</body>`) with one entry per cross-reference, sorted lexicographically.
    - With `--no-cross-subcorpus`, the appendix is suppressed and inline links are replaced by `[external: <basename>]` markers.
  - Negative Tests:
    - A cross-subcorpus reference to a card NOT in the manifest causes a build-time WARNING (or ERROR in `--strict`).
    - An attempt to emit an absolute http URL for a cross-subcorpus link is rejected by `_safe_href_volume()`.

- AC-14: The Preface (`<article class="preface">`) renders the existing prose plus the first inlining of `cb-bond-anatomy-and-cashflows#intuition` (per the explicit-map `preface_cards` array). The Closing Note (`<article class="closing">`) renders the existing prose plus a back-reference to the Preface anatomy section. Chapter 6.4 (out-of-scope) renders as `<aside class="out-of-scope">` with a `<p class="oos-note">` containing the draft's existing rationale text; no card content is inlined under 6.4 because the explicit-map `out_of_scope` array declares 6.4 has no in-scope backing card.
  - Positive Tests:
    - The emitted HTML contains exactly one `<article class="preface">`, one `<article class="closing">`, and one `<aside class="out-of-scope">` (for 6.4).
    - The preface's anatomy inlining is the first occurrence of `cb-bond-anatomy-and-cashflows` in the traversal.
    - The 6.4 aside contains the draft's existing prose verbatim modulo whitespace.
  - Negative Tests:
    - A volume draft with the 6.4 rationale removed but still listed in `out_of_scope` causes an `OUT_OF_SCOPE_PROSE_MISSING` build warning.
    - The aside element is NOT styled like a normal section; CSS class `out-of-scope` is applied.

- AC-15: `.gitignore` at the repository root is updated to include `.claude/dist_volumes/` (sibling to existing `.claude/dist/` and `.claude/dist_summary/` entries at `.gitignore:9-13`).
  - Positive Tests:
    - `grep -F '.claude/dist_volumes/' .gitignore` returns one line.
    - `git status` after a clean build shows zero untracked files under `.claude/dist_volumes/`.
  - Negative Tests:
    - Removing the new gitignore line and rebuilding causes `git status` to list `.claude/dist_volumes/cb-book.html` and `volume_manifest.json` as untracked.

- AC-16: The sidecar `.claude/dist_volumes/volume_manifest.json` payload uses `json.dumps(sort_keys=True, indent=2)` and deterministic list ordering. Schema: `{"schema_version": 1, "subcorpus": "08_convertible_bonds", "source_draft": {"path": ..., "sha256": ...}, "chapter_overviews": {"path": ..., "sha256": ...}, "chapters": [{"n": 1, "h3_count": 7, "cards_resolved": [...]}, ...], "cross_references": [{"from": "...", "to": "...", "target_path": "..."}], "sanitization_checksum": "..."}`. NO timestamps, NO author info, NO host info.
  - Positive Tests:
    - `python3 -c "import json; json.load(open('.claude/dist_volumes/volume_manifest.json'))"` succeeds.
    - The payload validates against the documented schema; SHA256 fields are present.
    - All list contents are sorted lexicographically (chapters by `n` ascending; cross_references by `(from, to)`).
  - Negative Tests:
    - The payload contains no key matching `^(timestamp|author|host|build_time|build_machine)$`.
    - A test fixture asserting `json.dumps(payload, sort_keys=False)` fails the byte-equality test.

- AC-17: Two consecutive invocations of `build_html_volumes.py` from unchanged source inputs produce byte-identical `cb-book.html` and `volume_manifest.json` outputs.
  - Positive Tests:
    - `sha256sum .claude/dist_volumes/cb-book.html` is identical across two consecutive builds when no source files have changed.
    - `sha256sum .claude/dist_volumes/volume_manifest.json` is identical across two consecutive builds.
  - Negative Tests:
    - Modifying a single card body (e.g., adding a space) causes both checksums to change.
    - A future code change that introduces non-determinism (e.g., dict iteration ordering, current-time stamp) would fail this regression test.

- AC-18: The complete gate stack passes deterministically. Exact commands (each MUST exit 0):
  - `python3 scripts/kb/lint_cards.py`
  - `python3 scripts/kb/lint_cards.py --check-deps`
  - `python3 scripts/kb/lint_cards.py --check-skills`
  - `python3 scripts/kb/lint_cards.py --check-style-guide`
  - `python3 scripts/kb/lint_cards.py --check-primitives`
  - `python3 scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md --strict`
  - `python3 scripts/kb/check_source_matrix.py`
  - `python3 scripts/kb/build_manifest.py --retraction-check`
  - `python3 scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md`
  - `pytest scripts/kb/tests/ tools/tests/`
  - `python3 scripts/kb/build_html_cards.py` (existing per-card render still passes)
  - `python3 scripts/kb/build_html_volumes.py --volume volumes/cb-volume-draft.md --subcorpus 08_convertible_bonds --strict` (NEW)
  - Positive Tests: All 12 commands exit 0 on a clean repo checkout.
  - Negative Tests: Removing the new `_chapter_overviews.md` after AC-1 lands causes the `--check-document --strict` and the new `build_html_volumes.py --strict` commands to fail.

- AC-19: A new pytest test module under `scripts/kb/tests/test_trans_002_explicit_map.py` and `scripts/kb/tests/test_build_html_volumes.py` covers positive and negative fixtures.
  - AC-19.1: `test_trans_002_explicit_map.py` includes fixtures for: malformed JSON in named comment block, missing card from explicit-map (card declared in `_dependency_order.md` but absent from any chapter's `cards` array), unknown card in explicit-map (card listed in `cards` array but absent from `_dependency_order.md`), stale chapter anchor in volume draft, out-of-scope section listed but missing `<aside class="out-of-scope">` marker, and duplicate card entry WITHIN a single chapter's array (rejected even though `allow_duplicate_card_coverage=true` — that flag permits cross-chapter reuse, NOT within-chapter duplicates).
    - Positive: All fixtures fail with the documented error code; the clean CB explicit map passes.
    - Negative: A fixture that should fail but does NOT fail indicates a regression in the diagnostic.
  - AC-19.2: `test_build_html_volumes.py` includes fixtures for: anchor resolution (success + each failure mode), sanitizer-bypass attempt (raw `<script>` injection in a card body fixture), broken cross-subcorpus link (target card not in manifest), post-render invariant scanner (synthesized HTML containing `onclick=`), deterministic output (two builds → byte-identical), namespacing collision check.
    - Positive: All listed scenarios produce the documented outcome.
    - Negative: Failure to enforce zero-JS / zero-remote / deterministic-output invariants is caught by the test suite, not by user discovery.

- AC-20: A "Cross-Subcorpus References" appendix in `cb-book.html` lists every external link sorted by `(chapter_n, section_id, target_basename)` ascending for deterministic diffs.
  - Positive Tests:
    - The appendix exists as a final `<section id="cross-subcorpus-references">` before the closing `</body>` tag.
    - Each list item shows the source chapter/section and the target basename with a relative link to `../dist/cards/<basename>.html`.
    - Sort order is lexicographic; a fixture inserting an out-of-order entry changes the byte hash.
  - Negative Tests:
    - With `--no-cross-subcorpus`, the appendix is suppressed and the section is absent.
    - An empty cross-reference set produces an appendix with a single "None" placeholder, not a missing section.

## Path Boundaries

Path boundaries define the acceptable range of implementation quality and choices.

### Upper Bound (Maximum Acceptable Scope)

All 20 acceptance criteria delivered: closure layer (AC-1..AC-4), builder layer (AC-5..AC-17), gate layer (AC-18..AC-20). The CB vertical reaches FRA-parity closure with the new TRANS-002-EXPLICIT-MAP diagnostic; the interactive `cb-book.html` is buildable, deterministic, and passes the full 12-command gate stack; the new pytest fixtures cover both diagnostic and builder regression cases; `STATUS.md` records the closure event and the `.claude/dist_volumes/` deliverable; the `README.md` "HTML deliverables" section gains a third bullet for the new output directory.

### Lower Bound (Minimum Acceptable Scope)

The closure layer alone (AC-1, AC-2, AC-3, AC-4) lands. CB reaches FRA-parity closure (TRANS-002-EXPLICIT-MAP passes; CB volume draft cites the new auxiliary file; explicit-map JSON schema is documented and tested). The builder layer (AC-5..AC-17), gate-integration commands (the new entry in AC-18), and builder pytest fixtures (AC-19.2 + AC-20) defer to a follow-on plan. AC-15 (`.gitignore`) defers with the builder. In this minimum scope, the interactive HTML book is NOT produced; the closure debt is paid. This lower bound is a coherent shippable unit on its own.

### Allowed Choices

- Can use:
  - `markdown` 3.10.2 (already in repo); Python stdlib modules `sqlite3`, `html`, `html.parser`, `re`, `urllib.parse`, `json`, `pathlib`, `argparse`, `hashlib`, `dataclasses`, `typing`.
  - Builder-generated `<details>/<summary>` collapsibles (exempt from card-body sanitizer).
  - CSS Grid, `position: sticky`, `:target` pseudo-class, `:hover`, `prefers-color-scheme`, `@media print`, embedded inline `<style>` (zero remote URLs).
  - Relative anchor URLs (`#...`), relative `.html` paths, explicit `../dist/cards/<basename>.html` cross-subcorpus links.
  - SHA256 via `hashlib` for deterministic manifest checksums.
  - Reuse of existing helpers from `scripts/kb/build_html_cards.py` (`_HtmlSanitizer`, `_mathify_code_blocks()`, adapted `_rewrite_md_links_to_html()`), `scripts/kb/check_volume_citations.py` (anchor-resolver primitives), `scripts/kb/lint_cards.py` (frontmatter/markdown parsing helpers).
- Cannot use:
  - `pandoc`, `PyYAML`, `networkx`, `graphviz`, `pydot`, `latex2mathml`, MathML elements (`<math>`, `<mrow>`, ...), any JavaScript framework or runtime, any client-side math library, any SVG/canvas generator, any remote URL (`http://`, `https://`, `//`, `mailto:`), any CDN-loaded asset, any `<script>`/`<iframe>`/`<object>`/`<embed>`/`<form>`/`<input>`/`<button>` tag in the emitted book.
  - EPUB citations (Maitland 2022 EPUB, 攻守 EPUB) — DEC-2 enforced by linter.
  - Worked numerical examples in any card or in the new `_chapter_overviews.md` — NUM-001/NUM-002 enforced.
  - Modification of the FRA `TRANS-001` code path or `FRA_CARD_TOPIC_ALIASES` registry (the new diagnostic is a sibling, not a replacement).
  - Re-sanitization of the final composite HTML through the card-body `_HtmlSanitizer` (that would strip the builder-generated `<details>/<summary>`).

> **Note on Deterministic Designs**: The draft and convergence-round outcomes commit to specific choices: single-page canonical output; sibling `TRANS-002-EXPLICIT-MAP` diagnostic; `.claude/dist_volumes/` sibling output directory; ASCII-only math display equations in `<pre>` blocks; no MathML; no `latex2mathml`; explicit-map JSON in named HTML comment block. These are fixed per the convergence; the path boundaries above reflect the narrow design space the user requested.

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

1. Author `_chapter_overviews.md` by walking the existing `volumes/cfa-quick-read-cb-volume-outline.md` chapter→card declarations and the explicit chapter→card mapping derived from `volumes/cb-volume-draft.md` (which cites all 24 cards across topical chapters, with `cb-bond-anatomy-and-cashflows`, `cb-bond-floor-investment-value`, `cb-greeks-delta-gamma-vega`, and `cb-credit-vs-equity-decomposition` appearing in multiple chapters).
2. The explicit-map JSON schema lives in a named HTML comment at the top of `_chapter_overviews.md`. The linter extracts the JSON between `<!-- CHAPTER_OVERVIEW_MAP_V1` and `-->`, validates it against the dataclass shape, then walks the body H2 sections counting paragraphs and source markers against the JSON-declared `cards[]` array per chapter.
3. Add 6 chapter-lead lines to `volumes/cb-volume-draft.md` — append a sentence ending with the new `[Backing card]` link to each `## Chapter N <Title>` paragraph; do not touch the existing 38 per-section backing-card links.
4. The new `TRANS-002-EXPLICIT-MAP` diagnostic in `scripts/kb/lint_cards.py` is a function `_check_explicit_map_overview_coverage(...)` registered alongside `_check_chapter_overview_coverage()` (FRA path); the linter dispatcher chooses the path based on the presence of the `<!-- CHAPTER_OVERVIEW_MAP_V1` block. FRA's `_chapter_overviews.md` does not contain that comment, so its TRANS-001 path is untouched.
5. `scripts/kb/build_html_volumes.py` follows a four-section pipeline:
   - **Load**: read explicit-map JSON, parse volume draft into chapter/section/paragraph AST, build a traversal order list (Preface → Ch1..Ch6 → Closing).
   - **Resolve**: for each backing-card link, call `resolve_card_section(card_path, anchor)` and build a `(section_id, CardSection)` table; track first-occurrence positions for back-reference resolution.
   - **Render**: walk the traversal order; for each section emit a `<details>` block with `<summary>` title; inline the card body markdown (rendered via `markdown` 3.10.2 + per-card `_HtmlSanitizer`) on first occurrence, or a `<a class="back-reference">` link on subsequent occurrences; namespace `id` attributes with the card-basename prefix.
   - **Emit**: assemble the final composite HTML page (header, embedded CSS, body with chapters, appendix, footer); apply the post-render invariant scanner (greps for forbidden patterns); compute SHA256; write `cb-book.html` and `volume_manifest.json` atomically.

### Relevant References

- `scripts/kb/build_html_cards.py` — `_HtmlSanitizer` (allow-list HTMLParser; lines 234-385), `_safe_href()` (lines 262-290; new builder writes a TIGHTER `_safe_href_volume()`), `_mathify_code_blocks()` (lines 477-546; protects `<pre>` blocks), `_rewrite_md_links_to_html()` (lines 503-527; adapt for namespaced single-page anchors), embedded CSS (lines 47-195).
- `scripts/kb/build_html_summary.py` — sibling builder precedent (`@media print`, CSS Grid, design tokens, `prefers-color-scheme` candidate slots in its 817-line CSS).
- `scripts/kb/check_volume_citations.py` — `_collect_card_headings()` (lines 31-90), `_collect_sourced_sections()` (lines 93-125), `_has_resolvable_anchored_link()` (lines 136-149; new code extends to return structured sections); thresholds at lines 209-210 (volume size 200 KB, 12 chapters, 80% warn).
- `scripts/kb/lint_cards.py` — `_check_chapter_overview_coverage()` (lines 2447-2606; FRA TRANS-001), `_card_topic_aliases()` (lines 2410-2422; FRA-specific), `_parse_dependency_cards()` (lines 2356-2381), `_slice_dependency_cards_by_chapter()` (lines 2384-2407); new `_check_explicit_map_overview_coverage()` lives alongside but does not modify these.
- `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` — exemplar (235 lines, 6 chapter H2s, 24 cards 1:1 with FRA dependency-order batches); the explicit-map version for CB differs by including the named HTML comment and accepting many-to-many card coverage.
- `.claude/knowledge/08_convertible_bonds/_dependency_order.md` — 24 cards across 4 batches (lines 16-96); source of truth for "every card must appear somewhere".
- `.claude/knowledge/08_convertible_bonds/_diagram_primitives.md` — 6 ASCII primitives (call-payoff, put-payoff, parity-and-floor, conversion-decision, cb-cashflow-ladder, cb-t-account); each ≤80 columns.
- `volumes/cb-volume-draft.md` — 568 lines, 27 H3 sections across 6 chapters (counts 7/5/4/3/4/4 including out-of-scope 6.4); 38 existing per-section backing-card links to all 24 unique cards.
- `volumes/cfa-quick-read-cb-volume-outline.md` — declarative chapter→card outline that informs the explicit map.
- `.gitignore` lines 9-13 — existing dist-directory ignore entries (`.claude/dist/`, `.claude/dist_summary/`); add `.claude/dist_volumes/` here.
- `STATUS.md` — vertical-closure event log; document the 08 v6-style closure here when it lands.
- `README.md` "HTML deliverables" section — currently lists `.claude/dist/` and `.claude/dist_summary/`; add `.claude/dist_volumes/` as a third bullet.
- `_corpus_planning/05_source_matrix.md` — quotable-source registry; new `_chapter_overviews.md` paragraphs cite only OK/GOOD-rated PDFs from this matrix.
- `CLAUDE.md` Critical Rules 1-7 — non-negotiables enforced by the linter.

## Dependencies and Sequence

### Milestones

1. **Closure Milestone**: lift CB to FRA-parity closure with the new auxiliary file and sibling diagnostic.
   - Phase A: Design the explicit-map JSON schema and author `_chapter_overviews.md` (depends on outline + dep-order + volume-draft H3 mapping).
   - Phase B: Implement `TRANS-002-EXPLICIT-MAP` diagnostic in `scripts/kb/lint_cards.py` (depends on Phase A schema).
   - Phase C: Add chapter-lead backing-card links to `volumes/cb-volume-draft.md` (depends on Phase A chapter anchors).
   - Phase D: Pytest fixtures for `TRANS-002-EXPLICIT-MAP` positive + negative cases (depends on Phase B).
   - Phase E: Run `lint_cards.py --check-document volumes/cb-volume-draft.md --strict` clean; record closure in `STATUS.md`.

2. **Builder Milestone**: implement `build_html_volumes.py` and emit `cb-book.html`.
   - Step 1: Implement `_volume_resolver.py` (or extend `check_volume_citations.py`) with structured `CardSection` return type (depends on Closure Phase A so the explicit map is the chapter source).
   - Step 2: Implement the four-section pipeline (load, resolve, render, emit) in `build_html_volumes.py` (depends on Step 1 resolver).
   - Step 3: Implement `_safe_href_volume()` and the post-render invariant scanner (depends on Step 2 emit section).
   - Step 4: Implement section-id namespacing and back-reference rendering for repeated cards (depends on Step 2 traversal).
   - Step 5: Implement cross-subcorpus link handling (`../dist/cards/<basename>.html` relative paths) and the cross-reference appendix (depends on Step 2 resolver + manifest queries).
   - Step 6: Implement deterministic `volume_manifest.json` sidecar (sorted keys, no timestamps) (depends on Steps 2 and 5).
   - Step 7: Pytest fixtures for builder positive + negative cases (depends on Steps 2-6).
   - Step 8: Add `.claude/dist_volumes/` to `.gitignore`.

3. **Gate Integration Milestone**: integrate the new build command into the documented gate stack and project documentation.
   - Step 1: Add the new `build_html_volumes.py` command to the `README.md` HTML deliverables section and to `STATUS.md`.
   - Step 2: Update `CLAUDE.md` (if needed) to reference the new output directory.
   - Step 3: Run the complete 12-command gate stack; verify all exit 0.
   - Step 4: Verify two consecutive builds produce byte-identical output.

The Closure Milestone is independent of the Builder Milestone and can ship as the lower bound. The Builder Milestone depends on Closure Phase A (the explicit-map JSON schema is the source of truth for chapter→card mapping). The Gate Integration Milestone depends on both prior milestones.

## Task Breakdown

Each task includes exactly one routing tag:
- `coding`: implemented by Claude
- `analyze`: executed via Codex (`/humanize:ask-codex`)

| Task ID | Description | Target AC | Tag (`coding`/`analyze`) | Depends On |
|---------|-------------|-----------|---------------------------|------------|
| task1 | Design the `CHAPTER_OVERVIEW_MAP_V1` JSON schema; identify the chapter→card mapping for CB by cross-checking `volumes/cfa-quick-read-cb-volume-outline.md`, `volumes/cb-volume-draft.md` per-section backing-card links, and `.claude/knowledge/08_convertible_bonds/_dependency_order.md`. Produce a written schema specification. | AC-1, AC-2 | analyze | — |
| task2 | Author `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` with the named HTML comment block carrying the explicit-map JSON, six `## Chapter N Overview` H2 sections, per-card paragraphs (one per card per chapter where the card is declared in the explicit map's `cards` array), and one `**Source:**` marker per paragraph citing a quotable PDF from `_corpus_planning/05_source_matrix.md`. | AC-1, AC-2 | coding | task1 |
| task3 | Add 6 chapter-lead backing-card links to `volumes/cb-volume-draft.md` (one per `## Chapter N` paragraph). Preserve all 38 existing per-section backing-card links unchanged. Preserve Preface and Closing Note prose unchanged. | AC-3 | coding | task2 |
| task4 | Implement `TRANS-002-EXPLICIT-MAP` diagnostic as `_check_explicit_map_overview_coverage()` in `scripts/kb/lint_cards.py`, registered alongside the FRA `_check_chapter_overview_coverage()`. Linter dispatcher routes by the presence of the `<!-- CHAPTER_OVERVIEW_MAP_V1` comment block. FRA TRANS-001 code path remains unchanged. | AC-4 | coding | task1 |
| task5 | Author pytest fixtures for `TRANS-002-EXPLICIT-MAP` in `scripts/kb/tests/test_trans_002_explicit_map.py`. Cover: malformed JSON, missing card from explicit-map, unknown card in explicit-map, stale chapter anchor, out-of-scope marker mismatch, and within-chapter duplicate card entries (rejected even when `allow_duplicate_card_coverage=true` permits cross-chapter reuse). Verify FRA fixtures remain green. | AC-4, AC-19.1 | coding | task4 |
| task6 | Run `python3 scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md --strict` clean. Document the closure event in `STATUS.md` (continue the v6/v7 closure progression). | AC-4, AC-18 | coding | task2, task3, task4, task5 |
| task7 | Implement `scripts/kb/_volume_resolver.py` (or extension of `scripts/kb/check_volume_citations.py`) exposing `resolve_card_section(card_path, anchor) -> CardSection` dataclass with `body_md`, `source_marker_line`, `card_basename`, `anchor_slug`, `error` fields. Reuse `_collect_card_headings()` and `_collect_sourced_sections()` from `check_volume_citations.py`. | AC-6 | coding | task2 |
| task8 | Implement `scripts/kb/build_html_volumes.py` core pipeline: argparse CLI (`--volume`, `--subcorpus`, `--out-dir`, `--strict`, `--no-cross-subcorpus`, `--multi-page`-as-warning), explicit-map JSON loader, volume-draft AST parser, four-section load/resolve/render/emit pipeline, traversal-order computation. | AC-5, AC-11 | coding | task7 |
| task9 | Implement `_safe_href_volume()` (tighter than `_safe_href()`), `_namespace_section_id()` (prefix with card-basename slug), `_render_backreference()` (compact back-reference link for repeated card occurrences). | AC-7, AC-11, AC-12 | coding | task8 |
| task10 | Implement builder-generated `<details>/<summary>` chapter/section/derivation collapsibles, CSS Grid sticky-TOC, embedded CSS with `prefers-color-scheme`, ASCII-in-`<pre>` math handling, inline `<sub>/<sup>` for code-blocks-only math. Confirm card-body content passes through `_HtmlSanitizer`; the final composite is NOT re-sanitized. | AC-8, AC-9, AC-10 | coding | task8 |
| task11 | Implement cross-subcorpus link resolution to `../dist/cards/<basename>.html` relative paths; `--no-cross-subcorpus` fallback to `[external: <basename>]` markers; cross-reference appendix sorted by `(chapter_n, section_id, target_basename)`. Query `.claude/kb_manifest.sqlite` for target existence; INFO log on broken targets. | AC-13, AC-20 | coding | task8, task9 |
| task12 | Implement Preface, Closing Note, and out-of-scope 6.4 special rendering per the explicit-map `preface_cards`, `closing_cards`, and `out_of_scope` declarations. Verify the existing draft prose for these sections renders verbatim modulo whitespace. | AC-14 | coding | task8, task10 |
| task13 | Implement deterministic `volume_manifest.json` sidecar (sorted keys, deterministic list ordering, no timestamps/author/host); implement post-render invariant scanner that greps for `<script>`, `on*=`, `javascript:`, `data:`, `^//`, CDN domains, `<svg>`, `<canvas>`, `<iframe>`, `<form>`, `<input>`, `<button>`, `<math>`. Compute SHA256 checksum of emitted HTML and embed in manifest. | AC-7, AC-16 | coding | task10, task11, task12 |
| task14 | Add `.claude/dist_volumes/` to `.gitignore` (single new line, alongside existing `.claude/dist/` and `.claude/dist_summary/`). | AC-15 | coding | task8 |
| task15 | Author pytest fixtures for `scripts/kb/tests/test_build_html_volumes.py`. Cover: anchor resolution (success + each failure mode), sanitizer-bypass attempt (raw `<script>` injection stripped during card-body sanitization), broken cross-subcorpus link (target not in manifest), post-render invariant scanner (synthesized `onclick=` rejected), deterministic output (two builds → byte-identical hashes), namespacing collision check (duplicate `id` rejected in `--strict`). | AC-7, AC-10, AC-12, AC-13, AC-16, AC-17, AC-19.2 | coding | task13 |
| task16 | Run the full gate stack: 12 commands per AC-18; verify all exit 0. Run two consecutive `build_html_volumes.py` invocations; `sha256sum` confirms byte-identical output. | AC-17, AC-18 | coding | task6, task14, task15 |
| task17 | Update `README.md` "HTML deliverables" section to include `.claude/dist_volumes/` as a third bullet documenting the new build command and output schema. Update `STATUS.md` to record the 08 v6-style closure plus interactive-book delivery. | AC-18 | coding | task16 |

## Claude-Codex Deliberation

### Agreements

- The CB vertical needs the missing FRA-style `_chapter_overviews.md` auxiliary file to reach v6-style closure parity with 03; this debt should be paid as part of (or before) shipping the interactive HTML book.
- The FRA `TRANS-001` diagnostic cannot validate CB cleanly because CB has 27 H3 sections for 24 unique cards (some cards appear in multiple chapters), while TRANS-001 assumes a 1:1 H3→card mapping derived from `_dependency_order.md` linear slicing. A SIBLING `TRANS-002-EXPLICIT-MAP` diagnostic that reads an explicit JSON mapping is the right fix — preserves FRA behavior, adds support for many-to-many.
- `.claude/dist_volumes/` (sibling to `.claude/dist/` and `.claude/dist_summary/`) is the right output directory; the `.gitignore` extension is trivial.
- Single-page canonical HTML output is sufficient for v1; multi-page chapter pages can defer to a follow-on plan via a stub `--multi-page` flag.
- Math rendering for v1: inline `<sub>/<sup>` for simple expressions (existing `_mathify_code_blocks()` behavior); ASCII inside `<pre>` blocks for display equations (PDE, free-boundary statements); no MathML, no `latex2mathml`, no client-side math library.
- Builder-generated `<details>/<summary>` collapsibles work via the same pattern used by `build_html_cards.py:_render_index()` lines 783-835 — they appear in builder-emitted HTML and are exempt from the card-body sanitizer allow-list that omits them.
- The plan should rely on the existing `build_html_cards.py` gate for cross-subcorpus card rendering (the new builder emits relative `../dist/cards/<basename>.html` links and warns about broken targets); it should NOT bundle card rendering into the volume build.
- Deferring the practitioner cheatsheet companion (`_cb_cheatsheet_taxonomy.json` + sibling `build_html_cb_summary.py`) is correct scope discipline.

### Resolved Disagreements

- **Chapter slicing for `_chapter_overviews.md`**: Claude initially proposed 7/5/4/3/4/3 cards per chapter, assuming 1:1 H3→card. Codex's first-pass analysis exposed that the actual draft has 7/5/4/3/4/4 H3 sections including out-of-scope 6.4, and several cards appear in multiple chapters. Resolution: switch from positional 1:1 slicing to an EXPLICIT JSON map that declares per-chapter card coverage and permits multi-chapter card reuse (`allow_duplicate_card_coverage=true`).
- **TRANS-001 modification vs sibling diagnostic**: Claude initially considered modifying TRANS-001 to handle CB's many-to-many case. Codex pushed back — that would risk the FRA regression suite, and the `_card_topic_aliases()` function is FRA-specific. Resolution: add `TRANS-002-EXPLICIT-MAP` as a sibling diagnostic; route via the presence of the named HTML comment block; FRA TRANS-001 path remains untouched.
- **Cross-subcorpus link path**: Claude initially wrote AC-13 with `cards/<basename>.html` (matching the `build_html_cards.py` flat dist layout). Codex flagged that this would resolve under `.claude/dist_volumes/cards/`, not the actual card-render location. Resolution: use relative `../dist/cards/<basename>.html` paths from `.claude/dist_volumes/cb-book.html`.
- **`_safe_href()` reuse for volume output**: Claude initially planned to reuse `_safe_href()` from `build_html_cards.py:262-290`. Codex flagged that the existing function permits `http`, `https`, `mailto` — conflicting with the volume builder's stricter zero-remote guarantee. Resolution: write a new TIGHTER `_safe_href_volume()` that allows only fragments, relative `.html`, and the explicit `../dist/cards/<basename>.html` relative path.
- **Math rendering fidelity**: Claude listed `latex2mathml` server-side rendering as an option (used by `build_html_summary.py`). Codex pushed back — would add a non-stdlib dependency and MathML is in the sanitizer's forbidden list (`<math>`, `<mrow>`). Resolution: v1 math fidelity is inline `<sub>/<sup>` + ASCII-in-`<pre>`; no MathML, no `latex2mathml`.
- **Anchor namespacing**: Claude initially used `_rewrite_md_links_to_html()` from `build_html_cards.py:503-527` as-is. Codex flagged that the existing function flattens paths to `basename.html#anchor` — wrong for a single-page stitched book where multiple cards' `#definition` anchors collide. Resolution: prefix every inlined section `id` with the card-basename slug (e.g., `#cb-parity-and-conversion-value--definition`), and rewrite back-reference `href`s accordingly.
- **AC-18 gate stack specificity**: Claude initially wrote "lint_cards.py + variants" as a gate description. Codex flagged this as imprecise. Resolution: enumerate all 12 commands exactly.
- **Manifest determinism**: Claude initially wrote "no timestamps" as the determinism requirement. Codex flagged that this is insufficient — sorted keys and deterministic list ordering also matter. Resolution: explicit `sort_keys=True`, lexicographic list ordering, schema-frozen field set.

### Convergence Status

- Final Status: `converged` (Round 2 returned `REQUIRED_CHANGES: CONVERGED`, `DISAGREE: None`, `UNRESOLVED: None`).
- Convergence rounds executed: 2 (Round 1 returned 10 REQUIRED_CHANGES, all addressed in v2; Round 2 confirmed convergence with one trivial OPTIONAL_IMPROVEMENT folded into AC-19.1).

## Pending User Decisions

No user-blocking decisions remain. All five decision items raised during convergence (output directory naming, diagnostic strategy, cheatsheet companion deferral, single-page vs multi-page v1, cross-subcorpus card rendering ownership) were resolved by mutual Claude/Codex agreement and folded into the corresponding acceptance criteria. The plan is implementable as written without further user input.

## Implementation Notes

### Code Style Requirements

- Implementation code and comments must NOT contain plan-specific terminology such as "AC-", "Milestone", "Step", "Phase", or similar workflow markers.
- These terms are for plan documentation only, not for the resulting codebase.
- Use descriptive, domain-appropriate naming in code instead (e.g., `validate_explicit_map_coverage`, `resolve_card_section`, `render_back_reference`, `assemble_cross_subcorpus_appendix`).

### Sanitizer Contract

- The card-body `_HtmlSanitizer` (existing in `scripts/kb/build_html_cards.py:234-385`) MUST be applied to per-card markdown bodies BEFORE composition into the volume HTML.
- The composite HTML page (with builder-generated `<details>/<summary>` chapter/section scaffolding) MUST NOT be re-sanitized — that would strip the intended interactivity.
- This separation is enforced architecturally: card-body sanitization happens inside the resolver/render section; builder-generated scaffolding is emitted directly in the emit section.

### Determinism Contract

- All `json.dumps()` calls in the manifest sidecar use `sort_keys=True, indent=2`.
- All list-typed manifest fields are sorted lexicographically before serialization.
- No timestamp, author, host, or build-machine information appears in any deliverable artifact.
- Two consecutive builds from byte-identical source inputs MUST produce byte-identical output artifacts (enforced by AC-17 regression test).

### FRA Regression Discipline

- The existing `_check_chapter_overview_coverage()` function, `_card_topic_aliases()` function, `FRA_CARD_TOPIC_ALIASES` registry, and all FRA pytest fixtures in `scripts/kb/lint_cards.py` MUST remain unchanged.
- The new `_check_explicit_map_overview_coverage()` is a sibling — never replaces, never imports from, never modifies the FRA path beyond the linter dispatcher routing logic.

## Output File Convention

This template is used to produce the main output file (e.g., `plan.md`).

### Translated Language Variant

When `alternative_plan_language` resolves to a supported language name through merged config loading, a translated variant of the output file is also written after the main file. Humanize loads config from merged layers in this order: default config, optional user config, then optional project config; `alternative_plan_language` may be set at any of those layers. The variant filename is constructed by inserting `_<code>` (the ISO 639-1 code from the built-in mapping table) immediately before the file extension:

- `plan.md` becomes `plan_<code>.md` (e.g. `plan_zh.md` for Chinese, `plan_ko.md` for Korean)
- `docs/my-plan.md` becomes `docs/my-plan_<code>.md`
- `output` (no extension) becomes `output_<code>`

The translated variant file contains a full translation of the main plan file's current content in the configured language. All identifiers (`AC-*`, task IDs, file paths, API names, command flags) remain unchanged, as they are language-neutral.

When `alternative_plan_language` is empty, absent, set to `"English"`, or set to an unsupported language, no translated variant is written. Humanize does not auto-create `.humanize/config.json` when no project config file is present.

--- Original Design Draft Start ---

# Convertible-Bond HTML Book With FRA-Pattern Vertical Closure

## Original Idea

Design an INTERACTIVE HTML BOOK on convertible bonds and convertible securities, covering EVERY topic in the existing 24-card subcorpus at `/home/jakeshea/CFA_reading/.claude/knowledge/08_convertible_bonds/`. The book must be (a) vivid — clean academic-style ASCII diagrams in monospace, decision trees, payoff hockey-sticks, parity-and-floor overlays, cash-flow ladders — and (b) professional — formal mathematical results (definitions, inequalities, asymptotics, free-boundary statements, PDE expressions) rendered with rigorous notation. The render target is zero-JavaScript HTML under `.claude/dist/` consistent with the existing `scripts/kb/build_html_cards.py` zero-JS allow-list pipeline.

## Repository state to brainstorm against

- 24 deliverable CB cards already exist across 4 batches (Round 0/2/3/4) in `.claude/knowledge/08_convertible_bonds/`:
  - Batch 0 (6 cards): anatomy, conversion-feature mechanics, bond-floor, parity, conversion-premium, bond+call decomposition
  - Batch 1 (7 cards): call/put protection, mandatory-vs-optional, credit/equity decomposition, Greeks (Δ,Γ,ν,ρ,Θ,ε,ψ), issuer motives, arbitrage strategy, China trading mechanics
  - Batch 2 (7 cards): China call-redemption (强赎), China downward-conversion (下修), binomial-tree valuation, credit-spread machinery, PDE + free-boundary, default/recovery, vol surface
  - Batch 3 (4 capstone): investor clientele, Monte Carlo (Longstaff-Schwartz), relative-value screens, mandatory/exotic structures (PEPS/DECS/CoCo)
- `volumes/cb-volume-draft.md` exists (3,809 words, 6 chapters, 27 H3 sections, 38 per-section backing-card links) — but the auxiliary `_chapter_overviews.md` that the FRA (03) post-Option-D closure pattern requires DOES NOT exist for 08
- `_diagram_primitives.md` has 6 ASCII primitives (call-payoff, put-payoff, parity-and-floor, conversion-decision, cb-cashflow-ladder, cb-t-account)
- `scripts/kb/build_html_cards.py` exists (renders per-card HTML + INDEX.html via `markdown` 3.10.2, zero-JS, allow-list `_HtmlSanitizer`). NO `build_html_volumes.py` exists — composite book pages have to be authored.
- 11 quotable PDFs for CB: Calamos 2003, DeSpiegeleer 2014, Koziol 2004, Philips 1997, Thorp+Kassouf 1967, Zubulake, Hull, Lando 2004, Glasserman 2003, 安道全 2014, CFA 2022 L1
- 2 blacklisted EPUBs (Maitland 2022, 攻守) — DO NOT cite

## Constraints (non-negotiable, per CLAUDE.md Critical Rules)

1. Mathematical reasoning yes; plug-and-chug numerical examples no (linter codes NUM-001/NUM-002)
2. Every distilled fact carries PDF + page citation (`**Source:**` lines)
3. ASCII diagrams only — no PIL/matplotlib/mermaid/SVG generators
4. Only OK/GOOD-rated PDFs quotable; EPUB blacklist enforced (EPUB-001..003)
5. Zero JavaScript; zero remote network calls; no CDN assets; no `<script>` tags
6. No invented proofs beyond source's own rigor
7. Reuse existing `markdown` 3.10.2 + stdlib only; forbidden: pandoc, PyYAML, networkx, graphviz, pydot, JS frameworks

## Design decisions to pressure-test (please explore alternatives)

1. **Interactivity semantics under zero-JS**: What does "interactive" actually mean when JS is forbidden? Options to weigh: pure-CSS `<details>/<summary>` collapsibles for chapter/section TOC, anchor-driven navigation with sticky-header CSS, `:target` pseudo-class for highlighting active section, multi-pane layout (left TOC + right prose) via CSS Grid, hover-revealed source footnotes via CSS, decision-tree branching via nested `<details>`, "card-flip" via `:checked` checkbox hack for hidden derivations. Which mix maximizes pedagogical value while respecting the zero-JS rule?
2. **Single-page book vs multi-page**: Option A — one giant `cb-book.html` with chapter anchors (easier deep-linking, browser ctrl-F search, printable). Option B — per-chapter HTML pages with a shared nav (faster initial load, modular). Option C — both, with single-page as canonical and chapter pages auto-generated. Which best serves the user's "interactive book" intent?
3. **Composition model**: Option A — `build_html_volumes.py` reads `volumes/cb-volume-draft.md` and inlines backing-card content at section anchors. Option B — book authored DIRECTLY in HTML with hand-curated prose + embedded card content (more controllable but breaks the "single source of truth" pattern). Option C — book is a "view" over the 24 cards, generated from the SQLite manifest with a chapter ordering config file (most reusable for future verticals).
4. **Chapter structure**: Should the 6 chapters mirror the existing volume draft (Structure & Mechanics; Valuation Models; Credit Component; Equity Component; Arbitrage; Chinese-Market Practice)? Or reorganize for HTML pedagogy (e.g., Tour → Decomposition → Pricing → Arbitrage → China → Exotics)? What about a 0th "How to read this book" chapter explaining ASCII diagram conventions + decision-tree notation?
5. **Math rendering**: Inline math via `<sub>/<sup>` (existing `build_html_summary.py` pattern, no MathML, no MathJax) vs. fenced code blocks for symbolic expressions vs. precomputed `latex2mathml` server-side (used in `build_html_summary.py`) for display equations. Which fidelity tier matches CB's mathematical density (PDE, free-boundary, hazard rates, Greeks formulas)?
6. **`_chapter_overviews.md` closure**: Should this idea bundle the missing FRA-style auxiliary file as a prerequisite (lifting the CB vertical to full closure)? Or scope strictly to the HTML render and leave overview-file authoring to a separate plan? Codex's stance on tight-vs-broad scope here matters.
7. **Worked numerical example handling**: CB pricing inherently invites worked examples ("compute the bond floor given …"). Critical Rule 1 forbids these. How to honor rigor without arithmetic — e.g., parameterized inequalities (`q · S > V/F · F` regardless of specific S, F values), regime-asymptotic tables, named-result citations without recomputation. Is there a vivid pedagogical alternative the book should adopt as a house style?
8. **Cross-references to 06/07/09**: CB Greeks card already references 6 cards in 07_derivatives_and_volatility; credit-spread card references 2 in 06_fixed_income_and_credit. Should the HTML book embed those cross-subcorpus links as inline "see also" sidenotes, footer references, or out-of-scope appendix? What's the right link granularity for a reader who hasn't read those other volumes?

## What I'd like the swarm to produce

A primary direction recommendation (which combination of the 8 dimensions above gives the best book), plus 4–5 alternative directions with evidence chains from the repo (file paths, line numbers, prior closure precedents). Synthesis notes should call out which design choices are CONTROVERSIAL (likely to need Codex review) vs. SETTLED (clear from CLAUDE.md or precedent). The output will feed directly into `/humanize:gen-plan` for binding-spec authoring.

## Primary Direction: FRA-Closure-Bundled Stitched Book

### Rationale

Closes the missing `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` (mirroring the FRA v6 post-Option-D pattern), then uses that auxiliary file as the connective tissue between rendered cards in the HTML book. Bundles vertical-closure with HTML render, lifting 08 to the same closure state as 03 while shipping the user's interactive textbook. Honors the existing TRANS-001 backing-card-transitivity invariant already in production at `scripts/kb/lint_cards.py:2447-2560`. The HTML book becomes a deterministic "view" over the closed vertical, with chapter prose flowing from the overviews file and card content nested below.

### Approach Summary

Design a bundled vertical-closure + HTML book rendering for Convertible Bonds (08) that mirrors the FRA (03) post-Option-D pattern. The approach has three concrete components:

1. **Create `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md`** — an auxiliary backing-index file (1,000–1,800 words, ~6 chapter sections with per-card paragraphs) that provides chapter-level sourcing for the volume draft's 6 chapter leads. Each section uses `## Chapter N Overview` H2 headings with slugs `chapter-1-overview` through `chapter-6-overview`, and contains per-card paragraphs ending in `**Source:**` markers to transparently cite the 24 CB cards distributed across the 6 chapters (estimated 7, 5, 4, 3, 4, 3 cards per chapter respectively). This file serves as connective tissue between the volume's narrative prose and the card layer, identical in purpose to FRA's existing `_chapter_overviews.md` (235-line exemplar with 6 chapter H2s, per-card paragraphs).

2. **Amend `volumes/cb-volume-draft.md`** — add chapter-level backing-card links to each of the 6 chapter introductions (approximately 6 line additions), converting each chapter lead from standalone prose to a reference to the new auxiliary file via `[Backing card](../.claude/knowledge/08_convertible_bonds/_chapter_overviews.md#chapter-N-overview)`. This establishes one-level backing-card transitivity identical to FRA, so the existing TRANS-001 diagnostic (four failure modes: marker undercount, identity gap, missing target, chapter mismatch) can validate chapter coverage deterministically. Preserve the existing 38 per-section backing-card links for dual traceability — chapter-level aggregation + per-section detail.

3. **Emit an interactive HTML book** — extend the existing `build_html_cards.py` pipeline with a new sibling `scripts/kb/build_html_volumes.py` (~300–500 LOC) that:
   - Walks `_chapter_overviews.md` headings to establish chapter scaffold
   - Parses `volumes/cb-volume-draft.md` for chapter/section structure and per-section backing-card links
   - Resolves each `[Backing card](path.md#anchor)` against card files using `check_volume_citations.py`'s proven `_collect_card_headings()` + `_collect_sourced_sections()` + `_has_resolvable_anchored_link()` resolver
   - Renders card sections via the existing `markdown` 3.10.2 + `_HtmlSanitizer` + `_mathify_code_blocks()` + `_safe_href()` + `_rewrite_md_links_to_html()` pipeline (all copy-paste reusable from `build_html_cards.py`)
   - Emits single-page `cb-book.html` (canonical) under a new sibling output directory `.claude/dist_volumes/` plus a `volume_manifest.json` sidecar recording resolved anchors and sanitization checksum
   - Uses builder-generated nested `<details>/<summary>` (exempt from card-body sanitizer that omits these tags) for chapter/section collapsibles, CSS Grid sticky-TOC sidebar, `:target` for jumped-to-section highlighting, `prefers-color-scheme` light/dark, all under inline CSS (no CDN, no remote URLs)

Core mechanism: The `_chapter_overviews.md` file is NOT a deliverable card (filename starts with `_`); it is an auxiliary index that the linter skips. The volume's chapter leads cite it via anchored relative-path links, transitively sourcing the chapter-level claim to the card layer. The HTML book renders the volume draft's prose backbone with card-section bodies inlined at backing-card-link points, producing a self-contained printable single-page artifact whose chapter aggregation passes TRANS-001 and whose per-section content passes the existing CITE-* + DENS-* + NUM-* invariants without modification.

Affected components:
- New file: `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` (~300 lines, ~1,000–1,800 words; mirrors FRA's 235-line exemplar)
- Edited file: `volumes/cb-volume-draft.md` (6 chapter-lead line additions for backing-card transitivity)
- New file: `scripts/kb/build_html_volumes.py` (~300–500 LOC; sibling to `build_html_cards.py` and `build_html_summary.py`)
- New output dir: `.claude/dist_volumes/` (gitignored; emits `cb-book.html` + `volume_manifest.json`)
- Optional small extensions to `scripts/kb/check_volume_citations.py` to detect/warn when `_chapter_overviews.md` is missing for a subcorpus with a volume draft
- Optional small extension to `scripts/kb/lint_cards.py` to expand TRANS-001 fixture coverage to the new 08 overviews file

### Objective Evidence

- `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` — 235-line exemplar showing exact structure (6 chapter H2s, per-card paragraphs with `**Source:**` markers, 24 cards total); the file to mirror for 08
- `.humanize/rlcr/2026-05-07_20-37-05/` — FRA v6 closure loop that delivered `_chapter_overviews.md` and designed the TRANS-001 diagnostic; full set of round contracts, prompts, summaries, Codex review results, and finalize-summary
- `scripts/kb/lint_cards.py:2447-2560` — TRANS-001 diagnostic implementation (four failure modes: marker undercount, identity gap, missing target, chapter mismatch); already in production code, not a draft
- `volumes/cb-volume-draft.md` — 568 lines, 31,807 bytes, 6 chapters with 27 H3 subsections and 52 backing-card references (`#definition` 23×, `#mathematical-reasoning` 29×) across 24 unique cards; volume structure parallels FRA (3,809 vs 10,144 words; both 24-card scope; both 6-chapter)
- `.claude/knowledge/08_convertible_bonds/_dependency_order.md` — 24 cards in DAG across 4 batches (First 6 / Second 7 / Third 7 / Fourth 4), confirming card set for chapter mapping; parsed by `lint_cards.py:_parse_dep_graph()` at lines 1644-1694
- `volumes/cfa-quick-read-cb-volume-outline.md` — 195 lines mapping 6 chapters to backing cards (declarative mapping, line 184 self-describes as such); parallels FRA outline structure
- `scripts/kb/build_html_cards.py` (925 lines, 21 functions) — `_HtmlSanitizer` (lines 234-378, allow-list HTMLParser strips `<script>`, `javascript:` URLs, event handlers), `_safe_href()` (lines 265-291), `_mathify_code_blocks()` (lines 458-497, protects `<pre>` while rewriting `X^T` → `<sup>T</sup>` in `<code>` only), `_rewrite_md_links_to_html()`, embedded 149-line CSS — all directly reusable for the new builder
- `scripts/kb/build_html_summary.py` (2,301 lines) — proves the "sibling builder, different output shape" pattern (`.claude/dist/` + `.claude/dist_summary/` precedent); 817-line CSS demonstrates CSS Grid, sticky positioning, `:root` design tokens, `@media print`, `prefers-color-scheme` candidate slots
- `scripts/kb/check_volume_citations.py` (383 lines) — `_collect_card_headings()`, `_collect_sourced_sections()`, `_has_resolvable_anchored_link()` are the anchor-resolution oracle; tests whether `[text](path.md#anchor)` resolves to (a) existing file, (b) existing heading anchor, (c) source-carrying section body — this is the inlining oracle the new builder needs
- `.claude/knowledge/08_convertible_bonds/_diagram_primitives.md` — 6 ASCII templates (call-payoff, put-payoff, parity-and-floor, conversion-decision, cb-cashflow-ladder, cb-t-account); each ≤80 columns with `<!-- primitive: <name> -->` marker; ready for inline rendering
- `.claude/kb_manifest.sqlite` (602 KB) — 151 cards across 7 subcorpora; CB confirmed at 24/24; FTS5 + 25-column schema (`path`, `name`, `subcorpus`, `headings`, `edges` JSON, `cited_source_paths`, `deliverable_ready`, …) — read source for the builder
- `.claude/dist/INDEX.html` — already proves that builder-generated `<details class="view">` collapsibles work with `[open]` state selector (line 138; emitted by `build_html_cards.py` at lines 783, 822-835); the same pattern extends to chapter/section drawers in the new book
- `_ALLOWED_HTML_TAGS` allow-list (build_html_cards.py lines 234-253) — `<details>`/`<summary>`/`<input>`/`<label>` EXCLUDED from card-body sanitization but PASS-THROUGH for builder-generated HTML; this constraint dictates that book scaffolding lives in the builder, not in card bodies
- Repository methodology in `STATUS.md` lines 12-17 — 03 closure used `_chapter_overviews.md` + AC-83B TRANS-001 introduction; 08 is the only other 6-vertical that has not yet adopted this pattern

### Known Risks

- **Card-to-chapter mapping accuracy** — The `_chapter_overviews.md` must correctly slice the 24 CB cards across the 6 chapters using `_dependency_order.md` as the source of truth for card identities. A mismatch (omission, duplicate, or wrong-chapter placement) triggers TRANS-001 at gate time. Mitigation: derive the slicing from the existing `volumes/cfa-quick-read-cb-volume-outline.md` declarative mapping; cross-check against `_dependency_order.md`; surface the proposed slicing in the plan for Codex review BEFORE authoring.
- **One-level transitivity discipline** — `_chapter_overviews.md` must NOT contain chained backing-card links (A → B → C). TRANS-001 only validates one level deep; chained links would silently pass the gate but break the semantic invariant. Mitigation: explicit constraint documented in the file's header comment, mirroring FRA's; add a lint sub-check if not already present.
- **HTML book scope creep** — Component 3 (the new `build_html_volumes.py`) adds 300–500 LOC and a new output directory. If RLCR prioritization shifts, closure (components 1–2) is INDEPENDENT and ships value alone (TRANS-001 passes, vertical reaches FRA parity). Mitigation: structure the plan so closure ACs (1, 2) are separable from render ACs (3); permit Codex to defer 3 to a follow-up plan without blocking closure.
- **Sanitizer interaction with new builder-generated tags** — The new HTML wrapper will emit `<details>`, `<summary>`, possibly nested. These are NOT in `_ALLOWED_HTML_TAGS` for card-body content but they will appear in BUILDER-GENERATED scaffolding (which is exempt from card-body sanitization). Risk: if the builder later starts re-sanitizing its own output as a defense-in-depth pass, the scaffolding gets stripped. Mitigation: explicitly document the "builder-generated HTML is whitelisted at emit time" contract in the new script's docstring; do NOT pipe the final composite page through `_HtmlSanitizer`.
- **Math-rendering fidelity for PDE / free-boundary / Greeks formulas** — Inline `<sub>/<sup>` from `_mathify_code_blocks()` handles `X_t`, `σ²`, simple subscripts/superscripts. Display equations like `∂V/∂t + ½σ²S²∂²V/∂S² + (r−δ)S∂V/∂S − rV = 0` need either ASCII layout in `<pre>` blocks OR `latex2mathml` (already a transitive dependency of `build_html_summary.py`). Risk: choosing the wrong fidelity tier creates either visual ugliness or build complexity. Mitigation: gen-plan should commit to ASCII-in-`<pre>` as the canonical math renderer to stay within `markdown` 3.10.2 + stdlib; `latex2mathml` is opt-in for display equations only and only if Codex agrees.
- **CB content stability vs cards-renamed-or-edited** — The new builder caches anchor resolution at build time. If a card's H2 heading text changes (e.g., `## Definition` → `## Definitions`), the volume builder fails to find the section. Mitigation: reuse `check_volume_citations.py`'s slugification logic (already battle-tested); fail loud at build time with an explicit error message naming the offending link and target.
- **Repeating "card-to-chapter" mapping work for future verticals** — The primary direction is CB-specific. If the same closure-bundled HTML render is later applied to 06, 07, 09, 05, 03, each vertical needs its own `_chapter_overviews.md` + chapter slicing. Mitigation: the new `build_html_volumes.py` should be parameterized by `--subcorpus <NN>` even in v1 so it can rerun on any vertical's overview file; the auxiliary-file authoring is the only per-vertical cost.

## Alternative Directions Considered

### Alt-1: Volume-Compiler from Markdown Draft

- Gist: Build `scripts/kb/build_html_volumes.py` (~480 LOC) that treats `volumes/cb-volume-draft.md` as the canonical prose source, parses its H1/H2/H3 + trailing backing-card links via regex, resolves each `[Backing card](path.md#anchor)` against card files using the proven `_collect_card_headings()` + `_collect_sourced_sections()` resolver from `scripts/kb/check_volume_citations.py`, renders card sections via the existing `markdown` 3.10.2 + `_HtmlSanitizer` pipeline copy-pasted from `build_html_cards.py`, and inlines them into the volume scaffold to emit `.claude/dist_volumes/cb-volume.html` (single-page) plus a `volume_manifest.json` sidecar. Lowest-cost path: no new prose authoring, no new auxiliary files; the volume draft already has 52 backing-card references covering all 24 cards.
- Objective Evidence:
  - `volumes/cb-volume-draft.md` — 568 lines, 31,807 bytes; 52 backing-card anchor references with `#definition` (23×) and `#mathematical-reasoning` (29×) across 24 unique cards
  - `scripts/kb/build_html_cards.py` (925 lines) — `_HtmlSanitizer`, `_safe_href()`, `_mathify_code_blocks()`, `_render_markdown()`, embedded CSS all directly reusable
  - `scripts/kb/build_html_summary.py` (2,301 lines) — proves the "sibling builder, different output shape" pattern is viable
  - `scripts/kb/check_volume_citations.py` (383 lines) — `_collect_card_headings()`, `_collect_sourced_sections()`, `_has_resolvable_anchored_link()` are the anchor-resolution oracle for inlining
  - Estimated new LOC: ~480 (parse volume draft ~150, resolve backing cards ~100, render scaffold ~150, emit HTML ~80)
- Why not primary: Ships the HTML render but doesn't bundle the missing `_chapter_overviews.md` that would lift 08 to the FRA-style closure standard, leaving the post-Option-D backing-card-transitivity gap (TRANS-001 invariant) open as residual debt; the primary direction folds in this closure as the strategic bonus.

### Alt-2: Config-Driven Manifest View

- Gist: Build a reusable `scripts/kb/build_html_volumes.py` (~350 LOC) that reads a per-vertical config (either an existing `_chapter_overviews.md` or a small JSON ordering file in the subcorpus directory), queries `.claude/kb_manifest.sqlite` for card metadata in chapter order, applies the proven CSS + sanitizer from `build_html_cards.py`, and emits `.claude/dist/volumes/<NN>-book.html` for ANY vertical — not just CB. The script auto-discovers config via `--subcorpus <NN>` flag and applies the same rendering pipeline to all 6 closed verticals (08, 06, 07, 09, 05, 03), plus the 11 pending verticals once they close.
- Objective Evidence:
  - SQLite manifest at `.claude/kb_manifest.sqlite` — 25 columns including typed `edges` JSON; FTS5 indexes on `path/name/title/use_when/...`; proven stable across 151 cards
  - `scripts/kb/build_html_cards.py:_build_chapter_buckets()` (lines 639-658) — one "view" grouping precedent for chapter bucketing
  - `scripts/kb/lint_cards.py:_parse_dep_graph()` (lines 1644-1694) — parses `_dependency_order.md` into typed DAG, reusable for chapter ordering
  - `.claude/knowledge/01_quantitative_methods/_chapter_overviews.md` (172 lines) and `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` (235 lines) — both already exist as parseable config sources
  - 6 closed verticals (08, 06, 07, 09, 05, 03) — immediate reuse target; 11 pending verticals — future payoff
- Why not primary: Higher abstraction cost (new config format vs existing artifacts), and the user's immediate request is for the CB book specifically — generalization is a "v2" payoff that risks gold-plating the v1 deliverable; PRIMARY ships CB closure first and the new builder can be re-parameterized as `--subcorpus <NN>` in a follow-up plan once one vertical is proven.

### Alt-3: Multi-Mode Study Workshop

- Gist: Build `scripts/kb/build_html_workshop.py` (~300–400 LOC) emitting FOUR separate zero-JS HTML outputs under `.claude/dist/workshop/`: Tour mode (linear chapter narrative), Reference mode (alphabetized index for lookup), Map mode (ASCII DAG visualization of the 4-batch dependency order via `_dependency_order.md` parsed nodes), and Drill mode (decision-tree "What is X?" → answer-via-`:target` reveal). Shares the SQLite manifest with `build_html_cards.py`; reuses `_is_worked_numeric()` from `build_html_summary.py`. Optimizes for different reader use cases (study / lookup / review / test) rather than committing to a single canonical layout.
- Objective Evidence:
  - `scripts/kb/build_html_cards.py:_render_index()` (lines 764-843) — already demonstrates a three-view INDEX pattern (by-topic/by-node-type/by-chapter), validating multi-view feasibility
  - `scripts/kb/build_html_summary.py` (2,301 lines) — proves parallel sibling builder writing to a separate dist directory
  - `.claude/knowledge/08_convertible_bonds/_dependency_order.md` (121 lines) — parseable 4-batch DAG (First 6 / Second 7 / Third 7 / Fourth 4), suitable for ASCII flowchart rendering without graphviz
  - `.claude/knowledge/08_convertible_bonds/_diagram_primitives.md` — `conversion-decision` primitive is a decision-tree precedent
  - `:target` pseudo-class is standard HTML5, no JS dependency; `<details>` collapsibility same
- Why not primary: Multiplies build surface by ~4× and creates four navigation entry points that risk fragmenting reader attention; without user-validated demand for Reference / Map / Drill modes, shipping the single canonical Tour view first (the PRIMARY) is the discipline the user's "interactive book" phrasing implies; Multi-mode is a viable v3 expansion once the textbook v1 lands and reader feedback identifies the lookup/drill gaps.

### Alt-4: Pure-CSS Interactive Textbook

- Gist: Author a single-page HTML book (`.claude/dist/cb-book.html`) maximizing CSS-only interactivity: nested `<details>/<summary>` for chapter/section/derivation drawers; CSS Grid with `position: sticky` for a parallel-scrolling TOC sidebar; `:target` pseudo-class for highlighting jumped-to sections; hover-revealed source-citation tooltips via `:hover` + `position: absolute`; `prefers-color-scheme` for auto light/dark mode. CSS budget ~250–400 lines extending the existing 149-line `build_html_cards.py` CSS baseline (or the 817-line `build_html_summary.py` precedent), all embedded inline per the zero-remote-URL guarantee. Critical caveat: `<details>` and `<summary>` must be emitted in BUILDER-GENERATED HTML (not from card markdown bodies), because the existing `_HtmlSanitizer` allow-list omits both tags; `<input type="checkbox">` is in the FORBIDDEN list, so the `:checked` global toggle hack is unavailable.
- Objective Evidence:
  - `scripts/kb/build_html_cards.py` lines 47-195 — 149-line CSS baseline with `<details class="view">[open]` selectors at line 180; the INDEX.html already proves builder-generated `<details>` work
  - `scripts/kb/build_html_summary.py` ~lines 1034-1850 — 817-line CSS precedent with CSS Grid, sticky positioning, design-token `:root` variables, `@media print`, `prefers-color-scheme` candidate slots
  - `_ALLOWED_HTML_TAGS` allow-list (build_html_cards.py lines 234-253) — confirms `<details>`, `<summary>`, `<input>`, `<label>` are EXCLUDED in card-body sanitization; builder-generated wrappers are exempt
  - `:target`, `:hover`, `:focus-within`, CSS Grid, sticky positioning — all standard zero-JS HTML5/CSS3
- Why not primary: This is a STYLING strategy, not a content/sourcing strategy — it answers "how should the book look interactive" but not "what is the source-of-truth pipeline"; the primary needs to answer both, and Alt-4's CSS techniques naturally fold into PRIMARY's HTML wrapper layer as the production CSS for the new `build_html_volumes.py`.

### Alt-5: Practitioner Reference Sheet Style

- Gist: Author `.claude/knowledge/08_convertible_bonds/_cb_cheatsheet_ledger.md` (4–6 chapter rows) + `.claude/knowledge/08_convertible_bonds/_cb_cheatsheet_taxonomy.json` (~60–80 topics with hand-curated `note` fields and excerpts) and clone `scripts/kb/build_html_summary.py` into a sibling `scripts/kb/build_html_cb_summary.py` (~1,800–2,000 LOC) emitting a dense print-optimized two-column cheatsheet at `.claude/dist_summary_cb/INDEX.html`. CB-accent color `#1d6da0` already allocated in the summary CSS; `_is_worked_numeric()` heuristic passes trivially on CB content (cards are no-arithmetic by design). Aimed at exam-day reference / practitioner desk-card use rather than pedagogical narrative.
- Objective Evidence:
  - `scripts/kb/build_html_summary.py` (2,301 lines) — proven build engine; `.claude/dist_summary/INDEX.html` (238 KB) is the live exemplar
  - `.claude/knowledge/_cfa_note_2_chapter_ledger.md` (18 chapters) + `_cfa_note_2_topic_taxonomy.json` (~88 topics) — file formats to mirror
  - `plans/cfa-cheatsheet-html-summary-plan.md` (12.7 KB) — AC-1..AC-7 contract template
  - 24 CB cards already authored, citation-traced, deliverable-ready — content source for hand-curated excerpts; `cb-pde-and-free-boundary.md` (9.1 KB) and `cb-monte-carlo-pricing.md` (9.1 KB) flag the math-heavy 30% that would truncate poorly
- Why not primary: Reference-sheet idiom compresses content to 3–9 bullets per chapter and silently truncates the math-heavy 30% of CB cards (PDE/free-boundary, Monte Carlo / Longstaff-Schwartz, vol-surface calibration); the user explicitly asked for "formal mathematical results (definitions, inequalities, asymptotics, free-boundary statements, PDE expressions) rendered with rigorous notation" — that level of rigor requires the textbook narrative the primary delivers, not the cheatsheet's truncated bullets; however, a cheatsheet is COMPLEMENTARY to the textbook (mirrors the existing `.claude/dist/` + `.claude/dist_summary/` split) and is a natural follow-on build once the textbook ships.

## Synthesis Notes

PRIMARY wins on strategic alignment: it bundles the missing `_chapter_overviews.md` auxiliary — the one artifact separating 08 from the FRA (03) post-Option-D closure standard — with the HTML render the user requested, and reuses the in-production TRANS-001 transitivity diagnostic (`scripts/kb/lint_cards.py:2447-2560`). If Codex pushes back on scope, Alt-1 (Volume-Compiler from Markdown Draft) is the immediate fallback: same HTML render mechanism, but chapter-overview authoring deferred to a separate plan, accepting the residual TRANS-001 debt. The remaining alternatives slot in as orthogonal enhancements rather than competitors: Alt-4 (Pure-CSS Interactive Textbook) contributes the CSS toolkit (nested `<details>`, `:target` highlight, sticky CSS-Grid TOC, `prefers-color-scheme`) that PRIMARY's HTML wrapper will adopt verbatim; Alt-2 (Config-Driven Manifest View) is naturally deferred as the second-vertical generalization once PRIMARY proves the pattern on 08 — the new `build_html_volumes.py` should be parameterized by `--subcorpus <NN>` from v1 so this generalization is one refactor away; Alt-3 (Multi-Mode Study Workshop) is appealing as a v3 if a single Tour view leaves study/reference/drill needs unmet — defer pending user feedback; Alt-5 (Practitioner Reference Sheet Style) is complementary, not competitive — a future `build_html_cb_summary.py` paired with PRIMARY's `cb-book.html` would mirror the existing `.claude/dist/` (textbook) + `.claude/dist_summary/` (cheatsheet) split for the CB vertical. SETTLED by CLAUDE.md or precedent (no Codex debate needed): Critical Rules 1-7, ASCII-only diagrams, EPUB blacklist, stdlib + `markdown` 3.10.2, zero-JavaScript allow-list, builder-generated `<details>` exempt from card-body sanitizer. CONTROVERSIAL (Codex review will matter): (a) tight-vs-broad scope — whether to bundle `_chapter_overviews.md` (PRIMARY picks broad; Alt-1 picks tight); (b) single-page vs multi-page (PRIMARY picks single-page with chapter anchors for printable + ctrl-F searchable but the plan should keep multi-page as an opt-in flag); (c) math-rendering fidelity for PDE / free-boundary expressions (ASCII in `<pre>` is the safe stdlib choice; `latex2mathml` is opt-in for display equations only); (d) depth of `<details>` nesting and whether to inline card bodies verbatim or paragraph-by-paragraph through the overview backing index; (e) chapter slicing of the 24 cards across 6 chapters — the proposed 7/5/4/3/4/3 split derived from `volumes/cfa-quick-read-cb-volume-outline.md` should be confirmed against `_dependency_order.md` before any authoring begins.

--- Original Design Draft End ---
