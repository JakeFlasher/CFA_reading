# Fixed-Income & Credit Card Style Guide

Extends: ../_style_guide_common.md

This guide is the per-topic authoring standard for
`.claude/knowledge/06_fixed_income_and_credit/*.md`. Cross-cutting
rules (rigor density, ASCII diagram complexity, citation density,
prohibited patterns) live in the shared guide referenced above.
This file carries 06-specific additions:

- the Crepey-in-06 boundary placement (per DEC-12 RESOLVED);
- the Tuckman+Serrat 3e and Davidson+Levin admission policy
  documenting the per-06 stance vocabulary's `primary-tuckman`
  and `primary-davidson-levin` values plus their path-coupling;
- the boundary-discipline rule for add-on cards (Tuckman cash-
  bond practitioner cards folded into Chapters 6 and 8 must
  carry explicit boundary annotations distinguishing them from
  curriculum-core content; Davidson+Levin MBS specialty cards
  in Chapter 9 must carry analogous boundary annotations
  distinguishing them from Chapter 5 Securitization);
- CFA Relevance hint guidance for 06 cards;
- positive / negative exemplars (populated as cards land in the
  closed-vertical pool).

## Topic-specific additions

### Counterparty risk / CDS / XVA placement (DEC-12)

Per DEC-12 RESOLVED, counterparty-risk, CDS, and XVA
content lives in subcorpus 06 as credit-extension material
anchored on
`Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf`.
The placement keeps the credit-spread / default / CDS narrative
self-contained in 06 rather than splitting it across 07
(derivatives) and 11 (risk management).

When authoring CDS / XVA cards in 06:

- The card's `Out of scope:` field should explicitly cede
  derivative-mechanics content (option pricing, Greeks
  decomposition) to 07 when relevant; cede portfolio-level /
  regulatory / governance framing to 11.
- `Repo touchpoints:` should cross-link to 07 and 11 where
  relevant, even when those subcorpora have no cards yet
  (the linker resolves at lint time per AC-16, and the
  touchpoint becomes valid as 07 / 11 cards land).
- 08 already holds `cb-credit-spread-machinery.md`,
  `cb-default-and-recovery.md`, and CDS-adjacent content; 06
  CDS / credit-spread cards should use anchored
  cross-subcorpus links (per AC-16) to those when appropriate
  rather than duplicating content.

### Tuckman / Davidson+Levin admission (closed)

The practitioner Treasury / yield-curve / OAS / MBS / curve-risk
coverage gaps that motivated the earlier `[UNCITED — verify]`
placeholder discipline are now closed by direct citation against
the Tuckman+Serrat 3e and Davidson+Levin sources admitted to the
matrix and to the per-06 FM006 stance vocabulary:

- `primary-tuckman` admits cards anchored on Tuckman+Serrat 3e
  (2011) — the canonical cash-bond practitioner reference for
  on-the-run / off-the-run mechanics, swap-spreads, repo,
  Treasury futures basis, butterfly / curve trades, term-
  structure factor models, binomial-tree callable pricing, and
  L2-aligned arbitrage-free valuation.
- `primary-davidson-levin` admits cards anchored on
  Davidson+Levin (2014) — the canonical MBS specialty
  reference for agency-pool prepayment models, burnout and
  seasoning modulators, OAS Monte-Carlo depth, CMO tranching
  mechanics, and option-adjusted MBS duration measures.

Both stances appear in the per-06 stance vocabulary documented
in `_source_role_map.md`'s eight-value list and in the per-06
FM006 enforcement branch in `lint_cards.py` + `build_manifest.py`.
The `[UNCITED — verify]` placeholder is no longer admissible in
new 06 cards; every distilled fact carries a concrete Tuckman /
Davidson+Levin / CFA / Hull / Lando / Brigo / Crepey page span
under the citation-density gates.

### CFA Relevance hint guidance for 06

The shared frontmatter field `CFA Relevance:` accepts `core`,
`adjacent`, or `extension`. For 06 cards:

- `core`: cards anchored on CFA L1 Vol.5 readings 41-44
  (fixed-income securities, securitization, bond pricing,
  duration / convexity, credit risk fundamentals). The card
  must cite the combined CFA L1 PDF using the `Vol.5/pp.<P-Q>`
  qualifier (per AC-2.1 / CITE-005).
- `extension`: cards anchored on Hull (interest-rate options,
  swaps, credit derivatives), Brigo+Mercurio (rate models),
  Crepey (CDS / XVA), or Lando (reduced-form credit). These
  go beyond L1 mechanics into pricing-machinery territory.
- `adjacent`: cards that bridge fixed-income content into
  derivatives or risk-management framing; the body should
  explicitly note the boundary.

The frontmatter linter enforces (via FM004) that every
`CFA Relevance: core` card cites either the combined CFA L1 PDF
or carries a `LOS:` field. 06 authors should default to citing
CFA Vol.5 where possible.

### Boundary discipline for the add-on cards (Tuckman + Davidson+Levin)

Every card authored against the add-on stance vocabulary `{primary-tuckman,
primary-davidson-levin}` must include an explicit boundary-discipline
annotation in its `Out of scope:` frontmatter field that names the
existing curriculum-anchored card(s) whose scope it does not duplicate.
The rule applies to both the cash-bond practitioner track (Tuckman-primary)
and the MBS specialty track (Davidson+Levin-primary):

- **Cards folded into Chapter 6 (Curve Risk and Practitioner Extensions)
  or Chapter 8 (Market Structure and Relative Value)** must include a
  boundary-discipline note distinguishing the Tuckman-practitioner content
  from the existing CFA-anchored content. Example: an on-the-run /
  off-the-run-mechanics card folded into Chapter 8 carries `Out of scope:
  ... — L1 bond-pricing mechanics and yield-to-maturity arithmetic are
  the scope of `fi-yield-and-price-mechanics` and `fi-cash-bond-liquidity`
  (Chapter 1 / Chapter 8); this card scopes the practitioner microstructure
  layer Tuckman Ch.2 + Overview adds on top.`

- **Cards in the new MBS-Specialty chapter** must include a boundary-
  discipline note distinguishing the OAS / CMO / prepayment-burnout
  practitioner mechanics from the existing Chapter 5 Securitization L1
  intuition. Example: a prepayment-models card carries `Out of scope: ...
  — L1 securitization tranching mechanics and intuition-level PSA framing
  belong to `fi-securitization-fundamentals` and `fi-prepayment-risk-
  intuition` (Chapter 5); this card scopes the practitioner calibration
  layer Davidson+Levin Ch.5-7 adds on top.`

The boundary-discipline notes are author-discipline gates reviewed at
closure; they are not enforced by machine TRANS-002 (which checks
chapter-map coverage, not semantic duplication). The notes serve the
add-on ↔ curriculum-core co-existence contract: every new card
explicitly disclaims the L1 scope its practitioner-depth content extends.

## Positive Exemplar

(empty as of Round 7 — populated when AC-22 first-batch cards
land. The proven 08 exemplar pattern names two cards: one
math-heavy reference and one credit-aware reference. Once
06's first batch is calibrated, the exemplars selected here
should mirror that pattern: a duration / convexity card as the
math anchor, and a credit-spread / CDS card as the credit
anchor.)

## Negative Exemplar

(empty as of Round 7 — populated when AC-22 first-batch cards
or the Codex calibration round surface fixable failure modes.
The 08 exemplar pattern names cards whose Round-0 drafts had
overstatements that Codex flagged; the analogous 06 entries
appear here once such drafts exist.)
