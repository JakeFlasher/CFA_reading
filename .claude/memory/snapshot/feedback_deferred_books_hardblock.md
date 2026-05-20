---
name: feedback-deferred-books-hardblock
description: Hard-block on citing any PDF under deferred_books/; spans both the 2026-05-18 CB-focus pivot defers and the 2026-05-21 Chinese-CB-filter defers
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 7d238b4d-968a-4392-85df-a507d01e7bb6
---

Any PDF under `/home/jakeshea/CFA_reading/deferred_books/` is **non-citable**
by any card under `.claude/knowledge/<NN>_*/` and **non-referenceable** by any
volume draft / SKILL / source-role-map / chapter-overviews / dependency-order
/ style-guide / INDEX / STATUS / project documentation. This is **CLAUDE.md
Critical Rule 8** (added 2026-05-21).

**Why:** The user has applied two successive defer filters that intentionally
narrow the active CB knowledge base. First, the 2026-05-18 CB-focus pivot
deferred 8 non-CB topic subfolders (04 Corporate Finance, 12 Alt Investments,
13 Wealth, 14 Microstructure, 15 Performance, 16 ESG, 18 Climate, 19 Digital
Assets). Second, the 2026-05-21 Chinese-CB-filter deferred 37 globally-relevant
SOTA acquisitions (BIS Basel, FSB/FINMA/Fed crisis docs, FASB US-GAAP, US
practitioner manuals, global academic papers, India/Korea regulators, generic
ML / asset-pricing books) that do not have strong relations to **Chinese
convertible bond market and investment** specifically. Silently citing
deferred PDFs would re-introduce surface-area the user has explicitly removed
from the active project.

**How to apply:**

- **Before citing any PDF**, verify the path does not start with
  `deferred_books/`. If it does, **do not cite** — even if the same content
  could close a real topical gap.
- **Two options when a deferred PDF would naturally close a gap:**
  (a) Find an admitted alternative source (search
      `_corpus_planning/05_source_matrix.md` for a same-coverage row that is
      `quotable: yes` and not under `deferred_books/`); OR
  (b) **Recommend re-activation to the user** — explain why the deferred
      source is needed, point to the re-activation procedure in
      `deferred_books/README.md` /
      `deferred_books/21_SOTA_Acquisitions_2026_Non_China/README.md`, and
      wait for explicit user approval before moving the PDF back.
- **Never silently work around the hard-block** (e.g., by citing a
  duplicate copy of the deferred PDF found elsewhere on disk, or by
  paraphrasing the deferred content without citation).
- **Enforcement is automated** via:
  - `scripts/kb/lint_cards.py` DEFER-001 (frontmatter) and DEFER-002 (body)
  - `scripts/kb/build_manifest.py` `_validate_rows` mirrors both checks
  - Any card violating the hard-block fails lint with ERROR and is rejected
    from the FTS5 manifest.
- **Updating documentation:** When writing READMEs, STATUS.md, INDEX.md,
  SKILL.md, source-role maps, or any KB documentation, do not mention
  deferred items as available sources. If listing what was acquired or
  what's on disk, omit the deferred subset. The deferred items are
  cataloged once in `deferred_books/<subfolder>/README.md` for re-activation
  reference only.
- See also [[project-chinese-cb-filter-2026-05-21]] for the Chinese-CB
  scope policy that drives the 2026-05-21 defer cohort.
