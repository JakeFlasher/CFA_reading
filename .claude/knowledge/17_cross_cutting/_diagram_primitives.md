# ASCII Diagram Primitives — Subcorpus 17 (Ethics & Cross-Cutting)

This file holds reusable ASCII diagrams that 17 cards instantiate.
Each primitive has:

- a unique `<!-- primitive: <name> -->` HTML-comment header
  (machine-readable; no `source:` suffix in the registry file);
- a fenced code block whose lines are at most **80 columns**;
- a short rationale paragraph describing when to use it.

Cards instantiate a primitive by literal copy with the comment as the
first line inside the fence:

    ```
    <!-- primitive: <name> source: _diagram_primitives.md -->
    <verbatim primitive body>
    ```

The linter checks both the canonical primitive and the card's
instantiation hash (`scripts/kb/lint_cards.py --check-primitives`).
PRIM-001 flags overwide primitives; PRIM-002 flags drift between an
instantiation and the canonical form; PRIM-003 flags overwide diagram
lines anywhere in a card; PRIM-005 flags name collisions across
subcorpora (none of the six names below appear in 01 / 03 / 05 / 06 /
07 / 08 / 09 primitives); PRIM-006 flags banned fence languages.

The 6 primitives below cover the canonical 17 ethics set. Each is
prose-supporting decision structure, not quantitative; ethics
primitives illustrate qualitative branching, hierarchy, or flow.

1. `ethics-standards-hierarchy` — the four-layer nesting of Code →
   Standards I-VII → Guidance → Recommended Procedures. Cards that
   distinguish what is normatively binding from what is best practice
   instantiate this to anchor the distinction visually.
2. `ethics-applicability-gate` — yes/no decision flow for
   whether a given Standard applies to a fact pattern. Used by case
   cards and by Standards that have explicit applicability predicates
   (e.g., II.A's two-predicate gate, I.B's "professional activities"
   scope test).
3. `ethics-conflict-flow` — disclose-or-recuse decision
   flow for VI.A / VI.B / VI.C. The diagram shows the three sequential
   gates (identify, disclose, recuse-if-needed) without quantifying
   conflict magnitudes.
4. `ethics-material-info-gate` — the two-predicate gate for
   Standard II.A: information must be both MATERIAL and NON-PUBLIC to
   trigger the prohibition. The mosaic-theory carve-out appears as an
   explicit branch off the "non-public" predicate.
5. `ethics-gips-compliance-flow` — the firm-wide-claim-compliance flow
   for Reading 59 GIPS basics. The diagram shows the all-or-nothing
   firm-level claim and the carve-out boundary (no partial-firm
   claims). No return-attribution methodology, no composite-rebuilding
   detail.
6. `ethics-action-response-tree` — supervisor's detect / prevent /
   report decision tree for IV.C and the whistleblower's escalation
   path for IV.A. Used by the IV-cluster cards to anchor the
   reporting-obligation structure.

Authoring requirement (forward): every primitive in this registry
must be instantiated by at least one authored 17 card by AC-11 closure.
`ethics-material-info-gate` is mandatorily instantiated by
`cc-standard-ii-a-material-nonpublic`. `ethics-gips-compliance-flow`
is mandatorily instantiated by `cc-gips-claim-compliance-basics`.

## Primitives

<!-- primitive: ethics-standards-hierarchy -->
```
+--------------------------------------------------------------+
|  Code of Ethics (six principles; preamble obligation)        |
|  +--------------------------------------------------------+  |
|  |  Standards I-VII (binding conduct requirements)        |  |
|  |  +--------------------------------------------------+  |  |
|  |  |  Guidance (CFA Institute interpretive commentary)|  |  |
|  |  |  +--------------------------------------------+  |  |  |
|  |  |  | Recommended Procedures (diligence evidence)|  |  |  |
|  |  |  +--------------------------------------------+  |  |  |
|  |  +--------------------------------------------------+  |  |
|  +--------------------------------------------------------+  |
+--------------------------------------------------------------+
   Binding ^                                          Best-     v
   force   |                                          practice
           |    REQUIRES / PROHIBITS / PERMITS          marker  |
           |               ^                                    |
           |               | (binding)                          |
           |               | RECOMMENDS marker                  |
                          (best-practice)
```

The Code at the top is the highest authority (Members and Candidates
MUST adopt it). Standards below it are binding conduct requirements.
Guidance interprets the Standard but is binding only to the extent it
traces back to Standard text. Recommended Procedures are best-practice
diligence evidence, NOT mandatory rules; presenting a Recommended
Procedure as mandatory is a CR6 paraphrase violation.

<!-- primitive: ethics-applicability-gate -->
```
                 +-------------------------+
                 | Does the fact pattern   |
                 | involve a Member or     |
                 | Candidate?              |
                 +-----------+-------------+
                             |
                  +----------+----------+
                  |                     |
                 yes                    no
                  |                     |
                  v                     v
        +-------------------+   +-----------------+
        | Is the conduct in |   | Code/Standards  |
        | professional      |   | do not apply    |
        | activities?       |   | (out of scope)  |
        +---------+---------+   +-----------------+
                  |
        +---------+---------+
        |                   |
       yes                  no
        |                   |
        v                   v
  +---------------+    +---------------------------+
  | Map to        |    | Personal-conduct fallback:|
  | controlling   |    | I.D Misconduct may still  |
  | Standard      |    | apply if conduct reflects |
  | (I.A..VII.B)  |    | adversely on integrity    |
  +---------------+    +---------------------------+
```

Use this primitive when a card body addresses whether a Standard
governs a given fact pattern. The yes-yes branch leads to the
controlling-Standard mapping; the yes-no branch reminds the reader
that I.D Misconduct applies even to personal-life conduct that
reflects adversely on professional integrity.

<!-- primitive: ethics-conflict-flow -->
```
            +-----------------------------+
            | Identify potential conflict |
            | (employment, ownership,     |
            |  compensation, referral)    |
            +--------------+--------------+
                           |
                           v
            +-----------------------------+
            | VI.A: Disclose conflict to  |
            | clients and employer in     |
            | plain language?             |
            +--------+----------+---------+
                     |          |
                    yes         no  ----> VIOLATION VI.A
                     |
                     v
            +-----------------------------+
            | VI.B: Will the conflict     |
            | give priority to            |
            | personal/firm transactions? |
            +--------+----------+---------+
                     |          |
                     no         yes ----> RECUSE / restructure
                     |
                     v
            +-----------------------------+
            | VI.C: Is the conflict a     |
            | referral relationship?      |
            +--------+----------+---------+
                     |          |
                     no         yes ----> disclose fee terms
                     |
                     v
                  Conflict managed
```

Use this primitive when a card addresses the VI cluster. The three
sequential gates correspond to VI.A / VI.B / VI.C. Each gate has a
violation path (disclosure failure under VI.A; client-priority
inversion under VI.B; undisclosed referral fee under VI.C).

<!-- primitive: ethics-material-info-gate -->
```
              +-------------------------------+
              | Information about issuer      |
              +---------------+---------------+
                              |
              +---------------+---------------+
              |                               |
              v                               v
     +-----------------+              +-------------------+
     | MATERIAL?       |              | NON-PUBLIC?       |
     | (reasonable     |              | (not disseminated |
     |  investor would |              |  through public   |
     |  consider it    |              |  channels)        |
     |  important)     |              +---------+---------+
     +--------+--------+                        |
              |                                 |
        +-----+-----+                +----------+----------+
        |           |                |                     |
       yes          no              yes                   no
        |           |                |                     |
        |   (no II.A trigger)        |    (no II.A trigger)
        |                            |
        +-------------+--------------+
                      |
                      v
        +-------------------------------+
        | Both predicates true →        |
        | II.A PROHIBITS acting OR      |
        | causing others to act on the  |
        | information.                  |
        |                               |
        | Mosaic-theory CARVE-OUT:      |
        | analyst-derived non-material  |
        | + public mosaic remains       |
        | PERMITTED.                    |
        +-------------------------------+
```

Use this primitive in `cc-standard-ii-a-material-nonpublic`
(mandatory instantiation per AC-3). Both predicates must be true for
II.A to trigger; the mosaic-theory branch is the most-tested carve-out
in CFA L1 ethics questions.

<!-- primitive: ethics-gips-compliance-flow -->
```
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

Use this primitive in `cc-gips-claim-compliance-basics` (mandatory
instantiation per AC-3). The diagram scopes strictly to R59
claim-compliance basics; the explicit out-of-scope bracket reminds the
reader that attribution depth lives in future-15.

<!-- primitive: ethics-action-response-tree -->
```
        +-------------------------------------+
        | Observe potential Standards         |
        | violation by colleague / subordinate|
        +-----------------+-------------------+
                          |
              +-----------+-----------+
              |                       |
         supervisor?               subordinate?
              |                       |
              v                       v
   +-------------------+    +-------------------+
   | IV.C: Detect /    |    | IV.A: Loyalty     |
   | prevent /         |    | analysis required |
   | document          |    +---------+---------+
   +---+-----+---------+              |
       |     |              +---------+---------+
       |     |              | Conduct unlawful  |
       |     |              | OR unethical?     |
       v     v              +----+---------+----+
   detect  prevent               |         |
   (review (training,            no        yes
   logs)   firewall)             |         |
       |     |                   v         v
       v     v                +-----+    +--------+
   +-------------------+      | Stay |   | Whistle|
   | Escalate to       |      | with |   | -blow  |
   | compliance officer|      | duties|  | first  |
   | if pattern found  |      +------+   | inter- |
   +-------------------+                 | nally  |
                                         +--------+
```

Use this primitive in the IV.A and IV.C cards. The dual-path structure
shows the supervisor's IV.C detect/prevent path on the left and the
subordinate's IV.A loyalty-vs-whistleblower path on the right. The
escalation step (compliance officer for IV.C; internal whistleblowing
first for IV.A) reflects the recommended-procedure language in Vol.6.
