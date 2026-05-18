#!/usr/bin/env python3
"""Render the CFA quick-cheatsheet HTML — an exam-focused pedagogical
review for graduate students preparing for CFA Level 1.

Structural anchoring
--------------------
The cheatsheet has two anchored inputs, both authored source-of-truth:

1. `.claude/knowledge/_cfa_note_2_chapter_ledger.md` — pipe-markdown
   table mapping chapter title + pp range + intended subcorpus +
   intended card basenames. Defines the 18 chapter sequence.
2. `.claude/knowledge/_cfa_note_2_topic_taxonomy.json` — per-chapter
   topic decomposition with verbatim OCR excerpts. Each topic
   declares an `anchor_pdf_pp` and 1-3 excerpts categorised as
   `formula` / `header` / `prose`. Worked-numeric pages are listed
   in `worked_example_pages` (not reproduced — see Critical Rule 1
   below). Verbatim excerpts are byte-checked against the OCR JSON
   at build time.

The builder pairs each parseable ledger row (in source order) with
the curated chapter entry in `CHAPTERS` and the matching taxonomy
chapter (by ledger_position). All three must agree on count and on
intended_subcorpus; mismatch raises `BuildError`.

Pedagogical content
-------------------
Each rendered chapter contributes three layers:

1. Curated bullets (hand-authored in `CHAPTERS`): three to nine
   concise bullets stating the chapter's definitions, identities,
   structural formulas, or comparative tables. Math via `<sub>` /
   `<sup>` (no raw LaTeX, no client-side JS).
2. Optional Unicode box-drawing ASCII diagram per chapter (payoff
   diagrams, T-accounts, decision trees, ANOVA tables, parity
   triangles, etc.) inside `<pre class="ascii">`.
3. "From your notes" verbatim OCR excerpts (sourced from the topic
   taxonomy) grouped by topic, with formula / header / prose
   categories rendered distinctly. Worked-numeric pages collapse to
   one placeholder note per chapter ("Worked examples on pp.X, Y, Z
   — see source").
4. A trailing `**Source:**` line that cites
   `notes/CFA_note_2.ocr.pdf pp.<N-M>` (the OCR-derivative
   GOOD-audited PDF — see `_corpus_planning/05_source_matrix.md`).

Trusted HTML allow-list (for hand-authored bullets): `<strong>`,
`<em>`, `<code>`, `<sub>`, `<sup>`, `<br>`. Ledger-derived text is
escaped via `html.escape(..., quote=True)`.

Critical Rule 1 (no worked numerical calculations) is enforced three
ways: (a) the curated bullets state structural relations, not
plug-and-chug arithmetic; (b) the build calls `_is_worked_numeric()`
on every bullet and ASCII block at build time and raises `BuildError`
on any match; (c) the test suite re-applies the classifier on the
emitted manifest and adds positive / negative fixture cases.

Semantic ledger-anchor validation: each `Chapter` declares an
`expected_subcorpus` and an `anchor_basename`. The build pairs
ledger row `i` with `CHAPTERS[i]` and rejects (with `BuildError`)
any mismatch — so a same-count ledger reorder cannot silently
mis-pair the curated content.

Outputs
-------
- `.claude/dist_summary/INDEX.html` — print-friendly two-column
  cheatsheet, zero JS, zero remote URLs.
- `.claude/dist_summary/summary_manifest.json` — sidecar recording the
  paired ledger row and curated chapter content per chapter, for
  deterministic verification and diff review.

Safety
------
- Refuses to write inside `.claude/dist/` (the full per-card pipeline
  lives there and must not be overwritten by the cheatsheet build).
- Deterministic: byte-identical output on repeated runs against the
  same ledger and curated content.

Dependency footprint: Python stdlib only.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

try:
    from latex2mathml.converter import convert as _latex2mathml_convert
except ImportError as _exc:  # pragma: no cover - environment guard
    print(
        "error: build_html_summary requires `latex2mathml` for "
        "server-side LaTeX → MathML rendering. Install via "
        "`uv tool install pytest --with latex2mathml` (for tests) or "
        "invoke this script via `uv run --with latex2mathml python3 "
        "scripts/kb/build_html_summary.py …`.\n"
        f"  underlying ImportError: {_exc}",
        file=sys.stderr,
    )
    sys.exit(2)


REPO_ROOT_DEFAULT = Path(__file__).resolve().parents[2]
LEDGER_PATH = ".claude/knowledge/_cfa_note_2_chapter_ledger.md"
TAXONOMY_PATH = ".claude/knowledge/_cfa_note_2_topic_taxonomy.json"
OCR_DIR = "notes/CFA_note_2_ocr"
DIST_SUMMARY_DIR = ".claude/dist_summary"
FULL_DIST_DIR = ".claude/dist"
QUOTABLE_PDF = "notes/CFA_note_2.ocr.pdf"
EXCERPT_CATEGORIES = frozenset({"formula", "header", "prose"})

VALID_SUBCORPUS_RE = re.compile(r"^(?:0[1-9]|1[0-7])_[a-z][a-z_]*$")
MIN_BULLETS_PER_CHAPTER = 3
MAX_BULLETS_PER_CHAPTER = 9
DONE_SUBCORPORA = {
    "03_financial_reporting_analysis",
    "05_equity",
    "06_fixed_income_and_credit",
    "07_derivatives_and_volatility",
    "08_convertible_bonds",
    "09_portfolio_management_and_asset_pricing",
}


class BuildError(RuntimeError):
    """Raised on any unrecoverable build precondition violation. Caller
    `main()` converts to exit code 1."""


# ────────────────────────────────────────────────────────────────────────
# Curated chapter content
#
# One entry per parseable ledger row, in source order. Body content is
# trusted hand-authored HTML composed of `<ul>`, `<li>`, `<pre>`,
# `<strong>`, `<code>`, `<sub>`, and `<sup>` tags. Ledger-derived text
# (chapter title, pp range, subcorpus) is HTML-escaped before insertion.
#
# Critical Rule 1: bullets state definitions, identities, and
# structural formulas — never plug-and-chug arithmetic.
# ────────────────────────────────────────────────────────────────────────


# ────────────────────────────────────────────────────────────────────────
# Worked-numeric classifier (Critical Rule 1)
#
# Detects plug-and-chug arithmetic / worked numerical answers. Calibrated
# to admit:
#   - Threshold/regulatory values without decimal place: `$200k`, `$1M`,
#     `VIF > 5`, `≥ 5%`, `1-day 99% VaR`.
#   - Formula structure with symbolic constants: `(1 + r)^T`, `n − k − 1`,
#     `½ · Γ · (ΔS)²`, `(2×5) FRA`.
#   - Historical year references: `2008 financial-sector ban`.
# and to reject:
#   - `= <decimal>.<decimal>` (computed result)
#   - `$<decimal>.<decimal>` (computed price)
#   - `value is 86.26`, `equals 3.15`, `therefore 83.11`
#   - `given X = <number>`, `compute the YTM`, `solve for Y`
#   - inline arithmetic like `86.26 − 3.15` or `86.26 minus 3.15`
# ────────────────────────────────────────────────────────────────────────

_WORKED_NUMERIC_PATTERNS: tuple[re.Pattern, ...] = (
    # `= 86.26`, `= 3.1539`, `= 83.106` — equals-followed-by-decimal.
    # This is the canonical signature of a computed numeric result.
    re.compile(r"=\s*-?\d+\.\d+"),
    # `$95.50`, `$83.106` — dollar amount with 2+ decimal places
    # (computed price). One-decimal-place forms like `$12.5M` or
    # `$1.5 million` are magnitude shorthands, not worked answers.
    re.compile(r"\$\d+\.\d{2,}"),
    # `equals 86.26` / `equals approximately 86.26` — explicit equality
    # assertion paired with a decimal answer. Excludes bare `is`/`are`
    # because those legitimately appear in definitional statements
    # like "implied beta is 1.0" in the source notes.
    re.compile(
        r"\b(?:equals?|results?\s+in)\s+(?:approximately\s+|about\s+)?"
        r"-?\d+\.\d+\b",
        re.IGNORECASE,
    ),
    # `given X = 4` style instructional plug-and-chug stem. Requires a
    # variable-name-shaped token between `given` and `=` so the participle
    # use in `loss given default` is not flagged.
    re.compile(r"\bgiven\s+\w+\s*=\s*-?\d", re.IGNORECASE),
    # `compute the YTM` / `compute the value`
    re.compile(
        r"\bcompute\s+the\s+(?:value|price|YTM|yield|return|"
        r"premium|amount|level|spread)",
        re.IGNORECASE,
    ),
    re.compile(r"\bsolve\s+for\b", re.IGNORECASE),
    # `calculate / find / determine the X` — problem-stem verbs that
    # introduce a worked example.
    re.compile(
        r"\b(?:calculate|find|determine)\s+(?:the\s+)?"
        r"(?:value|price|YTM|yield|return|premium|amount|spread|"
        r"forward|fair|cost|rate|VaR|expected|implied)",
        re.IGNORECASE,
    ),
    # Worked-example problem stems: "Consider a 2-year loan", "If this
    # 3-year, 5% bond …", "Example: 2-year FRA on …" — the canonical
    # source-note problem opening.
    re.compile(r"\bconsider\s+a\s+\d", re.IGNORECASE),
    re.compile(r"\bif\s+this\s+\d+[-\s](?:year|month|day)", re.IGNORECASE),
    re.compile(r"^example\s*[:.]\s*\d", re.IGNORECASE),
    # Inline arithmetic chains: `86.26 - 3.15`, `86.26 minus 3.15`,
    # `3.77% - 3.00% = 0.77%`
    re.compile(r"\b\d+\.\d+\s*[+\-−×]\s*\d+\.\d+\b"),
    re.compile(
        r"\b\d+\.\d+\s+(?:minus|plus|times|divided\s+by)\s+\d+\.\d+\b",
        re.IGNORECASE,
    ),
    # Percentage arithmetic chains: `3% - 1% = 2%` (integer percentages
    # paired with an `=` answer also count as worked computation).
    re.compile(r"\b\d+%\s*[+\-−×]\s*\d+%\s*=\s*\d+"),
)


def _is_worked_numeric(text: str) -> bool:
    """True if `text` looks like a worked numerical example. Used by
    the build as a precondition guard and by the test suite as a
    centralized classifier with positive / negative fixtures."""
    return any(p.search(text) for p in _WORKED_NUMERIC_PATTERNS)


@dataclass(frozen=True)
class Chapter:
    """One curated cheatsheet section.

    Semantic anchoring: `expected_subcorpus` and `anchor_basename` must
    match the ledger row this chapter pairs with. The build validates
    both before rendering — a same-count ledger reorder is therefore
    detected, not silently rendered."""
    key: str
    expected_subcorpus: str
    anchor_basename: str
    bullets: tuple[str, ...]
    ascii: Optional[str] = None


CHAPTERS: tuple[Chapter, ...] = (
    # ── 1. Quant Methods — regression core ──
    Chapter(
        key="qm-regression-and-anova",
        expected_subcorpus="01_quantitative_methods",
        anchor_basename="qm-multiple-linear-regression-foundations",
        bullets=(
            "<strong>Multiple linear regression model</strong>: "
            r"$$Y_i = b_0 + b_1 X_{1i} + b_2 X_{2i} + \dots + b_k X_{ki} + \varepsilon_i.$$"
            r"OLS chooses the slope vector $$(\hat{b}_0,\, \hat{b}_1,\, \dots,\, \hat{b}_k)$$ to minimise the sum of squared residuals "
            r"$$\sum_{i=1}^{n} \varepsilon_i^{2}.$$",
            "<strong>ANOVA decomposition</strong>: "
            r"$$\text{SST} = \text{SSR} + \text{SSE},$$"
            "and the F-statistic "
            r"$$F = \frac{\text{MSR}}{\text{MSE}}$$"
            "tests joint significance under "
            r"$$H_0:\ b_1 = b_2 = \dots = b_k = 0.$$",
            "<strong>Goodness of fit</strong>: "
            r"$$R^{2} = \frac{\text{SSR}}{\text{SST}}, \qquad \bar{R}^{2} = 1 - (1 - R^{2}) \cdot \frac{n - 1}{n - k - 1}.$$"
            r"Adjusted $$\bar{R}^{2}$$ penalises adding regressors that do not reduce $$\text{SSE}$$ materially.",
            "<strong>Model-selection criteria</strong>: "
            r"$$\text{AIC} = n \cdot \ln\!\left(\frac{\text{SSE}}{n}\right) + 2k,$$"
            "(lighter penalty, favours fit); "
            r"$$\text{BIC} = n \cdot \ln\!\left(\frac{\text{SSE}}{n}\right) + \ln(n) \cdot k$$"
            "(heavier penalty, favours parsimony as n grows).",
            "<strong>Slope hypothesis test</strong>: "
            r"$$t = \frac{\hat{b}_j - b_{j,H_0}}{\operatorname{SE}(\hat{b}_j)},$$"
            "two-tailed against the critical value "
            r"$$t_{n - k - 1,\, \alpha/2}.$$",
            "<strong>Assumption violations</strong>: heteroskedasticity (Breusch–Pagan), "
            r"serial correlation (Durbin–Watson), and multicollinearity ($$\text{VIF} > 5$$ is a red flag). "
            r"Each violation distorts $$\operatorname{SE}(\hat{b}_j)$$ and breaks inference, not point estimates.",
            "<strong>Influence analysis</strong>: leverage "
            r"$$h_{ii}$$"
            "measures geometric distance from "
            r"$$\bar{X};$$"
            "Cook's $$D$$ combines leverage with residual size to flag points that materially shift "
            r"$$\hat{\beta}.$$",
        ),
        ascii=(
            "ANOVA decomposition\n"
            "────────────────────────────────────────────────────────────\n"
            "  Source       df         SS          MS              F\n"
            "  ────────     ──────     ────        ───────────     ───\n"
            "  Regression   k          SSR         SSR / k         MSR / MSE\n"
            "  Error        n − k − 1  SSE         SSE / (n−k−1)\n"
            "  Total        n − 1      SST\n"
            "────────────────────────────────────────────────────────────\n"
            "  R² = SSR / SST      F* = MSR / MSE      reject H₀ if F* > F_crit\n"
        ),
    ),
    # ── 2. Quant Methods — time series + ML ──
    Chapter(
        key="qm-time-series-and-ml",
        expected_subcorpus="01_quantitative_methods",
        anchor_basename="qm-time-series-foundations",
        bullets=(
            "<strong>Trend models</strong>: linear "
            r"$$Y_t = b_0 + b_1 \cdot t;$$"
            "log-linear "
            r"$$\ln(Y_t) = b_0 + b_1 \cdot t$$"
            "implies a constant compound growth rate.",
            "<strong>Autoregressive AR(p)</strong>: "
            r"$$x_t = b_0 + b_1 x_{t-1} + b_2 x_{t-2} + \dots + b_p x_{t-p} + \varepsilon_t.$$"
            "Covariance-stationary when the characteristic roots lie outside the unit circle.",
            "<strong>ARCH(1) conditioning</strong>: "
            r"$$\sigma_{t}^{2} = a_0 + a_1 \cdot \varepsilon_{t-1}^{2}.$$"
            "If $$a_1 \\neq 0,$$ variance is conditionally heteroskedastic — risk forecasts must use the conditional "
            r"$$\sigma_t,$$ not the unconditional $$\sigma.$$",
            "<strong>LASSO (penalised regression)</strong>: minimises "
            r"$$\sum_{i=1}^{n} \varepsilon_{i}^{2} + \lambda \sum_{j=1}^{k} |b_j|.$$"
            r"The $$L_{1}$$ penalty shrinks coefficients and forces some $$\hat{\beta}_j$$ exactly to zero — automatic feature selection.",
            "<strong>Decision trees</strong>: recursive binary splits chosen to maximise information gain. "
            "The root variable is the most discriminating feature; depth controls the bias–variance trade-off.",
            "<strong>Projection / dimensionality reduction (PCA)</strong>: rotates the design matrix "
            r"$$\mathbf{X}$$ onto the top eigenvectors of its covariance matrix; "
            "each principal component is uncorrelated with the others and captures the next-largest share of variance.",
            "<strong>Structured-data ML pipeline</strong>: clean → engineer features → train/validation/test split → "
            "cross-validate hyperparameters → evaluate out-of-sample. Look-ahead and survivorship bias inflate apparent skill.",
        ),
        ascii=(
            "Decision tree — binary recursive partitioning\n"
            "────────────────────────────────────────────────────\n"
            "                ┌──────────────────┐\n"
            "                │  Root split: X₁  │\n"
            "                └────────┬─────────┘\n"
            "             X₁ ≤ τ      │     X₁ > τ\n"
            "          ┌─────────┴─────┴──────────┐\n"
            "          ▼                          ▼\n"
            "    ┌───────────┐              ┌──────────┐\n"
            "    │ Split: X₂ │              │ Leaf: A  │\n"
            "    └─────┬─────┘              └──────────┘\n"
            "       ┌──┴──┐\n"
            "       ▼     ▼\n"
            "     Leaf  Leaf\n"
            "      B     C\n"
            "────────────────────────────────────────────────────\n"
            "  bias ↓ as depth ↑   |   variance ↑ as depth ↑\n"
        ),
    ),
    # ── 3. Equity — dividend valuation ──
    Chapter(
        key="eq-dividend-valuation-and-ri",
        expected_subcorpus="05_equity",
        anchor_basename="eq-dividend-discount-valuation",
        bullets=(
            "<strong>Gordon growth (single-stage DDM)</strong>: "
            r"$$V_0 = \frac{D_1}{r - g}.$$"
            "Requires "
            r"$$g < r$$"
            "and a stable payout policy; small denominator shifts → large valuation swings.",
            "<strong>Justified leading dividend yield</strong>: "
            r"$$\frac{D_1}{P_0} = r - g.$$"
            "Mature payers carry high justified yields; high-growth names carry low ones.",
            "<strong>Capital-structure additivity (MV decomposition)</strong>: "
            r"$$\text{MV}_{\text{firm}} = \text{MV}_{\text{equity}} + \text{MV}_{\text{debt}} + \text{MV}_{\text{preferred}}.$$"
            "Enterprise value adds debt and minority interest and subtracts cash.",
            "<strong>Residual-income valuation</strong>: "
            r"$$\text{RI}_t = (\text{ROE} - r) \cdot B_{t-1},\qquad V_0 = B_0 + \sum_{t=1}^{\infty} \frac{\text{RI}_t}{(1 + r)^{t}}.$$"
            "Anchors equity value to book, so dividend timing matters less than for DDM.",
            "<strong>Earnings normalisation</strong>: strip non-recurring items (restructuring, impairments, "
            "asset-sale gains/losses, litigation settlements) before forming forward EPS — exam-relevant "
            "for both forecasting and P/E multiples.",
        ),
        ascii=(
            "Gordon growth — denominator sensitivity\n"
            "──────────────────────────────────────────────────\n"
            "      V₀ = D₁ / (r − g)\n"
            "\n"
            "  r ≫ g  (mature firm)   →   V₀ small, ≈ D₁ / r\n"
            "  r >  g  (steady payer)  →   well-defined V₀\n"
            "  r ≈  g  (growth ≈ r)    →   V₀ → ∞  (model breaks)\n"
            "  r <  g  (untenable)     →   model rejected\n"
            "──────────────────────────────────────────────────\n"
            "Practical floor: use multi-stage DDM whenever g is\n"
            "above long-run nominal GDP growth.\n"
        ),
    ),
    # ── 4. Fixed Income — curves + duration ──
    Chapter(
        key="fi-curves-and-duration",
        expected_subcorpus="06_fixed_income_and_credit",
        anchor_basename="fi-spot-par-forward-curves-notes",
        bullets=(
            "<strong>Spot rate</strong> "
            r"$$z_t:$$"
            "yield on a t-period zero-coupon bond; bootstrapped from the on-the-run par curve.",
            "<strong>Par rate</strong>: coupon that prices a fresh-issue bond at par given today's spot curve.",
            "<strong>Implied forward rate</strong> "
            r"$$f(t_1, t_2):$$"
            "no-arbitrage pins forwards to spots via "
            r"$$(1 + z_2)^{t_2} = (1 + z_1)^{t_1} \cdot (1 + f_{1,2})^{t_2 - t_1}.$$"
            "Given two of {spot, par, forward}, the third follows.",
            "<strong>Forward contract price</strong>: "
            r"$$F_{0,T} = S_0 \cdot (1 + r)^{T} - \sum_{t=1}^{T} \text{CF}_t \cdot (1 + r)^{T - t}.$$"
            "Cash-and-carry holds in either direction.",
            "<strong>Term-structure models</strong>: equilibrium models "
            "(Vasicek, Cox–Ingersoll–Ross with mean-reverting short-rate dynamics) derive the curve from primitives; "
            "arbitrage-free models (Ho–Lee, Black–Derman–Toy) take today's curve as input and fit it exactly. "
            "Equilibrium models give intuition; arbitrage-free models price derivatives.",
            "<strong>Parallel yield-curve shift</strong>: every spot moves by the same "
            r"$$\Delta y.$$"
            "Effective duration captures the price response: "
            r"$$\frac{\Delta P}{P} \approx -D_{\text{eff}} \cdot \Delta y.$$",
            "<strong>Callable / putable</strong>: "
            r"$$V_{\text{callable}} = V_{\text{straight}} - V_{\text{call}}, \qquad V_{\text{putable}} = V_{\text{straight}} + V_{\text{put}}.$$"
            "Investor is short the embedded call, long the embedded put.",
            "<strong>Macaulay vs effective duration</strong>: "
            r"$$D_{\text{Mac}} = \frac{\sum_{t=1}^{T} t \cdot \text{PV}(\text{CF}_t)}{\text{Price}}$$"
            "(weighted-average cash-flow time); "
            r"$$D_{\text{eff}}$$"
            "shocks the curve, prices the bond twice, divides — required whenever embedded options "
            "make cash flows yield-dependent.",
            "<strong>Ratchet bond</strong>: floating coupon that resets <em>only downward</em>. "
            "Once the coupon ratchets down, it cannot step back up — issuer-friendly amid declining rates.",
        ),
        ascii=(
            "Spot / par / forward — no-arbitrage triangle\n"
            "────────────────────────────────────────────────────\n"
            "       spot curve  z(t)\n"
            "             ▲\n"
            "             │  bootstrap from par-coupon curve\n"
            "             │\n"
            "             ▼\n"
            "       par-coupon curve  c(t)\n"
            "             ▲\n"
            "             │  (1+z₂)² = (1+z₁) · (1+f₁,₂)\n"
            "             ▼\n"
            "       forward curve  f(t₁,t₂)\n"
            "────────────────────────────────────────────────────\n"
            "Any single curve pins the other two by no-arbitrage.\n"
        ),
    ),
    # ── 5. Fixed Income — credit + CDS ──
    Chapter(
        key="fi-credit-loss-and-cds",
        expected_subcorpus="06_fixed_income_and_credit",
        anchor_basename="fi-expected-loss-pd-lgd-notes",
        bullets=(
            "<strong>Expected loss</strong>: "
            r"$$\text{EL} = \text{PD} \cdot \text{LGD} \cdot \text{EAD},$$"
            "where "
            r"$$\text{LGD} = 1 - \text{Recovery rate},$$"
            "expressed as a percentage of exposure at default.",
            "<strong>VND − CVA fair-value identity</strong>: "
            r"$$\text{Fair value} = \text{VND} - \text{CVA},$$"
            r"where $$\text{VND}$$ is the value if no default and $$\text{CVA}$$ is the expected discounted credit loss. "
            "The wedge is what the bondholder gives up to bear default risk.",
            "<strong>Basis trade</strong>: long the cash bond + buy CDS protection on the same name. "
            "Isolates the CDS–bond basis (funding / specialness / liquidity) from pure credit risk.",
            "<strong>CDS counterparty roles</strong>: protection BUYER pays the periodic CDS spread and receives "
            "a contingent payment if a credit event occurs (analogous to a put on credit). "
            "Protection SELLER collects the spread and is synthetically long the credit.",
        ),
        ascii=(
            "CDS protection mechanics\n"
            "────────────────────────────────────────────────────\n"
            "  Protection BUYER                Protection SELLER\n"
            "  (long credit hedge)             (synthetic long bond)\n"
            "        │                                 ▲\n"
            "        │── periodic CDS spread ─────────▶│\n"
            "        │                                 │\n"
            "        │◀──── contingent payoff ─────────│   on credit event\n"
            "        │                                 │\n"
            "  ▼  hedges its bond                ▼  earns spread\n"
            "     exposure                          bears default risk\n"
            "────────────────────────────────────────────────────\n"
            "Basis trade = long bond + buy CDS  ⇒  isolates basis.\n"
        ),
    ),
    # ── 6. Derivatives ──
    Chapter(
        key="deriv-anatomy-payoff-and-theta",
        expected_subcorpus="07_derivatives_and_volatility",
        anchor_basename="deriv-derivative-anatomy-notes",
        bullets=(
            "<strong>Derivative anatomy</strong>: payoff is a function of an underlying (price, rate, index, vol). "
            "Categorise by linearity (forward / futures / swap) vs convex payoff (option).",
            "<strong>FRA pricing — 2×5</strong>: a 2-month-start, 5-month-maturity forward agreement is a "
            r"3-month rate locked at time 0 to settle at $$t = 2$$ months. Settlement is in arrears, discounted back.",
            "<strong>FRA cash settlement</strong> (paid at the start of the deposit period, discounted): "
            r"$$\text{Settle} = N \cdot \frac{(L - K) \cdot \tau}{1 + L \cdot \tau},$$"
            r"where $$N$$ = notional, $$L$$ = realised reference rate, $$K$$ = FRA strike, "
            r"and $$\tau$$ = day-count fraction of the underlying deposit period.",
            "<strong>Futures fair value</strong>: "
            r"$$F_{0,T} = S_0 \cdot (1 + r)^{T} - \sum_{t=1}^{T} \text{CF}_t \cdot (1 + r)^{T - t}.$$"
            "Same no-arbitrage as forwards; MTM mechanics differ.",
            "<strong>Swap mechanics</strong>: payer-fixed pays a fixed rate and receives a floating leg; "
            "receiver-fixed is the mirror counterparty. Swap value drifts away from zero as the curve moves.",
            "<strong>Option payoff (long call)</strong>: "
            r"$$\max(0,\, S_T - K) - \text{premium}.$$"
            "Max loss = premium; gain is unbounded above "
            r"$$K + \text{premium}.$$",
            "<strong>Option payoff (long put)</strong>: "
            r"$$\max(0,\, K - S_T) - \text{premium}.$$"
            r"Max loss = premium; max gain = $$K - \text{premium}$$ (when $$S_T \to 0$$).",
            "<strong>Theta (time decay)</strong>: "
            r"$$\frac{\partial V_{\text{option}}}{\partial t} < 0$$"
            "for long options; decay accelerates as expiry approaches, and is largest at-the-money — the option's "
            "time value bleeds fastest where extrinsic value dominates.",
        ),
        ascii=(
            "Long call & long put — payoff at expiry\n"
            "────────────────────────────────────────────────────\n"
            "  Profit                              Profit\n"
            "    ▲   Long call                       ▲   Long put\n"
            "    │            ╱                      │ ╲\n"
            "    │          ╱                        │   ╲\n"
            "    │        ╱  slope = +1              │     ╲ slope = −1\n"
            "    │      ╱                            │       ╲\n"
            "  0 ┼────╱────────▶ Sₜ                0 ┼─────────╲──▶ Sₜ\n"
            "    │  ╱                                │           ╲\n"
            "    │╱  ←  loss = −premium              │  loss = −prem ╲\n"
            " −p └──┼─────────── K                −p └────────── K\n"
            "       │\n"
            "  breakeven                          breakeven\n"
            "  K + premium                        K − premium\n"
            "────────────────────────────────────────────────────\n"
            "  Theta < 0 long options; |θ| peaks at-the-money\n"
            "  and accelerates as t → T.\n"
        ),
    ),
    # ── 7. Corporate Finance ──
    Chapter(
        key="cf-payouts-governance-and-pensions",
        expected_subcorpus="04_corporate_finance",
        anchor_basename="cf-share-repurchases-notes",
        bullets=(
            "<strong>Share repurchase</strong>: economically equivalent to a same-size cash dividend under MV-neutrality, "
            "but it shrinks the EPS denominator, signals confidence, defers shareholder taxation, "
            "and gives the issuer timing flexibility.",
            "<strong>Say-on-pay governance</strong>: shareholder vote on executive compensation packages. "
            "Typically non-binding but a high-profile dissent rate is treated as a strong negative signal by boards.",
            "<strong>Implied (unlevered) beta</strong>: "
            r"$$\beta_{u} = \frac{\beta_{e}}{1 + (1 - \tau) \cdot \frac{D}{E}}.$$"
            "Take a comparable's equity beta, unlever to assets, then re-lever at the target capital structure.",
            "<strong>Defined-benefit pension</strong>: employer bears investment and longevity risk. "
            r"$$\text{Net pension liability} = \text{PBO} - \text{FV of plan assets}.$$"
            "Underfunded plans pressure earnings via interest cost and amortisation.",
        ),
        ascii=(
            "Defined-benefit pension — funded status T-account\n"
            "────────────────────────────────────────────────────\n"
            "  Plan Assets (FV)         │   PBO (projected benefit obligation)\n"
            "  ────────────────────────┼────────────────────────────────────\n"
            "  + employer contributions │   + current-period service cost\n"
            "  + actual return on assets│   + interest cost on opening PBO\n"
            "                           │   + actuarial losses / plan amends.\n"
            "  − benefits paid          │   − benefits paid\n"
            "  ────────────────────────┴────────────────────────────────────\n"
            "  Funded status = FV(assets) − PBO\n"
            "    positive ⇒ surplus (asset);  negative ⇒ deficit (liability)\n"
        ),
    ),
    # ── 8. FRA — IFRS/GAAP, currency, quality ──
    Chapter(
        key="fra-ifrs-gaap-fx-and-quality",
        expected_subcorpus="03_financial_reporting_analysis",
        anchor_basename="fra-ifrs-vs-us-gaap-employer-contributions",
        bullets=(
            "<strong>IFRS vs US GAAP — pension presentation</strong>: "
            "IFRS reports service cost and net interest in P&amp;L, and remeasurements (actuarial gains/losses + return on plan assets net of interest) in OCI with no recycling. "
            "US GAAP smooths actuarial gains/losses via the corridor approach, amortising through P&amp;L over the average remaining service life.",
            "<strong>Currency translation — presentation-currency method</strong>: "
            "assets and liabilities at the current rate; income statement at the average rate; "
            "the translation adjustment lands in OCI as a cumulative translation adjustment (CTA).",
            "<strong>Strengthening foreign currency effect</strong>: when the subsidiary's functional currency strengthens versus the parent's, "
            "translated foreign net assets and net income rise; CTA is positive in the period.",
            "<strong>Financial reporting quality (two-axis view)</strong>: high quality = decision-useful AND faithfully represents economics. "
            "Common low-quality patterns: aggressive revenue recognition, expense capitalisation, classification of operating items as non-recurring.",
        ),  # FRA chapter has no equations to display; prose-only is intentional
        ascii=(
            "Pension expense presentation — IFRS vs US GAAP\n"
            "────────────────────────────────────────────────────────────\n"
            "                       IFRS               US GAAP\n"
            "                       ────               ───────\n"
            "  Service cost         P&L                P&L\n"
            "  Interest             P&L (net interest) P&L (interest on PBO)\n"
            "  Expected return      —                  P&L (offset to interest)\n"
            "  Actuarial G/L        OCI, no recycling  OCI then amortise to\n"
            "                                          P&L via corridor\n"
            "  Past-service cost    P&L (full)         OCI then amortise\n"
            "────────────────────────────────────────────────────────────\n"
            "IFRS makes P&L cleaner; US GAAP smooths but preserves OCI buffer.\n"
        ),
    ),
    # ── 9. Equity — actual vs justified P/E ──
    Chapter(
        key="eq-actual-vs-justified-pe",
        expected_subcorpus="05_equity",
        anchor_basename="eq-actual-vs-justified-pe-notes",
        bullets=(
            "<strong>Justified leading P/E</strong>: "
            r"$$\frac{P_0}{E_1} = \frac{1 - \text{retention}}{r - g} = \frac{\text{payout}}{r - g}.$$"
            "Same denominator as Gordon growth; payout ratio replaces dividend in the numerator.",
            "<strong>Actual P/E</strong>: market price ÷ trailing or forward EPS — what the market is paying right now.",
            "<strong>Mispricing signal</strong>: actual P/E &gt; justified ⇒ market is paying more than fundamentals support (overvalued); "
            "actual P/E &lt; justified ⇒ undervalued. The comparison is only as good as the inputs (r, g, payout).",
        ),
        ascii=(
            "Actual vs justified P/E — mispricing quadrant\n"
            "────────────────────────────────────────────────────\n"
            "                  Justified P/E\n"
            "                  ──────────────────────────\n"
            "                  low                  high\n"
            "                ┌─────────────┬────────────────┐\n"
            "    high actual │ overvalued  │  in line       │\n"
            "         P/E    │  ⚠  sell    │  hold / drill  │\n"
            "                ├─────────────┼────────────────┤\n"
            "    low  actual │ in line     │  undervalued   │\n"
            "         P/E    │ hold / drill│   ★  buy       │\n"
            "                └─────────────┴────────────────┘\n"
            "────────────────────────────────────────────────────\n"
            "Always cross-check r, g, payout assumptions first.\n"
        ),
    ),
    # ── 10. Portfolio Management — indexing & exposure ──
    Chapter(
        key="pm-indexing-and-exposure",
        expected_subcorpus="09_portfolio_management_and_asset_pricing",
        anchor_basename="pm-index-vs-fund-tracking",
        bullets=(
            "<strong>Tracking error</strong>: "
            r"$$\text{TE} = \sigma\!\left(R_{\text{portfolio}} - R_{\text{benchmark}}\right).$$"
            r"Passive products target $$\text{TE} \to 0;$$ active products take TE deliberately to earn active return.",
            "<strong>Asset-class exposure management</strong>: rebalance to target weights; "
            "risk budgeting allocates marginal contribution to total risk across asset classes, not just dollar weight.",
            "<strong>Benchmark factor sensitivities</strong>: "
            r"$$\beta$$-loadings on systematic factors (style — value, size, momentum, quality; "
            "macro — rates, FX, commodities). Returns-based attribution decomposes excess return into factor and selection components.",
        ),
        ascii=(
            "Active vs passive — tracking-error vs information-ratio\n"
            "──────────────────────────────────────────────────────\n"
            "                    high IR\n"
            "                      ▲\n"
            "                      │   ╱ Active winners\n"
            "                      │ ╱   (skill + breadth)\n"
            "                      │\n"
            "  low TE ──────┼──────┼──────┼────── high TE\n"
            "                      │\n"
            "                      │ ╲\n"
            "                      │   ╲ Passive (TE → 0)\n"
            "                      ▼\n"
            "                    low IR\n"
            "──────────────────────────────────────────────────────\n"
            "Passive accepts low IR for very low TE; active seeks\n"
            "high IR for the TE it spends.\n"
        ),
    ),
    # ── 11. Risk Management ──
    Chapter(
        key="rm-var-greeks-and-active-return",
        expected_subcorpus="11_risk_management",
        anchor_basename="rm-value-at-risk-notes",
        bullets=(
            "<strong>Value at Risk (VaR)</strong>: the "
            r"$$\alpha$$-quantile loss over a stated horizon. "
            r"A one-day 99% VaR of $$L$$ means there is a 1% probability that one-day loss exceeds $$L.$$ "
            "VaR ignores tail magnitude — pair with expected shortfall for tail behaviour.",
            "<strong>Δ–Γ–vega P&amp;L decomposition</strong>: "
            r"$$\Delta P \approx \Delta \cdot \Delta S + \tfrac{1}{2} \Gamma \cdot (\Delta S)^{2} + \nu \cdot \Delta\sigma + \theta \cdot \Delta t.$$"
            "Splits option-portfolio P&amp;L into directional, convexity, vega, and theta drivers.",
            "<strong>Backtesting</strong>: out-of-sample re-running of a strategy on history. "
            "Inflated by survivorship bias, look-ahead bias, data-snooping (multiple-comparisons), and transaction-cost omission.",
            "<strong>Real vs nominal rates (Fisher)</strong>: "
            r"$$(1 + r_{\text{nom}}) = (1 + r_{\text{real}}) \cdot (1 + \pi^{e}),$$"
            "approximated by "
            r"$$r_{\text{real}} \approx r_{\text{nom}} - \pi^{e}.$$",
            "<strong>Policy rate</strong>: the central bank's administered short rate (Fed funds target range, ECB MRO, BoE Bank Rate). "
            "Transmits to risk-free benchmarks via OIS / repo.",
            "<strong>Value added / active return</strong>: "
            r"$$R_{a} = R_{p} - R_{b}.$$"
            "Aggregate alpha attributable to the active decisions of the portfolio manager.",
        ),
        ascii=(
            "Value at Risk — left-tail quantile\n"
            "────────────────────────────────────────────────────\n"
            "       density of portfolio return\n"
            "                          ╭───╮\n"
            "                        ╭──   ──╮\n"
            "                      ╭──        ──╮\n"
            "                  ╭────              ────╮\n"
            "         ╶─────╮╭──                      ──╮╭────╴\n"
            "    ─────────┼──────────────────────────────┼────────  R\n"
            "             ▲                              ▲\n"
            "          VaR_99%                         mean\n"
            "      (1% probability loss > VaR)\n"
            "────────────────────────────────────────────────────\n"
            "Expected shortfall = E[loss | loss > VaR] — captures\n"
            "tail magnitude, not just tail probability.\n"
        ),
    ),
    # ── 12. Active management — Fundamental Law ──
    Chapter(
        key="pm-fundamental-law-of-active",
        expected_subcorpus="09_portfolio_management_and_asset_pricing",
        anchor_basename="pm-fundamental-law-of-active-management",
        bullets=(
            "<strong>Fundamental law of active management (basic)</strong>: "
            r"$$\text{IR} \approx \text{IC} \cdot \sqrt{\text{BR}}.$$"
            r"$$\text{IC}$$ = information coefficient (the correlation between forecast and realised active return). "
            r"$$\text{BR}$$ = breadth = number of independent active decisions per year.",
            "<strong>Full form (with implementation friction)</strong>: "
            r"$$\text{IR} \approx \text{TC} \cdot \text{IC} \cdot \sqrt{\text{BR}},$$"
            r"where $$\text{TC} \in [0, 1]$$ is the transfer coefficient — the fraction of optimal active weights actually implemented after constraints.",
            "<strong>Aggressiveness vs constraints</strong>: long-only, leverage caps, single-name limits, "
            r"sector neutrality each cut $$\text{TC}$$ below 1 — even high-IC skill leaks through low TC.",
        ),
        ascii=(
            "Fundamental law — three drivers of IR\n"
            "──────────────────────────────────────────────\n"
            "    IR  ≈  TC  ·  IC  ·  √BR\n"
            "    ──     ──     ──     ─────\n"
            "     │      │      │       │\n"
            "     │      │      │       └─ breadth: independent\n"
            "     │      │      │           bets per year\n"
            "     │      │      │\n"
            "     │      │      └─ skill: forecast vs realised\n"
            "     │      │          active-return correlation\n"
            "     │      │\n"
            "     │      └─ transfer: fraction of optimal\n"
            "     │          weight implemented\n"
            "     │\n"
            "     └─ information ratio (active R / σ_a)\n"
            "──────────────────────────────────────────────\n"
            "Tighter constraints ⇒ lower TC ⇒ lower realised IR.\n"
        ),
    ),
    # ── 13. Economics — FX & parity ──
    Chapter(
        key="ec-fx-and-parity-conditions",
        expected_subcorpus="02_economics",
        anchor_basename="ec-currency-exchange-rate-mechanics",
        bullets=(
            "<strong>Spot exchange rate</strong> "
            r"$$S(d/f):$$"
            "units of domestic currency per unit of foreign. "
            "Bid (dealer buys foreign) &lt; offer; dealer pockets the spread.",
            "<strong>Bid–offer spread drivers</strong>: widens with volatility, illiquidity, large size, and outside core hours; "
            "narrows on majors with deep dealer competition.",
            "<strong>Covered interest-rate parity (CIP)</strong>: "
            r"$$\frac{F}{S} = \frac{1 + i_d}{1 + i_f}.$$"
            "Pure no-arbitrage: borrow domestic, sell spot, invest foreign, buy forward — net flat.",
            "<strong>Absolute PPP</strong>: "
            r"$$S = \frac{P_d}{P_f}.$$"
            "Same identical basket should cost the same in either currency. Rarely holds; useful as long-run anchor.",
            "<strong>Relative PPP</strong>: "
            r"$$\frac{\Delta S}{S} \approx \pi_d - \pi_f.$$"
            "Higher-inflation currency depreciates over time; long-run sign mostly right, level often wrong.",
            "<strong>Capital flows</strong>: net inflows appreciate the currency; sudden stops trigger depreciation and balance-of-payments stress.",
            "<strong>Mundell–Fleming under perfect capital mobility</strong>: "
            "monetary policy is potent under floating exchange rates; fiscal policy is potent under pegs (and largely impotent under floats).",
        ),
        ascii=(
            "Covered interest-rate parity — locked round trip\n"
            "──────────────────────────────────────────────────────\n"
            "       S (spot, d/f) ──── × (1 + i_d) ────▶ d at T\n"
            "             │                                   │\n"
            "             │ × 1/S                            ÷ F\n"
            "             ▼                                   ▼\n"
            "       1 foreign ──── × (1 + i_f) ──────────▶ deposit\n"
            "                                              at T\n"
            "──────────────────────────────────────────────────────\n"
            "No-arbitrage forces F / S = (1 + i_d) / (1 + i_f).\n"
            "Any deviation is an immediate arbitrage profit until\n"
            "dealer flow closes it.\n"
        ),
    ),
    # ── 14. Economics — growth ──
    Chapter(
        key="ec-growth-and-convergence",
        expected_subcorpus="02_economics",
        anchor_basename="ec-marginal-product-of-capital",
        bullets=(
            "<strong>Marginal product of capital (MPK)</strong>: "
            r"$$\text{MPK} = \frac{\partial Y}{\partial K}.$$"
            r"Firms hire capital until $$\text{MPK} = \text{real rental rate};$$ in equilibrium MPK pins the rental price.",
            "<strong>Production function</strong>: "
            r"$$Y = A \cdot F(K, L),$$"
            r"where $$A$$ = total factor productivity (technology, institutions). $$F$$ is typically Cobb–Douglas in CFA L1.",
            "<strong>Classical (Malthus) growth</strong>: population grows with income against fixed land. "
            "Returns to scale on labour are diminishing → per-capita income reverts to subsistence.",
            "<strong>Solow growth</strong>: capital per worker "
            r"$$k_t$$"
            "converges to a steady state "
            r"$$k^{*}$$ where $$s \cdot f(k^{*}) = (n + \delta) \cdot k^{*}.$$"
            r"Long-run growth in income per worker is driven by exogenous $$A.$$",
            "<strong>Absolute convergence</strong>: poor countries grow faster and catch up — holds when "
            r"$$s,\, n,\, \delta,\, A$$ are shared.",
            "<strong>Conditional convergence</strong>: countries converge to their <em>own</em> steady state, "
            r"conditional on $$s,\, n,\, \delta,\, A.$$ Empirically the better-supported form.",
        ),
        ascii=(
            "Solow steady-state — per-worker variables\n"
            "──────────────────────────────────────────────────\n"
            "    y                                ┌─ A · f(k)\n"
            "    ▲                            ╱──┘\n"
            "    │                       ╱──\n"
            "    │                  ╱──\n"
            "    │             ╱──\n"
            "    │        ╱── ┌────────────────── (n + δ) · k\n"
            "    │   ╱───  ╱──\n"
            "    │  ╱  ╱──\n"
            "    │ ╱╱──  ←── s · f(k)\n"
            "    │╱──\n"
            "    └──────────────────────────────────▶ k\n"
            "                       k*\n"
            "──────────────────────────────────────────────────\n"
            "At k*:  s · f(k*) = (n + δ) · k*.  Above k*, capital\n"
            "depreciates faster than savings can replace it.\n"
        ),
    ),
    # ── 15. Alternative Investments — commodities + RE ──
    Chapter(
        key="ai-commodities-pe-and-real-estate",
        expected_subcorpus="12_alternative_investments",
        anchor_basename="ai-commodities-and-derivatives-overview",
        bullets=(
            "<strong>Commodity sectors (six)</strong>: energy, industrial / base metals, precious metals, agriculture, livestock, softs.",
            "<strong>Settlement mechanics</strong>: physical settlement = delivery of the commodity; "
            "cash settlement = mark-to-final-price wire transfer. Financial investors almost always cash-settle to avoid storage and logistics.",
            "<strong>Commodity futures hedging</strong>: producer = short hedge (sell forward output); "
            "consumer = long hedge (buy forward input). Basis risk remains when delivery point or grade differs from contract spec.",
            "<strong>Commodity swap</strong>: periodic exchange of fixed price for floating commodity price — "
            "e.g. airline jet-fuel swap locks per-gallon cost.",
            "<strong>Private-equity strategy risk ladder</strong>: venture (highest) &gt; growth &gt; buyout &gt; distressed. "
            "Opportunistic real-asset development sits beside venture on the risk spectrum.",
            "<strong>Direct capitalisation (income approach)</strong>: "
            r"$$V = \frac{\text{NOI}}{\text{cap rate}}.$$"
            "Cap rate is the required income yield; comparable-derived for the property type and market.",
            "<strong>Real-estate appraisal aggregation</strong>: combine sales-comparison, income (cap), and cost approaches via judgment-weighted average — "
            "no single approach is universally best.",
            "<strong>NAVPS (REITs / REOCs)</strong>: "
            r"$$\text{NAVPS} = \frac{\text{MV}_{\text{assets}} - \text{MV}_{\text{liab}} - \text{preferred equity}}{\text{shares}}.$$"
            "Intrinsic per-share value; market price often trades at premium or discount to NAVPS.",
        ),
        ascii=(
            "PE strategy risk ladder\n"
            "──────────────────────────────────────\n"
            "  high risk\n"
            "    │   ┌─ Venture            (early stage, binary)\n"
            "    │   │\n"
            "    │   ├─ Growth equity      (scaling, dilution risk)\n"
            "    │   │\n"
            "    │   ├─ Buyout / LBO       (leverage + ops change)\n"
            "    │   │\n"
            "    ▼   └─ Distressed         (recovery valuation)\n"
            "  low risk\n"
            "──────────────────────────────────────\n"
            "Real-asset opportunistic development sits beside\n"
            "Venture on this risk spectrum.\n"
        ),
    ),
    # ── 16. Alternative Investments — hedge funds ──
    Chapter(
        key="ai-hedge-funds-and-fof",
        expected_subcorpus="12_alternative_investments",
        anchor_basename="ai-hedge-fund-regulatory-overview",
        bullets=(
            "<strong>Regulatory overview</strong>: hedge funds enjoy lighter SEC oversight than registered funds, "
            "restricted to accredited / qualified investors, with broad latitude on leverage, shorting, and derivatives.",
            "<strong>Accredited-investor gates (US)</strong>: individual income "
            r"$$\ge \$200\text{k/yr}$$ (or $$\$300\text{k}$$ joint) for two prior years, or net worth $$\ge \$1\text{M}$$ "
            "excluding primary residence. Regional regimes use different thresholds.",
            "<strong>Shorting limits in extreme markets</strong>: regulators impose temporary short-sale bans "
            "(e.g. 2008 financial-sector ban) — hedge-fund short books face forced cover and basis blow-ups.",
            "<strong>Event-driven soft-catalyst</strong>: trade thesis without an announced corporate trigger — "
            "anticipation of a deal, breakup, or activism wave. Contrast hard-catalyst (post-announcement merger arb).",
            "<strong>Convertible-bond arbitrage</strong>: CB ≈ straight bond + embedded call on stock. "
            "Long CB + delta-hedged short stock isolates implied volatility and credit spread.",
            "<strong>Global macro</strong>: top-down directional and relative-value bets across rates, FX, equities, commodities — "
            "discretionary or systematic.",
            "<strong>VIX futures</strong>: derivatives on the S&amp;P 500 implied-volatility index. "
            "Long VIX is a portfolio crash hedge; the curve is typically in contango, so a passive long bleeds.",
            "<strong>Life settlements</strong>: secondary purchase of an existing life-insurance policy — "
            "payoff at the insured's death; mortality risk and longevity assumptions drive expected return.",
            "<strong>Fund-of-funds benefits</strong>: manager-diversification, single-ticket access, outsourced due diligence; "
            "cost = double-layer fee load.",
        ),
        ascii=(
            "Convertible-bond arbitrage — decomposition\n"
            "────────────────────────────────────────────────────\n"
            "  CB price  =  Bond floor    +    Call on stock\n"
            "                ──────────         ──────────────\n"
            "                credit risk        equity vol\n"
            "                  │                    │\n"
            "  Hedge legs:     ▼                    ▼\n"
            "                long / short        Δ-hedge short\n"
            "                CDS or sector       the underlying\n"
            "                bond hedge          stock dynamically\n"
            "────────────────────────────────────────────────────\n"
            "Net P&L ≈ realised vol > implied vol  +  carry on the\n"
            "bond floor  −  borrow cost on the stock leg.\n"
        ),
    ),
    # ── 17. Multifactor regression of returns ──
    Chapter(
        key="pm-multifactor-regression",
        expected_subcorpus="09_portfolio_management_and_asset_pricing",
        anchor_basename="pm-multifactor-regression-foundations",
        bullets=(
            "<strong>Multifactor return model</strong>: "
            r"$$R_i = \alpha_i + \beta_{i,1} \cdot F_1 + \beta_{i,2} \cdot F_2 + \dots + \beta_{i,K} \cdot F_K + \varepsilon_i.$$"
            r"$$F_k$$ are the systematic factor returns; $$\beta_{i,k}$$ are the asset's exposures.",
            "<strong>Factor families</strong>: macroeconomic (GDP, inflation, term spread), "
            "fundamental / style (value, size, momentum, quality, low-vol), "
            "statistical (PCA-extracted from the return covariance).",
            "<strong>Alpha interpretation</strong>: a statistically significant "
            r"$$\alpha \neq 0$$ indicates either genuine skill or an omitted priced factor. "
            "Under a correctly specified model the intercept should be zero in expectation.",
        ),
        ascii=(
            "Multifactor regression — decomposing R_i\n"
            "──────────────────────────────────────────────\n"
            "  R_i  =  α_i  +  Σ_k  β_(i,k) · F_k  +  ε_i\n"
            "          ───      ────────────────       ───\n"
            "           │              │                 │\n"
            "           │              │                 └─ idiosyncratic\n"
            "           │              │                     residual\n"
            "           │              │\n"
            "           │              └─ priced factor exposures\n"
            "           │                  (style + macro + stat)\n"
            "           │\n"
            "           └─ alpha — skill OR omitted factor\n"
            "──────────────────────────────────────────────\n"
        ),
    ),
    # ── 18. Ethics ──
    Chapter(
        key="cc-ethics-conflicts-and-mnpi",
        expected_subcorpus="17_cross_cutting",
        anchor_basename="cc-personal-employer-obligations",
        bullets=(
            "<strong>Subordinating personal obligations</strong>: candidates must place client and employer duties above personal interest. "
            "Disclose outside business activities in writing; obtain employer consent before competing engagements.",
            "<strong>Material non-public information (MNPI)</strong>: cannot trade, recommend, or cause others to trade on MNPI. "
            "The Ghosh case (CFA Standards illustration) shows tipping liability extends across the chain of recipients. "
            "Mosaic theory permits combining non-material public bits to form a material conclusion.",
            "<strong>Pension-fund-trustee advisory ethics</strong>: trustees act solely in the beneficiaries' interest, "
            "document any conflict, run competitive bids for service providers, and avoid party-in-interest dealings.",
        ),
        ascii=(
            "Material non-public information — decision flow\n"
            "──────────────────────────────────────────────────\n"
            "  ┌─ Is the information material?\n"
            "  │      │\n"
            "  │      ├─ no  ──▶ trading is permitted\n"
            "  │      │\n"
            "  │      └─ yes\n"
            "  │            │\n"
            "  │            ▼\n"
            "  │      Is it public (broadly disseminated)?\n"
            "  │            │\n"
            "  │            ├─ yes ──▶ trading is permitted\n"
            "  │            │\n"
            "  │            └─ no  ──▶ ✗ DO NOT trade or recommend.\n"
            "  │                       Add to restricted list;\n"
            "  │                       document the source and\n"
            "  │                       the reason for possession.\n"
            "──────────────────────────────────────────────────\n"
            "Mosaic theory: non-material public pieces can be\n"
            "combined to a material conclusion — that is legal.\n"
        ),
    ),
)


# ────────────────────────────────────────────────────────────────────────
# Ledger parser
# ────────────────────────────────────────────────────────────────────────


def _parse_ledger(ledger_text: str) -> list[dict]:
    """Parse the fixed-column pipe-markdown ledger table. Returns
    `[{chapter, pdf_pp, intended_subcorpus, intended_card_basename}]`
    in source order. Header row, divider row, and rows with fewer than
    4 cells are skipped."""
    rows: list[dict] = []
    seen_header = False
    for line in ledger_text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        if cells[0].startswith("---"):
            continue
        if cells[0].lower() == "chapter" and "pdf_pp" in cells[1].lower():
            seen_header = True
            continue
        if not seen_header:
            continue
        rows.append({
            "chapter": cells[0],
            "pdf_pp": cells[1],
            "intended_subcorpus": cells[2],
            "intended_card_basename": cells[3],
        })
    return rows


_PP_RANGE_RE = re.compile(r"^\s*(\d+)\s*(?:-\s*(\d+))?\s*$")


def _parse_pp_range(pp: str) -> Optional[tuple[int, int]]:
    """Parse `31-43` → `(31, 43)`; `88` → `(88, 88)`; non-numeric or
    reversed range → None."""
    m = _PP_RANGE_RE.match(pp)
    if not m:
        return None
    start = int(m.group(1))
    end = int(m.group(2)) if m.group(2) else start
    if end < start:
        return None
    return (start, end)


def _is_renderable_row(row: dict) -> bool:
    """Return True if the row has a valid `pdf_pp` range AND a canonical
    `NN_name` subcorpus. Blank-page / n/a rows are excluded."""
    if _parse_pp_range(row["pdf_pp"]) is None:
        return False
    if not VALID_SUBCORPUS_RE.match(row["intended_subcorpus"]):
        return False
    return True


# ────────────────────────────────────────────────────────────────────────
# Renderer
# ────────────────────────────────────────────────────────────────────────


CSS = """\
/* ─────────────────────────────────────────────────────────────────────
   Design tokens — typography, color palette, spacing.
   ─────────────────────────────────────────────────────────────────── */
:root {
  --c-bg:           #faf8f3;     /* warm parchment */
  --c-surface:      #ffffff;
  --c-ink:          #1f2330;     /* deep slate */
  --c-ink-soft:     #4a4f5e;
  --c-ink-faint:    #6e7484;
  --c-rule:         #e6e1d4;
  --c-rule-strong:  #b8b2a1;
  --c-accent-navy:  #1d2940;
  --c-accent-gold:  #c69a3f;
  --c-math-bg:      #f7f5ee;
  --c-ascii-bg:     #fff8e5;     /* notepad cream */
  --c-ascii-edge:   #e6d9a8;
  --c-notes-bg:     #fffaf0;     /* legal-pad ivory */
  --c-notes-edge:   #e3d7a9;
  --c-formula-bg:   #fdfbf2;
  --c-worked-bg:    #fff3d4;
  --c-worked-edge:  #d4b56a;
  --font-prose:     -apple-system, BlinkMacSystemFont, "Inter",
                    "Segoe UI", Roboto, "Helvetica Neue", Arial,
                    "Noto Sans", sans-serif;
  --font-display:   "Iowan Old Style", "Charter", "Cambria", "Georgia",
                    "Source Serif Pro", serif;
  --font-mono:      "JetBrains Mono", ui-monospace, SFMono-Regular,
                    "Cascadia Code", Menlo, Consolas,
                    "DejaVu Sans Mono", monospace;
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: var(--font-prose);
  font-size: 15px;
  line-height: 1.62;
  color: var(--c-ink);
  background: var(--c-bg);
  text-rendering: optimizeLegibility;
  -webkit-font-smoothing: antialiased;
}

/* ─── Header ─────────────────────────────────────────────────────── */
header.kb-header {
  background:
    radial-gradient(circle at 18% 36%, rgba(255,255,255,0.06), transparent 60%),
    linear-gradient(135deg, #1a2540 0%, #1d2940 55%, #25304d 100%);
  color: #f6f1e2;
  padding: 28px 36px 22px;
  border-bottom: 5px solid var(--c-accent-gold);
}
header.kb-header h1 {
  margin: 0 0 6px 0;
  font-family: var(--font-display);
  font-size: 32px;
  font-weight: 600;
  letter-spacing: 0.005em;
  line-height: 1.1;
}
header.kb-header .subtitle {
  margin: 0 0 8px 0;
  font-size: 14px;
  color: #f4d35e;
  font-weight: 500;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
header.kb-header .crumb {
  font-size: 13px;
  opacity: 0.82;
  max-width: 800px;
  line-height: 1.5;
}

/* ─── Layout ─────────────────────────────────────────────────────── */
main {
  max-width: 1180px;
  margin: 0 auto;
  padding: 36px 36px 64px;
}

/* ─── Table of contents ──────────────────────────────────────────── */
nav.kb-toc {
  background: var(--c-surface);
  border: 1px solid var(--c-rule);
  border-radius: 6px;
  padding: 18px 22px 16px;
  margin: 0 0 36px 0;
  box-shadow: 0 1px 2px rgba(20, 30, 60, 0.04);
}
nav.kb-toc > h2 {
  margin: 0 0 12px 0;
  font-family: var(--font-display);
  font-size: 14px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--c-ink-soft);
}
nav.kb-toc ol {
  list-style: none;
  margin: 0;
  padding: 0;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
  gap: 6px 14px;
  counter-reset: toc-counter;
}
nav.kb-toc li {
  counter-increment: toc-counter;
}
nav.kb-toc a {
  display: grid;
  grid-template-columns: 26px 1fr auto;
  align-items: baseline;
  gap: 8px;
  padding: 4px 8px 4px 4px;
  border-radius: 4px;
  color: var(--c-ink);
  text-decoration: none;
  font-size: 13px;
  line-height: 1.35;
  border-left: 3px solid transparent;
  transition: background 0.12s ease, border-color 0.12s ease;
}
nav.kb-toc a:hover {
  background: var(--c-bg);
  border-left-color: var(--c-accent-gold);
}
nav.kb-toc a::before {
  content: counter(toc-counter, decimal-leading-zero);
  font-family: var(--font-display);
  font-weight: 600;
  font-size: 12px;
  color: var(--c-ink-faint);
  letter-spacing: 0.02em;
}
nav.kb-toc .toc-pp {
  font-family: var(--font-mono);
  font-size: 10.5px;
  color: var(--c-ink-faint);
  letter-spacing: 0.02em;
}

/* ─── Chapter cards ──────────────────────────────────────────────── */
section.chapter {
  background: var(--c-surface);
  border: 1px solid var(--c-rule);
  border-left: 5px solid var(--accent, var(--c-accent-navy));
  border-radius: 6px;
  margin: 0 0 28px 0;
  padding: 20px 24px 18px;
  box-shadow: 0 1px 2px rgba(20, 30, 60, 0.04);
  scroll-margin-top: 24px;
}
section.chapter > h2 {
  margin: 0 0 14px 0;
  padding-left: 56px;
  position: relative;
  font-family: var(--font-display);
  font-weight: 600;
  font-size: 18px;
  line-height: 1.32;
  color: var(--c-ink);
}
section.chapter > h2::before {
  content: attr(data-chapter-number);
  position: absolute;
  left: 0;
  top: 0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background: var(--accent, var(--c-accent-navy));
  color: #ffffff;
  font-family: var(--font-display);
  font-size: 15px;
  font-weight: 600;
  letter-spacing: 0.02em;
}
section.chapter > h2 .meta {
  display: block;
  margin-top: 4px;
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 500;
  letter-spacing: 0.02em;
  color: var(--c-ink-faint);
  text-transform: uppercase;
}

/* Per-subcorpus accent — distinguishes the eleven topic families. */
section.chapter[data-subcorpus="01_quantitative_methods"]
                                          { --accent: #4a6fa5; }
section.chapter[data-subcorpus="02_economics"]
                                          { --accent: #6d8c4d; }
section.chapter[data-subcorpus="03_financial_reporting_analysis"]
                                          { --accent: #7c5fa5; }
section.chapter[data-subcorpus="04_corporate_finance"]
                                          { --accent: #c08552; }
section.chapter[data-subcorpus="05_equity"]
                                          { --accent: #d96f6f; }
section.chapter[data-subcorpus="06_fixed_income_and_credit"]
                                          { --accent: #2d8a8a; }
section.chapter[data-subcorpus="07_derivatives_and_volatility"]
                                          { --accent: #b86e34; }
section.chapter[data-subcorpus="08_convertible_bonds"]
                                          { --accent: #1d6da0; }
section.chapter[data-subcorpus="09_portfolio_management_and_asset_pricing"]
                                          { --accent: #5a78ac; }
section.chapter[data-subcorpus="10_behavioral_finance"]
                                          { --accent: #c49a2a; }
section.chapter[data-subcorpus="11_risk_management"]
                                          { --accent: #c44e5c; }
section.chapter[data-subcorpus="12_alternative_investments"]
                                          { --accent: #8c4a8a; }
section.chapter[data-subcorpus="17_cross_cutting"]
                                          { --accent: #5b5b5b; }

/* ─── Bullets ─────────────────────────────────────────────────── */
ul.bullets {
  list-style: none;
  margin: 0 0 14px 0;
  padding: 0;
}
ul.bullets li {
  position: relative;
  padding: 4px 0 4px 22px;
  margin: 6px 0;
  font-size: 14.5px;
  line-height: 1.55;
}
ul.bullets li::before {
  content: "";
  position: absolute;
  top: 12px;
  left: 4px;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--accent, var(--c-accent-navy));
  opacity: 0.6;
}
ul.bullets li strong {
  color: var(--accent, var(--c-accent-navy));
  font-weight: 600;
}
ul.bullets li em {
  font-style: italic;
  color: var(--c-ink-soft);
}

/* ─── Display math ───────────────────────────────────────────────── */
.math-display {
  display: block;
  margin: 12px auto;
  padding: 8px 14px;
  text-align: center;
  font-size: 1.28em;
  background: var(--c-math-bg);
  border-radius: 4px;
  border-left: 3px solid var(--accent, var(--c-accent-navy));
  break-inside: avoid;
  page-break-inside: avoid;
  overflow-x: auto;
  max-width: 100%;
}
.math-display math[display="block"] {
  display: inline-block;
  text-align: left;
}
.math-display math {
  font-size: 1em;
  line-height: 1.6;
  color: var(--c-ink);
}

/* ─── ASCII diagrams ──────────────────────────────────────────────── */
pre.ascii {
  background: var(--c-ascii-bg);
  border: 1px solid var(--c-ascii-edge);
  border-radius: 4px;
  padding: 10px 14px;
  margin: 14px 0 10px 0;
  font-family: var(--font-mono);
  font-variant-ligatures: none;
  font-size: 12px;
  line-height: 1.3;
  color: #3a3325;
  overflow-x: auto;
  white-space: pre;
  break-inside: avoid;
  box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.6);
}

/* ─── "From your notes" callout ──────────────────────────────────── */
section.from-notes {
  background: var(--c-notes-bg);
  border: 1px solid var(--c-notes-edge);
  border-radius: 5px;
  margin: 18px 0 8px 0;
  padding: 14px 18px 12px;
  position: relative;
  box-shadow: 0 1px 2px rgba(80, 60, 20, 0.05);
}
section.from-notes::before {
  content: "✒";
  position: absolute;
  top: 10px;
  right: 14px;
  font-size: 18px;
  color: var(--c-accent-gold);
  opacity: 0.55;
}
section.from-notes > h3 {
  margin: 0 0 10px 0;
  padding-bottom: 6px;
  border-bottom: 1px dashed var(--c-notes-edge);
  font-family: var(--font-display);
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: #5a4a1a;
}
section.from-notes .topics {
  display: flex;
  flex-direction: column;
  gap: 12px;
  counter-reset: topic-counter;
}
section.from-notes section.topic {
  position: relative;
  border-left: 2px solid var(--c-accent-gold);
  padding: 2px 0 4px 32px;
  break-inside: avoid;
  page-break-inside: avoid;
  counter-increment: topic-counter;
}
section.from-notes section.topic::before {
  content: counter(topic-counter, decimal-leading-zero);
  position: absolute;
  left: -1px;
  top: 1px;
  width: 24px;
  height: 22px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-family: var(--font-display);
  font-size: 11px;
  font-weight: 600;
  color: #5a4a1a;
  background: #f6e9b6;
  border-radius: 0 4px 4px 0;
}
section.from-notes .topic-head {
  margin: 0 0 6px 0;
  font-size: 15.5px;
  font-family: var(--font-display);
  font-weight: 700;
  display: flex;
  align-items: baseline;
  gap: 10px;
  flex-wrap: wrap;
}
section.from-notes .topic-label {
  color: var(--c-ink);
  font-weight: 700;
}
section.from-notes .topic-anchor {
  font-family: var(--font-mono);
  font-size: 10.5px;
  font-weight: 500;
  color: var(--c-ink-faint);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  padding: 1px 7px;
  background: #faedb0;
  border-radius: 10px;
}
section.from-notes .topic-note {
  margin: 0 0 10px 0;
  font-family: var(--font-prose);
  font-size: 15px;
  font-weight: 600;
  line-height: 1.65;
  color: var(--c-ink);
  letter-spacing: 0.005em;
}
section.from-notes .topic-note .math-display {
  font-size: 1.35em;
  margin: 8px 0;
  background: rgba(255, 255, 255, 0.6);
  border-left-color: var(--c-accent-gold);
}
section.from-notes dl.excerpts {
  margin: 0 0 0 0;
  padding: 6px 8px 4px 10px;
  background: rgba(255, 255, 255, 0.55);
  border-left: 1px dotted var(--c-rule-strong);
  border-radius: 0 3px 3px 0;
  display: grid;
  grid-template-columns: max-content 1fr;
  gap: 4px 10px;
  align-items: baseline;
}
section.from-notes dl.excerpts dt {
  font-family: var(--font-mono);
  font-size: 10px;
  color: var(--c-ink-faint);
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  white-space: nowrap;
  margin: 0;
}
section.from-notes dl.excerpts dd {
  margin: 0;
  font-size: 12.5px;
  line-height: 1.45;
  white-space: pre-wrap;
  word-break: break-word;
}
section.from-notes dd.excerpt-formula {
  color: #5a4313;
  background: var(--c-formula-bg);
  padding: 1px 6px;
  border-radius: 2px;
  font-family: var(--font-mono);
  font-variant-ligatures: none;
  font-size: 12px;
}
section.from-notes dd.excerpt-header {
  font-weight: 600;
  color: var(--c-ink);
  font-family: var(--font-display);
}
section.from-notes dd.excerpt-prose {
  color: var(--c-ink-soft);
  font-style: italic;
}
section.from-notes p.worked-note {
  margin: 14px 0 0 0;
  padding: 10px 14px;
  background: var(--c-worked-bg);
  border-left: 4px solid var(--c-worked-edge);
  border-radius: 0 4px 4px 0;
  font-size: 13.5px;
  font-weight: 600;
  line-height: 1.55;
  color: #4a3a00;
}
section.from-notes p.worked-note strong {
  color: #5a4313;
  font-weight: 700;
}

/* ─── Source line ────────────────────────────────────────────────── */
p.source {
  margin: 14px 0 0 0;
  padding-top: 8px;
  border-top: 1px solid var(--c-rule);
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--c-ink-faint);
  letter-spacing: 0.02em;
}
p.source strong {
  color: var(--c-ink-soft);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin-right: 6px;
}

/* ─── Footer ──────────────────────────────────────────────────────── */
footer.kb-footer {
  margin-top: 48px;
  padding: 20px 36px 24px;
  font-size: 12px;
  color: var(--c-ink-faint);
  text-align: center;
  border-top: 1px solid var(--c-rule);
  background: var(--c-surface);
  line-height: 1.5;
}
footer.kb-footer a {
  color: var(--c-accent-navy);
  text-decoration: none;
  border-bottom: 1px dotted var(--c-accent-navy);
}
footer.kb-footer code {
  font-family: var(--font-mono);
  font-size: 11px;
  background: var(--c-bg);
  padding: 1px 5px;
  border-radius: 2px;
}

/* ─── Print mode — clean, compact, two-column ────────────────────── */
@media print {
  body {
    background: #ffffff;
    color: #000000;
    font-size: 9.5px;
    line-height: 1.36;
  }
  header.kb-header {
    background: #ffffff;
    color: #000000;
    border-bottom: 2px solid #000000;
    padding: 6px 10px;
  }
  header.kb-header h1 { font-size: 14px; }
  header.kb-header .subtitle { color: #555555; font-size: 9px; }
  header.kb-header .crumb { color: #555555; font-size: 9px; }
  nav.kb-toc {
    background: transparent;
    border: 1px solid #000000;
    border-radius: 0;
    padding: 6px 10px;
    margin-bottom: 10px;
    box-shadow: none;
    break-after: page;
    page-break-after: always;
  }
  nav.kb-toc ol {
    grid-template-columns: repeat(2, 1fr);
    gap: 3px 12px;
  }
  nav.kb-toc a { font-size: 9px; padding: 1px 3px; }
  main {
    max-width: none;
    padding: 8px 10px;
    column-count: 2;
    column-gap: 14px;
  }
  section.chapter {
    background: transparent;
    border: 1px solid #000000;
    border-left-width: 3px;
    border-radius: 0;
    padding: 5px 7px 6px;
    margin-bottom: 8px;
    box-shadow: none;
    break-inside: auto;
    page-break-inside: auto;
  }
  section.chapter > h2 {
    font-size: 10.5px;
    padding-left: 24px;
    margin-bottom: 4px;
  }
  section.chapter > h2::before {
    width: 20px;
    height: 20px;
    font-size: 9px;
    background: #000000;
  }
  section.chapter > h2 .meta { font-size: 7.5px; }
  ul.bullets li { font-size: 8.5px; padding-left: 14px; margin: 2px 0; }
  ul.bullets li::before {
    top: 7px;
    left: 2px;
    width: 4px;
    height: 4px;
    background: #000000;
  }
  .math-display {
    background: transparent;
    border-left-width: 2px;
    padding: 2px 6px;
    margin: 4px auto;
    font-size: 1em;
  }
  .math-display math { font-size: 9px; }
  pre.ascii {
    background: transparent;
    border: 1px dashed #555555;
    padding: 3px 5px;
    margin: 4px 0;
    font-size: 7.5px;
    line-height: 1.18;
    box-shadow: none;
  }
  section.from-notes {
    background: transparent;
    border: 1px dashed #888888;
    padding: 4px 6px;
    margin: 4px 0;
    box-shadow: none;
    break-inside: auto;
    page-break-inside: auto;
  }
  section.from-notes::before { display: none; }
  section.from-notes > h3 {
    font-size: 8.5px;
    margin-bottom: 3px;
    color: #000000;
    border-bottom-color: #888888;
  }
  section.from-notes section.topic {
    padding-left: 18px;
    border-left: 1px solid #555555;
    break-inside: avoid;
    page-break-inside: avoid;
  }
  section.from-notes section.topic::before {
    width: 14px;
    font-size: 7.5px;
    background: #f0f0f0;
  }
  section.from-notes .topic-head { font-size: 9px; }
  section.from-notes .topic-anchor {
    font-size: 6.5px;
    background: transparent;
    padding: 0;
  }
  section.from-notes .topic-note { font-size: 8px; }
  section.from-notes dl.excerpts {
    background: transparent;
    padding: 0;
    border-left: none;
  }
  section.from-notes dl.excerpts dt { font-size: 6.5px; }
  section.from-notes dl.excerpts dd { font-size: 7.5px; }
  section.from-notes dd.excerpt-formula { background: transparent; }
  section.from-notes p.worked-note {
    background: transparent;
    border-left: 2px solid #555555;
    font-size: 7.5px;
    padding: 2px 4px;
  }
  p.source {
    font-size: 7.5px;
    padding-top: 3px;
    margin-top: 4px;
  }
  footer.kb-footer { display: none; }
  a { color: #000000 !important; text-decoration: none; }
}
"""


def _esc(s: str) -> str:
    return html.escape(s or "", quote=True)


def _classify_subcorpus_priority(subcorpus: str) -> str:
    return "core" if subcorpus in DONE_SUBCORPORA else "adjacent"


def _render_topic_excerpts(topic: dict) -> str:
    """Render one topic as a `<section class="topic">` with an
    authored `<p class="topic-note">` summary, an anchor-page badge,
    and verbatim OCR excerpts as a description list. Every dynamic
    field is `_esc`'d, including integer pages."""
    label = _esc(topic["topic_label"])
    anchor_pp = _esc(str(topic["anchor_pdf_pp"]))
    # Notes may contain `$$ ... $$` LaTeX for display-mode math; render
    # those via MathML, but HTML-escape everything else (the note is
    # authored prose, not trusted HTML).
    note_text = topic["note"]
    note_html_inner = _substitute_math(_esc_preserving_math(note_text))
    label_html = (
        f'<h4 class="topic-head">'
        f'<span class="topic-label">{label}</span>'
        f'<span class="topic-anchor">p.{anchor_pp}</span>'
        f'</h4>'
    )
    note_html = f'<p class="topic-note">{note_html_inner}</p>'
    excerpt_items = "".join(
        f'<dt class="excerpt-pp">p.{_esc(str(ex["pdf_pp"]))}</dt>'
        f'<dd class="excerpt excerpt-{_esc(ex["category"])}">'
        f'{_esc(ex["raw_text"])}'
        f'</dd>'
        for ex in topic["excerpts"]
    )
    return (
        f'<section class="topic">'
        f'{label_html}'
        f'{note_html}'
        f'<dl class="excerpts">{excerpt_items}</dl>'
        f'</section>'
    )


def _render_from_notes(taxonomy_chapter: dict) -> str:
    """Render the per-chapter "From your notes" section: each topic
    becomes a `<section class="topic">` with authored note + verbatim
    OCR excerpts; worked-example pages get a Critical-Rule-1-compliant
    placeholder footnote."""
    topics_html = "".join(
        _render_topic_excerpts(t) for t in taxonomy_chapter["topics"]
    )
    worked_pp = taxonomy_chapter.get("worked_example_pages", [])
    worked_html = ""
    if worked_pp:
        pp_csv = ", ".join(str(p) for p in worked_pp)
        worked_html = (
            f'<p class="worked-note">'
            f'<strong>Worked numerical examples</strong> on pp. '
            f'{_esc(pp_csv)} — preserved in the source PDF, omitted here '
            f'per Critical Rule 1 (no worked numerics in deliverables).'
            f'</p>'
        )
    return (
        f'<section class="from-notes" aria-label="From your notes (verbatim OCR)">'
        f'<h3>From your notes &mdash; topic map &amp; verbatim OCR</h3>'
        f'<div class="topics">{topics_html}</div>'
        f'{worked_html}'
        f'</section>'
    )


def _human_subcorpus(subcorpus: str) -> str:
    """Render the canonical `NN_topic_area` slug as a human-readable
    pill label (e.g. `06_fixed_income_and_credit` →
    `Fixed Income & Credit`)."""
    if "_" not in subcorpus or not subcorpus[:2].isdigit():
        return subcorpus
    _, _, rest = subcorpus.partition("_")
    words = rest.replace("_and_", " & ").replace("_", " ")
    return " ".join(w.capitalize() for w in words.split())


def _render_chapter(
    row: dict,
    chapter: Chapter,
    taxonomy_chapter: dict,
    *,
    chapter_number: int,
) -> str:
    sub = row["intended_subcorpus"]
    cls = f"subcorpus-{_classify_subcorpus_priority(sub)}"
    anchor_id = f"ch-{chapter_number:02d}"
    bullet_items = "".join(
        f"<li>{_substitute_math(b)}</li>" for b in chapter.bullets
    )
    ascii_block = (
        f'<pre class="ascii">{_esc(chapter.ascii)}</pre>'
        if chapter.ascii else ""
    )
    from_notes = _render_from_notes(taxonomy_chapter)
    source_line = (
        f'<p class="source"><strong>Source</strong> '
        f'{_esc(QUOTABLE_PDF)} pp.{_esc(row["pdf_pp"])}</p>'
    )
    title = _esc(row["chapter"])
    meta = (
        f'<span class="meta">pp.{_esc(row["pdf_pp"])} · '
        f'{_esc(_human_subcorpus(sub))}</span>'
    )
    chapter_badge = f"{chapter_number:02d}"
    return (
        f'<section class="chapter {cls}" '
        f'id="{anchor_id}" '
        f'data-subcorpus="{_esc(sub)}">'
        f'<h2 data-chapter-number="{chapter_badge}">{title}{meta}</h2>'
        f'<ul class="bullets">{bullet_items}</ul>'
        f'{ascii_block}'
        f'{from_notes}'
        f'{source_line}'
        f'</section>'
    )


def _render_toc(rows: list[dict]) -> str:
    """Render a table-of-contents navigation block.

    `rows` is the list of (ledger_row, chapter_number) tuples produced
    during the build's main pairing loop."""
    items = []
    for row, number in rows:
        items.append(
            f'<li><a href="#ch-{number:02d}">'
            f'<span></span>'
            f'<span class="toc-title">{_esc(row["chapter"])}</span>'
            f'<span class="toc-pp">pp.{_esc(row["pdf_pp"])}</span>'
            f'</a></li>'
        )
    return (
        '<nav class="kb-toc" aria-label="Table of contents">'
        '<h2>Contents</h2>'
        f'<ol>{"".join(items)}</ol>'
        '</nav>'
    )


def _render_index(
    toc_html: str,
    chapter_blocks: list[str],
    n_chapters: int,
    n_topics: int,
    n_excerpts: int,
) -> str:
    summary_line = (
        f"A graduate-student knowledge map distilled from "
        f"notes/CFA_note_2.pdf — "
        f"{n_chapters} chapters, {n_topics} topics, "
        f"{n_excerpts} verbatim OCR excerpts. "
        f"All math renders in display mode; worked numerics are omitted "
        f"per Critical Rule 1."
    )
    return (
        "<!DOCTYPE html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        "<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, "
        "initial-scale=1\">\n"
        "<title>CFA Quick-Cheatsheet — Compressed Notes Knowledge Map</title>\n"
        f"<style>{CSS}</style>\n"
        "</head>\n"
        "<body>\n"
        "<header class=\"kb-header\">\n"
        "<h1>CFA Level 1 — Compressed Notes Knowledge Map</h1>\n"
        "<p class=\"subtitle\">Anchored Pedagogical Review · "
        "Verbatim-OCR Topic Map</p>\n"
        f"<p class=\"crumb\">{_esc(summary_line)}</p>\n"
        "</header>\n"
        "<main>\n"
        f"{toc_html}\n"
        f"{''.join(chapter_blocks)}\n"
        "</main>\n"
        "<footer class=\"kb-footer\">\n"
        "Generated by <code>scripts/kb/build_html_summary.py</code> from\n"
        "<code>.claude/knowledge/_cfa_note_2_chapter_ledger.md</code>\n"
        "and <code>.claude/knowledge/_cfa_note_2_topic_taxonomy.json</code>.\n"
        "All facts cite <code>notes/CFA_note_2.ocr.pdf</code> "
        "(OCR-derivative, GOOD-audited). Full per-card detail at\n"
        "<a href=\"../dist/INDEX.html\">../dist/INDEX.html</a>.\n"
        "</footer>\n"
        "</body>\n"
        "</html>\n"
    )


# ────────────────────────────────────────────────────────────────────────
# Build orchestrator
# ────────────────────────────────────────────────────────────────────────


MIN_TOPICS_PER_CHAPTER = 1
MAX_TOPICS_PER_CHAPTER = 10
MIN_EXCERPTS_PER_TOPIC = 1
MAX_EXCERPTS_PER_TOPIC = 4
MIN_SENTENCES_PER_NOTE = 1
MAX_SENTENCES_PER_NOTE = 3

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")


def _count_sentences(text: str) -> int:
    return sum(1 for s in _SENTENCE_SPLIT_RE.split(text.strip()) if s.strip())


# ────────────────────────────────────────────────────────────────────────
# LaTeX → MathML display-mode rendering
#
# All math in curated content uses `$$ ... $$` LaTeX. The build converts
# each block to MathML (display="block") via the pure-Python
# `latex2mathml` library at build time — no client-side JavaScript,
# no MathJax/KaTeX CDN, no remote URLs in the output. Modern browsers
# (Chrome ≥ 109, Firefox ≥ 117, Safari ≥ 17) render MathML natively.
#
# Verbatim OCR excerpts are NOT processed (their `$$ ... $$` sequences,
# if any, are preserved as source-fidelity text).
# ────────────────────────────────────────────────────────────────────────


_MATH_RE = re.compile(r"\$\$(.+?)\$\$", re.DOTALL)


def _render_latex_display(latex_source: str) -> str:
    """Convert one LaTeX fragment to a display-mode `<math>` element.
    Wraps the MathML in a `<span class="math-display">` so the
    surrounding flow can break onto its own line via CSS without
    introducing a `<div>` inside `<p>` / `<li>`."""
    try:
        mathml = _latex2mathml_convert(latex_source)
    except Exception as exc:
        raise BuildError(
            f"latex2mathml could not render fragment: "
            f"{latex_source[:120]!r} — {exc!r}"
        ) from exc
    mathml = mathml.replace('display="inline"', 'display="block"')
    return f'<span class="math-display">{mathml}</span>'


def _substitute_math(text: str) -> str:
    """Find every `$$ ... $$` block in `text` and replace it with the
    rendered MathML. Returns the text unchanged if no math markers
    are present."""
    if "$$" not in text:
        return text
    return _MATH_RE.sub(lambda m: _render_latex_display(m.group(1).strip()), text)


def _esc_preserving_math(text: str) -> str:
    """HTML-escape `text` except for `$$ ... $$` regions, which are
    LaTeX source destined for `_substitute_math`. Used on
    authored-prose fields (topic notes) that mix natural-language
    text (must be escaped) with math (must pass through unchanged
    to the LaTeX renderer)."""
    if "$$" not in text:
        return _esc(text)
    parts: list[str] = []
    cursor = 0
    for m in _MATH_RE.finditer(text):
        parts.append(_esc(text[cursor:m.start()]))
        parts.append(text[m.start():m.end()])
        cursor = m.end()
    parts.append(_esc(text[cursor:]))
    return "".join(parts)


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise BuildError(message)


def _load_taxonomy(repo_root: Path) -> list[dict]:
    """Load and validate the topic taxonomy JSON. Strict schema:
    every chapter / topic / excerpt has typed fields, list cardinality
    is bounded, every excerpt page lies inside its chapter range, and
    every excerpt passes the worked-numeric guard."""
    path = repo_root / TAXONOMY_PATH
    if not path.is_file():
        raise BuildError(f"taxonomy not found at {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise BuildError(f"taxonomy is not valid JSON: {exc}") from exc
    _require(isinstance(data, dict), f"taxonomy root must be a JSON object: {path}")
    _require("chapters" in data, "taxonomy missing top-level 'chapters'")
    chapters = data["chapters"]
    _require(isinstance(chapters, list) and len(chapters) > 0,
             "taxonomy 'chapters' must be a non-empty list")

    for i, ch in enumerate(chapters):
        ctx = f"taxonomy chapter {i}"
        _require(isinstance(ch, dict), f"{ctx} must be a JSON object")
        for k in (
            "ledger_position", "chapter_title", "pdf_pp",
            "intended_subcorpus", "topics", "worked_example_pages",
        ):
            _require(k in ch, f"{ctx} missing key `{k}`")
        _require(isinstance(ch["ledger_position"], int) and ch["ledger_position"] == i,
                 f"{ctx} ledger_position={ch['ledger_position']!r} (must equal index {i})")
        _require(isinstance(ch["chapter_title"], str) and ch["chapter_title"].strip(),
                 f"{ctx} chapter_title must be a non-empty string")
        _require(isinstance(ch["pdf_pp"], str) and _parse_pp_range(ch["pdf_pp"]) is not None,
                 f"{ctx} pdf_pp {ch['pdf_pp']!r} not a parseable range")
        _require(isinstance(ch["intended_subcorpus"], str)
                 and VALID_SUBCORPUS_RE.match(ch["intended_subcorpus"]),
                 f"{ctx} intended_subcorpus {ch['intended_subcorpus']!r} not canonical")
        _require(isinstance(ch["worked_example_pages"], list),
                 f"{ctx} worked_example_pages must be a list")
        ch_pp_for_worked = _parse_pp_range(ch["pdf_pp"])
        assert ch_pp_for_worked is not None
        wstart, wend = ch_pp_for_worked
        for p in ch["worked_example_pages"]:
            _require(isinstance(p, int) and p >= 1,
                     f"{ctx} worked_example_pages contains non-int / non-positive: {p!r}")
            _require(wstart <= p <= wend,
                     f"{ctx} worked_example_pages page {p} outside chapter "
                     f"range [{wstart},{wend}]")
        topics = ch["topics"]
        _require(isinstance(topics, list)
                 and MIN_TOPICS_PER_CHAPTER <= len(topics) <= MAX_TOPICS_PER_CHAPTER,
                 f"{ctx} topics count {len(topics) if isinstance(topics, list) else 'NaN'} "
                 f"outside [{MIN_TOPICS_PER_CHAPTER}, {MAX_TOPICS_PER_CHAPTER}]")
        ch_pp = _parse_pp_range(ch["pdf_pp"])
        assert ch_pp is not None  # established above
        ch_start, ch_end = ch_pp
        for j, t in enumerate(topics):
            tctx = f"{ctx} topic {j}"
            _require(isinstance(t, dict), f"{tctx} must be a JSON object")
            for k in ("topic_label", "note", "anchor_pdf_pp", "excerpts"):
                _require(k in t, f"{tctx} missing key `{k}`")
            _require(isinstance(t["topic_label"], str) and t["topic_label"].strip(),
                     f"{tctx} topic_label must be a non-empty string")
            _require(isinstance(t["note"], str) and t["note"].strip(),
                     f"{tctx} note must be a non-empty string (authored summary)")
            _require(not _is_worked_numeric(t["note"]),
                     f"{tctx} note matches worked-numeric pattern: {t['note'][:120]!r}")
            n_sent = _count_sentences(t["note"])
            _require(
                MIN_SENTENCES_PER_NOTE <= n_sent <= MAX_SENTENCES_PER_NOTE,
                f"{tctx} note has {n_sent} sentences, outside contract "
                f"[{MIN_SENTENCES_PER_NOTE}, {MAX_SENTENCES_PER_NOTE}]: "
                f"{t['note'][:120]!r}",
            )
            _require(isinstance(t["anchor_pdf_pp"], int)
                     and ch_start <= t["anchor_pdf_pp"] <= ch_end,
                     f"{tctx} anchor_pdf_pp {t['anchor_pdf_pp']!r} outside chapter range "
                     f"[{ch_start},{ch_end}]")
            excerpts = t["excerpts"]
            _require(isinstance(excerpts, list)
                     and MIN_EXCERPTS_PER_TOPIC <= len(excerpts) <= MAX_EXCERPTS_PER_TOPIC,
                     f"{tctx} excerpts count "
                     f"{len(excerpts) if isinstance(excerpts, list) else 'NaN'} "
                     f"outside [{MIN_EXCERPTS_PER_TOPIC}, {MAX_EXCERPTS_PER_TOPIC}]")
            for k_e, ex in enumerate(excerpts):
                ectx = f"{tctx} excerpt {k_e}"
                _require(isinstance(ex, dict), f"{ectx} must be a JSON object")
                for k in ("pdf_pp", "rec_text_index", "raw_text", "category"):
                    _require(k in ex, f"{ectx} missing key `{k}`")
                _require(isinstance(ex["pdf_pp"], int)
                         and ch_start <= ex["pdf_pp"] <= ch_end,
                         f"{ectx} pdf_pp {ex['pdf_pp']!r} outside chapter range "
                         f"[{ch_start},{ch_end}]")
                _require(isinstance(ex["rec_text_index"], int) and ex["rec_text_index"] >= 0,
                         f"{ectx} rec_text_index must be a non-negative int, got "
                         f"{ex['rec_text_index']!r}")
                _require(isinstance(ex["raw_text"], str) and ex["raw_text"] != "",
                         f"{ectx} raw_text must be a non-empty string")
                _require(ex["category"] in EXCERPT_CATEGORIES,
                         f"{ectx} category {ex['category']!r} not in "
                         f"{sorted(EXCERPT_CATEGORIES)!r}")
                _require(not _is_worked_numeric(ex["raw_text"]),
                         f"{ectx} matches worked-numeric pattern "
                         f"(Critical Rule 1 violation): {ex['raw_text']!r}")
    return chapters


def _verify_taxonomy_against_ledger(
    renderable: list[dict], taxonomy: list[dict],
) -> None:
    """Cross-check that taxonomy chapters agree with their paired
    ledger rows on chapter_title and pdf_pp (not just count and
    subcorpus, which the per-chapter loop already validates)."""
    for i, (row, tax) in enumerate(zip(renderable, taxonomy)):
        _require(tax["chapter_title"] == row["chapter"],
                 f"taxonomy chapter {i} chapter_title diverges from ledger: "
                 f"{tax['chapter_title']!r} vs {row['chapter']!r}")
        _require(tax["pdf_pp"] == row["pdf_pp"],
                 f"taxonomy chapter {i} pdf_pp diverges from ledger: "
                 f"{tax['pdf_pp']!r} vs {row['pdf_pp']!r}")
        _require(tax["intended_subcorpus"] == row["intended_subcorpus"],
                 f"taxonomy chapter {i} intended_subcorpus diverges from ledger: "
                 f"{tax['intended_subcorpus']!r} vs {row['intended_subcorpus']!r}")


def _verify_excerpt_verbatim(
    repo_root: Path, taxonomy_chapters: list[dict],
) -> None:
    """Defense-in-depth: load each excerpt's source OCR JSON and
    confirm the recorded `raw_text` matches `rec_texts[rec_text_index]`
    byte-for-byte. Surfaces taxonomy drift before rendering."""
    ocr_root = repo_root / OCR_DIR
    if not ocr_root.is_dir():
        raise BuildError(f"OCR dir not found at {ocr_root}")
    cache: dict[int, list[str]] = {}
    for ch_i, ch in enumerate(taxonomy_chapters):
        for t in ch["topics"]:
            for ex in t["excerpts"]:
                pp = int(ex["pdf_pp"])
                idx = int(ex["rec_text_index"])
                ocr_page_idx = pp - 1
                if ocr_page_idx not in cache:
                    p = ocr_root / f"CFA_note_2_{ocr_page_idx}_res.json"
                    if not p.is_file():
                        raise BuildError(
                            f"OCR JSON missing for p.{pp} (chapter {ch_i}): {p}"
                        )
                    try:
                        data = json.loads(p.read_text(encoding="utf-8"))
                    except json.JSONDecodeError as exc:
                        raise BuildError(
                            f"OCR JSON parse error for p.{pp}: {exc}"
                        ) from exc
                    cache[ocr_page_idx] = list(data.get("rec_texts", []))
                rec_texts = cache[ocr_page_idx]
                if idx < 0 or idx >= len(rec_texts):
                    raise BuildError(
                        f"rec_text_index {idx} out of range for p.{pp} "
                        f"(len={len(rec_texts)}, chapter {ch_i})"
                    )
                if rec_texts[idx] != ex["raw_text"]:
                    raise BuildError(
                        f"excerpt verbatim drift in chapter {ch_i} p.{pp}: "
                        f"taxonomy has {ex['raw_text']!r}, OCR has "
                        f"{rec_texts[idx]!r}"
                    )


def _guard_output_dir(repo_root: Path, output_dir: Path) -> None:
    """Refuse to write inside the full-card pipeline output directory.
    Case-insensitive comparison so the guard holds on case-folding
    filesystems (macOS HFS+, Windows NTFS default)."""
    try:
        rel = output_dir.resolve().relative_to(repo_root.resolve())
    except ValueError:
        return
    parts = tuple(p.lower() for p in rel.parts)
    if len(parts) >= 2 and parts[0] == ".claude" and parts[1] == "dist":
        raise BuildError(
            f"refusing to write the cheatsheet inside {FULL_DIST_DIR}/ "
            f"(reserved for build_html_cards.py output): {output_dir}"
        )


def _validate_chapter_against_row(
    row: dict, chapter: Chapter, position: int,
) -> None:
    """Reject same-count ledger reorder/drift by validating the
    semantic anchors before rendering."""
    if row["intended_subcorpus"] != chapter.expected_subcorpus:
        raise BuildError(
            f"chapter `{chapter.key}` (position {position}) expects subcorpus "
            f"{chapter.expected_subcorpus!r} but ledger row declares "
            f"{row['intended_subcorpus']!r}. The ledger may have been "
            f"reordered, or CHAPTERS may be out of sync."
        )
    basenames = {b.strip() for b in row["intended_card_basename"].split(";")}
    if chapter.anchor_basename not in basenames:
        raise BuildError(
            f"chapter `{chapter.key}` (position {position}) anchor basename "
            f"{chapter.anchor_basename!r} not present in ledger row's "
            f"intended_card_basename: {sorted(basenames)!r}."
        )
    n_bullets = len(chapter.bullets)
    if not (MIN_BULLETS_PER_CHAPTER <= n_bullets <= MAX_BULLETS_PER_CHAPTER):
        raise BuildError(
            f"chapter `{chapter.key}` has {n_bullets} bullets, "
            f"outside the contract range "
            f"[{MIN_BULLETS_PER_CHAPTER}, {MAX_BULLETS_PER_CHAPTER}]."
        )
    for i, b in enumerate(chapter.bullets):
        if _is_worked_numeric(b):
            raise BuildError(
                f"chapter `{chapter.key}` bullet {i} contains a worked-"
                f"numeric pattern (Critical Rule 1 violation): {b!r}"
            )
    if chapter.ascii and _is_worked_numeric(chapter.ascii):
        raise BuildError(
            f"chapter `{chapter.key}` ASCII diagram contains a worked-"
            f"numeric pattern (Critical Rule 1 violation)."
        )


def build(repo_root: Path, output_dir: Path) -> tuple[int, int]:
    ledger_path = repo_root / LEDGER_PATH
    if not ledger_path.is_file():
        raise BuildError(f"ledger not found at {ledger_path}")
    _guard_output_dir(repo_root, output_dir)

    all_rows = _parse_ledger(ledger_path.read_text(encoding="utf-8"))
    renderable = [r for r in all_rows if _is_renderable_row(r)]
    if len(renderable) != len(CHAPTERS):
        raise BuildError(
            f"ledger / CHAPTERS count mismatch: "
            f"{len(renderable)} renderable ledger rows vs "
            f"{len(CHAPTERS)} curated chapters. "
            f"Update CHAPTERS in scripts/kb/build_html_summary.py "
            f"or fix the ledger so they pair 1:1."
        )

    # Pre-pass: semantic anchor validation against the ledger.
    # Runs before any taxonomy / OCR I/O so the error message
    # surfaces the ledger / CHAPTERS drift first.
    for i, (row, chapter) in enumerate(zip(renderable, CHAPTERS)):
        _validate_chapter_against_row(row, chapter, position=i)

    taxonomy = _load_taxonomy(repo_root)
    if len(taxonomy) != len(CHAPTERS):
        raise BuildError(
            f"taxonomy / CHAPTERS count mismatch: "
            f"{len(taxonomy)} taxonomy chapters vs {len(CHAPTERS)} curated."
        )
    _verify_taxonomy_against_ledger(renderable, taxonomy)
    _verify_excerpt_verbatim(repo_root, taxonomy)

    chapter_blocks: list[str] = []
    manifest_rows: list[dict] = []
    toc_rows: list[tuple[dict, int]] = []
    for i, (row, chapter, tax) in enumerate(
        zip(renderable, CHAPTERS, taxonomy)
    ):
        chapter_number = i + 1
        toc_rows.append((row, chapter_number))
        chapter_blocks.append(_render_chapter(
            row, chapter, tax, chapter_number=chapter_number,
        ))
        manifest_rows.append({
            "chapter_key": chapter.key,
            "chapter": row["chapter"],
            "pdf_pp": row["pdf_pp"],
            "intended_subcorpus": row["intended_subcorpus"],
            "intended_card_basename": row["intended_card_basename"],
            "expected_subcorpus": chapter.expected_subcorpus,
            "anchor_basename": chapter.anchor_basename,
            "bullets": list(chapter.bullets),
            "has_ascii": chapter.ascii is not None,
            "ascii": chapter.ascii or "",
            "topics": tax["topics"],
            "worked_example_pages": tax["worked_example_pages"],
            "source_pdf": QUOTABLE_PDF,
        })

    output_dir.mkdir(parents=True, exist_ok=True)
    toc_html = _render_toc(toc_rows)
    n_topics = sum(len(m["topics"]) for m in manifest_rows)
    n_excerpts = sum(
        len(t["excerpts"]) for m in manifest_rows for t in m["topics"]
    )
    index_html = _render_index(
        toc_html,
        chapter_blocks,
        n_chapters=len(renderable),
        n_topics=n_topics,
        n_excerpts=n_excerpts,
    )
    (output_dir / "INDEX.html").write_text(index_html, encoding="utf-8")
    (output_dir / "summary_manifest.json").write_text(
        json.dumps(manifest_rows, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return len(renderable), len(chapter_blocks)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root", default=".",
        help="Repo root (default: cwd).",
    )
    parser.add_argument(
        "--output-dir", default=None,
        help=f"Output directory (default: <repo_root>/{DIST_SUMMARY_DIR}).",
    )
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    repo_root = Path(args.root).resolve()
    output_dir = (
        Path(args.output_dir).resolve()
        if args.output_dir
        else repo_root / DIST_SUMMARY_DIR
    )

    try:
        n_ledger, n_chapters = build(repo_root, output_dir)
    except BuildError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if not args.quiet:
        print(
            f"build_html_summary: paired {n_ledger} ledger rows with "
            f"{n_chapters} curated chapters → {output_dir}"
        )
        print(f"  INDEX:    {output_dir / 'INDEX.html'}")
        print(f"  MANIFEST: {output_dir / 'summary_manifest.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
