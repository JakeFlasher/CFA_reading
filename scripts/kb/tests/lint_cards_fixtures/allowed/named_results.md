---
Use when: fixture for the linter allowed bucket — named theorems and asymptotics
Primary raw source: Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf pp.42-58
Supporting sources: -
Repo touchpoints: -
Out of scope: -
Version family: fixture-only
CFA Relevance: extension
Source Stance: primary-despiegeleer
---

# Allowed fixture — named results

## Intuition

```
       value
        ^
        |  --- pure stock
        | /
   CB --|/____
        |
        |____ pure bond floor
        +--------------> S
```

## Definition

The Black-Scholes embedded-option component dominates the convertible's
sensitivity for high parities; the bond-floor component dominates for low
parities. **Source:** DeSpiegeleer et al. (2014) §3.2 pp.42-58.

## Mathematical Reasoning

Under the Black-Scholes model, the embedded-call value `c(S, K, σ, r, T)` is
homogeneous of degree one in `(S, K)`, so the call delta `∂c/∂S` is
scale-invariant. By Itô's lemma, the convertible price function
`V(S, t)` satisfies a parabolic PDE with two free boundaries (issuer call,
holder put). **Source:** DeSpiegeleer et al. (2014) §3.2 pp.42-58.

## See Also

- N/A

## Escalate to Raw When

Allowed-bucket fixture; should pass cleanly.
