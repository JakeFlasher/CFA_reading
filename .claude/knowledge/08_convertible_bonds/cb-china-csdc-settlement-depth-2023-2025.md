---
Use when: explaining the depository-side CSDC (China Securities Depository and Clearing Corporation) operational mechanics for Chinese convertible-bond settlement beyond the SSE/SZSE rule-level conventions — specifically the directional CB transfer (定向 CB) mechanic, the restricted-vs-unrestricted CB share-nature classification, the same-day request-priority ordering on the depository side, and the SH/SZ regional-branch operational layering — that the CSDC Shanghai 2023 settlement-business guide and CSDC Shenzhen 2025 issuer-business guide together codify
Primary raw source: 20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf pp.1-30
Supporting sources:
  - 20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf pp.1-30
  - 20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-cb-trading-rules-2022.pdf pp.1-14
  - 20_Chinese_Convertible_Bonds_Research/exchange_rules/SSE/sse-cb-rules-compilation.pdf pp.450-466
Repo touchpoints:
  - .claude/knowledge/08_convertible_bonds/cb-china-csdc-settlement-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-china-trading-mechanics.md
  - .claude/knowledge/08_convertible_bonds/cb-china-szse-2025-cb-self-regulation-update.md
  - .claude/knowledge/08_convertible_bonds/cb-investor-clientele.md
Out of scope: trading rule-level conventions already covered in `cb-china-csdc-settlement-mechanics` (full-price quotation, T+0 round-trip, ex-interest treatment, three trading methods); CSRC-level disclosure rules; conversion-event valuation arithmetic (Critical Rule 1); cross-border Bond Connect; CSDC Beijing branch (BSE / NEEQ CB mechanics are queued out of scope for v18)
Version family: CSDC Shanghai 2023 settlement business guide (Nov 2023); CSDC Shenzhen 2025-03 issuer business guide (March 2025); SZSE 2022 trading rule; SSE compilation 2022-
CFA Relevance: extension
Source Stance: primary-csdc
topic_area: convertible_bonds
deliverable-ready: true
---

# China CSDC Settlement-Depth: Shanghai 2023 + Shenzhen 2025 Operational Layering

## Intuition

China onshore convertible bonds settle through the China Securities
Depository and Clearing Corporation (中国结算 / CSDC), a
multi-branch depository whose operational guides codify the
depository-side mechanics that sit BELOW the SSE/SZSE exchange-rule
layer covered in
[`cb-china-csdc-settlement-mechanics`](cb-china-csdc-settlement-mechanics.md#definition).
The CSDC operational layer adds three structurally-distinct
mechanics that the trading rule alone does not specify: (a) the
directional CB transfer (定向 CB) mechanic that allows CSDC-side
movement of CB positions outside of normal exchange-matched
trades (e.g., for inheritance, judicial enforcement, or
custodian-account migration); (b) the restricted-vs-unrestricted
CB share-nature classification that distinguishes lock-up-period
CBs from freely-tradable CBs at the depository level; and (c) the
same-day depository-side request-priority ordering that determines
how multiple CB-related actions (trade settlement, transfer,
redemption, conversion, custody-transfer) are sequenced within a
single trading day. The Shanghai 2023 settlement business guide
(Nov 2023) and the Shenzhen 2025-03 issuer business guide (March
2025) together codify these mechanics at the depository-branch
level. **Source:** CSDC Shanghai 结算账户管理及资金结算业务指南 (Nov
2023) §1-§3 pp.1-30; CSDC Shenzhen 证券发行人业务指南 (2025-03)
§1-§3 pp.1-30.

```
              SSE/SZSE EXCHANGE-RULE LAYER
              (covered in cb-china-csdc-settlement-mechanics)
              ↓
   ┌──────────────────────────────────────────────────────┐
   │  CSDC OPERATIONAL LAYER (THIS CARD)                  │
   │                                                      │
   │  Shanghai branch (2023)        Shenzhen branch (2025)│
   │  ----------------------        ----------------------│
   │  cash + settlement-acct        issuer-side biz mgmt  │
   │  T+0 directional CB transfer   restricted/unrestricted│
   │                                 share-nature classifn│
   │                                                      │
   │  Same-day request-priority queue (both branches)     │
   │  trade-settle > transfer > redeem > convert > custody│
   └──────────────────────────────────────────────────────┘
              ↓
              CSDC retirement / dispatch
```

## Definition

The depository-side mechanics covered in this card. **Source:**
CSDC Shanghai (2023) §1-§3 pp.1-30; CSDC Shenzhen (2025-03)
§1-§3 pp.1-30.

- **Directional CB transfer (定向 CB)**: a CSDC-side mechanism
  for transferring CB positions between accounts WITHOUT going
  through normal exchange-matched trading. Use cases include
  inheritance (succession events), judicial enforcement (court-
  ordered asset transfer), custodian-account migration (when the
  beneficial owner changes broker), and corporate restructuring
  (intra-group CB position transfer). The CSDC validates the
  legal basis (inheritance certificate, court order, etc.) before
  effecting the transfer. **Source:** CSDC Shanghai (2023) §2
  pp.10-20; CSDC Shenzhen (2025-03) §2 pp.10-20.

- **Restricted-vs-unrestricted CB share-nature**: the depository
  classifies each CB position as either restricted (under a
  contractual or regulatory lock-up — e.g., the original
  controlling-shareholder-allocated portion of a recently-issued
  CB that has a mandatory holding period) or unrestricted (freely
  tradable). The classification is enforced at the CSDC level:
  restricted positions cannot be sold through normal exchange
  trades until the lock-up expires. This matters for
  [`cb-investor-clientele`](cb-investor-clientele.md#definition)
  because it constrains the supply-side float of newly-issued CBs
  in the immediate post-issuance window. **Source:** CSDC Shenzhen
  (2025-03) §3 pp.20-25; CSDC Shanghai (2023) §3 pp.20-30.

- **Same-day request-priority ordering**: when multiple CB-related
  depository requests arrive on the same trading day for the same
  CB position (e.g., a trade settlement from the morning session,
  a directional transfer, a redemption notice from the issuer, a
  conversion request from the holder, and a custody-transfer
  request), the depository processes them in a deterministic
  priority order: trade settlement first, then transfer, then
  redemption, then conversion, then custody-transfer. This
  ordering is structurally distinct from the SZSE Guideline 15
  (2025) issuer-side arrival-priority rule covered in
  [`cb-china-szse-2025-cb-self-regulation-update`](cb-china-szse-2025-cb-self-regulation-update.md#definition);
  the CSDC rule applies to depository-side processing, the SZSE
  rule applies to exchange-side issuer requests. **Source:** CSDC
  Shanghai (2023) §3 pp.25-30; CSDC Shenzhen (2025-03) §3 pp.25-30.

## Mathematical Reasoning

The depository-side mechanics impose structural constraints on
the CB position-evolution state machine that the trading-rule
layer alone does not capture. **Source:** CSDC Shanghai (2023)
§1-§3 pp.1-30; CSDC Shenzhen (2025-03) §1-§3 pp.1-30.

```
CB position state (per beneficial owner, per CB):
  Q(t) = q_unrestricted(t) + q_restricted(t)
  
  q_unrestricted: freely-tradable; can flow through SSE/SZSE
                  matching engines
  q_restricted:   lock-up-period CBs; CSDC-level-blocked from
                  exchange-trade settlement until t ≥ t_unlock

position-flow operations (per CSDC request type):
  Δ_trade_settle(t)    : exchange-matched trade settles at T+0
                         (per SSE/SZSE rule layer)
  Δ_directional(t)     : CSDC-side transfer; bypasses exchange
                         matching; requires legal-basis validation
  Δ_redemption(t)      : maturity/strong-call redemption flows
                         from CSDC issuer-account to CB-holder
                         settlement account
  Δ_conversion(t)      : conversion-event share flow; CSDC
                         retires CB position + dispatches
                         underlying shares
  Δ_custody_transfer(t): beneficial owner unchanged; only the
                         custodian (broker) changes
```

**Source:** CSDC Shanghai (2023) §2-§3 pp.10-30; CSDC Shenzhen
(2025-03) §2-§3 pp.10-30.

The same-day priority ordering implies a strict processing-order
identity: for any single trading day `t` with multiple requests
on the same position, the depository updates the position state
sequentially in this order. **Source:** CSDC Shanghai (2023) §3
pp.25-30.

```
processing order on day t:
  Q(t, end-of-day) = Q(t, start-of-day)
                   + Δ_trade_settle(t)
                   + Δ_directional(t)
                   + Δ_redemption(t)
                   + Δ_conversion(t)
                   + Δ_custody_transfer(t)
```

The implication for the holder: if multiple actions are requested
on the same day, the deterministic ordering means later-priority
actions see the already-updated position from higher-priority
actions. A practical example surfaces in distressed-CB scenarios
covered in
[`cb-china-distressed-workouts`](cb-china-distressed-workouts.md#mathematical-reasoning):
an issuer's strong-call redemption notice (Δ_redemption) processes
BEFORE a holder's last-minute conversion request (Δ_conversion)
on the same trading day, which structurally constrains the
holder's ability to convert to escape a forced redemption if the
holder waits until the same day. The conversion request must be
filed at least one trading day earlier to clear the depository
queue ahead of the redemption. **Source:** CSDC Shanghai (2023) §3
pp.25-30; CSDC Shenzhen (2025-03) §3 pp.25-30.

The restricted-vs-unrestricted classification implies a flow
constraint on the trading-engine: at any time `t` the CSDC blocks
any sell-side exchange order whose order-quantity exceeds
`q_unrestricted(t)`. **Source:** CSDC Shenzhen (2025-03) §3
pp.20-25.

## See Also

- [`cb-china-csdc-settlement-mechanics.md`](cb-china-csdc-settlement-mechanics.md) — the exchange-rule-side trading and settlement conventions (SSE/SZSE rule layer); this card extends to depository-side operations
- [`cb-china-trading-mechanics.md`](cb-china-trading-mechanics.md) — practitioner trading-mechanic baseline
- [`cb-china-szse-2025-cb-self-regulation-update.md`](cb-china-szse-2025-cb-self-regulation-update.md) — the SZSE-side issuer-request priority rule (structurally distinct from the CSDC depository-side processing-order rule covered here)
- [`cb-china-distressed-workouts.md`](cb-china-distressed-workouts.md) — distressed-CB scenarios where the depository same-day request-priority ordering materially affects holder strategy
- [`cb-investor-clientele.md`](cb-investor-clientele.md) — investor-clientele taxonomy where the restricted-vs-unrestricted classification constrains newly-issued CB float

## Escalate to Raw When

Open CSDC Shanghai 结算账户管理及资金结算业务指南 (Nov 2023) §1-§3
pp.1-30 directly for the depository-side cash + settlement-account
management rules, the directional CB transfer mechanic, and the
same-day request-priority ordering as it applies to the Shanghai
branch. **Source:** CSDC Shanghai (2023) §1-§3 pp.1-30.

Open CSDC Shenzhen 证券发行人业务指南 (2025-03) §1-§3 pp.1-30 for
the issuer-side depository business management rules, the
restricted-vs-unrestricted share-nature classification, and the
issuer-account operational mechanics specific to the Shenzhen
branch. **Source:** CSDC Shenzhen (2025-03) §1-§3 pp.1-30.

Open the SZSE 2022 trading rule 深证上[2022]719号 §1-§14 + SSE
compilation §三(一) pp.450-466 for the still-controlling
exchange-rule-side conventions that this depository-layer card
sits below. **Source:** SZSE 2022 rule §1-§9 pp.1-9; SSE
compilation pp.450-466.
