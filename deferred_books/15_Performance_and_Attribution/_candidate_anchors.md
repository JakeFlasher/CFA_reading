# 15 Performance and Attribution — Candidate Anchor Books

**Status:** subcorpus 15 is empty on disk; no `.claude/knowledge/15_performance_and_attribution/*` cards authored. CFA L1 Vol.6 R59 GIPS basics is bounded to claim-compliance basics per v8 plan DEC-4 — attribution methodology, composite construction depth, return-computation methodology, performance-presentation drill explicitly deferred to subcorpus 15. CFA L3 R26 Portfolio Performance Evaluation is the principal L3 touchpoint. CFA L2 and L3 combined PDFs are matrix-registered as `supporting` for `subcorpora: 13, 15, 16` (matrix rows 226-227).

**Sourcing goal:** 1 practitioner-attribution canon + 1 academic evaluation depth + 1 benchmark-construction reference + 1 return-computation reference + the active-management bridge (Grinold + Kahn, shared with 09).

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (Round 2, 2026-05-18). Bacon 2e (2008) safer than 3e (2023) for PDF availability. Do NOT add Spaulding as primary — duplicative of Bacon/Feibel.

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Bacon — *Practical Portfolio Performance Measurement and Attribution* | **2e 2008** (Wiley, ISBN 9780470059289) | 1e 2004 (ISBN 9780470856796) | LOW on 2e; MED-HIGH on 3e 2023 (Wiley eBook — NOT a target per Codex R2) | **primary** (practitioner attribution standard) | Equivalent role to Damodaran 4ed in 05 — the practitioner canon. Brinson-Hood-Beebower / Karnosky-Singer attribution machinery anchored here. Default anchor for L3 R26 + GIPS R59 attribution depth. **Redundancy:** none. (Note: 3e 2023 has the Wiley-eBook PDF-availability risk Codex flagged; 2e 2008 is the locked target.) |
| 2 | Fischer & Wermers — *Performance Evaluation and Attribution of Security Portfolios* | 2012 (Academic Press / Elsevier, ISBN 9780127444833) | n/a (1ed authoritative) | LOW (Elsevier 2012 era, clean PDF widely circulated) | **primary** (academic evaluation) | Equivalent role to Cochrane 2005 in 09 — academic-rigor depth on factor-based attribution, holdings-based vs returns-based methods, holdings-based skill measures. **Redundancy:** partial overlap with Bacon on attribution; Fischer+Wermers adds academic rigor. |
| 3 | Christopherson, Carino, Ferson — *Portfolio Performance Measurement and Benchmarking* | 2009 (McGraw-Hill, ISBN 9780071496650) | n/a (1ed authoritative) | LOW (McGraw 2009 era, clean PDF circulated) | **primary** (benchmark construction) | Benchmark-construction + manager-evaluation academic-practitioner bridge. Anchor for the benchmark-design and manager-selection cards (L3 R27 Investment Manager Selection cross-link). **Redundancy:** none — benchmark-construction slot otherwise empty. |
| 4 | Feibel — *Investment Performance Measurement* | 2003 (Wiley, ISBN 9780471268499) | n/a | LOW (Wiley 2003 era, clean PDF widely circulated) | **primary** (return-computation reference) | Definitive return-computation reference (TWR vs MWR, geometric vs arithmetic linking, multi-period composite mechanics). Anchor for the return-methodology + GIPS-composite cards. **Redundancy:** partial overlap with Bacon Ch.1 on return computation; Feibel goes deeper. |
| 5 | Grinold & Kahn — *Active Portfolio Management: A Quantitative Approach for Producing Superior Returns and Controlling Risk* | 2e 1999 (McGraw-Hill, ISBN 9780070248823) | 1e 1995 | LOW (McGraw 1999 era, clean PDF widely circulated) | **primary** (active-management bridge; shared with 09) | Fundamental Law of Active Management (IC × √Breadth = IR) — anchors both the 09 active-management cards AND the 15 information-ratio / risk-adjusted-attribution cards. Single source PDF can be cited from both verticals (subcorpora: 09, 15). **Redundancy:** SHARED FILE with 09; not duplicative. |

## Coverage map vs CFA curriculum

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.6 R59 — GIPS basics (claim compliance) | Already in 17 cross-cutting; cross-link from 15 | Per v8 DEC-4. |
| L3 R26 — Portfolio Performance Evaluation | Bacon 2e Pt.I-III + Fischer + Wermers 2012 Pt.II | Brinson + factor-based attribution. |
| L3 R27 — Investment Manager Selection | Christopherson + Carino + Ferson 2009 Pt.III + Grinold + Kahn Ch.4 | Manager evaluation + IR theory. |
| GIPS Composite Construction (deferred from 17 / DEC-4) | Feibel 2003 Pt.II | Composite mechanics. |
| Risk-adjusted performance (Sharpe / IR / Treynor / Sortino / Calmar) | Bacon 2e Ch.4 + Grinold + Kahn Ch.5 | Risk-adjusted ratio derivations. |
| Brinson-Hood-Beebower attribution | Bacon 2e Ch.5 | Single-period attribution. |
| Karnosky-Singer currency attribution | Bacon 2e Ch.6 | Multi-currency attribution. |

## Acquisition action

1. **Bacon 2e (2008)** — primary practitioner anchor. Drop in `15_Performance_and_Attribution/Bacon_2008_Practical_Portfolio_Performance_Measurement_and_Attribution_2ed.pdf`.
2. **Fischer + Wermers (2012)** — primary academic anchor. Drop in `15_Performance_and_Attribution/Fischer_Wermers_2012_Performance_Evaluation_and_Attribution.pdf`.
3. **Christopherson + Carino + Ferson (2009)** — primary benchmark/manager anchor. Drop in `15_Performance_and_Attribution/Christopherson_Carino_Ferson_2009_Portfolio_Performance_Measurement_and_Benchmarking.pdf`.
4. **Feibel (2003)** — primary return-computation anchor. Drop in `15_Performance_and_Attribution/Feibel_2003_Investment_Performance_Measurement.pdf`.
5. **Grinold + Kahn 2e (1999)** — primary active-management anchor (SHARED with 09). Drop in `15_Performance_and_Attribution/Grinold_Kahn_1999_Active_Portfolio_Management_2ed.pdf` (single physical file; matrix row's `subcorpora` cell records `09, 15`).

After audit, register all GOOD/OK rows in `_corpus_planning/05_source_matrix.md` with `subcorpora: 15`. Per v8 DEC-4, when 15 cards are authored, expressly re-open the v8-deferred GIPS attribution / composite-construction scope.

## Do NOT acquire as primary

- **Spaulding *The Handbook of Investment Performance*** — duplicative of Bacon/Feibel; supporting only for the GIPS-operations cards.
- **CFA Institute *Standards of Practice Handbook*** — already covered by 17 cross-cutting; GIPS section can be cross-cited.
- **Schweser / Kaplan / Wiley Practice GIPS books** — exam prep.

## Cross-links to closed verticals

- 09 PM — Pedersen 2015 (alpha + active management; cross-link to Grinold + Kahn)
- 11 Risk Management — McNeil 2015 (risk-adjusted performance; backtesting)
- 17 Cross-cutting / Ethics — CFA Standards Vol.6 R59 GIPS basics
- 14 Microstructure — Harris 2003 (transaction-cost attribution)
- 13 Wealth & Institutional — Maginn MIP (institutional performance evaluation)
