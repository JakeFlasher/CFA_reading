# Subcorpus 06 — Fixed Income & Credit Dependency Order

This file orders subcorpus-06 cards by prerequisite. The graph
contains 36 deliverable cards across 8 batches plus the v13a
Round-10 cross-vertical companion: batches 1-4 hold the 22
curriculum-core cards anchored on CFA L1 Vol.5 + Hull + Lando +
Brigo+Mercurio + Crepey+Bielecki+Brigo; batches 5-7 hold the 8
Tuckman+Serrat 3e cash-bond practitioner cards (cluster 1 in
batch 5, cluster 2 in batch 6, cluster 3 in batch 7) folded
into Chapters 6 and 8 of the chapter map; batch 8 holds the 5
Davidson+Levin MBS specialty cards in the new Chapter 9 (MBS
Specialty); plus the v13a Round-10 cross-vertical companion
`fi-chinese-cb-recovery.md` extending Lando into the 08
Chinese-CB sub-vertical. Every card is declared as a `- card:`
graph node with explicit `- prerequisite:` edges.

The linter's `--check-deps` mode reads `- card: <name>.md` lines
to build the prerequisite DAG and `- prerequisite: <name>.md`
lines to record edges. The graph below is acyclic and every
prerequisite resolves to a previously-declared card or to one
of the seven primary anchors registered in
`_corpus_planning/05_source_matrix.md`.

## Planned topic flow

The 36-card graph unfolds in eight batches across two layers
plus a cross-vertical companion. The curriculum-core layer
(batches 1-4) follows the proven subcorpus-08 sequencing
pattern (anatomy → embedded-option side → credit/risk side →
application) and contains the 22 CFA L1 Vol.5-anchored cards
plus the Hull / Lando / Brigo+Mercurio / Crepey+Bielecki+Brigo
extension cards. The practitioner-depth layer (batches 5-8)
extends the curriculum-core layer with Tuckman+Serrat 3e
(batches 5-7) and Davidson+Levin (batch 8) content. Every
later-batch card's prerequisites resolve into earlier batches,
preserving the acyclic structure.

### First batch (Round 8 — bond anatomy and yield mathematics)

6 dependency-clean cards anchored on CFA L1 Vol.5 readings
41-46 plus Hull's interest-rate chapter and Brigo+Mercurio
chapter 1. The first-batch ceiling matches the subcorpus-08
first-batch protocol: every prerequisite is either `none`
or a card within the batch.

- card: `fi-bond-anatomy-and-cashflows.md`
  - prerequisite: none
- card: `fi-yield-and-price-mechanics.md`
  - prerequisite: `fi-bond-anatomy-and-cashflows.md`
- card: `fi-spot-par-forward-curves.md`
  - prerequisite: `fi-yield-and-price-mechanics.md`
- card: `fi-duration-and-convexity.md`
  - prerequisite: `fi-yield-and-price-mechanics.md`
  - prerequisite: `fi-bond-anatomy-and-cashflows.md`
- card: `fi-credit-risk-fundamentals.md`
  - prerequisite: `fi-bond-anatomy-and-cashflows.md`
- card: `fi-term-structure-theories.md`
  - prerequisite: `fi-spot-par-forward-curves.md`

### Second batch (Round 9 — embedded options, rate models, credit machinery)

Built on the first batch. Embedded-option mechanics for
callable / putable bonds, floaters, and the rate-model
intuition that prices them; reduced-form credit machinery
including CDS basics.

- card: `fi-callable-and-putable-bonds.md`
  - prerequisite: `fi-bond-anatomy-and-cashflows.md`
  - prerequisite: `fi-duration-and-convexity.md`
- card: `fi-floaters-and-reset-mechanics.md`
  - prerequisite: `fi-bond-anatomy-and-cashflows.md`
  - prerequisite: `fi-yield-and-price-mechanics.md`
- card: `fi-short-rate-models.md`
  - prerequisite: `fi-spot-par-forward-curves.md`
  - prerequisite: `fi-term-structure-theories.md`
- card: `fi-hjm-forward-rate-framework.md`
  - prerequisite: `fi-spot-par-forward-curves.md`
  - prerequisite: `fi-short-rate-models.md`
- card: `fi-credit-spread-machinery.md`
  - prerequisite: `fi-credit-risk-fundamentals.md`
- card: `fi-default-models-and-recovery.md`
  - prerequisite: `fi-credit-spread-machinery.md`
  - prerequisite: `fi-credit-risk-fundamentals.md`

### Third batch (Round 9 — securitization, counterparty, key-rate)

Built on the first and second batches. Securitization at L1
level (prepayment, tranches), counterparty-credit and XVA
basics (per DEC-12 RESOLVED placement of Crepey in 06), and
curve-risk hedging beyond parallel shifts.

- card: `fi-securitization-fundamentals.md`
  - prerequisite: `fi-bond-anatomy-and-cashflows.md`
- card: `fi-prepayment-risk-intuition.md`
  - prerequisite: `fi-securitization-fundamentals.md`
  - prerequisite: `fi-callable-and-putable-bonds.md`
- card: `fi-cds-basics.md`
  - prerequisite: `fi-credit-spread-machinery.md`
  - prerequisite: `fi-default-models-and-recovery.md`
- card: `fi-counterparty-risk-cva.md`
  - prerequisite: `fi-cds-basics.md`
- card: `fi-key-rate-and-partial-duration.md`
  - prerequisite: `fi-duration-and-convexity.md`
  - prerequisite: `fi-spot-par-forward-curves.md`

### Fourth batch (Round 9 — practitioner extensions and synthesis)

Built on the prior three batches. Practitioner-extension
cards (yield-curve construction, OAS, cash-bond liquidity)
plus cross-subcorpus synthesis touchpoints (relative-value
screens, collateralization).

- card: `fi-yield-curve-construction.md`
  - prerequisite: `fi-spot-par-forward-curves.md`
  - prerequisite: `fi-yield-and-price-mechanics.md`
- card: `fi-oas-and-effective-duration.md`
  - prerequisite: `fi-callable-and-putable-bonds.md`
  - prerequisite: `fi-duration-and-convexity.md`
  - prerequisite: `fi-prepayment-risk-intuition.md`
- card: `fi-cash-bond-liquidity.md`
  - prerequisite: `fi-credit-risk-fundamentals.md`
  - prerequisite: `fi-bond-anatomy-and-cashflows.md`
- card: `fi-relative-value-screens.md`
  - prerequisite: `fi-oas-and-effective-duration.md`
  - prerequisite: `fi-credit-spread-machinery.md`
- card: `fi-collateralization-and-csa.md`
  - prerequisite: `fi-counterparty-risk-cva.md`
  - prerequisite: `fi-yield-curve-construction.md`

### v13a Round-10 cross-vertical companion

The 08-vertical Chinese-CB sub-vertical (v13a/v13b) authored its 06-paired card as a cross-vertical companion anchored on Lando. Stance is `primary-lando` (already admitted to the per-06 FM006 branch). Chinese-CB practitioner sources (Lianhe 2025, NAFMII Dajia 2024, SPC 2020) appear in `Supporting sources:` only — mirroring the Crepey cross-vertical precedent on the 11-vertical `rm-portfolio-xva-aggregation.md` card (matrix authorizes those Chinese-CB-research PDFs for the multi-vertical scope; per-06 stance vocabulary excludes the corresponding `primary-*` values; Chinese-CB sources stay Supporting on 06).

- card: `fi-chinese-cb-recovery.md`
  - prerequisite: `fi-default-models-and-recovery.md`
  - prerequisite: `fi-credit-spread-machinery.md`

### Fifth batch (Tuckman cash-bond practitioner mechanics)

Built on the prior four batches. Cash-bond microstructure
cards anchored on Tuckman+Serrat 3e: the on-the-run /
off-the-run wedge, swap-spread machinery, and repo-and-
specials mechanics. Each card declares
`Source Stance: primary-tuckman` and cites the Tuckman+Serrat
3e PDF with the matching chapter and page span.

- card: `fi-on-the-run-off-the-run-mechanics.md`
  - prerequisite: `fi-spot-par-forward-curves.md`
  - prerequisite: `fi-cash-bond-liquidity.md`
- card: `fi-swap-spreads-and-libor-curve.md`
  - prerequisite: `fi-spot-par-forward-curves.md`
  - prerequisite: `fi-yield-curve-construction.md`
  - prerequisite: `fi-credit-spread-machinery.md`
- card: `fi-repo-and-specials-mechanics.md`
  - prerequisite: `fi-cash-bond-liquidity.md`
  - prerequisite: `fi-on-the-run-off-the-run-mechanics.md`
  - prerequisite: `fi-collateralization-and-csa.md`

### Sixth batch (Tuckman curve-trade and factor-model practitioner mechanics)

Built on the prior five batches. Curve-trade and factor-
model practitioner cards anchored on Tuckman+Serrat 3e:
Treasury bond futures basis (CTD optionality and the
implied repo rate), barbell-bullet butterfly trades
constructed in DV01 / partial-DV01 space, and the
empirical PCA decomposition of curve moves into level /
slope / curvature factors. Each card declares `Source
Stance: primary-tuckman`.

- card: `fi-treasury-futures-basis.md`
  - prerequisite: `fi-repo-and-specials-mechanics.md`
  - prerequisite: `fi-yield-and-price-mechanics.md`
  - prerequisite: `fi-spot-par-forward-curves.md`
- card: `fi-butterfly-and-curve-trades.md`
  - prerequisite: `fi-key-rate-and-partial-duration.md`
  - prerequisite: `fi-duration-and-convexity.md`
- card: `fi-term-structure-factor-models.md`
  - prerequisite: `fi-butterfly-and-curve-trades.md`
  - prerequisite: `fi-key-rate-and-partial-duration.md`
  - prerequisite: `fi-hjm-forward-rate-framework.md`

### Seventh batch (Tuckman L2-aligned arbitrage-free valuation and binomial trees)

Built on the prior six batches. Tuckman+Serrat 3e Ch.7-10 +
Ch.17-18 develop the practitioner L2 arbitrage-free framework
and the binomial-tree machinery for callable / putable / OAS
pricing.

- card: `fi-binomial-tree-callable-pricing-l2.md`
  - prerequisite: `fi-callable-and-putable-bonds.md`
  - prerequisite: `fi-short-rate-models.md`
  - prerequisite: `fi-oas-and-effective-duration.md`
- card: `fi-arbitrage-free-valuation-l2.md`
  - prerequisite: `fi-spot-par-forward-curves.md`
  - prerequisite: `fi-short-rate-models.md`
  - prerequisite: `fi-swap-spreads-and-libor-curve.md`

### Eighth batch (Davidson+Levin MBS specialty)

Built on the prior seven batches. The 5 Davidson+Levin-primary
MBS-specialty cards covering agency-pool prepayment models,
burnout-and-seasoning modulators, OAS Monte-Carlo computation,
CMO tranching mechanics, and option-adjusted MBS duration
measures.

- card: `fi-mbs-prepayment-models.md`
  - prerequisite: `fi-prepayment-risk-intuition.md`
  - prerequisite: `fi-securitization-fundamentals.md`
- card: `fi-mbs-burnout-and-seasoning.md`
  - prerequisite: `fi-mbs-prepayment-models.md`
- card: `fi-mbs-oas-calculation-depth.md`
  - prerequisite: `fi-mbs-prepayment-models.md`
  - prerequisite: `fi-mbs-burnout-and-seasoning.md`
  - prerequisite: `fi-arbitrage-free-valuation-l2.md`
  - prerequisite: `fi-oas-and-effective-duration.md`
- card: `fi-cmo-tranching-mechanics.md`
  - prerequisite: `fi-securitization-fundamentals.md`
  - prerequisite: `fi-mbs-prepayment-models.md`
- card: `fi-mbs-key-rate-and-effective-duration.md`
  - prerequisite: `fi-mbs-oas-calculation-depth.md`
  - prerequisite: `fi-key-rate-and-partial-duration.md`
  - prerequisite: `fi-oas-and-effective-duration.md`

## Sequencing notes

The graph follows the proven subcorpus-08 protocol:

1. Every first-batch card's prerequisites resolve to other
   first-batch members or `none`. The first batch was
   authored end-to-end and Codex-calibrated at the
   curriculum-core closure.
2. Each later-batch card's prerequisites resolve to cards
   in the same or earlier batch. The DAG is acyclic and
   every node has its prerequisites authored.
3. The earlier tier-3 coverage list (yield-curve
   construction, OAS, prepayment, cash-bond liquidity) is
   now developed at curriculum-core intuition depth across
   batches 1-4 plus practitioner depth across batches 5-8
   anchored on the Tuckman+Serrat 3e and Davidson+Levin
   PDFs admitted to the source matrix. No `[UNCITED —
   verify]` placeholders remain in the 06 graph; the
   placeholder-discipline section in `_style_guide.md` is
   retired.

## Card count

36 deliverable cards: 35 cards across eight batches (22
curriculum-core cards in batches 1-4 + 8 Tuckman-primary
cash-bond practitioner cards in batches 5-7 + 5
Davidson+Levin-primary MBS specialty cards in batch 8) plus
the v13a Round-10 cross-vertical companion
`fi-chinese-cb-recovery.md` (primary-lando). All declared as
graph nodes; all prerequisites resolve.
