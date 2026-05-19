---
Use when: framing the swap-spread machinery — the wedge between the Treasury spot curve and the LIBOR / OIS swap curve, the credit-and-funding components that drive it, and the practitioner's relative-value trade (asset-swap spread, Z-spread, swap-spread comparison)
Primary raw source: 06_Fixed_Income_and_Credit/Wiley Finance  Fixed Income Securities  Tools for Todays Markets (University Edition) (3rd Edition) (Tuckman, Bruce(Author)) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.435-481
Supporting sources:
  - 06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf pp.10-35
  - Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.155-170
  - 06_Fixed_Income_and_Credit/Wiley Finance  Fixed Income Securities  Tools for Todays Markets (University Edition) (3rd Edition) (Tuckman, Bruce(Author)) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.551-585
Repo touchpoints:
  - .claude/knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-yield-curve-construction.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-credit-spread-machinery.md
  - .claude/knowledge/06_fixed_income_and_credit/fi-relative-value-screens.md
Out of scope: spot-rate / forward-rate / par-rate definitions (the scope of `fi-spot-par-forward-curves`, the L1 bond-pricing chapter); discount-curve bootstrap algorithm specifics (the scope of `fi-yield-curve-construction`, the practitioner curve-extensions chapter); reduced-form credit modeling (the scope of `fi-credit-spread-machinery`, the credit-modeling chapter); cross-currency basis swaps and OIS-discounting collateral mechanics (out of L1/L2 scope; route to a future specialty plan) — per the per-06 boundary-discipline rule in `_style_guide.md`, this card scopes the practitioner two-curve framework Tuckman Ch.16-17 adds on top of the single-curve treatment
Version family: Tuckman+Serrat 3e 2011 (Wiley University Edition); Brigo+Mercurio 2006 2ed; Hull (recent edition)
CFA Relevance: extension
Source Stance: primary-tuckman
deliverable-ready: true
---

# Swap Spreads and the LIBOR / OIS Swap Curve

## Intuition

A plain-vanilla interest-rate swap exchanges a fixed coupon for a floating coupon indexed to a short-term rate (historically LIBOR; increasingly SOFR / OIS post-LIBOR transition). The swap-fixed rate at each tenor defines the **swap curve**. Empirically the swap-fixed rate lies above the Treasury par-yield at the same tenor — the difference is the **swap spread**. The spread reflects a bundle of factors: bank credit risk priced into the floating leg, dealer balance-sheet capacity, scarcity of high-quality collateral, and the structural funding premium of unsecured bank borrowing relative to government collateral. **Source:** Tuckman & Serrat 3e (2011) Ch.16 pp.435-455.

```
yield (%)
   ^
   |                                       swap curve (LIBOR-fixed)
   |                                 .                      .
   |                            .                      .
   |                       .                      .
   |                  .              swap spread (bps)
   |             .
   |        .  .  .  .  .  .  .  .  .  .  .  .  .  .  .
   |   o                                      Treasury par curve
   |  o
   | o
   +-------------------------------------------------------> tenor
   2y      5y      10y      30y
   spread:  ~25     ~45      ~60     ~30
   legend:  o Treasury par   . LIBOR swap-fixed
```

## Definition

The **swap spread** at tenor `T` is `SwapFixedRate(T) − TreasuryParYield(T)`. By construction it is the differential at the par convention, not at the spot or forward level. Practitioners read the spread directly off market quotes; the spread is positive in normal markets and typically widens cyclically with credit stress. **Source:** Tuckman & Serrat 3e (2011) Ch.16 pp.435-455.

The **Z-spread** (zero-volatility spread) of a corporate or risky bond is the parallel shift to the Treasury (or swap) spot curve that equates the discounted cash flows to the observed market price — assuming no embedded options. The Z-spread differs from the swap spread because Z-spread compares a risky bond to a reference curve (chosen to be the swap curve in practitioner workflows), whereas the swap spread compares the two riskless reference curves (swap vs Treasury). **Source:** Tuckman & Serrat 3e (2011) Ch.16 pp.455-470.

The **asset-swap spread** is the spread that the swap dealer pays to the bond holder when the holder swaps the bond's fixed coupons for floating-rate receipts. It is the most operational of the spread definitions — it is a transacted price, not a model output. Z-spread and asset-swap spread differ by terms-of-trade effects (Tuckman shows the wedge is small for investment-grade bonds and large for distressed bonds). **Source:** Tuckman & Serrat 3e (2011) Ch.17 pp.457-481.

The **two-curve discounting framework** post-2008 separates the cash-flow-projection curve (LIBOR / SOFR-projected forwards) from the discount curve (OIS / collateralized rate) — the wedge between them is the funding-and-collateral premium. **Source:** Tuckman & Serrat 3e (2011) Ch.17 pp.457-481.

## Mathematical Reasoning

For a fixed-for-floating swap with notional `N`, tenor `T`, and fixed rate `K`, the par swap rate at inception (zero present value) satisfies the no-arbitrage condition `PV(fixed leg) = PV(floating leg)`. The fixed-leg PV uses the discount curve `D(t)`; the floating-leg PV simplifies because each floating coupon at reset is the period's forward rate. Substituting the par condition and solving for `K` gives the swap-fixed rate as a discount-curve-weighted average of forward rates. **Source:** Tuckman & Serrat 3e (2011) Ch.16 pp.435-455.

The swap spread `S(T) = SwapFixed(T) − TreasPar(T)` decomposes into (i) the **credit component** = bank counterparty credit risk priced into the LIBOR floating leg (post-LIBOR transition this shrinks since SOFR is overnight-collateralized), (ii) the **funding component** = dealer balance-sheet cost of warehousing the swap position, (iii) the **convenience-yield component** = Treasury premium for cash-like government collateral. The decomposition is not closed-form; Tuckman empirically attributes the 30y inverted swap-spread to a regulatory-driven funding squeeze on dealer Treasury balance sheets. **Source:** Tuckman & Serrat 3e (2011) Ch.16 pp.435-455.

The Z-spread satisfies the equation `Price = Σ CF_i · exp(−(z_i + S) · t_i)` where `z_i` is the spot rate at tenor `t_i` and `S` is the constant Z-spread. Z-spread is the single-number summary of the term-structure-aware credit-and-liquidity premium. The relationship with the par-curve swap-spread is non-trivial: a bond with a flat spot-curve risk profile has Z-spread ≈ swap-spread; bonds with steeply rising spot curves have Z-spread > swap-spread, and conversely. **Source:** Tuckman & Serrat 3e (2011) Ch.16 pp.455-470.

The two-curve framework (Tuckman Ch.17) refines the discount-curve construction developed in [`fi-yield-curve-construction.md`](./fi-yield-curve-construction.md#mathematical-reasoning): post-2008, the OIS rate (collateralized) is the right discount rate under a CSA-collateralized derivative, while LIBOR / SOFR forwards remain the right projection rate for the floating coupons. The wedge OIS − LIBOR is the FVA (funding valuation adjustment) territory and connects to [`fi-counterparty-risk-cva.md`](./fi-counterparty-risk-cva.md#mathematical-reasoning) for the dealer's funding-side accounting. **Source:** Tuckman & Serrat 3e (2011) Ch.17 pp.457-481.

The riskless-rate references developed in [`fi-spot-par-forward-curves.md`](./fi-spot-par-forward-curves.md#mathematical-reasoning) assume a single discount curve; the two-curve refinement shows that pre-2008 single-curve practice was an approximation that worked while the swap-Treasury spread was small but broke down under stress. The L2 practitioner discipline is therefore: use the swap curve as the relative-value reference for non-government bonds, but use a two-curve framework where collateral semantics differ between projection and discounting. **Source:** Tuckman & Serrat 3e (2011) Ch.17 pp.457-481.

For corporate-bond relative value (see [`fi-relative-value-screens.md`](./fi-relative-value-screens.md#mathematical-reasoning)), the bond's Z-spread vs the issuer's CDS spread is informative: the wedge between bond Z-spread and CDS spread is the **basis** = bond-implied credit risk minus CDS-implied credit risk; persistent positive bases suggest funding or liquidity friction in the cash bond market; negative bases suggest CDS over-trading. **Source:** Hull §7 pp.155-170; Brigo+Mercurio Ch.1 pp.10-35.

## See Also

- [`fi-spot-par-forward-curves.md`](fi-spot-par-forward-curves.md) — riskless single-curve baseline that two-curve discounting refines
- [`fi-yield-curve-construction.md`](fi-yield-curve-construction.md) — discount-curve bootstrap that the two-curve framework splits into projection + discount
- [`fi-credit-spread-machinery.md`](fi-credit-spread-machinery.md) — Z-spread decomposition into expected loss + risk premium under reduced-form credit
- [`fi-relative-value-screens.md`](fi-relative-value-screens.md) — bond-CDS basis as a practitioner relative-value trigger
- [`fi-counterparty-risk-cva.md`](fi-counterparty-risk-cva.md) — FVA / collateral-adjusted-discounting connection

## Escalate to Raw When

Open Tuckman & Serrat 3e Ch.16 (Swaps) and Ch.17 (Arbitrage with Financing and Two-Curve Discounting) directly when any of the criteria below applies. **Source:** Tuckman & Serrat 3e (2011) Ch.16 pp.435-455; Ch.17 pp.457-481.

- A specific swap-spread time series, decomposition
  attribution, or historical episode (e.g. an inverted
  30y swap-spread regime) requires the empirical evidence
  Tuckman provides at chapter detail.
  **Source:** Tuckman & Serrat 3e (2011)
  Ch.16 pp.435-455.
- The Z-spread vs OAS comparison is required for a bond
  with embedded options — escalate to Tuckman Ch.18
  (Fixed Income Options) and the OAS card
  [`fi-oas-and-effective-duration.md`](./fi-oas-and-effective-duration.md)
  together.
  **Source:** Tuckman & Serrat 3e (2011)
  Ch.17 pp.457-481.
- The L2-aligned multi-curve bootstrap algorithm with
  explicit OIS / SOFR / LIBOR pillars is required —
  escalate to Brigo+Mercurio and Hull for the bootstrap
  math; Tuckman provides the conceptual frame but not the
  full numerical recipe.
  **Source:** Brigo+Mercurio (2006) Ch.1 pp.10-35;
  Hull §7 pp.155-170.
- Post-LIBOR-transition jurisdiction-specific reference-
  rate mechanics (SOFR vs SONIA vs ESTR vs TONA) are
  required at desk-level detail — out of CFA L1 and L2
  scope.
  **Source:** Tuckman & Serrat 3e (2011) Ch.16 pp.435-455.
