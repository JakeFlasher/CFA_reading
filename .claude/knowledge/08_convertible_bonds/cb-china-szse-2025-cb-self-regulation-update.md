---
Use when: explaining the China onshore SZSE-side 2025 self-regulation update for convertible bonds — repurchased-shares-for-conversion rules, the 3-5 trading-day pre-announcement requirement for interest-payment events, the §32 holder-application same-day fixed-sequence processing order, and the relationship to the older 2022 SZSE trading rules — that the SZSE 上市公司自律监管指引第15号——可转换公司债券 (2025 年修订) codifies and that supersedes prior issuer-side guidance
Primary raw source: 20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf pp.1-12
Supporting sources:
  - 20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf pp.1-14
  - Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.27-71
  - Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf pp.17-48
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-call-redemption-rules.md
  - .claude/knowledge/08_convertible_bonds/cb-china-downward-conversion.md
  - .claude/knowledge/08_convertible_bonds/cb-china-strong-call-game-theory.md
  - .claude/knowledge/08_convertible_bonds/cb-china-csdc-settlement-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-china-exchange-price-limit-suitability-rules.md
Out of scope: SSE-side parallel 2025 self-regulation guideline (separate PDF, not on disk in v18); CSRC-level disclosure rule updates (CSRC Standard No.60 already cited elsewhere); CSDC-side settlement implementation (covered in `cb-china-csdc-settlement-depth-2023-2025`); strong-call valuation arithmetic (cf. Critical Rule 1); cross-border / Bond Connect mechanics
Version family: SZSE 自律监管指引第15号 (2025 年修订, effective 2025); SZSE 2022 trading rule 深证上[2022]719号 (prior); 安道全 2023 3ed; 攻守 1ed
CFA Relevance: extension
Source Stance: primary-szse-2025
topic_area: convertible_bonds
deliverable-ready: true
---

# SZSE 2025 Convertible-Bond Self-Regulation Update

## Intuition

The SZSE Shenzhen exchange's 上市公司自律监管指引第15号——可转换公司债券
(2025 年修订) is the current SZSE-side issuer-self-regulation rule
for Chinese onshore convertible bonds, post-dating the 2022 trading
rule (深证上〔2022〕719号) already cited in
[`cb-china-csdc-settlement-mechanics`](cb-china-csdc-settlement-mechanics.md#definition).
The 2025 revision narrows the issuer-side discretion surface and
disambiguates a depository operational-sequencing question in three
structurally-distinct ways relative to the 2022 rule: (a) treasury /
repurchased shares are now explicitly eligible to be used as the
share-source for CB conversion (alongside new-issue shares), (b)
issuer-side interest-payment events on outstanding CBs must be
pre-announced 3-5 trading days in advance (whereas the prior
practice allowed shorter notice), and (c) §32 codifies the fixed
processing order for HOLDER-side same-day applications on the same
CB position: `交易或者转让` (trading / transfer) FIRST, then `回售`
(put-back), then `转股` (conversion), then `转托管` (custody-transfer)
LAST — codifying what was previously implementation-defined and
explicitly NOT including redemption in the sequence. The first two
items are issuer-side; the §32 fixed-sequence rule is a holder-side
processing rule that the depository applies. Trading-mechanics,
suitability, and settlement otherwise remain governed by their
respective 2022-baseline rules. **Source:** SZSE Guideline 15
(2025) §1-§4 + §32 pp.1-12; SZSE 2022 rule §1-§9 pp.1-9.

```
   SZSE 2022 rule (issuer- + holder-side baseline)
   -----------------------------------------------
   strong-call notice            |  discretionary timing
   downward-conversion           |  board-vote → shareholder-vote → file
   interest-payment notice       |  T-1 or shorter pre-announce
   share-source for convert      |  new-issue only (implicit)
   same-day holder-application   |  implementation-defined (implicit)

   SZSE Guideline 15 (2025 self-regulation update — THIS CARD)
   -----------------------------------------------------------
   strong-call notice            |  unchanged (trading rule still applies)
   downward-conversion           |  unchanged (vote + file)
   interest-payment notice       |  3-5 trading-day pre-announce REQUIRED
   share-source for convert      |  new-issue OR treasury / repurchased
   same-day holder-application   |  fixed-sequence per §32:
     trading/transfer → put-back → conversion → custody-transfer
     (redemption NOT in sequence)
```

## Definition

The SZSE Guideline 15 (2025 revision) covers three behavioral
classes (two issuer-side, one holder-side processing-order) that
prior rules left implicit or implementation-defined. **Source:**
SZSE Guideline 15 (2025) §2-§4 + §32 pp.1-12.

- **Repurchased-shares share-source for conversion**: the rule
  permits the issuer to use treasury or otherwise-repurchased
  shares to fulfill CB conversion deliveries, in addition to
  new-issue shares from authorized share-capital. The prior
  default convention (per 2022 SZSE trading rule + 安道全 2014/2023
  practitioner overview) was new-issue-only. **Source:** SZSE
  Guideline 15 (2025) §2 pp.1-2; 安道全 (2023) Ch.3 pp.27-71.

- **Interest-payment pre-announcement (3-5 trading days)**: the
  issuer MUST pre-announce CB-coupon-payment events on the SZSE
  disclosure channel a minimum of 3 and a maximum of 5 trading
  days before the actual payment date. Prior practice allowed
  shorter notice; the rule narrows the disclosure window so that
  CB holders (including arbitrage-fund holders running carry-
  decomposition trades) have a deterministic ex-interest reference
  date for the trading rule's price-limit calculation referenced
  in [`cb-china-csdc-settlement-mechanics`](cb-china-csdc-settlement-mechanics.md#mathematical-reasoning).
  **Source:** SZSE Guideline 15 (2025) §3 pp.2-3; 攻守 (2020) §交易规则
  pp.17-48.

- **Same-day holder-application fixed-sequence (§32)**: when a CB
  holder submits multiple applications on a single trading day on
  the same CB position — covering the four application types
  `交易或者转让` (trading or transfer), `回售` (put-back), `转股`
  (conversion), and `转托管` (custody-transfer) — §32 mandates a
  fixed processing order in exactly that sequence: trading/transfer
  FIRST, then put-back, then conversion, then custody-transfer
  LAST. Redemption is explicitly NOT one of the four application
  types and does NOT enter the sequence; redemption events
  (maturity, strong-call) flow through a separate
  issuer-account-to-holder-account channel governed by the
  trading-rule + CSDC settlement layer. Prior practice was
  implementation-defined. This matters for the holder-side
  practitioner trying to time, e.g., a put-back exercise against a
  pending custody-transfer — the §32 rule means the put-back will
  process before the custody-transfer on the same day, regardless
  of submission order. **Source:** SZSE Guideline 15 (2025) §32
  pp.11-12.

## Mathematical Reasoning

The 2025 revision narrows the issuer-side discretion surface and
disambiguates the holder-side same-day processing order. The
structural effect is captured by three identities. **Source:** SZSE
Guideline 15 (2025) §2-§4 + §32 pp.1-12; SZSE 2022 trading rule
§1-§9 pp.1-9; 安道全 (2023) Ch.3-Ch.8 pp.27-71.

```
share-source admission set:
  S_admitted_share_source = {new_issue}                 (pre-2025)
                          → {new_issue ∪ treasury}      (post-2025)
                          
interest-payment notice window:
  τ_pre_announce ∈ [0, T-1]                              (pre-2025)
                  → [3, 5] (trading days)               (post-2025)
                  
same-day holder-application processing order (§32):
  ord(applications on day t) = implementation-defined  (pre-2025)
                             → ord = (trading/transfer,
                                      put-back,
                                      conversion,
                                      custody-transfer) (post-2025)
  application_set = {trading/transfer, put-back,
                     conversion, custody-transfer}
                    (redemption ∉ application_set)
```

**Source:** SZSE Guideline 15 (2025) §2-§4 + §32 pp.1-12.

The treasury-share admission has a structurally-distinct effect
on the dilution-arithmetic baseline that
[`cb-conversion-feature-mechanics`](cb-conversion-feature-mechanics.md#mathematical-reasoning)
states: if the issuer uses treasury shares to fulfill conversion,
total shares outstanding does NOT increase by the converted-CB
share-count, and the dilution term `Δ_dilution = q · M · F` from
the conversion-feature card simplifies because the per-share
ownership of pre-existing holders is not diluted (only the
treasury balance is reduced). **Source:** SZSE Guideline 15 (2025)
§2 pp.1-2; 安道全 (2023) Ch.3 pp.27-30.

The 3-5-trading-day interest-payment pre-announce window
deterministically fixes the ex-interest reference date the SZSE
trading rule uses to set the next-day price-limit reference price
(`P_ref_next = P_close_today − interest_per_face`, codified in
the 2022 trading rule §3 pp.3-4 + cited in
[`cb-china-csdc-settlement-mechanics`](cb-china-csdc-settlement-mechanics.md)).
**Source:** SZSE Guideline 15 (2025) §3 pp.2-3; SZSE 2022 trading
rule §3 pp.3-4.

The §32 fixed-sequence holder-application processing order has a
holder-side strategic-interaction effect distinct from issuer-side
notice/proposal timing. Because trading/transfer processes BEFORE
put-back on the same day, a holder who submits both a put-back
application and a same-day sell-side trade order will see the
trade settle (or fail-to-match) first; the put-back applies to the
residual position only. Because put-back processes BEFORE
conversion, a holder who submits both put-back and conversion on
the same day will see the put-back consume the position first;
the conversion applies only if the put-back is rejected. Because
custody-transfer processes LAST, a same-day custody-transfer will
operate on the position state remaining after the trading,
put-back, and conversion applications have applied. The
strong-call / downward-conversion same-day issuer-notice scenarios
that the 2014/2023 安道全 practitioner literature discusses are
governed by the trading-rule + CSDC settlement layer (where issuer
notices flow through disclosure channels and are NOT
holder-application types in the §32 sense), not by §32 itself.
**Source:** SZSE Guideline 15 (2025) §32 pp.11-12; 安道全 (2023)
Ch.3-Ch.5 pp.27-50.

## See Also

- [`cb-china-call-redemption-rules.md`](cb-china-call-redemption-rules.md) — strong-call rule machinery; redemption flows through a separate issuer-account-to-holder-account channel and is NOT in the §32 holder-application sequence
- [`cb-china-downward-conversion.md`](cb-china-downward-conversion.md) — downward-conversion mechanics layer; the §32 holder-application sequence does not reorder issuer-side downward-conversion proposals
- [`cb-china-strong-call-game-theory.md`](cb-china-strong-call-game-theory.md) — issuer-holder strategic interaction at the strong-call decision layer; orthogonal to §32 holder-application processing
- [`cb-china-csdc-settlement-mechanics.md`](cb-china-csdc-settlement-mechanics.md) — ex-interest pricing baseline that the 3-5-day pre-announcement window stabilizes
- [`cb-china-exchange-price-limit-suitability-rules.md`](cb-china-exchange-price-limit-suitability-rules.md) — companion price-limit / suitability rules still governed by 2022 SSE/SZSE compilation
- [`cb-conversion-feature-mechanics.md`](cb-conversion-feature-mechanics.md) — dilution arithmetic that treasury-share-source modifies

## Escalate to Raw When

Open SZSE Guideline 15 (2025 revision) §2-§4 + §32 pp.1-12
directly for the text of the three rules: §2-§3 cover repurchased-
shares-as-share-source and the 3-5-trading-day interest-payment
pre-announcement (issuer-side); §32 codifies the holder-side
same-day fixed-sequence application processing order (`交易或者
转让 → 回售 → 转股 → 转托管`) with redemption explicitly absent.
**Source:** SZSE Guideline 15 (2025) §2-§4 + §32 pp.1-12.

Open the SZSE 2022 trading rule 深证上[2022]719号 §1-§9 + §39-§40
pp.1-14 for the still-controlling exchange-side trading and
settlement conventions (full-price quotation, T+0, ex-interest
treatment, three trading methods). **Source:** SZSE 2022 trading
rule §1-§9 pp.1-9, §39-§40 pp.13-14.

Open 安道全 (2023 3ed) Ch.3-Ch.8 pp.27-71 for the Chinese
practitioner overview of issuer-side disclosure cadence + holder-
side strategic-response patterns under the post-2022 rule regime
(pre-dates the 2025 guideline revision but documents the prior
discretionary baseline the 2025 rule constrains). **Source:**
安道全 (2023) Ch.3-Ch.8 pp.27-71.
