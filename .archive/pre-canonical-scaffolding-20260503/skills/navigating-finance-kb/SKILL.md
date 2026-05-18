---
name: navigating-finance-kb
description: Routes the agent to the correct CFA/finance knowledge card before answering questions about CFA study, ethics, accounting, equity valuation, fixed income, credit, derivatives, portfolio management, risk, behavioral finance, or convertible bonds. Use when a prompt explicitly mentions the knowledge base, asks where something is documented, spans multiple finance topics, or the owner is unclear.
---

# Navigating The Finance Knowledge Base

This is the meta-router. It does not answer domain questions itself; it
selects the right specialty skill and card.

## Start Here

Open `.claude/knowledge/INDEX.md`, then use
`.claude/knowledge/cross-domain/finance-problem-router.md` when the
question spans topics.

## Specialty Skills

| Skill | Owns |
|---|---|
| `applying-quantitative-methods` | Time value, probability, inference, simulation, backtesting methods. |
| `studying-cfa-curriculum` | CFA levels, topic routing, exam-style answers, ethics, GIPS, suitability, standards. |
| `analyzing-corporate-issuers` | Corporate issuers, governance, working capital, capital allocation, WACC, capital structure, ESG, restructuring. |
| `analyzing-financial-statements-and-equity` | FRA, accounting quality, equity valuation, DCF, multiples, residual income. |
| `modeling-fixed-income-credit-and-derivatives` | Rates, bonds, spreads, credit risk, CVA/FVA/XVA, options, futures, swaps, Monte Carlo. |
| `designing-portfolios-and-risk-models` | Asset pricing, factor models, portfolio construction, IPS, alternatives, VaR/ES, stress testing, behavioral finance, performance/backtesting. |
| `researching-convertible-bonds` | Convertible securities, hybrid structure, arbitrage, convertible valuation, China CB practice. |

## Hard Rules

- Browse for current CFA Program facts, topic weights, fees, exam
  windows, standards updates, market rules, regulations, and live data.
- Use local sources for stable theory, derivations, and book-backed
  context.
- Cite consulted cards and raw sources under `## Knowledge Consulted`.
- If the user asks for investment advice, keep the answer analytical and
  avoid personalized recommendations unless they provided a suitable
  advisory context and explicitly asked for it.

## Mechanical Lookup

If the prompt cites a specific card path, open that card directly.
If the prompt cites a `source_id`, look it up in `references/sources.yaml`.
If no card matches cleanly, read `.claude/knowledge/INDEX.md` and
`references/finance_corpus.md`.
