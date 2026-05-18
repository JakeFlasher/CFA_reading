# Source-Role Map — Subcorpus 17 (Ethics & Professional Standards)

Per the v8 plan's AC-1, this file records the per-card primary span,
notes span (if any), Source Stance, ethics source-marker, coverage
verdict, and PROVES/ASSERTS/APPLIES reasoning for every authored 17
card. Each row narrows the matrix-level subcorpora-17 admission for the
CFA L1 combined PDF (line 168) to a per-card Vol.6 page range.

## Vol.6 Reading-level page-span audit (empirical pdftotext verification)

The combined PDF `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf`
places ethics in Vol.6 Study Session 19 (Ethical and Professional
Standards). The Vol.6 internal page numbering (publisher-printed
volume-relative pagination per AC-2.1) places the five Readings as
follows. Anchors verified by `pdftotext -layout` against the combined
PDF (TOC entries at the volume-front lines plus the per-Standard
sub-entries inside Reading 58):

| Reading | Title | Vol.6 span |
|---------|-------|------------|
| 56 | Ethics and Trust in the Investment Profession | pp.255-284 |
| 57 | Code of Ethics and Standards of Professional Conduct | pp.285-304 |
| 58 | Guidance for Standards I-VII | pp.305-490 |
| 59 | Introduction to the Global Investment Performance Standards (GIPS) | pp.491-498 |
| 60 | Ethics Application | pp.499-532 |

Reading 58 is the bulk of the ethics surface; its 14 per-Standard
sub-spans are narrowed below in the per-card rows.

## Source Stance vocabulary (per AC-0 per-17 FM006 branch)

Admitted on subcorpus 17:

- `primary-cfa` — default for normative Standards / Code / GIPS doctrine
  cards anchored on Vol.6 Readings 56-60. Used by 15 of 16 cards.
- `primary-cfa-notes` — reserved for application case cards anchored on
  `notes/CFA_note_2.ocr.pdf` pp.115-117 (Ghosh fact pattern). Used by 1
  of 16 cards (`cc-material-info-and-dissemination-delay`). The
  controlling Standard span on Vol.6 appears in `Supporting sources:`,
  not `Primary raw source:`.

Rejected on subcorpus 17 (enforced by the per-17 FM006 branch in
`scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`):
legacy `{theoretical, practitioner, mixed}`, v3
`{primary-cochrane, primary-pedersen, supporting-only}`, v4
`{primary-damodaran}`, v5 `{primary-penman}`.

## Ethics source-marker vocabulary

Each row carries a marker indicating what the source does with the
card's distilled claim:

- `REQUIRES` — Standard or Code text mandates the conduct as a binding
  obligation.
- `RECOMMENDS` — CFA Institute "Recommended Procedures" subsection
  prescribes the conduct as best practice; not a Standard violation by
  itself, but evidence of diligence/non-diligence.
- `PERMITS` — Standard or guidance explicitly carves out an allowed
  conduct (e.g., personal trading priority IV.B exemptions).
- `PROHIBITS` — Standard text forbids the conduct as a violation.
- `APPLIES` — application example illustrates how a Standard maps to a
  fact pattern.
- `ASSERTS` — non-normative background claim (e.g., historical evolution
  of the Code, regulatory context); ASSERTS is used sparingly and never
  for a Standards-doctrine claim.

The marker convention replaces the math-flavored PROVES/ASSERTS/APPLIES
set used in 01 QM, per Codex Round-1 review (math markers imply
proof-bearing claims; ethics obligations are not proven).

## Coverage verdicts

- `sufficient` — Vol.6 (and notes for case cards) covers the card's
  scope without gaps; the card is fully authorable from the cited spans.
- `thin-defer` — Vol.6 coverage is too sparse for the planned scope; the
  card is collapsed into another card OR deferred to a follow-on plan.
- `collapse-into:<other-card>` — the planned material is folded into
  the named target card; no separate file is authored.

All 16 cards below carry `sufficient`; no thin-defer or collapse-into
verdicts at AC-1 closure. If Codex Batch-N calibration later flags a
card as thin-defer, the verdict is updated here in lockstep.

## Per-card source-role rows (16 cards)

### Batch 0 — Foundations (5 cards)

| Card basename | Primary Vol.6 span | Notes span | Stance | Marker | Verdict | Reason |
|---------------|-------------------|------------|--------|--------|---------|--------|
| `cc-ethics-and-trust.md` | `Vol.6/pp.255-284` (R56 full) | n/a | `primary-cfa` | `ASSERTS` | sufficient | R56 ASSERTS the trust foundation for investment-management profession; non-normative framing (no Standards in R56). |
| `cc-code-of-ethics.md` | `Vol.6/pp.285-304` (R57 full) | n/a | `primary-cfa` | `REQUIRES` | sufficient | R57 REQUIRES adoption of the six Code principles; the Standards I-VII enumeration appears here and is REQUIRED by Code §6. |
| `cc-standard-i-a-b-knowledge-of-law-and-independence.md` | `Vol.6/pp.305-327` (I.A 305-314 + I.B 315-327) | n/a | `primary-cfa` | `REQUIRES` | sufficient | I.A REQUIRES knowledge of and compliance with applicable laws/regulations including the Code/Standards (more-strict-law rule); I.B REQUIRES independence and objectivity in professional activities. Consolidated because the two sub-standards both fall under "Professionalism" and share the recommended-procedures pattern. |
| `cc-standard-i-c-misrepresentation.md` | `Vol.6/pp.328-339` (I.C full) | n/a | `primary-cfa` | `PROHIBITS` | sufficient | I.C PROHIBITS knowingly making misrepresentations relating to investment analysis, recommendations, or actions (including plagiarism and performance-claim misstatements). |
| `cc-standard-i-d-misconduct.md` | `Vol.6/pp.340-342` (I.D full) | n/a | `primary-cfa` | `PROHIBITS` | sufficient | I.D PROHIBITS professional conduct involving dishonesty, fraud, or deceit; reflects adversely on integrity, competence, or reputation. Narrow span (3 pp.); no Batch-0 calibration risk. |

### Batch 1 — Standards II-IV with III split (6 cards)

| Card basename | Primary Vol.6 span | Notes span | Stance | Marker | Verdict | Reason |
|---------------|-------------------|------------|--------|--------|---------|--------|
| `cc-standard-ii-a-material-nonpublic.md` | `Vol.6/pp.343-354` (II.A full) | n/a | `primary-cfa` | `PROHIBITS` | sufficient | II.A PROHIBITS acting or causing others to act on material nonpublic information; mosaic-theory carve-out is documented in the same span. |
| `cc-standard-ii-b-market-manipulation.md` | `Vol.6/pp.355-360` (II.B full) | n/a | `primary-cfa` | `PROHIBITS` | sufficient | II.B PROHIBITS market manipulation through information dissemination (pump-and-dump) and transactional manipulation (wash trades, etc.). |
| `cc-standard-iii-a-b-loyalty-prudence-and-fair-dealing.md` | `Vol.6/pp.361-378` (III.A 361-369 + III.B 370-378) | n/a | `primary-cfa` | `REQUIRES` | sufficient | III.A REQUIRES fiduciary loyalty / prudence / care to clients (priority of client interest); III.B REQUIRES fair dealing in investment recommendations and actions. Consolidated because both sub-standards govern client-facing obligations and share a recommended-procedures pattern. |
| `cc-standard-iii-c-d-e-suitability-performance-confidentiality.md` | `Vol.6/pp.379-395` (III.C 379-386 + III.D 387-391 + III.E 392-395) | n/a | `primary-cfa` | `REQUIRES` | sufficient | III.C REQUIRES suitability analysis before recommendations (with IPS basis for advisory; portfolio-mandate basis for fund management); III.D REQUIRES fair, accurate, and complete performance presentation (GIPS as a recommended procedure here, not a Standard); III.E REQUIRES preservation of client information confidentiality (subject to legal-disclosure overrides). |
| `cc-standard-iv-a-loyalty-to-employer.md` | `Vol.6/pp.396-405` (IV.A full) | n/a | `primary-cfa` | `REQUIRES` | sufficient | IV.A REQUIRES employer loyalty in matters of skill, duty, and reasonable employment expectations; whistleblowing exception carved out for unlawful or unethical conduct. |
| `cc-standard-iv-b-c-additional-comp-and-responsibilities.md` | `Vol.6/pp.406-418` (IV.B 406-409 + IV.C 410-418) | n/a | `primary-cfa` | `REQUIRES` | sufficient | IV.B REQUIRES written-consent disclosure for additional compensation that competes with employer interest; IV.C REQUIRES supervisors to take reasonable steps to detect/prevent violations by subordinates. Consolidated with explicit IV.B-vs-IV.C distinction in the card body (Codex Round-2 directive); the two sub-standards have different surface (compensation arrangements vs supervisory architecture) but share Duties-to-Employers grouping. |

### Batch 2 — Standards V-VII + GIPS + 1 case card (5 cards)

| Card basename | Primary Vol.6 span | Notes span | Stance | Marker | Verdict | Reason |
|---------------|-------------------|------------|--------|--------|---------|--------|
| `cc-standard-v-investment-analysis-diligence.md` | `Vol.6/pp.419-442` (V.A 419-428 + V.B 429-440 + V.C 440-442) | n/a | `primary-cfa` | `REQUIRES` | sufficient | V.A REQUIRES diligence and reasonable basis for analysis/recommendations/actions; V.B REQUIRES communication with clients about investment-process basics, separating fact from opinion, and disclosing material limitations; V.C REQUIRES record retention to support analysis and communications. |
| `cc-standard-vi-conflicts-of-interest.md` | `Vol.6/pp.443-460` (VI.A 443-450 + VI.B 451-456 + VI.C 457-460) | n/a | `primary-cfa` | `REQUIRES` | sufficient | VI.A REQUIRES full and fair disclosure of conflicts that could impair independence/objectivity (personal trading, beneficial ownership, broker arrangements); VI.B REQUIRES client-first priority over personal/firm transactions; VI.C REQUIRES referral-fee disclosure. |
| `cc-standard-vii-responsibilities-as-cfa-institute-member-or-candidate.md` | `Vol.6/pp.461-490` (VII.A 461-468 + VII.B 469-490) | n/a | `primary-cfa` | `REQUIRES` | sufficient | VII.A REQUIRES conduct that does not compromise the reputation or integrity of CFA Institute or its programs (including exam-secrecy obligations); VII.B REQUIRES proper reference to membership, the CFA designation, and the CFA Program. The card title uses the exact CFA label "Responsibilities as a CFA Institute Member or CFA Candidate" per Codex Round-1 correction. |
| `cc-gips-claim-compliance-basics.md` | `Vol.6/pp.491-498` (R59 only) | n/a | `primary-cfa` | `REQUIRES` | sufficient | R59 REQUIRES that any "claim of compliance with GIPS" satisfy the full-firm-scope criterion (no carve-out portfolios). Attribution methodology, composite construction depth, and performance-presentation worked-number drills are explicitly OUT OF SCOPE (deferred to future-15 per DEC-4); the card's `Out of scope:` field names this boundary. |
| `cc-material-info-and-dissemination-delay.md` | `Vol.6/pp.343-354` (II.A supporting only) | `notes/CFA_note_2.ocr.pdf pp.115-116` (primary case fact pattern) | `primary-cfa-notes` | `APPLIES` | sufficient | Ghosh fact pattern (handwritten study-notes annotation) APPLIES Standard II.A to a real-world dissemination-delay scenario. Stance is `primary-cfa-notes` because the card's distinguishing content is the application case, not the Standard text itself; the governing Vol.6/pp.343-354 span appears in `Supporting sources:` as the controlling authority. |

## Allocation summary

| Batch | Count | Card basenames |
|-------|------:|----------------|
| 0 (Foundations) | 5 | cc-ethics-and-trust, cc-code-of-ethics, cc-standard-i-a-b-knowledge-of-law-and-independence, cc-standard-i-c-misrepresentation, cc-standard-i-d-misconduct |
| 1 (Standards II-IV) | 6 | cc-standard-ii-a-material-nonpublic, cc-standard-ii-b-market-manipulation, cc-standard-iii-a-b-loyalty-prudence-and-fair-dealing, cc-standard-iii-c-d-e-suitability-performance-confidentiality, cc-standard-iv-a-loyalty-to-employer, cc-standard-iv-b-c-additional-comp-and-responsibilities |
| 2 (Standards V-VII + GIPS + 1 case) | 5 | cc-standard-v-investment-analysis-diligence, cc-standard-vi-conflicts-of-interest, cc-standard-vii-responsibilities-as-cfa-institute-member-or-candidate, cc-gips-claim-compliance-basics, cc-material-info-and-dissemination-delay |
| **Total** | **16** | (matches DEC-2 = 16 card cap) |

15 of 16 cards declare `Source Stance: primary-cfa`; 1 declares
`primary-cfa-notes`. No card uses Vol.1 (matrix-confirmed Vol.6
location). No card uses a broad Reading-level band (every span is
narrowed within R58 or scoped to R56/R57/R59/R60 single Reading).
