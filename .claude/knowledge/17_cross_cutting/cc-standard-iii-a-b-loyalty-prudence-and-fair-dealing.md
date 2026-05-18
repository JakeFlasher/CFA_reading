---
Use when: applying Standard III.A (Loyalty, Prudence, and Care) — the fiduciary duty to clients including the prudent-investor standard, soft-dollar discipline, and proxy-voting obligations — and Standard III.B (Fair Dealing) — the equal-treatment-across-clients principle covering trade allocation, recommendation dissemination, and IPO-allocation fairness
Primary raw source: CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf Vol.6/pp.361-378
Supporting sources: -
Repo touchpoints:
  - .claude/knowledge/17_cross_cutting/cc-code-of-ethics.md
  - .claude/knowledge/17_cross_cutting/cc-standard-iii-c-d-e-suitability-performance-confidentiality.md
  - .claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investment-policy-statement.md
Out of scope: III.C Suitability, III.D Performance Presentation, III.E Preservation of Confidentiality (sibling card); IV Duties to Employers (Batch 1 sibling); IPS authoring mechanics (existing 09 pm-investment-policy-statement)
Version family: CFA 2022 L1
CFA Relevance: core
Source Stance: primary-cfa
Node type: Definition
edges:
  - depends_on:.claude/knowledge/17_cross_cutting/cc-code-of-ethics.md
  - applies_to:.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-investment-policy-statement.md
deliverable-ready: true
---

# Standard III(A) Loyalty, Prudence, and Care + III(B) Fair Dealing

## Intuition

Standard III.A REQUIRES Members and Candidates to act for the
benefit of their clients with the care, skill, and diligence that a
prudent professional would exercise, and to place client interests
above their employer's and their own. III.A is the fiduciary
anchor of the Standards: the duty operationalizes the trust
framework by REQUIRING client-first conduct in every concrete
decision (trade allocation, security selection, voting, soft-dollar
use, fee disclosure). **Source:** CFA Institute (2022) L1
Vol.6/pp.361-369.

Standard III.B REQUIRES Members and Candidates to deal fairly and
objectively with all clients when providing investment analysis,
making investment recommendations, taking investment actions, or
engaging in other professional activities. "Fairly" does NOT mean
"equally": different fee classes and different account mandates
appropriately receive different treatment. Fairness instead REQUIRES
that the differential treatment be principled (consistent rules,
disclosed in advance) rather than ad hoc (favorable treatment for
one client based on relationship strength rather than mandate or
fee class). **Source:** CFA Institute (2022) L1 Vol.6/pp.370-378.

```
<!-- primitive: ethics-standards-hierarchy source: _diagram_primitives.md -->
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

## Definition

Standard III.A REQUIRES Members and Candidates to: (1) act for the
benefit of their clients and place their clients' interests before
their own and their employer's; (2) use reasonable care and exercise
prudent judgment in client investment activities; (3) act with
loyalty to clients. The Recommended Procedures include submitting
to a written firm policy that defines the prudent-professional
standard, documenting the basis for investment decisions, voting
proxies in the client's interest, applying soft-dollar arrangements
only to research that benefits the client, and disclosing all
relevant compensation arrangements. **Source:** CFA Institute
(2022) L1 Vol.6/pp.361-369.

Standard III.B REQUIRES Members and Candidates to deal fairly and
objectively with all clients when providing investment analysis,
making investment recommendations, taking investment actions, or
engaging in other professional activities. The Recommended
Procedures include having a fair, equitable trade-allocation
procedure (pro-rata across participating accounts, with documented
deviations); disseminating recommendations widely before trading on
them; allocating IPOs by client suitability and pro-rata within
suitability tiers; and disclosing fee differentials so clients
understand how their account compares to other accounts.
**Source:** CFA Institute (2022) L1 Vol.6/pp.370-378.

The fiduciary duty under III.A is mandate-relative: the prudent
professional standard depends on the client's mandate (an aggressive
growth mandate permits higher-volatility positions than a
preservation-of-capital mandate); the prudence test asks what a
prudent professional managing the SAME mandate would do, not what
a prudent professional managing a generic balanced fund would do.
**Source:** CFA Institute (2022) L1 Vol.6/pp.361-369.

## Mathematical Reasoning

The fiduciary triad of III.A (source REQUIRES) operationalizes the
trust foundation into three concrete obligations whose violation
the PCP can adjudicate: loyalty (place client first), prudence
(exercise professional care), care (give attention proportional to
mandate complexity). The Standards' Guidance ties III.A directly to
the Investment Policy Statement (IPS) discipline of subcorpus 09:
the IPS defines the client's mandate; III.A REQUIRES the manager
to honor that mandate in every concrete decision. The
Repo-touchpoints link to `pm-investment-policy-statement.md` is
the cross-vertical anchor. **Source:** CFA Institute (2022) L1
Vol.6/pp.361-369.

The fair-dealing operationalization (source REQUIRES) draws the
line between principled differentiation (allowed) and ad hoc
favoritism (prohibited): a fee-class structure that gives lower
fees to larger accounts is principled because the differentiation
is documented in advance and tied to a quantifiable feature (size);
a "best-clients-only" early-recommendation disclosure is ad hoc
because the differentiation is relationship-based and not tied to
mandate. The principled-vs-ad hoc distinction is the most
exam-tested fair-dealing predicate; the Recommended Procedures
suggest documenting the differentiation rule in writing and
applying it consistently. **Source:** CFA Institute (2022) L1
Vol.6/pp.370-378.

The trade-allocation Recommended Procedures (source RECOMMENDS) for
III.B specify the pro-rata-across-participating-accounts default:
when multiple accounts are simultaneously interested in a security,
the trade is allocated pro-rata across the participating accounts
(by AUM, position size, or other documented metric), with any
deviation from pro-rata documented and justified (e.g., a small
account fully filled because pro-rata would have given it a
non-economic share). The Recommended Procedures do not REQUIRE
pro-rata as a Standard; the violation predicate is unfair-
allocation, which pro-rata satisfies but other documented rules
can also satisfy. **Source:** CFA Institute (2022) L1
Vol.6/pp.373-378.

## See Also

- [`cc-standard-iii-c-d-e-suitability-performance-confidentiality`](cc-standard-iii-c-d-e-suitability-performance-confidentiality.md)
  — III.C, III.D, III.E are the remaining Duties-to-Clients
  sub-standards (suitability analysis, performance presentation,
  preservation of confidentiality); together III.A through III.E
  comprise the full Duties-to-Clients family
- [`pm-investment-policy-statement`](../09_portfolio_management_and_asset_pricing/pm-investment-policy-statement.md)
  — the IPS structure that operationalizes the III.A fiduciary
  duty in practice; the IPS is the client-specific mandate that
  III.A REQUIRES the manager to honor

## Escalate to Raw When

Open CFA L1 Vol.6 Reading 58 Standard III.A section (pp.361-369) and
Standard III.B section (pp.370-378) directly for the full
Application examples, particularly the soft-dollar fact patterns
and the IPO-allocation cases that the card omits for length.
**Source:** CFA Institute (2022) L1 Vol.6/pp.361-378.

- The reader needs the soft-dollar Application detail (when does a
  research expense benefit the client vs. the firm? what
  documentation does the III.A Recommended Procedure recommend?).
  **Source:** CFA Institute (2022) L1 Vol.6/pp.365-369.
- The reader needs the proxy-voting Application detail (when must
  the manager vote with management vs. against? what record
  retention does the Recommended Procedure recommend?). **Source:**
  CFA Institute (2022) L1 Vol.6/pp.365-369.
- The reader needs the IPO-allocation Application detail (the
  classic "hot IPO" cases where pro-rata across all interested
  accounts is impractical because the IPO is oversubscribed by
  10x; how is fair allocation operationalized then?). **Source:**
  CFA Institute (2022) L1 Vol.6/pp.373-378.
