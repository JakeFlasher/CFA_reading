# Pre-canonical scaffolding (2026-05-03)

This directory archives an earlier, pre-canonical scaffolding scheme that was
authored on 2026-05-03 — two days before the canonical topic-numbered layout
was finalized, and never committed to git. It is preserved here as a
**topic-coverage checklist** and as raw concept-coverage intelligence for
subsequent verticals (06, 07, etc.).

It is **not a draft of canonical cards**. The contents differ from the
canonical scheme along every axis that matters:

## Why this is non-canonical

1. **Superseded schema.** The frontmatter uses lowercase
   `use_when:` / `primary_raw_sources:` / `web_verified:` / `web_sources:`
   instead of the canonical `Use when:` / `Primary raw source:` /
   `Supporting sources:` / `Repo touchpoints:` / `Out of scope:` /
   `Version family:` / `CFA Relevance:` / `Source Stance:`.
2. **Non-canonical citation model.** Cards cite SEC, Basel, IFRS, and SSE
   web sources rather than `<pdf-path> pp.<N-M>` anchors against the
   audited corpus listed in `_corpus_planning/05_source_matrix.md`.
3. **Web sources are not in-card citable.** Per the project's audited-
   corpus rule (DEC-1) and the EPUB-blacklist precedent (DEC-2), only
   `OK`/`GOOD`-rated PDF + page anchors satisfy `Primary raw source:` or
   any CITE-* invariant. Web sources are not whitelisted; they may
   inform `Supporting sources:` only when an audited PDF independently
   establishes the same fact.
4. **Outline / topic seed only.** Each kebab card covers a whole topic
   area (e.g. one card for all of risk management); the canonical scheme
   demands 20-28 narrow concept cards per topic. The archive may serve as
   a "did we miss a concept?" checklist after the dependency graph for a
   new vertical exists, never as drafted prose to copy.

## RLCR rule (enforced in CLAUDE.md)

Archived pre-canonical scaffolding **may inform topic inventory only**. It
**may not** be:

- Copied into `.claude/knowledge/<NN>_<topic>/`.
- Mechanically split on H2 headings into derived canonical cards.
- Rewritten in place against the canonical schema.
- Used as citation support for any active card.

Subcorpus 08 set the precedent: archive untouched, no in-place rewrite, no
mixed schema in active knowledge paths. Subsequent verticals follow the
same discipline.

## What's in here

| Path | What it was | Use today |
|------|-------------|-----------|
| `knowledge/<kebab-case>/*.md` | 21 broad topic-area cards (one per topic) | Topic-coverage checklist after dependency graph exists |
| `skills/<kebab-case>/SKILL.md` | 8 routers anchored on the kebab cards | Topic-router phrasing reference; do not copy file structure |
| `references/finance_corpus.md` | Pre-canonical corpus index (book short-ids) | Superseded by `_corpus_planning/05_source_matrix.md` |
| `references/sources.yaml` | Pre-canonical source registry | Superseded by `05_source_matrix.md` |
| `references/web_sources.md` | Web-source registry (SEC, Basel, IFRS, SSE) | Superseded by `_corpus_planning/nonquotable_web_source_leads_20260503.md` |
| `references/coverage_matrix.md` | Pre-canonical topic ↔ source matrix | Superseded by `05_source_matrix.md` |
| `references/local_citation_index.md` | Pre-canonical citation index | Superseded by manifest pipeline |
| `references/README.md` | Pre-canonical references README | Historical only |
| `hooks/kb_reminder.sh` | Pre-canonical UserPromptSubmit reminder (orphaned; not invoked) | Historical only |
| `scripts/route_query.py` | Pre-canonical UserPromptSubmit hook target; routed to archived kebab-case skills | Superseded; canonical replacement planned in v2 cross-vertical infra (AC-14..AC-19) |
| `scripts/search_sources.py` | Pre-canonical PDF/EPUB page-snippet search; reads archived `references/sources.yaml` | Superseded; canonical search uses the FTS5 manifest at `.claude/kb_manifest.sqlite` |
| `scripts/smoke_test.py` | Pre-canonical KB tooling smoke test; asserts archived `references/local_citation_index.md` | Superseded; canonical smoke testing handled by `pytest scripts/kb/tests/ tools/tests/` |

## Re-extracted artifacts (kept active)

The web-source IDs and URLs from `references/web_sources.md` and the
per-card `web_sources:` lists were re-extracted to a non-quotable leads
file so the RLCR loop can verify whether an audited PDF independently
backs the same fact:

`_corpus_planning/nonquotable_web_source_leads_20260503.md`

That file is **explicitly non-quotable** and is excluded from the linter's
card scope. It exists only to surface "is there a Basel/SEC source that
also says X?" questions during 06/07 authoring — the answer must be
sourced from an audited PDF before the claim enters a canonical card.
