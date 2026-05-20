# Project Status — CFA_reading

**Active scope filter (2026-05-21):** Chinese convertible bond market &
investment. Non-Chinese-CB acquisitions deferred to
`deferred_books/21_SOTA_Acquisitions_2026_Non_China/` and hard-blocked from
citation per **CLAUDE.md Critical Rule 8** (enforced by `scripts/kb/lint_cards.py`
DEFER-001 / DEFER-002 + `scripts/kb/build_manifest.py` `_validate_rows` mirror).
After the 2026-05-21 merge pass, the 10 Chinese-CB-direct SOTA acquisitions
were folded into `20_Chinese_Convertible_Bonds_Research/` (existing 9 PDFs
+ 10 new = 19 total; 2 byte-identical duplicates removed; legacy
`21_SOTA_Acquisitions_2026/` folder deleted). See project-scope memory
entry `project_chinese_cb_filter_2026-05-21.md`.

**Last refreshed:** 2026-05-21 (v18 Round 2 — Chinese-CB SOTA distillation full execution: 4 new cb-china-* cards authored, 5 ADD_SUPPORTING amendments + 1 cross-vertical 11 amendment applied, stance-minimal FM006 +4 stances with 11 paired test fixtures, framework refresh in lockstep, MIN_CARDS 264→268, HTML deterministic SHA `ba86bf00...` stable across 2 strict runs, all 135 tests pass + 1 skipped). Subcorpus 08 inventory advances 40→44 cards; aggregate 268 cards across 11 active verticals.
**Active milestone:** **ten Codex-verified-complete verticals + v13a/v13b Chinese-CB sub-vertical extension fully closed + v14 QM extension merge fully closed + v15 06 FI extension merge fully closed + v12 BF Batch 0 mid-state preserved + v16 03 FRA extension merge fully closed (Round 6 final repair point with full 5-card scope; Round-3-through-Round-6 semantic + source-role + local-Source-marker discipline applied across 4 directive-driven repair rounds)**. v16 extends the v6-closed 03 financial-reporting-analysis vertical with 3 Kieso-primary issuer-side convertible-bond compound-instrument-accounting cards (fra-issuer-side-compound-instrument-split, fra-effective-interest-amortization-bond-side, fra-conversion-extinguishment-accounting) anchored on Kieso IFRS 4e Ch.16 pp.1253-1258 (Convertible Debt sub-section) per the sibling v14-03-Kieso provenance PLUS 2 HKICPA-standards-anchored cards (fra-ifrs9-vs-ias32-compound-evolution anchored on HKICPA HKAS 32 paragraph 27 + supporting HKFRS 9 paragraph 4.2.1(a) and 4.3.3; fra-compound-instrument-disclosure-requirements anchored on HKICPA HKFRS 7 paragraphs 8/17/20(a)(i)/25 + HKICPA HKAS 32 paragraphs 28-31 for equity-component separate presentation) re-authored in Round 2 from direct standard PDFs supplied by the user (DEC-11 deferral resolved); Round 3 repaired the directionally-wrong derivative-liability P&L sign in the boundary card, pruned unsupported HKFRS 7 disclosure cells (Level 1/2/3 / §11A-11B / sensitivity / with-and-without-policy fabrications), and removed the orphan `primary-hkfrs9` stance; Rounds 4-6 progressively aligned every local Source marker in the disclosure card + volume §7.5 with the exact paragraphs anchoring each substantive claim, including the equity-component separate-presentation HKAS 32 anchor wherever the equity-section claim appears. Per-03 FM006 stance vocabulary extended from 3-value `{primary-penman, primary-cfa, primary-cfa-notes}` to 6-value `{+primary-kieso, primary-hkas32, primary-hkfrs7}` (post-Round-3 pruning; HKFRS 9 remains a quotable supporting source on the boundary card but has no primary stance because no accepted card uses it as Primary) with AC-5 least-privilege coupling enforced in both validators via the DEC-5 path-(a) generalised dispatch helper. Total inventory: 258 cards across 11 active verticals.

## v13a/v13b Final Closure (Round 18 — Codex AGREE)

The v13a/v13b (Chinese Convertible Bonds Deep Research) plan at `plans/cfa-quick-read-kb-plan-v13-china-cb-deep-research.md` extended the closed 24-card 08 vertical with a deep Chinese-market sub-vertical across 19 rounds (Round 0 discovery → Round 18 final closure). The plan was split per resolved plan-local DEC-2 into v13a (M0-M3 source-activation + card-authoring; interim closure AC-13.1 sealed at Round 17 with Codex GT-AC-7-a verdict AGREE) and v13b (M4-M6 cross-vertical + volume + HTML + final closure; AC-13.2 sealed at Round 18 with Codex GT-AC-7-b verdict AGREE).

**v13a-authored 08 cards (10)**:
1. `cb-china-csrc-disclosure-timing` (R2; primary-csrc anchor CSRC Disclosure Standard No. 60)
2. `cb-china-distressed-workouts` (R4; primary-lianhe-research anchor Lianhe 2025 pp.1-15)
3. `cb-china-default-cohort-attribution` (R5; primary-nafmii-dajia anchor NAFMII Dajia 2024 pp.1-9)
4. `cb-china-no-call-commitments` (R6; primary-anduquan-3ed anchor 安道全 2023 3ed pp.41-45)
5. `cb-china-downward-reset-signaling` (R8; primary-anduquan-3ed)
6. `cb-china-strong-call-game-theory` (R9; primary-anduquan-3ed)
7. `cb-china-exchange-price-limit-suitability-rules` (R12; primary-sse-szse anchor SSE compilation pp.450-498)
8. `cb-china-csdc-settlement-mechanics` (R12; primary-sse-szse anchor SZSE 2022 rule pp.1-14)
9. `cb-china-t-plus-zero-arbitrage` (R13; primary-sjtu-antai anchor C-14 SJTU Antai 2014)
10. `cb-china-hkex-offshore-cb-comparison` (R15; primary-hkex anchor HKEX Main Board Ch.28)

**v13a cross-vertical companions (2)**:
- `rm-chinese-cb-default-cohort-attribution` (R10; subcorpus 11; primary-mcneil anchor McNeil-Frey-Embrechts pp.425-470)
- `fi-chinese-cb-recovery` (R10; subcorpus 06; primary-lando anchor Lando pp.130-200)

**Per-08 FM006 stance vocabulary** extended from 6 (v1) to 13 admitted primary stances + supporting-only (14 total). 7 v13a stance additions: primary-csrc, primary-anduquan-3ed, primary-lianhe-research, primary-nafmii-dajia, primary-sse-szse (first multi-PDF EITHER-OR), primary-sjtu-antai, primary-hkex (second multi-PDF). Lockstep across `scripts/kb/lint_cards.py`, `scripts/kb/build_manifest.py`, `_corpus_planning/07_subcorpus_08_stance_vocabulary.md`.

**RLCR-discovered books** (16 Section-C nominations; 7 acquired): C-1 SPC bond-disputes 2020 + C-3 CSRC Standard No. 60 + C-9 NAFMII Dajia 2024 + C-11 Lianhe 2025 + C-14 SJTU Antai Zhang+Feng 2014 + HKEX Ch.16 + HKEX Ch.28. Remaining 9 stay pending-fetch or deferred to `future-08-china` per AC-5.3.

**Resolved plan-local DECs** (v13a/v13b plan):
- DEC-1: HKEX offshore Chinese-issuer CB scope — RESOLVED include as conditional Batch 9 (acquired R15).
- DEC-2: One-large-plan vs split-plans cadence — RESOLVED split into v13a (M0-M3) + v13b (M4-M6) with AC-13.1 interim + AC-13.2 final.
- DEC-3: Cross-agent re-revision policy on `deferred_books/` snapshot finality — RESOLVED add pre-RLCR preflight (task0).

**Status of `_phase_0_delta_list.md`**: DELETED at Round 18 v13b final closure per AC-13.2 positive test ("transient-artifact convention; deleted at v13b final closure"). The Section A/B/C/D/E history is archived in the round-summary files under `.humanize/rlcr/2026-05-18_22-06-48/`.

**v13b cross-vertical closure (Codex GT-AC-7-b verdict AGREE at Round 18 re-review)**: Round 18 ran the v11 Round 9 AC-20 Phase A/B template:

- **Phase A (08-side cross-vertical consistency)**: 3 v13a 08 cards have live (not planned/deferred) Out-of-scope + See-Also surfaces to their authored siblings — `cb-china-distressed-workouts` ↔ `fi-chinese-cb-recovery` + `cb-china-default-cohort-attribution`; `cb-china-default-cohort-attribution` ↔ `rm-chinese-cb-default-cohort-attribution` + `fi-chinese-cb-recovery`; `cb-china-no-call-commitments` ↔ `cb-china-strong-call-game-theory`. Plus Round 18 cleaned up `cb-china-downward-conversion` references to live sibling `cb-china-downward-reset-signaling`.
- **Phase B (11 + 06 companion-card discipline)**: Per Crepey-precedent, the 2 cross-vertical companion cards anchor on already-admitted per-subcorpus primaries (`rm-chinese-cb-default-cohort-attribution` on `primary-mcneil`; `fi-chinese-cb-recovery` on `primary-lando`) rather than on the Chinese-CB practitioner stances (`primary-nafmii-dajia` / `primary-lianhe-research`) which appear as Supporting only on 11 + 06. This decouples cross-vertical citation from per-subcorpus stance-vocabulary churn. Both companions back-link to their 08 pairs via `[[card-name]]` wiki-syntax (added Round 18) in addition to Markdown-link form. Both companions are listed in their subcorpora's `_chapter_overviews.md` Chapter-3 / Chapter-4 explicit maps with per-card sourced paragraphs.

**Final closure-gate evidence (Round 18 re-verification)**:

- `python scripts/kb/lint_cards.py` → exit 0
- `python scripts/kb/lint_cards.py --check-deps` → exit 0
- `python scripts/kb/lint_cards.py --check-skills` → exit 0
- `python scripts/kb/lint_cards.py --check-style-guide` → exit 0
- `python scripts/kb/lint_cards.py --check-primitives` → exit 0
- `python scripts/kb/check_source_matrix.py` → exit 0
- `python scripts/kb/build_manifest.py --retraction-check` → exit 0 (235 cards: 34 in 08, 24 in 11, 23 in 06, 17 in 01 post-v14)
- `python scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md` → exit 0
- `python scripts/kb/lint_cards.py --check-document volumes/cb-volume-draft.md` → exit 0
- `python scripts/kb/smoke_manifest_scaling.py` → exit 0 (MIN_CARDS=235 post-v14; all 8 cb_required + 8 qm_required FTS5 predicates hit)
- `pytest scripts/kb/tests/ tools/tests/` → 137 passed

**Final HTML deterministic rebuild** (byte-identical SHA256 across two successive `--strict` runs; post-Round-18-fix re-verified at Round 19):
- `cb-book.html`: `a3ed8882f1b05d4670e4490c51c3b638389d2a848033656b61dfb8892ae815c1`
- `volume_manifest.json`: `a6570032609d0e8d9e1afbe34230277db61c65aaff594b486a0b88ac27d6a5e1`

---

 The v10 build added 29 economics cards under the tri-anchor FRA-mirror hybrid design (per-02 FM006 stance branch admits `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}`), 6 economics diagram primitives, per-02 source-role map + dependency-order + style guide, `.claude/skills/understanding-economics/SKILL.md`, `volumes/cfa-quick-read-economics-volume-outline.md` + `volumes/economics-volume-draft.md` + `.claude/knowledge/02_economics/_chapter_overviews.md`, smoke_manifest_scaling.py extended to `MIN_CARDS = 192` with 10 econ-required FTS5 predicates (elasticity, aggregate demand, aggregate supply, monetary policy, fiscal policy, exchange rate, Solow, Phillips, business cycle, comparative advantage), and AC-7.1/AC-11 cross-vertical closure rewriting the 05 equity `future-02 Economics` deferral as a cross-link to `ec-commodity-price-forecasting.md`. The v11 build added 23 risk-management cards across 4 topical chapters (6 Foundations + 11 Market Risk + 5 notes + 6 market-depth + 3 Credit Risk + 3 Operational Risk), 5 risk diagram primitives, per-11 source-role map + dependency-order + style guide, `.claude/skills/understanding-risk-management/SKILL.md`, `volumes/cfa-quick-read-risk-management-volume-outline.md` + `volumes/rm-volume-draft.md` + `.claude/knowledge/11_risk_management/_chapter_overviews.md`, smoke_manifest_scaling.py bumped to `MIN_CARDS = 214` with 10 risk-required FTS5 predicates (VaR, expected shortfall, backtesting, coherent risk, stress test, scenario analysis, hazard rate, default probability, value-added, active return), 4 Track C1 `_chapter_overviews.md` backfill for 05/06/07/09, and AC-20 Phase A/B cross-vertical closure rewriting 5 substantive content-card `future-11` deferrals + ~30 infrastructure `future-11` references as concrete cross-links to authored `rm-*` cards. Named follow-on plans queued: v12 Behavioral Finance vertical (subcorpus 10; Shleifer 2000 + Gennaioli-Shleifer registered); Aggregate-HTML-Book-Bundle infrastructure (multi-volume orchestrator generalizing the 08 cb-book.html pattern to all 10 closed verticals).
**Active branch:** `main`.
**Git head:** see `git log --oneline -1`.

## What is done

Ten topic verticals are now closed end-to-end (34+23+20+24+24+24+17+16+29+24 = 235 cards in the aggregate FTS5 manifest after v13a/v13b Chinese-CB extension and v14 QM extension merge), plus the 08-vertical FRA-pattern closure + interactive HTML book:

- **08 — Convertible Bonds (specialty drill).** AC-1..AC-13 closed in continuation-plan v1 Round 4 (Codex AGREE/COMPLETE). **08-vertical FRA-pattern closure + interactive HTML book**: AC-1..AC-20 of `plans/cb-interactive-html-book-plan.md` closed across Rounds 0-3 (Round 0 = closure-foundation, Round 1 = full plan attempt, Round 2 = Codex-directive repair of 5 builder semantic gaps, Round 3 = Codex-directive repair of 5 more gaps + queued 6.4 cleanup). Authored `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` with the `CHAPTER_OVERVIEW_MAP_V1` explicit chapter→card JSON map (24 cards across 6 topical chapters with `allow_duplicate_card_coverage=true`); added the new `TRANS-002-EXPLICIT-MAP` diagnostic in `scripts/kb/lint_cards.py` as a sibling to `TRANS-001` (FRA path untouched); added 6 chapter-lead `[Backing card]` links to `volumes/cb-volume-draft.md`; instantiated all 6 canonical primitives (`call-payoff`, `put-payoff`, `parity-and-floor`, `conversion-decision`, `cb-cashflow-ladder`, `cb-t-account`) in the appropriate CB cards; built `scripts/kb/_volume_resolver.py` (CardSection dataclass with nested-heading-inclusive section extraction) and `scripts/kb/build_html_volumes.py` (currently ~1924 LOC; original 08-vertical landing was ~1100 LOC and has since accreted cross-vertical extensions — interactive book builder: generalized anchored-card-link parser handling both volume-draft and sibling styles, internal-href integrity scanner with sibling-fallback fixup, cross-subcorpus extraction validated against `.claude/kb_manifest.sqlite` with deduplication, tightened `_safe_href_volume` rejecting all path-traversal escapes, math post-processor mirroring `build_html_cards._mathify_code_blocks`, Markdown-rendered 6.4 out-of-scope aside); shipped `.claude/dist_volumes/cb-book.html` (single-page, zero-JS, CSS-Grid sticky-TOC, `<details>/<summary>` collapsibles, `:target` highlighting, `prefers-color-scheme`, deterministic byte-identical re-builds, all 24 cards inlined, all 6 primitives in `<pre>` blocks, zero unresolved fragment hrefs, 10 deduplicated cross-subcorpus references to 06_fixed_income_and_credit and 07_derivatives_and_volatility) plus `volume_manifest.json` deterministic sidecar; added pytest suites `scripts/kb/tests/test_trans_002_explicit_map.py` (8 fixtures, all green) and `scripts/kb/tests/test_build_html_volumes.py` (36 fixtures, all green); `.claude/dist_volumes/` added to `.gitignore`.
- **06 — Fixed Income & Credit (curriculum-core).** AC-20..AC-27 closed in continuation-plan v2 Round 14 (Codex AGREE/COMPLETE).
- **07 — Derivatives & Volatility (curriculum-core).** AC-28..AC-31 closed in continuation-plan v2 Round 21 (Codex AGREE/COMPLETE).
- **09 — Portfolio Management & Asset Pricing (curriculum-core + Cochrane / Pedersen extensions).** AC-34..AC-49 closed in continuation-plan v3 Round 7 (Codex AGREE_WITH_CHANGES_APPLIED).
- **05 — Equity (curriculum-core + Damodaran extension).** AC-50..AC-66 closed in continuation-plan v4 Round 29 (Codex AGREE/COMPLETE; manifest scaling smoke test extended to `MIN_CARDS = 114`).
- **03 — Financial Reporting & Analysis (curriculum-core + Penman extension).** AC-67..AC-83 closed across continuation-plan v5 Rounds 0-21 plus the v6 closure loop (post-Option-D backing-card-link pattern through `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md`; AC-81R re-verified AGREE/COMPLETE in v6 Round 0; AC-82 final cross-vertical review AGREE/COMPLETE in v6 Round 1; AC-83 manifest scaling smoke test extended to `MIN_CARDS = 136` with the 03-inclusive query set; AC-83A documentation refresh; AC-83B new TRANS-001 backing-card-transitivity diagnostic in `scripts/kb/lint_cards.py` with positive + negative regression tests).
- **01 — Quantitative Methods (curriculum-core anchored on personal-notes OCR + v14 CB-arb synthesis extension).** 13 v7-base cards closed in continuation-plan v7 Round 0 (Codex AGREE/COMPLETE); extended by 4 v14 CB-arb synthesis cards (qm-cb-arb-factor-construction, qm-signal-validation-oos-discipline, qm-volatility-model-garch-multivariate, qm-panel-cb-factor-inference) closed in continuation-plan v14 (merge-sibling-qm-extension) Round 0 (mid-merge Codex AGREE; final 11-gate stack + 137 pytests + AC-3 SHA256 diff-zero invariant all PASS). Total 17 cards. v7 base anchored on `notes/CFA_note_2.ocr.pdf` pp.1-20; v14 extension anchored on ESL 2e + Tsay TSA 3e + Wooldridge Intro 8e + Greene 8e + ISLP 2e Python under per-01 FM006 7-value stance vocabulary `{primary-cfa, primary-cfa-notes, primary-esl, primary-tsay, primary-wooldridge, primary-greene, primary-isl}` with least-privilege coupling enforced via FM006 elif chain in both validators (6 PDF constants ESL_PDF / TSAY_TSA_PDF / TSAY_MULTIVARIATE_PDF / WOOLDRIDGE_INTRO_PDF / GREENE_PDF / ISLP_PDF mirrored across lint and manifest). Tsay Multivariate matrix-registered as supporting-only per AC-5 (no `primary-tsay-multivariate` stance); Wooldridge Cross/Panel 2e matrix-registered SCAN-pending REPLACE-PENDING `quotable: no` (clean MIT Press 2010 publisher PDF required before quotability). 15+ paired test fixtures locked in `scripts/kb/tests/test_fm006_per_vertical_stance.py`. Manifest scaling smoke test bumped to `MIN_CARDS = 235`.
- **02 — Economics (curriculum-core + tri-anchor extension).** 29 cards closed in continuation-plan v10 Round 6 (AC-13 Codex final review verdict; manifest scaling smoke test extended to `MIN_CARDS = 192` with 10 econ-required FTS5 predicates). Decomposes into 12 cards under `primary-mwg` (Batch 0 Micro Foundations: 8 pure micro + 3 utility-theory bridge cards per resolved DEC-4 + 1 aggregation-bridge card), 9 cards under `primary-romer` (Batch 1 Macro Foundations anchored on Romer Advanced Macroeconomics 5ed), 7 cards under `primary-cfa` + `primary-cfa-notes` (Batch 2 L1-Core + Notes covering CFA L1 R8-R14 + Notes Ch.9 currency-and-parity content; includes `ec-commodity-price-forecasting` per resolved DEC-6 closing the prior 05 equity `future-02` deferral), and 1 card under `primary-mwg` (Batch 3 Cross-Cutting game theory). Per-02 FM006 stance branch in lint_cards.py and build_manifest.py admits `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` only; 12 fixtures verify admission and rejection. 6 ASCII diagram primitives authored (supply-demand-equilibrium, indifference-and-budget, solow-accumulation-steady-state, phillips-curve-inflation-unemployment, aggregate-supply-aggregate-demand, exchange-rate-parity-framework). The volume draft uses the TRANS-001 chapter-overviews pattern; the cross-vertical bridge to 05 (equity cycle-adjustment), 09 (CAPM / SDF), and the per-02 BOUNDARY-DISCIPLINE policy preserves no-duplication discipline.
- **17 — Ethics & Professional Standards (curriculum-core anchored on CFA L1 Vol.6).** 16 cards closed in continuation-plan v8 Round 1 (per Codex Round-0 directive after the Round-0 contract's narrower AC-0-only scope was rejected). Anchored on CFA L1 Vol.6 Readings 56-60 (R56 Ethics & Trust pp.255-284, R57 Code & Standards pp.285-304, R58 Guidance for Standards I-VII pp.305-490, R59 GIPS basics pp.491-498, R60 Ethics Application pp.499-532); 15 cards declare `Source Stance: primary-cfa` and 1 application-case card (`cc-material-info-and-dissemination-delay`) declares `Source Stance: primary-cfa-notes` with the controlling Vol.6/pp.343-354 Standard II.A span in `Supporting sources:`; per-17 FM006 stance branch in lint_cards.py and build_manifest.py admits `{primary-cfa, primary-cfa-notes}` only; 10 fixtures verify admission and rejection across all non-admissible stances (the original 3 fixtures plus 7 added in the Round-1 review repair per Codex's REQUIRED_CHANGE). Standalone 4-chapter ethics volume + `understanding-ethics-and-professional-standards` skill router + `_chapter_overviews.md` with TRANS-001 backing-card-link transitivity coverage; manifest scaling smoke test extended to `MIN_CARDS = 167` with 13 ethics-required FTS5 predicates. GIPS scope is bounded to R59 claim-compliance basics per DEC-4; attribution methodology, composite construction depth, and return-computation drill are deferred to future-15. The original draft's mistaken Vol.1 ethics anchor was corrected to Vol.6 per Codex Round-1 verification of the combined-PDF TOC. The 17 directory's broadened semantics ("Ethics & Professional Standards + Cross-cutting Synthesis") allow future genuine multi-topic synthesis cards alongside the ethics doctrine without renaming the directory.
- **11 — Risk Management (curriculum-core + McNeil-Frey-Embrechts QRM extension).** 23 cards closed in continuation-plan v11 across Rounds 0-9 (GT-AC-7 Round-9 Codex final cross-vertical review verdict AGREE_WITH_CHANGES_APPLIED, with one README.md skill-router-count hygiene fix applied directly by Codex; manifest scaling smoke test extended to `MIN_CARDS = 214` with 10 risk-required FTS5 predicates VaR / expected shortfall / backtesting / coherent risk / stress test / scenario analysis / hazard rate / default probability / value-added / active return). Decomposes into 6 Foundations cards under `primary-mcneil` + `primary-cfa` (Batch 0, anchored on McNeil-Frey-Embrechts QRM Ch.1-3 risk-measure axioms / VaR vs ES taxonomy / sensitivity-vs-simulation / risk-type taxonomy + CFA L1 Vol.6 risk-objectives content), 5 Notes-anchored Mechanics cards under `primary-cfa-notes` (Batch 1, anchored on `notes/CFA_note_2.ocr.pdf` Ch.11 pp.81-88: VaR notes / delta-gamma-vega P&L decomposition / backtesting / real-rate-policy-rate / value-added-active-return), 6 Market-Risk Depth cards under `primary-mcneil` (Batch 2, parametric VaR / historical-simulation VaR / Monte Carlo VaR / expected shortfall mechanics / scenario analysis / stress testing), and 6 Credit + Operational cards under `primary-mcneil` (Batch 3, credit-risk-metrics restatement / credit-VaR portfolio / portfolio XVA aggregation with Crepey supporting-only / operational risk basics / integrated firm-wide risk aggregation / operational risk quantification). Per-11 FM006 stance branch in lint_cards.py and build_manifest.py admits `{primary-cfa, primary-mcneil, primary-cfa-notes}` only; 17 fixtures verify admission and rejection (13 lint + 4 manifest mirrors). 5 ASCII diagram primitives authored (var-tail-and-es, pl-distribution-decomposition, scenario-pyramid, risk-aggregation-tree, backtest-failure-cones), all instantiated at least once across the 23 cards. Volume draft is 92,853 bytes (within AC-14's 80-110 KB band; topical 4-chapter structure per AC-13: Foundations / Market Risk / Credit Risk / Operational Risk). Track C1 deliverables: 4 new `_chapter_overviews.md` files for 05/06/07/09 with CHAPTER_OVERVIEW_MAP_V1 JSON blocks unlocking future Aggregate-HTML rendering for those verticals. Cross-vertical closure (AC-20 Phase A/B): 5 substantive content-card future-11 deferrals rewritten with concrete `rm-*` cross-links (eq-intrinsic-value + 4 pm-* cards); ~30 infrastructure future-11 references rewritten across `_style_guide.md` / `_dependency_order.md` / `_source_role_map.md` / SKILL / volume-draft files. Crepey-Bielecki-Brigo Counterparty Risk and Funding registered as supporting-only on `rm-portfolio-xva-aggregation.md` via matrix Crepey row extension from `06` to `06, 11` per resolved DEC-2.

The post-AC-13 v1 history below documents the 08 vertical's original methodology, which is the prototype the subsequent five verticals followed.

### Acceptance criteria — verified

| AC | Title | Verified Round | Evidence |
|----|-------|----------------|----------|
| AC-1 | PDF audit tool exists and rates the cite-scope corpus | 4 (full audit) | `tools/audit_pdf_quality.py`; 12 PDFs+EPUBs rated; SCAN/POOR/OK/GOOD bucketing |
| AC-2 | Source-eligibility matrix at `_corpus_planning/05_source_matrix.md` | 4 (full audit) | `scripts/kb/check_source_matrix.py`; SHA256 + role + audit_rating columns |
| AC-3 | EPUB-blacklist (DEC-2) wired into CLAUDE.md and matrix | 4 (full audit) | Maitland 2022 + 攻守 EPUBs `quotable: no`; linter EPUB-001..003 |
| AC-4 | Card schema linter `scripts/kb/lint_cards.py` | 4 (full audit) | 41 diagnostic codes across 10 categories; 80-case fixture suite |
| AC-5 | First-batch (6 cards) Codex-calibrated | 4 (full audit) | `round-0-codex-calibration.md`; all 13 REQUIRED_CHANGES applied |
| AC-6 | `CFA Relevance:` and `Source Stance:` mandatory on every card | 4 (full audit) | All 24 cards declare both fields |
| AC-7 | `_style_guide.md` derived from Codex calibration | 4 (full audit) | All 6 required subsections present; `--check-style-guide` clean |
| AC-8 | `understanding-convertible-bonds/SKILL.md` + meta-router | 4 (full audit) | Lists all 24 cards; `--check-skills` clean |
| AC-9 | `build_manifest.py` produces atomic SQLite (FTS5) + JSON | 4 (full audit) | 24 cards indexed; atomic publish; SHA-mismatch retraction |
| AC-10 | Volume outline at `volumes/cfa-quick-read-cb-volume-outline.md` | 4 (Codex AGREE/COMPLETE) | Six chapters; every leaf section maps to ≥1 backing card |
| AC-11 | `_diagram_primitives.md` library | 4 (full audit) | 6 primitives (call/put payoff, parity-and-floor, conversion-decision, cb-cashflow-ladder, cb-t-account) |
| AC-12 | `_dependency_order.md` graph | 4 (full audit) | 24 cards in prerequisite order; symmetric DEP-004/DEP-005 enforcement |
| AC-13 | Volume draft at `volumes/cb-volume-draft.md` | 4 (Codex AGREE/COMPLETE) | 6 chapters; every paragraph card-traced; passes `check_volume_citations.py` and `lint_cards.py --check-document` |

### Deliverables

- **24 deliverable-ready cards** at `.claude/knowledge/08_convertible_bonds/`
  (within the 20-28 acceptance band):

  | Batch | Cards |
  |-------|-------|
  | First (Round 0) | cb-bond-anatomy-and-cashflows, cb-conversion-feature-mechanics, cb-parity-and-conversion-value, cb-bond-floor-investment-value, cb-payoff-decomposition-bond-plus-call, cb-conversion-premium |
  | Second (Round 2) | cb-call-and-put-protection, cb-credit-vs-equity-decomposition, cb-mandatory-vs-optional-conversion, cb-issuer-motives, cb-greeks-delta-gamma-vega, cb-arbitrage-strategy, cb-china-trading-mechanics |
  | Third (Round 3) | cb-china-call-redemption-rules, cb-china-downward-conversion, cb-binomial-tree-valuation, cb-credit-spread-machinery, cb-pde-and-free-boundary, cb-default-and-recovery, cb-volatility-surface |
  | Fourth (Round 4) | cb-investor-clientele, cb-monte-carlo-pricing, cb-relative-value-screens, cb-mandatory-and-exotic-structures |

- **Volume outline** at `volumes/cfa-quick-read-cb-volume-outline.md` (6 chapters).
- **Volume draft** at `volumes/cb-volume-draft.md` (6 chapters, ~card-traced).
- **Skill router** at `.claude/skills/understanding-convertible-bonds/SKILL.md`.
- **Meta-router** at `.claude/skills/navigating-cfa-kb/SKILL.md`.
- **FTS5 manifest** at `.claude/kb_manifest.sqlite` + `.claude/kb_manifest.json`
  (gitignored; rebuild with `python scripts/kb/build_manifest.py --retraction-check`).

### Gate-tooling capability matrix

The reusable methodology is encoded in five Python modules under `scripts/kb/`
and `tools/`. All pass deterministically as of the migration snapshot.

| Module | Lines | Role | Diagnostic codes / tests |
|--------|------:|------|-------------------------|
| `scripts/kb/lint_cards.py` | 1187 | Card schema + density + EPUB + numeric heuristic | 41 codes / 32 fixture buckets |
| `scripts/kb/build_manifest.py` | 736 | Atomic SQLite-FTS5 + JSON manifest publish; retraction check | 19 unit tests (mirrors CITE-* invariants) |
| `scripts/kb/check_volume_citations.py` | 295 | Volume-draft analog of DENS-001 | 10 unit tests |
| `scripts/kb/check_source_matrix.py` | 137 | Matrix existence + SHA256 validity | 5 unit tests |
| `tools/audit_pdf_quality.py` | 429 | `pdfinfo` / `pdftotext` text-density rating | 2 unit tests |

Aggregate: **80 fixture/test cases** pass; **6 pytest entry points** discovered;
**0 PytestReturnNotNoneWarning**.

## What is not done

7 of 17 topic areas remain empty placeholders after the v11 plan's
Round 8 closure: 04 Corporate Finance, 10 Behavioral Finance,
12 Alternative Investments, 13 Wealth & Institutional,
14 Microstructure & Trading, 15 Performance & Attribution, 16 ESG.
The 10 closed-vertical subcorpora (01, 02, 03, 05, 06, 07, 08, 09, 11,
17) now all carry per-subcorpus `_source_role_map.md` files (06/07/08
authored in v9 Round 1; 09 extended with explicit Cochrane/Pedersen
boundary-deferral notes; 02 newly authored in v10 with the tri-anchor
MWG/Romer/CFA/CFA-notes design; 11 newly authored in v11 with the
McNeil + CFA L1 + notes hybrid design and the per-11 FM006 stance
branch `{primary-cfa, primary-mcneil, primary-cfa-notes}`; 01/03/05/17
unchanged from prior closures); the per-02/06/07/08/11 FM006 stance
vocabularies are enforced in both validators; SCOPE-001/002/003
diagnostics enforce role-map ↔ card-set symmetry across the 10 closed
verticals; and legacy `{theoretical, practitioner, mixed}` stance
vocabulary has been removed from the global `ALLOWED_SOURCE_STANCE` set.

The source-eligibility matrix at `_corpus_planning/05_source_matrix.md`
now carries **31 data rows** (post-v9 AC-1 closure): the 8 anchors for
the 8 then-closed verticals plus the 11 new rows registered in v9 (5
economics anchors that v10 then consumed for subcorpus 02, 2 behavioral
anchors for future-10, McNeil-Frey-Embrechts QRM that v11 then consumed
for subcorpus 11, Crepey-Bielecki-Brigo extended in v11 from `06` to
`06, 11` per resolved DEC-2, CFA L2 (2023) + L3 (2022) as `supporting`
for `13, 15, 16` only, and the raw-scan `notes/CFA_note_2.pdf` as
`quotable: no`).

The PDF corpus itself is partially organized: convertible-bond books are
under `Convertible_Bonds/`, but the 17-topic directory tree at the repo
root is partially populated (only `02`, `03`, `05`, `06`, `09`, `10`, `11`
folders exist on disk; the rest hold no PDFs yet).

## Methodology — what to copy when starting a new topic

The convertible-bond vertical took 23 RLCR rounds total (Round 0 plan +
Rounds 1-4 deliverable build + Rounds 5-23 defensive [P2] gate-tooling
fixes). The replicable methodology is the gate-first pipeline:

1. **Audit** every PDF in the new topic's cite-scope corpus
   (`tools/audit_pdf_quality.py`); SCAN/POOR PDFs are non-quotable until
   replaced.
2. **Add matrix rows** in `_corpus_planning/05_source_matrix.md` for every
   PDF the new subcorpus will cite (path + format + edition + audit_rating
   + `quotable: yes/no` + `primary_or_supporting` + SHA256).
3. **Author the dependency graph** at
   `.claude/knowledge/<NN>_<topic>/_dependency_order.md` BEFORE writing any
   card (`task8a precedes task8b` in the original plan; gate `--check-deps`
   verifies the DAG and bidirectional graph-vs-on-disk consistency).
4. **Author the diagram primitives library** at `_diagram_primitives.md` so
   ASCII figures are reusable (`task17`; gate `--check-primitives`).
5. **Author the style guide** at `_style_guide.md` derived from a Codex
   calibration round (`task12`; gate `--check-style-guide`).
6. **Author cards in dependency-order batches** of 5-8, each batch ending
   with a Codex calibration round (`task9..task11`).
7. **Author the SKILL.md router** at
   `.claude/skills/<topic-skill>/SKILL.md`; meta-router at
   `navigating-cfa-kb/SKILL.md` already exists.
8. **Build the manifest** atomically (`build_manifest.py
   --retraction-check`); cards with retraction triggers (SHA mismatch,
   missing source, audit-rating downgrade) are downgraded to
   `deliverable_ready: false`.
9. **Author the volume outline** at
   `volumes/cfa-quick-read-<topic>-volume-outline.md`; every leaf section
   maps to ≥1 card by relative path.
10. **Assemble the volume draft** at `volumes/<topic>-volume-draft.md`; every
    non-heading paragraph carries a `**Source:**` marker or anchored
    relative-path link (gate `check_volume_citations.py`).
11. **Final cross-vertical Codex review** via `/humanize:ask-codex` until
    AGREE/COMPLETE.

The gate tooling is **subcorpus-agnostic** — pointing it at a new
subcorpus directory works without code changes, provided the matrix rows
and dependency graph exist.

## Roadmap

The published convertible-bond volume is one of seventeen quick-read books.
The series cap (DEC-3 from the original plan) is the full 17-volume CFA
Level 1 set, with subcorpus 08 retained as the deepest specialty drill.

### Near-term (next 2-3 RLCR loops, post-v11)

- **Subcorpus 10 (Behavioral Finance)**: nominated for v12 (per
  resolved DEC-1 of v10 plan, now next-in-line after v11 closure).
  Matrix-registered primary anchors (Shleifer 2000 Inefficient
  Markets, Gennaioli+Shleifer A Crisis of Beliefs) audited GOOD;
  Hart+Mas-Colell adaptive-strategies is the natural cross-link from
  v10 Batch 3.
- **Aggregate-HTML-Book-Bundle**: cross-vertical infrastructure to
  generalize the 08 `cb-book.html` builder to all 10 closed
  verticals. The four Track C1 `_chapter_overviews.md` files newly
  authored in v11 Round 8 (for 05/06/07/09) plus the pre-existing
  files for 02/03/08/11/17 give the builder explicit chapter→card
  maps for 9 of the 10 closed verticals (01 still uses the simpler
  TRANS-001 pattern via `volumes/qm-volume-draft.md` chapter leads).

### Medium-term (matrix rows registered in v9; subcorpora awaiting first-time authoring)

The subcorpora below have no `.claude/knowledge/<NN>_*/` cards yet (they
were never authored). The v9 plan landed matrix rows for their primary
anchors so their authoring plans can proceed without re-doing the
audit + matrix work.

- 10 Behavioral Finance — Shleifer 2000 + Gennaioli-Shleifer matrix-registered.

Subcorpora 01 / 02 / 03 / 05 / 06 / 07 / 08 / 09 / 11 / 17 are CLOSED (carded) as
of v8 / v9 / v10 / v11; no further entries below for those.

### Long-term (sourcing required first)

- 04 Corporate Finance, 12 Alternative Investments, 13 Wealth &
  Institutional, 14 Microstructure & Trading, 15 Performance &
  Attribution, 16 ESG — no on-disk PDFs identified yet. CFA L2 (2023)
  and L3 (2022) combined PDFs ARE matrix-registered as
  `primary_or_supporting: supporting` for subcorpora `13, 15, 16` only;
  the curriculum-anchored content for 13/15 could open with L2/L3
  authoring patterns once design plans land.

### Cross-vertical work (independent of any single topic)

- **Manifest scaling**: now profiled at the post-v11-Risk-Management card count
  (235 cards post-v14: 34 cb + 23 fi + 20 deriv + 24 pm + 24 equity + 24 fra + 17 qm + 16 ethics + 29 econ + 24 risk).
  The smoke-test driver `scripts/kb/smoke_manifest_scaling.py` runs all
  required-predicate queries (12 legacy AC-33 / AC-49 shared terms +
  7 AC-66 equity-required + 3 AC-66 cross-vertical 05 + 8 AC-83 fra-
  required + 2 AC-83 cross-vertical 03 bridge terms IFRS / GAAP +
  8 v7 AC-10 qm-required + 13 v8 AC-10 ethics-required + 10 v10 AC-10
  economics-required + 10 v11 AC-16 risk-required (VaR, expected
  shortfall, backtesting, coherent risk, stress test, scenario analysis,
  hazard rate, default probability, value-added, active return)) at
  `MIN_CARDS = 214`; all queries pass with median AND max latencies
  well under the DEC-14 50 ms target (most under 0.05 ms on the
  reference hardware). v10 AC-10 + v11 AC-16 negative-test enforcement:
  any required-kind predicate missing its expected subcorpus hit fails
  the script with non-zero exit.
  The AC-33 scaling table immediately below documents the original v2
  6-query historical run; subsequent extensions in AC-49 / AC-66 / AC-83
  / v7 AC-10 / v8 AC-10 / v10 AC-10 / v11 AC-16 are documented in their
  respective rounds.

### AC-33 — Manifest scaling smoke test

Latency semantics (DEC-14 RESOLVED): 50 ms median per query is the
target; 200 ms median per query is the hard investigation threshold.
The canonical smoke-test driver is
`scripts/kb/smoke_manifest_scaling.py`, which queries six shared
terms (`duration`, `delta`, `credit spread`, `volatility`,
`convertible`, `yield curve`) over five timed runs each, joins
`cards_fts` back to `cards`, asserts each query returns at least one
hit from its expected subcorpus, and exits 1 on any failure
(missing manifest, < 66 cards, missing expected-subcorpus hit, or
median latency >= 200 ms).

- Card count: 66 non-index cards.
- Manifest size: 292.0 KB at `.claude/kb_manifest.sqlite`.
- CPU: 12th Gen Intel(R) Core(TM) i9-12900.
- Python: 3.12.12.
- SQLite: 3.52.0.
- Platform: Linux-7.0.3-arch1-2-x86_64-with-glibc2.43.

| query | expected subcorpus | hit subcorpora (count) | total | median-of-5 ms |
|-------|---------------------|------------------------|-------|----------------|
| `duration` | 06 | 06_fixed_income_and_credit: 4 | 4 | 0.02 |
| `delta` | 07 | 07_derivatives_and_volatility: 2, 08_convertible_bonds: 2 | 4 | 0.02 |
| `credit spread` | 06, 08 | 06_fixed_income_and_credit: 2, 08_convertible_bonds: 1 | 3 | 0.02 |
| `volatility` | 07, 08 | 07_derivatives_and_volatility: 5, 08_convertible_bonds: 2 | 7 | 0.02 |
| `convertible` | 08 | 06_fixed_income_and_credit: 21, 07_derivatives_and_volatility: 20, 08_convertible_bonds: 24 | 65 | 0.05 |
| `yield curve` | 06 | 06_fixed_income_and_credit: 2 | 2 | 0.02 |

All six queries return expected-subcorpus hits and median
latencies are well below the 50 ms target. The breadth of
`convertible` hits (65 of 66 cards) reflects cross-references in
06 / 07 cards naming the convertible-bond surface as a related
topic, which is intentional given AC-32's additive cross-link
work; 08 owns the convertible specialty content as expected.

When the corpus grows (new verticals or synthesis cards), re-run
`python scripts/kb/smoke_manifest_scaling.py` and refresh this
table; investigate any query whose median latency reaches or
exceeds 200 ms before AC-33 can re-close at the larger card count.
- **Style-guide reconciliation**: DONE across the 10 closed verticals.
  The shared `_style_guide_common.md` is live and every closed-vertical
  `_style_guide.md` extends it. RULE-ROLE-MAP-COVERAGE was added in
  v9 AC-9 as the latest shared-style-guide rule, with SCOPE-001/002/003
  as its automatic enforcement codes.
- **PDF audit re-run cadence**: a quarterly re-run of
  `tools/audit_pdf_quality.py` against the matrix detects silent file
  corruption / replacement; pipe into the retraction check.
- **Book bundle assembly**: when ≥3 volume drafts are AGREE/COMPLETE,
  assemble a printable bundle (PDF or pandoc-EPUB) — separate plan, not
  in-scope for any single-topic loop.

## Migration notes (this snapshot)

- **Global memory mirrored to `.claude/memory/snapshot/`** and re-seeded
  into `~/.claude/projects/-home-jakeshea-CFA-reading/memory/` on the
  new machine. See `.claude/memory/README.md` for the re-sync procedure.
- **`.humanize/rlcr/2026-05-04_16-59-10/`** is being retired. The 132
  artifacts (round contracts, summaries, reviews) remain in the tree for
  history, but no further rounds will be appended. The new continuation
  plan starts a fresh RLCR loop directory.
- **`.humanize/bitlesson.md`** is preserved — its two lessons
  (`BL-20260504-manifest-source-sha256-defect`,
  `BL-20260504-marker-resolution-check`) accumulate the failure-mode
  patterns from Rounds 0-23 and continue to apply to the next vertical.
- **`scripts/kb/`** + **`tools/`** transfer as-is — they're subcorpus-
  agnostic and the test suite (6 pytest entry points / 80 fixture cases)
  validates them on the new machine.
- **Pre-canonical scaffolding archived to `.archive/pre-canonical-scaffolding-20260503/`**:
  16 kebab-case knowledge dirs (21 broad one-per-topic cards using a
  superseded lowercase `use_when:` schema with web-source citations),
  8 corresponding kebab-case skill routers, 6 pre-canonical
  reference files (`finance_corpus.md`, `sources.yaml`, `web_sources.md`,
  `coverage_matrix.md`, `local_citation_index.md`, references README),
  and 4 pre-canonical hook/script artifacts (`hooks/kb_reminder.sh`,
  `scripts/route_query.py`, `scripts/search_sources.py`,
  `scripts/smoke_test.py`) that wired the UserPromptSubmit hook to the
  archived kebab layout. The `.claude/settings.json` UserPromptSubmit
  hook is now disabled (`"hooks": {}`); a canonical replacement is
  planned as cross-vertical infrastructure in the v2 continuation plan
  (AC-14..AC-19 territory).
  Web-source IDs extracted to a non-quotable lead inventory at
  `_corpus_planning/nonquotable_web_source_leads_20260503.md`. The
  archive scheme follows the subcorpus-08 precedent (untouched archive,
  no in-place rewrite, no mixed schema in active knowledge paths) and
  is enforced by Critical Rule 7 in `CLAUDE.md`. All 9 deterministic
  gates pass clean post-archive (24 cards in 08; 0 cards elsewhere).

---

## v14 QM Extension Merge — Closure Audit Ledger (AC-18)

Round 0 closed at commit `f6f4548`; Round 1 closure-repair at commit `0586539`. Plan: `plans/cfa-quick-read-kb-plan-v14-merge-sibling-qm-extension.md`. Base commit: `81a0028e581384d756bbfe8d4ba7fe3d86a86cba`.

### Accepted files (imported or modified from sibling `../CFA_reading_01_addons` into master)

| Class | Path | Action | Disposition |
|-------|------|--------|-------------|
| QM card (new) | `.claude/knowledge/01_quantitative_methods/qm-cb-arb-factor-construction.md` | imported | filesystem copy from sibling (DEC-3) |
| QM card (new) | `.claude/knowledge/01_quantitative_methods/qm-signal-validation-oos-discipline.md` | imported | filesystem copy from sibling (DEC-3) |
| QM card (new) | `.claude/knowledge/01_quantitative_methods/qm-volatility-model-garch-multivariate.md` | imported | filesystem copy from sibling (DEC-3) |
| QM card (new) | `.claude/knowledge/01_quantitative_methods/qm-panel-cb-factor-inference.md` | imported | filesystem copy from sibling (DEC-3) |
| Per-01 framework | `.claude/knowledge/01_quantitative_methods/_source_role_map.md` | modified | appended v7+ extension section (159 → 308 lines) |
| Per-01 framework | `.claude/knowledge/01_quantitative_methods/_dependency_order.md` | modified | DAG entries for 4 new cards |
| Per-01 framework | `.claude/knowledge/01_quantitative_methods/_chapter_overviews.md` | modified | chapter mentions for 4 new cards |
| Per-01 framework | `.claude/knowledge/01_quantitative_methods/_diagram_primitives.md` | modified | v14 primitives added; sibling content imported |
| Per-01 framework | `.claude/knowledge/01_quantitative_methods/_style_guide.md` | modified | per-card source-budget + CB-arb grounding rules |
| Per-01 skill router | `.claude/skills/understanding-quantitative-methods/SKILL.md` | modified | enumerated 13 → 17 cards |
| Source matrix | `_corpus_planning/05_source_matrix.md` | modified | 7 new rows for QM PDFs (row count 43 → 50; Tsay Multivariate downgraded from sibling's `primary` to `supporting` under the per-01 least-privilege coupling) |
| Validator | `scripts/kb/lint_cards.py` | modified | per-01 FM006 admit-set 2 → 7; ALLOWED_SOURCE_STANCE +5 stances; 6 PDF constants; FM006-COUPLING dispatch tables `_STANCE_PDF_SINGLE` + `_STANCE_PDF_DUAL`; Round 1 plan-terminology cleanup |
| Validator | `scripts/kb/build_manifest.py` | modified | mirror of lint admit-set 2 → 7; ALLOWED_SOURCE_STANCE +5; PDF constants; per-stance coupling branches; Round 1 plan-terminology cleanup |
| Smoke test | `scripts/kb/smoke_manifest_scaling.py` | modified | `MIN_CARDS = 231 → 235` |
| Tests | `scripts/kb/tests/test_fm006_per_vertical_stance.py` | modified | strict superset from sibling (701 → 905 lines, 15+ paired per-01 fixtures + cross-vertical regression) |
| Volume | `volumes/qm-volume-draft.md` | modified | sibling's Chapter 4 "CB-Arb Synthesis" appended to master's Chapters 1-3 (363 → 524 lines) |
| Volume outline | `volumes/cfa-quick-read-quantitative-methods-volume-outline.md` | modified | sibling's v14 outline |
| Cross-vertical | `.claude/knowledge/09_portfolio_management_and_asset_pricing/pm-multifactor-asset-pricing-intuition.md` | modified | added one `Repo touchpoints:` entry pointing to `qm-cb-arb-factor-construction.md` |
| Docs | `STATUS.md` | modified | v14 milestone block; 01 row updated 13 → 17; gate output lines refreshed (231 → 235 / `MIN_CARDS=235`); this closure audit ledger appended |
| Docs | `README.md` | modified | status block (219 → 235; 01 from 13 → 17; v14 closure language) |
| Docs | `.claude/knowledge/INDEX.md` | modified | 01 row + total card count (219 → 235) |

### Preserved-master-authoritative / ignored / not-imported (sibling-modified non-QM files; DEC-2 individual review)

The M0 inventory classified 173 differing entries across 4 buckets. The table below covers every sibling-modified non-QM class outside `.claude/knowledge/01_quantitative_methods/`; full per-file ledger is in `.humanize/rlcr/2026-05-19_12-50-12/m0-evidence-ledger.md`.

| Class | Coverage | Disposition | Reason |
|-------|----------|-------------|--------|
| 02 economics card edits | 15 ec-*.md files differ between repos | **preserve-master-authoritative** | Master is post-Review-Round-17–21; sibling is pre-v13a snapshot. AC-3 SHA256 invariant verifies master content unchanged. |
| 02 economics framework | `_diagram_primitives.md`, `_style_guide.md` | **preserve-master-authoritative** | Same as above. |
| 08 cb-* card edits (non-Chinese) | `cb-arbitrage-strategy`, `cb-conversion-feature-mechanics`, `cb-credit-spread-machinery`, `cb-default-and-recovery`, `cb-greeks-delta-gamma-vega`, `cb-mandatory-and-exotic-structures`, `cb-relative-value-screens`, `cb-volatility-surface` | **preserve-master-authoritative** | Master is v13a/v13b authoritative; sibling is pre-v13a snapshot. |
| 08 cb-china-* card edits | `cb-china-call-redemption-rules`, `cb-china-csrc-disclosure-timing`, `cb-china-downward-conversion`, `cb-china-trading-mechanics` | **preserve-master-authoritative** | Master's post-v13a versions are authoritative; AC-3 invariant. |
| 08 framework | `_chapter_overviews.md`, `_dependency_order.md`, `_source_role_map.md` | **preserve-master-authoritative** | Master has v13a/v13b expanded vocabulary; sibling is pre-Round-15 snapshot. |
| 06 framework | `_chapter_overviews.md`, `_dependency_order.md`, `_source_role_map.md` | **preserve-master-authoritative** | Master is post-v13a (cross-vertical Chinese-CB companion landed); sibling is pre-v13a. |
| 11 framework + cards | `_chapter_overviews.md`, `_dependency_order.md`, `_source_role_map.md`, `rm-backtesting-investment-strategies.md` | **preserve-master-authoritative** | Master has v13a cross-vertical companion `rm-chinese-cb-default-cohort-attribution.md`; sibling lacks it. |
| Skill routers | `understanding-convertible-bonds/SKILL.md`, `understanding-fixed-income-and-credit/SKILL.md`, `understanding-risk-management/SKILL.md` | **preserve-master-authoritative** | Master enumerates v13a/v13b cross-vertical companion cards; sibling routers list fewer cards. |
| Test files | `scripts/kb/tests/test_build_html_volumes.py`, `test_build_manifest.py`, `test_trans_002_explicit_map.py` | **preserve-master-authoritative** | Master is post-v13a; sibling pre-v13a. |
| Plans | `plans/cfa-quick-read-kb-plan-v14-01-qm-cb-arb-synthesis-capstone.md` (sibling-only) | **ignore** | Sibling's own plan file; master tracks its merge plan at `plans/cfa-quick-read-kb-plan-v14-merge-sibling-qm-extension.md`. |
| Transient artifact | `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` (sibling-only) | **not imported (AC-17 exclusion)** | Sibling's pre-Round-15 transient planning ledger; AC-17 forbids import. |
| Transient artifacts | `.humanize/rlcr/2026-05-19_01-07-22/*` (sibling-only) | **not imported (AC-17 exclusion)** | Sibling's RLCR loop outputs. |
| Transient artifacts | `.humanize/skill/2026-05-19_*` (sibling-only) | **not imported (AC-17 exclusion)** | Sibling's Codex consult outputs. |
| Source PDFs | `03_Financial_Reporting_Analysis/` 5 PDFs (master-only) | **preserve-master-authoritative** | Master-only acquisitions; preserve. |
| Source PDFs | `06_Fixed_Income_and_Credit/...Fabozzi handbook.crdownload` (sibling-only partial) | **ignore** | Sibling has incomplete `.crdownload`; master has the completed PDF. |
| Source PDFs | `20_Chinese_Convertible_Bonds_Research/` (master-only subtrees) | **preserve-master-authoritative** | All 9 Chinese-CB source PDFs are master-only; AC-3 invariant verifies SHA256 unchanged. |
| `.gitignore` | sibling-modified | **import-after-review (single line)** | Sibling adds one entry; review confirmed it does not affect this round's work surface. |

### Quantitative deltas

| Metric | Pre-merge | Post-merge | Delta |
|--------|-----------|-----------|-------|
| `_corpus_planning/05_source_matrix.md` data rows | 43 | 50 | +7 |
| Aggregate manifest cards | 231 | 235 | +4 |
| Per-01 cards | 13 | 17 | +4 |
| Per-01 FM006 admit-set size | 2 | 7 | +5 |
| `MIN_CARDS` floor in `smoke_manifest_scaling.py` | 231 | 235 | +4 |
| `.claude/retracted_cards.json` SHA256 | `4f53cda1...` (content `[]`) | `4f53cda1...` (content `[]`) | **unchanged** |
| `.claude/retracted_cards.json` new retraction events | 0 | 0 | **no new retractions** |
| `lint_cards.py` line count | 2160 (pre-merge baseline) | 1998 (post Round 1) | net -162 (Round 0 +135 then Round 0 refactor + Round 1 cleanup -297) |

### Gate commands and exit codes (Round 1 final re-run; AC-15 closure)

All commands run from repo root `/home/jakeshea/CFA_reading`.

```
python3 scripts/kb/lint_cards.py                                                      # exit 0
python3 scripts/kb/lint_cards.py --check-deps                                         # exit 0
python3 scripts/kb/lint_cards.py --check-skills                                       # exit 0
python3 scripts/kb/lint_cards.py --check-style-guide                                  # exit 0
python3 scripts/kb/lint_cards.py --check-primitives                                   # exit 0
python3 scripts/kb/check_source_matrix.py                                             # exit 0
python3 scripts/kb/build_manifest.py --retraction-check                               # exit 0 (235 cards; 17 in 01; zero retractions)
python3 scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md               # exit 0
python3 scripts/kb/lint_cards.py --check-document volumes/qm-volume-draft.md          # exit 0
python3 scripts/kb/smoke_manifest_scaling.py                                          # exit 0 (MIN_CARDS=235; required predicate sets unchanged)
pytest scripts/kb/tests/ tools/tests/                                                 # 137 passed
```

### AC-3 no-downgrade SHA256 diff-zero proof

Pre-merge baseline captured in `.humanize/rlcr/2026-05-19_12-50-12/m0-evidence-ledger.md` (§ "Bucket D1/D2/D3"). Post-merge SHA256 recomputed at end of M6 (Round 0) and re-verified during Round 1 closure; `diff <(M0 baseline SHA256 sorted) <(post-merge SHA256 sorted)` for all v13a/v13b CB paths (13 `cb-china-*.md` cards + `fi-chinese-cb-recovery.md` + `rm-chinese-cb-default-cohort-attribution.md` + 9 Chinese-CB PDFs + `plans/cfa-quick-read-kb-plan-v13-china-cb-deep-research.md`) exits **0**. Zero deletions / zero modifications. The per-08 FM006 admit-set literal text in both validators is path-scoped-unchanged outside the per-01 stance branch. The `cb_required` predicate set in `smoke_manifest_scaling.py` is unchanged in shape.

### AC-19 row-to-card coverage table (path-B exception evidence)

| Matrix row | Cited by (Primary) | Cited by (Supporting) | Stance linked | Stance used by accepted card |
|------------|---------------------|-------------------------|---------------|------------------------------|
| `01_Quantitative_Methods/ESLII_print12_toc.pdf` | qm-cb-arb-factor-construction, qm-signal-validation-oos-discipline | — | primary-esl | YES (Cards 1 + 2) |
| `01_Quantitative_Methods/Analysis of Financial Time Series.pdf` (Tsay TSA 3e) | qm-volatility-model-garch-multivariate | — | primary-tsay | YES (Card 3) |
| `01_Quantitative_Methods/Multivariate Time Series Analysis (Ruey S. Tsay).pdf` | — (supporting-only row) | qm-volatility-model-garch-multivariate | — (no `primary-tsay-multivariate` under least-privilege) | n/a (supporting-only) |
| `01_Quantitative_Methods/Introductory Econometrics A Modern Approach, 8e (Wooldridge).pdf` | — | qm-cb-arb-factor-construction, qm-panel-cb-factor-inference | primary-wooldridge | NO — RESERVED for future per-01 card (path-B exception (a)+(b)+(c) satisfied) |
| `01_Quantitative_Methods/William H. Greene - Econometric Analysis Global Edition (2019).pdf` | qm-panel-cb-factor-inference | qm-cb-arb-factor-construction | primary-greene | YES (Card 4) |
| `01_Quantitative_Methods/ISLP_website.pdf` | — | qm-signal-validation-oos-discipline | primary-isl | NO — RESERVED for future per-01 card (path-B exception (a)+(b)+(c) satisfied) |
| `01_Quantitative_Methods/Econometric Analysis of Cross Section and Panel Data, 2ed (Wooldridge).pdf` | — (`quotable: no` SCAN) | — | — (REPLACE-PENDING) | n/a (non-quotable; guarded by AC-4 negative test) |

AC-19 path-B exception clauses for primary-wooldridge and primary-isl:
- (a) Paired GOOD-quotable matrix row: ✓ (Wooldridge Intro 8e GOOD; ISLP GOOD).
- (b) Paired positive/negative test fixtures: ✓ (admit + cross-subcorpus reject + FM006-COUPLING wrong-primary in `scripts/kb/tests/test_fm006_per_vertical_stance.py`).
- (c) Closure notes record "stance reserved for future per-01 card" rationale: ✓ (this row in this table).

### AC-10 semantic spot-check pointer

The 12-row semantic spot-check ledger (4 cards × 3 sections, with `pdftotext` excerpts and verdicts) lives at `.humanize/rlcr/2026-05-19_12-50-12/ac10-semantic-spot-check.md`. Summary: **12/12 verdicts are SUPPORTED** with byte-aligned excerpts on cited pages. Round 2 fix: Card 4's `Primary raw source:` and all body `**Source:**` markers in `qm-panel-cb-factor-inference.md` updated from `pp.343-417` to `pp.413-470` (Ch.11 "Models for Panel Data"); `_source_role_map.md:266` Card 4 lead-source row updated to match. All three Card 4 spot-check rows now use in-range excerpts from the Ch.11 §11.1 introduction (pooled / fixed-effects / random-effects enumeration), §11.3-11.4 fixed-effects mechanics (within-transformation formula), and §11.5.6 Hausman specification test (equation 11-43).

### Round 0 → Round 1 Codex deliberation summary

- Round 0 Codex verdict: `ADVANCED` (not COMPLETE). Two mainline gaps + one blocking side issue.
- Round 1 addressed:
  - **AC-10**: added `.humanize/rlcr/2026-05-19_12-50-12/ac10-semantic-spot-check.md` with 12 verified rows.
  - **AC-18**: appended this closure ledger to STATUS.md (the AC-18 positive test allows either "in the plan or in STATUS.md"; the plan file is session-locked by the stop hook, so STATUS.md is the chosen location).
  - **Blocking side issue (plan-terminology cleanup)**: removed `v14` / `AC-5` references from validator code/comments at the lines Codex flagged in `lint_cards.py` (248, 359, 507, 921-936) and `build_manifest.py` (187, 353, 791-794, 1069-1092); replaced with durable domain wording (`per AC-5` → `under the per-01 least-privilege stance policy`; `v14 plan's AC-5 audit-stance invariant` → `per-01 source-role-map stance policy`). Historical `AC-` references outside the v14 diff (v4 / v5 / v10 / v11 plan-vocabulary comments) left intact per Codex's explicit guidance.
- Round 1 closure verification: full 11-gate stack still exits 0; pytest 137/137 still PASS; `lint_cards.py` line count now 1998 (under 2000-line modularity limit).

### Convergence Status

- Round 0 (M0–M6): all 19 ACs satisfied at the file level; Codex Round 0 verdict `ADVANCED` (closure-evidence repair required).
- Round 1 (closure repair): closes AC-10 / AC-18 evidence gaps + plan-terminology blocker.
- Next: Codex Round 1 exit-review.

---

## v15 06 FI Extension Merge — Closure Audit Ledger (AC-18)

Direct-execution closure (no RLCR loop — Codex unavailable; Opus sub-agent review used for AC-10 spot-check). Plan: `plans/cfa-quick-read-kb-plan-v15-merge-sibling-fi-extension.md`. Base commit: `3aa64f6` (post v14 QM hygiene).

### Accepted files (imported or modified from sibling `../CFA_reading_06_addons` into master)

| Class | Path | Action | Disposition |
|-------|------|--------|-------------|
| FI card (new, Tuckman) | `.claude/knowledge/06_fixed_income_and_credit/fi-arbitrage-free-valuation-l2.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Tuckman) | `.claude/knowledge/06_fixed_income_and_credit/fi-binomial-tree-callable-pricing-l2.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Tuckman) | `.claude/knowledge/06_fixed_income_and_credit/fi-butterfly-and-curve-trades.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Tuckman) | `.claude/knowledge/06_fixed_income_and_credit/fi-on-the-run-off-the-run-mechanics.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Tuckman) | `.claude/knowledge/06_fixed_income_and_credit/fi-repo-and-specials-mechanics.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Tuckman) | `.claude/knowledge/06_fixed_income_and_credit/fi-swap-spreads-and-libor-curve.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Tuckman) | `.claude/knowledge/06_fixed_income_and_credit/fi-term-structure-factor-models.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Tuckman) | `.claude/knowledge/06_fixed_income_and_credit/fi-treasury-futures-basis.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Davidson+Levin) | `.claude/knowledge/06_fixed_income_and_credit/fi-cmo-tranching-mechanics.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Davidson+Levin) | `.claude/knowledge/06_fixed_income_and_credit/fi-mbs-burnout-and-seasoning.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Davidson+Levin) | `.claude/knowledge/06_fixed_income_and_credit/fi-mbs-key-rate-and-effective-duration.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Davidson+Levin) | `.claude/knowledge/06_fixed_income_and_credit/fi-mbs-oas-calculation-depth.md` | imported | filesystem copy from sibling (DEC-3) |
| FI card (new, Davidson+Levin) | `.claude/knowledge/06_fixed_income_and_credit/fi-mbs-prepayment-models.md` | imported | filesystem copy from sibling (DEC-3) |
| Per-06 framework | `.claude/knowledge/06_fixed_income_and_credit/_source_role_map.md` | modified (3-way merge) | added 13 new rows + new stance vocabulary block (6 → 8 values); preserved v13a fi-chinese-cb-recovery row |
| Per-06 framework | `.claude/knowledge/06_fixed_income_and_credit/_dependency_order.md` | modified (3-way merge) | 35 cards across 8 batches + v13a Round-10 cross-vertical companion subsection preserved (total 36) |
| Per-06 framework | `.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md` | modified (3-way merge) | Chapter 6 (3 → 8 cards), Chapter 8 (2 → 5 cards), new Chapter 9 (5 cards MBS Specialty); preserved Chapter 4 fi-chinese-cb-recovery |
| Per-06 framework | `.claude/knowledge/06_fixed_income_and_credit/_style_guide.md` | replaced from sibling | Tuckman/Davidson+Levin admission section + boundary-discipline rule; obsolete `[UNCITED — verify]` placeholder discipline retired |
| Per-06 skill router | `.claude/skills/understanding-fixed-income-and-credit/SKILL.md` | modified (3-way merge) | enumerated 22 → 36 cards (sibling's 8 Tuckman + 5 Davidson+Levin batches + master's v13a chinese-cb-recovery companion) |
| Source matrix | `_corpus_planning/05_source_matrix.md` | modified | 5 new rows (Tuckman primary, Veronesi supporting, Fabozzi supporting 06/04/12, Davidson+Levin primary, Duffie+Singleton supporting 06/11); row count 49 → 54 |
| Validator | `scripts/kb/lint_cards.py` | modified (M2-prep refactor + M2 extension) | Path B refactor: dispatch tables extracted to `_lint_fm006_dispatch.py` (Edit replaces in-file `_STANCE_PDF_SINGLE`/`_STANCE_PDF_DUAL` with imported helper invocation); per-06 admit-set 6 → 8 (`+primary-tuckman, primary-davidson-levin`); ALLOWED_SOURCE_STANCE +2; CITE-001 regex extended with `[` `]` for Davidson+Levin path |
| Validator | `scripts/kb/build_manifest.py` | modified (M2-prep refactor + M2 extension) | Mirror of lint refactor (delegates to `_lint_fm006_dispatch.try_dispatch_for_manifest`); per-06 admit-set 6 → 8; ALLOWED_SOURCE_STANCE +2; `_SOURCE_PATH_RE` regex extended with `[` `]` |
| Validator helper (new) | `scripts/kb/_lint_fm006_dispatch.py` | created (Path B refactor) | 179-line helper module housing `_STANCE_PDF_SINGLE`/`_STANCE_PDF_DUAL` + `try_dispatch_simple_or_dual` (lint) + `try_dispatch_for_manifest` (manifest) |
| Smoke test | `scripts/kb/smoke_manifest_scaling.py` | modified | `MIN_CARDS = 235 → 248`; added `fixed_income_required` predicate set (12 predicates: MBS, OAS, prepayment, CMO, burnout, swap spread, repo, butterfly, Treasury futures, PCA, arbitrage-free, implied repo) |
| Tests | `scripts/kb/tests/test_fm006_per_vertical_stance.py` | modified | +12 v15 paired fixtures (2 positive admit + 6 coupling-mismatch + 4 cross-vertical rejection); +2 path constants (TUCKMAN_PATH, DAVIDSON_LEVIN_PATH) |
| Docs | `STATUS.md` | modified | this v15 closure audit ledger appended |

### Preserved-master-authoritative / ignored / not-imported (sibling-modified non-FI files; DEC-2 individual review)

The M0 inventory classified 160 differing entries between master and sibling 06_addons. The table below covers every sibling-modified non-FI class outside `.claude/knowledge/06_fixed_income_and_credit/`.

| Class | Coverage | Disposition | Reason |
|-------|----------|-------------|--------|
| 01 QM cards (master-only) | `qm-cb-arb-factor-construction.md`, `qm-panel-cb-factor-inference.md`, `qm-signal-validation-oos-discipline.md`, `qm-volatility-model-garch-multivariate.md` | **preserve-master-authoritative** | Master post-v14 QM extension; sibling pre-v14. |
| 01 QM framework | `_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`, `_diagram_primitives.md` | **preserve-master-authoritative** | Master is post-v14 QM Round 1; sibling is pre-v14. AC-3 SHA256 invariant verifies master unchanged. |
| 02 economics card edits | 14 ec-*.md files differ (minor cosmetic post-v10 sibling edits like line-shortening) | **preserve-master-authoritative** | Master v10 closure is authoritative; sibling cosmetic post-fork edits not adopted. |
| 08 cb-* card edits (non-Chinese, sibling-modified) | `cb-arbitrage-strategy.md`, `cb-conversion-feature-mechanics.md`, `cb-credit-spread-machinery.md`, `cb-default-and-recovery.md`, `cb-greeks-delta-gamma-vega.md`, `cb-mandatory-and-exotic-structures.md`, `cb-relative-value-screens.md`, `cb-volatility-surface.md` | **preserve-master-authoritative** | Master v13a/v13b authoritative; sibling pre-v13a. |
| 08 cb-china-* (master-only, 11 cards) | `cb-china-csdc-settlement-mechanics`, `cb-china-default-cohort-attribution`, `cb-china-distressed-workouts`, `cb-china-downward-reset-signaling`, `cb-china-exchange-price-limit-suitability-rules`, `cb-china-hkex-offshore-cb-comparison`, `cb-china-no-call-commitments`, `cb-china-strong-call-game-theory`, `cb-china-t-plus-zero-arbitrage` (+ 2 modified) | **preserve-master-authoritative** | v13a/v13b CB closure; AC-3 SHA256 invariant verified unchanged. |
| 08 framework | `_chapter_overviews.md`, `_dependency_order.md`, `_source_role_map.md` | **preserve-master-authoritative** | Master post-v13b; sibling pre-v13a. |
| 09 pm card | `pm-multifactor-asset-pricing-intuition.md` | **preserve-master-authoritative** | Master has v14 QM back-link to `qm-cb-arb-factor-construction.md`; sibling lacks. |
| 11 risk_management | `_chapter_overviews.md`, `_dependency_order.md`, `_source_role_map.md`, `rm-chinese-cb-default-cohort-attribution.md` (master-only) | **preserve-master-authoritative** | Master has v13a cross-vertical companion; sibling lacks. AC-3 invariant. |
| Skill routers (non-FI) | `understanding-convertible-bonds/SKILL.md`, `understanding-quantitative-methods/SKILL.md`, `understanding-risk-management/SKILL.md` | **preserve-master-authoritative** | Master post-v14 / v13a; sibling pre-v14 / pre-v13a. |
| `INDEX.md` | sibling-modified | **preserve-master-authoritative** | Master has v14 QM + v13a/v13b CB entries; sibling lacks. |
| `STATUS.md` | sibling-modified | **preserve-master-authoritative + v15 append** | Master has v13a + v13b + v14 sections; this v15 section is appended below the v14 ledger. |
| `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` | sibling-modified | **preserve-master-authoritative** | Master's per-08 vocabulary is post-v13a; sibling's is pre-v13a. |
| `scripts/kb/build_html_summary.py` | sibling-modified | **preserve-master-authoritative** | Master's post-v13b state is authoritative for the HTML-summary pipeline. |
| Transient artifact (sibling-only) | `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` | **not imported (AC-17 exclusion)** | Master deleted at v13b final closure per AC-13.2. |
| Transient artifacts (sibling-only) | `.humanize/rlcr/2026-05-19_01-06-39/*`, sibling `.humanize/skill/2026-05-19_00-*` | **not imported (AC-17 exclusion)** | Sibling's own session outputs; never imported. |
| Transient artifacts (sibling-only) | `.humanize/ideas/v14-06-fi-addons-input-*.md` | **not imported (AC-17 exclusion)** | Sibling's own idea-stage drafts; never imported. |
| Manifests | sibling-side `kb_manifest.sqlite` / `kb_manifest.json` | **not imported (AC-17 exclusion)** | Rebuilt from scratch via `build_manifest.py` on master. |

### Quantitative deltas

| Metric | Pre-merge | Post-merge | Delta |
|--------|-----------|-----------|-------|
| `_corpus_planning/05_source_matrix.md` data rows (PDF+EPUB) | 49 | 54 | +5 |
| Aggregate manifest cards | 235 | 248 | +13 |
| Per-06 cards | 23 | 36 | +13 |
| Per-06 FM006 admit-set size | 6 | 8 | +2 |
| `MIN_CARDS` floor in `smoke_manifest_scaling.py` | 235 | 248 | +13 |
| `.claude/retracted_cards.json` SHA256 | `4f53cda1...` (content `[]`) | `4f53cda1...` (content `[]`) | **unchanged** |
| `.claude/retracted_cards.json` new retraction events | 0 | 0 | **no new retractions** |
| `lint_cards.py` line count | 1998 (post-v14 Round 1) | 1977 (post v15 Round 1) | net −21 (Path B refactor extracted dispatch tables to `_lint_fm006_dispatch.py`; Round 1 added regex-extension `[]` chars + minor branch additions) |
| `build_manifest.py` line count | 1813 (post-v14) | 1632 (post v15 Round 1) | net −181 |
| `_lint_fm006_dispatch.py` (new) | n/a | 179 | created |

### Gate commands and exit codes (M6 + Round 1 final re-run, full 11-gate stack)

All commands run from repo root `/home/jakeshea/CFA_reading`.

```
python3 scripts/kb/lint_cards.py                                                      # exit 0
python3 scripts/kb/lint_cards.py --check-deps                                         # exit 0
python3 scripts/kb/lint_cards.py --check-skills                                       # exit 0
python3 scripts/kb/lint_cards.py --check-style-guide                                  # exit 0
python3 scripts/kb/lint_cards.py --check-primitives                                   # exit 0
python3 scripts/kb/check_source_matrix.py                                             # exit 0
python3 scripts/kb/check_rule_registry.py                                             # exit 0
python3 scripts/kb/build_manifest.py                                                  # exit 0 (248 cards: 36 in 06, prior subcorpus counts unchanged)
python3 scripts/kb/check_volume_citations.py volumes/fi-volume-draft.md               # exit 0
python3 scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md               # exit 0 (v14 QM volume preserve invariant)
python3 scripts/kb/smoke_manifest_scaling.py                                          # exit 0 (MIN_CARDS=248; 12 fixed_income_required predicates all hit 06)
pytest scripts/kb/tests/ --ignore=scripts/kb/tests/test_build_html_summary.py        # 85 passed
```

(`test_build_html_summary.py` failures are pre-existing v13b-state infrastructure issues unrelated to this merge; tracked separately. The FM006 fixture file added 12 paired test cases bringing the in-file fixture count from 89 to 101, all PASS via the single `test_main` parameterized entry point.)

### AC-3 no-downgrade SHA256 diff-zero proof (DUAL)

Pre-merge baseline captured in `/tmp/m0_v15_dual_baseline.txt`. Post-merge SHA256 recomputed at end of M6; both invariants hold:

**v13a/v13b CB invariant** (15 paths: 13 cb-china-*.md cards + `fi-chinese-cb-recovery.md` + `rm-chinese-cb-default-cohort-attribution.md`):
- `diff <(baseline v13a CB SHA256 sorted) <(post-merge SHA256 sorted)` → **0 differences**
- 9 Chinese-CB-research PDFs + 2 HKEX PDFs + CSRC/SSE/SZSE PDFs unchanged.

**v14 QM invariant** (4 qm-*.md cards + 5 per-01 framework files + 2 volume files):
- `qm-cb-arb-factor-construction.md` SHA256 unchanged.
- `qm-panel-cb-factor-inference.md` SHA256 unchanged.
- `qm-signal-validation-oos-discipline.md` SHA256 unchanged.
- `qm-volatility-model-garch-multivariate.md` SHA256 unchanged.
- 5 per-01 framework files (`_source_role_map.md`, `_dependency_order.md`, `_chapter_overviews.md`, `_style_guide.md`, `_diagram_primitives.md`) SHA256 unchanged.
- `volumes/qm-volume-draft.md` and `volumes/cfa-quick-read-quantitative-methods-volume-outline.md` SHA256 unchanged.

Zero deletions / zero modifications across both invariant sets.

### AC-19 row-to-card coverage table

| Matrix row | Cited by (Primary) | Cited by (Supporting) | Stance linked | Stance used by accepted card |
|------------|---------------------|-------------------------|---------------|------------------------------|
| `06_Fixed_Income_and_Credit/Wiley Finance ... Tuckman 3rd Edition ...pdf` | fi-arbitrage-free-valuation-l2, fi-binomial-tree-callable-pricing-l2, fi-butterfly-and-curve-trades, fi-on-the-run-off-the-run-mechanics, fi-repo-and-specials-mechanics, fi-swap-spreads-and-libor-curve, fi-term-structure-factor-models, fi-treasury-futures-basis | — | primary-tuckman | YES (8 cards) |
| `06_Fixed_Income_and_Credit/[FMA Survey] Davidson, Levin - Mortgage Valuation Models ...pdf` | fi-cmo-tranching-mechanics, fi-mbs-burnout-and-seasoning, fi-mbs-key-rate-and-effective-duration, fi-mbs-oas-calculation-depth, fi-mbs-prepayment-models | — | primary-davidson-levin | YES (5 cards) |
| Veronesi 2010 1e | — | fi-yield-curve-construction.md pp.50-90 (Round 1 AC-19 fix; term-structure-modeling supporting anchor) | — (supporting-only row) | n/a (supporting-only) |
| Fabozzi Handbook ed.2012 8e | — | fi-bond-anatomy-and-cashflows.md pp.1-30 (Round 1 AC-19 fix; Fabozzi Handbook 8e bond-overview supporting anchor) | — (supporting-only row) | n/a (supporting-only) |
| Duffie+Singleton 2003/2012 | — | fi-credit-risk-fundamentals.md pp.5-50 (Round 1 AC-19 fix; credit-risk reference supporting anchor) | — (supporting-only row) | n/a (supporting-only) |

Both new primary stances are USED by accepted cards (no path-B "stance reserved for future" exception required). All 3 supporting-only matrix rows are cited by ≥1 existing 06 card per AC-19 positive test.

### AC-10 semantic spot-check pointer

The 39-row semantic spot-check ledger (13 cards × 3 sections, with `pdftotext` excerpts and verdicts) lives at `.humanize/rlcr/v15-fi-extension/ac10-semantic-spot-check.md`. Authored by a parallel Opus sub-agent verifying claims against Tuckman 3e (PDF→book offset +16) and Davidson+Levin 2014 (offset +11) page ranges. See ledger for per-card detail.

### Round 0 → Round 1 Opus deliberation summary

- Round 0 Opus reviewer verdict: `ADVANCED` (3 mainline gaps).
- Round 1 addressed:
  - **AC-11 / AC-15 (PRIM-003 gate failure)**: 3 v15 cards had ASCII-diagram lines exceeding the 80-column primitive limit. Fixed by hand-wrapping the diagrams in `fi-binomial-tree-callable-pricing-l2.md` (col 87→≤80), `fi-repo-and-specials-mechanics.md` (col 95→≤80), `fi-term-structure-factor-models.md` (col 83→≤80). `--check-primitives` now exits 0.
  - **AC-10 inheritance discipline (citation propagation)**: completed the citation-tightening from M5a. The OTR card's `Ch.2 pp.69-93` → `Ch.12 pp.327-349` change was missing from `volumes/fi-volume-draft.md:682` (volume-side propagation gap); fixed. Card `fi-swap-spreads-and-libor-curve.md` body Source markers for Z-spread (lines 49 + 61) and asset-swap-spread (line 51) cited Ch.16 pp.455-470 / Ch.17 pp.457-481 which the spot-check found don't contain that vocabulary; tightened to `Ch.20 pp.585` (Z-spread) and `Ch.19 pp.551-572` (asset-swap-spread) per the Round 0 spot-check audit findings.
  - **AC-19 orphan policy**: 3 supporting-only matrix rows (Veronesi 2010, Fabozzi Handbook 2012 8e, Duffie+Singleton 2003/2012) had zero accepted-card citations corpus-wide. Resolved by adding each as a Supporting source on a topically appropriate existing 06 card: Veronesi → `fi-yield-curve-construction.md`; Fabozzi → `fi-bond-anatomy-and-cashflows.md`; Duffie+Singleton → `fi-credit-risk-fundamentals.md`. Role-map rows updated for each.
- Round 1 closure verification: full 11-gate stack exits 0; pytest 85/85 PASS; `--check-primitives` now exits 0.

### Round 2 → Round 3 Opus deliberation summary

- Round 2 Opus reviewer verdict: `ADVANCED` (1 `[P2]`).
- Round 2 addressed: 5 v15-introduced `AC-19` / `AC-10 spot-check FIXED` parentheticals leaked into the per-06 `_source_role_map.md` supporting-anchor cells during Round 1 / M5a. Rewritten with descriptive vocabulary (`supporting anchor` / `citation tightened`), dropping the `AC-` qualifier per CLAUDE.md "no plan-workflow terminology in code/comments" rule. Out-of-scope pre-v15 `AC-` references in `_chapter_overviews.md`, `_style_guide.md`, `_diagram_primitives.md` left untouched (predate `3aa64f6` baseline).
- Round 3 Opus reviewer verdict: `ADVANCED` (1 `[P2]`).
- Round 3 addressed: single off-by-one inconsistency in this ledger's Accepted-files table for `_corpus_planning/05_source_matrix.md` — the row originally stated "row count 50 → 55"; the actual count (verified independently against `git show 3aa64f6:_corpus_planning/05_source_matrix.md` and current HEAD) is `49 → 54`. The Quantitative-deltas table elsewhere in this ledger has always carried the correct `49 → 54 (+5)`; the Accepted-files cell now matches.
- Round 3 verification: dual AC-3 SHA256 diff-zero invariant holds across all 26 protected paths (13 cb-china-* + fi-chinese-cb-recovery + rm-chinese-cb-default-cohort-attribution under v13a/v13b CB; 4 qm-* + 5 per-01 framework + 2 volume files under v14 QM) via both Method A (`git diff --name-only 3aa64f6..HEAD` empty) and Method B (SHA256 spot-check on 6 representatives); full 12-gate stack exits 0; pytest 85/85 PASS; manifest 248 cards (35 in 06 implied → confirmed 36); AC-19 row-to-card coverage table accurate against re-derived frontmatter (8 primary-tuckman, 5 primary-davidson-levin, 3 supporting-only rows each cited by 1 named card).

### Round 5 → Round 6 Opus deliberation summary (post-closure deep-dive)

- Round 5 parallel-sub-agent post-closure deep-dive (3 sub-agents in parallel):
  - **Round 5a content-quality**: AGREE on 4 sampled cards (`fi-binomial-tree-callable-pricing-l2`, `fi-arbitrage-free-valuation-l2`, `fi-mbs-prepayment-models`, `fi-mbs-oas-calculation-depth`). No Critical Rule 1 / 6 / 8 violations. Three `[P3]` cosmetic items deferred (dual-form min/max prose, Brigo+Mercurio chapter label imprecision, PSA definition footing).
  - **Round 5b citation integrity**: AGREE on 8 sampled rows from the 39-row AC-10 spot-check ledger (5 Tuckman + 3 Davidson+Levin; included 3 of 4 FIXED rows). Zero NOT-FOUND, zero OUT-OF-RANGE. M5a citation-tightening verified intact at HEAD `9adecc6`: OTR card → Ch.12 pp.327-349 verbatim at PDF p.357; swap-spreads card → Ch.19 pp.551-572 + Ch.20 p.585 for asset-swap-spread + Z-spread. Three `[P3]` non-blocking observations on wording-vs-source taxonomy (SIFMA vs TMPG fails-charge naming, sigmoid family vs Vasicek/cum-normal/arctan/piecewise-linear).
  - **Round 5c structure coherence**: ADVANCED on 2 `[P1]` findings + 1 `[P2]`. All other threads passed (36-card symmetry across disk + role-map + dep-order + chapter-overviews + manifest; DAG acyclic; stance vocabulary 8 values intact; 9 chapters cover 36 cards once each; v13a `fi-chinese-cb-recovery` in Ch.4; Ch.6/Ch.7 swap confirmed; Ch.9 covers Davidson+Levin).
- Round 5 closure-repair addressed both `[P1]` findings:
  - **[P1.1] FI volume missing 9 chapter-lead Option-D backing-card links**: authored 9 compact chapter-lead paragraphs (6-12 lines each) for `## Chapter 1..9` in `volumes/fi-volume-draft.md`, each ending in `[Backing card](../.claude/knowledge/06_fixed_income_and_credit/_chapter_overviews.md#chapter-N-overview)`. Mirrors the FRA Option-D precedent (6 chapter-lead links there); now activates TRANS-001 chapter-mismatch / per-card identity / marker-count protections for the FI volume. v13a Chinese-CB recovery preservation cited in Ch.4 lead; Tuckman practitioner extensions in Ch.6 + Ch.8 leads; Davidson+Levin 2014 in Ch.9 lead.
  - **[P1.2] `fi-short-rate-models` missing `[Backing card]` terminator**: appended `[Backing card](../.claude/knowledge/06_fixed_income_and_credit/fi-short-rate-models.md#mathematical-reasoning).` to the last paragraph of §3.1, matching the §3.2 fi-hjm-forward-rate-framework pattern.
- Round 6 verification: 14-gate stack (12 standard + `--check-trans` + `--check-document`) exits 0; pytest 85/85 PASS; manifest stable at 248 cards; AC-3 invariant intact (working-tree `git status` empty on all 26 protected paths). Round 6 verdict: `AGREE`. v15 closure stands.

### Convergence Status

- M0–M6: all 19 ACs satisfied at the file level after Round 1 / Round 2 / Round 3 / Round 5 closure-repair.
- Round 0 → Round 1 → Round 2 → Round 3 → Round 5 (parallel 3-agent) → Round 6 via direct-execution Opus sub-agent reviews (Codex unavailable). Each round repaired the surfaced findings; Round 6 verdict `AGREE` after the Option-D chapter-lead pattern + fi-short-rate-models terminator closure-repair.


## v16 03 FRA Extension Merge — Closure Audit Ledger (AC-18)

**Plan:** `plans/cfa-quick-read-kb-plan-v16-merge-sibling-03-fra-extension.md`
**Sibling provenance:** `/home/jakeshea/CFA_reading_03_addons` v14 03 Kieso CB-Cap Add-On (DEC-3 filesystem copy with attribution)
**Closure date:** 2026-05-20
**Loop directory:** `.humanize/rlcr/2026-05-20_03-06-55/` (Round 1 closure)
**Closure commit boundary:** to be sealed at HEAD post-Round-1 (M3-repair `de81dcc` + M4 `05212e8` + M5 + M6)
**DEC-11 (mid-loop):** 2 of 5 sibling cards (`fra-ifrs9-vs-ias32-compound-evolution`, `fra-compound-instrument-disclosure-requirements`) deferred per Round-2 Codex AC-10 spot-check failure against Kieso Ch.16; "fixed-for-fixed" phrase has zero hits in the full Kieso PDF; embedded-derivative appendix at pp.1425-1426 does not substantiate IFRS 9 FVTPL claims; IFRS 7 convertible-specific footnote baseline not in Ch.16; reactivation pathway requires admitting a direct IFRS 9 / IFRS 7 standard PDF in a future repair round.

### Accepted files (v16 imports + framework + volume + smoke)

| Path | Disposition | Action | Rationale |
|------|-------------|--------|-----------|
| `.claude/knowledge/03_financial_reporting_analysis/fra-issuer-side-compound-instrument-split.md` | NEW | imported from sibling; Primary tightened to Kieso pp.1253-1255; unsupported IFRS 9 prose removed in Round-1 repair per Codex P0 | Round-2 Codex SUPPORTED IAS 32 split mechanics anchor at Kieso Ch.16 pp.1253-1255 |
| `.claude/knowledge/03_financial_reporting_analysis/fra-effective-interest-amortization-bond-side.md` | NEW | imported from sibling; Primary tightened to Kieso pp.1254-1256 (Roche issuance + Illustration 16.5) | Round-2 Codex SUPPORTED amortization mechanics anchor |
| `.claude/knowledge/03_financial_reporting_analysis/fra-conversion-extinguishment-accounting.md` | NEW | imported from sibling; Primary tightened to Kieso pp.1255-1258 (all 5 settlement paths); redundant Kieso Supporting source removed in Round-1 repair | Round-2 Codex SUPPORTED settlement-path mechanics anchor |
| `.claude/knowledge/03_financial_reporting_analysis/_chapter_overviews.md` | MODIFIED | new Chapter 7 (~+65 lines) covering the 3 imported cards 1:1 with Source markers | Option-D backing-card-link target |
| `.claude/knowledge/03_financial_reporting_analysis/_source_role_map.md` | MODIFIED | added Kieso IFRS 4e chapter index + Batch 5 row block (3 cards + 2 deferred) | per-03 framework symmetry |
| `.claude/knowledge/03_financial_reporting_analysis/_dependency_order.md` | MODIFIED | added Batch 5 DAG (3 cards with prerequisites scoped to existing Batch-2 cards) | DAG topology |
| `.claude/knowledge/03_financial_reporting_analysis/_style_guide.md` | MODIFIED | added 3 Batch-5 prohibited-pattern rules; per-03 admit-set widened 2→4-value matching M2-validator state; v5/v6 staleness corrected; primary-cfa-notes + primary-kieso SOURCE-ROLE-POLICY entries added | per-03 style symmetry |
| `.claude/knowledge/03_financial_reporting_analysis/_diagram_primitives.md` | MODIFIED | new `cb-split-t-account` primitive (7th primitive) | primitive registry symmetry |
| `.claude/knowledge/03_financial_reporting_analysis/_future_03_resolution.md` | MODIFIED | appended v16 DEC-11 deferral note (2 cards) | deferral provenance |
| `.claude/skills/understanding-financial-reporting-analysis/SKILL.md` | MODIFIED | 24→27 cards; Fifth-batch enumeration; Kieso source row; widened keyword vocabulary | skill router symmetry |
| `_corpus_planning/05_source_matrix.md` | MODIFIED at M1 commit `023c312` | 5 new rows (Kieso primary + 4 supporting per master DEC-7) | source admission gate |
| `scripts/kb/lint_cards.py` | MODIFIED at M2 commits `b77144d` + `0445101` + `a4e808e` | per-03 FM006 admit-set 3→4 + primary-kieso entry + SUBCORPUS_03_PRIMARIES frozenset | per-03 stance vocabulary extension |
| `scripts/kb/build_manifest.py` | MODIFIED at M2 commits | per-03 FM006 mirror admit-set 3→4 + primary-kieso entry | validator mirror |
| `scripts/kb/_lint_fm006_dispatch.py` | MODIFIED at M2 commit `b77144d` | DEC-5 path-(a) generalisation refactor; primary-kieso entry added | dispatch generalisation |
| `scripts/kb/smoke_manifest_scaling.py` | MODIFIED at M4 commit `05212e8` | MIN_CARDS 248→256 + `fra_compound_required` predicate set (8 predicates) | floor + predicate gate |
| `scripts/kb/tests/test_fm006_per_vertical_stance.py` | MODIFIED at M2 commit `a4e808e` | 10 paired per-03 fixtures (admit + cross-vertical-reject + FM006-COUPLING) | fixture coverage |
| `scripts/kb/tests/test_build_manifest_per_vertical.py` | MODIFIED at M2 commit `a4e808e` | 4 manifest-mirror fixtures for primary-kieso | both-validators-fixtures discipline (v15 Round 7a precedent) |
| `volumes/fra-volume-draft.md` | MODIFIED | new Chapter 7 (~+200 lines) covering the 3 imported cards with Option-D chapter-lead backing-card links; pre-existing Chapters 1-6 byte-identical to master HEAD `f673413` | DEC-1 path-B volume disposition |
| `volumes/cfa-quick-read-fra-volume-outline.md` | MODIFIED | new Chapter 7 outline with 3 sub-section backing-card links; sanity-check counts updated 24→27 + chapters 6→7 | volume outline symmetry |

### Preserved-master / ignored / not-imported (DEC-2 path-A + AC-17 transient-artifact exclusion)

| Path / Path-group | Disposition | Rationale |
|-------------------|-------------|-----------|
| `.claude/knowledge/01_quantitative_methods/*` (5 framework + 17 qm-* cards) | preserve-master | Sibling pre-v14 QM; master is post-v14 QM (4 qm-* CB-arb cards + per-01 7-value FM006 admit-set + dispatch entries) |
| `.claude/knowledge/02_economics/*` (5 framework + 29 ec-* cards) | preserve-master | Sibling pre-v10 cosmetic edits; master is post-v10 + post-Rounds 17-21 hygiene |
| `.claude/knowledge/06_fixed_income_and_credit/*` (4 framework + 36 fi-* cards, incl. 13 v15 imports + `fi-chinese-cb-recovery`) | preserve-master | Sibling pre-v15 FI; master is post-v15 FI |
| `.claude/knowledge/08_convertible_bonds/*` (3 framework + 34 cb-* cards, incl. 13 v13a/v13b cb-china-* + 8 differing v1 cards) | preserve-master | Sibling pre-v13a/v13b CB; master is post-v13a/v13b |
| `.claude/knowledge/10_behavioral_finance/*` (5 framework + 5 v12 be-* cards) | preserve-master | Sibling has no 10 work; master is mid-v12 Batch 0 |
| `.claude/knowledge/11_risk_management/*` (4 framework + `rm-chinese-cb-default-cohort-attribution` + 24 rm-* cards) | preserve-master | Sibling pre-v13a Round-10 cross-vertical companion; master is post-v11 + v13a-companion |
| `.claude/knowledge/17_cross_cutting/*` (4 framework + 16 cc-* cards) | preserve-master | Sibling minor edits; master is post-v8 closure |
| `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` | preserve-master | Sibling pre-v13a; master is post-v13a/v13b 13-value admit-set |
| `volumes/cb-volume-draft.md`, `volumes/cfa-quick-read-cb-volume-outline.md` | preserve-master | Sibling pre-v13a; master is post-v13a/v13b |
| `volumes/fi-volume-draft.md`, `volumes/cfa-quick-read-fi-volume-outline.md` | preserve-master | Sibling pre-v15; master post-v15 FI with 9 Option-D chapter-lead backing-card links |
| `volumes/qm-volume-draft.md`, `volumes/cfa-quick-read-quantitative-methods-volume-outline.md` | preserve-master | Sibling pre-v14; master post-v14 QM |
| `plans/cfa-quick-read-kb-plan-v12.md` | preserve-master | Sibling pre-v12; master is mid-v12 Round 9 [P1] closure |
| `plans/cfa-quick-read-kb-plan-v14-03-kieso-cb-cap.md` | ignored | Sibling's own plan; v16 plan supersedes |
| Sibling-only empty placeholder dirs (`04_corporate_finance/`, `12_alternative_investments/`, `13_wealth_and_institutional/`, `14_microstructure_and_trading/`, `15_performance_and_attribution/`, `16_esg/`) | ignored | Master tracks empty placeholders in INDEX.md without creating subdirs |
| Sibling `.humanize/rlcr/<sibling-loops>/`, `.humanize/skill/<sibling-skill-runs>/`, `.humanize/ideas/v14-03-kieso-cb-cap-*.md`, `.claude/dist*/`, `.claude/metrics/`, `.claude/memory/*.md`, `.claude/knowledge/08_convertible_bonds/_phase_0_delta_list.md` (master deleted at v13b per AC-17), `.humanize/bitlesson.md` sibling-side, `kb_manifest.sqlite` / `kb_manifest.json` sibling-side | not-imported (AC-17) | Sibling-side transient artifacts; master keeps its own RLCR and build outputs |

### Quantitative deltas

| Metric | Pre-v16 (`f673413`) | Post-v16 closure | Delta |
|--------|---------------------|------------------|-------|
| Aggregate manifest cards | 253 | 256 | +3 (3 new fra-* cards in 03; 2 deferred per DEC-11) |
| Per-03 cards | 24 | 27 | +3 |
| `_corpus_planning/05_source_matrix.md` data-row count | 54 | 59 | +5 (Kieso primary + 4 supporting per master DEC-7) |
| Per-03 FM006 admit-set values | 3 (`primary-penman, primary-cfa, primary-cfa-notes`) | 4 (+`primary-kieso`) | +1 |
| `_STANCE_PDF_SINGLE` dispatch-table entries (DEC-5 path-(a) refactored) | post-v15 baseline | +1 (`primary-kieso` → `KIESO_PDF`) | +1 |
| `_diagram_primitives.md` primitives | 6 | 7 | +1 (`cb-split-t-account`) |
| Per-03 framework `_chapter_overviews.md` chapters | 6 | 7 | +1 |
| `volumes/fra-volume-draft.md` chapters | 6 | 7 | +1 |
| `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS` | 248 | 256 | +8 |
| `scripts/kb/smoke_manifest_scaling.py` predicate sets | 11 | 12 | +1 (`fra_compound_required` with 8 predicates) |
| `scripts/kb/tests/test_fm006_per_vertical_stance.py` fixtures (per-03 additions) | post-v15 baseline | +10 | +10 |
| `scripts/kb/tests/test_build_manifest_per_vertical.py` fixtures (per-03 manifest mirrors) | post-v15 baseline | +4 | +4 |
| `.claude/retracted_cards.json` SHA256 | `4f53cda1...` (content `[]`) | unchanged | 0 |
| Net retraction events | 0 | 0 | 0 |
| `scripts/kb/lint_cards.py` line count | 1977 post-v15 + M2 dispatch refactor | tracked | within 2000-line modularity limit |

### Gate commands (Round 1 closure) — SUPERSEDED by Round 6 final gate evidence below

> **Historical Round-1 state (superseded).** The card counts and
> gate evidence in this section reflect the 256-card / 27-FRA
> state after Round 1. The Round 2 supplement below records the
> 258-card / 29-FRA mechanical landing; the Round-3-through-
> Round-6 closure ledger appended at the end of this file records
> the final semantic + source-role + local-Source-marker repair
> sequence with the actual final gate evidence at HEAD `3b32423`.
> Retain this section as round-by-round provenance only.



| # | Command | Exit |
|---|---------|------|
| 1 | `python3 scripts/kb/lint_cards.py` | 0 |
| 2 | `python3 scripts/kb/lint_cards.py --check-deps` | 0 |
| 3 | `python3 scripts/kb/lint_cards.py --check-skills` | 0 |
| 4 | `python3 scripts/kb/lint_cards.py --check-style-guide` | 0 |
| 5 | `python3 scripts/kb/lint_cards.py --check-primitives` | 0 |
| 6 | `python3 scripts/kb/lint_cards.py --check-trans` | 0 |
| 7 | `python3 scripts/kb/check_source_matrix.py` | 0 |
| 8 | `python3 scripts/kb/check_rule_registry.py` | 0 |
| 9 | `python3 scripts/kb/build_manifest.py --retraction-check` | 0 (Cards: 256; 03 at 27) |
| 10 | `python3 scripts/kb/check_volume_citations.py volumes/fra-volume-draft.md` | 0 |
| 11 | `python3 scripts/kb/check_volume_citations.py volumes/fi-volume-draft.md` | 0 (v15 preserve invariant) |
| 12 | `python3 scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md` | 0 (v14 preserve invariant) |
| 13 | `python3 scripts/kb/smoke_manifest_scaling.py` | 0 (PASS; `fra_compound_required` 8/8 predicates hit 03) |
| 14 | `python3 -m pytest scripts/kb/tests/ --ignore=scripts/kb/tests/test_build_html_summary.py` | 0 (85 passed) |

### AC-3 quadruple SHA256 diff-zero proof

Baselines at `/tmp/v16_m0_*_baseline.txt` (captured at M0 against
HEAD `5991800`); post-merge verification at this round:

| Baseline group | Paths | Outcome |
|----------------|-------|---------|
| v13a/v13b CB | 15 (13 cb-china-* + fi-chinese-cb-recovery + rm-chinese-cb-default-cohort-attribution) | 15/15 OK |
| v14 QM | 24 (17 qm-* cards + 5 per-01 framework + 2 QM volume files) | 24/24 OK |
| v15 FI | 20 (13 v15 fi-* + 4 per-06 framework + 2 FI volume + `_lint_fm006_dispatch.py`) | 19/20 OK; `_lint_fm006_dispatch.py` SEMANTIC-relaxed per DEC-5 Round 1.5 (M2 task-07-refactor generalised the helper; SEMANTIC invariant verified by pytest 85/85 PASS including `test_fm006_per_vertical_stance.py` and `test_build_manifest_per_vertical.py`) |
| v12 BF Batch 0 | 11 (5 be-* + 5 per-10 framework + `_corpus_planning/08_subcorpus_10_stance_vocabulary.md`) | 11/11 OK |
| **TOTAL** | **70 protected paths** | **69 byte-identical + 1 SEMANTIC-relaxed (sanctioned per DEC-5)** |

### AC-19 row-to-card coverage

| Source-matrix row | primary_or_supporting | Cited by accepted cards | Notes |
|-------------------|------------------------|--------------------------|-------|
| Kieso+Weygandt+Warfield 2020 4ed IFRS | primary | 3 cards (fra-issuer-side-compound-instrument-split, fra-effective-interest-amortization-bond-side, fra-conversion-extinguishment-accounting) | AC-19 hard rule satisfied: primary row cited by ≥1 accepted card |
| Robinson+Henry+Pirie+Broihahn 2020 4ed CFA-FSA | supporting | 0 cards | Master DEC-7 path A: supporting row admitted without forced citation; AC-19 hard rule applies only to primaries; future v17+ cards may cite freely |
| White+Sondhi+Fried 2003 3ed | supporting | 0 cards | Master DEC-7 path A: same as above |
| Schilit+Perler 2018 4ed *Financial Shenanigans* | supporting | 0 cards | Master DEC-7 path A: same as above |
| Stickney+Brown+Wahlen 2013 8ed FRA-and-Valuation | supporting | 0 cards | Master DEC-7 path A: same as above |

### Deferred / not-imported cards (DEC-11 path-A) — SUPERSEDED by Round 2

> **Historical pre-Round-2 state (superseded).** The two cards below were
> deferred in Round 0 per DEC-11 path-A. In Round 2 (after the user
> supplied HKICPA HKAS 32 + HKFRS 9 + HKFRS 7 standard PDFs to disk),
> both cards were re-authored from the direct standard anchors and are
> now on disk + in the manifest. See the Round 2 supplement below for
> the current accepted-files state. This historical table is retained
> as round-by-round provenance only.

| Card | Status (Round 0/1) | Round 2 outcome |
|------|--------------------|------------------|
| `fra-ifrs9-vs-ias32-compound-evolution.md` | DEFERRED (Round 0/1) | RE-AUTHORED in Round 2 from HKICPA HKAS 32 + supporting HKFRS 9; stance `primary-hkas32`; on disk + in manifest |
| `fra-compound-instrument-disclosure-requirements.md` | DEFERRED (Round 0/1) | RE-AUTHORED in Round 2 from HKICPA HKFRS 7; stance `primary-hkfrs7`; on disk + in manifest |

### Round-by-round summary

- M0 (pre-Round-0 loop): baseline capture + 4-bucket inventory + quadruple SHA256 baseline + Kieso TOC verification + PDF rename (commit `5991800`)
- M1 (pre-Round-0 loop): source matrix admission, 5 rows added 54→59 (commit `023c312`)
- M2 (pre-Round-0 loop): DEC-5 path-(a) dispatch refactor + per-03 FM006 3→4 + 10 fm006 fixtures + 4 manifest mirrors + per-03 role-map harmonisation (commits `b77144d`, `0445101`, `a4e808e`)
- Round-2 mid-loop Codex review: DEC-11 path-A defers 2 unsupported cards (commit `f673413`)
- Round 0 (this loop): M3 card import + per-03 framework merge + AC-10 spot-check ledger + citation tightening discovered actual convertible-debt sub-section at pp.1253-1258, not pp.1260-1268 (commit `09f367c`)
- Round 1 (this loop): M3 repair (Codex P0/P1 follow-ups; remove unsupported IFRS 9 prose; tighten 7 stale Kieso page-spans across framework/SKILL/role-map/cards; commit `de81dcc`); M4 manifest floor + predicate set (commit `05212e8`); M5 Chapter 7 volume + outline + DEC-2 non-FRA triage + AC-17 transient verify (this commit boundary); M6 quadruple SHA256 verify + 14-gate stack + this STATUS.md ledger + README/INDEX/CLAUDE sync (this commit boundary)


### Round 2 supplement — DEC-11 deferral RESOLVED via HKICPA direct-standard anchors

Codex Round-1 review verdict `NOT COMPLETE` flagged the 2-card
deferral as incomplete closure (the review prompt rejects deferrals
as a closure condition). User supplied 3 HKICPA standard PDFs in
v16 Round 2; both deferred cards re-authored from direct anchors.
Updated state:

| Metric | Pre-Round-2 | Post-Round-2 | Delta |
|--------|-------------|--------------|-------|
| Aggregate manifest cards | 256 | 258 | +2 |
| Per-03 cards | 27 | 29 | +2 |
| `_corpus_planning/05_source_matrix.md` data-row count | 59 | 62 | +3 (HKAS 32 + HKFRS 9 + HKFRS 7) |
| Per-03 FM006 admit-set values | 4 | 6 (post-Round-3) | +2 (primary-hkas32 + primary-hkfrs7; the Round-2-added primary-hkfrs9 was pruned in Round 3 per AC-19 orphan rule) |
| `_STANCE_PDF_SINGLE` dispatch entries (03-scoped) | 1 | 4 | +3 |
| `_diagram_primitives.md` primitives | 7 | 7 | 0 |
| `_chapter_overviews.md` Chapter 7 paragraphs | 4 (1 intro + 3 card paras) | 6 (1 intro + 5 card paras) | +2 |
| `volumes/fra-volume-draft.md` Chapter 7 sub-sections | 3 (7.1-7.3) | 5 (7.1-7.5) | +2 |
| `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS` | 256 | 258 | +2 |
| `fra_compound_required` predicate count | 8 | 11 | +3 (embedded derivative + bifurcation + disclosure) |
| `test_fm006_per_vertical_stance.py` per-03 fixtures (Round 0/1/2 delta) | 10 | 17 | +7 (3 admit + 3 coupling + 1 cross-vertical) |
| `test_build_manifest_per_vertical.py` per-03 manifest mirrors | 4 | 9 | +5 (3 admit + 1 cross-vertical + 1 coupling) |
| AC-10 spot-check rows in ledger | 9 | 15 | +6 (2 new cards × 3 sections) |
| Deferred / not-imported cards | 2 | **0** | -2 (DEC-11 RESOLVED) |

New accepted files (Round 2):

| Path | Disposition | Action |
|------|-------------|--------|
| `03_Financial_Reporting_Analysis/HKICPA_HKAS_32_Financial_Instruments_Presentation_2022.pdf` | NEW PDF | Supplied by user; renamed to canonical scheme; audited GOOD; matrix row added |
| `03_Financial_Reporting_Analysis/HKICPA_HKFRS_9_Financial_Instruments_2024.pdf` | NEW PDF | Supplied by user; renamed; audited GOOD; matrix row added |
| `03_Financial_Reporting_Analysis/HKICPA_HKFRS_7_Financial_Instruments_Disclosures_2018.pdf` | NEW PDF | Supplied by user; renamed; audited GOOD; matrix row added |
| `.claude/knowledge/03_financial_reporting_analysis/fra-ifrs9-vs-ias32-compound-evolution.md` | NEW CARD | Re-authored from direct HKICPA HKAS 32 + HKFRS 9 anchors; stance `primary-hkas32` |
| `.claude/knowledge/03_financial_reporting_analysis/fra-compound-instrument-disclosure-requirements.md` | NEW CARD | Re-authored from direct HKICPA HKFRS 7 anchor; stance `primary-hkfrs7` |

Updated AC-19 row-to-card coverage:

| Source-matrix row | primary_or_supporting | Cited by accepted cards |
|-------------------|------------------------|--------------------------|
| Kieso 2020 4ed IFRS | primary | 3 |
| HKICPA HKAS 32 (2022) | primary | 1 (fra-ifrs9-vs-ias32-compound-evolution) |
| HKICPA HKFRS 9 (2024) | primary | 1 (Supporting cite on fra-ifrs9-vs-ias32-compound-evolution; counts as cited under AC-19) |
| HKICPA HKFRS 7 (2018) | primary | 1 (fra-compound-instrument-disclosure-requirements) |
| Robinson + White + Schilit + Stickney | supporting | 0 each (admitted under master DEC-7; AC-19 hard rule applies only to primary rows) |

All 5 originally-named v16 sibling-plan cards are now on disk +
in manifest; **DEC-11 deferral fully RESOLVED**. Round-2 closure
commit: to be sealed at the next post-this-update commit boundary.


### Round-3-through-Round-6 supplement — semantic + source-role + local-Source-marker discipline (final closure)

Codex review at the close of Round 2 returned `NOT COMPLETE` and
flagged semantic citation defects in the two HKICPA-anchored cards
that the deterministic lints could not catch. Four directive-driven
repair rounds followed, each addressing the residual defects from
the prior round's Codex review. The v16 plan is now mechanically
AND semantically AND citationally complete at Round 6.

#### Round 3 — commit `5050cdf` (semantic + source-role + status repair)

- **P0 (derivative-liability P&L sign)**: removed the directionally-
  wrong claim from `fra-ifrs9-vs-ias32-compound-evolution.md` that
  a share-price rally on a bifurcated embedded conversion option
  recognizes a gain. Corrected to derivative-LIABILITY sign per
  HKAS 32 §27: share-price UP → liability FV UP → LOSS; share-
  price DOWN → liability FV DOWN → GAIN. Volume §7.4 updated in
  lockstep.
- **P1 (HKFRS 7 fabricated cells)**: pruned `fra-compound-instrument-disclosure-requirements.md`
  of 5 fabricated cells (Level 1/2/3 fair-value hierarchy,
  §11A-11B sensitivity, model-input sensitivity, with-and-without
  policy footnote, §27-29 hierarchy reporting). Reporting-quality
  checklist reduced from 6 to 4 cells anchored on HKFRS 7
  §§8/17/20/25.
- **AC-19 orphan stance**: removed `primary-hkfrs9` from
  `_lint_fm006_dispatch.py` + `lint_cards.py` + `build_manifest.py`
  + 2 test files + role-map + STATUS + README + INDEX. Per-03
  admit-set 7 → 6 values. HKFRS 9 PDF retained as quotable
  supporting source.
- **AC-18 contradictory deferred-card register**: superseded with
  explicit "RESOLVED in Round 2" annotation.

#### Round 4 — commit `3e36563` (local Source markers + sign-bound)

- **P0 (boundary card local Source marker)**: extended the P&L
  paragraph's local Source marker in `fra-ifrs9-vs-ias32-compound-evolution.md`
  to explicitly cite HKAS 32 §27 (pp.17) + HKFRS 9 §4.2.1(a) (p.19,
  FVTPL subsequent-measurement) + §4.3.3 (pp.20-22, embedded-
  derivative separation rule). Tightened the "unbounded above and
  below" sign-bound: loss side large, gain side bounded by carrying
  value at start of period. Volume §7.4 updated in lockstep.
- **P1 (disclosure card §20A misattribution)**: replaced
  "§20 / §20A" with "§20(a)(i)" for FVTPL derivative gain/loss
  disclosure. Removed unanchored HKAS 1 cross-reference; added
  HKAS 32 §§28-31 anchor for the equity-component observable.
  Volume §7.5 updated in lockstep.
- **Framework drift (_future_03_resolution.md)**: reconciled with
  Round-3 admit-set pruning.

#### Round 5 — commit `4479be2` (residual equity-component anchor)

- **P0 (equity-component anchor in reconstruction/checklist
  paragraphs)**: added HKICPA HKAS 32 (2022) pp.17-18 (paragraphs
  28-31) to local Source markers on the disclosure card's
  reconstruction-protocol paragraph + checklist paragraph + volume
  §7.5 four-cell-stack paragraph. Each HKFRS 7 paragraph reference
  in volume §7.5 prefixed with "HKFRS 7" for unambiguous
  attribution.

#### Round 6 — commit `3b32423` (comprehensive card-local sweep)

- **P0 (Intuition diagram + Definition paragraph)**: performed
  comprehensive `grep` sweep across all 6 equity-section surfaces
  in the disclosure card. Added HKAS 32 anchors to the remaining
  two surfaces Codex Round-5 flagged (Intuition diagram + Definition
  paragraph). Dropped the unsourced "Share Premium — Conversion
  Equity" Kieso textbook label from the Definition paragraph.
  Sweep verification: all 6 equity-section surfaces now have local
  HKAS 32 anchors.

#### Round 7 — commit (this commit) (evidence-fidelity closure)

- **AC-10 Row 5.3 alignment**: updated the AC-10 ledger Row 5.3
  Claim text to match the Round-6 repaired card paragraph verbatim
  (cell (ii) now reads "paragraph-8 carrying amount of the
  liability category (amortized cost) together with the equity
  component separately presented in the equity section per the
  HKAS 32 paragraph 28-31 separate-presentation requirement").
  Anchoring-verification prose updated to make the HKFRS 7 §8 vs
  HKAS 32 §§28-31 sub-claim split explicit.
- **AC-18 STATUS evidence-fidelity**: top milestone line updated
  to name Round 6 as the current final v16 repair point. Round-1
  "Gate commands" section marked as superseded with a clear
  supersession note pointing to this Round-3-through-Round-6
  supplement. This supplement records each round's commit hash +
  what was repaired + the final post-Round-6 gate evidence below.

### Final gate evidence (post-Round-7 HEAD)

All 14 closure gates exit 0 at the final closure commit:

| # | Command | Exit | Output |
|---|---------|------|--------|
| 1 | `python3 scripts/kb/lint_cards.py` | 0 | clean |
| 2 | `python3 scripts/kb/lint_cards.py --check-deps` | 0 | clean |
| 3 | `python3 scripts/kb/lint_cards.py --check-skills` | 0 | clean |
| 4 | `python3 scripts/kb/lint_cards.py --check-style-guide` | 0 | clean |
| 5 | `python3 scripts/kb/lint_cards.py --check-primitives` | 0 | clean |
| 6 | `python3 scripts/kb/lint_cards.py --check-trans` | 0 | clean |
| 7 | `python3 scripts/kb/check_source_matrix.py` | 0 | clean |
| 8 | `python3 scripts/kb/check_rule_registry.py` | 0 | clean |
| 9 | `python3 scripts/kb/build_manifest.py --retraction-check` | 0 | Cards: 258; 03 at 29 |
| 10 | `python3 scripts/kb/check_volume_citations.py volumes/fra-volume-draft.md` | 0 | clean |
| 11 | `python3 scripts/kb/check_volume_citations.py volumes/fi-volume-draft.md` | 0 | clean (v15 preserve invariant) |
| 12 | `python3 scripts/kb/check_volume_citations.py volumes/qm-volume-draft.md` | 0 | clean (v14 preserve invariant) |
| 13 | `python3 scripts/kb/smoke_manifest_scaling.py` | 0 | PASS (fra_compound_required 11/11 hit; MIN_CARDS = 258) |
| 14 | `python3 -m pytest scripts/kb/tests/ --ignore=test_build_html_summary` | 0 | 85 passed |

### Final aggregate state

- Aggregate manifest cards: **258** (post-v15 248 baseline + 3 v16-Kieso + 2 v16-HKICPA + 5 v12 BF Batch 0 = 253 + 3 + 2 = 258 final)
- Per-03 cards: **29** (24 v6-closed + 3 Kieso + 2 HKICPA)
- `_corpus_planning/05_source_matrix.md` data-row count: **62** (54 pre-v16 + 5 v16-Round-0 supporting + 3 v16-Round-2 HKICPA primary; the v16-Round-3 orphan-stance pruning removed `primary-hkfrs9` from the per-03 admit-set but kept the HKFRS 9 matrix row as a quotable source)
- Per-03 FM006 admit-set: **6 values** (`primary-penman`, `primary-cfa`, `primary-cfa-notes`, `primary-kieso`, `primary-hkas32`, `primary-hkfrs7`)
- `_diagram_primitives.md` primitives: **7** (6 v6-closed + `cb-split-t-account` v16)
- `_chapter_overviews.md` chapters: **7** (6 v6-closed + Chapter 7 v16)
- `volumes/fra-volume-draft.md` chapters: **7** (6 v6-closed + Chapter 7 §§7.1-7.5 v16)
- `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS`: **258**
- `fra_compound_required` predicate count: **11**
- `scripts/kb/tests/test_fm006_per_vertical_stance.py` per-03 fixtures: **14** (10 v16-Round-0 + 4 v16-Round-2 HKICPA surviving post-Round-3 pruning of 3 hkfrs9 fixtures)
- `scripts/kb/tests/test_build_manifest_per_vertical.py` per-03 manifest mirrors: **7** (4 v16-Round-0 + 3 v16-Round-2 HKICPA surviving post-Round-3 pruning of 2 hkfrs9 mirrors)
- AC-10 spot-check rows in ledger: **15** (3 cards × 3 sections for the 3 Kieso cards + 3 sections × 2 cards for the 2 HKICPA cards = 9 + 6 = 15)
- Deferred / not-imported cards: **0** (DEC-11 fully resolved)

All 19 ACs satisfied for the full original 5-card scope with no
deferrals. The v16 plan is closed.

## v17 08 CB Section B Extension Merge — Closure Audit Ledger (2026-05-20)

The v17 sibling-merge plan extends per-08 with the 6 Chinese-CB strategy
cards from the sibling repository (`/home/jakeshea/CFA_reading_refreshed_CB_Knowledge_base`
at commit `a10cf88`'s Section B). The merge admits one new per-08 FM006
stance value (`primary-tao-tao-hai`) bound to the 攻守 PDF (matrix row 211;
未 quotable PDF, EPUB-blacklist preserved for the row-209 EPUB), extends the
per-08 auxiliary triplet + stance vocabulary doc + smoke-test floor + smoke
predicates + `volumes/cb-volume-draft.md` Chapter 7 + outline Chapter 7
in lockstep, and preserves the 5-invariant SHA256 diff-zero contract
(34 pre-import per-08 cards + all v13a/v13b/v14/v15/v16 prior-closure
non-08 surfaces).

### Baseline and target

| Metric | Pre-v17 | Post-v17 | Delta |
|--------|---------|----------|-------|
| Per-08 cards | 34 | 40 | +6 |
| Aggregate manifest cards | 258 | 264 | +6 (on 08 only) |
| Per-08 FM006 admit-set primary stances | 13 | 14 | +1 (`primary-tao-tao-hai`) |
| `_source_role_map.md` per-card table rows | 34 | 40 | +6 |
| `_chapter_overviews.md` JSON map chapters | 6 | 7 | +1 (Chapter 7) |
| `_dependency_order.md` per-08 entries | 34 | 40 | +6 (Sixth batch) |
| `volumes/cb-volume-draft.md` chapters | 6 + Closing Note | 7 + Closing Note | +1 chapter (§§7.1-7.6) |
| `volumes/cfa-quick-read-cb-volume-outline.md` chapters | 6 (§6.x) | 7 (§7.x) | +1 chapter (§§7.1-7.6) |
| `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS` | 258 | 264 | +6 |
| `cb_china_strategy_required` smoke predicate kind | absent | new | 6 English-token AND-queries (three+line+duplex / double+low / downward+revision / forced+redemption / basket+diversification / exchangeable+bond) |
| `scripts/kb/tests/test_fm006_per_vertical_stance.py` per-08 fixtures | 9 | 11 | +2 (v17 admit positive + 安道全-2014 coupling negative) |
| `scripts/kb/tests/test_build_manifest_per_vertical.py` per-08 mirror fixtures | (existing v15 cross-vertical) | +2 (v17 admit positive + 安道全-2014 coupling negative) | +2 |

### Imported cards

| Card | Stance | Primary anchor | Topic |
|------|--------|----------------|-------|
| `cb-china-three-line-duplex-strategy` | primary-anduquan-3ed | 安道全 2023 3ed pp.97-149 | 三线—复式 buy-side price-thresholds + sell-side strong-call trigger |
| `cb-china-forced-redemption-tactics-2020s` | primary-anduquan-3ed | 安道全 2023 3ed pp.171-298 | 复式兌现 holder-side sell-and-buy-back playbook anchored on strong-call trigger |
| `cb-china-basket-diversification-strategy` | primary-tao-tao-hai | 攻守 PDF pp.63-86 | 摊大饼 multi-strategy retail-CB basket (三个尽可能 + governing principles) |
| `cb-china-cb-vs-eb-comparison` | primary-tao-tao-hai | 攻守 PDF pp.38-62 | CB-vs-EB framing driven by shareholder-incentive asymmetry on 下修 |
| `cb-china-double-low-strategy` | primary-tao-tao-hai | 攻守 PDF pp.63-86 | 双低 defensive screen on (price ∩ premium) via 双低数值 composite |
| `cb-china-downward-revision-game-strategy` | primary-tao-tao-hai | 攻守 PDF pp.63-86 | 下修博弈 3-category event-driven taxonomy (被动 / 主动 / 特殊事件) |

### Critical Rule 1 audit verdict

The 6 imported cards' numeric tokens were classified per the AC-4.1 5-class
taxonomy (a-e). Result: **zero (e)-class plug-and-chug arithmetic**; all
numeric tokens are (a) source-named symbolic formula parameters, (b)
source-named discrete rule constants with "per source" attribution, (c)
date / period boundaries, or (d) qualitative bands. Per-card disposition
ledger: `.humanize/rlcr/2026-05-20_14-31-52/cr1-audit-ledger.md`.

### Citation precision spot-check verdict

Per BL-20260520-sibling-merge-citation-precision-check, all sibling-cited
page spans were verified against the on-disk PDF via per-page `pdftotext`
extraction. Both the 攻守 PDF (rows 63 + 74-75) and 安道全 2023 3ed (rows
97-100) returned content that matches the active claim of each citing
card. No page-span tightening required.

### EPUB blacklist sweep verdict

`grep -l '\.epub'` over the 6 imported cards returns zero matches; defense-
in-depth EPUB-002/003 gates in lint_cards.py + build_manifest.py confirm
no `.epub` substring or author-year cite-key leak from the EPUB sibling
matrix row 209 (饕饕海 攻守 EPUB shares the path stem with the row-211 PDF,
so substitution risk was real).

### Topical-collision boundary discipline (AC-9, DEC-C resolved outbound-only)

- `cb-china-downward-revision-game-strategy` `Out of scope:` excludes
  corporate-action mechanics + signaling-game payoff; outbound `See also:`
  links resolve to `cb-china-downward-conversion#definition` +
  `cb-china-downward-reset-signaling#intuition`.
- `cb-china-forced-redemption-tactics-2020s` `Out of scope:` excludes
  call-rule machinery + issuer-side strong-call game theory; outbound
  `See also:` links resolve to `cb-china-call-redemption-rules#definition` +
  `cb-china-strong-call-game-theory#intuition`.
- `cb-china-basket-diversification-strategy` `Out of scope:` excludes
  Calamos-style cross-issuer multifactor desk-arbitrage screens; outbound
  `See also:` link resolves to `cb-relative-value-screens#intuition`.

No reverse `See also:` edits into existing master cards; the protected
34 per-08 cards remain byte-identical to the `1dc24138e93629d2b72c5dfce6b7cb0a31d1f761` baseline.

### 5th SHA256 diff-zero invariant verdict

The pre-v17 baseline SHA256 snapshot of all 34 per-08 cards was captured
at `.humanize/rlcr/2026-05-20_14-31-52/baseline/protected-set-sha256.txt`.
Post-merge `git diff 1dc2413..HEAD` shows zero byte-level modifications
to any path in the Protected Path Set:

- 10 master-only v13a/v13b cards: byte-identical ✓
- 24 v8-base per-08 cards (including 2 currently using `primary-anduquan`,
  4 currently using `primary-anduquan-3ed` pre-import): byte-identical ✓
- All non-08 cards across 11 closed verticals: byte-identical ✓
- All non-08 auxiliary triplets (`_source_role_map.md` /
  `_chapter_overviews.md` / `_dependency_order.md` for subcorpora ≠ 08):
  byte-identical ✓
- `_corpus_planning/05_source_matrix.md`: byte-identical (no matrix
  edits in v17; rows 208 + 210 + 211 already present) ✓
- All `volumes/*.md` ≠ `cb-volume-draft.md` and ≠
  `cfa-quick-read-cb-volume-outline.md`: byte-identical ✓
- Validator scripts modified ONLY at named patch sites: `lint_cards.py`
  line 279 (1-line addition), `build_manifest.py` line 226 (1-line
  addition), `_lint_fm006_dispatch.py` lines 81-84 (stance→PDF coupling
  +1 entry) + line 287 (per-08 admit-set +1 entry), `smoke_manifest_scaling.py`
  `MIN_CARDS = 258 → 264` + new `cb_china_strategy_required` block + 1-line
  `_expected_hit()` dispatch addition.
- Test files modified ONLY at named fixture additions:
  `test_fm006_per_vertical_stance.py` (2 new fixtures + 2 new path
  constants + 2 registry entries), `test_build_manifest_per_vertical.py`
  (2 new fixtures + 2 new path constants + 2 registry entries).
- STATUS.md modified ONLY by this v17 supplement block append (this
  section).

### 14-gate stack at v17 closure commit

| # | Gate | Exit code | Notes |
|---|------|-----------|-------|
| 1 | `python3 scripts/kb/lint_cards.py` | 0 | clean (default whole-repo) |
| 2 | `python3 scripts/kb/lint_cards.py --check-deps` | 0 | clean (Sixth batch's 6 new prereq edges resolve) |
| 3 | `python3 scripts/kb/lint_cards.py --check-skills` | 0 | clean (SKILL.md card list extended to 40 entries) |
| 4 | `python3 scripts/kb/lint_cards.py --check-style-guide` | 0 | clean |
| 5 | `python3 scripts/kb/lint_cards.py --check-primitives` | 0 | clean |
| 6 | `python3 scripts/kb/lint_cards.py --check-trans` | 0 | clean (TRANS-002-EXPLICIT-MAP gate: 7-chapter JSON map covers all 40 per-08 cards) |
| 7 | `python3 scripts/kb/check_source_matrix.py` | 0 | clean |
| 8 | `python3 scripts/kb/check_rule_registry.py` | 0 | clean |
| 9 | `python3 scripts/kb/build_manifest.py --retraction-check` | 0 | Cards: 264; 08 at 40; zero retractions; no other-vertical drift |
| 10-12 | `python3 scripts/kb/check_volume_citations.py volumes/{cb,fra,fi}-volume-draft.md` | 0 each | clean (cb new Chapter 7 backing-card links resolve; fra v16 / fi v15 preserve invariants) |
| 13 | `python3 scripts/kb/smoke_manifest_scaling.py` | 0 | PASS (cb_china_strategy_required 6/6 hit; cb_required 8/8 hit; MIN_CARDS = 264) |
| 14 | `python3 -m pytest scripts/kb/tests/` | 0 | 135 passed, 1 skipped |

Bonus checks (not in the AC-13 14-gate stack, also exit 0):
`check_volume_citations` over all 10 volumes (cb + derivatives + economics
+ equity + ethics + fi + fra + pm + qm + rm), `--check-role-maps`.

### Final aggregate state

- Aggregate manifest cards: **264** (post-v16 258 baseline + 6 v17 Section B = 264 final)
- Per-08 cards: **40** (34 pre-v17 baseline + 6 v17 Section B = 40 final)
- `_corpus_planning/05_source_matrix.md` data-row count: **62** (unchanged from v16; no matrix edits in v17)
- Per-08 FM006 admit-set: **14 primary stances** (13 v13a-closed + `primary-tao-tao-hai`) plus `supporting-only`
- `_chapter_overviews.md` chapters: **7** (6 v8-closed + Chapter 7 v17)
- `volumes/cb-volume-draft.md` chapters: **7** + Closing Note (6 v8 + Chapter 7 §§7.1-7.6 v17)
- `volumes/cfa-quick-read-cb-volume-outline.md` chapters: **7** (6 v8 + Chapter 7 §§7.1-7.6 v17)
- `scripts/kb/smoke_manifest_scaling.py` `MIN_CARDS`: **264**
- `cb_china_strategy_required` predicate count: **6** (three+line+duplex; double+low; downward+revision; forced+redemption; basket+diversification; exchangeable+bond)
- `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` admit-set table: **14 primary stances** + `supporting-only`
- Deferred items per plan DEC-A/B/C/D/E: 0 PENDING; sibling-parity
  `primary-anduquan-2ed` alias deferred to future-18; sibling source-matrix
  `provenance` column extension deferred to future-18; sibling
  `_phase_0_delta_list.md` NOT imported (DEC-C); sibling's 11 shared-
  filename divergent edits deferred to future-19 if audit shows value.

All 15 ACs (AC-1 through AC-15) satisfied for the full 6-card scope with
no deferrals. The v17 plan is closed.

