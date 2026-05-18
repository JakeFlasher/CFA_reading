# Convertible-Bond Card Style Guide

Extends: ../_style_guide_common.md

This guide is the calibrated authoring standard for
`.claude/knowledge/08_convertible_bonds/*.md`. It is derived from the
Round-0 Codex calibration verdict at
`.humanize/rlcr/2026-05-04_16-59-10/round-0-codex-calibration.md` against
the first batch of six cards. Cross-cutting rules (rigor density, ASCII
diagram complexity, citation density, prohibited patterns) live in the
shared guide referenced above. This file carries only 08-specific
additions.

## Topic-specific additions

### Black-Scholes assumption warning

The Black-Scholes bond-plus-call decomposition is **a special-case
identity** for non-callable, non-puttable, European-conversion,
no-default convertibles (see
[`cb-payoff-decomposition-bond-plus-call.md`](cb-payoff-decomposition-bond-plus-call.md)).
Cards that invoke it elsewhere must qualify the assumption explicitly;
never present the identity as exact for real callable / credit-risky
issues. This is a topic-specific extension to the shared
`RULE-MATH-RIGOR` rule (Critical Rule 6 in `CLAUDE.md`): paraphrase
what the source proves, assert and label what the source merely
asserts.

### Hull `pp.602-615` ban

`Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf`
pages 602–615 cover credit derivatives and exotic options, not
convertibles. Convertible claims must NOT cite that span. Use Hull
§10.11 pp.241-242 for the embedded-call view and Hull §27.4 pp.650-653
for the convertible-pricing tree. The linter enforces this as
`CITE-011` (defense-in-depth: the (Hull, pp.602-615) pair is matched
against any 08 card and rejected with a pointer to the allowed
alternatives).

## Positive Exemplar

[`cb-payoff-decomposition-bond-plus-call.md`](cb-payoff-decomposition-bond-plus-call.md)
is the model for math-heavy cards: it makes the decomposition a clean
special-case identity, keeps `r` and `δ` separate Black-Scholes
inputs, documents the failure modes (American conversion, callable /
puttable, credit-risky) before stating asymptotics, and cites Hull
§10.11 / §27.4 correctly. The card is 130 lines, has two ASCII
diagrams within 80 columns, and every paragraph carries a citation.

[`cb-bond-floor-investment-value.md`](cb-bond-floor-investment-value.md)
is the model for credit-aware cards: it splits the floor into
survival and recovery legs, refuses the easy `B → R · F` asymptotic,
and qualifies double-signed gamma as a sign-change phenomenon under
credit-equity coupling rather than as "both fall together."

## Negative Exemplar

The Round-0 first draft of
[`cb-payoff-decomposition-bond-plus-call.md`](cb-payoff-decomposition-bond-plus-call.md)
presented `V = B + q · c` as the canonical Black-Scholes
decomposition for all convertibles, then claimed `V ≥ q · S(t)`
followed unconditionally from that identity plus a bond-floor
inequality. Codex Round-1 flagged the overstatement: the identity
holds only under the European / no-default / non-callable /
non-puttable assumptions. The fix was to label the regime explicitly,
keep the riskless `r` and dividend yield `δ` separate, and move the
parity-floor inequality to the
[parity card](cb-parity-and-conversion-value.md) where it belongs as
a no-arbitrage statement at conversion-eligible dates.

The Round-0 first draft of
[`cb-conversion-feature-mechanics.md`](cb-conversion-feature-mechanics.md)
asserted that "voluntary conversion is rational only when dividend
yield on `S` exceeds the coupon yield." Codex flagged it as too
strong: the holder's actual decision is `q · S(t) > E[V(t+) | F_t]`,
a continuation-value comparison whose free boundary depends on issuer
calls, holder puts, credit, and dividend yield jointly. The fix was
to keep the dividend-yield heuristic as a special case of the
continuation-value rule, not the rule itself.

A synthetic counter-example for citation density: a paragraph that
begins "In the equity-dominant regime ..." and ends two paragraphs
later with the **Source:** marker FAILS DENS-001 because the marker
is not in the same paragraph or the immediately-following formula
display. The fix is either to fold the **Source:** into the same
paragraph or to attach a separate inline **Source:** to each
load-bearing claim.
