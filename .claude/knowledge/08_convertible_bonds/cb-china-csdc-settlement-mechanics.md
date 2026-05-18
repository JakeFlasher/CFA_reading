---
Use when: explaining the China onshore exchange-rule-side settlement-mechanics layer for convertible bonds — transfer-of-ownership conventions, T+0 intraday-settlement implementation, and the rule-layer specification that delegates operational settlement to CSDC. The original plan target was the CSDC rule itself, but no standalone CSDC CB-specific PDF is on-disk; this card scope-narrows to the SSE + SZSE exchange-rule-layer specification that drives CSDC operational settlement
Primary raw source: 20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf pp.1-14
Supporting sources:
  - 20_Chinese_Convertible_Bonds_Research/exchange_rules/SSE/sse-cb-rules-compilation.pdf pp.450-498
  - Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.4-92
  - Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf pp.20-100
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-china-exchange-price-limit-suitability-rules.md
Out of scope: standalone CSDC business-rule treatment (no on-disk standalone CSDC CB-specific PDF located; CSDC operational role is delegated from the SSE/SZSE exchange rules; this card scope-narrows accordingly); registration-and-depository operational instructions beyond rule-level specification (those reside in CSDC operational guides that derivatively cite SSE/SZSE rules); cross-border CB / Bond Connect mechanics
Version family: SZSE 2022 final 深证上[2022]719号 (current primary); SSE compilation 2022-; 安道全 2023 3ed; 安道全 2014 2ed
CFA Relevance: extension
Source Stance: primary-sse-szse
topic_area: convertible_bonds
deliverable-ready: true
---

# China Convertible-Bond Exchange-Rule-Side Settlement Mechanics

## Intuition

China onshore CB settlement is implemented operationally by the
China Securities Depository and Clearing Corporation (CSDC) but
specified at the exchange-rule level by the SSE / SZSE rulebooks.
The exchange-rule layer carries the **authoritative settlement-
mechanics specification** for: (a) transfer-of-ownership
conventions for public-CB and private-CB lots, (b) the T+0
intraday-settlement convention that distinguishes CBs from
stocks (which settle T+1), and (c) the rule-level specification
of how conversion / redemption / put cash flows flow through
the depository on event days. The original plan target for this
card was the standalone CSDC 《可转换公司债券登记结算业务实施
细则》, but a fresh Round-12 search of `chinaclear.cn`
confirmed that no standalone CSDC CB-specific PDF is publicly
available — the CSDC role is operational delegation from the
SSE / SZSE rules, which carry the rule-level specification.
**Source:** SZSE rule (2022 final) Ch.1 §五 pp.2-3 (T+0 trading
convention) + Ch.2 §九 pp.5-6 (multi-lateral net settlement for
public-CB); SSE compilation §三(一) pp.450-466 (parallel SSE
trading-settlement structure).

```
   China-onshore CB settlement architecture
   ----------------------------------------

   Exchange-rule layer (THIS CARD'S SCOPE):
   +-----------------------------------------+
   |  SSE compilation pp.450-498             |
   |  SZSE rule (2022 final) pp.1-14         |
   |   - transfer-of-ownership convention    |
   |   - T+0 intraday-settlement convention  |
   |   - conversion / redemption / put       |
   |     cash-flow rule-level specification  |
   +-----------------------------------------+
                       |
                       |  rule-level specification
                       v delegated operationally to:
   CSDC operational layer (OUT OF THIS CARD'S SCOPE):
   +-----------------------------------------+
   |  CSDC业务指南 (no standalone CB PDF;     |
   |    operational role delegated from      |
   |    exchange rules above)                |
   +-----------------------------------------+
```

## Definition

The **exchange-rule-side settlement-mechanics** for Chinese
onshore CBs decompose into three rule-level components.
**Source:** SZSE rule (2022 final) Ch.1-2 pp.1-9; SSE
compilation §三(一) pp.450-466.

- **Transfer-of-ownership convention**: SZSE rule Ch.1 §五
  specifies that CB trading or transfer adopts full-price
  quotation and intraday T+0 turnover. SSE compilation §三(一)
  pp.450-466 adopts the parallel SSE convention. Public-CB
  trades settle through the multi-lateral net settlement
  mechanism per SZSE rule Ch.2 §九. **Source:** SZSE rule
  Ch.1 §五-§六 pp.2-3; SZSE rule Ch.2 §九 pp.5-6.
- **T+0 intraday-settlement convention**: the rule-level
  specification of T+0 trading distinguishes CB intraday
  settlement from the equity-market T+1 convention. This
  enables intraday round-trip arbitrage on the CB but is
  bounded by the suitability + risk-disclosure gates in
  [cb-china-exchange-price-limit-suitability-rules](./cb-china-exchange-price-limit-suitability-rules.md).
  **Source:** SZSE rule Ch.1 §五 pp.2-3; SSE compilation
  §三(一) pp.450-466.
- **Conversion / redemption / put cash-flow rule-level
  specification**: the SSE / SZSE rules carry the
  authoritative cash-flow specification for the conversion
  event, the strong-call (强赎) redemption event, the
  holder-put event, and the principal-and-interest payment
  events. CSDC operational implementation of these flows is
  delegated from the rule layer. **Source:** SSE compilation
  §三(一) pp.450-466; SZSE rule Ch.2-3 pp.4-14.

## Mathematical Reasoning

The exchange-rule-side settlement layer is structurally a
mapping from rule-level events (trade fill, conversion election,
strong-call announcement, put-exercise, interest payment) to
cash-and-share flow specifications. **Source:** SZSE rule (2022
final) Ch.2-3 pp.4-14.

```
   Settlement-flow mapping (schematic):

   Event           |  Cash flow                  |  Share flow
   ------          |  ---------                  |  -----------
   Trade fill (T)  |  net cash settled T+0       |  CB lot transferred T+0
                   |    (multi-lateral net)      |
   Conversion (t)  |  no cash flow except        |  CB face -> q*F shares
                   |    residual rounding cash   |    (q = F/K_c)
   Strong-call (t) |  P_call * F paid by issuer  |  CB lot retired
                   |    OR holder converts       |
                   |    before notice expiry     |    (then share flow)
   Put-exercise(t) |  P_put * F paid by issuer   |  CB lot retired
                   |    + accrued interest       |
   Interest (t_k)  |  c * F paid by issuer       |  none
```

The T+0 mapping for trade fills is the structural feature that
distinguishes CB settlement from equity-market T+1: a CB lot can
be bought and sold within a single trading day with the cash
settlement completing T+0 through CSDC's multi-lateral net
settlement mechanism. The conversion mapping is share-only at
the rule level — the issuer delivers `q * F` shares per unit
face (where `q = F / K_c` is the conversion ratio from
[cb-china-conversion-feature-mechanics](./cb-conversion-feature-mechanics.md))
and any residual rounding produces a small cash flow. The
strong-call mapping pays cash at `P_call * F` unless the holder
converts during the notice window per the screw-clause
mechanics in [cb-china-call-redemption-rules](./cb-china-call-redemption-rules.md).
**Source:** SZSE rule (2022 final) Ch.2 pp.4-9; SSE compilation
§三(一) pp.450-466.

Asymptotic / regime behaviour of the settlement layer follows
three patterns. Normal-trading regime: all trade fills settle T+0
through multi-lateral net clearing without exceptional handling.
Event-day regime: on a strong-call or put-exercise day, the
rule-level cash-flow specification triggers and operational
implementation moves the specified cash + share flows. End-of-life
regime: when a CB approaches maturity or completes conversion,
the CB lot is retired from CSDC's depository per the rule-level
retirement specification.
**Source:** SZSE rule (2022 final) Ch.1-2 pp.1-9; SSE compilation
§三(一) pp.450-466.

## See Also

- [`cb-china-trading-mechanics.md`](cb-china-trading-mechanics.md) — base China-onshore CB trading mechanics that this card's settlement layer implements
- [`cb-china-exchange-price-limit-suitability-rules.md`](cb-china-exchange-price-limit-suitability-rules.md) — exchange-rulebook price-limit + suitability layer that sits alongside the settlement layer in the SSE / SZSE rule structure

## Escalate to Raw When

Open the SZSE rule 《深圳证券交易所可转换公司债券交易实施细则》
(2022 final, 深证上〔2022〕719号) pp.1-14 directly for the
SZSE-side 4-chapter exchange-rulebook structure covering general
provisions, public-CB trading mechanics, private-CB transfer
mechanics, and 附则. Open the SSE compilation 《可转换公司债券
相关规定汇编》 §三(一) pp.450-466 for the parallel SSE
trading-rule structure with the same settlement conventions
embedded. Open 安道全 (2023 3ed) §1.2-§1.10 pp.4-92 for the
Chinese-market practitioner cross-check on T+0 settlement,
conversion-event cash flows, and the rule-vs-CSDC operational
distinction. Open 安道全 (2014) §3-§5 pp.20-100 for the pre-2018
baseline practitioner language on CB-specific settlement
conventions. NOTE: a fresh Round-12 chinaclear.cn search confirms
no standalone CSDC CB-specific rule PDF is publicly available;
the CSDC role is operational delegation from the SSE/SZSE rules,
so this card's settlement-mechanics specification anchors on
those rules. **Source:** SZSE rule (2022 final) pp.1-14; SSE
compilation §三(一) pp.450-466; 安道全 (2023 3ed) §1.2-§1.10
pp.4-92; 安道全 (2014) §3-§5 pp.20-100.
