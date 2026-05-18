# Phase 0 Delta-Classification Artifact — Subcorpus 08 Chinese-CB Extension (v13a/v13b)

**Version:** v13a Round 1
**Author:** RLCR loop `2026-05-18_22-06-48`
**Plan:** `plans/cfa-quick-read-kb-plan-v13-china-cb-deep-research.md`
**Topology anchor:** This artifact governs every card amendment and new card addition for the Chinese-CB sub-vertical extension of subcorpus 08. Per `_corpus_planning/02_recommended_books.md` line 32 ("CB-focus pivot, 2026-05-18"), the repo-root folder `20_Chinese_Convertible_Bonds_Research/` is an **acquisition / research folder under the active `08 convertible_bonds` specialty**, NOT a new canonical `topic_area` enum value. All new cards in Section B / C remain under `.claude/knowledge/08_convertible_bonds/` with `topic_area: convertible_bonds` (code 08). No row 20 is added to the canonical enum; no `schema_version` is bumped.

**Transient artifact lifecycle:** This file is created in v13a Round 1, carries over through v13b, and is **deleted at v13b final closure** (AC-13.2 positive test).

**Section ordering invariants:**
- Section A enumerates every existing 24 `cb-*.md` card with an explicit action.
- Section B enumerates every proposed new card with primary anchor + target subcorpus.
- Section C enumerates every accepted RLCR Round-N nomination with acquisition status + gap reference.
- Every amendment to an existing card MUST map to a Section A row with `action ≠ NO_CHANGE`.
- Every new card MUST map to a Section B or Section C row.

---

## Section A — `existing_card_actions:` (24 rows, one per current `cb-*.md` card)

Action enum: `{NO_CHANGE, CROSS_LINK_ADD, UPGRADE_PRIMARY, ADD_SUPPORTING}`.

| Card basename | Action | New primary PDF | New pp range | Target subcorpus | Justification |
|---------------|--------|------------------|--------------|------------------|---------------|
| `cb-arbitrage-strategy` | CROSS_LINK_ADD | — | — | 08 | Predicted to receive `[[cb-china-t-plus-zero-arbitrage]]` cross-link in Repo touchpoints when Section-B card lands (Batch 8). Body unchanged. |
| `cb-binomial-tree-valuation` | NO_CHANGE | — | — | 08 | Hull §27.4 anchor; not affected by Chinese-CB extension. |
| `cb-bond-anatomy-and-cashflows` | NO_CHANGE | — | — | 08 | DeSpiegeleer Ch.1; not affected. |
| `cb-bond-floor-investment-value` | NO_CHANGE | — | — | 08 | DeSpiegeleer Ch.2; not affected. |
| `cb-call-and-put-protection` | NO_CHANGE | — | — | 08 | DeSpiegeleer Ch.3; not affected. |
| `cb-china-call-redemption-rules` | ADD_SUPPORTING | — | 安道全 2023 3ed pp.27-71 (强赎 + 130% trigger cluster); 攻守 PDF pp.17-48 (强赎 + 15-of-30 mechanism) | 08 | **Round 3: APPLIED.** Frontmatter Supporting sources augmented with the two PDFs at the located tight page ranges. Primary anchor 安道全 2014 2ed unchanged (row 208). Body unchanged. New 2023 3ed update covers post-2014 强赎博弈 nuances; 攻守 PDF provides Chinese-market practitioner cross-check. |
| `cb-china-downward-conversion` | ADD_SUPPORTING | — | 安道全 2023 3ed pp.25-83 (向下修正 cluster); 攻守 PDF pp.16-26 (下修 mechanics) | 08 | **Round 3: APPLIED.** Frontmatter Supporting sources augmented at located page ranges. Primary anchor 安道全 2014 2ed unchanged. **Round 4: SCOPE-TRIM APPLIED** — game-theory / signaling / strategic-investor language removed from body per Codex Round-2 arbitration; mechanical 下修 coverage retained (trigger threshold, shareholder-vote rule, strike floor, conversion-ratio mechanics). **Round 8: GAME-THEORY MIGRATION APPLIED** — the scope-trimmed game-theory material migrated to `cb-china-downward-reset-signaling.md` authored Round 8; `See Also` bullet in `cb-china-downward-conversion.md` body replaced planned-card note with live cross-link. |
| `cb-china-trading-mechanics` | UPGRADE_PRIMARY | 安道全 2023 3ed (matrix row 210) — new Primary | 安道全 2023 3ed pp.4-92 (face-value through T+0 settlement); 攻守 PDF pp.26-96 (trading rules + 涨跌幅 + 停牌 + 竞价) as Supporting | 08 | **Round 3: APPLIED.** Primary raw source changed 安道全 2014 → 安道全 2023 3ed; Source Stance changed `primary-anduquan` → `primary-anduquan-3ed`; 2014 demoted to Supporting; 攻守 PDF added to Supporting; body Source markers updated to cite 2023 pages + post-2022 SSE/SZSE rule regime. Per Codex Round-2 arbitration: mechanics most vulnerable to post-2014 drift, especially the 2022 SSE/SZSE CB rule regime. |
| `cb-conversion-feature-mechanics` | CROSS_LINK_ADD | — | — | 08 | **Round 6 + Round 7: APPLIED.** Frontmatter `Repo touchpoints:` gained `[[cb-china-csrc-disclosure-timing]]` in Round 6 (target landed Round 2); body `## See Also` bullet added Round 7. Body content otherwise unchanged. |
| `cb-conversion-premium` | NO_CHANGE | — | — | 08 | Calamos §3 anchor; not affected. |
| `cb-credit-spread-machinery` | CROSS_LINK_ADD | — | — | 08 | **Round 6 + Round 7: APPLIED.** Frontmatter `Repo touchpoints:` gained `[[cb-china-default-cohort-attribution]]` in Round 6 (target landed Round 5); body `## See Also` bullet added Round 7. Body content otherwise unchanged. |
| `cb-credit-vs-equity-decomposition` | NO_CHANGE | — | — | 08 | Calamos §5; not affected. |
| `cb-default-and-recovery` | CROSS_LINK_ADD | — | — | 08 | **Round 6 + Round 7: APPLIED.** Frontmatter `Repo touchpoints:` gained `[[cb-china-distressed-workouts]]` + `[[cb-china-default-cohort-attribution]]` in Round 6 (targets landed Round 4 + Round 5); body `## See Also` bullets added Round 7. Body content otherwise unchanged. |
| `cb-greeks-delta-gamma-vega` | NO_CHANGE | — | — | 08 | DeSpiegeleer Ch.3; not affected. |
| `cb-investor-clientele` | NO_CHANGE | — | — | 08 | Calamos §9; not affected. |
| `cb-issuer-motives` | NO_CHANGE | — | — | 08 | Calamos §9; not affected. |
| `cb-mandatory-and-exotic-structures` | CROSS_LINK_ADD | — | — | 08 | **Round 7 + Round 9: APPLIED in two halves.** `[[cb-china-no-call-commitments]]` half applied Round 7 in both frontmatter `Repo touchpoints:` and body `## See Also` (target landed Round 6); `[[cb-china-strong-call-game-theory]]` half applied Round 9 in both places (target landed Round 9). Body content otherwise unchanged. |
| `cb-mandatory-vs-optional-conversion` | NO_CHANGE | — | — | 08 | DeSpiegeleer Ch.5; not affected. |
| `cb-monte-carlo-pricing` | NO_CHANGE | — | — | 08 | Glasserman Ch.4-5; not affected. |
| `cb-parity-and-conversion-value` | NO_CHANGE | — | — | 08 | DeSpiegeleer Ch.2; not affected. |
| `cb-payoff-decomposition-bond-plus-call` | NO_CHANGE | — | — | 08 | Hull §10.11; not affected. |
| `cb-pde-and-free-boundary` | NO_CHANGE | — | — | 08 | DeSpiegeleer Ch.6; not affected. |
| `cb-relative-value-screens` | NO_CHANGE | — | — | 08 | Calamos §5-9; not affected. |
| `cb-volatility-surface` | NO_CHANGE | — | — | 08 | Hull §20-21; not affected. |

**Section A counts (post-Round-2 arbitration, current):** 2 ADD_SUPPORTING + 1 UPGRADE_PRIMARY + 5 CROSS_LINK_ADD + 16 NO_CHANGE = **24 (matches on-disk inventory)**. The UPGRADE_PRIMARY row is `cb-china-trading-mechanics` (Codex Round-2 verdict promoted this card from ADD_SUPPORTING to UPGRADE_PRIMARY anchored on 安道全 2023 3ed).

**Implementation note for ADD_SUPPORTING rows:** the 2 ADD_SUPPORTING rows (`cb-china-call-redemption-rules`, `cb-china-downward-conversion`) had their `Supporting sources:` frontmatter augmented in Round 3 with the located tight page ranges in 安道全 2023 3ed and 攻守 PDF (matrix rows 210 and 211, activated Round 1). The UPGRADE_PRIMARY row (`cb-china-trading-mechanics`) had its Primary raw source + Source Stance + Supporting sources + body Source markers rewritten in Round 3.

**Implementation note for CROSS_LINK_ADD rows:** the actual `Repo touchpoints:` + `## See Also` body changes on the 5 affected existing cards are now mostly applied (4 of 5 cards have both frontmatter and body bullets — `cb-conversion-feature-mechanics`, `cb-credit-spread-machinery`, `cb-default-and-recovery` applied Round 6 frontmatter + Round 7 body bullets; `cb-mandatory-and-exotic-structures` applied Round 7 no-call half + Round 9 strong-call half). The remaining 1 card (`cb-arbitrage-strategy`) genuinely stays in Predicted form because its Batch-8 target `cb-china-t-plus-zero-arbitrage` has not been authored yet; EDGE-002 target-existence gating prevents premature cross-link application.

---

## Section B — `new_cards_proposed:` (Batches 5-9)

Stance enum values prefixed with `primary-*` for new sources are **forward declarations**; they are admitted to the per-08 FM006 branch in `scripts/kb/lint_cards.py` + `scripts/kb/build_manifest.py` + `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` ONLY after the corresponding cards are authored (per AC-8 inventory-exact rule). Per AC-7, every new card lives under `.claude/knowledge/08_convertible_bonds/` with the `cb-*` basename convention.

### Batch 5 — Regulatory mechanics (CSRC filing + disclosure + exchange rules + settlement)

| Card basename | Topic | Primary PDF | Primary pp range | Proposed source stance | Target subcorpus | Justification |
|---------------|-------|-------------|------------------|------------------------|------------------|---------------|
| `cb-china-csrc-disclosure-timing` | CSRC prospectus disclosure cadence + disclosure-content standards | CSRC 《公开发行证券的公司信息披露内容与格式准则第60号》 (Codex Nom 3, Section C) | pp.2-3 disclosure timing/channels; pp.5-7 CB-clause adjustment principles; pp.9-10 shareholder pledge disclosure | `primary-csrc` (forward) | 08 | Closes Gap 4 (CSRC disclosure timing). Cross-link to `cb-conversion-feature-mechanics`. |
| `cb-china-exchange-price-limit-suitability-rules` | Official SSE/SZSE rulebook items: price limits, temporary suspension, investor suitability, listing/trading controls (NOT general T+0 / lot / conversion mechanics — those stay in `cb-china-trading-mechanics`) | SSE 《可转换公司债券交易实施细则》 + SZSE 《可转换公司债券交易实施细则》 (already in `_candidate_anchors.md`; pending acquisition) | TBD-acquire-Round-2+ | `primary-sse-szse` (forward) | 08 | **Renamed per Round-2 Codex arbitration (REQUIRES_CHANGES):** original `cb-china-sse-szse-cb-trading-rules` was too close to existing `cb-china-trading-mechanics`. Narrowed scope to exchange-rulebook items only. Pending PDF acquisition. |
| `cb-china-csdc-settlement-mechanics` | Registration, transfer, T+0 settlement, CSDC mechanics | CSDC 《可转换公司债券登记结算业务实施细则》 (already in `_candidate_anchors.md`; pending acquisition) | TBD-acquire-Round-2 | `primary-csdc` (forward) | 08 | Settlement-mechanics anchor for Gap 6. Pending PDF acquisition. |

### Batch 6 — Distressed CB workouts + post-2014 default-cohort case studies

| Card basename | Topic | Primary PDF | Primary pp range | Proposed source stance | Target subcorpus | Justification |
|---------------|-------|-------------|------------------|------------------------|------------------|---------------|
| `cb-china-distressed-workouts` | Distressed-CB workout taxonomy: 条款博弈 → 提前赎回 → 引入战投 → 债务重组 → 破产清算 → 退市联动 | Lianhe 2025 Yang+Wang 《可转债风险重构与应对》 (Section C row C-11; on-disk `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf`) | pp.1-15 (Lianhe full-paper span covering 2024-2025 default cohort + 6-rung workout taxonomy + 退市新规 impact + 2027 maturity-cliff projection) | `primary-lianhe-research` (admitted v13a Round 4) | 08+06 | **STATUS: AUTHORED Round 4** (`cb-china-distressed-workouts.md`). **Per Round-2 Codex arbitration:** target_subcorpus broadened from 08 to 08+06. Closes Gap 1. Supporting on disk: Codex C-1 (SPC bond-disputes 2020) + Opus C-9 (NAFMII Dajia 2024) + Lando + Calamos. Cross-link to `cb-default-and-recovery`. |
| `cb-china-default-cohort-attribution` | Post-2014 default-cohort risk-attribution: 蓝盾 / 鸿达 / 搜特 / 蓝盾退债 / 搜特退债 case taxonomy + 2027 maturity cliff projection | NAFMII Dajia AM 2024 life-cycle credit-risk taxonomy (Section C row C-9; on-disk `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf`) | pp.1-9 (NAFMII Vol.142 full-paper span covering 4 life-cycle stages + 信用风险 taxonomy + mature-market comparison) | `primary-nafmii-dajia` (admitted v13a Round 5) | 08+11+06 | **STATUS: AUTHORED Round 5** (`cb-china-default-cohort-attribution.md`). Closes Gap 7. Cross-vertical to subcorpora 11 (risk management) + 06 (FI credit). Triggers paired `rm-chinese-cb-default-cohort-attribution` (11) + `fi-chinese-cb-recovery` (06) per AC-9 (deferred to Round 8+). |

### Batch 7 — Game theory of 强赎 / 不赎回承诺 / 下修

| Card basename | Topic | Primary PDF | Primary pp range | Proposed source stance | Target subcorpus | Justification |
|---------------|-------|-------------|------------------|------------------------|------------------|---------------|
| `cb-china-strong-call-game-theory` | 强赎博弈 — issuer / holder strategic interaction on forced-redemption timing | 安道全 2023 3ed (matrix row 210; on-disk `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf`) | pp.27-71 (强赎 + 130% trigger + 15-of-30 cluster + 1.10 不强赎 strategic-decision sub-chapter + 英科 case study) | `primary-anduquan-3ed` (admitted v13a Round 3; reused Round 6 + Round 8 + Round 9) | 08 | **STATUS: AUTHORED Round 9** (`cb-china-strong-call-game-theory.md`). Carries the strategic / game-theoretic content of the call-vs-no-call-vs-silent decision (the empirical 2021 57% no-call statistic, 缺钱时拿现金/不缺钱时拿股权 framework, 英科 case study). Originally planned to anchor on C-6 (Tan+Cai CFRN game-equilibrium) + C-10 (Kong+Yu NEFU 2023 event study); both academic acquisitions deferred — on-disk 安道全 3ed practitioner anchor proved sufficient (mirroring Round-6 + Round-8 strategic-layer-on-on-disk-practitioner pattern). Future Section-C acquisitions C-6 + C-10 can be added to Supporting in a future round if acquired. Supporting on disk: 安道全 2014 + 攻守 PDF pp.17-48 + Koziol 2004 pp.20-50 + DeSpiegeleer pp.50-78. Section-A CROSS_LINK_ADD `cb-mandatory-and-exotic-structures` ← `[[cb-china-strong-call-game-theory]]` applied in Round 9 (Round-7 partial; only `[[cb-china-no-call-commitments]]` half applied earlier, awaiting this card's existence). Closes Gap 8. |
| `cb-china-no-call-commitments` | 不赎回承诺 — issuer non-call commitments and credible-commitment problem | 安道全 2023 3ed PDF (matrix row 210; on-disk `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf`) | pp.41-45 (不赎回承诺 cluster located via pdftotext Round 3) | `primary-anduquan-3ed` (admitted v13a Round 3; reused Round 6) | 08 | **STATUS: AUTHORED Round 6** (`cb-china-no-call-commitments.md`). Closes Gap 8 second leg. Supporting on disk: 安道全 2014 + 攻守 PDF + DeSpiegeleer. Cross-link from `cb-mandatory-and-exotic-structures` applied in Round 7. Full game-theoretic depth carried in `cb-china-strong-call-game-theory.md` (authored Round 9; cross-links between the two Batch-7 game-theory cards added Round 9). |
| `cb-china-downward-reset-signaling` | 下修博弈 — issuer / holder strategic interaction on downward-conversion price reset; asymmetric-information signaling | 安道全 2023 3ed (matrix row 210; on-disk `Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf`) | pp.25-83 (向下修正 strategic + signaling cluster) | `primary-anduquan-3ed` (admitted v13a Round 3; reused Round 8) | 08 | **STATUS: AUTHORED Round 8** (`cb-china-downward-reset-signaling.md`). Carries the strategic / signaling material scope-trimmed out of `cb-china-downward-conversion` in Round 4. Koziol pp.50-100 migrated here as Supporting per Round-4 scope-trim note. Section-A note in `cb-china-downward-conversion` "planned card" reference replaced with live cross-link bullet in Round 8. Closes Gap 9. Future Section-C acquisitions C-5 (Martin/Qiu/Zhang 2015) + C-6 (Tan+Cai CFRN) can be added to Supporting in a future round if acquired. |

### Batch 8 — T+0 settlement + short-borrow availability + CB-arbitrage gamma scalping

| Card basename | Topic | Primary PDF | Primary pp range | Proposed source stance | Target subcorpus | Justification |
|---------------|-------|-------------|------------------|------------------------|------------------|---------------|
| `cb-china-t-plus-zero-arbitrage` | T+0 settlement impact + short-borrow constraints + gamma-scalping mechanics | Opus Nom 6 (SJTU Antai Zhang+Feng 可卖空 vs. 不可卖空 strategy regime, Section C) | pp.1-4 clause-design; pp.5-10 mean-reversion + 股性价值 framework; 可卖空 strategy-construction discussion (NOT the back-testing numerical-return tables per Critical Rule 1) | `primary-sjtu-antai` (forward; or `primary-academic-working-paper`) | 08 | Closes Gap 6. Supporting: Codex Nom 7 (Wei+Zhao+Zhou 2026 risk spillovers, if SSRN ID verifies). Cross-link to `cb-arbitrage-strategy`. |

### Batch 9 — HKEX offshore Chinese-issuer USD CB (conditional on Stage-A audit of HKEX PDFs)

| Card basename | Topic | Primary PDF | Primary pp range | Proposed source stance | Target subcorpus | Justification |
|---------------|-------|-------------|------------------|------------------------|------------------|---------------|
| `cb-china-hkex-offshore-cb-comparison` | Offshore Chinese-issuer USD CB practice: HKEX Ch.13/15 listing + sample offering circulars | HKEX Main Board Listing Rules Ch.13 + Ch.15 (already in `_candidate_anchors.md`; pending PDF acquisition + Stage-A audit) | TBD-acquire-Round-2 | `primary-hkex` (forward) | 08 | Conditional Batch 9 per resolved DEC-1; SKIPPED if HKEX PDF acquisition fails Stage-A audit. Closes Gap 5 if acquired. |

### Cross-vertical companion cards (AC-9; paired with Section B Batch-6 cards)

| Card basename | Topic | Primary PDF | Primary pp range | Proposed source stance | Target subcorpus | Justification |
|---------------|-------|-------------|------------------|------------------------|------------------|---------------|
| `rm-chinese-cb-default-cohort-attribution` | Operational + credit-risk attribution of post-2014 Chinese-CB defaults via McNeil portfolio threshold + mixture-model framework | McNeil-Frey-Embrechts QRM 2015 (matrix row 231) | pp.425-470 (Ch.10 §10.4-§10.6 threshold + mixture models for portfolio credit risk + default dependence layer) | `primary-mcneil` (already admitted to per-11 FM006 branch) | 11 | **STATUS: AUTHORED Round 10** (`rm-chinese-cb-default-cohort-attribution.md` in subcorpus 11). Cross-vertical pair for `cb-china-default-cohort-attribution`. Anchors on already-admitted McNeil stance (mirroring the Crepey-on-portfolio-XVA-aggregation precedent: matrix-authorizes the Chinese-CB PDFs for `08, 11` multi-vertical scope, but per-11 stance vocabulary excludes `primary-nafmii-dajia`; Chinese-CB practitioner sources stay Supporting on 11). Supporting: NAFMII Dajia 2024 pp.1-9 (matrix row 214), Lianhe 2025 pp.1-15 (matrix row 215), SPC 2020 pp.1-10 (matrix row 213), McNeil pp.367-374 (PD/LGD/EAD restatement). `[[cb-china-default-cohort-attribution]]` cross-link back to 08 per AC-9. |
| `fi-chinese-cb-recovery` | Subordinated-convertible-bond recovery in the Chinese post-2014 default cohort via Lando reduced-form recovery framework | Lando 2004 (matrix row 207) | pp.130-200 (Ch.6 §6.1-§6.3 reduced-form recovery framework: structural seniority, recovery-process mixture decomposition, recovery-cash-flow PV) | `primary-lando` (already admitted to per-06 FM006 branch) | 06 | **STATUS: AUTHORED Round 10** (`fi-chinese-cb-recovery.md` in subcorpus 06). Cross-vertical pair for `cb-china-distressed-workouts`. Anchors on already-admitted Lando stance (mirroring the Crepey precedent: matrix-authorizes the Chinese-CB PDFs for `06, 08, 11` multi-vertical scope, but per-06 stance vocabulary excludes `primary-lianhe-research`; Chinese-CB practitioner sources stay Supporting on 06). Supporting: Lianhe 2025 pp.1-15, NAFMII Dajia 2024 pp.1-9, SPC 2020 pp.1-10, Lando pp.60-130 (single-name PD/R(tau) calibration), Calamos pp.130-170 (CB credit-equity decomposition with recovery treatment). `[[cb-china-distressed-workouts]]` cross-link back to 08 per AC-9. |

**Section B counts:** 9 new 08 cards (Batches 5-9) + 2 cross-vertical companions (11 + 06) = **11 rows**. Conditional on Batch 9 acquisition + cross-vertical authoring trigger, range is 10-11 cards.

---

## Section C — `discovered_in_rlcr:` (Round-0 nominations)

`nomination_source` enum admitted under the **user-approved AC-5.1 amendment (Round 2 formalization)**: `{codex, gemini, both, opus-4.7-websearch}`. The user explicitly selected the option labeled "Amend: admit opus-4.7-websearch" when asked at Round 2 entry whether to install Gemini CLI, accept Opus as substitute, or waive AC-5.1 permanently. The amended enum extends the original immutable AC-5.2 set `{codex, gemini, both}` with a fourth admissible value `opus-4.7-websearch`, marking outputs from an Opus 4.7 (1M context) sub-agent with WebSearch / WebFetch when Gemini CLI is not installed locally. Per Plan Evolution Log (Round 0 + Round 1 + Round 2 entries), this amendment is the standing authoritative interpretation of AC-5.1's `/humanize:ask-gemini` binding.

`acquisition_status` enum: `{on-disk, pending-fetch, paywalled, ssrn-id-verify, future-08-china}`.

### Codex Round-0 nominations (8)

| Nomination | Title | Author / Institution | Year | nomination_source | Gap addressed | acquisition_status | Target subcorpus | Notes |
|-----------|-------|----------------------|------|--------------------|---------------|--------------------|------------------|-------|
| C-1 | 《全国法院审理债券纠纷案件座谈会纪要》 | Supreme People's Court | 2020 | codex | gap-1, gap-7 | on-disk | 08+11 | **Acquired Round 4:** `20_Chinese_Convertible_Bonds_Research/court_judicial/spc-bond-disputes-symposium-2020.pdf` (155.976 KB). Stage-A audit GOOD 1025.5 cpp / 10 pages. SHA256 `908248eb7306865b4ad658177c154c27a64614aa4af35ed2b74659044acd0b2e`. Matrix row added Round 4. Anchors `cb-china-distressed-workouts` (Round 4 Batch-6 first card). |
| C-2 | 《全国法院破产审判工作会议纪要》 (法〔2018〕53号) | Supreme People's Court | 2018 | codex | gap-1 | pending-fetch | 08+06 | **Codex Round-2 arbitration:** broadened from 08 to 08+06 because bankruptcy procedure is credit/recovery infrastructure, not just CB mechanics. Bankruptcy-procedure backbone for distressed-CB workouts. |
| C-3 | 《公开发行证券的公司信息披露内容与格式准则第60号》 (Disclosure Standard No. 60) | CSRC | registration-system current form | codex | gap-2, gap-3, gap-4 | on-disk | 08 | **Acquired Round 2:** PDF at `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSRC/csrc-disclosure-standard-no-60.pdf`, Stage-A audit OK 479.3 cpp / 29 pages, SHA256 `f07427fb1f9f6cb700dbda4f61b604fb882b4b919f41d808aa20c60a412b80f7`, matrix row 212 (`quotable:yes`, `primary`, `extension`, `subcorpora:08`). Anchors `cb-china-csrc-disclosure-timing` (authored Round 2). |
| C-4 | 《我国可转债转股价调整条款设计存在的问题与修正建议》 | 康朝锋, 郑振龙 (Kang Chaofeng, Zheng Zhenlong); Xiamen University | 2005 | codex | gap-2 | paywalled (CNKI) | 08 | Conversion-price adjustment beyond 下修; dividend protection mechanics. |
| C-5 | Asymmetric Information and Conversion Price Reset Policy: Chinese Convertible Debt | Martin / Qiu / Zhang | 2015 | codex | gap-9 | pending-fetch | 08 | AUB ScholarWorks PDF. 下修 as issuer signaling. |
| C-6 | 《基于博弈均衡定价模型的中国可转债设计条款研究》 | 谭治国, 蔡乙萍 (Tan Zhiguo, Cai Yiping); SWUFE / Huatai | ~2007 | codex | gap-8, gap-9 | pending-fetch | 08 | CFRN PDF. Game-equilibrium model of call/put/下修. |
| C-7 | Same Underlying, Different Markets: How Convertible Bond Trading Drives Risk Spillovers | Wei Ning, Zhihua Zhao, Qi Zhou | 2026 | codex | gap-6 | ssrn-id-verify | 08 | SSRN abstract_id=6543112; ID format requires verification before acquisition. |
| C-8 | 《可转债信用风险分析与化解研究》 | 林青 et al.; Lianhe Ratings | 2025 | codex | gap-1, gap-7 | pending-fetch | 08+11+06 | **Codex Round-2 arbitration:** broadened from 08+11 to 08+11+06 because the paper supports CB mechanics, risk attribution, AND fixed-income recovery / workout treatment. Distressed-CB workout case studies + restructuring framework. |

### Opus-4.7-websearch Round-0 nominations (8)

| Nomination | Title | Author / Institution | Year | nomination_source | Gap addressed | acquisition_status | Target subcorpus | Notes |
|-----------|-------|----------------------|------|--------------------|---------------|--------------------|------------------|-------|
| C-9 | 《可转债对信用风险完全"免疫"么？》 | 李苍慧, 李志博, 刘德元, 张承刚; Dajia Asset Management Credit Evaluation | 2024 | opus-4.7-websearch | gap-1, gap-7 | on-disk | 08+11 | **Acquired Round 4:** `20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/dajia-cb-credit-risk-immune-2024.pdf` (2.32 MB). Stage-A audit GOOD 1298.1 cpp / 9 pages. SHA256 `ef6ef91663d4e9beb9cdad93975e4c9c98c324365a3e0f1d5535f5ad65bdc719`. NAFMII journal (Vol.142, pp.112-118 original pagination). Life-cycle credit-risk taxonomy. Matrix row added Round 4. Anchors `cb-china-distressed-workouts` (Supporting). |
| C-10 | 《可转债强赎股价效应的影响因素研究》 | 孔令怡, 于谦龙; 上海理工大学管理学院 (UoSST) | 2023-09 | opus-4.7-websearch | gap-8 | pending-fetch | 08 | NEFU CN-Forestry-Economics journal portal; 242 A-share CBs / 2013-2022 / event study. URL HEAD-verified application/pdf 1.28 MB. |
| C-11 | 《可转债风险重构与应对——基于风险案例与退市新规视角》 | 杨学慧, 王阳; Lianhe Ratings 工商评级二部 | 2025 | opus-4.7-websearch | gap-1, gap-7 | on-disk | 08+11+06 | **Acquired Round 4:** `20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/lianhe-cb-risk-reconstruction-2025.pdf` (1.46 MB). Stage-A audit GOOD 998.2 cpp / 21 pages. SHA256 `05ecb97d302d570cb47596126df2230309399433fd4643d931fd213973e759af`. **Codex Round-2 arbitration:** target_subcorpus broadened from 08+11 to 08+11+06. DISTINCT from C-8 (different authors, 2025 vintage, 退市新规 + 2027 maturity-cliff). Matrix row added Round 4. Anchors `cb-china-distressed-workouts` (Primary candidate). |
| C-12 | 《控股股东股权质押与分类转移盈余管理》 | 张雪梅, 陈娇娇; Dongbei UFE + Shandong UFE | 2018 | opus-4.7-websearch | gap-3 (direct upstream) | pending-fetch | 08 | SZSE-hosted SZSE-portal-reviewed working paper. Closes Gap 3 (Codex's WEAKEST gap) from upstream — 控股股东 earnings-management chain. URL HEAD-verified application/pdf 632 KB. |
| C-13 | 《媒体关注对大股东违规减持有监督作用吗？》 | 吴先聪, 郑国洪; SWUPL | 2021 | opus-4.7-websearch | gap-3 (supporting) | pending-fetch | 08 | 《外国经济与管理》 Vol.43 No.11. PSM + event study on 大股东 illegal stock reductions. Cross-domain relevance to CB 大股东 套利. URL HEAD-verified. |
| C-14 | 《可转换债券投资策略研究分析》 | 张宁, 冯芸; SJTU Antai | 2014 | opus-4.7-websearch | gap-6 | pending-fetch | 08 | SJTU Antai uploaded working paper. 可卖空 vs. 不可卖空 strategy regime distinction + mean-reversion + 股性价值 framework. URL HEAD-verified application/pdf 624 KB. Critical Rule 1 caveat: cite only strategy-design + constraint-analysis, NOT back-testing tables. |
| C-15 | 《可转债打破零违约记录，如何识别可转债市场信用风险？》 | China Chengxin Pengyuan (CSPY); 鹏元资信 | 2024-25 | opus-4.7-websearch | gap-1, gap-7 | pending-fetch | 08+11+06 | **Codex Round-2 arbitration:** broadened from 08+11 to 08+11+06 because 搜特/蓝盾 default and recovery-cash-flow material is directly relevant to 06. Fifth rating-agency channel beyond CCXI / Lianhe / 东方金诚 / 大公国际. Explicit 蓝盾 + 搜特 + 搜特退债 2024-03-12 利息违约 case coverage. URL HEAD-verified. Round-4-review-correction: the previously-missing `gap-1, gap-7` cell is restored; row now has 9 cells matching the Section-C header column count. |
| C-16 | 《可转债研究框架介绍及典型案例分析》 | 谢成; 中国证券投资者保护基金 投资者教育园地 | 2022-11-23 | opus-4.7-websearch | gap-1, gap-2, gap-7, gap-8, gap-9 (primer-level) | pending-fetch | 08 | Slide-deck primer; LOW-MEDIUM as primary; MEDIUM as supporting. URL HEAD-verified application/pdf 5.93 MB. Critical Rule 1 caveat: cite only conceptual framework slides, NOT worked numerical examples. |

### Coverage summary by gap

| Gap | Net-new C-rows | Strength |
|-----|----------------|----------|
| 1 (distressed workouts) | C-1, C-2, C-8, C-9, C-11, C-15, C-16 | STRONG |
| 2 (anti-dilution beyond 下修) | C-3, C-4, C-16 | STRONG |
| 3 (share-pledge → conversion) | C-3, C-12, C-13 | MEDIUM (upgraded from WEAK by Opus) |
| 4 (CSRC disclosure timing) | C-3 | STRONG |
| 5 (HKEX offshore) | — (explicit non-nomination) | OUT OF SCOPE (Batch 9 conditional) |
| 6 (T+0 + short-borrow) | C-7, C-14 | MEDIUM-HIGH (upgraded by Opus C-14) |
| 7 (post-2014 defaults) | C-1, C-8, C-9, C-11, C-15, C-16 | STRONG |
| 8 (强赎博弈) | C-6, C-10 | STRONG |
| 9 (下修博弈) | C-5, C-6 (C-12 indirect) | STRONG |

**Section C counts:** 16 net-new nominations (8 Codex + 8 Opus-4.7-websearch). AC-5.2 (≥3 net-new) closed with 16:1 margin.

### Acquisition lane for Round 2+

Per AC-5.3, Section-C rows whose `acquisition_status` is `pending-fetch` will be downloaded + Stage-A audited + matrix-row activated in Round 2+ as needed by Batch 5-9 card authoring. Rows that cannot be acquired by end of their referencing batch's round are moved to a `future-08-china` deferral list with one-line rationale; not re-litigated unless user explicitly requests.

---

## Section D — Audit log (Rounds 1 + 2)

### Round 1
- **Round 1 cross-agent archival preflight:** completed; no drift since Round 0. Log at `.humanize/discovery_rounds/chinese-cb-books-round-1-archival-preflight-2026-05-18.md`.
- **Section A 24-row symmetry check:** verified by `ls .claude/knowledge/08_convertible_bonds/cb-*.md | wc -l = 24` matches Section A row count.
- **Section B target_subcorpus values:** all in {08, 06, 11, 08+06, 08+11}; no row 04, 12-16, 18, 19 (AC-9 negative test passes).
- **Section C nomination_source values:** all in {codex, opus-4.7-websearch}; AC-5.1 amendment applies (see Plan Evolution Log entries Round 0 + Round 1).

### Round 2
- **Round 2 cross-agent archival preflight:** completed; no drift since Round 1. Log at `.humanize/discovery_rounds/chinese-cb-books-round-2-archival-preflight-2026-05-18.md`.
- **AC-5.1 user-approved amendment formalized:** user explicitly selected "Amend: admit opus-4.7-websearch" at Round 2 entry. Amended enum `{codex, gemini, both, opus-4.7-websearch}` recorded at Section C header. No row edits required since Round 1 rows already used `opus-4.7-websearch`.
- **C-3 (CSRC Disclosure Standard No. 60) acquired:** SSE-hosted URL fetched into `20_Chinese_Convertible_Bonds_Research/exchange_rules/CSRC/csrc-disclosure-standard-no-60.pdf`. Stage-A audit verdict OK 479.3 cpp / 29 pages. SHA256 `f07427fb1f9f6cb700dbda4f61b604fb882b4b919f41d808aa20c60a412b80f7`. Matrix row added at line 212 (`_corpus_planning/05_source_matrix.md`). `check_source_matrix.py` exits 0.
- **task6 Codex pressure-test arbitration verdict: REQUIRES_CHANGES** (output saved at `.humanize/discovery_rounds/chinese-cb-books-round-2-codex-arbitration-2026-05-18.md`). Corrections applied directly to Sections A/B/C:
  - Section A `cb-china-trading-mechanics`: action changed ADD_SUPPORTING → UPGRADE_PRIMARY (anchor on 安道全 2023 3ed; body rewrite deferred to Round 3).
  - Section A `cb-china-downward-conversion`: ADD_SUPPORTING retained, scope-trim note added (game-theory language moves to new card in Round 3).
  - Section B `cb-china-sse-szse-cb-trading-rules` renamed to `cb-china-exchange-price-limit-suitability-rules` and scope-narrowed (exchange-rulebook items only; not general T+0 / lot mechanics).
  - Section B `cb-china-downward-conversion-game-theory` renamed to `cb-china-downward-reset-signaling`.
  - Section B `cb-china-distressed-workouts` target_subcorpus broadened 08 → 08+06.
  - Section C C-2 / C-8 / C-11 / C-15 target_subcorpora broadened to include 06 per arbitration verdict.
- **First Batch-5 card authored:** `cb-china-csrc-disclosure-timing.md` with `Source Stance: primary-csrc` anchored on C-3. Dependency-order entry added to `_dependency_order.md`.
- **Per-08 FM006 stance vocabulary extended inventory-exactly:** `primary-csrc` admitted to per-08 branch in `scripts/kb/lint_cards.py` + `scripts/kb/build_manifest.py` + `_corpus_planning/07_subcorpus_08_stance_vocabulary.md`. `CSRC_STANDARD_60_PDF` path constant added to both validator files; included in `SUBCORPUS_08_PRIMARIES` frozenset.
- **Section-A ADD_SUPPORTING amendments NOT applied in Round 2 (Codex Round-2-review correction):** the Round-2 audit log previously claimed Section-A ADD_SUPPORTING frontmatter amendments were applied to 2 cards; this claim was incorrect — the actual cards (`cb-china-call-redemption-rules`, `cb-china-downward-conversion`) still cited only their pre-Round-2 supporting sources. The 3rd card (`cb-china-trading-mechanics`) is UPGRADE_PRIMARY pending body rewrite. Round 3 applies these amendments correctly (see Round-3 audit log below).

### Round 3 audit log (Codex Round-2-review remediation)

- **Section-A counts heading-line corrected:** from `3 ADD_SUPPORTING + 5 CROSS_LINK_ADD + 16 NO_CHANGE = 24` (stale; pre-arbitration) to `2 ADD_SUPPORTING + 1 UPGRADE_PRIMARY + 5 CROSS_LINK_ADD + 16 NO_CHANGE = 24` (current; post-arbitration).
- **Section-C C-8 / C-11 / C-15 target_subcorpus** corrected from `08+06+11` (non-AC-9 ordering) to canonical `08+11+06` (AC-9 enum-compliant per immutable IMMUTABLE-SECTION listing `{08, 06, 09, 11, 08+06, 08+09, 08+11, 11+06, 08+11+06}`).
- **Section-C C-3 acquisition_status** corrected from `pending-fetch` to `on-disk` (the PDF was acquired + audited + matrix-registered in Round 2; the status field was stale).
- **Round-3 Section-A ADD_SUPPORTING amendments actually applied** to `cb-china-call-redemption-rules.md` and `cb-china-downward-conversion.md`: `Supporting sources:` frontmatter augmented with 安道全 2023 3ed + 攻守 PDF entries at tight page ranges located via `pdftotext` (no `pp.TBD` placeholders; no chapter-wide ranges). Body unchanged. `Version family:` updated.
- **Round-3 UPGRADE_PRIMARY rewrite applied** to `cb-china-trading-mechanics.md`: `Primary raw source:` changed from 安道全 2014 2ed → 安道全 2023 3ed (post-2022 T+0/suspension/lot-conventions section at located page range); `Source Stance:` changed from `primary-anduquan` → `primary-anduquan-3ed`; 2014 2ed demoted to Supporting; 攻守 PDF added to Supporting; body `**Source:**` markers updated to cite 2023 pages. `_source_role_map.md` row updated accordingly.
- **Per-08 FM006 stance vocabulary extended:** `primary-anduquan-3ed` admitted inventory-exactly across `scripts/kb/lint_cards.py` (global `ALLOWED_SOURCE_STANCE` + per-08 `allowed_08` + path-stitching `elif v == "primary-anduquan-3ed":` branch + `ANDUQUAN_3ED_PDF` constant in `SUBCORPUS_08_PRIMARIES`), `scripts/kb/build_manifest.py` (mirror), and `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` ("Finalized admissible 08 stance set" updated from 8 to 9 admitted values).
- **`cb-china-csrc-disclosure-timing.md`** gains `topic_area: convertible_bonds` frontmatter field (AC-1 topology compliance per Round-2 contract success criterion 6 + Codex Round-2 review).

### Round 10 audit log (Codex Round-9 review remediation + AC-9 cross-vertical companions)

- **Section A stale-cell repairs (Codex Round-9 blocker 1):** lines 31 / 33 / 35 / 37 / 41 / 54 rewritten from "Predicted to receive ... Body unchanged" / "reserved for the planned" wording to current-state history naming the round in which the cross-link or migration was applied. Line 25 (`cb-arbitrage-strategy`) kept in Predicted form because Batch-8 target `cb-china-t-plus-zero-arbitrage` is genuinely still unauthored.
- **Section B no-call-commitments row repair (Codex Round-9 blocker 1 continued):** line 82 rewritten from "Full game-theoretic depth deferred to planned `cb-china-strong-call-game-theory` (Round 8+)" → "Full game-theoretic depth carried in `cb-china-strong-call-game-theory.md` (authored Round 9; cross-links between the two Batch-7 game-theory cards added Round 9)".
- **ASCII diagram fix on cb-china-strong-call-game-theory.md (Codex Round-9 blocker 2):** the strategic-decision diagram (lines 45-77) and the PV-decomposition code block (lines 105-119) were rewritten to use ASCII-only characters (`+`, `-`, `|`, `->`, `v`, `>=`, `*`, `Sum`, `in`). All 12 Source markers preserved. Validators continue to exit 0. AC-12 Critical-Rule-3 compliance restored.
- **AC-9 cross-vertical companion cards authored:** `rm-chinese-cb-default-cohort-attribution.md` under `.claude/knowledge/11_risk_management/` (Source Stance `primary-mcneil`, anchor McNeil pp.425-470; NAFMII Dajia 2024 + Lianhe 2025 + SPC 2020 as Supporting); `fi-chinese-cb-recovery.md` under `.claude/knowledge/06_fixed_income_and_credit/` (Source Stance `primary-lando`, anchor Lando pp.130-200; Lianhe 2025 + NAFMII Dajia 2024 + SPC 2020 + Lando pp.60-130 + Calamos pp.130-170 as Supporting). Both back-link to their 08 pair cards per AC-9 + v11 Round 9 AC-20 Phase A/B precedent.
- **Per-subcorpus stance vocabulary unchanged (Crepey precedent applied):** no admission of `primary-nafmii-dajia` to the per-11 FM006 branch or `primary-lianhe-research` to the per-06 FM006 branch. The Chinese-CB practitioner sources remain Supporting on 11 / 06, mirroring how Crepey is matrix-authorized for `06, 11` but excluded from per-11 stance vocabulary (Crepey appears Supporting on `rm-portfolio-xva-aggregation`). This precedent decouples cross-vertical citation from per-subcorpus stance-vocabulary churn.
- **Cross-vertical companion dep-order + role-map updates** in lockstep: subcorpus 11 `_dependency_order.md` gains rm-chinese-cb-default-cohort-attribution entry in Batch 3 (prerequisites: rm-credit-risk-metrics-restatement, rm-credit-var-portfolio, rm-loss-distribution-anatomy); subcorpus 06 `_dependency_order.md` gains fi-chinese-cb-recovery entry as v13a Round-10 cross-vertical companion (prerequisites: fi-default-models-and-recovery, fi-credit-spread-machinery). Both subcorpora's `_source_role_map.md` files gain per-card rows. Subcorpus 06 header updated 22→23 rows.

## Section E — Forward instructions for downstream rounds (rewritten Round 10 from current state)

The instructions below reflect the CURRENT state after Rounds 0-10. Past rounds' work is in the per-round Section-D audit log. Round numbering below begins at 11 because Rounds 0-10 are now history.

### Completed through Round 10 (do NOT re-do)

- **Round 0 (M0):** PDF Stage-A + Stage-B audits for 安道全 2023 3ed + 攻守 PDFs; Codex + Opus Round-0 Discovery (16 Section-C nominations); archival preflight.
- **Round 1 (M1+M2-partial):** delta-list authored; matrix rows for 安道全 2023 3ed + 攻守 PDF (rows 210, 211); user-approved AC-5.1 amendment groundwork.
- **Round 2 (M2-continued + M3-start):** AC-5.1 amendment formalized; C-3 (CSRC Standard No. 60) acquired + matrix row 212; first Batch-5 card `cb-china-csrc-disclosure-timing` authored; per-08 FM006 admitted `primary-csrc`; Codex task6 arbitration applied to Sections A/B/C.
- **Round 3 (Codex-Round-2-review remediation):** AC-9 enum compliance (`08+11+06`); C-3 acquisition_status → on-disk; `topic_area: convertible_bonds` admitted; Section-A ADD_SUPPORTING applied to 2 cards; UPGRADE_PRIMARY rewrite of `cb-china-trading-mechanics`; per-08 FM006 admitted `primary-anduquan-3ed`; parser extensions (topic_area key, underscore in field-name regex, CJK punctuation in CITE-001 path regex).
- **Round 4 (delta-list-final-repair + Batch-6-start):** Section-A page ranges substituted with actual values (no `pp.TBD`); C-15 row malformation repaired; Section E rewritten; cb-china-downward-conversion scope-trimmed; C-1, C-9, C-11 acquired + matrix rows added; `cb-china-distressed-workouts` (Batch-6 first card) authored.
- **Round 5 (governance drift + Batch-6 second card):** Lianhe page-span 3-way reconciliation pp.1-15; Section B distressed-workouts forward-marker removal + STATUS annotation; dependency-order cleanup; source-role-map header + stance-distribution + 5-row refresh; matrix rows 213/214/215 subcorpora extension (08, 11 / 08, 11 / 08, 11, 06); `cb-china-default-cohort-attribution` (Batch-6 second card) authored anchored on NAFMII Dajia 2024 with 4-stage life-cycle taxonomy; `primary-nafmii-dajia` admitted in lockstep.
- **Round 6 (Batch-7 first card + Section-A CROSS_LINK_ADD batch 1):** `cb-china-no-call-commitments.md` authored (Batch-7 first card) anchored on 安道全 2023 3ed pp.41-45 (不赎回承诺 cluster) reusing `primary-anduquan-3ed`; citation-density normalization on `cb-china-default-cohort-attribution.md` (23 markers → 11); Section-A frontmatter CROSS_LINK_ADD applied to `cb-conversion-feature-mechanics` (`cb-china-csrc-disclosure-timing`), `cb-default-and-recovery` (`cb-china-distressed-workouts` + `cb-china-default-cohort-attribution`), and `cb-credit-spread-machinery` (`cb-china-default-cohort-attribution`); source-role-map prose 26→27 cards; vocab-doc prose 24→27 cards.
- **Round 7 (Section-A See-Also body bullets + cb-mandatory-and-exotic-structures partial cross-link):** body `## See Also` bullets added on the 3 cards whose Repo touchpoints gained Round-6 cross-links (mirroring the frontmatter changes into the prose surface); `cb-mandatory-and-exotic-structures` received the previously-gated `[[cb-china-no-call-commitments]]` cross-link (the `[[cb-china-strong-call-game-theory]]` half stayed gated pending the target card's existence).
- **Round 8 (Batch-7 second card — downward-reset-signaling):** `cb-china-downward-reset-signaling.md` authored anchored on 安道全 2023 3ed pp.25-83 (向下修正 strategic + signaling cluster); Koziol 2004 pp.50-100 migrated here from `cb-china-downward-conversion` as Supporting per Round-4 scope-trim plan (originally planned to anchor on C-5 Martin/Qiu/Zhang 2015, but that paper was deferred — the on-disk 安道全 3ed practitioner anchor proved sufficient and avoided blocking on academic-paper acquisition); the planned-card-marker in `cb-china-downward-conversion` body replaced with the live cross-link; `primary-anduquan-3ed` stance count incremented to 3; source-role-map prose 27→29 cards (the +2 is from R6 no-call-commitments newly listed in the 5-card-authored-in-v13a tally plus R8 downward-reset-signaling); vocab-doc prose 27→29 cards.
- **Round 9 (Section E rewrite + role-map line 80 fix + Batch-7 third card):** Section E rewritten from post-Round-4 to post-Round-8 state; role-map line 80 phrasing fix; `cb-china-strong-call-game-theory.md` authored anchored on 安道全 2023 3ed pp.27-71 (§1.10 不强赎 strategic-decision content: 2021 57% no-call statistic, four publicly-stated reasons, 缺钱时拿现金/不缺钱时拿股权 framework, 英科转债 case study); `primary-anduquan-3ed` stance count incremented to 4 (already-admitted); previously-gated `cb-mandatory-and-exotic-structures` ← `[[cb-china-strong-call-game-theory]]` Section-A CROSS_LINK_ADD applied; source-role-map prose 29→30 cards; vocab-doc prose 29→30 cards.
- **Round 10 (Codex-Round-9 blocker close + AC-9 cross-vertical companions):** Section A lines 31/33/35/37/41/54 + Section B line 82 stale-cell rewrites; ASCII diagram fix on `cb-china-strong-call-game-theory.md` (lines 45-77 + 105-119 rewritten); `rm-chinese-cb-default-cohort-attribution.md` authored under subcorpus 11 (Source Stance `primary-mcneil`, anchor McNeil pp.425-470, Chinese-CB practitioner sources as Supporting only per Crepey precedent); `fi-chinese-cb-recovery.md` authored under subcorpus 06 (Source Stance `primary-lando`, anchor Lando pp.130-200, Chinese-CB practitioner sources as Supporting only); subcorpus 11 + 06 governance artifacts (`_dependency_order.md` + `_source_role_map.md`) updated in lockstep; no per-subcorpus stance-vocabulary changes (Crepey-precedent decouples cross-vertical citation from per-subcorpus stance churn); manifest updated.

### Round 11 (NEXT ROUND — Batch-5 remainder + Batch-8 + conditional Batch-9 + Section-C augmentation)

1. R11 preflight.
2. **Batch-5 remainder** (deferred from Round 6+ because specific SSE/SZSE/CSDC document URLs need manual web search beyond the generic site URLs in `_candidate_anchors.md:47`):
   a. Locate official SSE / SZSE / CSDC CB-trading-rule PDF URLs via web search on `www.sse.com.cn`, `www.szse.cn`, and `www.chinaclear.cn`.
   b. Acquire each PDF via curl + Stage-A audit.
   c. Add matrix rows.
   d. Admit `primary-sse-szse` and `primary-csdc` inventory-exactly ONLY after the cards cite them.
   e. Author `cb-china-exchange-price-limit-suitability-rules.md` anchored on SSE/SZSE 《可转换公司债券交易实施细则》.
   f. Author `cb-china-csdc-settlement-mechanics.md` anchored on CSDC 《可转换公司债券登记结算业务实施细则》.
3. **Batch-8 card:** acquire + audit C-14 (SJTU Antai 张宁+冯芸 2014); verify C-7 SSRN ID. Author `cb-china-t-plus-zero-arbitrage.md`.
4. **Conditional Batch-9:** attempt HKEX Listing Rules Ch.13 + Ch.15 acquisition. If both pass Stage-A audit, author `cb-china-hkex-offshore-cb-comparison.md`. If acquisition fails, mark Section-B row `future-08-china` with one-line rationale per AC-5.3 negative test.
5. **Section-A CROSS_LINK_ADD batch:** `cb-arbitrage-strategy` ← `[[cb-china-t-plus-zero-arbitrage]]` (Batch-8 target lands this round); any further newly-unblocked Section-A entries.
6. **Optional Section-C augmentation:** if C-5 (Martin/Qiu/Zhang 2015) or C-6 (Tan+Cai CFRN) or C-10 (Kong+Yu NEFU 2023) is acquired this round, ADD_SUPPORTING to `cb-china-downward-reset-signaling` (C-5/C-6) and/or `cb-china-strong-call-game-theory` (C-6/C-10) on the Supporting sources line.

### Round 12 (M5 — Volume + HTML + manifest scaling)

1. R12 preflight.
2. Expand `volumes/cb-volume-draft.md` Chapter 6 with sub-sections 6.4-6.9 covering Batches 5-9 new content. Activate the previously-out-of-scope Section 6.4 (distressed CB practice).
3. Update `.claude/knowledge/08_convertible_bonds/_chapter_overviews.md` `CHAPTER_OVERVIEW_MAP_V1` JSON block to list every new card in its topical chapter; preserve `allow_duplicate_card_coverage: true`.
4. Rebuild `.claude/dist_volumes/cb-book.html` via `scripts/kb/build_html_volumes.py --strict` and verify byte-identical SHA256 on two successive builds.
5. Bump `MIN_CARDS` in `scripts/kb/smoke_manifest_scaling.py` to current manifest count AFTER all card-authoring batches land. Add the Chinese-CB required-predicate bundle (8-10 FTS5 predicates per AC-11).

### Round 13 (M6 — v13a interim closure AC-13.1)

1. R13 preflight.
2. Run full v13a closure gate: `lint_cards.py`, `--check-deps`, `--check-skills`, `--check-style-guide`, `--check-primitives`, `check_source_matrix.py`, `build_manifest.py --retraction-check`, `pytest scripts/kb/tests/ tools/tests/`.
3. Issue GT-AC-7-a (v13a interim) Codex review via `/humanize:ask-codex` per AC-13.1 positive test.
4. Update `STATUS.md` with v13a interim entry.
5. RETAIN `_phase_0_delta_list.md` for v13b carry-over (do NOT delete yet).

### Round 14 (M6 — v13b final closure AC-13.2 + delta-list deletion)

1. R14 preflight.
2. Final volume + HTML + cross-vertical gates including `check_volume_citations.py` and `lint_cards.py --check-document volumes/cb-volume-draft.md`.
3. Issue GT-AC-7-b (v13b final) Codex cross-vertical review using v11 Round 9 AC-20 Phase A/B template.
4. On `AGREE` / `AGREE_WITH_CHANGES_APPLIED`: delete `_phase_0_delta_list.md`; update `STATUS.md` with v13b final closure section (matches the v11 Round 9 closure pattern).
