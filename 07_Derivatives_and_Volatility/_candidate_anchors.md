# 07 Derivatives & Volatility — Candidate Add-On Anchors (Closed Vertical Extension)

**Status:** subcorpus 07 is CLOSED (20 cards authored across continuation plan v2 Round 21; AGREE/COMPLETE). Anchored on CFA L1 Vol.5 R45-R46 + inherited Hull + Glasserman from 08 (no dedicated 07 primary PDFs on disk pre-2026-05-18). The per-07 FM006 stance vocabulary admits `{primary-cfa, primary-hull, primary-glasserman, supporting-only}`.

**Sourcing goal:** TWO add-on textbooks to widen 07 from "Hull practitioner + Glasserman MC" to "Gatheral smile/skew depth + Shreve martingale rigor", enabling future extension cards on the volatility surface and the no-arbitrage / change-of-measure machinery.

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (Round 2, 2026-05-18). Two add-ons: **Gatheral 2006** (smile / vol-surface) and **Shreve II 2004** (stochastic-calculus rigor).

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Gatheral — *The Volatility Surface: A Practitioner's Guide* | 2006 (Wiley, ISBN 9780471792512) | n/a | LOW (Wiley 2006 era, clean PDF widely circulated) | **primary** (vol-surface specialty) | Definitive practitioner-academic reference for the vol surface. Anchors extension cards on local vol (Dupire), stochastic vol (Heston, SABR), vol-surface dynamics. **Redundancy:** none — vol-surface specialty slot otherwise empty. |
| 2 | Shreve — *Stochastic Calculus for Finance II: Continuous-Time Models* | 2004 (Springer, ISBN 9780387401010) | Shreve I (Discrete Models) 2004 (ISBN 9780387401003) | LOW (Springer 2004 era, clean PDF widely circulated) | **primary** (martingale rigor) | Equivalent role to Lando in 06 — graduate-rigor anchor for the BSM derivation, Girsanov, risk-neutral pricing, American option theory. **Redundancy:** none — martingale-rigor slot otherwise empty. |
| 3 | Bergomi — *Stochastic Volatility Modeling* | 2016 (Chapman & Hall / CRC, ISBN 9781482244069) | n/a | MED (CRC 2016 era; verify clean PDF) | supporting (modern stochastic vol) | Modern stochastic-vol synthesis post-Heston. **Redundancy:** overlaps Gatheral on Heston/SABR; Bergomi adds rough-vol depth. Supporting only. |
| 4 | Joshi — *The Concepts and Practice of Mathematical Finance* | 2e 2008 (Cambridge University Press, ISBN 9780521514088) | 1e 2003 | LOW (CUP 2008 era, clean PDF widely circulated) | supporting (academic-practitioner bridge) | Strong on the discrete-to-continuous bridge. **Redundancy:** broad overlap with Shreve II on continuous-time foundations; supporting only. |
| 5 | Wilmott — *Paul Wilmott on Quantitative Finance* | 2e 2006 (Wiley, ISBN 9780470018705) — 3-volume set | 1e 2000 | MED (Wiley 2006 era; 3-vol set, large file) | supporting (omnibus quant practitioner) | Comprehensive 3-volume omnibus. **Redundancy:** broad overlap with Hull (existing) + Gatheral + Shreve; supporting only for exotic-option specialty. |
| 6 | Rebonato — *Volatility and Correlation: The Perfect Hedger and the Fox* | 2e 2004 (Wiley, ISBN 9780470091395) | 1e 1999 | LOW (Wiley 2004 era, clean PDF widely circulated) | supporting (correlation / multi-asset vol) | Multi-asset vol / correlation depth. **Redundancy:** partial overlap with Brigo+Mercurio (rate vol); supporting only. |

## Coverage map vs CFA curriculum (v2 closed + L2 extension)

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.5 R45-R46 (closed) | CFA L1 + Hull + Glasserman | v2-closed; 20 cards. |
| L2 Vol.5 LM1 (Pricing and Valuation of Forward Commitments) | Hull (existing) + Shreve II Ch.5-6 | Risk-neutral forward pricing. |
| L2 Vol.5 LM2 (Valuation of Contingent Claims) | Shreve II Ch.4-5 + Hull (existing) | BSM derivation under change of measure. |
| Volatility surface / smile / skew (extension) | Gatheral 2006 Ch.2-7 | Local + stochastic vol; SVI. |
| Stochastic vol depth (extension) | Bergomi 2016 + Gatheral 2006 Ch.7-9 | Heston, SABR, rough vol. |
| Multi-asset derivatives | Rebonato 2e 2004 | Correlation modeling. |

## Acquisition action

1. **Gatheral (2006)** — primary vol-surface anchor. Drop in `07_Derivatives_and_Volatility/Gatheral_2006_The_Volatility_Surface.pdf`.
2. **Shreve II (2004)** — primary martingale-rigor anchor. Drop in `07_Derivatives_and_Volatility/Shreve_2004_Stochastic_Calculus_for_Finance_II.pdf`.
3. (Optional) Joshi 2e (2008) — supporting bridge text.
4. (Optional) Bergomi 2016 — supporting modern stochastic-vol.

After audit, add the Gatheral and Shreve rows to `_corpus_planning/05_source_matrix.md` with `subcorpora: 07` and `primary_or_supporting: primary`. Extend the per-07 FM006 branch to admit `primary-gatheral` and `primary-shreve` for the vol-surface and martingale-rigor extension cards.

## Do NOT acquire as primary

- **Bjork *Arbitrage Theory in Continuous Time*** — overlaps Shreve II; Shreve preferred for the BSM exposition.
- **Karatzas & Shreve *Methods of Mathematical Finance*** — too research-deep; Shreve II is the standard pedagogical reference.
- **Hull *Options, Futures, and Other Derivatives*** as ADDITIONAL row — already on disk via `Convertible_Bonds/classic_pricing_books_english/`.
- **Schweser / Kaplan / Wiley Practice Derivatives prep** — exam prep.
- **Sinclair *Volatility Trading*** — practitioner trading manual; useful supporting but not anchor depth.

## Cross-links to closed verticals

- 06 Fixed Income — Brigo + Mercurio (interest-rate options; cross-link)
- 08 Convertibles — Calamos / DeSpiegeleer / Koziol (vol-surface for CB pricing)
- 09 PM — Cochrane 2005 (option-implied risk-neutral measures)
- 11 Risk Management — McNeil 2015 (delta-gamma-vega VaR)
- 14 Microstructure — Cartea / Jaimungal / Penalva (algorithmic execution of vol arbitrage)
