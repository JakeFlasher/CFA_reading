# Subcorpus 06 — Fixed Income & Credit Dependency Order

This file orders subcorpus-06 cards by prerequisite. The file
was authored as a planning skeleton in Round 7 (AC-21 closure)
and populated across Round 8 (first batch) and Round 9 (second,
third, fourth batches). As of Round 9, all 22 cards are
declared as `- card:` graph nodes with explicit `- prerequisite:`
edges:

- AC-22 (Round 8): authored the 6 first-batch cards. Codex
  calibration returned AGREE_WITH_CHANGES_APPLIED.
- AC-23 (Round 9): authored 16 more cards across second, third,
  and fourth batches to reach the 22-card lower band per
  DEC-7 RESOLVED.

The linter's `--check-deps` mode reads `- card: <name>.md` lines
to build the prerequisite DAG and `- prerequisite: <name>.md`
lines to record edges. The graph below is acyclic and every
prerequisite resolves to a previously-declared card.

## Planned topic flow

The 22-26 card target unfolds in four planned batches. Each
batch builds on the prior; the topology mirrors the proven
subcorpus-08 sequencing (anatomy → embedded-option side →
credit/risk side → application).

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

## Sequencing notes

The graph follows the proven subcorpus-08 protocol:

1. Every first-batch card's prerequisites resolve to other
   first-batch members or `none`. The first batch was
   authored end-to-end and Codex-calibrated in Round 8.
2. Each later-batch card's prerequisites resolve to cards
   in the same or earlier batch. The DAG is acyclic and
   every node has its prerequisites authored.
3. Tier-3 topics from Codex Round-5 coverage review
   (yield-curve construction, OAS, prepayment, cash-bond
   liquidity) were authored without `[UNCITED — verify]`
   placeholders by anchoring on the available sources
   (CFA L1 + Hull + Brigo + Crepey + Lando) at the
   intuition / framing level the sources support; deeper
   practitioner-mechanics content is deferred to a future
   round if Tuckman/Fabozzi acquisition lands.

## Card count

22 deliverable cards (lower band of the 22-26 target per
DEC-7 RESOLVED). All declared as graph nodes; all
prerequisites resolve. v13a Round 10 adds 1 cross-vertical
companion (`fi-chinese-cb-recovery`) extending the count
to 23 on the on-disk node side, declared above under the
"v13a Round-10 cross-vertical companion" subsection.
