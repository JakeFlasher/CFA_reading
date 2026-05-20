---
name: project-chinese-cb-filter-2026-05-21
description: Active CB-KB scope as of 2026-05-21 is narrowed to Chinese convertible bond market and investment; non-Chinese-CB items are deferred even if they would otherwise be SOTA
metadata: 
  node_type: memory
  type: project
  originSessionId: 7d238b4d-968a-4392-85df-a507d01e7bb6
---

As of 2026-05-21 the CB knowledge base has been narrowed via a Chinese-CB
content filter. Of the 49 PDFs downloaded by the 2026-05-21 SOTA acquisition
pass, **13 Chinese-CB-direct items** were kept and **subsequently merged into
`/home/jakeshea/CFA_reading/20_Chinese_Convertible_Bonds_Research/`** alongside
the existing 9 PDFs (19 unique post-dedup); the standalone
`21_SOTA_Acquisitions_2026/` folder no longer exists. **37 non-Chinese-CB
items** moved to
`/home/jakeshea/CFA_reading/deferred_books/21_SOTA_Acquisitions_2026_Non_China/`
where they remain hard-blocked from citation per CLAUDE.md Critical Rule 8.

**Why:** Following two earlier focus narrowings (2026-05-18 CB-focus pivot
deferring 8 non-CB subfolders), the user explicitly requested the project
narrow further to "Chinese convertible bonds market and investment" content
only. Acquisitions that did not have **strong relations to Chinese CB market
and investment** were moved to the deferred folder — examples: BIS Basel III
framework (Chinese banks issue few AT1 CoCos), FSB / FINMA / Fed crisis
documents (US-Swiss bank failures), FASB ASU 2020-06 / 2024-04 (US GAAP, not
Chinese), generic ML / asset-pricing books, India FCCB / Korea BW regulatory.

**How to apply:**

- **Active citation surface** for new cards is now bounded by:
  - The existing on-disk corpus (Convertible_Bonds/,
    20_Chinese_Convertible_Bonds_Research/ — augmented with the 10 newly
    merged Chinese-CB SOTA items, plus pre-existing per-vertical PDFs in
    01/02/03/05/06/07/09/10/11)
  - Nothing under `deferred_books/` (hard-blocked per CLAUDE.md Critical Rule 8)
- **Tier-S priority for new acquisitions**: items with strong Chinese-CB
  relation (Maitland 2022 via McGraw-Hill AccessEngineering — closes the
  worldwide-CB gap including Chinese-CB-boom developments; 2024-2026
  Chinese-CB academic papers; SSE / SZSE / CSRC / CSDC 2025 rule updates).
- **Tier-A priority**: CB-pricing-core books directly applicable to Chinese
  CBs (Björk 4e 2019, Rough Volatility 2024, Bergomi 2016, etc.).
- **Tier-B**: lower priority under this filter; defer to a later phase if
  the user re-broadens scope.
- The full prioritized acquisition tracker is at
  `/home/jakeshea/CFA_reading/REMAINING_BOOKS.md`.
- **Knowledge cards** authored from 2026-05-21 onward should target
  Chinese-CB topics by default: Chinese regulatory updates, Chinese CB
  default cohort, Chinese CB investor clientele, Chinese exchange-rule
  mechanics, etc. Generic CB-pricing-theory cards that don't specifically
  serve a Chinese-CB use case are now lower priority.
- See [[feedback-deferred-books-hardblock]] for the technical enforcement
  of the deferred-folder ban.

**Provenance trail:**

- 2026-05-18 CB-focus pivot: Codex 2-round review; `_corpus_planning/add_on_book_list_2026-05-18.md`
- 2026-05-21 SOTA acquisition pass: kept items merged into
  `/home/jakeshea/CFA_reading/20_Chinese_Convertible_Bonds_Research/` (standalone
  21_SOTA_Acquisitions_2026/ folder deleted post-merge)
- 2026-05-21 Chinese-CB filter: `/home/jakeshea/CFA_reading/deferred_books/21_SOTA_Acquisitions_2026_Non_China/README.md`
- Hard-block enforcement: CLAUDE.md Critical Rule 8 + `scripts/kb/lint_cards.py` DEFER-001/002
