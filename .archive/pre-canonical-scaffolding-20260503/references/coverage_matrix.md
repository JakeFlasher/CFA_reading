# CFA And Finance KB Coverage Matrix

Last reviewed: 2026-05-03.

This matrix tracks what the local KB covers, what raw sources back it,
and what should be browsed before answering current questions.

## Coverage

| Domain | Primary Card | Local Sources | Current Web Sources | Status |
|---|---|---|---|---|
| CFA program routing | `.claude/knowledge/cfa-curriculum/cfa-program-map.md` | CFA curriculum PDFs | CFA Institute curriculum overview, Level I/II/III and pathways pages, topic outlines | Good |
| Ethics / GIPS | `.claude/knowledge/cfa-curriculum/ethics-professional-standards.md` | CFA curriculum PDFs | CFA Code/Standards, GIPS overview | Good |
| Quantitative methods | `.claude/knowledge/quantitative-methods/probability-inference-simulation.md` | CFA Level I, Glasserman, QRM | CFA TVM, probability, inference, simulation, backtesting | Good |
| Economics | `.claude/knowledge/economics/economics-for-valuation.md` | Mas-Colell, Romer, Cochrane | Treasury rates, Damodaran risk-premium data | Good |
| FRA | `.claude/knowledge/financial-reporting-analysis/fra-quality-and-valuation.md` | Penman, CFA curriculum | IFRS Framework, FASB Codification, CECL policy | Good |
| Corporate issuers | `.claude/knowledge/corporate-issuers/capital-allocation-governance.md` | CFA curriculum, Damodaran, Penman | CFA corporate issuer refresher readings | Good |
| Equity valuation | `.claude/knowledge/equity/equity-valuation-dcf-multiples.md` | Damodaran, Penman, CFA Level II | Treasury rates, Damodaran data | Good |
| Fixed income | `.claude/knowledge/fixed-income-credit/fixed-income-yield-duration-convexity.md` | CFA curriculum, Brigo/Mercurio | Treasury rates | Good |
| Credit / XVA | `.claude/knowledge/fixed-income-credit/credit-risk-structured-xva.md` | Lando, Crepey/Bielecki/Brigo | BIS CCR/CVA, CECL policy | Good |
| Derivatives | `.claude/knowledge/derivatives/options-futures-risk-neutral-pricing.md` | Hull, Glasserman | Cboe options facts, ISDA collateral initiatives | Good |
| Portfolio / asset pricing | `.claude/knowledge/portfolio-management/asset-pricing-and-portfolio-construction.md` | Cochrane, Pedersen, CFA Level III | CFA pathways, GIPS | Good |
| IPS / constraints | `.claude/knowledge/portfolio-management/investment-policy-client-constraints.md` | CFA Level III | SEC Investor.gov, CFA pathways, CFA portfolio planning, asset allocation, CME, investment planning | Good |
| Performance / backtesting | `.claude/knowledge/portfolio-management/performance-backtesting-and-manager-selection.md` | CFA Level II/III, Cochrane, Pedersen | CFA active PM/backtesting, Kenneth French data | Good |
| Risk management | `.claude/knowledge/risk-management/var-expected-shortfall-and-stress.md` | QRM, CFA Level II/III | Basel market risk, CFA market risk | Good |
| Behavioral finance | `.claude/knowledge/behavioral-finance/biases-limits-to-arbitrage.md` | Shleifer, Gennaioli/Shleifer | CFA Level III page for current program context | Good |
| Alternatives / private markets | `.claude/knowledge/alternative-investments/private-markets-and-alternatives.md` | CFA curriculum, Pedersen | CFA alternatives, SEC private fund, FINRA alternatives | Good |
| Convertibles | `.claude/knowledge/convertible-bonds/convertible-securities-structure-and-arbitrage.md` and `.claude/knowledge/convertible-bonds/convertible-valuation-credit-equity-rates.md` | Calamos, De Spiegeleer, Maitland, Philips, Zubulake, Koziol, China CB books | SEC convertible securities, SSE convertible rules | Good |

## Known Gaps To Improve Next

- Expand `local_citation_index.md` from first-pass anchors into
  card-by-card page references with formula/exhibit IDs where useful.
- Add an automated PDF text-quality audit script under `tools/` if this
  repo grows beyond the planning note.
- Add source-specific reading maps for the CFA PDFs, because each file
  combines six volumes.
- Add jurisdiction-specific regulation cards only when a concrete
  jurisdiction is needed; do not overfit the generic KB to U.S. law.
- Add data-fetch scripts only when a recurring analysis needs them
  (Treasury curve, Fama/French factors, Damodaran ERP/CRP, SEC filings).

## Maintenance Checklist

Run after every KB edit:

```bash
python3 scripts/kb/build_manifest.py --root .
python3 -m py_compile scripts/kb/build_manifest.py scripts/kb/route_query.py
python3 scripts/kb/smoke_test.py
rg -n 'web_verified: *pending|web_sources: *\[\]' .claude/knowledge references
awk '/^    path: /{sub(/^    path: /, ""); print}' references/sources.yaml | while IFS= read -r p; do [ -e "$p" ] || printf 'missing: %s\n' "$p"; done
```
