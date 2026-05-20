---
Use when: explaining the China-market distinction between **可转债 (CB)** and **可交债 (Exchangeable Bond, EB)** per 攻守's framing — "牛市都一样, 熊市大不同" (similar in bull markets, very different in bear markets), driven by the shareholder-incentive asymmetry on 下修 willingness
Primary raw source: Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf pp.38-62
Supporting sources:
  - Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.10-59
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-china-downward-conversion.md
  - .claude/knowledge/08_convertible_bonds/cb-issuer-motives.md
Out of scope: cross-jurisdictional EB taxonomy outside China (e.g., US-style exchangeable bonds), specific regulator-rule pin-down (CSRC release versions), broker-handling logistics
Version family: 攻守 2020 1ed; 安道全 2023 3ed
CFA Relevance: extension
Source Stance: primary-tao-tao-hai
deliverable-ready: true
---

# China Convertible Bond — 可转债 vs 可交债 (CB vs EB) Comparison

## Intuition

A 可转债 (CB) is a bond issued by company A that the holder can
convert into **company A's own newly-issued common shares**;
conversion creates new shares for the issuer (an equity-issuance
in disguise). A 可交债 (EB) is a bond issued by company A whose
holder can exchange the bond for **company A's HOLDING of company
B's already-existing common shares** (a stake company A already
owns and pledges as collateral). 攻守 captures the practitioner
intuition as **牛市都一样, 熊市大不同** — in bull markets the
two instruments behave similarly because both ride the underlying
toward the strong-call trigger; in bear markets they diverge
sharply because of the shareholder-incentive asymmetry on 下修
willingness. **Source:** 攻守 (2020) Ch.3 §11 pp.61-62.

```
   shareholder incentive on 下修 (lower conversion strike):

      可转债 (CB)              可交债 (EB)
      ────────────             ────────────
      issuer wants conversion   shareholder owns the upside on B
      to avoid put-back AND     and may NOT want to give bondholders
      dilution-cost is paid by  more B-shares; would rather repay
      ALL shareholders          cash than 割肉 (cut flesh)
      → revises aggressively    → may NOT revise → EB trades like
        on bear-market dips        a low-yield bond
```

## Definition

The two products share many structural primitives — conversion
ratio, strike, hard / soft call provisions, downward-conversion
right — because the regulator modeled the EB framework on the
established CB framework. The author identifies several
operational differences that materially change the P&L profile.
**Source:** 攻守 (2020) Ch.3 §10-§11 pp.58-62.

- **Underlying-share source.** CB conversion creates new issuer
  shares (dilutive); EB exchange transfers existing pledged
  target-company shares (non-dilutive on target). **Source:**
  攻守 (2020) Ch.3 §11 pp.61-62.
- **Issuer / shareholder incentive.** For the CB issuer, conversion
  IS the desired outcome (it cancels the debt). For the EB
  shareholder, exchange is **giving up the upside** on shares
  already held — a "red envelope" handed from shareholder to
  bondholder; the shareholder may prefer to redeem cash. **Source:**
  攻守 (2020) Ch.3 §11 pp.61-62.
- **下修 (downward-revision) willingness.** In bear markets,
  CB issuers routinely revise `K_c` downward to avoid put-back
  ("送红包" to holders, paid by shareholder dilution). EB
  shareholders may NOT revise: each revision gives more B-shares
  to bondholders, which is "从股东身丆割万的肉" ("flesh cut from
  the shareholder's body") via the loss-aversion / 剥夺错觉
  (endowment-bias) mechanism the author cites. **Source:** 攻守
  (2020) Ch.3 §11 pp.61-62.
- **Implication on option value.** Because 下修 willingness is
  weaker on the EB side, the author argues EB's embedded-option
  value is far lower than CB's; investors should treat EB as a
  bond requiring higher after-tax yield, not as an "equity-like
  hybrid". **Source:** 攻守 (2020) Ch.3 §11 pp.62.
- **Other operational differences** (per Ch.3 §10): EB's down-
  revision procedure is faster (issuer-only approval) than CB's
  (advance shareholder notice + 2/3 vote); EB put-back periods
  are typically shorter (often last year only) than CB's (often
  last two years); EB conversion-quantity limit equals actual
  holdings (CB allows over-application to the in-hand quantity).
  **Source:** 攻守 (2020) Ch.3 §10 pp.59-61.

```
   per-dimension contrast:

      Dimension                 可转债 (CB)             可交债 (EB)
      ───────────────────       ──────────────          ──────────────
      Underlying source         issuer's new shares     issuer's holding of B
      Dilution                  yes (new supply)         no (existing transfer)
      Issuer revise 下修        routinely in bear        rarely (割肉 effect)
      Embedded-option value     full                     materially lower
      Down-revision procedure   advance notice + vote    issuer-only
      Put-back period           typically 2 years        typically 1 year
```

## Mathematical Reasoning

The dilution distinction is the deepest analytical wedge. CB
conversion creates NEW issuer shares; the issuer's share count
rises at conversion, and existing shareholders bear the dilution.
EB exchange transfers EXISTING shares from the issuer's pledged
holdings of the target company; the target-company share count is
unchanged, so there is no dilution feedback on the target. The
author's framing is that CB conversion is in effect an equity
issuance in disguise, while EB exchange is a collateral transfer.
**Source:** 攻守 (2020) Ch.3 §11 pp.61-62.

The bear-market asymmetry is the second analytical wedge. CB
issuers routinely revise `K_c` downward to avoid put-back ("送红包"
to bondholders, paid by shareholder dilution that is spread across
the broader shareholder base). EB shareholders may NOT revise: each
revision concedes more of THEIR pledged B-shares directly to
bondholders ("从股东身丆割万的肉"), and the loss-aversion / 剥夺
错觉 effect the author cites makes that concession harder to
accept than ordinary dilution. The asymmetric incentive collapses
the EB's embedded-option value toward bond-like in bear regimes,
justifying the author's "treat EB as a bond" recommendation.
**Source:** 攻守 (2020) Ch.3 §11 pp.61-62.

## See Also

- [`cb-china-trading-mechanics.md`](./cb-china-trading-mechanics.md#definition)
  — trading-rules layer shared by both products.
- [`cb-china-downward-conversion.md`](./cb-china-downward-conversion.md#definition)
  — the 下修 mechanics on the CB side, asymmetric with the EB
  case discussed here.
- [`cb-issuer-motives.md`](./cb-issuer-motives.md#intuition)
  — the issuer-incentives framing this card extends to the
  shareholder-as-issuer EB case.

## Escalate to Raw When

Open 攻守 (2020) Ch.3 §10 pp.58-61 directly when the reader needs
the seven operational-difference dimensions (face / lot / put-back
period / conversion-quantity rule / investor eligibility / etc.)
beyond the four 攻守 emphasizes in §11. **Source:** 攻守 (2020)
Ch.3 §10 pp.58-61.

Open 攻守 (2020) Ch.3 §11 pp.61-62 when the reader needs the
shareholder-incentive asymmetry argument or the 牛市都一样 / 熊
市大不同 motivating example. **Source:** 攻守 (2020) Ch.3 §11
pp.61-62.
