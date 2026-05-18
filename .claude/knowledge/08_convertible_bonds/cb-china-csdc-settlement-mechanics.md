---
Use when: explaining the China onshore exchange-rule-side trading and settlement conventions for convertible bonds — full-price quotation, same-day round-trip trading and transfer, public-CB multilateral net settlement, private-CB transaction-by-transaction gross settlement, ex-interest treatment, and the price-quotation unit and minimum-increment conventions — that the SSE / SZSE rulebooks codify at the rule-layer. The original plan target was a standalone CSDC rule, but no standalone CSDC CB-specific PDF was located; this card stays strictly within what the SSE / SZSE rules themselves codify and does NOT extend to CSDC-side operational details (depository retirement, conversion / redemption / put cash-flow implementation) that the cited PDFs do not specify
Primary raw source: 20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf pp.1-14
Supporting sources:
  - 20_Chinese_Convertible_Bonds_Research/exchange_rules/SSE/sse-cb-rules-compilation.pdf pp.450-498
  - Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.4-92
  - Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf pp.20-100
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-china-exchange-price-limit-suitability-rules.md
Out of scope: CSDC-side operational implementation (depository retirement, conversion / redemption / put cash-flow processing — not specified by the cited SSE / SZSE rules); standalone CSDC business-rule treatment (no on-disk standalone CSDC CB-specific PDF located); conversion-event share-flow mechanics (covered in `cb-conversion-feature-mechanics`); strong-call / put-event valuation (covered in `cb-china-call-redemption-rules` and `cb-call-and-put-protection`); cross-border CB / Bond Connect mechanics
Version family: SZSE 2022 final 深证上[2022]719号 (current primary); SSE compilation 2022-; 安道全 2023 3ed; 安道全 2014 2ed
CFA Relevance: extension
Source Stance: primary-sse-szse
topic_area: convertible_bonds
deliverable-ready: true
---

# China Convertible-Bond Exchange-Rule-Side Trading and Settlement Conventions

## Intuition

China onshore CB trading on SSE and SZSE is codified at the
exchange-rule layer with a small set of structurally-distinct
conventions that determine how trades are quoted, matched, and
settled within the exchange's own clearing structure. The SZSE
rule 《深圳证券交易所可转换公司债券交易实施细则》 (深证上〔2022〕
719号, 2022 final, effective 2022-08-01) and the parallel SSE
compilation 《可转换公司债券相关规定汇编》 §三(一) pp.450-466
together carry the rule-level specification of: (a) full-price
quotation with a 0.001-yuan minimum-increment convention,
(b) same-day round-trip trading and transfer (the practitioner-
called T+0 trading convention), (c) public-CB multilateral net
settlement versus private-CB transaction-by-transaction gross
settlement, (d) ex-interest treatment on interest-payment dates
that affects the price-limit reference, and (e) three trading
methods (匹配成交 / 协商成交 / 盘后定价成交) for public-CB
trades. The cited rules are bounded to these exchange-side
conventions; CSDC-side operational specifics (depository
retirement, conversion / redemption / put cash-flow processing)
are NOT specified by the cited PDFs and stay out of this card's
scope. **Source:** SZSE rule (2022 final) §1-§9 + §39-§40 pp.1-14;
SSE compilation §三(一) pp.450-466.

```
   China-onshore CB exchange-rule layer (THIS CARD'S SCOPE)
   --------------------------------------------------------

   +------------------------------------------------------+
   |  SSE compilation pp.450-466                          |
   |  SZSE rule (2022 final) pp.1-14                      |
   |                                                      |
   |   (a) full-price quotation + 0.001-yuan increment    |
   |   (b) same-day round-trip trading + transfer (T+0)   |
   |   (c) public-CB multilateral net settlement          |
   |       (SZSE §九 / SSE compilation §三(一))            |
   |       private-CB transaction-by-transaction gross    |
   |       settlement (SZSE §四十)                         |
   |   (d) ex-interest treatment on interest-payment day  |
   |       (SZSE §十)                                      |
   |   (e) three public-CB trading methods                |
   |       (matching / negotiated / after-hours-fixed)    |
   |                                                      |
   |  OUT OF SCOPE for this card:                         |
   |    CSDC-side operational depository details          |
   |    Conversion / redemption / put cash-flow specifics |
   |    Cross-border (Bond Connect) mechanics             |
   +------------------------------------------------------+
```

## Definition

The **exchange-rule-side trading and settlement conventions** for
Chinese onshore CBs decompose into five rule-level components
that the cited SZSE 2022 final rule and SSE compilation actually
specify. **Source:** SZSE rule (2022 final) §五-§十 + §三十九-§四十
pp.1-14; SSE compilation §三(一) pp.450-466.

- **Full-price quotation + minimum-increment convention**: SZSE
  rule §五 specifies CB trading or transfer adopts full-price
  (`全价价格`) quotation. SZSE §六 specifies the price-quotation
  unit is "每百元面额债券的价格" (price per 100-yuan face value)
  with a minimum increment of 0.001 yuan. The SSE compilation
  carries the parallel SSE conventions. **Source:** SZSE rule §五-§六
  pp.2-3; SSE compilation §三(一) pp.450-466.
- **Same-day round-trip trading and transfer (T+0 trading
  convention)**: SZSE §五 specifies trades and transfers are
  executed with same-day round-trip turnover (`实行当日回转交易
  或者转让`). This is the rule-layer codification of what
  practitioners call the T+0 trading convention. The cited rules
  bound the codification to the trading / transfer execution
  side; they do NOT codify CSDC-side cash-settlement-completion
  timing or depository retirement. **Source:** SZSE rule §五 pp.2-3;
  SSE compilation §三(一) pp.450-466.
- **Public-CB multilateral net settlement (`多边净额方式结算`)**:
  SZSE §九 specifies that public-CB trades settle through the
  multilateral net method. The SSE compilation adopts a parallel
  public-CB rule. **Source:** SZSE rule §九 pp.5-6; SSE compilation
  §三(一) pp.450-466.
- **Private-CB transaction-by-transaction gross settlement
  (`逐笔全额方式`)**: SZSE §四十 specifies that private-CB transfers
  settle in transaction-by-transaction gross-settlement mode (the
  counterpart to public-CB net settlement). SZSE §三十九 specifies
  that once the exchange's trading system confirms a private-CB
  transfer, the parties must accept the result and fulfill the
  settlement obligation (`履行交收义务`). **Source:** SZSE rule §三十九-
  §四十 pp.12-13.
- **Ex-interest treatment on interest-payment days**: SZSE §十
  specifies that on the trading day following the record date for
  a CB interest payment, the exchange processes the bond as
  ex-interest (`除息处理`). The ex-interest reference price for
  the next-day price-limit calculation is the prior close minus
  the paid interest (`除息参考价 = 前收盘价 − 本次支付的利息`).
  **Source:** SZSE rule §十 pp.5-6.

The **three public-CB trading methods** specified by SZSE §七 are
matching (`匹配成交`), negotiated (`协商成交`), and after-hours-
fixed-price (`盘后定价成交`). Matching is the standard
price-time-priority auction the matching engine runs throughout
the trading day. Negotiated trades are between two parties who
designate each other as counterparties and negotiate price and
quantity. After-hours-fixed-price trades execute after the close
at either the day's close or the day's matching-mode VWAP.
**Source:** SZSE rule §七 pp.4-5.

## Mathematical Reasoning

The exchange-rule-side trading and settlement conventions are
structurally a set of rule-level specifications that determine
how trade and transfer events are quoted, matched, and settled
within the exchange's own clearing structure. **Source:** SZSE rule
(2022 final) §五-§十 + §三十九-§四十 pp.1-14.

```
   Exchange-rule-side convention mapping (schematic):

   Convention                |  Rule-level specification
   ---------                 |  -------------------------
   Quotation                 |  full-price (P_quote);
                             |  P per 100-yuan face;
                             |  min increment 0.001 yuan
   Turnover                  |  same-day round-trip
                             |  (T+0 trading convention)
   Public-CB settlement      |  multilateral net
   Private-CB settlement     |  transaction-by-transaction gross
   Ex-interest reference     |  P_ex = P_prev_close − interest_paid
   Trading methods           |  matching / negotiated / after-hours-fixed
```

The **price-limit reference** on the ex-interest day uses the
`P_ex` reference per SZSE §十, so the next day's price-limit
calculation `[P_low_next, P_high_next]` anchors on `P_ex` rather
than `P_prev_close`. This is a small structural feature that
practitioners note when computing the day-2 price-limit band on
interest-payment cycles. **Source:** SZSE rule §十 pp.5-6.

The **public-vs-private settlement asymmetry** (SZSE §九 vs §四十)
is the rule-level distinction that determines how counterparty
risk and settlement-failure behaviour differs between the two
CB classes: public-CB trades net across all clearing-day
counterparties so a single member's settlement failure can be
absorbed within the net pool; private-CB transfers settle each
transaction independently so a single transaction's settlement
failure is contained to that one trade. The cited rules specify
the settlement-mode distinction but do NOT specify how CSDC
operationally processes failures or how depository balances
update; those CSDC-side details would require a separate quotable
CSDC source which is not on disk. **Source:** SZSE rule §九 + §四十
pp.5-6 + pp.12-13.

Asymptotic / regime behaviour of the exchange-rule-side
conventions follows three patterns. Normal-trading regime: all
five conventions apply uniformly; matched public-CB trades net
into the multilateral pool and private-CB transfers gross-settle
per the rule. Ex-interest-day regime: the day-2 price-limit band
anchors on `P_ex` rather than the prior close; the multilateral
net pool and gross-settlement modes are unchanged. Trading-halt
regime: the same-day round-trip convention is paused for the
duration of any temporary suspension (the suspension framework
itself resides in the price-limit + suitability-rules layer at
[cb-china-exchange-price-limit-suitability-rules](./cb-china-exchange-price-limit-suitability-rules.md)).
**Source:** SZSE rule (2022 final) §五-§十 pp.1-9.

## See Also

- [`cb-china-trading-mechanics.md`](cb-china-trading-mechanics.md) — base China-onshore CB trading mechanics (T+0, lot, conversion-ratio) at the practitioner level that this card's rule-level codification implements
- [`cb-china-exchange-price-limit-suitability-rules.md`](cb-china-exchange-price-limit-suitability-rules.md) — sibling exchange-rule-layer card covering price-limit + suspension + investor-suitability gates

## Escalate to Raw When

Open the SZSE rule 《深圳证券交易所可转换公司债券交易实施细则》
(2022 final, 深证上〔2022〕719号) pp.1-14 directly for the
SZSE-side 4-chapter exchange-rule structure: §1 总则 covers
quotation conventions + same-day round-trip + price-quotation
units; §2 covers public-CB trading + multilateral net settlement
+ ex-interest treatment + three trading methods; §3 covers
private-CB transfer + transaction-by-transaction gross
settlement; §4 附则. Open the SSE compilation 《可转换公司债券
相关规定汇编》 §三(一) pp.450-466 for the parallel SSE
trading-rule structure with the same conventions embedded.
Open 安道全 (2023 3ed) §1.2-§1.10 pp.4-92 for the Chinese-market
practitioner cross-check on T+0 trading, ex-interest day
behaviour, and price-quotation unit conventions at the
participant level. Open 安道全 (2014) §3-§5 pp.20-100 for the
pre-2018 baseline practitioner language on CB-specific trading
conventions. NOTE: this card does NOT cover CSDC-side
operational specifics (depository retirement, conversion /
redemption / put cash-flow processing); those would require a
quotable CSDC source which is not currently on disk and are
out of scope per the cited PDFs. **Source:** SZSE rule (2022
final) pp.1-14; SSE compilation §三(一) pp.450-466; 安道全 (2023
3ed) §1.2-§1.10 pp.4-92; 安道全 (2014) §3-§5 pp.20-100.
