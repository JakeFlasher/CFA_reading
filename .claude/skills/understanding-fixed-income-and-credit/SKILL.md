---
name: understanding-fixed-income-and-credit
description: Routes fixed-income and credit questions to the distilled cards under .claude/knowledge/06_fixed_income_and_credit/. Use when tasks mention bond pricing, yield-to-maturity, yield curve, spot rate, par rate, forward rate, duration, convexity, key-rate duration, credit spread, default probability, recovery rate, hazard rate, term-structure theory, securitization, MBS, CDS, counterparty risk, XVA, CVA, DVA, FVA, callable bond, putable bond, FRN, CFA L1 Vol.5, Hull interest-rate chapter, Brigo+Mercurio, Lando reduced-form credit, Crepey+Bielecki+Brigo, Tuckman, Fabozzi, or anything under .claude/knowledge/06_fixed_income_and_credit/. Forbids EPUB citations (DEC-2 EPUB-blacklist) and worked numerical examples (Critical Rule 1). The first-batch deliverables target CFA L1 Vol.5 readings 41-46 as the curriculum anchor.
---

# Understanding Fixed Income and Credit

This skill owns every question about fixed-income securities,
yield mathematics, term structure, duration / convexity, and
credit-risk fundamentals through to counterparty-risk / CDS /
XVA. It is the curriculum-aligned counterpart to the
specialty 08 convertible-bond skill: 06 covers the L1-aligned
core surface and the credit-machinery extensions; 08 dives
into the convertible-specific synthesis.

This SKILL.md was authored as a first-batch stub in Round 8
(AC-22 closure) and extended in Round 9 (AC-23 closure) to
list all 22 cards. AC-24 final close promotes the SKILL.md
into the meta-router and INDEX.md.

## Cards (read in this order for unfamiliar tasks)

22 cards across four dependency-clean batches. Read in
dependency order; the prerequisite DAG lives in
`_dependency_order.md`.

### First batch (Round 8 — bond anatomy and yield mathematics)

1. [`.claude/knowledge/06_fixed_income_and_credit/fi-bond-anatomy-and-cashflows.md`](../../knowledge/06_fixed_income_and_credit/fi-bond-anatomy-and-cashflows.md) — what a vanilla bond IS at issuance; indenture fields; pre-default cashflow stream
2. [`.claude/knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md`](../../knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md) — pricing the stream and computing yield-to-maturity; clean / dirty price; zero-rate vs YTM equivalence
3. [`.claude/knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md`](../../knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md) — three views of the discount-factor surface; no-arbitrage forward / spot algebra
4. [`.claude/knowledge/06_fixed_income_and_credit/fi-duration-and-convexity.md`](../../knowledge/06_fixed_income_and_credit/fi-duration-and-convexity.md) — first- and second-order yield sensitivity; Macaulay / modified / effective duration; convexity correction
5. [`.claude/knowledge/06_fixed_income_and_credit/fi-credit-risk-fundamentals.md`](../../knowledge/06_fixed_income_and_credit/fi-credit-risk-fundamentals.md) — rating, default probability, recovery, credit spread; first-order spread approximation
6. [`.claude/knowledge/06_fixed_income_and_credit/fi-term-structure-theories.md`](../../knowledge/06_fixed_income_and_credit/fi-term-structure-theories.md) — expectations, liquidity-preference, segmented-markets; modern arbitrage-free models as parameter-restricted special cases

### Second batch (Round 9 — embedded options, rate models, credit machinery)

7. [`.claude/knowledge/06_fixed_income_and_credit/fi-callable-and-putable-bonds.md`](../../knowledge/06_fixed_income_and_credit/fi-callable-and-putable-bonds.md) — issuer-call and holder-put as embedded options; option-side cashflow asymmetry; negative convexity near at-the-money
8. [`.claude/knowledge/06_fixed_income_and_credit/fi-floaters-and-reset-mechanics.md`](../../knowledge/06_fixed_income_and_credit/fi-floaters-and-reset-mechanics.md) — FRN coupon resets; discount margin; rate vs spread duration decomposition
9. [`.claude/knowledge/06_fixed_income_and_credit/fi-short-rate-models.md`](../../knowledge/06_fixed_income_and_credit/fi-short-rate-models.md) — Vasicek / CIR / Hull-White; affine-class bond pricing; calibration to market curve
10. [`.claude/knowledge/06_fixed_income_and_credit/fi-hjm-forward-rate-framework.md`](../../knowledge/06_fixed_income_and_credit/fi-hjm-forward-rate-framework.md) — forward-rate generalization of short-rate models; no-arbitrage drift condition; BGM / LIBOR market model
11. [`.claude/knowledge/06_fixed_income_and_credit/fi-credit-spread-machinery.md`](../../knowledge/06_fixed_income_and_credit/fi-credit-spread-machinery.md) — hazard rate `h(t)`; survival probability; credit-triangle approximation `s ≈ h^Q · (1 - R)`
12. [`.claude/knowledge/06_fixed_income_and_credit/fi-default-models-and-recovery.md`](../../knowledge/06_fixed_income_and_credit/fi-default-models-and-recovery.md) — structural Merton vs reduced-form intensity; RFV / RMV / RTV recovery conventions

### Third batch (Round 9 — securitization, counterparty, key-rate)

13. [`.claude/knowledge/06_fixed_income_and_credit/fi-securitization-fundamentals.md`](../../knowledge/06_fixed_income_and_credit/fi-securitization-fundamentals.md) — RMBS / CMBS / ABS pool-and-tranche structure; senior / mezzanine / equity loss allocation
14. [`.claude/knowledge/06_fixed_income_and_credit/fi-prepayment-risk-intuition.md`](../../knowledge/06_fixed_income_and_credit/fi-prepayment-risk-intuition.md) — extension / contraction risk; CPR / SMM / PSA conventions; PAC vs support tranche convexity
15. [`.claude/knowledge/06_fixed_income_and_credit/fi-cds-basics.md`](../../knowledge/06_fixed_income_and_credit/fi-cds-basics.md) — CDS premium leg / protection leg; par spread; CDS-bond basis
16. [`.claude/knowledge/06_fixed_income_and_credit/fi-counterparty-risk-cva.md`](../../knowledge/06_fixed_income_and_credit/fi-counterparty-risk-cva.md) — CVA / DVA / FVA stack; expected positive exposure (EPE); wrong-way risk
17. [`.claude/knowledge/06_fixed_income_and_credit/fi-key-rate-and-partial-duration.md`](../../knowledge/06_fixed_income_and_credit/fi-key-rate-and-partial-duration.md) — non-parallel curve shifts; key-rate duration vector; partial duration for portfolios

### Fourth batch (Round 9 — practitioner extensions and synthesis)

18. [`.claude/knowledge/06_fixed_income_and_credit/fi-yield-curve-construction.md`](../../knowledge/06_fixed_income_and_credit/fi-yield-curve-construction.md) — bootstrapping; interpolation choices; multi-curve / OIS-discount basics
19. [`.claude/knowledge/06_fixed_income_and_credit/fi-oas-and-effective-duration.md`](../../knowledge/06_fixed_income_and_credit/fi-oas-and-effective-duration.md) — option-adjusted spread; effective duration via shock; callable / MBS / putable applications
20. [`.claude/knowledge/06_fixed_income_and_credit/fi-cash-bond-liquidity.md`](../../knowledge/06_fixed_income_and_credit/fi-cash-bond-liquidity.md) — bid-ask spread; on-the-run / off-the-run premium; repo specialness
21. [`.claude/knowledge/06_fixed_income_and_credit/fi-relative-value-screens.md`](../../knowledge/06_fixed_income_and_credit/fi-relative-value-screens.md) — peer-group z-score; OAS-vs-Z-spread decomposition; CDS-bond basis check
22. [`.claude/knowledge/06_fixed_income_and_credit/fi-collateralization-and-csa.md`](../../knowledge/06_fixed_income_and_credit/fi-collateralization-and-csa.md) — CSA terms; threshold / MTA; collateral-currency choice and multi-curve discounting

### Fifth batch (v13a Round 10 — Chinese-CB cross-vertical companion)

23. [`.claude/knowledge/06_fixed_income_and_credit/fi-chinese-cb-recovery.md`](../../knowledge/06_fixed_income_and_credit/fi-chinese-cb-recovery.md) — Senior-unsecured Chinese-CB recovery in the post-2014 default cohort via Lando reduced-form recovery framework + structural-seniority treatment; back-links to `[[cb-china-distressed-workouts]]` per AC-9 cross-vertical co-authoring precedent

## Style and rule references

- [`.claude/knowledge/06_fixed_income_and_credit/_style_guide.md`](../../knowledge/06_fixed_income_and_credit/_style_guide.md) — per-topic authoring standard (extends shared)
- [`.claude/knowledge/06_fixed_income_and_credit/_dependency_order.md`](../../knowledge/06_fixed_income_and_credit/_dependency_order.md) — prerequisite DAG
- [`.claude/knowledge/_style_guide_common.md`](../../knowledge/_style_guide_common.md) — shared cross-cutting rules
- [`CLAUDE.md`](../../../CLAUDE.md) Critical Rules 1-6 (no numerical examples, citations required, ASCII diagrams, OK/GOOD-rated PDFs only, EPUB blacklist, no invented proofs)

## Source matrix

The authorized 06 sources are recorded in
[`_corpus_planning/05_source_matrix.md`](../../../_corpus_planning/05_source_matrix.md):

- CFA L1 combined PDF Vol.5 (primary core anchor)
- Hull Options Futures and Other Derivatives (primary core)
- Lando Credit Risk Modeling (primary adjacent)
- Brigo+Mercurio Interest Rate Models (primary core, dedicated 06 row)
- Crepey+Bielecki+Brigo Counterparty Risk and Funding (primary adjacent, dedicated 06 row)

Per AC-14, these rows' `subcorpora` cells include `06`. Cards
under 06 are authorized to cite them; CITE-012 enforces this
in defense-in-depth.
