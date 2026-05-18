---
Use when: fixture for the linter allowed bucket — symbolic-only reasoning
Primary raw source: Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.650-653
Supporting sources: -
Repo touchpoints: -
Out of scope: -
Version family: fixture-only
CFA Relevance: extension
Source Stance: primary-hull
---

# Allowed fixture — symbolic reasoning only

## Intuition

```
CB
 |
 +-- bond floor B(t)
 +-- conversion value q * S(t)
```

## Definition

A convertible bond's value satisfies CB(t) ≥ max(B(t), q · S(t)) at all times t,
where B is the straight-bond floor and q is the conversion ratio. **Source:**
Hull (recent ed.) §27.4 pp.650-653.

## Mathematical Reasoning

Define D = -1/P · ∂P/∂y as modified duration; then ∆P/P ≈ -D · ∆y under small
parallel shifts of the yield curve. The convertible's effective duration falls
to zero in the limit S → ∞ and rises to the straight-bond duration as S → 0.
**Source:** Hull (recent ed.) §27.4 pp.650-653.

## See Also

- N/A

## Escalate to Raw When

Allowed-bucket fixture; should pass the linter cleanly.
