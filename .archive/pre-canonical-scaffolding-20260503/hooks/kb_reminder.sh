#!/usr/bin/env bash
# Lightweight fallback reminder for finance-KB-relevant prompts.

set -u

prompt="$(jq -r '.prompt // empty' 2>/dev/null || true)"
[ -z "$prompt" ] && exit 0

if printf '%s' "$prompt" | grep -Eiq 'CFA|ethics|GIPS|valuation|DCF|WACC|equity|financial statement|accounting|IFRS|GAAP|quant|probability|hypothesis|inference|bootstrap|Monte Carlo|simulation|backtest|corporate issuer|capital allocation|working capital|capital structure|governance|ESG|bond|duration|convexity|yield curve|credit spread|CDS|CVA|XVA|option|futures|swap|derivative|VaR|expected shortfall|stress test|portfolio|asset pricing|CAPM|factor|IPS|investment policy|performance attribution|manager selection|alternative investment|private equity|private credit|private markets|private fund|hedge fund|behavioral finance|convertible bond|convertible arbitrage'; then
  printf '%s\n' \
    '[KB] Prompt looks finance-KB-relevant. Open + cite under `## Knowledge Consulted`:' \
    '  - `.claude/knowledge/INDEX.md`' \
    '  - `.claude/knowledge/cross-domain/finance-problem-router.md` if topic ownership is unclear' \
    '  - `references/sources.yaml` for source_id to path mapping'
fi

exit 0
