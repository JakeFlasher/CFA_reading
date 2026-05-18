# Subcorpus 17 — Ethics & Professional Standards Dependency Order

Subcorpus 17 (Ethics & Cross-Cutting) targets 16 authored cards per
v8 DEC-2. The DAG below lists every planned card and its prerequisite
edges; every basename declared in
`.claude/knowledge/17_cross_cutting/_source_role_map.md` appears
here. Cards are added in lockstep with each batch landing (DEP-005
symmetry).

The linter's `--check-deps` mode reads `- card: <name>.md` lines to
build the prerequisite DAG and `- prerequisite: <name>.md` lines to
record edges. The graph is acyclic; every declared node must exist on
disk (DEP-004) and every on-disk card must be declared (DEP-005).

## Cards

### Batch 0 — Foundations (5 cards)

- card: `cc-ethics-and-trust.md`
  - prerequisite: none

- card: `cc-code-of-ethics.md`
  - prerequisite: `cc-ethics-and-trust.md`

- card: `cc-standard-i-a-b-knowledge-of-law-and-independence.md`
  - prerequisite: `cc-code-of-ethics.md`

- card: `cc-standard-i-c-misrepresentation.md`
  - prerequisite: `cc-code-of-ethics.md`

- card: `cc-standard-i-d-misconduct.md`
  - prerequisite: `cc-code-of-ethics.md`

### Batch 1 — Standards II-IV with III split (6 cards)

- card: `cc-standard-ii-a-material-nonpublic.md`
  - prerequisite: `cc-code-of-ethics.md`

- card: `cc-standard-ii-b-market-manipulation.md`
  - prerequisite: `cc-code-of-ethics.md`

- card: `cc-standard-iii-a-b-loyalty-prudence-and-fair-dealing.md`
  - prerequisite: `cc-code-of-ethics.md`

- card: `cc-standard-iii-c-d-e-suitability-performance-confidentiality.md`
  - prerequisite: `cc-standard-iii-a-b-loyalty-prudence-and-fair-dealing.md`

- card: `cc-standard-iv-a-loyalty-to-employer.md`
  - prerequisite: `cc-code-of-ethics.md`

- card: `cc-standard-iv-b-c-additional-comp-and-responsibilities.md`
  - prerequisite: `cc-standard-iv-a-loyalty-to-employer.md`

### Batch 2 — Standards V-VII + GIPS + 1 case card (5 cards)

- card: `cc-standard-v-investment-analysis-diligence.md`
  - prerequisite: `cc-code-of-ethics.md`

- card: `cc-standard-vi-conflicts-of-interest.md`
  - prerequisite: `cc-code-of-ethics.md`

- card: `cc-standard-vii-responsibilities-as-cfa-institute-member-or-candidate.md`
  - prerequisite: `cc-code-of-ethics.md`

- card: `cc-gips-claim-compliance-basics.md`
  - prerequisite: `cc-standard-iii-c-d-e-suitability-performance-confidentiality.md`

- card: `cc-material-info-and-dissemination-delay.md`
  - prerequisite: `cc-standard-ii-a-material-nonpublic.md`
