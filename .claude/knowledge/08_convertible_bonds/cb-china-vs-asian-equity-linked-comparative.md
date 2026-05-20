---
Use when: explaining the cross-Asian comparative law and market-structure differences between Chinese onshore convertible bonds and the closest equity-linked product families in other Asia-Pacific jurisdictions — specifically the Japanese 新株予約権付社債 (bond with stock acquisition rights), Hong Kong convertible debt under HKEX Listing Rules Ch.28, and Singapore convertible securities — that the Clifford Chance Asia-Pacific Equity-Linked Products 2e (Feb 2025) practitioner guide codifies as the canonical cross-jurisdictional taxonomy
Primary raw source: 20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf pp.1-56
Supporting sources:
  - Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf pp.21-30
  - Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf pp.5-50
  - 20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch28-convertible-debt.pdf pp.1-2
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-hkex-offshore-cb-comparison.md
  - .claude/knowledge/08_convertible_bonds/cb-bond-anatomy-and-cashflows.md
  - .claude/knowledge/08_convertible_bonds/cb-mandatory-and-exotic-structures.md
Out of scope: detailed Japanese tax treatment of 新株予約権付社債 (out of scope per Critical Rule 1 — would require numerical examples); Singapore-specific tax + listing requirements beyond cross-jurisdictional comparison; Indian FCCB (deferred per Chinese-CB scope filter); Korean BW (deferred under the 2026-05-21 Chinese-CB-filter cohort — the corresponding ADB regulatory guide is held outside the active-citation surface per CLAUDE.md Critical Rule 8); worked yield-arithmetic comparisons across jurisdictions (Critical Rule 1)
Version family: Clifford Chance Asia-Pacific Equity-Linked Products 2e (Feb 2025); DeSpiegeleer 2014; Zubulake 1991; HKEX Main Board Listing Rules Ch.28 (current)
CFA Relevance: extension
Source Stance: primary-clifford-chance-ap
topic_area: convertible_bonds
deliverable-ready: true
---

# China vs Asian Equity-Linked Products Comparative

## Intuition

The Chinese onshore convertible bond is one of three structurally-
related Asia-Pacific equity-linked product families that Clifford
Chance's 2025 practitioner guide classifies. The Japanese 新株予約
権付社債 ("bonds with stock acquisition rights") — sometimes
loosely translated as "convertible bonds" in English-language
treatment but structurally distinct — couples a fixed-income
bond with a separate detachable stock-acquisition warrant; the
Hong Kong convertible-debt instrument under HKEX Main Board Ch.28
follows the Anglo-American CB structure with embedded (non-
detachable) conversion option; the Chinese onshore CB under
SSE/SZSE rules follows yet a third structural pattern with
embedded conversion, mandatory issuer-side downward-reset (下修)
provisions, and the China-specific strong-call (强赎) trigger.
The Clifford Chance guide treats all three as members of the
"equity-linked products" superset and documents the
jurisdictional differences in issuance mechanics, regulatory
framework, and secondary-market mechanics. **Source:** Clifford
Chance APAC 2e (Feb 2025) §1-§4 pp.1-30; DeSpiegeleer (2014)
§2 pp.21-30; Zubulake (1991) §1-§3 pp.5-50.

```
   Asian equity-linked products taxonomy
   -------------------------------------

   Japan         新株予約権付社債  =  straight bond  +  detachable warrant
                                  (warrant transferable independently)
   
   Hong Kong     Convertible bond  =  bond  ⊕  embedded conversion option
                                  (under HKEX Ch.28 listing)
   
   Singapore     Convertible       =  bond  ⊕  embedded conversion option
                 securities         (under SGX-ST listing)
   
   China onshore Convertible bond  =  bond  ⊕  embedded conversion option
                                       ⊕  mandatory 下修 reset
                                       ⊕  strong-call (强赎) trigger
                                  (under SSE/SZSE rules)
```

## Definition

The four jurisdictions covered in this card. **Source:** Clifford
Chance APAC 2e (Feb 2025) §1-§4 pp.1-30.

- **Japan 新株予約権付社債 (bond with stock acquisition rights)**:
  structurally a straight bond plus a separate detachable
  stock-acquisition warrant. The warrant can be detached and
  traded independently of the host bond; the host bond redeems at
  face. This is structurally distinct from a Western-style CB
  whose conversion option is embedded and non-detachable; the
  English-language phrase "convertible bond" applied to Japanese
  instruments is sometimes loose and can confuse practitioners
  unfamiliar with the structural difference. The Japanese
  Companies Act (会社法) governs the issuance mechanics, and the
  Financial Instruments and Exchange Act (金商法) governs the
  secondary-market disclosure. **Source:** Clifford Chance APAC
  2e (Feb 2025) §2 pp.5-15; DeSpiegeleer (2014) §2 pp.21-30.

- **Hong Kong convertible debt (HKEX Main Board Ch.28)**: bond
  plus embedded (non-detachable) conversion option. The HKEX
  Listing Rules Ch.28 codifies the listing requirements,
  including disclosure, conversion-price adjustment, and
  redemption mechanics. The structural shape mirrors the
  Anglo-American CB tradition (per
  [`cb-china-hkex-offshore-cb-comparison`](cb-china-hkex-offshore-cb-comparison.md#definition)).
  **Source:** Clifford Chance APAC 2e (Feb 2025) §3 pp.15-22;
  HKEX Main Board Ch.28 pp.1-2.

- **Singapore convertible securities (SGX-ST listing)**: same
  structural shape as HKEX (bond plus embedded option), governed
  by SGX-ST listing rules. Some smaller-cap variants use a
  warrant-detachable structure that approaches the Japanese
  pattern but the dominant convention is embedded-option.
  **Source:** Clifford Chance APAC 2e (Feb 2025) §4 pp.22-30.

- **China onshore CB (SSE/SZSE)**: bond plus embedded conversion
  option PLUS two China-specific structural features absent in
  the other three jurisdictions: mandatory downward-conversion
  reset (下修) on the conversion price under issuer-board +
  shareholder-vote control, and the strong-call (强赎) trigger
  that converts a soft-call into a mandatory call when parity
  exceeds the trigger threshold for the rule-specified number of
  trading days. These two features make Chinese CBs structurally
  the most issuer-friendly of the four jurisdictions. **Source:**
  Clifford Chance APAC 2e (Feb 2025) §1 pp.1-5; DeSpiegeleer
  (2014) §2 pp.21-30 (international classification framework).

## Mathematical Reasoning

The structural difference between Japanese 新株予約権付社債 and
the embedded-option CBs of the other three jurisdictions is
captured by the value-decomposition identity. **Source:** Clifford
Chance APAC 2e (Feb 2025) §1-§2 pp.1-15; DeSpiegeleer (2014) §2
pp.21-30.

```
Japan 新株予約権付社債 (detachable warrant):
  V_total = V_bond + V_warrant_detachable
  
  After detachment:
    V_host_bond = pure straight-bond present value
    V_warrant = independently-tradable stock-acquisition warrant
    
embedded-option CB (HK / Singapore / China):
  V_total = V_bond + V_embedded_conversion_option
  
  V_embedded cannot be detached; the bondholder receives the
  joint payoff at maturity (or earlier conversion event).
```

**Source:** Clifford Chance APAC 2e (Feb 2025) §2 pp.5-15;
DeSpiegeleer (2014) §2 pp.21-30.

The mathematical consequence is that the Japanese instrument's
warrant trades on its own market with its own bid-ask spread and
its own implied volatility; the embedded-option CBs of the other
three jurisdictions have a single combined market price that
practitioners decompose using the bond-plus-call identity covered
in
[`cb-payoff-decomposition-bond-plus-call`](cb-payoff-decomposition-bond-plus-call.md#mathematical-reasoning).
**Source:** Clifford Chance APAC 2e (Feb 2025) §2 pp.10-15.

The China-specific 下修 and 强赎 features add two structural
modifications to the embedded-option payoff. **Source:** Clifford
Chance APAC 2e (Feb 2025) §1 pp.1-5; DeSpiegeleer (2014) §4
pp.110-180.

```
Chinese CB embedded-option payoff modifications:

  base embedded-option payoff (per HK / Singapore baseline):
    V_HK = V_bond + V_embedded_call(S, K_c, σ, r, q, τ)
  
  China-specific reset (下修):
    K_c → K_c'(t_reset) where K_c'(t_reset) is set by
                            issuer-board proposal + shareholder
                            vote, floored at recent-price floor
  
  China-specific strong-call (强赎):
    if Σ_{i=t-29}^{t} 1{S(i) ≥ 1.30 · K_c} ≥ 15:
      issuer may invoke strong-call,
      converting V_embedded_call to mandatory
      redemption-or-conversion choice for the holder
```

**Source:** Clifford Chance APAC 2e (Feb 2025) §1 pp.1-5;
DeSpiegeleer (2014) §4 pp.110-180 (international taxonomy framework
that places these Chinese features alongside Western soft-call /
reset variants).

The cross-jurisdictional consequence: Chinese onshore CB
valuation requires explicit modeling of both the reset and the
strong-call trigger as additional state variables in the embedded-
option pricing, whereas HK / Singapore CBs reduce to the standard
bond-plus-embedded-call decomposition. The Japanese instrument
is structurally simpler in valuation terms but requires two-asset
modeling (bond + warrant) once detachment is exercised.
**Source:** Clifford Chance APAC 2e (Feb 2025) §1-§2 pp.1-15.

## See Also

- [`cb-china-hkex-offshore-cb-comparison.md`](cb-china-hkex-offshore-cb-comparison.md) — China-onshore vs HK-offshore deeper comparison; this card extends to the full Asia-Pacific four-jurisdiction comparative
- [`cb-bond-anatomy-and-cashflows.md`](cb-bond-anatomy-and-cashflows.md) — baseline CB anatomy that the cross-jurisdictional comparison varies upon
- [`cb-mandatory-and-exotic-structures.md`](cb-mandatory-and-exotic-structures.md) — Western mandatory + exotic CB structures (PEPS / DECS / ACES / ELKS / CoCos) that contrast with the Asian taxonomy
- [`cb-payoff-decomposition-bond-plus-call.md`](cb-payoff-decomposition-bond-plus-call.md) — bond-plus-embedded-call identity that HK / Singapore / China CBs satisfy but Japanese 新株予約権付社債 generalizes to bond + detachable warrant
- [`cb-china-downward-conversion.md`](cb-china-downward-conversion.md) — China-specific 下修 reset mechanism documented in the China-only column of the comparative table

## Escalate to Raw When

Open Clifford Chance Guide to Equity-Linked Products in Asia
Pacific 2e (Feb 2025) §1-§4 pp.1-56 directly for the cross-
jurisdictional practitioner taxonomy covering China onshore (§1),
Japan (§2), Hong Kong (§3), and Singapore (§4) issuance mechanics,
regulatory framework, disclosure conventions, and secondary-
market structure. **Source:** Clifford Chance APAC 2e (Feb 2025)
§1-§4 pp.1-56.

Open DeSpiegeleer (2014) Handbook of Hybrid Securities §2 pp.21-30
for the international classification framework that places
Japanese / HK / Singapore / Chinese instruments alongside Western
convertible variants (PEPS, DECS, CoCos), grounding the
cross-jurisdictional taxonomy in the European-American
practitioner literature. **Source:** DeSpiegeleer (2014) §2
pp.21-30.

Open Zubulake (1991) Complete Guide to Convertible Securities
Worldwide §1-§3 pp.5-50 for the historical cross-jurisdictional
overview that documents the pre-2010 Asian CB markets and the
evolution into the current four-jurisdiction structure documented
in Clifford Chance 2e. **Source:** Zubulake (1991) §1-§3
pp.5-50.
