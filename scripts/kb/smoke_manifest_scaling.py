"""v15 FI-extension (post v11 AC-16 / v10 AC-10 / v8 AC-10 / v7 AC-10 / AC-83 / AC-66 / AC-33 / AC-49 carry-forward) manifest scaling smoke test.

Verifies the FTS5 manifest at the post-v15 vertical-closure card count
(>=248 cards after the 13 v15-imported FI cards landed in 06 on top of
the post-v14 235-card baseline) and exercises the query-kind contracts:

  - shared (legacy AC-33 / AC-49 carry-forward): any of the expected
    subcorpora must appear in hits. Pre-existing twelve-query set.
  - equity_required (AC-66 05-only terms): `05_equity` must appear in
    hits. Seven queries.
  - cross_vertical_05_required (AC-66 cross-vertical factor terms):
    `05_equity` must appear in hits; 09 may also appear; 09-only fails
    (because 05_equity is not in hits). Three queries.
  - fra_required (AC-83 03-only terms): `03_financial_reporting_analysis`
    must appear in hits. Eight queries.
  - cross_vertical_03_required (AC-83 cross-vertical bridge terms):
    `03_financial_reporting_analysis` must appear in hits; other
    subcorpora may also appear. Two queries.

Records the median-of-5 latency per query against the DEC-14 RESOLVED
thresholds (50 ms target / 200 ms hard investigation threshold).

Legacy shared-term queries (AC-33 / AC-49):

    duration               -> 06_fixed_income_and_credit
    delta                  -> 07_derivatives_and_volatility
    "credit spread"        -> 06 or 08
    volatility             -> 07 or 08
    convertible            -> 08_convertible_bonds
    "yield curve"          -> 06_fixed_income_and_credit
    CAPM                   -> 09_portfolio_management_and_asset_pricing
    "efficient frontier"   -> 09_portfolio_management_and_asset_pricing
    beta                   -> 07 or 09
    allocation             -> 09_portfolio_management_and_asset_pricing
    Sharpe                 -> 09_portfolio_management_and_asset_pricing
    "active risk"          -> 09_portfolio_management_and_asset_pricing

AC-66 05-only terms (must include 05_equity):

    equity                       -> 05_equity (required)
    valuation                    -> 05_equity (required)
    DCF                          -> 05_equity (required)
    multiples                    -> 05_equity (required)
    "dividend discount"          -> 05_equity (required)
    "implied cost of capital"    -> 05_equity (required)
    Damodaran                    -> 05_equity (required)

AC-66 cross-vertical factor terms (must include 05_equity; 09 allowed):

    "Fama-French"     -> 05_equity (required); 09 allowed; 09-only fails
    "value factor"    -> 05_equity (required); 09 allowed; 09-only fails
    "momentum factor" -> 05_equity (required); 09 allowed; 09-only fails

AC-83 03-only terms (must include 03_financial_reporting_analysis):

    accrual                  -> 03_financial_reporting_analysis (required)
    inventory                -> 03_financial_reporting_analysis (required)
    deferred tax             -> 03_financial_reporting_analysis (required)
    "cash flow statement"    -> 03_financial_reporting_analysis (required)
    "reporting quality"      -> 03_financial_reporting_analysis (required)
    Penman                   -> 03_financial_reporting_analysis (required)
    DuPont                   -> 03_financial_reporting_analysis (required)
    "earnings quality"       -> 03_financial_reporting_analysis (required)

AC-83 cross-vertical bridge terms (must include 03; other subcorpora allowed):

    IFRS              -> 03_financial_reporting_analysis (required); other allowed
    GAAP              -> 03_financial_reporting_analysis (required); other allowed

Each query runs 5 times; the median latency is reported. Multi-word terms
use phrase queries. The script exits 0 on success and 1 on any failure
(manifest missing, fewer than 231 cards, missing expected-subcorpus hit,
or median latency >= 200 ms).

Usage:
    python scripts/kb/smoke_manifest_scaling.py
    python scripts/kb/smoke_manifest_scaling.py --markdown   # emit STATUS.md table

The Markdown output mirrors the AC-66 STATUS.md scaling table format.
"""
from __future__ import annotations

import argparse
import platform
import sqlite3
import statistics
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = REPO_ROOT / ".claude" / "kb_manifest.sqlite"

LATENCY_TARGET_MS = 50
LATENCY_HARD_MS = 200
MIN_CARDS = 264

EQUITY_SUBCORPUS = "05_equity"
PM_SUBCORPUS = "09_portfolio_management_and_asset_pricing"
FRA_SUBCORPUS = "03_financial_reporting_analysis"
QM_SUBCORPUS = "01_quantitative_methods"
ETHICS_SUBCORPUS = "17_cross_cutting"
ECONOMICS_SUBCORPUS = "02_economics"
CB_SUBCORPUS = "08_convertible_bonds"
RISK_SUBCORPUS = "11_risk_management"

# QUERY_SPEC entries are (label, fts_query, kind, expected_subcorpora).
# Kinds:
#   shared                       -> legacy AC-33 / AC-49 contract:
#                                   any of expected_subcorpora must appear in hits.
#   equity_required              -> AC-66 05-only contract:
#                                   `05_equity` must appear in hits.
#   cross_vertical_05_required   -> AC-66 cross-vertical factor contract:
#                                   `05_equity` must appear in hits;
#                                   09 may also appear; 09-only fails.
#   fra_required                 -> AC-83 03-only contract:
#                                   `03_financial_reporting_analysis` must appear in hits.
#   cross_vertical_03_required   -> AC-83 cross-vertical bridge contract:
#                                   `03_financial_reporting_analysis` must appear in hits;
#                                   other subcorpora may also appear.
QUERY_SPEC = [
    # AC-33 / AC-49 legacy shared-term queries (carry-forward).
    ("duration", "duration", "shared", {"06_fixed_income_and_credit"}),
    ("delta", "delta", "shared", {"07_derivatives_and_volatility"}),
    (
        "credit spread",
        '"credit spread"',
        "shared",
        {"06_fixed_income_and_credit", "08_convertible_bonds"},
    ),
    (
        "volatility",
        "volatility",
        "shared",
        {"07_derivatives_and_volatility", "08_convertible_bonds"},
    ),
    ("convertible", "convertible", "shared", {"08_convertible_bonds"}),
    ("yield curve", '"yield curve"', "shared", {"06_fixed_income_and_credit"}),
    ("CAPM", "CAPM", "shared", {PM_SUBCORPUS}),
    ("efficient frontier", '"efficient frontier"', "shared", {PM_SUBCORPUS}),
    (
        "beta",
        "beta",
        "shared",
        {"07_derivatives_and_volatility", PM_SUBCORPUS},
    ),
    ("allocation", "allocation", "shared", {PM_SUBCORPUS}),
    ("Sharpe", "Sharpe", "shared", {PM_SUBCORPUS}),
    ("active risk", '"active risk"', "shared", {PM_SUBCORPUS}),
    # AC-66 05-only required terms.
    ("equity", "equity", "equity_required", {EQUITY_SUBCORPUS}),
    ("valuation", "valuation", "equity_required", {EQUITY_SUBCORPUS}),
    ("DCF", "DCF", "equity_required", {EQUITY_SUBCORPUS}),
    ("multiples", "multiples", "equity_required", {EQUITY_SUBCORPUS}),
    ("dividend discount", '"dividend discount"', "equity_required", {EQUITY_SUBCORPUS}),
    (
        "implied cost of capital",
        '"implied cost of capital"',
        "equity_required",
        {EQUITY_SUBCORPUS},
    ),
    ("Damodaran", "Damodaran", "equity_required", {EQUITY_SUBCORPUS}),
    # AC-66 cross-vertical factor terms (05 required, 09 allowed; 09-only fails).
    (
        "Fama-French",
        '"Fama-French"',
        "cross_vertical_05_required",
        {EQUITY_SUBCORPUS},
    ),
    (
        "value factor",
        '"value factor"',
        "cross_vertical_05_required",
        {EQUITY_SUBCORPUS},
    ),
    (
        "momentum factor",
        '"momentum factor"',
        "cross_vertical_05_required",
        {EQUITY_SUBCORPUS},
    ),
    # AC-83 03-only required terms (FRA vertical anchor coverage).
    ("accrual", "accrual", "fra_required", {FRA_SUBCORPUS}),
    ("inventory", "inventory", "fra_required", {FRA_SUBCORPUS}),
    ("deferred tax", "deferred AND tax", "fra_required", {FRA_SUBCORPUS}),
    (
        "cash flow statement",
        '"cash flow statement"',
        "fra_required",
        {FRA_SUBCORPUS},
    ),
    (
        "reporting quality",
        '"reporting quality"',
        "fra_required",
        {FRA_SUBCORPUS},
    ),
    ("Penman", "Penman", "fra_required", {FRA_SUBCORPUS}),
    ("DuPont", "DuPont", "fra_required", {FRA_SUBCORPUS}),
    (
        "earnings quality",
        '"earnings quality"',
        "fra_required",
        {FRA_SUBCORPUS},
    ),
    # AC-83 cross-vertical bridge terms (03 required; other subcorpora allowed).
    ("IFRS", "IFRS", "cross_vertical_03_required", {FRA_SUBCORPUS}),
    ("GAAP", "GAAP", "cross_vertical_03_required", {FRA_SUBCORPUS}),
    # v7 AC-10 01-only required terms (QM vertical anchor coverage).
    # All eight predicates are FTS5-tokenization-validated and return at
    # least one `01_quantitative_methods` hit against the indexed metadata
    # fields (title, use_when, headings, los, etc.). The `R²` symbol does
    # not tokenize under FTS5 default unicode61, so `adjusted R2` is NOT
    # used; the equivalent indexed phrase is `goodness of fit` (in the
    # qm-goodness-of-fit card's heading / use_when). Likewise the
    # hyphenated `autocorrelation-decay` primitive name does not surface
    # `autocorrelation` as a bare token in indexed fields; `stationarity`
    # and `ARCH` cover the time-series-diagnostics surface instead.
    (
        "multiple regression",
        '"multiple regression"',
        "qm_required",
        {QM_SUBCORPUS},
    ),
    ("ANOVA", "ANOVA", "qm_required", {QM_SUBCORPUS}),
    (
        "heteroskedasticity",
        "heteroskedasticity",
        "qm_required",
        {QM_SUBCORPUS},
    ),
    (
        "influence leverage",
        "influence AND leverage",
        "qm_required",
        {QM_SUBCORPUS},
    ),
    (
        "model selection",
        '"model selection"',
        "qm_required",
        {QM_SUBCORPUS},
    ),
    ("stationarity", "stationarity", "qm_required", {QM_SUBCORPUS}),
    ("LASSO", "LASSO", "qm_required", {QM_SUBCORPUS}),
    (
        "principal components",
        '"principal components"',
        "qm_required",
        {QM_SUBCORPUS},
    ),
    # v8 AC-10 17-only required terms (Ethics vertical anchor coverage).
    # All 13 predicates are FTS5-tokenization-validated and return at
    # least one `17_cross_cutting` hit against the indexed metadata
    # fields (title, use_when, headings, etc.). The Standards I-VII
    # cluster names are covered by `ethics`, `standards`, `loyalty`,
    # `fiduciary` (III.A surface), `materiality` and `nonpublic` (II.A
    # surface), `confidentiality` (III.E surface), `suitability` (III.C
    # surface), `misrepresentation` (I.C surface), `fair dealing` (III.B
    # surface), `GIPS` (R59), `conflict` (VI surface), `integrity`
    # (Code principle 5; II surface).
    ("ethics", "ethics", "ethics_required", {ETHICS_SUBCORPUS}),
    ("standards", "standards", "ethics_required", {ETHICS_SUBCORPUS}),
    ("fiduciary", "fiduciary", "ethics_required", {ETHICS_SUBCORPUS}),
    ("GIPS", "GIPS", "ethics_required", {ETHICS_SUBCORPUS}),
    ("conflict", "conflict", "ethics_required", {ETHICS_SUBCORPUS}),
    ("materiality", "materiality", "ethics_required", {ETHICS_SUBCORPUS}),
    ("loyalty", "loyalty", "ethics_required", {ETHICS_SUBCORPUS}),
    ("integrity", "integrity", "ethics_required", {ETHICS_SUBCORPUS}),
    (
        "confidentiality",
        "confidentiality",
        "ethics_required",
        {ETHICS_SUBCORPUS},
    ),
    ("suitability", "suitability", "ethics_required", {ETHICS_SUBCORPUS}),
    (
        "misrepresentation",
        "misrepresentation",
        "ethics_required",
        {ETHICS_SUBCORPUS},
    ),
    ("nonpublic", "nonpublic", "ethics_required", {ETHICS_SUBCORPUS}),
    (
        "fair dealing",
        '"fair dealing"',
        "ethics_required",
        {ETHICS_SUBCORPUS},
    ),
    # v10 AC-10 02-only required terms (Economics vertical anchor coverage).
    # All 10 predicates are FTS5-tokenization-validated and return at
    # least one `02_economics` hit against the indexed metadata fields
    # (title, use_when, headings, los, etc.). These cover the canonical
    # CFA L1 R8-R14 plus the Romer-anchored macro foundations.
    ("elasticity", "elasticity", "economics_required", {ECONOMICS_SUBCORPUS}),
    (
        "aggregate demand",
        '"aggregate demand"',
        "economics_required",
        {ECONOMICS_SUBCORPUS},
    ),
    (
        "aggregate supply",
        '"aggregate supply"',
        "economics_required",
        {ECONOMICS_SUBCORPUS},
    ),
    (
        "monetary policy",
        '"monetary policy"',
        "economics_required",
        {ECONOMICS_SUBCORPUS},
    ),
    (
        "fiscal policy",
        '"fiscal policy"',
        "economics_required",
        {ECONOMICS_SUBCORPUS},
    ),
    (
        "exchange rate",
        '"exchange rate"',
        "economics_required",
        {ECONOMICS_SUBCORPUS},
    ),
    ("Solow", "Solow", "economics_required", {ECONOMICS_SUBCORPUS}),
    ("Phillips", "Phillips", "economics_required", {ECONOMICS_SUBCORPUS}),
    (
        "business cycle",
        '"business cycle"',
        "economics_required",
        {ECONOMICS_SUBCORPUS},
    ),
    (
        "comparative advantage",
        '"comparative advantage"',
        "economics_required",
        {ECONOMICS_SUBCORPUS},
    ),
    # v11 AC-16 11-required terms (Risk Management vertical anchor coverage).
    # All 10 predicates are FTS5-tokenization-validated and return at
    # least one `11_risk_management` hit against the indexed metadata
    # fields (title, use_when, headings, los, etc.). These cover the
    # canonical McNeil-Frey-Embrechts QRM 2015 + CFA L1 Vol.6 + notes
    # Ch.11 surface across the 4 topical chapters (Foundations / Market
    # Risk / Credit Risk / Operational Risk).
    ("VaR", "VaR", "risk_required", {RISK_SUBCORPUS}),
    (
        "expected shortfall",
        '"expected shortfall"',
        "risk_required",
        {RISK_SUBCORPUS},
    ),
    ("backtesting", "backtesting", "risk_required", {RISK_SUBCORPUS}),
    (
        "coherent risk",
        '"coherent risk"',
        "risk_required",
        {RISK_SUBCORPUS},
    ),
    (
        "stress test",
        '"stress test"',
        "risk_required",
        {RISK_SUBCORPUS},
    ),
    (
        "scenario analysis",
        '"scenario analysis"',
        "risk_required",
        {RISK_SUBCORPUS},
    ),
    (
        "hazard rate",
        '"hazard rate"',
        "risk_required",
        {RISK_SUBCORPUS},
    ),
    (
        "default probability",
        '"default probability"',
        "risk_required",
        {RISK_SUBCORPUS},
    ),
    (
        "value-added",
        '"value-added"',
        "risk_required",
        {RISK_SUBCORPUS},
    ),
    (
        "active return",
        '"active return"',
        "risk_required",
        {RISK_SUBCORPUS},
    ),
    # v13a-CB Chinese-CB required terms (Convertible Bonds vertical
    # post-v13a coverage). All 8 predicates are FTS5-tokenization-
    # validated and return at least one `08_convertible_bonds` hit
    # against the indexed metadata fields. These cover the 10 v13a-
    # authored Chinese-CB cards across regulatory mechanics, distressed
    # workouts, default cohort attribution, game-theoretic clauses,
    # exchange trading rules, and HKEX offshore comparison.
    ("convertible bonds", '"convertible bonds"', "cb_required", {CB_SUBCORPUS}),
    ("CSRC", "CSRC", "cb_required", {CB_SUBCORPUS}),
    ("HKEX", "HKEX", "cb_required", {CB_SUBCORPUS}),
    ("Lianhe", "Lianhe", "cb_required", {CB_SUBCORPUS}),
    ("NAFMII", "NAFMII", "cb_required", {CB_SUBCORPUS}),
    ("Zhang", "Zhang", "cb_required", {CB_SUBCORPUS}),
    ("SZSE", "SZSE", "cb_required", {CB_SUBCORPUS}),
    ("offshore", "offshore", "cb_required", {CB_SUBCORPUS}),
    # v17 sibling-merge Section B Chinese-CB strategy vocabulary. All 6
    # predicates are English-token AND-queries FTS5-tokenization-validated
    # against the 6 newly imported strategy cards. Chinese-token / mixed-
    # CJK predicates are explicitly avoided per the resolved closure-
    # evidence discipline (FTS5 tokenization on mixed-script terms is
    # brittle; English-token AND-queries pair stably with the per-card
    # English Use-when + heading content).
    (
        "three AND line AND duplex",
        "three AND line AND duplex",
        "cb_china_strategy_required",
        {CB_SUBCORPUS},
    ),
    (
        "double AND low",
        "double AND low",
        "cb_china_strategy_required",
        {CB_SUBCORPUS},
    ),
    (
        "downward AND revision",
        "downward AND revision",
        "cb_china_strategy_required",
        {CB_SUBCORPUS},
    ),
    (
        "forced AND redemption",
        "forced AND redemption",
        "cb_china_strategy_required",
        {CB_SUBCORPUS},
    ),
    (
        "basket AND diversification",
        "basket AND diversification",
        "cb_china_strategy_required",
        {CB_SUBCORPUS},
    ),
    (
        "exchangeable AND bond",
        "exchangeable AND bond",
        "cb_china_strategy_required",
        {CB_SUBCORPUS},
    ),
    # v15 FI-extension 06-required terms (Fixed Income vertical post-v15
    # coverage). All 12 predicates are FTS5-tokenization-validated and
    # return at least one `06_fixed_income_and_credit` hit against the
    # indexed metadata fields. These cover the 13 v15-imported cards
    # across the Tuckman cash-bond practitioner cluster (on-the-run,
    # swap-spreads, repo, Treasury futures, butterfly, factor models,
    # binomial trees, arbitrage-free valuation) and the Davidson+Levin
    # MBS specialty cluster (prepayment, burnout, OAS, CMO, MBS-duration).
    ("MBS", "MBS", "fixed_income_required", {"06_fixed_income_and_credit"}),
    ("OAS", "OAS", "fixed_income_required", {"06_fixed_income_and_credit"}),
    ("prepayment", "prepayment", "fixed_income_required", {"06_fixed_income_and_credit"}),
    ("CMO", "CMO", "fixed_income_required", {"06_fixed_income_and_credit"}),
    ("burnout", "burnout", "fixed_income_required", {"06_fixed_income_and_credit"}),
    (
        "swap spread",
        '"swap spread"',
        "fixed_income_required",
        {"06_fixed_income_and_credit"},
    ),
    ("repo", "repo", "fixed_income_required", {"06_fixed_income_and_credit"}),
    ("butterfly", "butterfly", "fixed_income_required", {"06_fixed_income_and_credit"}),
    (
        "Treasury futures",
        '"Treasury futures"',
        "fixed_income_required",
        {"06_fixed_income_and_credit"},
    ),
    ("PCA", "PCA", "fixed_income_required", {"06_fixed_income_and_credit"}),
    (
        "arbitrage-free",
        '"arbitrage-free"',
        "fixed_income_required",
        {"06_fixed_income_and_credit"},
    ),
    (
        "implied repo",
        '"implied repo"',
        "fixed_income_required",
        {"06_fixed_income_and_credit"},
    ),
    (
        "compound financial instrument",
        "compound AND financial AND instrument",
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
    (
        "liability component",
        '"liability component"',
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
    (
        "equity component",
        '"equity component"',
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
    (
        "effective interest",
        '"effective interest"',
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
    (
        "IAS 32",
        '"IAS 32"',
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
    (
        "convertible bond",
        '"convertible bond"',
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
    (
        "induced conversion",
        "induced AND conversion",
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
    (
        "extinguishment",
        "extinguishment",
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
    (
        "embedded derivative",
        '"embedded derivative"',
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
    (
        "bifurcation",
        "bifurcation",
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
    (
        "disclosure",
        "disclosure",
        "fra_compound_required",
        {FRA_SUBCORPUS},
    ),
]


def _expected_hit(kind: str, hit_subcorpora: set[str], expected_subcorpora: set[str]) -> bool:
    """Per-query-kind expected-hit predicate.

    - shared: legacy AC-33 / AC-49 contract; any of expected in hits.
    - equity_required: AC-66 05-only; `05_equity` must be in hits.
    - cross_vertical_05_required: AC-66 cross-vertical; `05_equity` must
      be in hits (09-only fails because 05 is not in hits; 05+09 both is
      correct; 05-only is correct).
    - fra_required: AC-83 03-only; `03_financial_reporting_analysis` must
      be in hits.
    - cross_vertical_03_required: AC-83 cross-vertical bridge;
      `03_financial_reporting_analysis` must be in hits; other subcorpora
      may also appear in the same hit row.
    """
    if kind == "shared":
        return bool(hit_subcorpora & expected_subcorpora)
    if kind in ("equity_required", "cross_vertical_05_required"):
        return EQUITY_SUBCORPUS in hit_subcorpora
    if kind in ("fra_required", "cross_vertical_03_required"):
        return FRA_SUBCORPUS in hit_subcorpora
    if kind == "qm_required":
        return QM_SUBCORPUS in hit_subcorpora
    if kind == "ethics_required":
        return ETHICS_SUBCORPUS in hit_subcorpora
    if kind == "economics_required":
        return ECONOMICS_SUBCORPUS in hit_subcorpora
    if kind == "risk_required":
        return RISK_SUBCORPUS in hit_subcorpora
    if kind == "cb_required":
        return CB_SUBCORPUS in hit_subcorpora
    if kind == "cb_china_strategy_required":
        return CB_SUBCORPUS in hit_subcorpora
    if kind == "fixed_income_required":
        return "06_fixed_income_and_credit" in hit_subcorpora
    if kind == "fra_compound_required":
        return FRA_SUBCORPUS in hit_subcorpora
    raise ValueError(f"Unknown query kind: {kind!r}")


def _connect_manifest() -> sqlite3.Connection:
    if not MANIFEST_PATH.exists():
        print(f"ERROR: manifest not found at {MANIFEST_PATH}", file=sys.stderr)
        print(
            "       run `python scripts/kb/build_manifest.py --quiet --retraction-check` first",
            file=sys.stderr,
        )
        sys.exit(1)
    return sqlite3.connect(MANIFEST_PATH)


def _count_cards(conn: sqlite3.Connection) -> int:
    return conn.execute("SELECT count(*) FROM cards WHERE is_index = 0").fetchone()[0]


def _run_query(conn: sqlite3.Connection, fts_query: str) -> tuple[list[tuple[str, str]], float]:
    sql = (
        "SELECT cards.subcorpus, cards.path "
        "FROM cards_fts "
        "JOIN cards ON cards.rowid = cards_fts.rowid "
        "WHERE cards_fts MATCH ? "
        "  AND cards.is_index = 0 "
        "ORDER BY cards.path"
    )
    start = time.perf_counter()
    rows = conn.execute(sql, (fts_query,)).fetchall()
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    return rows, elapsed_ms


def _distribution(rows: list[tuple[str, str]]) -> dict[str, int]:
    dist: dict[str, int] = {}
    for sub, _ in rows:
        dist[sub] = dist.get(sub, 0) + 1
    return dist


def _format_distribution(dist: dict[str, int]) -> str:
    if not dist:
        return "(no hits)"
    return ", ".join(f"{sub}: {count}" for sub, count in sorted(dist.items()))


def _hardware_context() -> dict[str, str]:
    cpu_model = platform.processor() or platform.machine() or "unknown"
    try:
        with open("/proc/cpuinfo", "r") as fh:
            for line in fh:
                if line.startswith("model name"):
                    cpu_model = line.split(":", 1)[1].strip()
                    break
    except OSError:
        pass
    return {
        "cpu": cpu_model,
        "python": sys.version.split()[0],
        "sqlite": sqlite3.sqlite_version,
        "platform": platform.platform(),
    }


def _manifest_size_bytes() -> int:
    return MANIFEST_PATH.stat().st_size


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--markdown", action="store_true", help="emit STATUS.md scaling table")
    parser.add_argument("--runs", type=int, default=5, help="timed runs per query (default: 5)")
    args = parser.parse_args()

    conn = _connect_manifest()

    card_count = _count_cards(conn)
    if card_count < MIN_CARDS:
        print(
            f"ERROR: manifest has {card_count} non-index cards; v11 AC-16 requires >= {MIN_CARDS}",
            file=sys.stderr,
        )
        return 1

    hw = _hardware_context()
    manifest_size = _manifest_size_bytes()

    results: list[dict] = []
    for label, fts_query, kind, expected_subcorpora in QUERY_SPEC:
        latencies: list[float] = []
        rows: list[tuple[str, str]] = []
        for _ in range(args.runs):
            rows, elapsed_ms = _run_query(conn, fts_query)
            latencies.append(elapsed_ms)
        median_ms = statistics.median(latencies)
        max_ms = max(latencies)
        dist = _distribution(rows)
        hit_subcorpora = set(dist.keys())
        expected_hit = _expected_hit(kind, hit_subcorpora, expected_subcorpora)
        results.append(
            {
                "label": label,
                "fts_query": fts_query,
                "kind": kind,
                "expected": sorted(expected_subcorpora),
                "hit_subcorpora": sorted(hit_subcorpora),
                "expected_hit": expected_hit,
                "total_hits": len(rows),
                "distribution": dist,
                "median_ms": median_ms,
                "max_ms": max_ms,
                "all_ms": latencies,
            }
        )

    conn.close()

    failures: list[str] = []
    for r in results:
        if not r["expected_hit"]:
            if r["kind"] == "shared":
                failures.append(
                    f"{r['label']!r}: expected one of {r['expected']} in hits; got {r['hit_subcorpora']}"
                )
            elif r["kind"] == "equity_required":
                failures.append(
                    f"{r['label']!r}: AC-66 05-only contract requires {EQUITY_SUBCORPUS!r} in hits; got {r['hit_subcorpora']}"
                )
            elif r["kind"] == "cross_vertical_05_required":
                failures.append(
                    f"{r['label']!r}: AC-66 cross-vertical contract requires {EQUITY_SUBCORPUS!r} in hits "
                    f"(09 allowed but 09-only fails); got {r['hit_subcorpora']}"
                )
            elif r["kind"] == "fra_required":
                failures.append(
                    f"{r['label']!r}: AC-83 03-only contract requires {FRA_SUBCORPUS!r} in hits; got {r['hit_subcorpora']}"
                )
            elif r["kind"] == "cross_vertical_03_required":
                failures.append(
                    f"{r['label']!r}: AC-83 cross-vertical bridge contract requires {FRA_SUBCORPUS!r} in hits "
                    f"(other subcorpora allowed); got {r['hit_subcorpora']}"
                )
            elif r["kind"] == "qm_required":
                failures.append(
                    f"{r['label']!r}: v7 AC-10 01-only contract requires {QM_SUBCORPUS!r} in hits; got {r['hit_subcorpora']}"
                )
            elif r["kind"] == "ethics_required":
                failures.append(
                    f"{r['label']!r}: v8 AC-10 17-only contract requires {ETHICS_SUBCORPUS!r} in hits; got {r['hit_subcorpora']}"
                )
            elif r["kind"] == "economics_required":
                failures.append(
                    f"{r['label']!r}: v10 AC-10 02-only contract requires {ECONOMICS_SUBCORPUS!r} in hits; got {r['hit_subcorpora']}"
                )
            elif r["kind"] == "risk_required":
                failures.append(
                    f"{r['label']!r}: v11 AC-16 11-only contract requires {RISK_SUBCORPUS!r} in hits; got {r['hit_subcorpora']}"
                )
            elif r["kind"] == "fixed_income_required":
                failures.append(
                    f"{r['label']!r}: v15 FI-extension 06-only contract requires '06_fixed_income_and_credit' in hits; got {r['hit_subcorpora']}"
                )
            else:
                failures.append(
                    f"{r['label']!r}: unhandled query kind {r['kind']!r} failed expected-hit check; got {r['hit_subcorpora']}"
                )
        if r["median_ms"] >= LATENCY_HARD_MS:
            failures.append(
                f"{r['label']!r}: median latency {r['median_ms']:.2f} ms exceeds hard threshold {LATENCY_HARD_MS} ms"
            )

    if args.markdown:
        _emit_markdown_table(results, hw, card_count, manifest_size)
    else:
        _emit_text_report(results, hw, card_count, manifest_size, failures)

    if failures:
        return 1
    return 0


def _emit_text_report(
    results: list[dict],
    hw: dict[str, str],
    card_count: int,
    manifest_size: int,
    failures: list[str],
) -> None:
    print("v11 AC-16 manifest scaling smoke test (carries v10 AC-10 / v8 AC-10 / v7 AC-10 / AC-83 / AC-66 / AC-33 / AC-49)")
    print(f"  manifest path : {MANIFEST_PATH}")
    print(f"  card count    : {card_count} non-index cards")
    print(f"  manifest size : {manifest_size / 1024:.1f} KB")
    print(f"  cpu           : {hw['cpu']}")
    print(f"  python        : {hw['python']}")
    print(f"  sqlite        : {hw['sqlite']}")
    print(f"  platform      : {hw['platform']}")
    print()
    print(
        f"  thresholds    : {LATENCY_TARGET_MS} ms target / {LATENCY_HARD_MS} ms hard "
        f"investigation (DEC-14 RESOLVED)"
    )
    print()
    print(
        "  query             | expected subcorpus     | hit subcorpora             "
        "| total | median ms |  max ms"
    )
    print(
        "  ------------------+------------------------+----------------------------"
        "+-------+-----------+--------"
    )
    for r in results:
        expected_label = ",".join(s.split("_")[0] for s in r["expected"])
        hit_label = _format_distribution(r["distribution"])
        flag = " " if r["expected_hit"] else "!"
        print(
            f"  {flag} {r['label']:<22} | {expected_label:<22} | {hit_label:<26} "
            f"| {r['total_hits']:>5} | {r['median_ms']:>9.2f} | {r['max_ms']:>6.2f}"
        )

    print()
    if failures:
        print("FAIL")
        for f in failures:
            print(f"  - {f}")
    else:
        print("PASS")


def _emit_markdown_table(
    results: list[dict],
    hw: dict[str, str],
    card_count: int,
    manifest_size: int,
) -> None:
    print("### v11 AC-16 — Manifest scaling smoke test (carries v10 AC-10 / v8 AC-10 / v7 AC-10 / AC-83 / AC-66 / AC-33 / AC-49)")
    print()
    print(
        "Latency semantics (DEC-14 RESOLVED): "
        f"{LATENCY_TARGET_MS} ms median per query is the target; "
        f"{LATENCY_HARD_MS} ms median per query is the hard investigation threshold."
    )
    print()
    print(f"- Card count : {card_count} non-index cards")
    print(f"- Manifest size : {manifest_size / 1024:.1f} KB at `.claude/kb_manifest.sqlite`")
    print(f"- CPU : {hw['cpu']}")
    print(f"- Python : {hw['python']}")
    print(f"- SQLite : {hw['sqlite']}")
    print(f"- Platform : {hw['platform']}")
    print()
    print(
        "| query | expected subcorpus | hit subcorpora (count) | total | "
        "median-of-N ms | max-of-N ms |"
    )
    print(
        "|-------|---------------------|------------------------|-------|"
        "----------------|-------------|"
    )
    for r in results:
        expected_label = ", ".join(s.split("_")[0] for s in r["expected"])
        hit_label = _format_distribution(r["distribution"])
        print(
            f"| `{r['label']}` | {expected_label} | {hit_label} | "
            f"{r['total_hits']} | {r['median_ms']:.2f} | {r['max_ms']:.2f} |"
        )


if __name__ == "__main__":
    sys.exit(main())
