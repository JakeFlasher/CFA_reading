---
Use when: defining the convertible's first-order and second-order risk sensitivities (delta, gamma, vega, rho, theta, dividend epsilon, borrow psi) and the practitioner conventions for quoting them
Primary raw source: Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf pp.40-58
Supporting sources:
  - Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.250-300
  - Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.241-242
  - Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.650-653
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-payoff-decomposition-bond-plus-call.md
  - .claude/knowledge/08_convertible_bonds/cb-conversion-feature-mechanics.md
  - .claude/knowledge/07_derivatives_and_volatility/deriv-greeks-overview.md
  - .claude/knowledge/07_derivatives_and_volatility/deriv-delta-and-hedging.md
  - .claude/knowledge/07_derivatives_and_volatility/deriv-vega-and-theta.md
  - .claude/knowledge/01_quantitative_methods/qm-volatility-model-garch-multivariate.md
Out of scope: numerical Greek calculation, vol-surface construction, calibration to listed quotes
Version family: DeSpiegeleer 2014 1ed; Calamos 2003 1ed; Hull (recent ed.)
CFA Relevance: extension
Source Stance: primary-despiegeleer
deliverable-ready: true
---

# Convertible Greeks: Delta, Gamma, Vega

## Intuition

A convertible's risk profile is a blend of bond and option exposures. The
**delta** measures equity sensitivity, **gamma** measures convexity,
**vega** measures volatility sensitivity, **rho** measures interest-rate
sensitivity, and **theta** measures time decay. Practitioners watch all
five plus the **dividend epsilon** (sensitivity to changes in dividend
yield) and **borrow psi** (sensitivity to the share's borrow cost) because
these directly drive convertible-arbitrage P&L.
**Source:** DeSpiegeleer et al. (2014) §2.3 pp.40-58.

```
Greek profile across regimes (qualitative):

      delta   gamma   vega   rho    theta   eps    psi
S→0     0+    small    +     bond     -      0     0
S=K_c   ~q/2  large    +     mixed   --     -ε    -ψ
S→∞     q     small    0    bond     0      0     0
```

## Definition

For a convertible price `V(S, t)` with cited frontmatter `(F, q, K_c, c, T)`,
the standard Greeks are partial derivatives of `V` with respect to the
named market inputs. **Source:** DeSpiegeleer et al. (2014) §2.3 pp.45-58.

- **Delta** `Δ := ∂V/∂S` — equity sensitivity in absolute terms. The
  practitioner-quoted `Δ_S := Δ × (N / 100)` is the number of underlying
  shares to short to delta-neutralize one bond at percentage quote (N is
  number of shares per face). The percentage delta `Δ_% := Δ / q` is the
  bond price's % move per 1% move in the share price. **Source:**
  DeSpiegeleer et al. (2014) §2.3 pp.45-50.
- **Gamma** `Γ := ∂²V/∂S²` — second-order convexity. Convertibles have
  positive gamma in the balanced regime, which is the foundation of
  convertible arbitrage (a delta-hedged long-CB position generates gamma
  P&L from share-price oscillation). **Source:** Calamos (2003) §11
  pp.260-285.
- **Vega** `ν := ∂V/∂σ` — sensitivity to model volatility. Practitioner
  scaling is per 1% absolute increase in `σ`. **Source:** DeSpiegeleer
  et al. (2014) §2.3 pp.50-55.
- **Rho** `ρ := ∂V/∂r` — interest-rate sensitivity. Splits across the
  bond leg (negative, like a straight bond) and the call leg (positive).
  **Source:** DeSpiegeleer et al. (2014) §2.3 pp.55-58.
- **Theta** `Θ := -∂V/∂(T-t)` — time decay. Has two components: the call
  leg's theta (always negative for the holder, decaying time value) and
  the bond leg's theta (positive — accrued interest). **Source:**
  DeSpiegeleer et al. (2014) §2.3 pp.55-58.
- **Epsilon** `ε := ∂V/∂q_div` — sensitivity to dividend yield (typically
  scaled to a 10% relative bump). Negative for the holder because higher
  dividends transfer value to shareholders, not bondholders. **Source:**
  DeSpiegeleer et al. (2014) §2.3 pp.50-58.
- **Psi** `ψ := ∂V/∂b` — sensitivity to the share's borrow cost. Relevant
  to convertible-arbitrage funding because the delta-hedger pays borrow
  on the short share leg. **Source:** Calamos (2003) §11 pp.285-300.

## Mathematical Reasoning

Under the special-case bond-plus-call decomposition (see the
[payoff-decomposition card](./cb-payoff-decomposition-bond-plus-call.md#mathematical-reasoning))
the convertible Greeks decompose linearly into bond-leg and call-leg
contributions. **Source:** Hull (recent ed.) §10.11 pp.241-242;
DeSpiegeleer et al. (2014) §2.3 pp.45-58.

```
∂V/∂S     =  q · ∂c/∂S            (delta -- equity exposure)
∂^2V/∂S^2 =  q · ∂^2c/∂S^2        (gamma -- convexity)
∂V/∂σ     =  q · ∂c/∂σ            (vega  -- vol sensitivity)
∂V/∂r     =  ∂B/∂r + q · ∂c/∂r    (rho   -- splits across legs)
∂V/∂q_div =  q · ∂c/∂(q_div)      (epsilon -- equity-side only)
```

The decomposition fails for callable / credit-risky convertibles because
the call-leg Greeks must be evaluated against `V_continue` (the
convertible's own continuation value), not against `q · S` directly. In
practice the Greeks are computed numerically from the credit-aware tree
or PDE: `∂V/∂S ≈ (V(S + ΔS, t) − V(S − ΔS, t)) / (2 · ΔS)` with a small
finite-difference bump. **Source:** Hull (recent ed.) §27.4 pp.650-653.

Asymptotic Greek behavior matches the dual-floor inequality. **Source:**
DeSpiegeleer et al. (2014) §2.3 pp.50-58.

- `S → ∞`: delta `→ q`, gamma `→ 0` (deep-ITM call is linear in `S`),
  vega `→ 0` (no time value left), rho approaches the call-leg
  contribution. **Source:** DeSpiegeleer et al. (2014) §2.3 pp.50-58.
- `S → 0` with stable credit: delta `→ 0`, gamma `→ 0` (deep-OTM call
  is flat), vega `→ 0`, rho approaches the bond-leg contribution.
  **Source:** DeSpiegeleer et al. (2014) §2.3 pp.50-58.
- `S ≈ K_c` (balanced regime): all Greeks at peak magnitude. Maximum
  gamma + vega is the practitioner sweet spot for convertible arbitrage.
  **Source:** Calamos (2003) §11 pp.260-300.

Convertible **convexity profile** can be **double-signed** in stress (see
the [bond-floor card](./cb-bond-floor-investment-value.md#mathematical-reasoning)):
when issuer credit deteriorates as the share price falls, the convertible's
gamma can flip sign relative to a constant-credit pricing model. This is
the canonical "double-signed gamma" risk that convertible arbitrageurs
hedge with separate credit-default-swap protection. **Source:**
DeSpiegeleer et al. (2014) §2.4 pp.45-58; Calamos (2003) §11 pp.290-300.

## See Also

- [`cb-payoff-decomposition-bond-plus-call.md`](cb-payoff-decomposition-bond-plus-call.md) — the underlying identity the Greeks come from
- [`cb-conversion-feature-mechanics.md`](cb-conversion-feature-mechanics.md) — `q`, `K_c` parameters
- [`cb-bond-floor-investment-value.md`](cb-bond-floor-investment-value.md) — double-signed gamma context

## Escalate to Raw When

Open DeSpiegeleer §2.3 pp.40-58 for the exhaustive Greek table (delta,
gamma, vega, rho, theta, omega, lambda, vanna, volga, ...) and the
practitioner scaling conventions. **Source:** DeSpiegeleer et al. (2014)
§2.3 pp.40-58.

Open Calamos §11 pp.260-300 for the convertible-arbitrage P&L attribution
that decomposes realized return into delta, gamma, vega, theta, and
borrow-cost components. **Source:** Calamos (2003) §11 pp.260-300.

Open Hull §10.11 pp.241-242 + §27.4 pp.650-653 for the credit-aware tree
that prices the Greeks under joint embedded-option exposures. **Source:**
Hull (recent ed.) §10.11 pp.241-242; Hull (recent ed.) §27.4 pp.650-653.
