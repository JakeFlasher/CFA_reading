---
Use when: introducing the value-at-risk definition and estimation framework at L1 notes depth, with the quantile-of-loss framing and confidence-level parameterisation
Primary raw source: notes/CFA_note_2.ocr.pdf pp.81-83
Supporting sources:
  - 11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf pp.64-67
Repo touchpoints:
  - rm-var-and-es-taxonomy.md
  - rm-loss-distribution-anatomy.md
  - rm-parametric-var.md
  - rm-historical-simulation-var.md
  - rm-monte-carlo-var.md
Out of scope: estimator-specific VaR mechanics (parametric / historical / Monte Carlo) live in Batch 2; backtesting machinery lives in `rm-backtesting-investment-strategies.md`
Version family: CFA notes 2026-05-14 OCR
CFA Relevance: core
LOS: 11-VALUE_AT_RISK_NOTES_LOS
Source Stance: primary-cfa-notes
deliverable-ready: true
---

# Value-at-Risk — L1 Notes Definition and Estimation Framework

## Intuition

**Value-at-Risk (VaR)** at the L1 notes depth is the simplest one-number tail risk summary: given a portfolio with loss random variable `L` over a fixed horizon, `VaR_α` is the smallest loss `l*` such that the probability of exceeding `l*` is at most `1 − α`. The notes frame VaR as "the maximum loss we will not exceed with `α` confidence over a stated horizon" — a frequency statement about how often the firm will see a loss worse than the threshold. The two ingredients VaR consumes are the confidence level `α` (close to 1) and the horizon `Δt`. **Source:** notes/CFA_note_2.ocr.pdf pp.81-82.

The notes-side framing emphasises three orthogonal estimation routes. **Parametric VaR** assumes a distributional family (typically normal or Student-t for returns) and reads `VaR_α` from a closed form parameterised by mean and volatility. **Historical-simulation VaR** uses the empirical CDF of past loss observations and reads the empirical α-quantile directly with no distributional assumption. **Monte Carlo VaR** draws scenarios from a calibrated joint factor model, full-revalues the portfolio per scenario, and reads the empirical α-quantile from the simulated loss sample. The L1 notes summarise the trade-off but defer the mechanics to Batch 2 cards `[[rm-parametric-var]]`, `[[rm-historical-simulation-var]]`, `[[rm-monte-carlo-var]]`. **Source:** notes/CFA_note_2.ocr.pdf pp.82-83 + McNeil et al. (2015) Ch.2 pp.64-67.

VaR's two principal limitations — surfaced at the L1 entry point — are that it (1) says nothing about how bad losses get **past** the threshold (the tail shape is invisible), and (2) **fails subadditivity** in general (merging two portfolios can raise the VaR-implied capital). The notes flag both as caveats and forward-link to expected shortfall (ES) and the coherence apparatus in `[[rm-var-and-es-taxonomy]]` and `[[rm-risk-measure-axioms]]` for the full treatment. **Source:** notes/CFA_note_2.ocr.pdf pp.83 + McNeil et al. (2015) Ch.2 pp.67.

```
   L1-notes VaR pipeline
   ─────────────────────

   +---------------+      +-----------------+      +------------------+
   | Confidence α  |      | Horizon Δt      |      | Loss data /      |
   | (close to 1)  |      | (fixed)         |      | factor model     |
   +-------+-------+      +--------+--------+      +---------+--------+
           |                       |                         |
           +-----------+-----------+-------------------------+
                       |
                       v
            +----------------------+
            | Estimator route:     |
            |   • parametric       |
            |   • historical sim   |
            |   • Monte Carlo      |
            +----------+-----------+
                       |
                       v
            +----------------------+
            | VaR_α  =  q_α(L)     |     read off the loss-distribution
            +----------+-----------+     α-quantile
                       |
                       v
            interpret: probability of loss > VaR_α  ≤  1 − α
            caveat:   silent on tail past VaR_α; fails subadditivity
```

## Definition

Let `L` be the loss random variable over horizon `Δt` (under the `L = −ΔV` convention from `[[rm-loss-distribution-anatomy]]`), and let `α ∈ (0, 1)` be a confidence level (close to 1). The L1 notes define VaR as: **Source:** notes/CFA_note_2.ocr.pdf pp.81-82 + McNeil et al. (2015) Ch.2 pp.64-66.

```
VaR_α(L)  =  inf { l ∈ R : P(L ≤ l) ≥ α }  =  q_α(L)
```

This is the α-quantile of the loss distribution. Equivalently, `P(L > VaR_α) ≤ 1 − α`: the probability of a loss strictly exceeding `VaR_α` is at most the tail mass `1 − α`. **Source:** notes/CFA_note_2.ocr.pdf pp.82.

The three L1-notes estimation routes for `VaR_α` are: **Source:** notes/CFA_note_2.ocr.pdf pp.82-83 + McNeil et al. (2015) Ch.2 pp.64-67.

```
parametric:    assume L ~ F(θ);   read VaR_α = F^{-1}(α; θ)        (closed form)
historical:    empirical F̂_L from past losses {L_t};
               read VaR_α = empirical α-quantile of {L_t}      (no distribution)
Monte Carlo:   simulate {L^{(k)}} from a joint factor model;
               read VaR_α = empirical α-quantile of {L^{(k)}}  (model-implied)
```

Each route trades modelling assumption against statistical efficiency: parametric is variance-efficient if the assumed family is correct and biased if not; historical is assumption-free but data-hungry in the tail; Monte Carlo lets the modeller choose any factor distribution but transfers all error to the calibration step. **Source:** notes/CFA_note_2.ocr.pdf pp.82-83.

## Mathematical Reasoning

The notes treat VaR as a **risk-reporting summary**, not an axiom-derived measure. The quantile definition is operational: pick `α`, pick `Δt`, pick an estimator, and read off one number. The number's interpretation is conditional on the chosen ingredients — there is no canonical VaR for a portfolio; there is `VaR_{α, Δt, estimator}`. This explains why VaR-shopping across estimators is a common practitioner game and why the L1 notes insist on disclosing the full triplet `(α, Δt, estimator)` with every VaR number. **Source:** notes/CFA_note_2.ocr.pdf pp.81-82.

The **quantile interpretation** is the one mathematical fact that travels across estimators. For continuous loss distributions, `VaR_α` is the unique `l*` such that `P(L ≤ l*) = α`. For discrete or mixed distributions (any historical-simulation case), `inf` makes the quantile well-defined as the smallest threshold containing at least `α` of the mass. This `inf` convention is **required** for the empirical-VaR estimator to be consistent: ranking historical losses `L_(1) ≤ L_(2) ≤ … ≤ L_(n)` and selecting `L_(⌈α · n⌉)` is the empirical inf-quantile. **Source:** notes/CFA_note_2.ocr.pdf pp.82 + McNeil et al. (2015) Ch.2 pp.64-66.

VaR's **subadditivity failure** receives surface treatment at the L1 notes: a textbook counter-example with two independent low-probability default bonds shows that `VaR_α(L_A + L_B) > VaR_α(L_A) + VaR_α(L_B)` for some `α`. The notes flag the failure as a caveat and defer the formal coherence apparatus to the foundation cards. The risk-management response is not to abandon VaR but to **complement** it with ES (which IS coherent) and to use ES when aggregating across silos — see `[[rm-var-and-es-taxonomy]]` for the side-by-side treatment. **Source:** notes/CFA_note_2.ocr.pdf pp.83 + McNeil et al. (2015) Ch.2 pp.67.

The **horizon scaling** under the parametric route follows the square-root-of-time rule for Gaussian factor models with i.i.d. log-returns: `VaR_α(Δt) ≈ √Δt · VaR_α(1)`. The notes flag this as the standard scaling assumption and note the failure modes (fat tails, autocorrelation, liquidity overlays). The historical-simulation route bypasses the scaling question entirely by using horizon-matched loss observations; the Monte Carlo route bakes the horizon into the path-simulation step. Detailed horizon-scaling treatment lives in `[[rm-loss-distribution-anatomy]]`. **Source:** notes/CFA_note_2.ocr.pdf pp.82-83.

The L1 notes draw a boundary against **backtesting**: VaR estimation gives a forward-looking summary, but verifying that the chosen estimator-and-parameters produced a reliable VaR over time is a separate activity. Backtesting at the L1 notes depth counts exceedances `N = |{t : L_t > VaR_α(t)}|` and compares against the expected count `(1 − α) · T`. The detailed treatment is in `[[rm-backtesting-investment-strategies]]`. **Source:** notes/CFA_note_2.ocr.pdf pp.83.

## See Also

- [rm-var-and-es-taxonomy](./rm-var-and-es-taxonomy.md) — Batch-0 side-by-side treatment of VaR and ES with the coherence subadditivity contrast.
- [rm-loss-distribution-anatomy](./rm-loss-distribution-anatomy.md) — Batch-0 definition of the loss variable `L = −ΔV` that VaR reads.
- [rm-backtesting-investment-strategies](./rm-backtesting-investment-strategies.md) — Batch-1 sibling card on exceedance-count backtesting at L1-notes depth.
- [rm-parametric-var](./rm-parametric-var.md) — Batch-2 depth treatment of the parametric estimator route.
- [rm-historical-simulation-var](./rm-historical-simulation-var.md) — Batch-2 depth treatment of the historical-simulation estimator route.
- [rm-monte-carlo-var](./rm-monte-carlo-var.md) — Batch-2 depth treatment of the Monte Carlo estimator route.

## Escalate to Raw When

The notes-anchored treatment stops at the quantile definition + three estimator routes + subadditivity caveat. When the operator needs the full estimator-specific mechanics (variance-covariance closed forms under elliptical assumptions, dynamic historical simulation with volatility scaling, full Monte Carlo factor-model construction, EVT-tail-fit POT estimators, joint-elicitability scoring for forecast comparison), open the Batch 2 cards above OR McNeil Ch.9 pp.325-365 directly. **Source:** McNeil et al. (2015) Ch.9 pp.325-365.
