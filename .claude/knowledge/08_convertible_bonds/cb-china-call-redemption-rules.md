---
Use when: explaining China onshore convertible-bond strong-call (强赎) rules — typical 130%-of-strike trigger, the 15-of-30-day window, and the screw-clause forced-conversion dynamic that follows
Primary raw source: Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf pp.80-150
Supporting sources:
  - Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf pp.95-130
  - Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf pp.50-78
  - Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.27-71
  - Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf pp.17-48
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-call-and-put-protection.md
  - .claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md
Out of scope: prospectus-level call-price accretion, accrued-interest payable on call, regulatory disclosure timing
Version family: 安道全 2014 2ed; Calamos 2003 1ed; DeSpiegeleer 2014 1ed; 安道全 2023 3ed (added v13a Round 3 ADD_SUPPORTING); 攻守 1ed PDF (added v13a Round 3 ADD_SUPPORTING)
CFA Relevance: extension
Source Stance: primary-anduquan
deliverable-ready: true
---

# China Convertible-Bond Call-Redemption Rules

## Intuition

China onshore convertibles (可转债) almost universally include a **strong
call** (强赎) provision: the issuer may force redemption at face value
once the share price has spent a configurable window above a high
multiple of the strike. The standard practitioner-quoted parameters are
"15 of the last 30 trading days at ≥130% of `K_c`". Once triggered, the
issuer's announcement typically gives holders a roughly month-long
window to convert voluntarily; remaining bonds are redeemed at face.
The trigger is the structural mechanism that mid-life converts the
average China-onshore CB into equity. **Source:** 安道全 (2014) §3-§5
pp.80-150.

```
strong-call trigger lifecycle (qualitative):

  share price S(t)
       ^
       |        ____________ 130% × K_c level
       |       /
       |      /  threshold breached
       |     /   for 15 of last 30 days
       |    /                       |
   K_c |---+----------------- ------+--- forced conversion +
       |   |                        |    redemption window opens
       |   |                        |
       +-------------------------- t ---+----> t
                                        |
                                  bond delisted
                                  (or 100% face redemption)
```

## Definition

The **strong-call** (`强赎`) provision in a typical China onshore
convertible prospectus carries the following parameter triple. **Source:**
安道全 (2014) §3 pp.80-100.

- **Trigger multiple** `α`: the share-price ratio above the conversion
  strike `K_c` that arms the call. Typical practitioner value is
  `α = 130%`. Higher-quality issuers may use `α = 120%`; lower-quality
  may use `α = 150%`. **Source:** 安道全 (2014) §3 pp.80-100.
- **Window length** `M-of-N`: the daily-close threshold-counting
  convention. Typical value is `15-of-30` consecutive trading days.
  **Source:** 安道全 (2014) §3 pp.85-105.
- **Notice period** `T_notice`: the issuer-announcement window during
  which holders may either convert or accept the par redemption. Typical
  value is 20-30 trading days from the issuer's call notice. **Source:**
  安道全 (2014) §4 pp.100-130.

The mathematical structure mirrors the **soft call** as defined in the
[call-and-put card](./cb-call-and-put-protection.md#definition): the
issuer's right is gated on a parity-trigger rule with a path-dependent
trailing-window observation. **Source:** Calamos (2003) §6 pp.95-130;
DeSpiegeleer et al. (2014) §2.5 pp.50-78.

After triggering, holders face a **screw-clause** decision: if the
bond's intrinsic conversion value (parity) exceeds the par redemption
price `P_call` (typically 100% of face), rational holders convert;
otherwise they accept par. Because the trigger is set at
`α · K_c = 130% · K_c`, parity is roughly `q · 130% · K_c = 130% · F`
at the moment of trigger, well above `P_call = 100% · F` — so rational
holders convert. **Source:** Calamos (2003) §6 pp.95-130.

The China-onshore screw-clause has an additional **liquidity dimension**:
the issuer's announcement of the call is typically followed by a
multi-day liquidity squeeze in the bond as exchange-listed quotes
collapse toward parity. **Source:** 安道全 (2014) §5 pp.130-150.

## Mathematical Reasoning

The path-dependent trigger condition can be written as a counting
indicator. **Source:** 安道全 (2014) §3 pp.85-105.

```
Call-trigger indicator (M-of-N over trailing window):

  K(t) := sum_{i=1}^{N} 1{ S(t - i+1) ≥ α · K_c }

  Trigger fires at t if K(t) ≥ M
```

Once fired, the issuer's optimal-call decision tree from the
[issuer-motives card](./cb-issuer-motives.md#mathematical-reasoning)
applies: the issuer compares the cost of further dilution against the
cost of further coupon outlay. In the strong-call regime, the
issuer-optimal action is almost always to call immediately because
parity has already exceeded `α · F > P_call`. **Source:** 安道全 (2014)
§4 pp.100-130; Calamos (2003) §6 pp.95-130.

The **rational holder's choice** during the notice window is governed by
the inequality. **Source:** Calamos (2003) §6 pp.95-130.

```
Convert if:    q · S(t) · D_div(t, T_notice)  >  P_call · D_rf(t, T_notice)

Otherwise:     accept the cash redemption at P_call
```

Substituting the trigger condition `S(t) ≥ α · K_c = 130% · K_c` and
`q = F / K_c`, the holder's parity at trigger time is
`q · S(t) ≥ 130% · F`. Since `P_call = 100% · F`, conversion is
economically dominant unless dividend yield, share-price trajectory, or
post-announcement stock-price collapse during `T_notice` reverse the
inequality. **Source:** 安道全 (2014) §5 pp.130-150.

The **bond price collapse** during the notice window has two
regime-dependent shapes. **Source:** 安道全 (2014) §5 pp.130-150;
Calamos (2003) §6 pp.95-130.

- **Equity-tracking regime**: the bond's quoted price tracks parity
  closely as the conversion discount approaches zero; investors hold to
  convert and capture the residual time value. **Source:** 安道全 (2014)
  §5 pp.130-150.
- **Liquidity-distress regime**: in retail-dominated markets the
  exchange-quoted bond price can dislocate temporarily as forced sellers
  liquidate — creating a brief arbitrage opportunity for an investor
  willing to convert intraday. **Source:** 安道全 (2014) §5 pp.130-150.

Asymptotic behavior of the strong-call provision (cases below).
**Source:** 安道全 (2014) §3-§5 pp.80-150.

- `S → ∞` after the conversion-eligible date: the trigger arms quickly;
  the embedded-call decomposition collapses into immediate forced
  conversion. **Source:** 安道全 (2014) §3-§4 pp.80-130.
- `S < α · K_c` consistently: the trigger never arms; the convertible
  behaves as a full-life optional CB up to maturity. **Source:** 安道全
  (2014) §3 pp.80-100.

## See Also

- [`cb-call-and-put-protection.md`](cb-call-and-put-protection.md) — base soft-call structure that strong-call instantiates
- [`cb-china-trading-mechanics.md`](cb-china-trading-mechanics.md) — base China-onshore mechanics
- [`cb-conversion-feature-mechanics.md`](cb-conversion-feature-mechanics.md) — holder's continuation-value comparison
- [`cb-issuer-motives.md`](cb-issuer-motives.md) — issuer-side optimal-call timing

## Escalate to Raw When

Open 安道全 (2014) §3-§5 pp.80-150 directly for the China-specific
practitioner playbook on strong-call mechanics: typical parameter
ranges by issuer credit quality, the empirical screw-clause dynamics,
the post-announcement liquidity regime. **Source:** 安道全 (2014) §3-§5
pp.80-150.

Open Calamos (2003) §6 pp.95-130 for the cross-jurisdictional framing of
parity-trigger calls and the screw-clause concept. **Source:** Calamos
(2003) §6 pp.95-130.

Open DeSpiegeleer §2.5 pp.50-78 for the formal soft-call definition and
the path-dependent pricing tree for trailing-window triggers.
**Source:** DeSpiegeleer et al. (2014) §2.5 pp.50-78.
