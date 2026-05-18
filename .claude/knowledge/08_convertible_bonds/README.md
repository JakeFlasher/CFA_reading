# Subcorpus: 08_convertible_bonds (Targeted Specialty)

This subcorpus is the user's deepest specialty focus — distilled cards on
convertible bond / hybrid security structure, valuation, market practice, and
arbitrage strategy.

## Anchor sources (English)

Located at `Convertible_Bonds/classic_books_CB_english/` and
`Convertible_Bonds/classic_pricing_books_english/`:

- **Calamos (2003)** — `Calamos_2003_Convertible_Arbitrage.pdf`
  - Practitioner classic on convertible arbitrage strategy and risk management.
- **DeSpiegeleer, Schoutens, Van Hulle (2014)** —
  `DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf`
  - Modern quantitative reference; the canonical anchor for valuation theory
    and exotic structures.
- **Koziol (2004)** — `Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf`
  - Game-theoretic angle on convertible valuation under strategic investor
    behavior.
- **Maitland, Nelson, Partlow (2022)** —
  `Maitland_Nelson_Partlow_2022_Convertible_Securities.epub`
  - Recent practitioner overview.
- **Philips (1997)** — `Philips_1997_Convertible_Bond_Markets.pdf`
  - Historical market-structure perspective.
- **Thorp & Kassouf (1967)** — `Thorp_Kassouf_1967_Beat_the_Market.pdf`
  - Origins of warrant/convertible quantitative arbitrage.
- **Zubulake** — `Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf`
  - Cross-jurisdictional reference.

## Anchor sources (Pricing-theory adjacent — live in `Convertible_Bonds/classic_pricing_books_english/`)

- **Hull (Options, Futures, and Other Derivatives)** — derivatives backbone for
  the embedded-option view; also serves subcorpus `07_derivatives_and_volatility/`.
- **Lando (Credit Risk Modeling)** — credit-spread machinery for the
  default-risk leg; also serves `06_fixed_income_and_credit/`.
- **Glasserman (Monte Carlo Methods in Financial Engineering)** — numerical
  pricing engine reference; serves `01_quantitative_methods/`.

## Anchor sources (Chinese, market-practice)

Located at `Convertible_Bonds/targeted_books_Chinese/`:

- `安道全 - 可转债投资魔法书（第2版）.pdf` — Chinese-market practitioner playbook.
- `饕餮海 & 优美 & 定风波 - 攻守：可转债投资实用手册.epub` — popular
  Xueqiu-author retail strategy manual.

## Authored cards (24 / target band 20-28 — closed)

All 24 deliverable-ready cards as of the migration snapshot. Use kebab-case,
anchor + concept. The `_dependency_order.md` graph orders them by
prerequisite for reading; the SKILL.md router groups them by query intent.

### Structure & mechanics
- `cb-bond-anatomy-and-cashflows.md`
- `cb-conversion-feature-mechanics.md`
- `cb-parity-and-conversion-value.md`
- `cb-bond-floor-investment-value.md`
- `cb-payoff-decomposition-bond-plus-call.md`
- `cb-conversion-premium.md`
- `cb-call-and-put-protection.md`
- `cb-credit-vs-equity-decomposition.md`
- `cb-mandatory-vs-optional-conversion.md`
- `cb-mandatory-and-exotic-structures.md`
- `cb-issuer-motives.md`
- `cb-investor-clientele.md`

### Valuation models
- `cb-binomial-tree-valuation.md`
- `cb-pde-and-free-boundary.md`
- `cb-monte-carlo-pricing.md`
- `cb-volatility-surface.md`
- `cb-credit-spread-machinery.md`
- `cb-default-and-recovery.md`
- `cb-greeks-delta-gamma-vega.md`

### Strategy and Chinese-market practice
- `cb-arbitrage-strategy.md`
- `cb-relative-value-screens.md`
- `cb-china-trading-mechanics.md`
- `cb-china-call-redemption-rules.md`
- `cb-china-downward-conversion.md`

## Out of scope for this subcorpus

- Pure interest-rate-model details (term structure dynamics) → `06_fixed_income_and_credit/`.
- Pure equity valuation (DDM, FCFE) → `05_equity/`.
- Pure derivative Greeks beyond what's needed for embedded calls →
  `07_derivatives_and_volatility/`.

When a topic genuinely straddles convertibles + another subcorpus, place the card
here if the convertible angle is primary; otherwise place it in the other
subcorpus and add a `Repo touchpoints:` link from this side.
