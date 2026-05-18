---
Use when: fixture for the linter prohibited bucket — multi-line arithmetic
Primary raw source: Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.10-12
Supporting sources: -
Repo touchpoints: -
Out of scope: -
Version family: fixture-only
CFA Relevance: extension
Source Stance: primary-calamos
---

# Prohibited fixture — multi-line arithmetic

## Intuition

```
+---+
| ! |
+---+
```

## Definition

Example 1: a 5% coupon bond priced at 95.50 yielding 4.3%.

Suppose coupon = 5%, price = 95.50, n = 10 years.

Compute YTM = 4.30 by Newton iteration.

## Mathematical Reasoning

Step 1: 95.50 = 5/(1+y) + 5/(1+y)^2 + ... + 105/(1+y)^10
Step 2: y_0 = 0.05; y_1 = 0.043
Step 3: 95.50 = 95.50; therefore y = 0.043.

## See Also

- N/A

## Escalate to Raw When

This fixture's purpose is to fail the prohibited-bucket lint check.
