# Economics Card Style Guide

Extends: ../_style_guide_common.md

This guide is the per-topic authoring standard for `.claude/knowledge/02_economics/*.md`. Cross-cutting rules (rigor density, ASCII diagram complexity, citation density, prohibited patterns) live in the shared guide referenced above. This file carries 02-specific additions:

- the SYMBOLIC-FORMULAS-ONLY policy (algebra allowed; arithmetic forbidden) per Critical Rule 1 in `CLAUDE.md`;
- the PROHIBITED-PATTERNS list specific to economics (utility-function numeric evaluations, production-function plug-ins, equilibrium-price solves, monetary-policy rate simulations, fiscal-multiplier numeric traces, exchange-rate parity numeric examples, Solow-steady-state numeric solves);
- the SOURCE-ROLE-POLICY governing which 02 cards may use which primary anchor (per the v10 FRA-mirror tri-anchor design: `primary-cfa` for CFA L1 econ readings, `primary-mwg` for micro-foundation + utility-theory bridge cards, `primary-romer` for macro-foundation cards, `primary-cfa-notes` for notes-anchored cards);
- the BOUNDARY-DISCIPLINE specifying which content belongs in 02 vs adjacent existing-or-future subcorpora (existing-03 / existing-05 / existing-06 / existing-07 / existing-09 / existing-17 / future-04 / future-10);
- the DIAGRAM-INTERPRETATION rules (supply-demand shows structural relationships not specific equilibria; Solow shows accumulation trajectory not numeric convergence rates; AS-AD shows SR/LR distinction not specific output values);
- positive / negative exemplars (empty as of Round 1; populated when Batch-0 cards land and AC-7 first-batch Codex calibration completes).

## Topic-specific additions

### SYMBOLIC-FORMULAS-ONLY policy

Symbolic algebra is allowed and encouraged. The utility-maximization first-order condition `MU_x / MU_y = p_x / p_y` may appear in any card. The Cobb-Douglas utility-function specification `u(x, y) = x^α · y^(1-α)` may appear, including symbolic elasticity-of-substitution derivations `σ = 1 / (1 - α)` for `α ∈ [0, 1]`. The production-function general form `Y = F(K, L)` with constant returns to scale `F(λK, λL) = λF(K, L)` may appear. The Solow steady-state condition `s · f(k*) = (n + δ) · k*` may appear, including symbolic comparative statics `∂k* / ∂s > 0`. The Ramsey-Cass-Koopmans Euler equation `c̊/c = (1/θ) · (r - ρ)` may appear. The Phillips curve `π_t = π_t^e - β · (u_t - u_n)` may appear. The Mundell-Fleming uncovered interest parity `E[ΔS]/S = i_d - i_f` may appear. The aggregate-demand identity `Y = C + I + G + (X - M)` may appear, including symbolic multiplier `dY/dG = 1/(1 - MPC)`.

Plug-and-chug arithmetic is forbidden per the shared guide's PROHIBITED-PATTERNS section and Critical Rule 1 in `CLAUDE.md`. The 02 style guide specifies the prohibited patterns concretely below.

Rule ID: RULE-02-SYMBOLIC-FORMULAS

### PROHIBITED-PATTERNS list

02 cards MUST NOT contain any of the following patterns. Each pattern is rejected by NUM-001 / NUM-002 (when arithmetic is detected) or by manual Codex review at AC-7 per-batch calibration / AC-13 final review.

- **Utility-function numeric evaluations.** "Consumer has utility `u(x, y) = x^0.5 · y^0.5` and income $100; with `p_x = 1`, `p_y = 1`, optimal choice is x* = 50, y* = 50, u* = 50." Symbolic Cobb-Douglas utility-form yes; numeric plug-ins for specific consumption bundles no.
- **Production-function plug-ins.** "Cobb-Douglas `Y = K^0.3 · L^0.7`; with K = 100, L = 200, output Y = 100^0.3 · 200^0.7 ≈ 165." Symbolic production-function form yes; numeric output evaluations no.
- **Equilibrium-price solves.** "Demand `Q_d = 100 - 2P`; supply `Q_s = 20 + 3P`; equilibrium P* = 16, Q* = 68." Symbolic demand/supply intersection condition yes; numeric equilibrium computation no.
- **Monetary-policy rate simulations.** "Target inflation 2%; output gap -1%; Taylor rule `i = r* + π* + 0.5 · (π - π*) + 0.5 · (y - y*)` = 2 + 2 + 0.5·(0 - 2) + 0.5·(-1) = 2.5%." Symbolic Taylor rule yes; numeric rate simulations no.
- **Fiscal-multiplier numeric traces.** "MPC = 0.8; multiplier = 1/(1 - 0.8) = 5; $100B spending → $500B GDP increase." Symbolic multiplier identity yes; numeric multiplier evaluations no.
- **Exchange-rate parity numeric examples.** "Spot S_0 = 1.20 EUR/USD; i_USD = 3%; i_EUR = 1%; 1-year forward F_1 = 1.20 · (1.01/1.03) = 1.177 EUR/USD." Symbolic CIRP / UIRP / PPP identities yes; numeric forward / spot computations no.
- **Solow-steady-state numeric solves.** "Cobb-Douglas `Y = K^0.3 · L^0.7`; s = 0.2, n = 0.02, δ = 0.05; steady-state k* = (s / (n+δ))^(1/(1-α)) = (0.2/0.07)^(1/0.7) ≈ 4.6." Symbolic steady-state condition yes; numeric k* / y* evaluations no.
- **Elasticity computations.** "Q_d = 100 - 2P; at P = 20, Q = 60, ∂Q/∂P = -2, elasticity ε = -2 · 20/60 = -2/3." Symbolic elasticity definition yes; numeric elasticity values at specific points no.

Rule ID: RULE-02-PROHIBITED-PATTERNS

### SOURCE-ROLE-POLICY

Per the v10 FRA-mirror tri-anchor design (resolved DEC-2 in plan), 02 cards admit exactly the per-02 FM006 vocabulary `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}` declared in `_source_role_map.md`. `supporting-only` is NOT admitted (FRA-pattern parity per Codex Round-0 verdict on the plan's tri-anchor design).

Per-card stance assignment is binding: a card declaring `Source Stance: primary-mwg` MUST cite `02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf` in `Primary raw source:`; a card declaring `Source Stance: primary-romer` MUST cite `02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf`; a card declaring `Source Stance: primary-cfa` MUST cite `CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf` with a `Vol.<N>/pp.<P-Q>` qualifier; a card declaring `Source Stance: primary-cfa-notes` MUST cite `notes/CFA_note_2.ocr.pdf`. The per-02 FM006 branch in `scripts/kb/lint_cards.py` (around line 920) and `scripts/kb/build_manifest.py` enforces both the vocabulary admission and the per-stance PDF coupling.

Cochrane FTPL / MWG GE compilation / Hart+MasColell adaptive-strategies are matrix-`supporting`. They may appear ONLY in `Supporting sources:`, never in `Primary raw source:`. Upgrading any of these to `primary` for 02 is a future-plan scope expansion (out-of-scope for v10).

Per-card stance assignment is documented in `_source_role_map.md`'s per-card row table. Cards MUST match the role-map row's declared stance; deviations are caught by AC-3 SCOPE-001/002/003 symmetry and manual review at AC-7 per-batch calibration.

Rule ID: RULE-02-SOURCE-ROLE-POLICY

### BOUNDARY-DISCIPLINE

02 cards live in microeconomic + macroeconomic theory + L1-flavored economics mechanics. The following content belongs in adjacent subcorpora, NOT in 02:

- **03 FRA**: Financial-statement mechanics, accrual accounting, ratio decomposition, valuation re-teach (Penman residual earnings). 02 cards do NOT cover statement articulation, deferred taxes, lease accounting, or DuPont decomposition. 02's `ec-firm-profit-maximization.md` uses MWG production-theory framing only — accounting profit / economic profit distinctions are 03 territory.
- **05 Equity**: WACC mechanics, cost of equity, DCF mechanics, multiples, comparable-company analysis. 02's `ec-rental-rate-of-capital-microeconomic-foundation.md` (bridge per DEC-4) gives the production-theory foundation (rental rate of capital = MPK net of depreciation) — but does NOT replicate 05's WACC mechanics (`eq-equity-cost-of-capital-estimation.md`, `eq-implied-cost-of-capital-foundations.md`, `eq-implied-cost-of-capital-from-market-prices.md`, `eq-discount-rate-and-required-return-foundations.md`). 02 cards Repo-touchpoint 05 cards for cross-reference but do not duplicate the discount-rate machinery.
- **06 FI**: Yield curves, duration / convexity, bond pricing, credit spreads, CDS / counterparty / XVA, rate models (HJM / Brigo). 02 cards do NOT cover term-structure modeling, prepayment risk, or securitization. 02's `ec-monetary-policy-and-inflation.md` references the policy rate's transmission via the yield curve but defers term-structure mechanics to 06.
- **07 Derivatives**: Forwards / futures / options / swaps, binomial / BSM pricing, Greeks, volatility surface, Monte Carlo. 02 cards do NOT cover derivative pricing. 02's `ec-utility-and-choice-under-uncertainty.md` and `ec-risk-aversion-utility-derivation.md` (bridge cards per DEC-4) cover vNM expected utility + Arrow-Pratt risk aversion but do NOT derive CAPM / SDF / no-arbitrage — that lives in 07 + 09.
- **09 PM & Asset Pricing**: CAPM derivation, SML / CML, efficient frontier, factor models, SDF, market efficiency, anomalies. 02 cards do NOT cover portfolio-optimization mechanics. 02's bridge cards (DEC-4) provide the utility-theory FOUNDATION that 09's CAPM derivation builds on; 02 cards Repo-touchpoint `pm-capm-and-sml.md` and `pm-stochastic-discount-factor-intuition.md` but do not duplicate the derivation. The CAPM is derived in 09, not in 02.
- **17 Ethics**: Code of Ethics, Standards I-VII, GIPS, market integrity, conflicts of interest. 02 cards do NOT cover ethics doctrine. 02's `ec-monopoly-pricing.md` may reference welfare loss and market manipulation as economic phenomena but defers the ethical / regulatory treatment to 17 (`cc-standard-ii-b-market-manipulation.md`).
- **07 Derivatives — FX forward pricing**: `ec-currency-exchange-rates-and-parity.md` may use CIRP symbolically (the algebraic no-arbitrage identity `F = S · (1 + i_FC) / (1 + i_DC)`) as the parity FRAMEWORK, BUT MUST NOT derive forward-contract pricing mechanics or valuation. Forward / futures pricing of currency contracts and their derivative-pricing mechanics (cost-of-carry, FX option valuation, BSM extension to FX) live in 07 (`deriv-forward-and-futures-payoff.md`, `deriv-bsm-formula.md`). 02 cards cross-link to 07 for the derivative mechanics; 02 owns the parity framework, 07 owns the contract valuation. Added per Codex Round-1 REQUIRED_CHANGE 4.
- **future-04 Corporate Finance**: Capital budgeting, capital structure, dividend policy, working capital management, M&A. 02 cards do NOT cover firm-level financial decisions. 02's `ec-firm-profit-maximization.md` is microeconomic-theory framing; corporate-finance decisions (WACC, leverage, payout) live in future-04.
- **future-10 Behavioral Finance**: Behavioral biases, noise-trader theory, diagnostic expectations, behavioral game theory. 02 cards assume rational agents. 02's Batch 3 game-theory card uses MWG rational-Nash framing; behavioral overlays (Hart+MasColell adaptive strategies as primary, regret-matching dynamics in real markets) live in future-10. 02 cards may Repo-touchpoint future-10 placeholders but do not duplicate.

Specific duplication-prohibited zones (AC-11 enforcement):

- 02 cards MUST NOT duplicate the 4 cost-of-capital cards in 05: `eq-equity-cost-of-capital-estimation.md`, `eq-implied-cost-of-capital-foundations.md`, `eq-implied-cost-of-capital-from-market-prices.md`, `eq-discount-rate-and-required-return-foundations.md`. 02's microeconomic-foundation framing (rental rate of capital, MPK) must be visibly distinct from 05's WACC + cost-of-equity mechanics.
- 02 cards MUST NOT duplicate the 4 CAPM cards in 09: `pm-capm-and-sml.md`, `pm-capital-market-line.md`, `pm-beta-and-factor-exposure.md`, `pm-stochastic-discount-factor-intuition.md`. 02's utility-theory bridge cards (vNM expected utility, Arrow-Pratt risk aversion) provide the FOUNDATION but do not derive the CAPM equation, the SML, or the SDF.

Rule ID: RULE-02-BOUNDARY-DISCIPLINE

### DIAGRAM-INTERPRETATION

Each of the 6 diagram primitives in `_diagram_primitives.md` carries an interpretation rule:

- **supply-demand-equilibrium**: shows the QUALITATIVE intersection of supply and demand curves at the equilibrium price-quantity pair `(P*, Q*)`. Axes are labeled `P` and `Q` symbolically; specific numerical equilibria are forbidden. Cards using this primitive may reference shifts (S → S' rightward shift; D → D' leftward shift) but must not annotate specific axis values.
- **indifference-and-budget**: shows consumer choice as the QUALITATIVE tangency of an indifference curve and a budget line. Axes are labeled `x` and `y` symbolically; the tangency point is `(x*, y*)` symbolic. Indifference curves are labeled `IC_0`, `IC_1`, `IC_2` symbolically. No specific consumption-bundle numerical values.
- **solow-accumulation-steady-state**: shows the Solow capital-per-worker convergence to `k*`. Axes are labeled `investment per worker` (vertical) and `k` (horizontal) symbolically. The saving curve `s·f(k)` (concave) and break-even line `(n+δ)·k` (linear) intersect at `k*`. No numerical convergence rates, no specific k* values.
- **phillips-curve-inflation-unemployment**: shows the short-run vs long-run Phillips curve distinction. Axes are labeled `π` (vertical) and `u` (horizontal) symbolically. SRPC curves are downward-sloping; LRPC is vertical at `u_n`. Expected-inflation shifts (SRPC1 → SRPC2 upward shift) may be shown; specific inflation / unemployment values are forbidden.
- **aggregate-supply-aggregate-demand**: shows the macroeconomic equilibrium of AD × SRAS at the short-run equilibrium, with LRAS vertical at potential output `Y*`. Axes are labeled `P` (vertical) and `Y` (horizontal) symbolically. The short-run equilibrium is `(P_SR, Y_SR)`; the long-run equilibrium is at `Y*`. No numerical price-level or output values.
- **exchange-rate-parity-framework**: shows the three parity conditions (CIRP / UIRP / PPP) on a single horizon-axis diagram. Axes are labeled `exchange rate (FC / DC)` (vertical) and `T (horizon)` (horizontal) symbolically. The forward rate `F_T`, expected spot `E[S_T]`, and PPP-implied spot `S_T(PPP)` locate at horizons `T_1`, `T_2`. No numerical exchange rates.

Rule ID: RULE-02-DIAGRAM-INTERPRETATION

### Exemplars

Positive exemplars (passing cards): TBD when Batch 0 lands.

Negative exemplars (rejected cards): TBD when Batch 0 calibration uncovers patterns.

These sections are populated when AC-7 per-batch Codex calibration completes for each batch; the exemplar set anchors the discipline empirically rather than aspirationally.
