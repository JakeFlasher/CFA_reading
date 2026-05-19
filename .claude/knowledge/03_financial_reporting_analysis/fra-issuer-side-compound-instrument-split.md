---
Use when: framing the issuer-side accounting recognition of a convertible bond at issuance — when a single instrument carries both a debt obligation and an embedded equity conversion right, IAS 32 mandates separation into a liability component and an equity component recorded in distinct accounts on day one; the analyst's read of how issue proceeds get bifurcated and why the equity component carries no subsequent fair-value remeasurement
Primary raw source: 03_Financial_Reporting_Analysis/Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf pp.1253-1255
Supporting sources:
  - CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.3/pp.435-488
  - 03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf pp.292-341
Repo touchpoints:
  - .claude/knowledge/03_financial_reporting_analysis/fra-non-current-liabilities.md
  - .claude/knowledge/03_financial_reporting_analysis/fra-ifrs-vs-us-gaap-framework.md
  - .claude/knowledge/03_financial_reporting_analysis/fra-balance-sheet-foundations.md
  - .claude/knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md
  - .claude/knowledge/08_convertible_bonds/cb-credit-vs-equity-decomposition.md
  - .claude/knowledge/08_convertible_bonds/cb-issuer-motives.md
Out of scope: holder-side convertible-bond accounting under IFRS 9 (Kieso Ch.17; out of v16 scope); issuer's economic decision to issue convertibles (capital-structure optimization → future-04); investor-side payoff valuation (existing-08 cb-bond-floor-investment-value); trading arbitrage (existing-08 cb-arbitrage-strategy); regulatory capital ratio treatment (11_risk_management); EPS dilution computation (existing-05 eq-share-count-and-per-share-effects); embedded-derivative fair-value-tracking arithmetic (IFRS 9 FVTPL; Kieso Ch.16 does not anchor; deferred to a future repair round with a direct IFRS 9 anchor); US GAAP convertible-bond accounting (ASC 470-20)
Version family: Kieso IFRS 4e 2020
CFA Relevance: extension
Source Stance: primary-kieso
deliverable-ready: true
---

# Issuer-Side Compound-Instrument Split (IAS 32)

## Intuition

A convertible bond issued by a corporation is two things at once:
a contractual obligation to pay coupons and principal in cash
(the debt leg) AND the holder's right to convert into a fixed
number of the issuer's ordinary shares (the equity leg). IAS 32
treats this dual nature as definitional: a convertible bond is
a compound financial instrument, and the issuer must split the
issue proceeds into a liability component and an equity
component on day one. The split is mandatory, not elective.
**Source:** Kieso (2020) Ch.16 pp.1253-1255.

The intuition behind the split is that the cash received at
issuance bundles two distinct rights the issuer has sold: a
debt-service obligation (which would, alone, command some
market price) and a conversion option (which would, alone,
command a separate market price). Accounting rules require
both rights to be visible on the balance sheet so that
downstream analyses — leverage ratios, interest-coverage
measurement, share-dilution exposure — can read each leg
separately. **Source:** Kieso (2020) Ch.16 pp.1253-1255.

```
+--------------------------------------------------+
|  Single instrument carries dual nature           |
+--------------------------------------------------+
|                                                  |
|  Convertible Bond  =  Debt obligation  +         |
|                       Conversion right           |
|                                                  |
|  IAS 32 mandate:                                 |
|     Issue proceeds P split between               |
|       Liability (Bonds Payable) AND              |
|       Equity (Share Premium — Conversion Equity) |
|                                                  |
|  The split is mandatory; entire-debt or          |
|  entire-equity classification is prohibited.     |
+--------------------------------------------------+
```

**Source:** Kieso (2020) Ch.16 pp.1253-1255.

## Definition

A compound financial instrument under IAS 32 is a single
non-derivative instrument that contains both a liability
component and an equity component from the issuer's
perspective. A convertible bond is the canonical example:
the contractual cash-flow obligation (coupons + principal)
is the liability component; the holder's right to convert
into a fixed number of ordinary shares is the equity
component. IFRS requires issuers to separate the two and
record them in distinct accounts. **Source:** Kieso (2020)
Ch.16 pp.1253-1255.

The procedure is the "with-and-without" method. IFRS
prescribes valuing the liability first and deriving the
equity as the residual; the reverse is prohibited because
equity is itself defined as a residual interest (assets
minus liabilities). **Source:** Kieso (2020) Ch.16 pp.1253-1255.

Step 1 — identify total fair value at issuance: this is
the proceeds `P`. **Source:** Kieso (2020) Ch.16 pp.1254.

Step 2 — compute the liability component `L_0` as the PV
of all contractual cash flows discounted at the market
rate `r_market` for a comparable non-convertible bond.
**Source:** Kieso (2020) Ch.16 pp.1254.

Step 3 — compute the equity component `E_0` as the
residual `E_0 = P − L_0`. **Source:** Kieso (2020) Ch.16 pp.1254.

The journal entry on the issuance date debits Cash for the
proceeds and credits two distinct accounts: Bonds Payable
for the liability component, and Share Premium — Conversion
Equity for the residual equity component. **Source:** Kieso
(2020) Ch.16 pp.1254-1255.

```
<!-- primitive: cb-split-t-account source: _diagram_primitives.md -->

       Convertible Bond Issuance (issuer-side, IAS 32 split)

          +--------------------------+
   Cash   |  Issue Proceeds  =  P    |    (single inflow)
   (Dr.)  +--------------------------+
                       |
            split mandated by IAS 32.31
                       |
              +--------+--------+
              v                 v
   +----------------------+  +-------------------------+
   |  LIABILITY (Cr.)     |  |  EQUITY (Cr.)           |
   |  L_0 = PV(coupons +  |  |  E_0 = P - L_0          |
   |          face;       |  |  (residual; no          |
   |          r_market)   |  |   subsequent FV re-     |
   |  r_market = yield    |  |   measurement under     |
   |  on comparable non-  |  |   IAS 32.32)            |
   |  convertible bond    |  |                         |
   +----------------------+  +-------------------------+
              |                       (parked in Share
              |                        Premium - Conversion Equity)
              v
       subsequent measurement at amortized cost using
       effective-interest method (extends the t-account
       primitive's general amortized-cost convention)

  Identity (issuance): P = L_0 + E_0
  Asymmetry: L_0 is re-measured (amortization to face);
             E_0 stays at carrying value through life.
```

**Source:** Kieso (2020) Ch.16 pp.1254-1255.

## Mathematical Reasoning

The IAS 32 split produces a small set of identities the
analyst should keep in head when reading a convertible
issuer's balance sheet. **Source:** Kieso (2020) Ch.16 pp.1254.

```
+--------------------------------------------------------+
|  IAS 32 compound-instrument identities                 |
+--------------------------------------------------------+
|                                                        |
|  At the issuance date:                                 |
|     P     =  L_naught  +  E_naught                     |
|     L_naught  =  PV( coupons + face ; r_market )       |
|     E_naught  =  P  minus  L_naught                    |
|                                                        |
|  Through life:                                         |
|     L_t   amortizes toward Face by effective-interest  |
|              (climbs each period in discount case;     |
|               falls each period in premium case)       |
|     E_t   =  E_naught  (constant; no FV remeasurement) |
|                                                        |
|  At settlement (at-maturity paths 1 + 2):              |
|     Liability is derecognized at L_T = Face            |
|     (amortization has fully converged L_0 -> Face)     |
|  At settlement (pre-maturity paths 3 + 4 + induced):   |
|     Liability is derecognized at current L_t           |
|     (unamortized gap Face - L_t simply ceases; gap is  |
|      a discount when L_t < Face, a premium when L_t    |
|      > Face)                                           |
|  Equity component is reclassified within equity        |
|  (no FV remeasurement at any settlement event)         |
+--------------------------------------------------------+
```

**Source:** Kieso (2020) Ch.16 pp.1253-1257.

The settlement mechanics that consume the running `L_t`
input are documented in
[`fra-conversion-extinguishment-accounting`](./fra-conversion-extinguishment-accounting.md).
**Source:** Kieso (2020) Ch.16 pp.1255-1258.

The dynamic structure — `L_t` moves toward Face (climbing
in the common discount-issuance case, falling in the mirror
premium-issuance case), `E_t` stays constant — is what
distinguishes the IAS 32 treatment from a naive
"split-it-once-and-leave-everything-alone" approach AND
from a derivatives-pricing "mark-everything-to-market"
approach. The analyst's leverage ratio at any point should
use the current `L_t`, not face value (overstates leverage)
and not the original `L_0` (understates leverage mid-life).
**Source:** Kieso (2020) Ch.16 pp.1253-1256.

The fixed-for-fixed criterion is the implicit prerequisite
for the equity-classification of the conversion right: the
holder receives a FIXED number of ordinary shares for a
FIXED cash amount. If either side is variable (variable
conversion ratio, variable principal, contingent-adjusting
features), the conversion feature is reclassified as an
embedded derivative under IFRS 9 and must be bifurcated
from the host bond and measured at fair value through
profit or loss. The Kieso Ch.16 compound-instrument
anchor recognises this boundary but does not develop the
IFRS 9 reclassification mechanics; the IAS-32-vs-IFRS-9
classification boundary, the diagnostic questions, and the
income-statement-volatility consequences of the
alternative classification are out of the current scope
and remain deferred to a future repair round with a
direct IFRS 9 source anchor. The detailed period-by-period
fair-value-tracking arithmetic of the reclassified embedded
derivative requires Black-Scholes / binomial-lattice
machinery beyond the Kieso Ch.16 anchor.
**Source:** Kieso (2020) Ch.16 pp.1253-1255.

The income-statement consequence over the bond's full life:
total reported interest expense EXCEEDS total cash coupon
by exactly the amortized discount `Face − L_0` (which equals
the equity component `E_0` only at par issuance P = Face;
under general issuance E_0 = P − L_0 is distinct from
Face − L_0). The accounting captures the economic cost of
accreting the bond-side carrying amount from L_0 to Face,
spreading it across the bond's life via the amortization
trajectory rather than recognizing it on day one. **Source:**
Kieso (2020) Ch.16 pp.1254-1256.

## See Also

- [`fra-non-current-liabilities`](./fra-non-current-liabilities.md) — general bond-issuance recognition and effective-interest amortization context; the compound-instrument liability leg inherits this amortization mechanic
- [`fra-effective-interest-amortization-bond-side`](./fra-effective-interest-amortization-bond-side.md) — specialized companion card on the liability-component's amortization trajectory and effective-interest formula in the compound-instrument context
- [`fra-conversion-extinguishment-accounting`](./fra-conversion-extinguishment-accounting.md) — derecognition mechanics on the four settlement paths plus induced conversions
- [`fra-ifrs-vs-us-gaap-framework`](./fra-ifrs-vs-us-gaap-framework.md) — broader IFRS-vs-US-GAAP context; US GAAP ASC 470-20 historically did NOT bifurcate convertibles at issuance
- [`cb-bond-anatomy-and-cashflows`](../08_convertible_bonds/cb-bond-anatomy-and-cashflows.md) — investor / pricing perspective on the same instrument
- [`cb-credit-vs-equity-decomposition`](../08_convertible_bonds/cb-credit-vs-equity-decomposition.md) — investor-side decomposition mirroring the issuer-side IAS 32 split
- [`cb-issuer-motives`](../08_convertible_bonds/cb-issuer-motives.md) — issuer-motivation perspective on why corporations issue convertibles

## Escalate to Raw When

Open Kieso Ch.16 (pp.1255-1260) directly when any of the
criteria below applies. **Source:** Kieso (2020) Ch.16 pp.1253-1256.

- the issuer's instrument fails the fixed-for-fixed
  criterion (variable conversion ratio, variable principal,
  contingent-adjusting features), requiring embedded-
  derivative bifurcation under IFRS 9 instead of IAS 32
  compound-instrument split. **Source:** Kieso (2020) Ch.16 pp.1253-1255.
- the analyst needs the worked Roche Group numerical
  example for cross-check of the with-and-without method
  arithmetic. **Source:** Kieso (2020) Ch.16 pp.1254-1255.
- the issuer has a multi-currency or convertible-with-
  embedded-FX-option structure that the current scope
  defers — Kieso Ch.16 introduces the basic IAS 32
  treatment, more specialized currency-translation
  interactions sit outside this card. **Source:** Kieso
  (2020) Ch.16 pp.1253-1256.
- the issuer's transaction-cost allocation across liability
  and equity components materially affects reported
  amortization (the with-and-without allocation
  proportion applies). **Source:** Kieso (2020) Ch.16 pp.1253-1256; cross-reference IAS 32 paragraph 28.
