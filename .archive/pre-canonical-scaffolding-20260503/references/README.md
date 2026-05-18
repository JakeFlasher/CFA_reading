# references/

Local source catalog for the CFA and finance knowledge base.

This directory is the entry point for raw material. The actual PDFs and
EPUBs stay in the existing topic folders so current paths remain stable:

- `CFA_Program_Curriculum/` - local CFA Program curriculum volumes.
- `02_Economics/` - economics, game theory, macro, and price-level theory.
- `03_Financial_Reporting_Analysis/` - financial statement analysis.
- `05_Equity/` - equity valuation.
- `06_Fixed_Income_and_Credit/` - rates, credit, counterparty risk, XVA.
- `09_Portfolio_Management_and_Asset_Pricing/` - asset pricing and portfolio management.
- `10_Behavioral_Finance/` - behavioral finance and limits to arbitrage.
- `11_Risk_Management/` - quantitative risk management.
- `Convertible_Bonds/` - convertible securities, convertible arbitrage, pricing, and China market practice.

Use `sources.yaml` as the source of record for `source_id` to path
mapping. Knowledge cards under `.claude/knowledge/` should cite
`source_id`s rather than repeating long filenames.

Use `coverage_matrix.md` to see which domains have distilled cards,
local raw sources, current web sources, and known next gaps.

Use `local_citation_index.md` for first-pass page-level anchors into
the local PDFs. Open the raw source before relying on an exact formula,
exhibit, or quote.

Run `python3 scripts/kb/smoke_test.py` after changing KB scripts or
router rules.

## Working Rule

1. Start with `.claude/knowledge/INDEX.md` for a distilled route.
2. Open the relevant `.claude/skills/<name>/SKILL.md` for task-shaped
   guidance.
3. Use the cards under `.claude/knowledge/<topic>/` for compact,
   agent-sized summaries.
4. Escalate to raw sources in this catalog when the question needs page
   evidence, equations, edge cases, or direct source inspection.

## Web Verification

`web_sources.md` records the authoritative web sources used to verify
and revise distilled cards. It is not a replacement for the local
corpus; it is a freshness and standards check for facts that change
over time, including CFA Program topic weights, ethics/GIPS references,
accounting standards, Basel risk rules, and market-practice definitions.
