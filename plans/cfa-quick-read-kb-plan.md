# Convertible-Bond Specialty Volume As CFA Quick-Read Exemplar

## Goal Description

Build a **convertible-bond specialty book** as a fully-traceable, vivid-yet-rigorous
quick-read volume (per DEC-1 = specialty-book framing). The book is sourced from the
curated convertible-bond corpus (Calamos, DeSpiegeleer, Koziol, Maitland, Philips,
Thorp+Kassouf, Zubulake; theoretical anchors Hull, Lando, Glasserman; Chinese
practitioner reference 安道全), distilled into 20-28 atomic concept cards under
`.claude/knowledge/08_convertible_bonds/`, and assembled into a chapter draft at
`volumes/cb-volume-draft.md` covering structure & mechanics, valuation models, credit
component, equity component, arbitrage strategies, and Chinese-market practice.

The methodology established here (gate-first tooling, frontmatter schema with
`CFA Relevance:` and `Source Stance:` labels, Codex-calibrated style guide,
deterministic linter, FTS5 manifest pipeline) is reusable across the remaining 16
CFA topic areas, but the explicit upper-bound deliverable of this plan is the
convertible-bond volume — other subcorpora are deferred to follow-up plans
(per DEC-6 = full vertical commitment).

The plan is organized **gate-first**: tooling that enforces the six critical rules
(PDF audit, source-eligibility matrix, EPUB citation policy, card schema linter)
must land before any deliverable card is authored. This addresses Codex Analysis v1's
finding that the original "wait until ~15 cards before tooling" sequencing was
backward.

**User decisions baked into this plan**:
- DEC-1: convertible-bond specialty book is the deliverable.
- DEC-2: EPUB-blacklist — EPUBs are entirely non-quotable; the Maitland 2022 EPUB
  and the 攻守 EPUB become unreferenceable until a clean PDF edition is sourced.
- DEC-3: `CFA Relevance:` field is mandatory (audit value across the eventual
  17-volume series even though this plan delivers only one volume).
- DEC-4: target curriculum version is CFA 2022 Level I; `Version family:` records
  `CFA 2022 L1` on every card.
- DEC-5: Chinese-market authoring is English with Chinese terms in parentheses
  (e.g. `conversion premium (转股溢价率)`); the 安道全 PDF is cited as Supporting
  source; no parallel Chinese cards.
- DEC-6: full convertible vertical is the commitment (not just methodology).

## Acceptance Criteria

Following TDD philosophy, each criterion includes positive and negative tests for
deterministic verification.

### Tooling Gates (must precede deliverable card authoring)

- AC-1: `tools/audit_pdf_quality.py` exists and audits the convertible-bond corpus
  end-to-end per the spec in `_corpus_planning/04_pdf_quality_audit.md`.
  - Positive Tests:
    - Running `python3 tools/audit_pdf_quality.py Convertible_Bonds/classic_books_CB_english/` exits 0 when every PDF in scope is rated `OK` or `GOOD`, and prints a per-file rating table.
    - Running on a synthetic `SCAN`-rated fixture (a known image-only PDF) exits 1 and lists the flagged path with `pdfinfo` Producer/Creator metadata in `--verbose` mode.
  - Negative Tests:
    - Running with no PDFs in scope (empty directory) must NOT exit 0 silently — the script must report `no PDFs scanned` and exit non-zero.
    - The script must NOT mark a `GOOD`-rated PDF as `POOR`; default thresholds (`SCAN < 50`, `POOR < 200`, `OK < 800`, `GOOD ≥ 800` chars/page) match the spec.
  - AC-1.1: Audit covers EPUB files by either (a) rejecting them as out-of-format, or (b) running an EPUB-specific text-density check. Choice documented in the EPUB citation policy (AC-3).
    - Positive: EPUBs flagged in the audit report with their format-specific rating or a `FORMAT_NOT_AUDITABLE` marker.
    - Negative: An EPUB silently passing the audit without classification fails the policy gate.

- AC-2: A source-eligibility matrix at `_corpus_planning/05_source_matrix.md` lists
  every source that **subcorpus 08 cards may cite**. Each row records path, format,
  edition, audit rating, citation method, quotable-yes/no, primary-vs-supporting-use,
  CFA-relevance hint, and a SHA256 file hash captured at row-creation time. Sources
  outside the convertible-bond vertical's citation scope (e.g. unrelated topic-area
  PDFs that no subcorpus-08 card will cite) are out of scope for this AC; they are
  added when their respective subcorpora begin authoring.
  - Positive Tests:
    - The matrix has rows for the convertible-bond corpus + theoretical anchors that subcorpus 08 will cite: `Calamos_2003_Convertible_Arbitrage.pdf`, `DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf`, `Hull_Options_Futures_and_Other_Derivatives.pdf`, `Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf`, `Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf`, `Maitland_Nelson_Partlow_2022_Convertible_Securities.epub`, `Philips_1997_Convertible_Bond_Markets.pdf`, `Thorp_Kassouf_1967_Beat_the_Market.pdf`, `Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf`, `Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf`, `安道全 - 可转债投资魔法书（第2版）.pdf`, `饕餮海 & 优美 & 定风波 - 攻守：可转债投资实用手册.epub`, plus the volume-disambiguated `CFA_2022_Level_I_Volumes_1-6.pdf` row(s) (see AC-2.1).
    - Every quotable-yes row's `path` resolves on disk; the matrix renders as pipe-Markdown; SHA256 column has 64 hex chars per row.
    - Non-ASCII paths (Chinese filenames) appear correctly in the matrix and are dereferenced successfully by the matrix-build script.
  - Negative Tests:
    - A card whose `Primary raw source:` cites a path absent from the matrix must be rejected by the card linter (AC-4).
    - A row marked `quotable: yes` whose `path` does not exist on disk must be rejected by the matrix-build script with a non-zero exit.
    - A row whose recorded SHA256 disagrees with the on-disk file's actual SHA256 must be flagged on a re-run of the matrix-build script (drives the card-retraction flow in AC-9.2).
  - AC-2.1: The combined `CFA_2022_Level_I_Volumes_1-6.pdf` is disambiguated either by (a) splitting into per-volume rows with explicit volume page-offset notes, or (b) requiring citations to use a `Vol.<N>` qualifier (e.g. `pp.Vol.5/123-145`). The chosen convention is documented in the matrix preamble.
    - Positive: a citation `Vol.5/123-145` resolves unambiguously to one volume's page range.
    - Negative: a bare `pp.123-145` citation against the combined PDF is rejected by the linter (AC-4) as ambiguous.

- AC-3: A concrete, enforceable EPUB citation policy is documented in `CLAUDE.md`
  (and referenced from the source matrix preamble). Per DEC-2 (user decision):
  **EPUBs are entirely non-quotable**. EPUB files MUST NOT appear in any card's
  `Primary raw source:` OR `Supporting sources:` frontmatter, AND no card body
  may cite an EPUB. EPUBs remain in the corpus as future-research assets but are
  not citable from the convertible vertical until a clean publisher PDF edition
  is sourced.
  - Positive Tests:
    - The policy text appears in `CLAUDE.md` Critical Rules (extending Rule 4 with an EPUB-blacklist clause) AND is reflected in the source-matrix preamble.
    - The Maitland 2022 EPUB row and the 攻守 EPUB row in the source matrix carry `quotable: no` markers and a "EPUB-blacklist per DEC-2" rationale note.
    - A card with no EPUB citations anywhere passes the linter cleanly.
  - Negative Tests:
    - A card with `Primary raw source: Maitland_Nelson_Partlow_2022_Convertible_Securities.epub` is rejected by `lint_cards.py` with exit 1.
    - A card with `Supporting sources:` containing any `.epub` path is rejected by `lint_cards.py` with exit 1.
    - A card body inline-citing an EPUB (e.g. `**Source:** Maitland (2022) ch.4`) is rejected — the linter scans card bodies for `\.epub` substrings near `**Source:**` markers.

- AC-4: A card schema linter at `scripts/kb/lint_cards.py` validates every
  `.claude/knowledge/<NN>/*.md` card deterministically. Lint outputs are
  reproducible — same inputs → same exit code and same diagnostic lines.
  - Positive Tests:
    - All six required frontmatter fields are present and non-empty (`Use when`, `Primary raw source`, `Supporting sources`, `Repo touchpoints`, `Out of scope`, `Version family`); plus the new `CFA Relevance:` and `Source Stance:` fields from AC-6.
    - `Primary raw source:` cites a path that exists in the source matrix (AC-2) and is rated `OK`/`GOOD`; the citation includes a page range (`pp.N-M`) for PDFs and a volume qualifier when citing the combined CFA PDF (per AC-2.1).
    - Body has all required sections in this order: `## Intuition` (with one ASCII diagram block), `## Definition` (rigorous), `## Mathematical Reasoning` (named results), `## See Also` (cross-references), `## Escalate to Raw When` (criteria).
    - **Citation-density check (Codex Round-1 strengthening)**: every non-heading paragraph in deliverable cards contains at least one of: (a) a `**Source:**` line, (b) a footnote citation marker (e.g. `[^src1]`), or (c) a card-relative-path link with anchor (`See Also: ../06_fixed_income_and_credit/duration.md#section`).
    - Cards marked `deliverable-ready: true` have no `[UNCITED — verify]` markers.
  - AC-4.1: **Numerical-example heuristic** with concrete fixtures (Codex Round-1 strengthening). Three buckets:
    - **Prohibited (lint exits 1)**: lines starting with `Example <N>:`, `Suppose `, `Let coupon = `, `Compute `, `Therefore <number>`; multi-line arithmetic blocks (≥3 consecutive lines containing both operators `+−×÷*/` AND numerals); numeric inputs paired with units in step form (`coupon = 5%`, `price = 95.50`, `n = 10 years`); equality lines whose RHS is a fully-numeric expression (`= 95.50`, `≈ 0.043`).
    - **Allowed (lint passes)**: symbolic formulas (`CB ≥ max(bond_floor, conversion_value)`, `D = -1/P · ∂P/∂y`); inequality bounds with named symbols only; LaTeX/Markdown math blocks containing no decimal numbers ≥1 digit other than indices/subscripts; named-variable algebraic manipulations.
    - **Ignored (lint passes regardless)**: page ranges (`pp.N-M`), publication years (`(2003)`), edition numbers (`5ed`), CFA LOS identifiers (`LOS 01.01.d`), citation pattern matches.
    - Linter ships a fixture suite at `scripts/kb/tests/lint_cards_fixtures/` with at least 2 cards in each bucket; the test runner asserts each fixture lands in its expected bucket.
  - AC-4.2: **EPUB-blacklist enforcement** per AC-3 (DEC-2). The linter rejects
    any card with `\.epub` in `Primary raw source:`, `Supporting sources:`, or
    body text adjacent to a citation marker. Tested with fixtures under
    `scripts/kb/tests/lint_cards_fixtures/epub_*`.
  - Negative Tests:
    - A card missing `Primary raw source:` exits the linter with code 1 pointing to the violation.
    - A card body with a prohibited-bucket numerical example exits with code 1.
    - A card with any `.epub` reference (frontmatter or body-inline) fails (AC-4.2 / DEC-2).
    - A card whose `Primary raw source:` page range exceeds the cited PDF's actual page count (per `pdfinfo`) fails.
    - A card whose body contains ≥1 non-heading paragraph with no citation evidence fails the citation-density check.

### Card Authorship — Calibrated First Batch

- AC-5: First batch of 5-8 cards under `.claude/knowledge/08_convertible_bonds/`
  passes `lint_cards.py` AND a Codex calibration review (one RLCR round). The
  review's deliverables are deterministically checkable (Codex Round-1
  strengthening — "Codex says calibrated" alone is not a TDD test).
  - Positive Tests:
    - 5-8 cards committed under `08_convertible_bonds/`; each card has a unique kebab-case filename (no `_`-prefixed auxiliary files counted in the 5-8 count).
    - `python3 scripts/kb/lint_cards.py .claude/knowledge/08_convertible_bonds/` exits 0 (covers schema, citation density, EPUB policy, numerical-example heuristic).
    - Every card in the batch has `CFA Relevance:` ∈ {core, adjacent, extension} AND `Source Stance:` ∈ {theoretical, practitioner, mixed}.
    - Every prerequisite-edge in `_dependency_order.md` (AC-12) for cards in the batch resolves to another card in the batch OR has no prerequisite (no batch-internal forward references).
    - Codex RLCR review verdict file at `.humanize/rlcr/<timestamp>/round-N-review-result.md` exists and follows the structured format (AGREE/DISAGREE/REQUIRED_CHANGES/OPTIONAL_IMPROVEMENTS/UNRESOLVED).
    - The review's REQUIRED_CHANGES section is empty OR every entry has been addressed (with documented rationale) before AC-5 closes.
  - Negative Tests:
    - A batch where ≥1 card lacks the `CFA Relevance` or `Source Stance` field fails AC-5.
    - A batch where ≥1 card has a body containing a prohibited-bucket numerical example fails the linter and therefore AC-5.
    - A batch with an unresolved Codex `REQUIRED_CHANGES` entry (no rationale, not addressed) fails AC-5.

- AC-6: Every card declares two explicit frontmatter fields:
  - `CFA Relevance:` ∈ `core` | `adjacent` | `extension`.
    - `core` = the card maps to a CFA L1 Learning Outcome Statement OR cites a CFA L1 curriculum page range as a primary or supporting source.
    - `adjacent` = related to CFA L1 topics but not on the syllabus.
    - `extension` = specialty depth beyond CFA L1.
  - `Source Stance:` ∈ `theoretical` | `practitioner` | `mixed` (Codex Round-1
    extension — single-axis labeling was too coarse for books like DeSpiegeleer
    and Calamos that mix both modes).
    - `theoretical` = the cited material derives results from first principles (proofs, model derivations).
    - `practitioner` = the cited material asserts results from market practice (no derivation).
    - `mixed` = the card synthesizes from both modes; the body distinguishes which claims come from which mode.
  - Positive Tests:
    - Lint passes when both fields are present with allowed values; mixed stance is allowed.
    - A `CFA Relevance: core` card MUST cite either a `CFA_2022_Level_I_Volumes_1-6.pdf` page range (volume-disambiguated per AC-2.1) OR a `LOS:` frontmatter pointer; otherwise lint fails (Codex Round-1 strengthening).
    - The first batch (AC-5) has at least one `core` card and at least one `extension` card, demonstrating the labeling discriminates.
  - Negative Tests:
    - Lint fails when either field is missing or has a non-allowed value (`maybe`, `core?`, `theoretical-mostly`).
    - Lint fails when a `CFA Relevance: core` card has no CFA-curriculum citation and no `LOS:` field.

- AC-7: A `style-guide.md` derived from the AC-5 Codex review is committed at
  `.claude/knowledge/08_convertible_bonds/_style_guide.md`. The guide has
  required subsections (deterministically checkable, not "Codex says good"):
  - Positive Tests:
    - File exists at `.claude/knowledge/08_convertible_bonds/_style_guide.md`.
    - Required subsections present: `## Rigor Density Ceiling`, `## ASCII Diagram Complexity`, `## Citation Density Rule`, `## Prohibited Patterns`, `## Positive Exemplar` (cites ≥1 first-batch card by relative path), `## Negative Exemplar` (cites ≥1 first-batch card pattern that was flagged + how it was fixed; OR if the batch had no negative exemplar, includes a synthetic counter-example illustrating a prohibited pattern).
    - `## Citation Density Rule` codifies the AC-4 rule (every non-heading paragraph has `**Source:**`, footnote marker, or relative-path link).
    - `## Prohibited Patterns` enumerates: numerical examples (per AC-4.1 prohibited bucket), image diagrams, uncited proofs, **any EPUB citation** (per DEC-2 blacklist), undisambiguated combined-CFA-PDF citations.
    - `## ASCII Diagram Complexity` states a width ceiling (≤80 columns) and a diagrams-per-card cap (1-2 unless explicitly justified).
  - Negative Tests:
    - A style guide missing any required subsection fails `scripts/kb/lint_cards.py --check-style-guide`.
    - A card authored after the style guide is committed that violates an enumerated prohibited pattern is flagged by `lint_cards.py --strict`.

### Skill Routing and Manifest

- AC-8: `.claude/skills/understanding-convertible-bonds/SKILL.md` exists, follows
  the NVIDIA `validating-nonroot-gpu-measurement/SKILL.md` pattern, enumerates every
  card in subcorpus 08 by relative path, lists trigger keywords, and documents
  cross-references to other subcorpus skills (`05_equity`, `06_fixed_income_and_credit`,
  `07_derivatives_and_volatility`).
  - Positive Tests:
    - Every card under `08_convertible_bonds/` (excluding `_diagram_primitives.md`, `_style_guide.md`, `_dependency_order.md`) appears in the SKILL.md anchor list.
    - Trigger keywords include `convertible`, `CB`, `hybrid security`, `mandatory convert`, `parity`, `bond floor`, `conversion premium`, `可转债`, `Calamos`, `DeSpiegeleer`.
    - YAML frontmatter `name:` and `description:` fields are present.
  - Negative Tests:
    - A card listed in SKILL.md that no longer exists on disk must be flagged by `lint_cards.py --check-skills`.
    - A card on disk that is NOT listed in SKILL.md (after skill routing lands) must be flagged.

- AC-9: An adapted `scripts/kb/build_manifest.py` exists, generates
  `.claude/kb_manifest.sqlite` (FTS5) + `.claude/kb_manifest.json` from authored
  cards, and indexes the new `CFA Relevance:`, `Source Stance:`, optional `LOS:`,
  and source-SHA256 fields as queryable columns.
  - AC-9.1: **Atomic rebuild** (Codex Round-1 OPTIONAL_IMPROVEMENT accepted).
    The manifest builder writes `.sqlite.tmp` and `.json.tmp` files first,
    validates them (FTS5 round-trip query, JSON parse), then atomically
    renames into place. A failed build never leaves a partially-written
    manifest.
  - AC-9.2: **Card retraction policy** (Codex Round-1 OPTIONAL_IMPROVEMENT
    accepted). When a source's recorded SHA256 in the source matrix
    disagrees with the on-disk file (e.g. the PDF was replaced or
    re-OCRed), or the source is downgraded from `OK`/`GOOD`, every
    dependent card is marked `deliverable-ready: false` until manually
    re-validated. The manifest builder emits a `retracted_cards.json`
    listing affected cards.
  - Positive Tests:
    - `python3 scripts/kb/build_manifest.py` exits 0 after AC-5 cards land; FTS5 query "convertible bond parity" returns the relevant card; JSON dump contains the `cfa_relevance`, `source_stance`, and `source_sha256` columns.
    - The manifest correctly resolves `Default skill:` and `Also relevant skills:` fields when present (per NVIDIA pattern).
    - On a forced SHA256 mismatch (test fixture: alter a tracked PDF), the builder produces `retracted_cards.json` listing the affected cards and exits non-zero.
    - A simulated mid-build crash (kill -9 mid-`build_manifest.py`) leaves no partial `.sqlite` or `.json` at the canonical path — only `.tmp` files remain.
  - Negative Tests:
    - A card with an unknown frontmatter field value (e.g. `CFA Relevance: maybe`, `Source Stance: theoretical-mostly`) is rejected by the manifest builder with exit 1.
    - A card with `Primary raw source:` citing an EPUB is rejected by the manifest builder (defense-in-depth alongside the linter, since a card might bypass the linter via direct edit).
    - The atomic-rebuild guard (AC-9.1) is verifiable: aborting mid-build must not leave a queryable but malformed manifest at the canonical path.

### Specialty Volume Outline and Dependency Order

- AC-10: A specialty-volume chapter outline at
  `volumes/cfa-quick-read-cb-volume-outline.md` maps every proposed chapter and
  section to one or more authored cards by relative path.
  - Positive Tests:
    - The outline has six chapters (structure & mechanics; valuation models; credit component; equity component; arbitrage strategies; Chinese-market practice) and each leaf section names ≥1 backing card.
    - The outline's section-to-card map is acyclic (a section does not transitively reference itself through cross-refs).
  - Negative Tests:
    - An outline section with no card backing must be marked either `stub — needs card <name>` or `out-of-scope for this volume`; an unmarked section must be flagged.

- AC-11: A reusable ASCII diagram primitives library exists at
  `.claude/knowledge/08_convertible_bonds/_diagram_primitives.md` with at minimum:
  call payoff, put payoff, T-account, parity-line diagram, conversion-decision tree.
  Cards instantiate primitives by literal copy with a `<!-- primitive: <name>
  source: _diagram_primitives.md -->` comment AS THE FIRST LINE INSIDE THE
  CODE-BLOCK FENCE for traceability (Codex Round-1 strengthening — making
  instantiation lint-enforced rather than relying on manual Codex review).
  - Positive Tests:
    - The primitives file exists; each primitive is named, monospace-readable within 80 columns, and tagged with a unique `<!-- primitive: <name> -->` header inside the file.
    - ≥3 cards reference at least one primitive via the instantiation comment as the first line of an ASCII-diagram code block.
    - `python3 scripts/kb/lint_cards.py --check-primitives` exits 0 when card diagrams that visually duplicate a primitive carry the instantiation comment.
  - Negative Tests:
    - A primitive in `_diagram_primitives.md` that exceeds 80 columns is flagged by the linter.
    - A card containing a code-block-fenced ASCII diagram whose hash matches a primitive's diagram-region hash but lacks the instantiation comment is flagged by `lint_cards.py --check-primitives` (this is a heuristic — the lint stores SHA256 of the diagram-region's whitespace-normalized text and compares; false positives are tolerable since the fix is just adding the comment).

- AC-12: A dependency graph at
  `.claude/knowledge/08_convertible_bonds/_dependency_order.md` orders the planned
  cards by prerequisite (e.g. bond floor before credit-equity decomposition;
  parity before premium; option basics before Greeks/arbitrage).
  - **Sequencing fix (Codex Round-1)**: a **preliminary** version of this file
    must land BEFORE the first-batch card selection (task8a precedes task8b)
    so that AC-5's positive test "every prerequisite in the batch resolves to
    another batch member or has none" is actually checkable at batch
    selection time.
  - Positive Tests:
    - Preliminary `_dependency_order.md` exists before any first-batch card is authored; it lists at least the planned 5-8 first-batch card names with their prerequisites.
    - Every card lists its prerequisites; topological sort yields a valid linear ordering with no cycles.
    - The first batch (AC-5) only contains cards whose prerequisites are also in the first batch or have none.
    - `python3 scripts/kb/lint_cards.py --check-deps` exits 0.
  - Negative Tests:
    - A card with a cycle in its prerequisite list is flagged by `lint_cards.py --check-deps` with a non-zero exit and a cycle trace.
    - A first-batch card whose prerequisite is NOT in the first batch and is NOT prerequisite-free is flagged.
    - The preliminary `_dependency_order.md` missing at first-batch selection time blocks AC-5 closure.

### Full Vertical Completion

- AC-13: Subcorpus 08 reaches 20-28 cards; `build_manifest.py` builds clean;
  `SKILL.md` is current AND lists every existing card; the chapter outline maps
  every section to a card; and a volume draft at `volumes/cb-volume-draft.md`
  exists with auto-traced citations inherited from cards.
  - Positive Tests:
    - 20-28 cards exist under `08_convertible_bonds/` excluding underscore-prefixed auxiliary files (`_style_guide.md`, `_diagram_primitives.md`, `_dependency_order.md`).
    - `python3 scripts/kb/lint_cards.py .claude/knowledge/08_convertible_bonds/` exits 0 (every card passes schema, citation density, EPUB policy, and numerical-example heuristic).
    - `python3 scripts/kb/build_manifest.py` exits 0; manifest queryable.
    - `python3 scripts/kb/lint_cards.py --check-skills` exits 0 (every card on disk appears in `understanding-convertible-bonds/SKILL.md`; no stale anchors).
    - `python3 scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md` exits 0: every non-heading paragraph in the volume draft contains a `**Source:**` line or a card-relative-path link to a backing card.
    - Re-running the numerical-example heuristic over the volume draft (`lint_cards.py --check-document volumes/cb-volume-draft.md`) exits 0.
  - Negative Tests:
    - A paragraph in the volume draft with no card backing or no PDF citation is flagged by `check_volume_citations.py` with non-zero exit.
    - The volume draft containing a prohibited-bucket numerical example is flagged.
    - A card on disk that is NOT in `understanding-convertible-bonds/SKILL.md` (added without updating the skill router) is flagged by `--check-skills`.

## Path Boundaries

### Upper Bound (Maximum Acceptable Scope)

The convertible-bond vertical lands fully: 20-28 cards under
`.claude/knowledge/08_convertible_bonds/` covering structure, valuation,
credit component, equity component, arbitrage, and Chinese-market practice;
all four tooling gates (PDF audit, source-eligibility matrix, EPUB citation
policy, card schema linter) implemented as Python scripts with their own
unit tests; the manifest pipeline ported from NVIDIA with the new
`CFA Relevance:` + `Source Stance:` fields; an `understanding-convertible-bonds`
skill router live; a chapter outline + volume draft + diagram primitives
library + dependency graph + Codex-derived style guide all committed; and
the closing Codex review across the full vertical published as
`.humanize/rlcr/<timestamp>/full-vertical-review.md`. After this round, any of
the other 16 subcorpora can begin authoring with all gates already in place.

### Lower Bound (Minimum Acceptable Scope)

The first 5-8 cards under `08_convertible_bonds/` land with valid frontmatter
(including `CFA Relevance:` and `Source Stance:`) and citations;
`tools/audit_pdf_quality.py` is implemented and gates the cards' source PDFs;
`scripts/kb/lint_cards.py` catches missing fields, broken citations, and
numerical-example violations; the source-eligibility matrix is filled in for
every quotable convertible-bond source; the EPUB citation policy is documented;
and the Codex calibration review on the first batch produces a committed
`_style_guide.md`. The skill router, manifest pipeline, chapter outline, volume
draft, primitives library, and dependency graph may be deferred to a subsequent
round.

### Allowed Choices

- Can use: Python 3 stdlib + `poppler-utils` (`pdfinfo`, `pdftotext`); `pypdf`
  or `pdfplumber` if needed for page-range extraction; `sqlite3` (FTS5);
  Markdown + YAML frontmatter for cards; the NVIDIA reference repo as a
  read-only layout prototype (port `build_manifest.py` schema/parser logic
  verbatim where applicable); Codex via `/humanize:ask-codex` and the RLCR
  loop for review rounds.
- Can use: optional `LOS:` frontmatter field for cards mapping cleanly to a
  CFA Institute Learning Outcome Statement (preserves Alt-1 from the idea
  draft as a non-breaking extension).
- Can use: Chinese terms in parentheses inline within English card bodies
  (per DEC-5), e.g. `conversion premium (转股溢价率)`. Chinese terms must
  appear inline, not as parallel translation blocks.
- Can use: `Version family: CFA 2022 L1` as the canonical curriculum-target
  string (per DEC-4). Other version-family strings (`Hull 11ed`,
  `DeSpiegeleer 2014 1ed`) follow the existing per-source convention.
- Cannot use: any `.epub` file as a citation source per DEC-2 (EPUB-blacklist).
- Cannot use: external image generation (PIL, matplotlib, mermaid, plantuml)
  for diagrams — ASCII only per Critical Rule 3.
- Cannot use: numerical worked examples in deliverable cards or the volume
  draft per Critical Rule 1.
- Cannot use: LLM-generated math proofs that the source does not contain
  (per Critical Rule 6); paraphrase only what the source proves, label the
  rest as asserted.
- Cannot use: commercial CFA prep materials beyond the user's curated corpus.
- Cannot use: parallel English/Chinese cards (per DEC-5) — single-card
  English authoring with inline Chinese terms is the approved mode.
- Cannot use: card frontmatter fields outside the canonical schema (`Use
  when`, `Primary raw source`, `Supporting sources`, `Repo touchpoints`,
  `Out of scope`, `Version family`, `CFA Relevance`, `Source Stance`,
  optional `LOS`, `Default skill`, `Also relevant skills`, `Routing tags`).

## Feasibility Hints and Suggestions

> **Note**: This section is for reference and understanding only. These are
> conceptual suggestions, not prescriptive requirements.

### Conceptual Approach

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Milestone 1 — Tooling Gates (Codex flagged this as gate-first priority) │
│   Phase A: tools/audit_pdf_quality.py per existing spec                 │
│   Phase B: _corpus_planning/05_source_matrix.md (one row per source)    │
│   Phase C: EPUB citation policy → CLAUDE.md + reflect in source matrix  │
│   Phase D: scripts/kb/lint_cards.py (schema + numerical-example heur.)  │
└─────────────────────────────────────────────────────────────────────────┘
                       │  AC-1..AC-4 green
                       ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ Milestone 2 — Calibrated First Batch                                    │
│   Phase A: select 5-8 prerequisite-clean cards (cb-payoff-decomposition,│
│            cb-parity-and-premium, cb-bond-floor, cb-conversion-feature, │
│            cb-call-and-put-protection, cb-credit-vs-equity-decomp,      │
│            cb-mandatory-vs-optional, cb-china-trading-mechanics)        │
│   Phase B: author cards under .claude/knowledge/08_convertible_bonds/   │
│            with CFA Relevance + Source Stance frontmatter               │
│   Phase C: lint clean → /humanize:start-rlcr-loop calibration round     │
│   Phase D: derive _style_guide.md from Codex verdict                    │
└─────────────────────────────────────────────────────────────────────────┘
                       │  AC-5..AC-7 green; style locked
                       ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ Milestone 3 — Skill, Manifest, Dependency Graph, Diagram Primitives     │
│   Phase A: .claude/skills/understanding-convertible-bonds/SKILL.md      │
│   Phase B: port build_manifest.py + add CFA Relevance/Source Stance     │
│            columns + EPUB defense-in-depth                              │
│   Phase C: emit _dependency_order.md + _diagram_primitives.md           │
└─────────────────────────────────────────────────────────────────────────┘
                       │  AC-8..AC-12 green
                       ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ Milestone 4 — Vertical Completion + Volume Draft                        │
│   Phase A: author remaining cards (target 20-28 total)                  │
│   Phase B: chapter outline mapping each section to ≥1 card              │
│   Phase C: assemble volume draft with auto-traced citations             │
│   Phase D: full-vertical Codex review                                   │
└─────────────────────────────────────────────────────────────────────────┘
                       │  AC-13 green
                       ▼
                  Vertical complete; templates locked for other 16 areas.
```

### Relevant References

- `~/NVIDIA_Sims_Predict_NCU/scripts/kb/build_manifest.py` — frontmatter parser
  + FTS5 SQLite writer (port and adapt — add CFA-domain fields).
- `~/NVIDIA_Sims_Predict_NCU/scripts/kb/route_query.py` — UserPromptSubmit hook
  + BM25 ranking (port later when card count justifies it; not required for
  the convertible vertical's first delivery).
- `~/NVIDIA_Sims_Predict_NCU/scripts/kb/check_kb_usage.py` — Stop-hook warner
  pattern for citation-discipline enforcement.
- `~/NVIDIA_Sims_Predict_NCU/.claude/knowledge/measurement/` — five-card depth
  exemplar; mimic the cross-ref + escalate pattern.
- `~/NVIDIA_Sims_Predict_NCU/.claude/skills/validating-nonroot-gpu-measurement/SKILL.md`
  — skill template (~83 lines); adapt for convertibles.
- `_corpus_planning/04_pdf_quality_audit.md` — full spec for the PDF audit tool
  (already documented; tool not yet implemented).
- `_corpus_planning/02_recommended_books.md` — 17-area enum (source of truth).
- `_corpus_planning/03_directory_structure_proposal.md` — pending topic-first
  renames; do not move PDFs without updating card frontmatter in lockstep.
- `Convertible_Bonds/classic_books_CB_english/` — main English anchors.
- `Convertible_Bonds/classic_pricing_books_english/` — Hull, Lando, Glasserman,
  Koziol pricing-theory anchors.
- `Convertible_Bonds/targeted_books_Chinese/` — 安道全, 攻守 (Chinese-market
  practice; quotability per EPUB policy).

## Dependencies and Sequence

### Milestones

1. **Tooling Gates** — implement audit + matrix + EPUB policy + linter; no
   deliverable cards may land before this milestone closes.
   - Phase A: PDF quality audit tool
   - Phase B: source-eligibility matrix
   - Phase C: EPUB citation policy + source-matrix update
   - Phase D: card schema linter with numerical-example heuristic

2. **Calibrated First Batch** — 5-8 prerequisite-clean cards under subcorpus
   08, lint clean, RLCR calibration round, style guide derived.
   - Phase A: card selection + dependency-aware ordering
   - Phase B: card authoring (with new `CFA Relevance:` + `Source Stance:`
     frontmatter fields)
   - Phase C: linter pass + Codex RLCR calibration round
   - Phase D: derive `_style_guide.md` from review verdict

3. **Infrastructure Scaling** — skill routing, manifest pipeline, dependency
   graph, diagram primitives library.
   - Phase A: `understanding-convertible-bonds` SKILL.md
   - Phase B: port `build_manifest.py` (with CFA-domain extensions)
   - Phase C: `_dependency_order.md` + `_diagram_primitives.md`

4. **Vertical Completion** — remaining cards, chapter outline, volume draft,
   final review.
   - Phase A: author remaining cards (target 20-28 total)
   - Phase B: chapter outline mapping every section to backing cards
   - Phase C: volume draft assembly with auto-traced citations
   - Phase D: full-vertical Codex review

Milestone 2 depends on Milestone 1 (no card may be authored before the linter
exists). Milestone 3 depends on Milestone 2 (the style guide must be locked
before scaling — no point porting the manifest if the schema is in flux).
Milestone 4 depends on Milestone 3.

## Task Breakdown

| Task ID | Description | Target AC | Tag | Depends On |
|---------|-------------|-----------|-----|------------|
| task1 | Implement `tools/audit_pdf_quality.py` per `_corpus_planning/04_pdf_quality_audit.md` spec; handle encrypted/corrupt PDFs; exit non-zero on `SCAN`/`POOR`/`ERR`; support `--threshold`, `--verbose`, `--exclude` flags; classify EPUBs (run an EPUB-format text-density check OR mark `FORMAT_NOT_AUDITABLE`). | AC-1 | coding | - |
| task2 | Codex review of `tools/audit_pdf_quality.py` implementation (encrypted-PDF handling, EPUB classification, spec compliance, exit-code correctness). | AC-1 | analyze | task1 |
| task3 | Run the audit on the **subcorpus-08 citation scope** (the convertible-bond corpus + theoretical anchors Hull/Lando/Glasserman/Koziol + the CFA L1 PDF); resolve any flagged PDFs by replacement or downgrade-to-supporting; record per-file ratings. Codex Round-1: scope narrowed from "every PDF" to "subcorpus-08 cite-scope". | AC-1, AC-2 | coding | task2 |
| task4 | Build `_corpus_planning/05_source_matrix.md`: one row per cite-scope source with path, format, edition, audit rating, citation method, quotable yes/no, primary-vs-supporting, CFA-relevance hint, AND SHA256 file hash captured at row-creation. Include AC-2.1 volume-disambiguation convention for the combined CFA L1 PDF. Validate non-ASCII filename handling on Chinese sources. | AC-2 | coding | task3 |
| task5 | Draft EPUB-blacklist citation policy per AC-3 (DEC-2: EPUBs entirely non-quotable; not allowed in Primary, Supporting, or body inline citations); append to `CLAUDE.md` Critical Rules with explicit DEC-2 rationale; mark Maitland 2022 and 攻守 EPUB rows as `quotable: no` in the source matrix; document the future-research path (clean PDF edition replaces blacklist). | AC-3 | coding | task4 |
| task6 | Implement `scripts/kb/lint_cards.py` — frontmatter schema check (six required + `CFA Relevance:` + `Source Stance:` + optional `LOS:`), citation existence + page-range syntax check against source matrix (incl. AC-2.1 volume disambiguation), body-section structure check, numerical-example heuristic per AC-4.1 (with fixture suite under `scripts/kb/tests/lint_cards_fixtures/`), citation-density check, EPUB-policy enforcement per AC-4.2, `--check-skills`, `--check-deps`, `--check-primitives`, `--check-style-guide`, `--check-document` modes, `--strict` flag. | AC-4, AC-6 | coding | task5 |
| task7 | Codex critique of the linter design — numerical-example heuristic blind spots, false-positive risk on math derivations, citation-density check edge cases, EPUB-policy enforcement edge cases, primitive-instantiation hash check sensitivity. | AC-4 | analyze | task6 |
| task8 | Apply linter changes from Codex critique (task7); ensure fixture-suite coverage for all three buckets (prohibited / allowed / ignored) plus EPUB-policy and citation-density edge cases. | AC-4 | coding | task7 |
| task8a | Author **preliminary** `.claude/knowledge/08_convertible_bonds/_dependency_order.md` listing planned 5-8 first-batch card names with prerequisites; topological sort verified clean. Codex Round-1: this MUST land before first-batch card selection. | AC-12 | coding | task8 |
| task8b | Select first batch of 5-8 prerequisite-clean cards (likely starters per Codex Round-1 review: cb-bond-anatomy-and-cashflows, cb-conversion-feature-mechanics, cb-bond-floor-investment-value, cb-parity-and-conversion-value, cb-conversion-premium, cb-call-and-put-protection — adjust based on `_dependency_order.md`); stub each card with frontmatter + section skeletons. | AC-5, AC-6, AC-12 | coding | task8a |
| task9 | Author the first batch of 5-8 cards fully — intuition + ASCII diagram + rigorous definition + math reasoning + cross-references + escalation criteria — with `CFA Relevance:` and `Source Stance:` set; pass `lint_cards.py` (schema, citation density, EPUB policy, numerical heuristic). | AC-5, AC-6 | coding | task8b |
| task10 | Run `/humanize:start-rlcr-loop` for Codex calibration on the first batch; capture `.humanize/rlcr/<timestamp>/round-N-review-result.md`; record reproducibility metadata (reviewed file list, source SHA256s, exact prompt, timestamp, lint output). | AC-5 | analyze | task9 |
| task11 | Address every REQUIRED_CHANGES item from task10's Codex review (or document explicit rationale for rejecting any) before declaring AC-5 closed. | AC-5 | coding | task10 |
| task12 | Derive `.claude/knowledge/08_convertible_bonds/_style_guide.md` per AC-7 required subsections (`## Rigor Density Ceiling`, `## ASCII Diagram Complexity`, `## Citation Density Rule`, `## Prohibited Patterns`, `## Positive Exemplar`, `## Negative Exemplar`); cite first-batch cards by relative path. | AC-7 | coding | task11 |
| task13 | Author `.claude/skills/understanding-convertible-bonds/SKILL.md` listing first-batch cards and trigger keywords; document cross-references to `05_equity`, `06_fixed_income_and_credit`, `07_derivatives_and_volatility` skills; update meta-router `navigating-cfa-kb/SKILL.md` to point to the new skill. | AC-8 | coding | task12 |
| task14 | Port `scripts/kb/build_manifest.py` from NVIDIA reference; add `CFA Relevance`, `Source Stance`, `LOS`, `source_sha256` columns; AC-9.1 atomic rebuild (write `.tmp`, validate, rename); AC-9.2 retraction policy (emit `retracted_cards.json` on SHA256 mismatch); EPUB-policy defense-in-depth (reject EPUB primary-source citations); emit `.claude/kb_manifest.sqlite` + `.claude/kb_manifest.json`. | AC-9 | coding | task13 |
| task15 | Codex review of the `build_manifest.py` port — finance-domain edge cases (frontmatter prose containing colons, EPUB rejection logic, version-family parsing, FTS5 BM25 weights for finance terms, atomic-rebuild correctness, retraction policy edge cases). | AC-9 | analyze | task14 |
| task16 | Apply `build_manifest.py` changes from Codex critique (task15); add unit tests for atomic rebuild and retraction policy. | AC-9 | coding | task15 |
| task17 | Emit `.claude/knowledge/08_convertible_bonds/_diagram_primitives.md` (call payoff, put payoff, T-account, parity-line, conversion-decision tree, plus 1-2 more derived from first-batch cards) and update first-batch cards to use `<!-- primitive: <name> -->` instantiation comments where applicable. | AC-11 | coding | task12 |
| task18 | Implement `scripts/kb/check_volume_citations.py` — verifies every non-heading paragraph in a volume draft has either a `**Source:**` line or a card-relative-path link to a card with valid citations. Codex Round-1: was missing as a real task; AC-13 depends on it. | AC-13 | coding | task14 |
| task19 | Author the remaining cards to reach 20-28 total in subcorpus 08; lint each (lint_cards.py); each batch must build clean in the manifest pipeline (Codex Round-1: depends on task14/task16 not just task17); update SKILL.md after each batch (Codex Round-1: prevents AC-8 stale-anchor drift). | AC-8, AC-13 | coding | task16, task17 |
| task20 | Build `volumes/cfa-quick-read-cb-volume-outline.md` mapping each chapter section to ≥1 backing card by relative path; mark stubs explicitly (`stub — needs card <name>` or `out-of-scope`). | AC-10 | coding | task19 |
| task21 | Assemble `volumes/cb-volume-draft.md` from cards + outline; auto-trace citations inherited from cards; verify by running `python3 scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md` and `python3 scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md`. | AC-13 | coding | task20, task18 |
| task22 | Final Codex review across the full vertical (cards + skill + manifest + outline + draft); record reproducibility metadata; update `_style_guide.md` if necessary. | AC-13 | analyze | task21 |

## Claude-Codex Deliberation

### Agreements (Codex Analysis v1 + Round-1 Review)

- The pilot risks overfitting to convertibles and underfitting CFA Level 1; the
  remedy is the new `CFA Relevance:` frontmatter field (`core` / `adjacent` /
  `extension`) so the volume's overall mix can be audited. **Round-1
  strengthening**: `core` requires an explicit CFA-curriculum citation
  (AC-2.1-disambiguated page range) OR a `LOS:` frontmatter field (AC-6).
- EPUBs do not have stable page anchors; the citation policy is a hard gate
  (AC-3) reflected in the source matrix and enforced by the linter (AC-4.2).
  **Round-1 strengthening + DEC-2 user decision**: EPUBs are entirely
  non-quotable (blacklist). The Maitland 2022 EPUB and the 攻守 EPUB stay in
  the corpus as future-research assets but cannot appear in any card's
  `Primary raw source:`, `Supporting sources:`, or body inline citations.
  Replacement by clean publisher PDF editions is a future-research task.
- `tools/audit_pdf_quality.py` must precede deliverable card authoring; the
  original "wait until ~15 cards before tooling" sequencing was backward.
  Tooling gates are Milestone 1.
- Card dependency order matters. **Round-1 sequencing fix**: a preliminary
  `_dependency_order.md` lands BEFORE first-batch selection (task8a precedes
  task8b), so AC-5's "every prerequisite is in-batch or none" check is
  meaningful at selection time.
- Practitioner sources need labeling distinct from theoretical sources;
  resolved as `Source Stance:` frontmatter field. **Round-1 extension**:
  values are `theoretical` | `practitioner` | `mixed` (DeSpiegeleer and
  Calamos both contain mixed-mode material; the binary axis was too coarse).
- Claim-level citation density is needed; AC-4 enforces it deterministically
  (every non-heading paragraph carries a citation marker).
- Numerical-example heuristic needs concrete fixtures; AC-4.1 specifies the
  three buckets (prohibited / allowed / ignored) with a fixture suite.
- Manifest rebuild must be atomic; AC-9.1 codifies write-tmp-then-rename.
- Source provenance must support retraction; AC-9.2 ties SHA256 mismatches
  to a `retracted_cards.json` flow.
- AC-2 PDF audit scope narrowed from "every PDF in repo" to
  "subcorpus-08 citation scope" (Round-1 — auditing all 27 PDFs across all
  topic dirs is unrealistic for the convertible vertical).

### Resolved Disagreements

- "20-28 cards" vs "may be too low / forced cap risks vague cards": resolved
  as a soft target — 20-28 is the upper-bound completion criterion (AC-13),
  but 5-8 calibrated cards is the lower-bound first-milestone success
  criterion (AC-5). Card count grows as topics are uncovered, not by
  forcing a cap.
- "Run RLCR loop on first batch of 5-8" vs "tooling-light manual pilot vs
  gate-first": resolved by combining — tooling gates first, then RLCR on the
  calibrated batch.
- "Manifest at ~15 cards" vs "schema validator earlier": resolved in favor
  of Codex — the linter runs from card #1 (Milestone 1 Phase D); the
  manifest waits for style-guide lock (Milestone 3 Phase B).
- "Source Stance is too coarse (Round-1 DISAGREE)": resolved by extending the
  enum to include `mixed` — closes Codex's mislabeling concern for
  DeSpiegeleer / Calamos.
- "AC-5/AC-7/AC-11/AC-13 are not deterministic (Round-1 DISAGREE)": resolved
  by replacing "Codex review says calibrated" with checkable artifacts
  (fixture-suite, required style-guide subsections, primitive-instantiation
  hash check, citation-density script).
- "First batch is too advanced": partly resolved by adding task8a (preliminary
  dependency order) before task8b (first-batch selection), so the chosen
  cards must respect prerequisite-clean-or-batch-internal. The final card list
  is determined at task8b time; the speculative list in the original draft
  (cb-credit-vs-equity-decomposition, cb-china-market-trading-mechanics) is
  no longer fixed — task8b will pick from prerequisite-clean candidates such
  as cb-bond-anatomy-and-cashflows, cb-conversion-feature-mechanics,
  cb-bond-floor-investment-value, cb-parity-and-conversion-value,
  cb-conversion-premium.

### Convergence Status

- Round 0 (Codex first-pass): identified core risks, missing requirements,
  technical gaps; produced candidate AC-1..AC-10.
- Round 1 (Codex second-pass review): all REQUIRED_CHANGES addressed in
  candidate plan v1.5; OPTIONAL_IMPROVEMENTS adopted (SHA256 hashes, atomic
  rebuild, retraction policy, non-ASCII fixtures, RLCR reproducibility
  metadata, CFA-PDF volume disambiguation). DISAGREE items resolved as
  documented above.
- Phase 6 (manual review): all six user-decision items resolved via
  AskUserQuestion (DEC-1: specialty-book framing; DEC-2: EPUB-blacklist;
  DEC-3: `CFA Relevance:` adopted; DEC-4: CFA 2022 L1; DEC-5: English with
  Chinese terms in parens; DEC-6: full-vertical commitment). The plan was
  edited to bake all decisions into Goal Description, AC-3, AC-4.2, the task
  table, Allowed Choices, and the Pending User Decisions section.
- **Final Status: `converged`.** All Codex-flagged REQUIRED_CHANGES from
  Round 1 are addressed; all user-decision blockers are resolved with
  explicit RESOLVED markers; no Claude-vs-Codex disagreements remain. The
  plan is ready for `/humanize:start-rlcr-loop` execution against
  Milestones 1-4.

## Pending User Decisions

All decisions resolved during Phase 6 manual review. Claude's positions and
Codex's positions are preserved verbatim for traceability; the **Decision Status**
line records the user's final choice on each item.

- DEC-1: Primary deliverable target.
  - Claude Position: A CFA Level 1 study aid that uses convertibles as the
    depth-first exemplar.
  - Codex Position: Three framings imply different first milestones; do not
    promise a specialty book draft until DEC-1 is settled.
  - Tradeoff Summary: CFA-1 framing keeps cards short and intuition-first;
    specialty-book framing allows deeper math and longer cards; KB-factory
    framing prioritizes tooling completeness over content.
  - **Decision Status: RESOLVED — convertible-bond specialty book.** Subcorpus
    08 is treated as a standalone specialty volume; deeper math / longer cards
    / more `extension`-tagged content allowed; other 16 areas are deferred to
    follow-up plans. AC-13 chapters (structure, valuation, credit, equity,
    arbitrage, Chinese-market) are the committed scope.

- DEC-2: EPUB citation policy stringency.
  - Claude Position: EPUBs forbidden as Primary; permitted as Supporting with
    chapter+section anchor + SHA256 + ≥1 PDF-anchored backing source.
  - Codex Position (Round-1): EPUBs not quotable unless converted to a
    stable, hashed, repo-controlled snapshot.
  - Tradeoff Summary: Claude's policy preserves source coverage; Codex's
    stricter policy eliminates anchor instability at the cost of building an
    EPUB-snapshot tool.
  - **Decision Status: RESOLVED — EPUB-blacklist.** EPUBs are entirely
    non-quotable. Maitland 2022 EPUB and 攻守 EPUB are unreferenceable from
    the convertible vertical; they remain in the corpus as future-research
    assets. Source-matrix rows for both EPUBs carry `quotable: no` markers
    with a "EPUB-blacklist per DEC-2" rationale note. AC-3 and AC-4.2
    enforce.

- DEC-3: CFA-relevance labeling for cards.
  - Claude Position: Adopt `CFA Relevance: core | adjacent | extension` as a
    mandatory frontmatter field (AC-6).
  - Codex Position: Recommended the same labeling; convergent.
  - **Decision Status: RESOLVED — adopted in AC-6.** Even under DEC-1 =
    specialty-book framing, the labeling provides audit value (most cards
    likely `extension` for advanced topics; the China-market chapter is
    likely `extension`; foundational structure cards are likely `adjacent`
    or `core` if they map to CFA L1 fixed-income / derivatives readings).

- DEC-4: CFA curriculum target version.
  - Claude Position: Use CFA 2022 Level I (`CFA_2022_Level_I_Volumes_1-6.pdf`).
  - Codex Position: Asked whether 2022, current, or versioned; Round-1 stance
    accepts 2022 only if the user accepts a 2022-versioned product.
  - Tradeoff Summary: 2022 is concrete and on-disk; "current" requires
    fetching new PDFs; "versioned" requires cross-version mapping.
  - **Decision Status: RESOLVED — CFA 2022 Level I.** Every card records
    `Version family: CFA 2022 L1` (alongside source-specific version strings
    like `Hull 11ed`, `DeSpiegeleer 2014 1ed`). Re-mapping to later cycles
    is a future-research task triggered when the user sources newer
    curriculum PDFs.

- DEC-5: Chinese-market authoring policy.
  - Claude Position: English with Chinese terms in parentheses; Chinese-source
    citations as Supporting only.
  - Codex Position (Round-1): Same baseline acceptable.
  - Tradeoff Summary: English-with-terms is fastest and preserves bilingual
    accessibility; parallel cards double authoring effort.
  - **Decision Status: RESOLVED — English with Chinese terms in parentheses.**
    No parallel English/Chinese cards. The 安道全 PDF (sole quotable Chinese
    source under DEC-2) is cited as Supporting source where relevant. The
    攻守 EPUB is non-quotable per DEC-2 and does not appear in card citations.

- DEC-6: Convergence-status commitment.
  - Claude Position: 5-8 calibrated cards is lower bound; 20-28 vertical is
    upper bound.
  - Codex Position (Round-1): "Converged" should mean methodology-accepted
    only, unless the user opts in to the 20-28 commitment.
  - **Decision Status: RESOLVED — full vertical commitment.** AC-13 (20-28
    cards + skill + manifest + outline + volume draft) is the committed
    upper-bound deliverable for this plan. Milestones 1-4 are all in scope.

## Implementation Notes

### Code Style Requirements

- Implementation code, comments, file names, and card body text must NOT
  contain plan-specific terminology like "AC-N", "Milestone N", "Step N",
  "Phase N", or RLCR round numbers. These belong only in the plan and round-
  summary documents.
- Card body text refers to other cards by relative path (`See Also: ../06_fixed_income_and_credit/duration-and-convexity.md`); cross-topic
  references go through the `Repo touchpoints:` frontmatter field, not
  through workflow-marker references.
- Python scripts use snake_case file names and PEP 8 style; no AC-N, task-N,
  or "round N" comments. Module docstrings describe what the script does in
  domain language ("audit PDF text-density"; "lint card frontmatter"), not
  plan structure.
- Diagram-primitive comments (`<!-- primitive: call-payoff -->`) are
  permitted; they reference the primitives library by content name, not by
  plan task ID.

## Output File Convention

This template is used to produce the main output file at
`plans/cfa-quick-read-kb-plan.md`.

### Translated Language Variant

`alternative_plan_language` is empty in the merged config, so no translated
variant is generated. To enable a Chinese variant later, set
`alternative_plan_language: "Chinese"` in `.humanize/config.json`; the
variant filename `plans/cfa-quick-read-kb-plan_zh.md` will be generated by
re-running `/humanize:gen-plan` against the same draft and output path
(after deleting the existing output, since the validation script forbids
overwriting).

--- Original Design Draft Start ---

# Convertible-Bond Specialty Volume As CFA Quick-Read Exemplar

## Original Idea

# CFA Level 1 Quick-Read Series — Knowledge-Base-First Approach

## What I want to build

A series of slim, vivid quick-read books on the CFA Level 1 curriculum (17 topical
areas), with one volume per area plus a deeper specialty volume on **convertible
securities** as the targeted application. The books must be:

- **Vivid and beginner-friendly** — open with intuition, analogies, and ASCII
  diagrams (box-and-arrow flowcharts, payoff diagrams, balance-sheet T-accounts,
  decision trees) rendered in monospace.
- **Professional and in-depth** — include rigorous mathematical reasoning
  (definitions, derivations, inequalities, asymptotic arguments, named results),
  but **no plug-and-chug numerical worked examples**. The aim is to build the
  mental model, not drill arithmetic.
- **Source-traceable** — every distilled fact carries a citation back to the
  originating PDF + page range so I can re-open the source whenever I need to go
  deeper. The books must support "in-depth research when required" by linking
  back into the curated corpus.

## Why this is hard

Existing CFA review books are either shallow (formula sheets) or bloated
(hundreds of pages per topic with worked-out arithmetic that I don't need). The
intermediate sweet spot — intuition + rigor + traceability — has to be
hand-built from a curated multi-book corpus.

The corpus already exists at the repo root: 17 topic-numbered directories plus a
focused `Convertible_Bonds/` tree containing English classics (Calamos,
DeSpiegeleer, Koziol, Maitland, Philips, Thorp+Kassouf, Zubulake), pricing-theory
books (Hull, Lando, Glasserman), and Chinese-market practitioner books (安道全,
饕餮海/优美/定风波). Many books are wide-ranging, so the main challenge is
**efficient distillation** — pulling out the relevant claims, attaching them to
the right topic area, and keeping the citation pointer intact.

## What the workflow should look like

1. **Ingest pass** — PDF audit (`tools/audit_pdf_quality.py`) flags scan-only or
   broken-OCR PDFs; replace those before quoting them.
2. **Distill pass** — for each book in scope, walk the table of contents, read
   the key sections, and emit cards under `.claude/knowledge/<NN_topic>/<card>.md`
   with the strict 6-field YAML frontmatter (Use when, Primary raw source,
   Supporting sources, Repo touchpoints, Out of scope, Version family). Each
   card is a single tight idea: an intuition + ASCII diagram, a rigorous
   definition, a math-reasoning section, and cross-references.
3. **Assembly pass** — for each topic area, combine the relevant cards into a
   chapter draft for the quick-read volume. The chapter inherits all citations
   from its source cards, so the book is auto-traceable.
4. **Review pass** — Codex independent review on accuracy, citation completeness,
   and proof rigor (via the humanize RLCR loop).

## Open questions / design choices

- **Card granularity**: one card per concept (tight, atomic) vs. one card per
  source section (faithful to the book)? The former is more reusable across
  topic areas; the latter preserves the source's narrative arc.
- **Cross-topic synthesis**: when a topic legitimately spans two areas (e.g.
  credit-equity decomposition for convertibles straddles equity, FI/credit, and
  convertibles), do we put it in `17_cross_cutting` or duplicate the card in
  each subcorpus with topic-specific framing?
- **ASCII diagram pipeline**: hand-draw each diagram per card vs. maintain a
  small library of reusable diagram primitives (e.g. a generic call-payoff
  block) that cards instantiate?
- **Build-time tooling**: does the project warrant a Python pipeline analogous
  to the NVIDIA repo's `scripts/kb/build_manifest.py` (FTS5 SQLite manifest +
  UserPromptSubmit hook for prompt-aware card injection)? The NVIDIA repo's
  scale (67 cards) suggests yes once we cross ~30 cards.
- **Chinese-language cards**: do we author in English with Chinese citations,
  or write parallel English/Chinese cards for the targeted Chinese-market
  practitioner books?
- **Math-rigor calibration**: how much proof detail does a "quick-read" book
  carry? Statement + 2-line sketch + cite? Statement + full derivation? The
  user's goal of "no calculations but full mathematical reasoning" leaves
  room here.

## Hard constraints (from `CLAUDE.md`)

1. No worked numerical calculations in deliverables.
2. Every distilled fact carries a PDF + page citation.
3. ASCII diagrams only; no external images.
4. Only `OK` / `GOOD`-rated PDFs are quotable.
5. Topic-first directory layout is the source of truth (17-area enum).
6. No paraphrase of math beyond the source's own rigor.

## Reference template

`~/NVIDIA_Sims_Predict_NCU/` is the read-only model for the `.claude/`
knowledge-base layout, the `.humanize/` workflow plumbing, and the
build-manifest tooling. Adapt structure, replace GPU vocabulary with finance
terminology.


## Primary Direction: Convertible-Bond Vertical Pilot

### Rationale

Build subcorpus 08 to completion first (specialty volume + ASCII style + math-rigor calibration as a fully-worked exemplar), then template across the other 16 topics — leveraging the user's deep convertibles interest and the largest single curated mini-corpus.

### Approach Summary

Build subcorpus 08 (`convertible_bonds`) to full completion as a depth-first exemplar, establishing six interlocking deliverables:

1. **Card authorship pipeline** — distill 20–28 atomic concept cards from the convertible-bonds corpus (Calamos, DeSpiegeleer, Koziol, Maitland, Philips, Thorp+Kassouf, Zubulake, plus the two Chinese practitioner books) using the rigid 6-field YAML frontmatter (`Use when`, `Primary raw source`, `Supporting sources`, `Repo touchpoints`, `Out of scope`, `Version family`). Each card is a single tight idea: intuition + ASCII diagram, rigorous definition, mathematical reasoning, cross-references, and escalation criteria. **No numerical drill; all math reasoning is present.**
2. **Skill routing** — create `.claude/skills/understanding-convertible-bonds/SKILL.md` (analogous to NVIDIA's `validating-nonroot-gpu-measurement/SKILL.md`) that enumerates the anchor cards and trigger keywords, making the subcorpus discoverable as a first-class agent capability.
3. **Build manifest tooling** — adapt NVIDIA's `scripts/kb/build_manifest.py` pattern to emit `.claude/kb_manifest.sqlite` (FTS5 full-text search) and `.claude/kb_manifest.json` for cross-card citation queries, enabling "find all uses of term X" and "cards citing source Y" once the card count crosses ~15.
4. **Specialty volume outline** — synthesize the 20–28 cards into a draft quick-read book structure (chapters: structure & mechanics, valuation models, credit component, equity component, arbitrage strategies, Chinese-market practice) with auto-traced citations inherited from source cards.
5. **ASCII diagram primitives library** — maintain a reusable primitives file (`.claude/knowledge/08_convertible_bonds/_diagram_primitives.md`) with hand-drawn call-payoff, put-payoff, T-account, parity, and decision-tree templates that cards instantiate, reducing per-card diagram labor.
6. **QA loop** — run `/humanize:start-rlcr-loop` once the first 5–8 cards have landed to validate accuracy, citation completeness, and proof rigor against raw sources via Codex independent review; the resulting style-guide markdown becomes the calibrated standard for all downstream subcorpora.

**Core mechanism**: The topic-first knowledge structure mirrors the 17-area enum; cards inherit citations from source PDFs; skills route based on trigger keywords; build manifest auto-updates on card edits. Templates live in `.claude/knowledge/08_convertible_bonds/` and are re-instantiated by downstream cards across the other 16 subcorpora, keeping the codebase DRY and the rigor calibration consistent.

### Objective Evidence

- `.claude/knowledge/08_convertible_bonds/README.md` already enumerates 7 English classic sources + 2 Chinese practitioner books, recommends kebab-case card naming (e.g. `cb-payoff-decomposition-bond-plus-call.md`), and defines explicit out-of-scope boundaries (interest-rate models → `06_`, pure equity → `05_`, pure derivatives → `07_`). This is the source of truth for subcorpus scope.
- `.claude/knowledge/INDEX.md` lines 7–30 document `08_convertible_bonds` as the targeted specialty with anchor books listed verbatim; lines 79–82 explicitly flag this subcorpus as the first-batch focus during initialization phase.
- `.claude/skills/navigating-cfa-kb/SKILL.md` line 39 already names `08_convertible_bonds` as the primary specialty, with trigger keywords documented (`convertible`, `CB`, `hybrid security`, `mandatory convert`, `reverse convertible`, `可转债`, `Calamos`, `DeSpiegeleer`).
- `CLAUDE.md` lines 14–37 codify the six hard constraint rules (no numerical calculations, PDF + page citations, ASCII diagrams only, OK/GOOD PDFs gated, topic-first layout source of truth, no paraphrased proofs) — all directly enforceable in the card frontmatter and body templates.
- `~/NVIDIA_Sims_Predict_NCU/.claude/knowledge/measurement/` is the closest depth-first analog: 5 cards in a single subcorpus, each following strict YAML frontmatter, citing primary + supporting sources, with `## See Also` cross-refs and `## Escalate to Raw When` gates.
- `~/NVIDIA_Sims_Predict_NCU/.claude/skills/validating-nonroot-gpu-measurement/SKILL.md` (83 lines) is the skill template — enumerates 5 anchor cards, lists trigger keywords, documents coexistence patterns. Adapts directly to a convertible-bonds skill.
- `~/NVIDIA_Sims_Predict_NCU/scripts/kb/build_manifest.py` (~323 LOC) extracts YAML frontmatter + headings, parses optional `Default skill` and `Also relevant skills` fields, and writes the FTS5 SQLite + JSON manifest. Direct port to CFA_reading is feasible.
- `Convertible_Bonds/` corpus inventory: 10 PDF/EPUB sources spanning English classics (Calamos, DeSpiegeleer, Philips, Thorp+Kassouf, Zubulake), pricing theory (Hull, Lando, Koziol, Glasserman), and Chinese practitioner books — internally consistent scope, sufficient cross-validation across sources.
- Card-count estimate: subcorpus 08 README enumerates 8–10 candidate card names; DeSpiegeleer + Calamos each cover ~3–4 conceptual chapters; Chinese practitioner books add ~2–3 cards. Total ≈ 20–28 cards to complete the specialty volume (vs NVIDIA `measurement/`'s 5 cards, but convertibles is a broader subcorpus).
- Build tooling gap: `tools/audit_pdf_quality.py` is documented in `_corpus_planning/04_pdf_quality_audit.md` but does not yet exist on disk; `scripts/kb/build_manifest.py` does not yet exist in CFA_reading. Both have NVIDIA precedents to adapt.

### Known Risks

- **PDF quality gates not yet enforced**: `audit_pdf_quality.py` does not exist on disk. Until implemented, citations must be manually verified or marked `[UNCITED — verify]`. Chinese practitioner books may have OCR variance.
- **Cross-topic synthesis ambiguity**: Credit-equity decomposition straddles `05_equity`, `06_fixed_income_and_credit`, and `08_convertible_bonds`. Cards need explicit `Repo touchpoints:` cross-links and possibly the `Default skill` / `Also relevant skills` fields ported from NVIDIA's manifest schema.
- **ASCII diagram labor**: Hand-drawn payoff surfaces, parity diagrams, T-accounts are essential for the "vivid" goal but expensive. Diagram primitives library (~10–15 templates) mitigates only after the upfront authoring investment.
- **Chinese-language card authorship undecided**: Two Chinese practitioner books are in scope. CLAUDE.md is silent on whether to author cards in English with Chinese citations or maintain parallel English/Chinese cards.
- **Proof-rigor calibration drift**: DeSpiegeleer is rigorous (full derivations); Calamos is heuristic (intuition + sketches). Without an early Codex calibration round, rigor across cards will drift.
- **No test suite for build_manifest.py port**: NVIDIA's `test_check_kb_usage.py` exists but is hardcoded to GPU vocabulary. CFA port needs a fresh test harness before merging the first batch of cards.

## Alternative Directions Considered

### Alt-1: LOS-Indexed Curriculum Mirror
- Gist: Use CFA Institute's official Learning Outcome Statement (LOS) numbering as a curriculum-fidelity index layer alongside the topic-first directory structure. Each card frontmatter gains an optional `LOS:` field (e.g. `LOS: 01.01.d`); books walk LOSes in study-session order, mirroring how candidates actually study. The 17-topic directory tree remains the source of truth, with LOS as a secondary index.
- Objective Evidence:
  - CFA L1 PDF structure verified: explicit "Study Sessions" + "Reading Assignments" + "TOPIC LEVEL LEARNING OUTCOME" boxes + "LOS Self-Check" checkboxes (pages viii–xi of `CFA_2022_Level_I_Volumes_1-6.pdf`).
  - LOS count estimate: ~350–600 across CFA L1, ~50 in Quantitative Methods alone.
  - Current 6-field frontmatter is extensible — adding optional `LOS:` field is non-breaking.
  - NVIDIA repo demonstrates the topic-first + secondary-keyword routing pattern (`use_when` triggers).
- Why not primary: Adds a second ordering layer that is valuable but not foundational — the topic-first directory tree already delivers most of the curriculum-fidelity guarantee, and LOS extraction is mechanical labor that scales better once cards exist to index.

### Alt-2: Atomic-Concept DAG with Book Projections
- Gist: Cards are atomic concepts wired into a cross-referenced DAG via `## See Also` sections; each book is a tree-shaped projection of a subgraph computed by depth-first traversal with cycle detection. The same atomic card can appear in multiple books via routing overrides, maximizing reuse but trading away source narrative continuity.
- Objective Evidence:
  - NVIDIA repo: 78% of 67 cards have `See Also` sections; `CARD_OVERRIDE_RULES` (route_query.py lines 77–96) handles split-personality cards.
  - Frontmatter `Default skill` and `Also relevant skills` fields already declared in `build_manifest.py` `FRONTMATTER_FIELDS` list (lines 40–41).
  - Topological sort + DFS + cycle detection is standard graph machinery, ~50 lines Python; book-projection orchestration is novel (~150–200 LOC).
  - No book-assembly precedent in NVIDIA (it is a read-only KB, not a book factory).
- Why not primary: Book-projection algorithm is novel and unproven in this domain; risks "kitchen-sink" chapters from over-traversal and narrative-continuity loss, while the user explicitly values intuition + narrative arc.

### Alt-3: Source-Section Faithful Distillation
- Gist: Cards mirror source book chapters/sections one-to-one (e.g. DeSpiegeleer Ch.2 §2.2 "Anatomy of a Convertible Bond" → one card), preserving each author's narrative arc and minimizing misrepresentation risk. Books = curated edits of section-cards across sources, trading reuse for fidelity to the cited author's voice.
- Objective Evidence:
  - CFA L1 has 60 readings × 3–5 subsections ≈ 180–300 source-section cards across 17 topics (verified via `pdftotext` grep).
  - DeSpiegeleer (2014) has 10 main chapters × 204 numbered subsections (verified).
  - NVIDIA's 68-card scale is the proven precedent; CFA section-faithful would be 2.6–4.4× larger.
  - Section-faithful is one of the two granularity poles named explicitly in the idea body's open questions.
- Why not primary: Loss of cross-topic reuse and large card count (180–300) inflate distillation labor without increasing pedagogical value, while the user's "vivid quick-read" goal favors atomic-concept synthesis over source mimicry.

### Alt-4: Tooling-First KB Pipeline
- Gist: Port NVIDIA's `scripts/kb/build_manifest.py` (~323 LOC), `route_query.py` (~826 LOC), `_relevance.py` (~256 LOC), `check_kb_usage.py` (~338 LOC), plus a new citation-accuracy linter (~250 LOC) and the UserPromptSubmit + Stop hooks before authoring any cards. Investing in infrastructure before content prevents drift and gates citation accuracy from card #1.
- Objective Evidence:
  - NVIDIA scripts total 2501 LOC across 7 Python files + 1 bash hook, all proven at 67-card scale.
  - `tools/audit_pdf_quality.py` is documented in `_corpus_planning/04_pdf_quality_audit.md` but does not exist on disk.
  - Citation-accuracy linter is novel for CFA (NVIDIA has no equivalent); reads frontmatter paths, calls `pdfinfo`, validates page-range bounds, optionally fuzzy-matches snippets.
  - NVIDIA `.claude/settings.json` (26 lines) shows hook config: UserPromptSubmit runs `route_query.py --top 3`, Stop runs `check_kb_usage.py --mode warning`.
- Why not primary: Building tooling in advance of content risks designing for a card style that has not yet been calibrated; the manifest schema and routing rules can only be validated against real cards, so tooling investment is more efficient *alongside* the first batch of cards rather than before.

### Alt-5: Calibrated Pilot Chapter via Codex Review
- Gist: Author one fully-rendered chapter (e.g. duration & convexity from fixed-income, anchored on Brigo-Mercurio + CFA L1 Vol.5) at three rigor levels, run the humanize RLCR loop with Codex review, and treat the audited chapter as the canonical style/rigor/diagram-density guide. Defer all scaling decisions until calibration is locked.
- Objective Evidence:
  - NVIDIA RLCR run at `.humanize/rlcr/2026-05-04_11-41-11/` with 13+ rounds; Codex `round-0-review-result.md` provides actionable directive structure ("Mainline Progress Verdict", "Gaps", "Directive Implementation Plan", "Goal Alignment Summary").
  - `/humanize:start-rlcr-loop`, `/humanize:gen-plan`, `/humanize:ask-codex` skills all exist and are wired.
  - Pilot scope: 5–8 cards under `06_fixed_income_and_credit/`, one chapter draft, plan.md with AC-X, Codex review summary, derived style-guide markdown.
  - Brigo-Mercurio + Lando + CFA L1 Vol.5 PDFs all present on disk.
- Why not primary: A single non-specialty pilot chapter risks rigor calibration that does not generalize to the user's stated specialty (convertibles); rolling the calibration into the convertible-bond vertical pilot covers both calibration *and* depth-first exemplar in one effort.

## Synthesis Notes

The Tooling-First (Alt-4) and Calibrated-Pilot (Alt-5) directions fold most cleanly into the Primary: build subcorpus 08 cards in batches of 5–8, port `build_manifest.py` + `route_query.py` once batch 3 lands and card count crosses the ~15-card threshold where FTS5 search starts paying for itself, and invoke the RLCR loop on the first batch (cards 1–8) for Codex calibration of rigor density, ASCII diagram clarity, and citation discipline. The resulting style-guide markdown becomes the canonical input for all downstream subcorpora, eliminating the artificial separation between "calibration round" and "production round". If the user instead picks LOS-Indexed (Alt-1), the convertible-bond vertical's cards inherit a `LOS:` field where applicable (CFA L1 fixed-income / equity / derivatives readings touch convertibles indirectly) and the curriculum-fidelity index becomes a lookup overlay on the specialty volume. If Atomic-Concept DAG (Alt-2) is chosen, the convertibles cards become the canonical DAG-prototype subcorpus and the book-projection algorithm gets piloted on the 20–28 cards before scaling. If Source-Section Faithful (Alt-3) is preferred, the convertible volume's cards default to one-card-per-DeSpiegeleer-section, increasing card count to ~50–70 but preserving DeSpiegeleer's narrative arc verbatim.

--- Original Design Draft End ---
