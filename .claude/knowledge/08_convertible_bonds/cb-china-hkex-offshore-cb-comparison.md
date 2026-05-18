---
Use when: explaining the HKEX offshore listing regime for convertible securities issued by Chinese (PRC) and Hong Kong issuers — the Ch.28 Convertible Debt Securities chapter (where most offshore Chinese-issuer USD CBs are listed) and the Ch.16 Convertible Equity Securities chapter (the equity-securities convertible-securities chapter), the Exchange-approval gate, the underlying-shares-must-be-listed-or-recognised constraint, and the alteration-of-terms approval requirement; contrasted against the China-onshore CSRC/SSE/SZSE regime treated by the other cb-china-* cards
Primary raw source: 20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch28-convertible-debt.pdf pp.1-2
Supporting sources:
  - 20_Chinese_Convertible_Bonds_Research/offshore_HKEX/hkex-mb-listing-rules-ch16-convertible-equity.pdf pp.1-1
  - Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf pp.21-30
  - Convertible_Bonds/classic_books_CB_english/Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf pp.5-50
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-china-csrc-disclosure-timing.md
  - .claude/knowledge/08_convertible_bonds/cb-china-exchange-price-limit-suitability-rules.md
Out of scope: per-bond offering circular details for specific Chinese-issuer USD CB issues; secondary-market trading mechanics on HKEX (the cited rules cover listing-application + listing-document requirements, NOT secondary-market trading conventions); Hong Kong tax treatment of CB holders; GEM Listing Rules (the parallel chapter for GEM-listed convertibles); cross-border investor-access mechanisms (Bond Connect, Southbound Stock Connect)
Version family: HKEX Main Board Listing Rules Ch.16 Convertible Equity Securities (current PDF, Adobe InDesign 17.4 2024+); HKEX Ch.28 Convertible Debt Securities (current PDF); DeSpiegeleer 2014 1ed; Zubulake 1ed
CFA Relevance: extension
Source Stance: primary-hkex
topic_area: convertible_bonds
deliverable-ready: true
---

# HKEX Offshore Convertible-Securities Listing Regime

## Intuition

The HKEX Main Board Listing Rules carry two convertible-securities
chapters that govern offshore CB listings: **Chapter 28 Convertible
Debt Securities** and **Chapter 16 Convertible Equity Securities**.
Chinese (PRC) issuers raising offshore USD CB capital typically list
under Ch.28 (the convertible-debt-securities chapter) because the
instrument is structurally a debt security with an embedded equity
conversion option; Ch.16 covers convertible securities classified
under the equity-securities listing regime (a narrower category where
the convertible is treated as a class of equity securities rather
than a debt instrument). Both chapters share a common structural
template: (a) **Exchange approval gate** — all convertible securities
must be approved by the HKEX before issue, and the Exchange should
be consulted at the earliest opportunity; (b) **underlying-shares-
must-be-listed-or-recognised constraint** — the convertibles may be
listed only if the underlying shares are (or will become at the same
time) a listed class or are listed/dealt on another regulated stock
market recognised by the Exchange; (c) **alteration-of-terms
approval** — any alterations after issue must be approved by the
Exchange except where the alterations take effect automatically
under the existing terms. **Source:** HKEX Ch.28 §28.01-§28.05 pp.1-2;
HKEX Ch.16 §16.01-§16.04 pp.1-1.

```
   HKEX offshore-CB listing regime vs China-onshore CSRC regime
   ------------------------------------------------------------

   +---------------------------------------+   +---------------------------------------+
   |  HKEX Main Board (THIS CARD)          |   |  China onshore (SSE / SZSE / CSRC)    |
   |                                       |   |                                       |
   |  - Exchange-approval gate per issue   |   |  - CSRC approval + SSE/SZSE listing   |
   |    (Ch.28 §28.01 / Ch.16 §16.01)      |   |    (see cb-china-csrc-disclosure-     |
   |                                       |   |     timing.md for disclosure cadence) |
   |  - Underlying-shares must be listed   |   |  - Underlying-shares must be listed   |
   |    or recognised foreign-market-      |   |    on SSE/SZSE (no foreign-market     |
   |    listed (Ch.28 §28.03 / Ch.16 §16.02|   |    recognition path for onshore CB)   |
   |    open Exchange-discretion clause)   |   |                                       |
   |                                       |   |                                       |
   |  - Alteration-of-terms requires       |   |  - Alteration-of-terms requires       |
   |    Exchange approval (Ch.28 §28.05    |   |    shareholder + CSRC approval per    |
   |    / Ch.16 §16.03)                    |   |    prospectus + 下修 voting rules     |
   |                                       |   |                                       |
   |  - Convertible-debt requirements      |   |  - Trading rules + suitability /      |
   |    comply with both debt-securities   |   |    risk-disclosure / algo-trading     |
   |    AND underlying-equity rules        |   |    framework (see cb-china-exchange-  |
   |    (Ch.28 §28.02 conflict rule:       |   |    price-limit-suitability-rules.md)  |
   |    equity rules prevail)              |   |                                       |
   +---------------------------------------+   +---------------------------------------+
```

**Source:** HKEX Ch.28 §28.01-§28.05 pp.1-2; HKEX Ch.16 §16.01-§16.04
pp.1-1.

## Definition

The HKEX offshore-CB listing regime decomposes into three
rule-layer components shared between Ch.28 and Ch.16. **Source:**
HKEX Ch.28 §28.01-§28.05 pp.1-2; HKEX Ch.16 §16.01-§16.04 pp.1-1.

- **Exchange-approval gate**: every convertible-securities issue
  must be approved by the HKEX prior to issue. Ch.28 §28.01
  carves out an exception for "convertible debt issues to
  professional investors only" — those issues are not subject
  to this chapter. Ch.16 §16.01 has no such carve-out. The
  Exchange should be consulted at the earliest opportunity as
  to the listing-requirements that will apply.
  **Source:** HKEX Ch.28 §28.01 pp.1; HKEX Ch.16 §16.01 pp.1.
- **Underlying-shares-listed-or-recognised constraint**:
  convertible securities may be listed only if the underlying
  shares are (or will become at the same time) (1) a class of
  listed shares or (2) a class of shares listed or dealt in on
  another regulated, regularly operating, open stock market
  recognised by the Exchange. The Exchange retains discretion
  to list convertibles in other circumstances if it is satisfied
  that holders have the necessary information available to form
  an opinion concerning the value of the underlying shares.
  Ch.28 §28.03 adds a Hong-Kong-specific carve-out for "State"
  or "Supranational" issuers (the discretion rule does not apply
  to their convertible-debt issues).
  **Source:** HKEX Ch.28 §28.03 pp.1; HKEX Ch.16 §16.02 pp.1.
- **Alteration-of-terms approval requirement**: any alterations
  in the terms of convertible securities after issue must be
  approved by the Exchange, except where the alterations take
  effect automatically under the existing terms of the
  convertible securities. This contrasts with the China-onshore
  下修 mechanism (see [cb-china-downward-conversion](./cb-china-downward-conversion.md))
  which is governed by shareholder vote per the prospectus
  rather than by exchange approval. **Source:** HKEX Ch.28
  §28.05 pp.2; HKEX Ch.16 §16.03 pp.1.

The Ch.28-specific **debt-vs-equity conflict rule** is the
structural feature that distinguishes convertible-debt-securities
treatment from convertible-equity-securities treatment. Ch.28
§28.02 requires convertible-debt-securities to comply BOTH with
the debt-securities-listing requirements AND with the
underlying-equity-securities requirements; in the event of
conflict or inconsistency between the two, the equity-securities
requirements prevail. This conflict-resolution rule does NOT
appear in Ch.16 (which treats convertibles uniformly within the
equity-securities regime). **Source:** HKEX Ch.28 §28.02 pp.1.

Ch.16 §16.04 + Ch.28's equivalent listing-document requirements
also reference additional listing-document content rules in
Appendices D1A and D1B (Ch.16 §16.04 explicitly names "paragraph
19 of Appendix D1A and paragraph 21 of Appendix D1B"). These
appendices are NOT cited by this card directly because they live
in separate HKEX rulebook PDFs; the listing-document content
rules are an Out-of-Scope item for this card. **Source:** HKEX
Ch.16 §16.04 pp.1.

## Mathematical Reasoning

The HKEX offshore-CB listing regime does not introduce new pricing
or valuation math. Its content is structural rule-layer
specification of the listing-approval and listing-document
process. The structural distinction between Ch.16 (convertible
equity securities) and Ch.28 (convertible debt securities) maps to
the cross-jurisdictional convertible-securities classification
treated in the international literature. **Source:** HKEX Ch.28
§28.01-§28.05 pp.1-2; HKEX Ch.16 §16.01-§16.04 pp.1-1;
DeSpiegeleer et al. (2014) §1 pp.21-30 (international
convertible-securities classification framework).

```
   HKEX convertible-securities classification gate (Ch.16 vs Ch.28)

   Issuer brings a convertible-securities proposal
                       |
                       v
        +--------------+--------------+
        |                             |
        v                             v
   Is the instrument a              Is the instrument a
   class of equity securities       debt security with an
   convertible into other           embedded equity-conversion
   equity securities?               option?
        |                             |
        v                             v
   Ch.16 Convertible                Ch.28 Convertible
   Equity Securities                Debt Securities
   §16.01-§16.04                    §28.01-§28.05
        |                             |
        v                             v
   Equity-securities                Comply with BOTH debt-securities
   regime applies                   AND underlying-equity-securities
                                    requirements; equity-securities
                                    requirements prevail in conflict
                                    (§28.02 conflict rule)
```

**Source:** HKEX Ch.28 §28.02 pp.1 (conflict rule); HKEX Ch.16
§16.01 pp.1 (Ch.16 scope statement); HKEX Ch.28 §28.01 pp.1
(Ch.28 scope + professional-investor carve-out).

The **comparison with China-onshore CSRC regime** distinguishes
HKEX's exchange-approval framework from the CSRC + SSE/SZSE +
shareholder-vote framework that governs onshore CB issuance and
alteration. The onshore regime requires CSRC pre-issuance approval
(see [cb-china-csrc-disclosure-timing](./cb-china-csrc-disclosure-timing.md))
plus the shareholder-vote-supermajority requirement for prospectus
clause alterations (see [cb-china-downward-conversion](./cb-china-downward-conversion.md));
the HKEX regime relies on Exchange-approval at issuance and for
alterations, with no equivalent shareholder-vote-supermajority
requirement at the rule-layer level. The offshore-Chinese-issuer
USD CB market therefore typically lists under HKEX Ch.28 with the
Exchange-approval mechanism as the governing alteration-control
device. **Source:** HKEX Ch.28 §28.01 + §28.05 pp.1-2; HKEX Ch.16
§16.01 + §16.03 pp.1.

The **international convertible-securities classification context**
(Supporting only — NOT an HKEX-specific claim): DeSpiegeleer et al.
(2014) §1 pp.21-30 treats convertible securities as a single
asset class with two structural subclassifications by issuance
form — debt-form convertibles (the dominant form internationally)
and equity-form convertibles (a smaller share). Zubulake (worldwide
overview) confirms this cross-jurisdictional pattern: most
sovereign and corporate convertible issuance uses the debt-form
treatment which HKEX Ch.28 implements. **Source:** DeSpiegeleer et
al. (2014) §1 pp.21-30; Zubulake §1-§3 pp.5-50.

Asymptotic / regime behaviour of the HKEX listing framework
follows four patterns. Standard-listing regime: the convertible-
securities issue goes through the Ch.16 / Ch.28 approval process;
the underlying shares are either listed on HKEX Main Board OR
on a recognised foreign market; alterations require Exchange
approval. Professional-investor-only regime (Ch.28 §28.01
carve-out): the convertible-debt issue is not subject to Ch.28;
alternate professional-investor listing rules apply instead
(out of scope for this card). Exchange-discretion regime: the
underlying shares are not listed on HKEX or a recognised foreign
market, but the Exchange exercises its discretion to list the
convertibles on the basis that holders have sufficient information
to value the underlying. State / Supranational regime (Ch.28
§28.03 + §28.04 carve-outs): sovereign or supranational issuers
are exempted from the underlying-listed-or-recognised constraint.
**Source:** HKEX Ch.28 §28.01-§28.05 pp.1-2; HKEX Ch.16
§16.01-§16.04 pp.1-1.

## See Also

- [`cb-china-trading-mechanics.md`](cb-china-trading-mechanics.md) — base China-onshore CB trading mechanics that contrasts against the HKEX offshore listing regime treated in this card
- [`cb-china-csrc-disclosure-timing.md`](cb-china-csrc-disclosure-timing.md) — China-onshore CSRC disclosure / listing-approval regime that contrasts against the HKEX Exchange-approval gate
- [`cb-china-exchange-price-limit-suitability-rules.md`](cb-china-exchange-price-limit-suitability-rules.md) — China-onshore SSE/SZSE exchange-rulebook layer that contrasts against the HKEX listing regime

## Escalate to Raw When

Open HKEX Main Board Listing Rules Ch.28 Convertible Debt
Securities pp.1-2 directly for the HKEX-side convertible-debt
listing-approval and alteration-of-terms framework: §28.01
Exchange-approval gate + professional-investor carve-out; §28.02
debt-vs-equity conflict rule; §28.03 underlying-equity-securities-
listed-or-recognised constraint with State / Supranational carve-
out; §28.04 non-equity-property listing discretion; §28.05
alteration-of-terms approval. Open HKEX Ch.16 Convertible Equity
Securities pp.1-1 for the parallel equity-securities-regime
treatment: §16.01-§16.04 Exchange-approval gate + underlying-
shares constraint + alteration-of-terms approval + listing-
document content cross-references (Appendix D1A paragraph 19 +
Appendix D1B paragraph 21). Open DeSpiegeleer et al. (2014) §1
pp.21-30 for the international convertible-securities
classification framework (debt-form vs equity-form). Open
Zubulake §1-§3 pp.5-50 for cross-jurisdictional convertible-
securities issuance patterns including the dominant debt-form
treatment. **Source:** HKEX Ch.28 pp.1-2; HKEX Ch.16 pp.1-1;
DeSpiegeleer et al. (2014) §1 pp.21-30; Zubulake §1-§3 pp.5-50.
