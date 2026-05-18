# 11 Risk Management — Candidate Add-On Anchors (Closed Vertical Extension)

**Status:** subcorpus 11 is CLOSED (23 cards authored across continuation plan v11 Round 8; AGREE_WITH_CHANGES_APPLIED). Anchored on McNeil+Frey+Embrechts QRM 2015 + CFA L1 Vol.6 R51 + `notes/CFA_note_2.ocr.pdf` Ch.11 pp.81-88. The per-11 FM006 stance vocabulary admits `{primary-cfa, primary-mcneil, primary-cfa-notes}` only. Crepey+Bielecki+Brigo at row 172 (matrix) is shared supporting for 06 and 11.

**Sourcing goal:** OPTIONAL add-on practitioner-VaR textbook. McNeil + CFA L1 + notes already provide academic + L1-curriculum + notes-ledger coverage; the gap is on the PRACTITIONER side (FRM-canonical practitioner exposition that bridges between academic McNeil and day-to-day risk-management workflow).

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (Round 2, 2026-05-18). 11 is "mostly complete"; the OPTIONAL add-on is **Jorion *Value at Risk* 3e (2007)** — the practitioner VaR canon used in FRM certification.

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Jorion — *Value at Risk: The New Benchmark for Managing Financial Risk* | 3e 2007 (McGraw-Hill, ISBN 9780071464956) | 2e 2001 | LOW (McGraw 2007 era, clean PDF widely circulated) | **primary** (optional; practitioner VaR canon) | The FRM practitioner anchor on VaR. **Redundancy:** complements McNeil — McNeil is academic, Jorion is practitioner / regulatory-capital workflow. |
| 2 | Hull — *Risk Management and Financial Institutions* | 5e 2018 (Wiley, ISBN 9781119448112) | 4e 2015 | MED (Wiley 2018 era) | supporting (Hull-flavored risk-management) | Hull's own risk-management textbook. **Redundancy:** broad overlap with McNeil + Jorion; supporting only. |
| 3 | Christoffersen — *Elements of Financial Risk Management* | 2e 2012 (Academic Press / Elsevier, ISBN 9780123744487) | 1e 2003 | LOW (Elsevier 2012 era, clean PDF widely circulated) | supporting (academic-practitioner) | Academic-practitioner bridge. **Redundancy:** broad overlap with McNeil on academic side and with Jorion on practitioner side; supporting only. |
| 4 | Embrechts, Klüppelberg, Mikosch — *Modelling Extremal Events for Insurance and Finance* | 1997 (Springer, ISBN 9783540609315) | n/a | LOW (Springer 1997 era, clean PDF widely circulated) | supporting (EVT canon) | The EVT canonical reference. **Redundancy:** complements McNeil Ch.5 EVT background; v11 plan defers full EVT depth to future-01 quant. |
| 5 | Crouhy, Galai, Mark — *The Essentials of Risk Management* | 2e 2014 (McGraw-Hill, ISBN 9780071818513) | 1e 2005 | MED (McGraw 2014 era) | supporting (omnibus practitioner) | Practitioner survey of market / credit / operational / liquidity risk. **Redundancy:** broad overlap with McNeil; supporting only. |

## Coverage map vs CFA curriculum (v11 closed + extension)

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.6 R51 risk-objective / risk-tolerance (closed) | CFA L1 + McNeil + notes | v11-closed; 23 cards. |
| L2 Vol.6 R23 (Measuring and Managing Market Risk) | McNeil (existing) + **Jorion 3e** | L2 anchor; Jorion adds practitioner depth. |
| L2 Vol.6 R24 (Backtesting and Simulation) | McNeil (existing) + Christoffersen 2e | Cross-link to 09. |
| EVT depth (deferred from v11; future-01) | Embrechts / Klüppelberg / Mikosch 1997 | EVT canon. |
| Regulatory capital (Basel III / CCAR; optional future-11 extension) | **Jorion 3e** + Hull 5e | Banking-book risk. |

## Acquisition action

1. **Jorion 3e (2007)** — primary practitioner-VaR add-on. Drop in `11_Risk_Management/Jorion_2007_Value_at_Risk_3ed.pdf`. ONLY acquire if a future 11-extension authoring plan wants practitioner-VaR depth.
2. (Optional) Christoffersen 2e (2012) — supporting academic-practitioner bridge.
3. (Optional) Embrechts / Klüppelberg / Mikosch (1997) — supporting EVT canon (for the future-01 quant-econometrics merge).

After audit, add the Jorion row to `_corpus_planning/05_source_matrix.md` with `subcorpora: 11` and `primary_or_supporting: primary` IF the future-extension plan lands. Extend the per-11 FM006 branch to admit `primary-jorion`.

## Do NOT acquire as primary

- **Allen *Financial Risk Management*** — too FRM-exam-flavored; supporting only.
- **Schweser / Kaplan / Wiley Practice Risk Management prep** — exam prep.
- **Bessis *Risk Management in Banking*** — banking-specific; supporting only if a banking-risk batch is opened.
- **Saunders & Cornett *Financial Institutions Management: A Risk Management Approach*** — banking-textbook level; supporting only.

## Cross-links to closed verticals

- 06 Fixed Income — Brigo + Mercurio (IRRBB; cross-link)
- 07 Derivatives — Hull / Gatheral (delta-gamma-vega risk)
- 09 PM — Pedersen 2015 (efficient-inefficient framing of risk premia)
- 11 self-cross-links: McNeil (existing); 06 Crepey (already supporting on rm-portfolio-xva-aggregation)
- 13 Wealth & Institutional — Maginn MIP (institutional risk objectives)
