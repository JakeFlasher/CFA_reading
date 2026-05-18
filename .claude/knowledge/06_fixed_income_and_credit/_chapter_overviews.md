<!-- CHAPTER_OVERVIEW_MAP_V1
{
  "schema_version": 1,
  "subcorpus": "06_fixed_income_and_credit",
  "chapters": [
    {
      "n": 1,
      "title": "Bond Anatomy and Yield Mathematics",
      "cards": [
        "fi-bond-anatomy-and-cashflows",
        "fi-yield-and-price-mechanics",
        "fi-spot-par-forward-curves",
        "fi-duration-and-convexity",
        "fi-term-structure-theories"
      ]
    },
    {
      "n": 2,
      "title": "Embedded Options and Floating-Rate Notes",
      "cards": [
        "fi-callable-and-putable-bonds",
        "fi-floaters-and-reset-mechanics"
      ]
    },
    {
      "n": 3,
      "title": "Rate Models",
      "cards": [
        "fi-short-rate-models",
        "fi-hjm-forward-rate-framework"
      ]
    },
    {
      "n": 4,
      "title": "Credit Risk and Default Modeling",
      "cards": [
        "fi-credit-risk-fundamentals",
        "fi-credit-spread-machinery",
        "fi-default-models-and-recovery",
        "fi-chinese-cb-recovery"
      ]
    },
    {
      "n": 5,
      "title": "Securitization",
      "cards": [
        "fi-securitization-fundamentals",
        "fi-prepayment-risk-intuition"
      ]
    },
    {
      "n": 6,
      "title": "Curve Risk and Practitioner Extensions",
      "cards": [
        "fi-key-rate-and-partial-duration",
        "fi-yield-curve-construction",
        "fi-oas-and-effective-duration"
      ]
    },
    {
      "n": 7,
      "title": "Credit Derivatives and Counterparty Risk",
      "cards": [
        "fi-cds-basics",
        "fi-counterparty-risk-cva",
        "fi-collateralization-and-csa"
      ]
    },
    {
      "n": 8,
      "title": "Market Structure and Relative Value",
      "cards": [
        "fi-cash-bond-liquidity",
        "fi-relative-value-screens"
      ]
    }
  ],
  "preface_cards": [
    "fi-bond-anatomy-and-cashflows"
  ],
  "closing_cards": [
    "fi-relative-value-screens"
  ],
  "out_of_scope": [],
  "allow_duplicate_card_coverage": false
}
-->

# Subcorpus 06 — Chapter Overviews (Volume Backing Index)

This auxiliary file provides chapter-level backing-index entries for the volume draft.

The file is auxiliary (filename starts with `_`) and is not a deliverable card; the card linter skips it. The TRANS-001 backing-card-link transitivity check enforces one paragraph per declared card so the chapter lead inherits the per-card sourced evidence.

The machine-readable explicit chapter→card mapping at the top of this file (the `CHAPTER_OVERVIEW_MAP_V1` HTML comment block) is the canonical source of truth for which cards belong to which chapter — consumed by the volume-rendering pipeline and the TRANS-002 chapter-count check. The 06 volume's chapters carry no card duplication, so `allow_duplicate_card_coverage: false`.

## Chapter 1 Overview

The Bond Anatomy and Yield Mathematics chapter develops 5 cards.

The `fi-bond-anatomy-and-cashflows` material is the chapter-1 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.5-30.

The `fi-yield-and-price-mechanics` material is the chapter-1 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.110-150.

The `fi-spot-par-forward-curves` material is the chapter-1 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.130-160.

The `fi-duration-and-convexity` material is the chapter-1 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.250-300.

The `fi-term-structure-theories` material is the chapter-1 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** Hull et al. (Derivatives) pp.95-110.

## Chapter 2 Overview

The Embedded Options and Floating-Rate Notes chapter develops 2 cards.

The `fi-callable-and-putable-bonds` material is the chapter-2 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.290-310.

The `fi-floaters-and-reset-mechanics` material is the chapter-2 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.130-150.

## Chapter 3 Overview

The Rate Models chapter develops 2 cards.

The `fi-short-rate-models` material is the chapter-3 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** Brigo et al. (Practice) pp.55-130.

The `fi-hjm-forward-rate-framework` material is the chapter-3 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** Brigo et al. (Practice) pp.155-190.

## Chapter 4 Overview

The Credit Risk and Default Modeling chapter develops 3 cards.

The `fi-credit-risk-fundamentals` material is the chapter-4 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.330-370.

The `fi-credit-spread-machinery` material is the chapter-4 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** Lando et al. (Applications) pp.20-60.

The `fi-default-models-and-recovery` material is the chapter-4 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** Lando et al. (Applications) pp.60-130.

The `fi-chinese-cb-recovery` material applies the Lando reduced-form recovery framework to senior-unsecured Chinese convertible bonds in the post-2014 default cohort, with structural-seniority treatment + recovery-process two-branch theoretical mixture + recovery cash-flow PV `R(τ) = E[recovery / face value | default at τ]`. Chinese-CB practitioner sources (Lianhe 2025, NAFMII Dajia 2024, SPC 2020) appear as Supporting only per the Crepey precedent. Back-links to `[[cb-china-distressed-workouts]]` per AC-9 cross-vertical co-authoring. **Source:** Lando (2004) Ch.6 pp.130-200.

## Chapter 5 Overview

The Securitization chapter develops 2 cards.

The `fi-securitization-fundamentals` material is the chapter-5 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.181-220.

The `fi-prepayment-risk-intuition` material is the chapter-5 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.190-220.

## Chapter 6 Overview

The Curve Risk and Practitioner Extensions chapter develops 3 cards.

The `fi-key-rate-and-partial-duration` material is the chapter-6 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.275-310.

The `fi-yield-curve-construction` material is the chapter-6 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** Brigo et al. (Practice) pp.1-30.

The `fi-oas-and-effective-duration` material is the chapter-6 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.290-310.

## Chapter 7 Overview

The Credit Derivatives and Counterparty Risk chapter develops 3 cards.

The `fi-cds-basics` material is the chapter-7 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** Crepey et al. (Funding) pp.20-60.

The `fi-counterparty-risk-cva` material is the chapter-7 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** Crepey et al. (Funding) pp.60-150.

The `fi-collateralization-and-csa` material is the chapter-7 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** Crepey et al. (Funding) pp.200-300.

## Chapter 8 Overview

The Market Structure and Relative Value chapter develops 2 cards.

The `fi-cash-bond-liquidity` material is the chapter-8 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.50-100.

The `fi-relative-value-screens` material is the chapter-8 contribution; see the card file for the full intuition / definition / mathematical reasoning treatment. **Source:** CFA L1 (2022) Vol.5/pp.350-380.
