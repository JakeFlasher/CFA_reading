# 06 Fixed Income & Credit — Candidate Add-On Anchors (Closed Vertical Extension)

**Status:** subcorpus 06 is CLOSED (22 cards authored across continuation plan v2 Round 14; AGREE/COMPLETE). Anchored on CFA L1 Vol.5 R41-R46 + Brigo+Mercurio 2ed (interest-rate models) + Crepey+Bielecki+Brigo 2014 (counterparty risk / CDS / XVA) + inherited Hull + Lando from 08. The per-06 FM006 stance vocabulary admits `{primary-cfa, primary-hull, primary-lando, primary-brigo, primary-crepey, supporting-only}`.

**Sourcing goal:** ONE add-on practitioner textbook to widen 06 from "academic-rate-model + counterparty depth" to "cash-bond / practitioner-bond depth" (the bond-trader / fixed-income-analyst's day-to-day toolkit that Brigo+Mercurio's swap-curve-machinery and Lando's credit-machinery don't directly cover at L2 R8-R10 practitioner depth).

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (Round 2, 2026-05-18). Add **Tuckman+Serrat 3e (2011)** — the canonical cash-bond practitioner anchor (Tuckman 4e 2022 has MED-HIGH PDF risk; use 3e).

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Tuckman & Serrat — *Fixed Income Securities: Tools for Today's Markets* | **3e 2011** (Wiley, ISBN 9780470891698) | 2e 2002 | LOW on 3e; MED-HIGH on 4e 2022 (Wiley eBook — NOT a target per Codex R2) | **primary** (cash-bond practitioner) | Equivalent role to Hull in 07 — practitioner-canonical fixed-income textbook. Anchors L2 R8-R10 at practitioner depth. **Redundancy:** complements Brigo+Mercurio (academic rate-models) and Lando (credit) with the cash-bond / OAS / KRD practitioner layer. |
| 2 | Veronesi — *Fixed Income Securities: Valuation, Risk, and Risk Management* | 2010 (Wiley, ISBN 9780470109106) | n/a | LOW (Wiley 2010 era, clean PDF widely circulated) | supporting (academic-practitioner) | Academic-rigor textbook with full derivations (Vasicek, CIR, HJM). **Redundancy:** broad overlap with Brigo+Mercurio on rate-models; supporting only. |
| 3 | Fabozzi (ed.) — *The Handbook of Fixed Income Securities* | 8e 2012 (McGraw-Hill, ISBN 9780071768467) | 7e 2005 | MED (McGraw 2012 era) | supporting (omnibus reference) | Fixed-income encyclopedia — multi-author chapters covering every bond sub-type. **Redundancy:** partial overlap with Tuckman on practitioner content; Fabozzi adds breadth on MBS, ABS, sovereign, structured credit. |
| 4 | Davidson & Levin — *Mortgage Valuation Models: Embedded Options, Risk, and Uncertainty* | 2014 (Oxford University Press, ISBN 9780199998166) | n/a | LOW (OUP 2014 era, clean PDF circulated) | supporting (MBS specialty) | Definitive MBS valuation reference. **Redundancy:** none — MBS specialty slot otherwise empty; only acquire if 06 grows an MBS batch. |
| 5 | Duffie & Singleton — *Credit Risk: Pricing, Measurement, and Management* | 2003 (Princeton University Press, ISBN 9780691090467) | n/a | LOW (Princeton 2003 era, clean PDF widely circulated) | supporting (credit-risk academic) | Academic credit-risk anchor. **Redundancy:** broad overlap with Lando (existing primary); supporting only. |

## Coverage map vs CFA curriculum (v2 closed + L2 extension)

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.5 R41-R46 (closed) | CFA L1 + Hull + Lando + Brigo + Crepey | v2-closed; 22 cards. |
| L2 Vol.4 LM1 (Term Structure and Interest Rate Dynamics) | Tuckman+Serrat 3e Ch.1-4 + Veronesi 2010 Ch.7-8 | Spot/forward curves, term-structure factors. |
| L2 Vol.4 LM2 (Arbitrage-Free Valuation Framework) | Tuckman+Serrat 3e Ch.7-9 + Hull (existing) | Binomial-tree machinery. |
| L2 Vol.4 LM3 (Valuation and Analysis of Bonds with Embedded Options) | Tuckman+Serrat 3e Ch.16-19 + Brigo+Mercurio (existing) | Callable / putable / sinking-fund. |
| L2 Vol.4 LM4 (Credit Analysis Models) | Lando 2004 (existing) + Tuckman+Serrat 3e Ch.20-22 | Reduced-form + structural credit. |
| L2 Vol.4 LM5 (Credit Default Swaps) | Crepey+Bielecki+Brigo 2014 (existing) + Tuckman+Serrat 3e Ch.21 | CDS mechanics + curve. |
| MBS specialty (if pursued) | Davidson+Levin 2014 | OAS / prepayment. |

## Acquisition action

1. **Tuckman + Serrat 3e (2011)** — primary cash-bond practitioner anchor. Drop in `06_Fixed_Income_and_Credit/Tuckman_Serrat_2011_Fixed_Income_Securities_3ed.pdf`.
2. (Optional) Veronesi 2010 — supporting academic-practitioner.
3. (Optional) Fabozzi (ed.) 8e (2012) — supporting omnibus.

After audit, add the Tuckman row to `_corpus_planning/05_source_matrix.md` with `subcorpora: 06` and `primary_or_supporting: primary`. Extend the per-06 FM006 branch to admit `primary-tuckman` for the cash-bond / OAS / KRD extension cards.

## Do NOT acquire as primary

- **Schweser / Kaplan / Wiley Practice Fixed Income prep** — exam prep.
- **Bhansali *Bond Portfolio Investing and Risk Management*** — practitioner but narrow scope; supporting only.
- **Ho & Lee *The Oxford Guide to Financial Modeling*** — outdated for modern term-structure work.
- **Pietersz *PRDC and Cross-Currency Convertibles*** — too narrow, specialty papers.

## Cross-links to closed verticals

- 07 Derivatives — Hull (option pricing for embedded options); Glasserman (Monte Carlo for OAS)
- 08 Convertibles — Calamos / DeSpiegeleer (cross-link from convertibles)
- 09 PM — Cochrane 2005 (factor models for fixed-income)
- 11 Risk Management — McNeil 2015 (interest-rate VaR, IRRBB)
- 04 Corporate Finance — Brealey/Myers/Allen / Tirole (capital structure ↔ credit risk)
