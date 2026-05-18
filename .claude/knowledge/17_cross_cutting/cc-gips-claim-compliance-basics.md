---
Use when: framing what a "claim of GIPS compliance" means and does not mean — the firm-wide-scope requirement, the all-discretionary-fee-paying-portfolios composite requirement, and the prohibition on partial-firm claims; scoped to Reading 59 claim-compliance basics only, with attribution methodology, composite construction depth, and worked return-computation drills explicitly DEFERRED to future-15 (Performance & Attribution)
Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.6/pp.491-498
Supporting sources: -
Repo touchpoints:
  - .claude/knowledge/17_cross_cutting/cc-standard-iii-c-d-e-suitability-performance-confidentiality.md
Out of scope: attribution methodology (deferred to future-15); composite construction depth (deferred to future-15); worked numerical return computations and performance-presentation drill (CR1; deferred to future-15); III.D fair-accurate-complete trinity for performance disclosure (covered in sibling III.C/D/E card)
Version family: CFA 2022 L1
CFA Relevance: core
Source Stance: primary-cfa
Node type: Definition
edges:
  - depends_on:.claude/knowledge/17_cross_cutting/cc-standard-iii-c-d-e-suitability-performance-confidentiality.md
deliverable-ready: true
---

# GIPS Claim-Compliance Basics (Reading 59 only)

## Intuition

The Global Investment Performance Standards (GIPS) are voluntary
ethical principles for fair, full, and consistent investment
performance presentation. A firm may "claim compliance with GIPS"
only when it satisfies the firm-wide scope requirement: ALL of the
firm's actual, fee-paying, discretionary portfolios must be included
in at least one composite. Partial-firm claims (claiming compliance
for one strategy or one division while excluding others) are
PROHIBITED. **Source:** CFA Institute (2022) L1 Vol.6/pp.491-495.

GIPS is distinct from Standard III.D (Performance Presentation):
III.D REQUIRES fair, accurate, and complete performance
presentation regardless of GIPS; GIPS is a Recommended Procedure
RECOMMENDS for III.D compliance but is NOT itself a Standard. A
firm can satisfy III.D without claiming GIPS compliance, and a
firm claiming GIPS compliance can still violate III.D if the
presentation omits material context. **Source:** CFA Institute
(2022) L1 Vol.6/pp.491-495.

```
<!-- primitive: ethics-gips-compliance-flow source: _diagram_primitives.md -->
        +--------------------------------------+
        | Firm decides to claim GIPS           |
        | compliance                           |
        +-----------------+--------------------+
                          |
                          v
        +--------------------------------------+
        | All discretionary fee-paying         |
        | portfolios included in at least one  |
        | composite?                           |
        +----+-----------------------+---------+
             |                       |
             yes                     no -----> CANNOT claim
             |                                 GIPS compliance
             v
        +--------------------------------------+
        | Composite construction follows       |
        | GIPS standards firm-wide?            |
        +----+-----------------------+---------+
             |                       |
             yes                     no -----> CANNOT claim
             |                                 GIPS compliance
             v
        +--------------------------------------+
        | Claim "<Firm> claims compliance      |
        | with GIPS" — applies to ENTIRE FIRM. |
        | Partial-firm claims are PROHIBITED.  |
        +--------------------------------------+
        | OUT OF SCOPE for 17 (deferred to     |
        | future-15): attribution methodology, |
        | composite construction depth, return |
        | computation, performance presentation|
        +--------------------------------------+
```

## Definition

A "claim of compliance with GIPS" REQUIRES the firm to have
implemented GIPS-compliant policies firm-wide: every actual,
discretionary, fee-paying portfolio managed by the firm must be
included in at least one composite, with the composites
constructed and reported according to GIPS standards. The claim
applies to the ENTIRE FIRM as defined by the firm; the firm
definition must be reasonable (a true investment-management
organization, not an arbitrarily narrow slice). **Source:** CFA
Institute (2022) L1 Vol.6/pp.491-495.

Partial-firm claims are PROHIBITED: a firm cannot claim
"compliance" for one strategy or one office while excluding
others. The all-or-nothing rule prevents the most common GIPS
abuse — claiming compliance for the top-performing strategies
while leaving weaker strategies outside the GIPS framework. The
firm must define itself as the scope of the compliance claim and
include all discretionary fee-paying portfolios within that
definition. **Source:** CFA Institute (2022) L1 Vol.6/pp.493-495.

The III.D / GIPS distinction is important: Standard III.D
REQUIRES fair, accurate, and complete performance presentation
regardless of whether GIPS is claimed; GIPS is one path to III.D
compliance (the Recommended Procedure RECOMMENDS it) but it is not
the only path. A firm without sufficient resources to implement
GIPS firm-wide can still satisfy III.D through a different
fair-accurate-complete presentation discipline; a firm claiming
GIPS compliance must still ensure the presentation satisfies III.D
on top of the GIPS technical requirements. **Source:** CFA
Institute (2022) L1 Vol.6/pp.493-498.

## Mathematical Reasoning

The firm-wide-scope requirement (source REQUIRES) is the structural
anti-cherry-picking mechanism: by REQUIRING the firm to include
ALL discretionary fee-paying portfolios in composites, GIPS removes
the discretion to selectively report only strong-performing
portfolios. The Standard's definition of "firm" must be reasonable
— an arbitrarily narrow firm definition (e.g., "the equity team in
the New York office") would defeat the anti-cherry-picking purpose;
the firm must correspond to a recognizable
investment-management organization. **Source:** CFA Institute (2022)
L1 Vol.6/pp.491-495.

The partial-firm-claim prohibition (source PROHIBITS) operates on
the same logic at the claim level: the firm cannot claim "GIPS
compliance for the equity strategy only" because that would allow
the firm to hide the fixed-income strategy's weaker performance
behind the all-firm GIPS branding. The all-or-nothing claim
discipline ensures that the GIPS signal is informative about
firm-wide quality rather than selective product-level marketing.
**Source:** CFA Institute (2022) L1 Vol.6/pp.493-495.

The boundary with III.D and with future-15 (source ASSERTS) is
explicit: this card scopes strictly to Reading 59 claim-compliance
basics — what a GIPS claim means and the firm-wide-scope rule. The
deeper machinery — composite construction details, return
calculation methods (time-weighted vs. money-weighted), benchmark
selection, hierarchical-composite design, fee disclosure within
composites, and the broader performance-attribution-methodology
framework — is explicitly OUT OF SCOPE and deferred to future-15
(Performance & Attribution) per DEC-4. The card's `Out of scope:`
field names this deferral so future-15 has a clear handoff target.
**Source:** CFA Institute (2022) L1 Vol.6/pp.491-498.

## See Also

- [`cc-standard-iii-c-d-e-suitability-performance-confidentiality`](cc-standard-iii-c-d-e-suitability-performance-confidentiality.md)
  — Standard III.D (Performance Presentation) is the binding
  Standard; GIPS is a Recommended Procedure for III.D compliance
  but not a Standard itself

## Escalate to Raw When

Open CFA L1 Vol.6 Reading 59 directly for the full GIPS-claim
context — the GIPS history, the GIPS Executive Committee structure,
and the detailed firm-definition guidance — that the card omits.
Open the GIPS Standards Handbook for the full composite
construction, return-calculation, and attribution methodology when
future-15 is authored. **Source:** CFA Institute (2022) L1
Vol.6/pp.491-498.

- The reader needs the GIPS history (why were the standards
  created, who can claim compliance, who benefits) that R59 covers
  but the card brackets as background. **Source:** CFA Institute
  (2022) L1 Vol.6/pp.491-495.
- The reader needs the firm-definition Application detail (how
  does an integrated multi-strategy firm define itself? what
  about a holding-company structure with separately branded
  subsidiaries?). **Source:** CFA Institute (2022) L1
  Vol.6/pp.493-495.
- The reader needs the composite construction / return computation
  / attribution depth that this card explicitly defers to
  future-15; the GIPS Standards Handbook is the canonical source
  when future-15 is authored. **Source:** CFA Institute (2022) L1
  Vol.6/pp.491-498.
