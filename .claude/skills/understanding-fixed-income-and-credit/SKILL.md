---
name: understanding-fixed-income-and-credit
description: Routes fixed-income and credit questions to the distilled cards under .claude/knowledge/06_fixed_income_and_credit/. Use when tasks mention bond pricing, yield-to-maturity, yield curve, spot rate, par rate, forward rate, duration, convexity, key-rate duration, credit spread, default probability, recovery rate, hazard rate, term-structure theory, securitization, MBS, prepayment, PSA, CPR, SMM, burnout, seasoning, PAC, CMO tranching, OAS Monte-Carlo, CDS, counterparty risk, XVA, CVA, DVA, FVA, callable bond, putable bond, FRN, on-the-run / off-the-run, swap spread, repo, specialness, Treasury futures basis, conversion factor, CTD, butterfly trade, barbell-bullet, term-structure factor model, PCA, binomial tree, arbitrage-free valuation, CFA L1 Vol.5, Hull interest-rate chapter, Brigo+Mercurio, Lando reduced-form credit, Crepey+Bielecki+Brigo, Tuckman+Serrat 3e, Davidson+Levin, Veronesi, Fabozzi, Duffie+Singleton, or anything under .claude/knowledge/06_fixed_income_and_credit/. Forbids EPUB citations (DEC-2 EPUB-blacklist) and worked numerical examples (Critical Rule 1). Curriculum-core anchor is CFA L1 Vol.5 readings 41-46; the practitioner-depth extension anchors on Tuckman+Serrat 3e (cash-bond practitioner mechanics) and Davidson+Levin 2014 (MBS specialty).
---

# Understanding Fixed Income and Credit

This skill owns every question about fixed-income securities,
yield mathematics, term structure, duration / convexity, and
credit-risk fundamentals through to counterparty-risk / CDS /
XVA, extended with cash-bond practitioner mechanics
(on-the-run / off-the-run, swap spreads, repo specials,
Treasury futures basis, curve trades, term-structure factor
models, binomial-tree callable pricing, arbitrage-free
valuation) and MBS specialty depth (prepayment models,
burnout-and-seasoning, OAS Monte-Carlo, CMO tranching, MBS
key-rate / effective-duration). It is the curriculum-aligned
counterpart to the specialty 08 convertible-bond skill: 06
covers the L1-aligned core surface, the credit-machinery
extensions, the cash-bond practitioner layer, and the MBS
specialty layer; 08 dives into the convertible-specific
synthesis.

## Cards (read in this order for unfamiliar tasks)

36 cards across eight dependency-clean batches plus the v13a Round-10 cross-vertical companion. Batches 1-4
hold the 22 curriculum-core cards anchored on CFA L1 Vol.5 +
Hull + Lando + Brigo+Mercurio + Crepey+Bielecki+Brigo;
batches 5-7 hold the 8 Tuckman+Serrat 3e cash-bond
practitioner cards (cluster 1 in batch 5, cluster 2 in batch
6, cluster 3 in batch 7) folded into Chapters 6 and 8 of the
chapter map; batch 8 holds the 5 Davidson+Levin MBS specialty
cards in the new Chapter 9 (MBS Specialty). Read in
dependency order; the prerequisite DAG lives in
`_dependency_order.md`.

### First batch (bond anatomy and yield mathematics)

1. [`.claude/knowledge/06_fixed_income_and_credit/fi-bond-anatomy-and-cashflows.md`](../../knowledge/06_fixed_income_and_credit/fi-bond-anatomy-and-cashflows.md) — what a vanilla bond IS at issuance; indenture fields; pre-default cashflow stream
2. [`.claude/knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md`](../../knowledge/06_fixed_income_and_credit/fi-yield-and-price-mechanics.md) — pricing the stream and computing yield-to-maturity; clean / dirty price; zero-rate vs YTM equivalence
3. [`.claude/knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md`](../../knowledge/06_fixed_income_and_credit/fi-spot-par-forward-curves.md) — three views of the discount-factor surface; no-arbitrage forward / spot algebra
4. [`.claude/knowledge/06_fixed_income_and_credit/fi-duration-and-convexity.md`](../../knowledge/06_fixed_income_and_credit/fi-duration-and-convexity.md) — first- and second-order yield sensitivity; Macaulay / modified / effective duration; convexity correction
5. [`.claude/knowledge/06_fixed_income_and_credit/fi-credit-risk-fundamentals.md`](../../knowledge/06_fixed_income_and_credit/fi-credit-risk-fundamentals.md) — rating, default probability, recovery, credit spread; first-order spread approximation
6. [`.claude/knowledge/06_fixed_income_and_credit/fi-term-structure-theories.md`](../../knowledge/06_fixed_income_and_credit/fi-term-structure-theories.md) — expectations, liquidity-preference, segmented-markets; modern arbitrage-free models as parameter-restricted special cases

### Second batch (embedded options, rate models, credit machinery)

7. [`.claude/knowledge/06_fixed_income_and_credit/fi-callable-and-putable-bonds.md`](../../knowledge/06_fixed_income_and_credit/fi-callable-and-putable-bonds.md) — issuer-call and holder-put as embedded options; option-side cashflow asymmetry; negative convexity near at-the-money
8. [`.claude/knowledge/06_fixed_income_and_credit/fi-floaters-and-reset-mechanics.md`](../../knowledge/06_fixed_income_and_credit/fi-floaters-and-reset-mechanics.md) — FRN coupon resets; discount margin; rate vs spread duration decomposition
9. [`.claude/knowledge/06_fixed_income_and_credit/fi-short-rate-models.md`](../../knowledge/06_fixed_income_and_credit/fi-short-rate-models.md) — Vasicek / CIR / Hull-White; affine-class bond pricing; calibration to market curve
10. [`.claude/knowledge/06_fixed_income_and_credit/fi-hjm-forward-rate-framework.md`](../../knowledge/06_fixed_income_and_credit/fi-hjm-forward-rate-framework.md) — forward-rate generalization of short-rate models; no-arbitrage drift condition; BGM / LIBOR market model
11. [`.claude/knowledge/06_fixed_income_and_credit/fi-credit-spread-machinery.md`](../../knowledge/06_fixed_income_and_credit/fi-credit-spread-machinery.md) — hazard rate `h(t)`; survival probability; credit-triangle approximation `s ≈ h^Q · (1 - R)`
12. [`.claude/knowledge/06_fixed_income_and_credit/fi-default-models-and-recovery.md`](../../knowledge/06_fixed_income_and_credit/fi-default-models-and-recovery.md) — structural Merton vs reduced-form intensity; RFV / RMV / RTV recovery conventions

### Third batch (securitization, counterparty, key-rate)

13. [`.claude/knowledge/06_fixed_income_and_credit/fi-securitization-fundamentals.md`](../../knowledge/06_fixed_income_and_credit/fi-securitization-fundamentals.md) — RMBS / CMBS / ABS pool-and-tranche structure; senior / mezzanine / equity loss allocation
14. [`.claude/knowledge/06_fixed_income_and_credit/fi-prepayment-risk-intuition.md`](../../knowledge/06_fixed_income_and_credit/fi-prepayment-risk-intuition.md) — extension / contraction risk; CPR / SMM / PSA conventions; PAC vs support tranche convexity
15. [`.claude/knowledge/06_fixed_income_and_credit/fi-cds-basics.md`](../../knowledge/06_fixed_income_and_credit/fi-cds-basics.md) — CDS premium leg / protection leg; par spread; CDS-bond basis
16. [`.claude/knowledge/06_fixed_income_and_credit/fi-counterparty-risk-cva.md`](../../knowledge/06_fixed_income_and_credit/fi-counterparty-risk-cva.md) — CVA / DVA / FVA stack; expected positive exposure (EPE); wrong-way risk
17. [`.claude/knowledge/06_fixed_income_and_credit/fi-key-rate-and-partial-duration.md`](../../knowledge/06_fixed_income_and_credit/fi-key-rate-and-partial-duration.md) — non-parallel curve shifts; key-rate duration vector; partial duration for portfolios

### Fourth batch (practitioner extensions and synthesis)

18. [`.claude/knowledge/06_fixed_income_and_credit/fi-yield-curve-construction.md`](../../knowledge/06_fixed_income_and_credit/fi-yield-curve-construction.md) — bootstrapping; interpolation choices; multi-curve / OIS-discount basics
19. [`.claude/knowledge/06_fixed_income_and_credit/fi-oas-and-effective-duration.md`](../../knowledge/06_fixed_income_and_credit/fi-oas-and-effective-duration.md) — option-adjusted spread; effective duration via shock; callable / MBS / putable applications
20. [`.claude/knowledge/06_fixed_income_and_credit/fi-cash-bond-liquidity.md`](../../knowledge/06_fixed_income_and_credit/fi-cash-bond-liquidity.md) — bid-ask spread; on-the-run / off-the-run premium; repo specialness
21. [`.claude/knowledge/06_fixed_income_and_credit/fi-relative-value-screens.md`](../../knowledge/06_fixed_income_and_credit/fi-relative-value-screens.md) — peer-group z-score; OAS-vs-Z-spread decomposition; CDS-bond basis check
22. [`.claude/knowledge/06_fixed_income_and_credit/fi-collateralization-and-csa.md`](../../knowledge/06_fixed_income_and_credit/fi-collateralization-and-csa.md) — CSA terms; threshold / MTA; collateral-currency choice and multi-curve discounting

### v13a Round-10 cross-vertical companion

23. [`.claude/knowledge/06_fixed_income_and_credit/fi-chinese-cb-recovery.md`](../../knowledge/06_fixed_income_and_credit/fi-chinese-cb-recovery.md) — Senior-unsecured Chinese-CB recovery in the post-2014 default cohort via Lando reduced-form recovery framework + structural-seniority treatment; back-links to `[[cb-china-distressed-workouts]]` per AC-9 cross-vertical co-authoring precedent. Chinese-CB practitioner sources (Lianhe 2025, NAFMII Dajia 2024, SPC 2020) appear as Supporting only per the Crepey precedent.

### Fifth batch (Tuckman cash-bond practitioner mechanics)

24. [`.claude/knowledge/06_fixed_income_and_credit/fi-on-the-run-off-the-run-mechanics.md`](../../knowledge/06_fixed_income_and_credit/fi-on-the-run-off-the-run-mechanics.md) — on-the-run / off-the-run wedge anchored on Tuckman Ch.12 (Repo + Specials surface where the auction-cycle vocabulary and benchmark-rotation mechanics live, pp.327-349)
25. [`.claude/knowledge/06_fixed_income_and_credit/fi-swap-spreads-and-libor-curve.md`](../../knowledge/06_fixed_income_and_credit/fi-swap-spreads-and-libor-curve.md) — swap-rate vs Treasury-yield wedge; LIBOR-funded carry; multi-curve discounting context
26. [`.claude/knowledge/06_fixed_income_and_credit/fi-repo-and-specials-mechanics.md`](../../knowledge/06_fixed_income_and_credit/fi-repo-and-specials-mechanics.md) — repo rate decomposition; GC vs specials wedge; failure-to-deliver cost as the specialness ceiling

### Sixth batch (Tuckman curve-trade and factor-model practitioner mechanics)

27. [`.claude/knowledge/06_fixed_income_and_credit/fi-treasury-futures-basis.md`](../../knowledge/06_fixed_income_and_credit/fi-treasury-futures-basis.md) — Treasury bond futures basis; conversion factor and cheapest-to-deliver (CTD); implied repo rate
28. [`.claude/knowledge/06_fixed_income_and_credit/fi-butterfly-and-curve-trades.md`](../../knowledge/06_fixed_income_and_credit/fi-butterfly-and-curve-trades.md) — barbell-bullet butterfly construction in DV01 / partial-DV01 space; level- and slope-neutrality conditions
29. [`.claude/knowledge/06_fixed_income_and_credit/fi-term-structure-factor-models.md`](../../knowledge/06_fixed_income_and_credit/fi-term-structure-factor-models.md) — empirical PCA of yield-curve changes; level / slope / curvature factors as the practitioner's hedging basis

### Seventh batch (Tuckman L2-aligned arbitrage-free valuation and binomial trees)

30. [`.claude/knowledge/06_fixed_income_and_credit/fi-binomial-tree-callable-pricing-l2.md`](../../knowledge/06_fixed_income_and_credit/fi-binomial-tree-callable-pricing-l2.md) — backward-induction callable / putable pricing on a calibrated short-rate tree; OAS as the spread that prices the tree to market
31. [`.claude/knowledge/06_fixed_income_and_credit/fi-arbitrage-free-valuation-l2.md`](../../knowledge/06_fixed_income_and_credit/fi-arbitrage-free-valuation-l2.md) — Tuckman's practitioner L2 arbitrage-free framework; tree-replication and martingale-measure intuition

### Eighth batch (Davidson+Levin MBS specialty)

32. [`.claude/knowledge/06_fixed_income_and_credit/fi-mbs-prepayment-models.md`](../../knowledge/06_fixed_income_and_credit/fi-mbs-prepayment-models.md) — agency-pool prepayment models; refinancing-incentive function; turnover baseline
33. [`.claude/knowledge/06_fixed_income_and_credit/fi-mbs-burnout-and-seasoning.md`](../../knowledge/06_fixed_income_and_credit/fi-mbs-burnout-and-seasoning.md) — pool burnout and seasoning modulators on the prepayment surface
34. [`.claude/knowledge/06_fixed_income_and_credit/fi-mbs-oas-calculation-depth.md`](../../knowledge/06_fixed_income_and_credit/fi-mbs-oas-calculation-depth.md) — Monte-Carlo OAS for MBS; rate-path generation; path-wise discounting and incentive evaluation
35. [`.claude/knowledge/06_fixed_income_and_credit/fi-cmo-tranching-mechanics.md`](../../knowledge/06_fixed_income_and_credit/fi-cmo-tranching-mechanics.md) — sequential / PAC / support / Z-tranche allocation; PAC band and support-tranche convexity drag
36. [`.claude/knowledge/06_fixed_income_and_credit/fi-mbs-key-rate-and-effective-duration.md`](../../knowledge/06_fixed_income_and_credit/fi-mbs-key-rate-and-effective-duration.md) — MBS key-rate and effective-duration measures under the option-adjusted prepayment surface

## Style and rule references

- [`.claude/knowledge/06_fixed_income_and_credit/_style_guide.md`](../../knowledge/06_fixed_income_and_credit/_style_guide.md) — per-topic authoring standard (extends shared)
- [`.claude/knowledge/06_fixed_income_and_credit/_dependency_order.md`](../../knowledge/06_fixed_income_and_credit/_dependency_order.md) — prerequisite DAG (36 cards across eight batches plus the v13a cross-vertical companion)
- [`.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md`](../../knowledge/06_fixed_income_and_credit/_chapter_overviews.md) — chapter-overview map including the new Chapter 9 (MBS Specialty)
- [`.claude/knowledge/06_fixed_income_and_credit/_source_role_map.md`](../../knowledge/06_fixed_income_and_credit/_source_role_map.md) — per-card Source Stance roster
- [`.claude/knowledge/_style_guide_common.md`](../../knowledge/_style_guide_common.md) — shared cross-cutting rules
- [`CLAUDE.md`](../../../CLAUDE.md) Critical Rules 1-6 (no numerical examples, citations required, ASCII diagrams, OK/GOOD-rated PDFs only, EPUB blacklist, no invented proofs)

## Source matrix

The authorized 06 sources are recorded in
[`_corpus_planning/05_source_matrix.md`](../../../_corpus_planning/05_source_matrix.md):

Primary anchors:

- CFA L1 combined PDF Vol.5 (primary core anchor; 22 curriculum-core cards)
- Hull Options Futures and Other Derivatives (primary core)
- Lando Credit Risk Modeling (primary adjacent)
- Brigo+Mercurio Interest Rate Models (primary core, dedicated 06 row)
- Crepey+Bielecki+Brigo Counterparty Risk and Funding (primary adjacent, dedicated 06 row)
- Tuckman+Serrat 3e Fixed Income Securities 2011 (primary cash-bond practitioner anchor; 8 cards across batches 5-7)
- Davidson+Levin Mortgage Valuation Models 2014 (primary MBS specialty anchor; 5 cards in batch 8)

Supporting:

- Veronesi Fixed Income Securities 2010 (supporting across the practitioner layer)
- Fabozzi 8e Handbook of Fixed Income Securities 2012 (supporting across the practitioner layer; cross-subcorpus pre-authorized for 06, 04, 12)
- Duffie+Singleton Credit Risk 2003 / 2012 reprint (supporting on credit / counterparty cards; cross-subcorpus pre-authorized for 06, 11)

Per AC-14 and the per-06 FM006 stance branch, the matrix rows
above declare `subcorpora` cells that include `06`. Cards
under 06 are authorized to cite them; CITE-012 enforces this
in defense-in-depth. The per-06 FM006 stance vocabulary
extension admits 8 elements (`{primary-cfa, primary-hull,
primary-lando, primary-brigo, primary-crepey, primary-tuckman,
primary-davidson-levin, supporting-only}`) in BOTH
`scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`.
