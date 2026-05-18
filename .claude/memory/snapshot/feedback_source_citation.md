---
name: Feedback — every distilled fact must carry PDF + page citation
description: Cards and book chapters must keep traceable references back to the source PDFs so deep research can re-open the original
type: feedback
originSessionId: de3df119-900b-4974-b428-e0bfc2d3eff7
---
Every distilled fact, definition, theorem, or diagram in `.claude/knowledge/` cards
and in the eventual quick-read books MUST carry a citation back to the originating
PDF + page range.

**Why:** The user explicitly said the books need to support "in-depth research when
required" — meaning when revising or going deeper, they want to be able to open the
exact source page rather than re-search the corpus. Without citations the distilled
material becomes orphaned and untrustworthy.

**How to apply:**

- In `.claude/knowledge/<subcorpus>/<card>.md` frontmatter, populate `Primary raw
  source:` with a path-and-page reference like
  `Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf p.42-58`.
- When writing book chapters, end every section with a `**Source:** <book> §<chapter>
  pp.<N-M>` line, not just an author surname.
- If a fact is a synthesis of multiple sources, list all of them in `Supporting
  sources:` (semicolon-separated) and cite the union at the end of the section.
- Never paraphrase a result without first locating its page; if the page can't be
  found, mark the fact `[UNCITED — verify before publishing]` rather than dropping
  the citation requirement.
- The PDF audit tool (`tools/audit_pdf_quality.py`, see
  `_corpus_planning/04_pdf_quality_audit.md`) confirms which PDFs have extractable
  text layers — only `OK`/`GOOD`-rated PDFs are quotable; `SCAN`/`POOR` PDFs need
  replacement before their pages can be cited.
