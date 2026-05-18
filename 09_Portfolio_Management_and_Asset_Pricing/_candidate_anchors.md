# 09 Portfolio Management & Asset Pricing — Candidate Add-On Anchors (Closed Vertical Extension)

**Status:** subcorpus 09 is CLOSED (24 cards authored across continuation plan v3 Round 7; AGREE_WITH_CHANGES_APPLIED). Anchored on CFA L1 Vol.6 R48-R51 + Cochrane 2005 Asset Pricing (asset-pricing-theory extension) + Pedersen 2015 Efficiently Inefficient (market-efficiency / active-management extension). The per-09 FM006 stance vocabulary admits `{primary-cfa, primary-cochrane, primary-pedersen, supporting-only}`.

**Sourcing goal — CB-FOCUSED scope per CB-Relevance Review Round 2 (Codex AGREE_WITH_CHANGES, 2026-05-18):**

The 09 add-on is RETAINED at LOW/MED priority. Justification narrowed to **CB-arb portfolio implementation** — Grinold + Kahn 2e covers sizing, risk budgeting, breadth / IC / IR mechanics, and multi-factor risk-model integration that the existing 09 Pedersen 2015 anchor does NOT (Pedersen covers arbitrage economics and the efficient-inefficient framing, not the portfolio-construction implementation layer). For a CB-arb book, the Fundamental Law of Active Management (IC × √Breadth = IR) is load-bearing for position-sizing across the convertible universe.

**Codex review verdict:** AGREE_WITH_CHANGES_APPLIED (CB-Relevance Round 2, 2026-05-18). KEEP — LOW/MED priority. Note: the matrix `subcorpora: 09, 15` cell for Grinold+Kahn was originally premised on sharing with 15 Performance & Attribution; since 15 is now DEFERRED, the matrix row when Grinold+Kahn is acquired will record `subcorpora: 09` only. The 15-share annotation is preserved for re-activation if the CB-focus pivot is later reverted.

## Candidates

| # | Author / Title | Target edition | Fallback edition | PDF risk | Primary/Supporting | Notes |
|---|----------------|----------------|------------------|----------|--------------------|-------|
| 1 | Grinold & Kahn — *Active Portfolio Management: A Quantitative Approach for Producing Superior Returns and Controlling Risk* | **2e 1999** (McGraw-Hill, ISBN 9780070248823) | 1e 1995 | LOW (McGraw 1999 era, clean PDF widely circulated) | **primary** (active-management implementation; SHARED with 15) | Equivalent role to Hull in 07 — practitioner-academic depth on the Fundamental Law of Active Management. **Redundancy:** SHARED with 15; not duplicative. |
| 2 | Ang — *Asset Management: A Systematic Approach to Factor Investing* | 2014 (Oxford University Press, ISBN 9780199959327) | n/a | LOW (OUP 2014 era, clean PDF widely circulated) | supporting (factor-investing modern synthesis) | Modern factor-investing synthesis with CFA-aligned exposition. **Redundancy:** broad overlap with Pedersen 2015 (existing primary); supporting only. |
| 3 | Ilmanen — *Expected Returns: An Investor's Guide to Harvesting Market Rewards* | 2011 (Wiley, ISBN 9781119990727) | n/a | LOW (Wiley 2011 era, clean PDF widely circulated) | supporting (practitioner expected-returns) | AQR-style practitioner anchor on cross-asset expected returns. **Redundancy:** broad overlap with Pedersen 2015 on cross-asset risk premia; supporting only. |
| 4 | Markowitz — *Portfolio Selection: Efficient Diversification of Investments* | 2e 1991 (Wiley/Blackwell, ISBN 9781557861085) | 1e 1959 | LOW (older title, clean PDF widely circulated) | supporting (historical primary; mean-variance origin) | The mean-variance origin text. **Redundancy:** CFA L1 covers the substance more cleanly; supporting only for historical citation. |
| 5 | Litterman et al. (Goldman Sachs QRG) — *Modern Investment Management: An Equilibrium Approach* | 2003 (Wiley, ISBN 9780471124108) | n/a | LOW (Wiley 2003 era, clean PDF widely circulated) | supporting (Black-Litterman bridge; shared with 13) | Definitive Black-Litterman reference. **Redundancy:** SHARED with 13 (matrix `subcorpora: 09, 13`); supporting only on 09 — primary on 13 in some BL-augmented cards. |

## Coverage map vs CFA curriculum (v3 closed + L2 / L3 extension)

| CFA reading | Anchor candidate | Notes |
|-------------|------------------|-------|
| L1 Vol.6 R48-R51 (closed) | CFA L1 + Cochrane + Pedersen | v3-closed; 24 cards. |
| L2 Vol.6 R21 (Exchange-Traded Funds: Mechanics and Applications) | Pedersen 2015 + Harris 2003 (cross-link from 14) | ETF mechanics + market design. |
| L2 Vol.6 R22 (Using Multifactor Models) | Cochrane 2005 + Ang 2014 | Multifactor models. |
| L2 Vol.6 R23 (Measuring and Managing Market Risk) | McNeil 2015 (cross-link from 11) | Market risk overlap. |
| L2 Vol.6 R24 (Backtesting and Simulation) | Pedersen 2015 + McNeil 2015 | Backtesting overlap with 11. |
| L3 SS3 R5-R7 (Asset Allocation) | Cross-link to 13 (Maginn MIP, Campbell + Viceira) | AA depth lives in 13. |
| L3 SS8 R18 (Active Equity Investing: Portfolio Construction) | **Grinold + Kahn 2e** | Fundamental Law of Active Management. |
| L3 SS13 R26 (Portfolio Performance Evaluation) | Cross-link to 15 (Bacon, Fischer+Wermers) | Performance depth lives in 15. |

## Acquisition action

1. **Grinold + Kahn 2e (1999)** — primary active-management anchor for CB-arb sizing / IR / breadth. Drop in `09_Portfolio_Management_and_Asset_Pricing/Grinold_Kahn_1999_Active_Portfolio_Management_2ed.pdf` (single physical file; matrix row's `subcorpora` cell records **`09` only** post-CB-pivot 2026-05-18).
2. (Optional) Ang 2014 — supporting factor-investing modern synthesis.
3. (Optional) Ilmanen 2011 — supporting practitioner expected-returns.

After audit, add the Grinold+Kahn row to `_corpus_planning/05_source_matrix.md` with **`subcorpora: 09`** (not `09, 15` — subcorpus 15 is DEFERRED in `deferred_books/15_Performance_and_Attribution/` per the CB-focus pivot) and `primary_or_supporting: primary`. Extend the per-09 FM006 branch to admit `primary-grinold-kahn`. If subcorpus 15 is later re-activated, extend the matrix cell to `09, 15` at that time.

## Do NOT acquire as primary

- **Bodie / Kane / Marcus *Investments*** — undergraduate-level; CFA L1 already covers the same ground.
- **Reilly / Brown *Investment Analysis and Portfolio Management*** — undergraduate-level.
- **Bernstein *The Intelligent Asset Allocator*** — retail-level.
- **Litterman 2003** as primary — Black-Litterman content is more cleanly hosted under 13 (institutional bridge); supporting only on 09.

## Cross-links to closed verticals

- 02 Economics — Romer 5ed (business cycle / consumption-based asset pricing)
- 05 Equity — Damodaran 4ed (cost-of-equity / WACC / DCF; cross-link)
- 11 Risk Management — McNeil 2015 (market-risk overlap)
- 13 Wealth & Institutional — Maginn MIP / Campbell + Viceira (institutional AA)
- 15 Performance & Attribution — Bacon / Fischer+Wermers (performance evaluation; same Grinold + Kahn physical file)
- 17 Cross-cutting — CFA Standards (loyalty / suitability)
