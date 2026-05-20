# Knowledge Base Inventory — CFA_reading

Thin fallback inventory for the distilled, source-backed knowledge base. Primary
discovery is the task-shaped Skills under `.claude/skills/`. Use this file when no
Skill matches or a human needs a one-page topic router.

**Hard-block policy (CLAUDE.md Critical Rule 8, 2026-05-21):** No card under
`.claude/knowledge/<NN>_*/` may cite any PDF residing under `deferred_books/`.
The hard-block spans the 2026-05-18 CB-focus pivot defers (8 non-CB topic
subfolders) and the 2026-05-21 Chinese-CB-filter defers
(`deferred_books/21_SOTA_Acquisitions_2026_Non_China/` — 36 PDFs + 1 HTML).
Enforcement: `scripts/kb/lint_cards.py` DEFER-001 / DEFER-002 +
`scripts/kb/build_manifest.py` `_validate_rows` mirror.

## Subcorpora (mirror the 17 CFA topic areas)

`.claude/knowledge/`:

| Subcorpus | Topic area | Status | Cards | Primary anchor sources |
|---|---|---|------:|---|
| `01_quantitative_methods/` | **Quantitative Methods (+ v14 CB-arb synthesis extension)** | **complete** | **17** | `notes/CFA_note_2.ocr.pdf` (primary anchor for the 13 v7-base cards; OCR'd CFA L1 quantitative-methods chapter, pp.1-20); CFA L1 Vol.1 (supporting reference); ESL 2e (`primary-esl`, 2 v14 cards); Tsay TSA 3e (`primary-tsay`, 1 v14 card); Greene 8e Global Edition 2019 (`primary-greene`, 1 v14 card); Wooldridge Intro 8e + ISLP 2e Python + Tsay Multivariate (supporting / reserved-for-future stances `primary-wooldridge`, `primary-isl`); Wooldridge Cross/Panel 2e SCAN-pending REPLACE-PENDING (`quotable: no`) |
| `02_economics/` | **Economics** | **complete** | **29** | CFA L1 Vol.2 R8-R14 (primary anchor for 6 of 7 Batch 2 cards under `primary-cfa`); `MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf` (primary anchor for 12 Batch 0 micro-foundation cards + 1 Batch 3 cross-cutting card under `primary-mwg`); `Romer_Advanced_Macroeconomics_5ed.pdf` (primary anchor for 9 Batch 1 macro-foundation cards under `primary-romer`); `notes/CFA_note_2.ocr.pdf` Ch.9 (primary anchor for 1 Batch 2 currency-parity card under `primary-cfa-notes`); `Cochrane_Fiscal_Theory_of_the_Price_Level.pdf` + `MasColell_General_Equilibrium_and_Game_Theory.pdf` + `Hart_MasColell_Simple_Adaptive_Strategies_Regret_Matching.pdf` (supporting only) |
| `03_financial_reporting_analysis/` | **FRA (+ v16 Kieso CB-cap + HKICPA standards extension)** | **complete** | **29** | `Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf` (primary anchor for the 10 `primary-penman` cards); CFA L1 Vol.2 Readings 15-16 + Vol.3 Readings 17-26 (primary anchor for the 14 `primary-cfa` cards; supporting anchor for the 10 `primary-penman` cards); `Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf` Ch.16 pp.1253-1258 (primary anchor for the 3 v16 `primary-kieso` cards on issuer-side convertible-bond compound-instrument accounting under IAS 32); `HKICPA_HKAS_32_Financial_Instruments_Presentation_2022.pdf` pp.17-19+pp.33-34 (primary anchor for the v16-Round-2 `primary-hkas32` card on the IAS-32-vs-IFRS-9 classification boundary); `HKICPA_HKFRS_9_Financial_Instruments_2024.pdf` pp.20-23 (supporting anchor on the boundary card; §4.3 Embedded derivatives bifurcation cascade; no primary stance because no accepted card uses HKFRS 9 as Primary per AC-19 orphan rule post-Round-3); `HKICPA_HKFRS_7_Financial_Instruments_Disclosures_2018.pdf` pp.14-15+pp.8-9+pp.21-22 (primary anchor for the v16-Round-2 `primary-hkfrs7` card on the IFRS 7 convertible-disclosure baseline); Robinson + White + Schilit + Stickney admitted as plain supporting per master DEC-7 |
| `04_corporate_finance/` | Corporate Finance | empty | 0 | CFA L1 Vol.4 (anchor TBD) |
| `05_equity/` | **Equity** | **complete** | **24** | `Damodaran_Investment_Valuation_4ed.pdf` (primary anchor for ALL 24 cards); CFA L1 Vol.4 (Readings 36-38, supporting anchor for the 19 CFA-core cards) |
| `06_fixed_income_and_credit/` | **Fixed Income & Credit (+ v15 Tuckman / Davidson+Levin extension)** | **complete** | **36** | CFA L1 Vol.5 (Readings 41-46); `Hull_Options_Futures_and_Other_Derivatives.pdf`; `Lando_Credit_Risk_Modeling.pdf`; `Brigo_Mercurio_Interest_Rate_Models.pdf`; `Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf`; `Wiley Finance ... Tuckman 3rd Edition ...pdf` (primary-tuckman, 8 v15 cash-bond practitioner cards); `[FMA Survey] Davidson, Levin - Mortgage Valuation Models ...pdf` (primary-davidson-levin, 5 v15 MBS specialty cards) |
| `07_derivatives_and_volatility/` | **Derivatives & Volatility** | **complete** | **20** | CFA L1 Vol.5 (Readings 45-46); `Hull_Options_Futures_and_Other_Derivatives.pdf`; `Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf` |
| `08_convertible_bonds/` | **Convertible Bonds (+ v13a/v13b Chinese-CB + v17 sibling-merge + v18 SOTA distillation)** | **complete** | **44** | Calamos 2003; DeSpiegeleer/Schoutens/Van Hulle 2014; Koziol 2004; Philips 1997; Thorp+Kassouf 1967; Zubulake; theoretical anchors Hull, Lando, Glasserman; 安道全 2e/3e + 攻守 1ed (Chinese-market practitioner); v13a/v13b 10 cb-china-* cards (CSRC / SSE / SZSE / Lianhe / NAFMII Dajia / SPC / SJTU Antai / HKEX); v17 sibling-merge 6 strategy cards (饕饕海/优美/定风波); v18 SOTA-distillation 4 cards (SZSE 2025 Guideline 15 + CSDC SH 2023/SZ 2025 + China Galaxy 2025 fund-suitability + Clifford Chance APAC 2e Feb 2025) |
| `09_portfolio_management_and_asset_pricing/` | **PM & Asset Pricing** | **complete** | **24** | CFA L1 Vol.6 (Readings 48-51); `Cochrane_2005_Asset_Pricing_Revised.pdf`; `Pedersen_2015_Efficiently_Inefficient.pdf` |
| `10_behavioral_finance/` | Behavioral Finance | empty | 0 | `Shleifer_2000_Inefficient_Markets.pdf`; `Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf` |
| `11_risk_management/` | Risk Management | **24 cards** (v11 closed Round 8 with 6 Foundations + 11 Market Risk + 3 Credit Risk + 3 Operational Risk = 23; v13a Round-10 added 1 cross-vertical Chinese-CB companion `rm-chinese-cb-default-cohort-attribution.md`; per-11 FM006 stance vocabulary `{primary-cfa, primary-mcneil, primary-cfa-notes}`) | 24 | `11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf` (primary for 18 cards); CFA L1 Vol.6 risk-relevant readings (primary for `rm-risk-objectives-and-tolerance.md`); `notes/CFA_note_2.ocr.pdf` Ch.11 pp.81-88 (5 ledger-mapped notes cards); `06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf` (supporting-only on `rm-portfolio-xva-aggregation.md` per matrix Crepey `06, 11`) |
| `12_alternative_investments/` | Alt Investments | empty | 0 | CFA L1 Vol.6 (raw sources TBD) |
| `13_wealth_and_institutional/` | Wealth & Institutional | empty | 0 | CFA L1 / L3 (TBD) |
| `14_microstructure_and_trading/` | Microstructure & Trading | empty | 0 | TBD |
| `15_performance_and_attribution/` | Performance & Attribution | empty | 0 | TBD |
| `16_esg/` | ESG | empty | 0 | CFA L1 ESG sections (TBD) |
| `17_cross_cutting/` | **Ethics & Professional Standards** | **complete** | **16** | CFA L1 Vol.6 Readings 56-60 (primary anchor for the 15 `primary-cfa` Standards-doctrine cards); `notes/CFA_note_2.ocr.pdf` pp.115-116 (primary anchor for the 1 `primary-cfa-notes` application-case card on the Ghosh dissemination-delay fact pattern; per plan v8 DEC-1, subcorpus 17 hosts both Ethics readings and genuine multi-topic synthesis cards) |

**Total authored: 248 of expected ~320-463 cards** (16 ordinary topics ×
20-28 each, plus optional 0-15 synthesis cards in subcorpus 17).
Subcorpus 08 closure verified Round 4 by Codex; subcorpus 06 closure
verified Round 10 by Codex (per the continuation plan
`plans/cfa-quick-read-kb-plan-v2.md`); subcorpus 07 closure verified
Round 21 by Codex (per `plans/cfa-quick-read-kb-plan-v2.md`); subcorpus
09 closure verified per `plans/cfa-quick-read-kb-plan-v3.md`; subcorpus
01 closure verified per `plans/cfa-quick-read-kb-plan-v7.md`; subcorpus
17 closure verified per `plans/cfa-quick-read-kb-plan-v8.md`; subcorpus
02 closure verified per `plans/cfa-quick-read-kb-plan-v10.md` Round 6;
subcorpus 11 closure verified per `plans/cfa-quick-read-kb-plan-v11.md`
Round 9 (GT-AC-7 final cross-vertical Codex review verdict
AGREE_WITH_CHANGES_APPLIED).
See `STATUS.md` for the roadmap of which subcorpus comes next.

## Skills → subcorpus map

| Skill | Routes to |
|-------|-----------|
| `navigating-cfa-kb/` | Meta-router across all 17 subcorpora — invoked when a question's specialty is unclear |
| `understanding-convertible-bonds/` | Subcorpus 08 — enumerates all 24 cards by relative path and trigger keywords |
| `understanding-fixed-income-and-credit/` | Subcorpus 06 — enumerates all 36 cards by relative path across eight dependency-clean batches plus the v13a Round-10 cross-vertical companion; covers L1 fixed-income / credit core plus rate models, securitization, CDS / counterparty / XVA, key-rate / partial duration, OAS, yield-curve construction (22 curriculum-core cards + 1 v13a `fi-chinese-cb-recovery` companion), and the v15 06 FI extension adds 8 Tuckman-anchored cash-bond practitioner cards (on-the-run / off-the-run, swap-spreads / LIBOR curve, repo / specials, Treasury-futures basis, butterfly / curve trades, term-structure factor models, L2 binomial-tree callable pricing, L2 arbitrage-free valuation) + 5 Davidson+Levin-anchored MBS-specialty cards (prepayment models, burnout / seasoning, OAS calculation depth, CMO tranching, key-rate / effective duration) |
| `understanding-derivatives-and-volatility/` | Subcorpus 07 — enumerates all 20 cards by relative path across four dependency-clean batches; covers derivative anatomy / payoff / parity / no-arbitrage bounds, binomial / BSM / risk-neutral measure / Greeks / delta hedging, implied-vol surface and smile / skew / term-structure, local-vol (Dupire) and stochastic vol (Heston / SABR), Monte Carlo with variance reduction / Euler-Milstein discretization / MC Greek estimation |
| `understanding-portfolio-management-and-asset-pricing/` | Subcorpus 09 — enumerates all 24 cards by relative path across four dependency-clean batches; covers portfolio perspective / return-and-risk / diversification / efficient frontier / CML / CAPM / SML / beta / factor models / systematic-vs-idiosyncratic decomposition / tracking error (CFA-core, batches 1-3) plus multifactor asset pricing / SDF (Cochrane extension) and efficiently-inefficient markets / active-management alpha / cross-sectional anomalies (Pedersen extension, batch 4); also covers IPS / allocation / rebalancing / performance ratios (Sharpe-Treynor-IR) / active-vs-passive / three forms of market efficiency / risk tolerance / LLTTU constraints / investor types |
| `understanding-equity-valuation/` | Subcorpus 05 — enumerates all 24 cards by relative path across four dependency-clean batches; covers intrinsic value / DDM / DCF / FCFE-FCFF / terminal value / WACC + APV / comparable-company analysis / multiples taxonomy (P/E, P/B, EV/EBITDA, P/Sales, sector-specific) / sum-of-parts / cyclicality and cycle adjustment (CFA-core, batches 1-2) plus implied-cost-of-capital foundations / multiples dispersion / cross-sectional multiples distribution / equity-cost-of-capital estimation (CAPM input + Hamada-style bottom-up beta) / private-vs-public valuation with illiquidity discount / share-count and per-share effects (CFA-core, batch 3); plus extension surface on security-level Fama-French construction / value+momentum and quality+low-vol factor scoring / implied cost of capital from market prices (Damodaran's monthly implied-ERP series) / industry+sector factor models (extension, batch 4); all 24 cards anchor on Damodaran 4ed (primary-damodaran stance) with CFA L1 Vol.4 R36-R38 supporting the 19 CFA-core cards |
| `understanding-financial-reporting-analysis/` | Subcorpus 03 — enumerates all 24 cards by relative path across four dependency-clean batches; covers financial-statement objectives / articulation of the four statements / double-entry mechanics / balance-sheet, income-statement, and cash-flow-statement foundations / accrual vs cash accounting (foundations, batch 1) plus IFRS vs US-GAAP framework / inventory cost methods (FIFO / LIFO / weighted average) / long-lived-asset capitalization vs expensing / depreciation and amortization / income-tax accounting and deferred taxes / non-current liabilities including bond effective-interest amortization, lease accounting, and contingent liabilities (standards / mechanics, batch 2) plus financial-analysis techniques / DuPont ratio decomposition (RNOA / FLEV / SPREAD) / earnings-quality and sustainability assessment / reporting-quality framework / financial-statement applications including IFRS 8 / ASC 280 segment reporting (analysis / quality, batch 3); plus extension surface on residual-earnings valuation / earnings-based valuation (abnormal-earnings growth / AEG) / accrual anomaly and factor scoring on accruals / equity-risk and credit-risk inferred from accounting fundamentals / quality-of-financial-statements diagnostics (Penman-anchored extension, batch 4); the 24 cards declare a hybrid Source Stance per `_source_role_map.md` — 14 `primary-cfa` cards anchor on CFA L1 Vol.2 R15-R16 + Vol.3 R17-R26 and 10 `primary-penman` cards anchor on Penman 5ed (Penman Ch.2 / Ch.4 / Ch.5 / Ch.6 / Ch.10 / Ch.12 / Ch.13 / Ch.18 / Ch.19 / Ch.20) |
| `understanding-quantitative-methods/` | Subcorpus 01 — enumerates all 17 cards by relative path across three dependency-clean batches plus the v14 CB-arb-synthesis extension; covers multiple linear regression as a statistical primitive (Gauss-Markov assumption set) + ANOVA `SST = SSR + SSE` partition with the F-statistic `F = MSR / MSE` + goodness-of-fit `R²` and adjusted `R̄²` + AIC/BIC information-criterion model selection (foundations, Batch 0) plus the per-coefficient t-test and overall / partial F-tests + aggregate-residual assumption-violation diagnostics (Breusch-Pagan `n · R²` for heteroskedasticity / Durbin-Watson + Breusch-Godfrey for serial correlation / VIF for multicollinearity) + per-observation influence diagnostics (leverage threshold `h_{ii} > 3(k+1)/n` / studentised residual with `|e*_i| > 2` flag / Cook's-distance combined-influence rule) (inference + diagnostics, Batch 1) plus time-series foundations (deterministic trend models / AR(p) recursion / covariance stationarity / Dickey-Fuller unit-root test via the rearranged regression `Δx_t = b_0 + g_1 · x_{t-1} + ε_t`) + ARCH(1) conditional heteroskedasticity (`ε_t² = a_0 + a_1 · ε_{t-1}² + u_t` + OLS-to-GLS estimator switch) + LASSO penalised regression (`SSE + λ · Σ|b_j|` with simultaneous shrinkage and feature selection) + CART decision trees (root / decision / terminal nodes with binary splits) + PCA dimensionality reduction (standardise → orthogonal PCs → cumulative-explained-variance stopping) + supervised-ML pipeline with train / validation / test partition and K-fold cross-validation (extensions, Batch 2); plus 4 v14 CB-arb synthesis cards (cross-sectional CB-arb factor scoring with ridge / lasso shrinkage, ARCH / GARCH(1,1) conditional volatility for CB underlying-equity vega, panel-data fixed / random effects with Hausman test for cross-issuer factor inference, K-fold OOS signal validation for CB backtest realism); the 13 base cards declare `Source Stance: primary-cfa-notes` and anchor on `notes/CFA_note_2.ocr.pdf` pp.1-20, plus the 4 v14 cards declare `primary-esl` / `primary-tsay` / `primary-greene` per the per-01 7-value FM006 admit-set; CFA L1 Vol.1 supports via the `LOS:` frontmatter field on non-prototype cards per RULE-01-VOL1-NARROW-OR-LOS |
| `understanding-ethics-and-professional-standards/` | Subcorpus 17 — enumerates all 16 cards by relative path across three dependency-clean batches; covers the Ethics & Trust foundation + Code of Ethics + Standards I-VII across four chapters of the standalone ethics volume (Foundations, Standards I-II Professionalism & Capital Markets Integrity, Standards III-IV Duties to Clients & Employers, Standards V-VII + GIPS basics + 1 application case); 15 cards declare `Source Stance: primary-cfa` and anchor on CFA L1 Vol.6 Readings 56-60 (R56 Ethics & Trust pp.255-284; R57 Code & Standards pp.285-304; R58 Guidance for Standards I-VII pp.305-490; R59 GIPS basics pp.491-498; R60 Ethics Application pp.499-532); 1 application-case card (`cc-material-info-and-dissemination-delay`) declares `Source Stance: primary-cfa-notes` and anchors on `notes/CFA_note_2.ocr.pdf` pp.115-116 (the Ghosh dissemination-delay fact pattern) with Vol.6/pp.343-354 as the controlling Standard II.A authority; per v8 DEC-4, GIPS scope is bounded to R59 claim-compliance basics with attribution methodology / composite construction depth / return-computation methodology / performance-presentation drill explicitly deferred to future-15 (Performance & Attribution); the v8 plan's RULE-17-CASE-ANSWER-DISCIPLINE, RULE-17-STANDARDS-VS-GUIDANCE-DISTINCTION, RULE-17-ETHICS-SOURCE-MARKERS (REQUIRES / RECOMMENDS / PERMITS / PROHIBITS / APPLIES / ASSERTS replacing math-flavored PROVES / ASSERTS / APPLIES per Codex Round-1 directive) govern the body |
| `understanding-economics/` | Subcorpus 02 — enumerates all 29 cards by relative path across four dependency-clean batches; covers microeconomic foundations (consumer preference and utility, demand theory with Walrasian/Hicksian/Slutsky, expected-utility theory, Arrow-Pratt risk aversion, production functions, firm profit maximization, rental rate of capital, perfect competition, monopoly with Lerner index, externalities with Pigovian taxation, public goods with Samuelson condition, welfare theorems, aggregation conditions) under `primary-mwg`, macroeconomic foundations (Solow growth with conditional convergence, Ramsey-Cass-Koopmans optimal savings, endogenous growth via AK and Romer-Lucas R&D, real business cycle theory, New Keynesian sticky-price model with Calvo Phillips curve, permanent-income consumption, investment with Tobin's q, Taylor-rule monetary policy with ZLB, Ricardian-equivalence fiscal policy with debt sustainability) under `primary-romer`, CFA L1 exam-depth mechanics (elasticity, AS-AD, business cycles and output gaps, monetary/fiscal policy transmission, currency exchange rates with CIRP/PPP/Mundell-Fleming, commodity-price forecasting, international trade with comparative advantage and BOP) under `primary-cfa` + `primary-cfa-notes`, plus 1 cross-cutting game-theory card under `primary-mwg`; per-02 FM006 stance branch in lint_cards.py and build_manifest.py admits `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` only; 12 fixtures verify admission and rejection; per resolved DEC-4 Batch 0 includes 3 utility-theory bridge cards (`ec-utility-and-choice-under-uncertainty`, `ec-rental-rate-of-capital-microeconomic-foundation`, `ec-risk-aversion-utility-derivation`); per resolved DEC-6 Batch 2 includes `ec-commodity-price-forecasting` which closes the prior 05 equity `future-02 Economics` deferral via cross-link rewrite |

Future per-topic skills follow the NVIDIA pattern: each `SKILL.md` enumerates
its anchor cards and the prompt-keyword triggers that route to it. The
linter's `--check-skills` mode enforces that every authored card appears in
exactly one specialty SKILL.md card table.

## Card frontmatter schema (mandatory)

```
---
Use when: <one-line trigger description>
Primary raw source: <relative-pdf-path> pp.<N-M>
Supporting sources:
  - <relative-pdf-path> pp.<N-M>
  - ...
Repo touchpoints:
  - <other card paths or files>
Out of scope: <what this card explicitly does NOT cover>
Version family: <CFA cycle / book edition>
---
```

Body sections (suggested):

1. Intuition + ASCII diagram (one paragraph + one diagram).
2. Rigorous definition.
3. Mathematical reasoning (with named results, no numerical drill).
4. Cross-references (`## See Also`).
5. `## Escalate to Raw When` — when the card is insufficient and the operator
   should re-open the cited PDF.

## Regenerate

When the FTS5 manifest pipeline lands (analogous to NVIDIA's
`scripts/kb/build_manifest.py`), the regenerate command will be:

```
python3 scripts/kb/build_manifest.py
```

The manifest file (`.claude/kb_manifest.sqlite`) is gitignored.

## Status (post-v11 Round 8 — 11 Risk Management vertical closure)

The v9 plan's Round 1 landed: matrix now carries **31 data rows** (20 → 31; the 11 new rows registered 5 economics + 2 behavioral + 1 risk-management Tier-1 primary anchors plus CFA L2 (2023) and L3 (2022) as `supporting` for `13, 15, 16` only plus the raw-scan `notes/CFA_note_2.pdf` as `quotable: no`). All 10 closed-vertical subcorpora (01, 02, 03, 05, 06, 07, 08, 09, 11, 17) now carry per-subcorpus `_source_role_map.md` files (11 newly authored in v11 with the per-11 FM006 stance `{primary-cfa, primary-mcneil, primary-cfa-notes}`; 02 newly authored in v10; 06/07/08 authored fresh in v9; 09 extended with explicit Cochrane Pt.II→future-01, Pt.III→future-06, Pt.IV→future-09-extension + Pedersen Pt.III/Pt.IV deferrals; 01/03/05/17 unchanged from prior closures). The per-06/07/08 FM006 stance vocabularies (e.g., 06 admits `{primary-cfa, primary-hull, primary-lando, primary-brigo, primary-crepey, supporting-only}`) are enforced in `scripts/kb/lint_cards.py` and `scripts/kb/build_manifest.py`; 66 closed cards' `Source Stance:` lines migrated from legacy `{theoretical, practitioner, mixed}` to the new per-subcorpus vocabularies; legacy stance values removed from the global `ALLOWED_SOURCE_STANCE` set. New SCOPE-001 / SCOPE-002 / SCOPE-003 diagnostics in the linter enforce role-map ↔ card-set symmetry across the 10 closed verticals (activated by default whole-repo lint plus the new `--check-role-maps` mode).

**Ten Codex-verified-complete verticals:** subcorpus 08
(Convertible Bonds), subcorpus 06 (Fixed Income & Credit),
subcorpus 07 (Derivatives & Volatility), subcorpus 09
(Portfolio Management & Asset Pricing), subcorpus 05
(Equity), subcorpus 03 (Financial Reporting & Analysis),
subcorpus 01 (Quantitative Methods), subcorpus 17
(Ethics & Professional Standards), subcorpus 02
(Economics, per v10 Round 6), and subcorpus 11
(Risk Management, per v11 Round 8).
Each has its full card set, specialty SKILL, volume outline,
volume draft, and a final cross-vertical Codex review verdict
of AGREE/COMPLETE (subcorpus 11 returned
AGREE_WITH_CHANGES_APPLIED in the v11 Round 9 GT-AC-7 final
review with one README.md skill-router-count hygiene fix
applied directly by Codex). The historical final-review
verdicts on the prior nine verticals are
(AGREE_WITH_CHANGES_APPLIED for 09 with
three routing-metadata edits applied directly by Codex;
AGREE_WITH_CHANGES_APPLIED for 05 first-batch calibration in
continuation plan v4 Round 8 with eight substantive
REQUIRED_CHANGES applied directly by Codex, followed by an
AGREE/COMPLETE final cross-vertical review in continuation
plan v4 Round 28; AGREE/COMPLETE for 03 in continuation plan
v6 Round 1 final cross-vertical review against the post-
Option-D backing-card-link state where chapter leads in
`volumes/fra-volume-draft.md` resolve to a new auxiliary file
`.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md`
covering all 24 fra-* card basenames across 6 chapter
overview sections; AGREE/COMPLETE for 17 in continuation plan
v8 Round 1 against the 167-card manifest with bounded cross-
links to 09 fiduciary/IPS/performance-ratio cards and 05
cost-of-capital cards, with the 16 cc-* cards covering CFA
L1 Vol.6 Readings 56-60 plus 1 application-case card anchored
on the personal-notes Ghosh fact pattern; per-17 FM006 stance
branch admits {primary-cfa, primary-cfa-notes} only, mirrored
in scripts/kb/build_manifest.py for defense-in-depth; GIPS
scope bounded to R59 claim-compliance basics with attribution
depth deferred to future-15 per DEC-4). AC-34 through AC-49
are verified closed in continuation plan v3 Round 7; AC-50
through AC-66 are verified closed in continuation plan v4
Round 29; AC-67 through AC-83 are verified closed in
continuation plan v6 Round 1 (manifest scaling smoke test
extended to `MIN_CARDS = 136` with the AC-83 03-inclusive
query set adding `accrual`, `inventory`, `deferred tax`,
`cash flow statement`, `reporting quality`, `Penman`,
`DuPont`, `earnings quality`, `IFRS`, `GAAP`; all queries
pass; median latencies well under the DEC-14 50 ms target);
the v8 closure extends `MIN_CARDS = 167` with 13 ethics-
required predicates (`ethics`, `standards`, `fiduciary`,
`GIPS`, `conflict`, `materiality`, `loyalty`, `integrity`,
`confidentiality`, `suitability`, `misrepresentation`,
`nonpublic`, `fair dealing`).

- **Subcorpus 08 — Convertible Bonds (specialty drill).** 34 cards
  (24 v1 base + 10 v13a/v13b Chinese-CB cards), volume outline, volume
  draft, all 13 acceptance criteria verified by Codex AGREE/COMPLETE
  in Round 4 of the original plan. v13a/v13b added the Chinese-CB
  sub-vertical (`cb-china-*` cards anchored on CSRC / SSE / SZSE /
  HKEX practitioner PDFs) under matrix-extended `subcorpora=08`
  authorization. The methodology — gate-first tooling, frontmatter
  schema with `CFA Relevance:` / `Source Stance:` labels,
  Codex-calibrated style guide, deterministic linter, FTS5 manifest —
  is the prototype for the remaining 16 subcorpora.
- **Subcorpus 06 — Fixed Income & Credit (curriculum-core + v15
  Tuckman / Davidson+Levin extension).** 36 cards across eight
  dependency-clean batches plus the v13a Round-10 cross-vertical
  companion: 22 v2 curriculum-core cards (AC-20..AC-27 closed by
  continuation plan v2 Rounds 5-14, Codex AGREE/COMPLETE) plus 1 v13a
  `fi-chinese-cb-recovery` companion plus 13 v15 cards (8
  Tuckman-anchored cash-bond practitioner: on-the-run / off-the-run,
  swap-spreads / LIBOR curve, repo / specials, Treasury-futures basis,
  butterfly / curve trades, term-structure factor models, L2
  binomial-tree callable pricing, L2 arbitrage-free valuation; plus
  5 Davidson+Levin-anchored MBS specialty: prepayment models, burnout
  / seasoning, OAS calculation depth, CMO tranching, key-rate /
  effective duration). Per-06 FM006 admit-set extended 6 → 8 values
  (adds `primary-tuckman`, `primary-davidson-levin`). Includes
  `volumes/cfa-quick-read-fi-volume-outline.md` and
  `volumes/fi-volume-draft.md` (9 chapters, post-Option-D backing-
  card-link pattern with chapter-lead anchors into
  `_chapter_overviews.md#chapter-N-overview`).
- **Subcorpus 07 — Derivatives & Volatility (curriculum-core).**
  20 cards across four dependency-clean batches; AC-28 through
  AC-31 verified closed by Rounds 15-21 of continuation plan v2;
  first-batch Codex calibration returned AGREE_WITH_CHANGES_APPLIED
  (Round 17); full card-set closure verified after task30d
  content-precision repair (Round 19); SKILL / meta-router / INDEX
  promotion (Round 20); volume outline, volume draft, and final
  cross-vertical Codex review (Round 21). Includes
  `volumes/cfa-quick-read-derivatives-volume-outline.md` (AC-31
  task31b) and `volumes/derivatives-volume-draft.md` (AC-31
  task31c).
- **Subcorpus 09 — Portfolio Management & Asset Pricing
  (curriculum-core + targeted theory).** 24 cards across four
  dependency-clean batches (19 CFA-core + 5 extension); AC-34
  through AC-49 verified closed by Rounds 0-7 of continuation
  plan v3. First-batch Codex calibration returned
  AGREE_WITH_CHANGES_APPLIED in Round 4. CFA-core batches 2 and
  3 plus the Cochrane / Pedersen extension batch landed in
  Round 5. Numeric-prose scrub, specialty SKILL, meta-router
  promotion, volume outline, volume draft, and manifest scaling
  smoke-test extension landed in Round 6. Round 7 corrected the
  status surface, scrubbed future-05 boundary leakage from the
  anomalies card and draft, expanded the volume draft to the
  v3 plan-stated size target, and closed AC-48 with Codex final
  cross-vertical review verdict AGREE_WITH_CHANGES_APPLIED (three
  routing-metadata edits applied directly by Codex). Includes
  `volumes/cfa-quick-read-pm-volume-outline.md` (AC-46) and
  `volumes/pm-volume-draft.md` (AC-47, ~87 KB / 6 chapters).
- **Subcorpus 05 — Equity (curriculum-core + Damodaran extension).**
  24 cards across four dependency-clean batches (19 CFA-core +
  5 Damodaran-anchored extension); AC-50 through AC-66 verified
  closed by Rounds 0-29 of continuation plan v4 anchored on
  `Damodaran_Investment_Valuation_4ed.pdf` (1356 pages,
  audit-GOOD) as the primary anchor for ALL 24 cards plus
  CFA L1 Vol.4 Readings R36-R38 as the supporting anchor for
  the 19 CFA-core cards. First-batch Codex calibration returned
  AGREE_WITH_CHANGES_APPLIED in Round 8 with eight substantive
  REQUIRED_CHANGES applied. CFA-core Batch 2 (DCF /
  FCFE-FCFF / terminal value / comparable / SOTP / cyclicality)
  landed in Round 10; CFA-core Batch 3 (implied-cost-of-capital
  foundations / multiples-dispersion / cross-sectional /
  equity-cost estimation / private-vs-public / share-count) in
  Round 13; Damodaran extension Batch 4 (Fama-French /
  value+momentum / quality+low-vol / implied-cost from market
  prices / industry+sector factor models) in Round 16.
  Specialty SKILL `understanding-equity-valuation/SKILL.md`
  authored in Round 20; meta-router and INDEX 05 row promotion
  in Rounds 22-23. Volume outline (AC-63) in Round 24; volume
  draft (AC-64) in Round 25 with three Layer-9 source-fidelity
  repairs in Rounds 26-27. Final cross-vertical Codex review
  (AC-65) returned AGREE/COMPLETE in Round 28 with no
  REQUIRED_CHANGES. Manifest scaling smoke test extension
  (AC-66) and INDEX Status-block promotion landed in Round 29.
  Includes `volumes/cfa-quick-read-equity-volume-outline.md`
  (AC-63) and `volumes/equity-volume-draft.md` (AC-64,
  ~84 KB / 6 chapters).
- **Subcorpus 01 — Quantitative Methods (curriculum-core + v14
  CB-arb-synthesis extension).** 17 cards across three v7 dependency-
  clean batches plus the v14 CB-arb-synthesis extension: 13 v7 base
  cards (4 foundational regression cards in Batch 0 + 4 inference-
  and-diagnostics cards in Batch 1 + 4 supervised-learning extension
  cards in Batch 2, atop the existing prototype
  `qm-multiple-linear-regression-foundations.md`); plus 4 v14 cards
  (cross-sectional CB-arb factor scoring with ridge / lasso shrinkage,
  ARCH / GARCH(1,1) conditional volatility for CB underlying-equity
  vega, panel-data fixed / random effects with Hausman test for
  cross-issuer factor inference, K-fold OOS signal validation for
  CB backtest realism). AC-1 through AC-14 verified closed across
  continuation plan v7 Rounds 0-4; AC-1 through AC-12 of plan v14
  closed across Rounds 0-3 (Codex AGREE_WITH_CHANGES_APPLIED on the
  v14 closure). The 13 v7 base cards anchor on `notes/CFA_note_2.ocr.pdf`
  (the OCR'd CFA L1 quantitative-methods chapter, pp.1-20; audited
  GOOD at 1683.2 cpp) under `primary-cfa-notes` stance; the 4 v14
  cards declare `primary-esl` / `primary-tsay` / `primary-greene`
  per the per-01 7-value FM006 admit-set (extended from 3 → 7
  during v14 M2). CFA L1 Vol.1 supports via the `LOS:` frontmatter
  field on non-prototype cards per RULE-01-VOL1-NARROW-OR-LOS. The
  vertical adds a seven-primitive ASCII registry
  (`regression-scatter-and-fit`, `residual-vs-fitted-plot`,
  `anova-decomposition-box`, `hypothesis-test-tail-regions`,
  `influence-leverage-plot`, `autocorrelation-decay`,
  `model-selection-penalty-curve`) and the
  `understanding-quantitative-methods` SKILL router. Includes
  `volumes/cfa-quick-read-quantitative-methods-volume-outline.md`
  and `volumes/qm-volume-draft.md` (3 v7 chapters + 1 v14 CB-arb
  synthesis chapter, post-Option-D backing-card-link pattern,
  TRANS-001 per-card identity coverage). The manifest scaling smoke
  test floor advanced 151 (v7) → 235 (v14 +4 qm-required predicates)
  → 248 (current, after v15 06 FI extension also landed); the
  qm-required predicate set covers `multiple regression`, `ANOVA`,
  `heteroskedasticity`, `influence leverage`, `model selection`,
  `stationarity`, `LASSO`, `principal components`, plus 4 v14
  CB-arb-specific predicates (`ridge / lasso`, `GARCH`, `panel`,
  `K-fold cross-validation`).
- **Subcorpus 03 — Financial Reporting & Analysis
  (curriculum-core + Penman extension).** 24 cards across
  four dependency-clean batches (14 `primary-cfa` cards
  anchored on CFA L1 Vol.2 Readings 15-16 + Vol.3 Readings
  17-26 + 10 `primary-penman` cards anchored on
  `Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf`).
  AC-67 through AC-83 verified closed across continuation
  plan v5 Rounds 0-21 plus the v6 closure loop. The v6 loop
  recovered from the v5 Round-21 mainline drift circuit
  breaker via the post-Option-D backing-card-link pattern:
  each of the 6 chapter leads in `volumes/fra-volume-draft.md`
  ends with `[Backing card](.../_chapter_overviews.md#chapter-N-overview)`
  resolving to a per-chapter section in the new auxiliary
  file `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md`,
  whose 6 sections cover all 24 fra-* card basenames 1:1
  by topic-paragraph correspondence. Round 0 of the v6 loop
  re-verified AC-81R (AGREE/COMPLETE); Round 1 closed AC-82
  (AGREE/COMPLETE final cross-vertical review with full
  138-card visibility / scoped findings on FRA + 4 named 05
  Equity cards / 5 future-03 disposition rows), AC-83
  (smoke-test extension + INDEX promotion), AC-83A (this
  documentation refresh), and AC-83B (new TRANS-001
  diagnostic in `scripts/kb/lint_cards.py` enforcing the
  one-level backing-card transitivity coverage check).
  Includes `volumes/cfa-quick-read-fra-volume-outline.md`
  (AC-79) and `volumes/fra-volume-draft.md` (AC-81,
  ~80 KB / 6 chapters).

The v2 continuation plan also targeted the 08 cross-link audit
(AC-32) and manifest-scaling profiling (AC-33), both verified
closed before subcorpus 09 began. The v3 continuation plan
extends the manifest scaling smoke test (AC-49) with a 09-aware
query set. The v4 continuation plan extends the manifest scaling
smoke test (AC-66) with a 05-inclusive query set. The v6
continuation plan extends the manifest scaling smoke test
(AC-83) with a 03-inclusive query set (`MIN_CARDS = 136`;
queries `accrual`, `inventory`, `deferred tax`,
`cash flow statement`, `reporting quality`, `Penman`,
`DuPont`, `earnings quality`, `IFRS`, `GAAP`; "03 required,
other subcorpora allowed" encoding for the IFRS/GAAP bridge
terms; median latencies well under DEC-14's 50 ms target).
See `STATUS.md` (repo root) for the full progress report and
roadmap.
