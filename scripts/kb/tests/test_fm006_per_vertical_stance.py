"""Dedicated per-vertical FM006 fixtures for 06/07/08 closed-vertical stance
vocabularies.

Each fixture builds a minimal repo with a single synthetic card in a target
subcorpus directory, runs the linter, and asserts that the per-subcorpus
FM006 branch admits or rejects the stance as required. The covered cases:

- Admission of each per-06/07/08 admissible stance (positive paths).
- Rejection of legacy `{theoretical, practitioner, mixed}` (negative paths).
- Rejection of cross-subcorpus stances (e.g., `primary-cochrane` on a 06
  card, `primary-damodaran` on an 08 card).
- `supporting-only` admission with a per-subcorpus admissible primary.
- `supporting-only` rejection with an out-of-subcorpus primary.
- Stance / primary-source mismatch rejection (e.g., `primary-hull` with
  a Lando primary).

Counts: 10 fixtures for 06, 7 for 07, 9 for 08, plus 4 cross-vertical
sanity checks = 30 fixtures originally. v10 plan AC-1 adds 12 per-02
fixtures (4 positive admission + 8 negative rejection) totaling 42.
v11 adds 13 per-11 fixtures, v12 adds 16 per-10, v7+ CB-arb adds 18 per-01,
and v15 FI-extension adds 12 paired per-06 fixtures (2 positive admit +
6 coupling-mismatch + 4 cross-vertical rejection) for the new
{primary-tuckman, primary-davidson-levin} stances.
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
LINTER = REPO_ROOT / "scripts" / "kb" / "lint_cards.py"


# Substring identities for SUBCORPUS_*_PRIMARIES (mirroring lint_cards.py constants).
HULL_PATH = "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf"
LANDO_PATH = "Convertible_Bonds/classic_pricing_books_english/Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf"
BRIGO_PATH = "06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf"
CREPEY_PATH = "06_Fixed_Income_and_Credit/Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf"
GLASSERMAN_PATH = "Convertible_Bonds/classic_pricing_books_english/Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf"
CALAMOS_PATH = "Convertible_Bonds/classic_books_CB_english/Calamos_2003_Convertible_Arbitrage.pdf"
DESPIEGELEER_PATH = "Convertible_Bonds/classic_books_CB_english/DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf"
ANDUQUAN_PATH = "Convertible_Bonds/targeted_books_Chinese/安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf"
ANDUQUAN_3ED_PATH = "Convertible_Bonds/targeted_books_Chinese/可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
TAO_TAO_HAI_PATH = "Convertible_Bonds/targeted_books_Chinese/饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、操作流程、交易策略、实.pdf"
DAMODARAN_PATH = "05_Equity/Damodaran_Investment_Valuation_4ed.pdf"
CFA_COMBINED_PATH = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
MWG_PATH = "02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf"
ROMER_PATH = "02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf"
PENMAN_PATH = "03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
KIESO_PATH = "03_Financial_Reporting_Analysis/Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf"
HKAS32_PATH = "03_Financial_Reporting_Analysis/HKICPA_HKAS_32_Financial_Instruments_Presentation_2022.pdf"
HKFRS9_PATH = "03_Financial_Reporting_Analysis/HKICPA_HKFRS_9_Financial_Instruments_2024.pdf"
HKFRS7_PATH = "03_Financial_Reporting_Analysis/HKICPA_HKFRS_7_Financial_Instruments_Disclosures_2018.pdf"
COCHRANE_PATH = "09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf"
PEDERSEN_PATH = "09_Portfolio_Management_and_Asset_Pricing/Pedersen_2015_Efficiently_Inefficient.pdf"
MCNEIL_PATH = "11_Risk_Management/McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf"
SHLEIFER_PATH = "10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf"
GENNAIOLI_SHLEIFER_PATH = "10_Behavioral_Finance/Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf"
CFA_NOTES_PATH = "notes/CFA_note_2.ocr.pdf"

# v7+ CB-arb extension per-01 v7+ extension fixture paths (mirror the
# lint_cards.py / build_manifest.py constants). Each path corresponds to
# a GOOD-rated PDF registered in the source-matrix registration step and admitted by the per-01
# 7-value v7+ FM006 vocabulary per the canonical CB-focus stance vocabulary.
ESL_PATH = "01_Quantitative_Methods/ESLII_print12_toc.pdf"
TSAY_TSA_PATH = "01_Quantitative_Methods/Analysis of Financial Time Series.pdf"
TSAY_MULTIVARIATE_PATH = (
    "01_Quantitative_Methods/Multivariate Time Series Analysis "
    "(Ruey S. Tsay) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
)
WOOLDRIDGE_INTRO_PATH = (
    "01_Quantitative_Methods/Introductory Econometrics A Modern Approach, 8e "
    "(Jeffrey M. Wooldridge) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
)
GREENE_PATH = (
    "01_Quantitative_Methods/William H. Greene - Econometric Analysis "
    "Global Edition (2019, Pearson-prentice Hall) - libgen.li.pdf"
)
ISLP_PATH = "01_Quantitative_Methods/ISLP_website.pdf"

# v15 FI-extension per-06 stance fixtures: Tuckman 3e (practitioner anchor) and
# Davidson-Levin 2014 (mortgage-valuation specialty anchor). Mirror the path
# string used by `_lint_fm006_dispatch._STANCE_PDF_SINGLE` so byte-identical
# coupling holds (this is the same invariant enforced by the source-matrix
# cross-check elsewhere).
TUCKMAN_PATH = (
    "06_Fixed_Income_and_Credit/"
    "Wiley Finance  Fixed Income Securities  Tools for Todays Markets "
    "(University Edition) (3rd Edition) (Tuckman, Bruce(Author)) "
    "(z-library.sk, 1lib.sk, z-lib.sk).pdf"
)
DAVIDSON_LEVIN_PATH = (
    "06_Fixed_Income_and_Credit/"
    "[Financial Management Association Survey and Synthesis] "
    "Andrew Davidson, Alexander Levin - Mortgage Valuation Models_ "
    "Embedded Options, Risk, and Uncertainty "
    "(2014, Oxford University Press) - libgen.li.pdf"
)


def _run_linter(tmp_root: Path, card_relpath: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(LINTER), "--root", str(tmp_root), str(tmp_root / card_relpath)],
        check=False, capture_output=True, text=True, encoding="utf-8",
    )
    return proc.returncode, proc.stdout + proc.stderr


def _build_card(
    tmp_root: Path,
    sub_name: str,
    card_prefix: str,
    primary_path: str,
    stance: str,
    cfa_rel: str = "extension",
    primary_span: str = "pp.1-2",
) -> str:
    """Build a minimal synthetic card under the target subcorpus dir.

    Returns the card's relative path under `tmp_root`.
    """
    sub_dir = tmp_root / ".claude" / "knowledge" / sub_name
    sub_dir.mkdir(parents=True, exist_ok=True)
    src_dir = tmp_root / Path(primary_path).parent
    src_dir.mkdir(parents=True, exist_ok=True)
    body = b"%PDF-1.4 fm006-fixture"
    sha = hashlib.sha256(body).hexdigest()
    (tmp_root / primary_path).write_bytes(body)
    (tmp_root / "_corpus_planning").mkdir(parents=True, exist_ok=True)
    (tmp_root / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
        # matrix
        | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
        |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
        | `{primary_path}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 06, 07, 08 |
        """).strip(), encoding="utf-8")
    primary_field = f"{primary_path} {primary_span}" if "Vol." not in primary_span else f"{primary_path} {primary_span}"
    card_text = textwrap.dedent(f"""
        ---
        Use when: fixture
        Primary raw source: {primary_field}
        Supporting sources: -
        Repo touchpoints: -
        Out of scope: -
        Version family: testfix
        CFA Relevance: {cfa_rel}
        Source Stance: {stance}
        ---

        # fixture card

        ## Intuition

        ```
        []
        ```

        Body. **Source:** test (2026) §1 pp.1-2.

        ## Definition

        Body. **Source:** test (2026) §1 pp.1-2.

        ## Mathematical Reasoning

        Body. **Source:** test (2026) §1 pp.1-2.

        ## See Also

        - none

        ## Escalate to Raw When

        Fixture.
        """).strip()
    card_name = f"{card_prefix}-fixture.md"
    (sub_dir / card_name).write_text(card_text, encoding="utf-8")
    return f".claude/knowledge/{sub_name}/{card_name}"


# Stance admission helper: passes when the linter does NOT emit the named
# diagnostic for the supplied (subcorpus, stance, primary) tuple.
def _stance_admission(
    sub_name: str,
    card_prefix: str,
    primary_path: str,
    stance: str,
    cfa_rel: str,
    primary_span: str = "pp.1-2",
) -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        relpath = _build_card(
            tmp, sub_name, card_prefix, primary_path, stance, cfa_rel,
            primary_span=primary_span,
        )
        code, out = _run_linter(tmp, relpath)
        # We only care that no FM006 stance/vocab/mismatch error fires for
        # this stance. (Other unrelated diagnostics may still fire; the
        # fixture content uses current stance vocabulary to avoid
        # spurious failures unrelated to the stance check.)
        return "FM006" not in out


# Stance rejection helper: passes when the linter DOES emit FM006 for the
# tuple (i.e., the per-subcorpus branch rejects the stance).
def _stance_rejection(
    sub_name: str,
    card_prefix: str,
    primary_path: str,
    stance: str,
    cfa_rel: str = "extension",
    primary_span: str = "pp.1-2",
) -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        relpath = _build_card(
            tmp, sub_name, card_prefix, primary_path, stance, cfa_rel,
            primary_span=primary_span,
        )
        code, out = _run_linter(tmp, relpath)
        return "FM006" in out


# --- Subcorpus 06 fixtures (10) ---

def _check_06_primary_cfa_admitted() -> bool:
    return _stance_admission("06_fixed_income_and_credit", "fi", CFA_COMBINED_PATH, "primary-cfa", "core", primary_span="Vol.5/pp.5-30")

def _check_06_primary_hull_admitted() -> bool:
    return _stance_admission("06_fixed_income_and_credit", "fi", HULL_PATH, "primary-hull", "extension")

def _check_06_primary_lando_admitted() -> bool:
    return _stance_admission("06_fixed_income_and_credit", "fi", LANDO_PATH, "primary-lando", "extension")

def _check_06_primary_brigo_admitted() -> bool:
    return _stance_admission("06_fixed_income_and_credit", "fi", BRIGO_PATH, "primary-brigo", "extension")

def _check_06_primary_crepey_admitted() -> bool:
    return _stance_admission("06_fixed_income_and_credit", "fi", CREPEY_PATH, "primary-crepey", "extension")

def _check_06_legacy_practitioner_rejected() -> bool:
    return _stance_rejection("06_fixed_income_and_credit", "fi", CFA_COMBINED_PATH, "practitioner")

def _check_06_legacy_theoretical_rejected() -> bool:
    return _stance_rejection("06_fixed_income_and_credit", "fi", CFA_COMBINED_PATH, "theoretical")

def _check_06_cross_primary_damodaran_rejected() -> bool:
    return _stance_rejection("06_fixed_income_and_credit", "fi", DAMODARAN_PATH, "primary-damodaran")

def _check_06_stance_primary_hull_with_lando_mismatch_rejected() -> bool:
    return _stance_rejection("06_fixed_income_and_credit", "fi", LANDO_PATH, "primary-hull")

def _check_06_supporting_only_with_outside_primary_rejected() -> bool:
    return _stance_rejection("06_fixed_income_and_credit", "fi", DAMODARAN_PATH, "supporting-only", cfa_rel="core")


# --- Subcorpus 06 v15 FI-extension fixtures (12 paired): admit primary-tuckman
# + primary-davidson-levin; reject all coupling mismatches and per-06-only
# stance leakage onto other verticals. ---

def _check_06_primary_tuckman_admitted() -> bool:
    """06 admits primary-tuckman with Tuckman Fixed Income Securities 3e."""
    return _stance_admission(
        "06_fixed_income_and_credit", "fi", TUCKMAN_PATH, "primary-tuckman",
        cfa_rel="extension",
    )

def _check_06_primary_davidson_levin_admitted() -> bool:
    """06 admits primary-davidson-levin with Davidson-Levin Mortgage Valuation Models 2014."""
    return _stance_admission(
        "06_fixed_income_and_credit", "fi", DAVIDSON_LEVIN_PATH,
        "primary-davidson-levin", cfa_rel="extension",
    )

def _check_06_stance_tuckman_with_davidson_levin_mismatch_rejected() -> bool:
    """06 rejects primary-tuckman paired with Davidson-Levin PDF (FM006 coupling)."""
    return _stance_rejection(
        "06_fixed_income_and_credit", "fi", DAVIDSON_LEVIN_PATH,
        "primary-tuckman", cfa_rel="extension",
    )

def _check_06_stance_davidson_levin_with_tuckman_mismatch_rejected() -> bool:
    """06 rejects primary-davidson-levin paired with Tuckman PDF (FM006 coupling)."""
    return _stance_rejection(
        "06_fixed_income_and_credit", "fi", TUCKMAN_PATH,
        "primary-davidson-levin", cfa_rel="extension",
    )

def _check_06_stance_tuckman_with_hull_mismatch_rejected() -> bool:
    """06 rejects primary-tuckman paired with Hull (cross-extension coupling mismatch)."""
    return _stance_rejection(
        "06_fixed_income_and_credit", "fi", HULL_PATH,
        "primary-tuckman", cfa_rel="extension",
    )

def _check_06_stance_davidson_levin_with_lando_mismatch_rejected() -> bool:
    """06 rejects primary-davidson-levin paired with Lando (cross-extension coupling mismatch)."""
    return _stance_rejection(
        "06_fixed_income_and_credit", "fi", LANDO_PATH,
        "primary-davidson-levin", cfa_rel="extension",
    )

def _check_06_stance_tuckman_with_cfa_combined_mismatch_rejected() -> bool:
    """06 rejects primary-tuckman paired with CFA combined PDF (FM006 coupling)."""
    return _stance_rejection(
        "06_fixed_income_and_credit", "fi", CFA_COMBINED_PATH,
        "primary-tuckman", cfa_rel="core", primary_span="Vol.5/pp.5-30",
    )

def _check_06_stance_davidson_levin_with_cfa_combined_mismatch_rejected() -> bool:
    """06 rejects primary-davidson-levin paired with CFA combined PDF (FM006 coupling)."""
    return _stance_rejection(
        "06_fixed_income_and_credit", "fi", CFA_COMBINED_PATH,
        "primary-davidson-levin", cfa_rel="core",
        primary_span="Vol.5/pp.5-30",
    )

def _check_06_primary_tuckman_on_01_rejected() -> bool:
    """01 rejects primary-tuckman (per-06 stance not admissible on 01)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", TUCKMAN_PATH, "primary-tuckman",
        cfa_rel="extension",
    )

def _check_06_primary_tuckman_on_07_rejected() -> bool:
    """07 rejects primary-tuckman (per-06 stance not admissible on 07)."""
    return _stance_rejection(
        "07_derivatives_and_volatility", "deriv", TUCKMAN_PATH,
        "primary-tuckman", cfa_rel="extension",
    )

def _check_06_primary_davidson_levin_on_08_rejected() -> bool:
    """08 rejects primary-davidson-levin (per-06 stance not admissible on 08)."""
    return _stance_rejection(
        "08_convertible_bonds", "cb", DAVIDSON_LEVIN_PATH,
        "primary-davidson-levin", cfa_rel="extension",
    )

def _check_06_primary_davidson_levin_on_11_rejected() -> bool:
    """11 rejects primary-davidson-levin (per-06 stance not admissible on 11)."""
    return _stance_rejection(
        "11_risk_management", "rm", DAVIDSON_LEVIN_PATH,
        "primary-davidson-levin", cfa_rel="extension",
    )

def _check_06_inward_primary_esl_rejected() -> bool:
    """06 rejects primary-esl (per-01 v14-extension stance is not admissible on
    06). Locks in the inward cross-vertical direction: per-06 admit-set must
    reject the v14 CB-arb-synthesis stances even though they exist in the
    global ALLOWED_SOURCE_STANCE."""
    return _stance_rejection(
        "06_fixed_income_and_credit", "fi", ESL_PATH, "primary-esl",
        cfa_rel="extension",
    )

def _check_06_supporting_only_with_tuckman_primary_admitted() -> bool:
    """06 admits supporting-only paired with Tuckman as Primary. Locks in the
    v15 SUBCORPUS_06_PRIMARIES extension: post-v15, TUCKMAN_PDF is one of the
    06-admissible primary anchors, so a card declaring `Source Stance:
    supporting-only` with Tuckman as Primary raw source passes the per-06
    supporting-only check (which requires Primary ∈ SUBCORPUS_06_PRIMARIES).
    Pre-v15 this would have been rejected because Tuckman was not yet a
    06 primary."""
    return _stance_admission(
        "06_fixed_income_and_credit", "fi", TUCKMAN_PATH, "supporting-only",
        cfa_rel="extension",
    )


# --- Subcorpus 07 fixtures (7) ---

def _check_07_primary_cfa_admitted() -> bool:
    return _stance_admission("07_derivatives_and_volatility", "deriv", CFA_COMBINED_PATH, "primary-cfa", "core", primary_span="Vol.5/pp.385-420")

def _check_07_primary_hull_admitted() -> bool:
    return _stance_admission("07_derivatives_and_volatility", "deriv", HULL_PATH, "primary-hull", "extension")

def _check_07_primary_glasserman_admitted() -> bool:
    return _stance_admission("07_derivatives_and_volatility", "deriv", GLASSERMAN_PATH, "primary-glasserman", "extension")

def _check_07_legacy_mixed_rejected() -> bool:
    return _stance_rejection("07_derivatives_and_volatility", "deriv", HULL_PATH, "mixed")

def _check_07_cross_primary_brigo_rejected() -> bool:
    return _stance_rejection("07_derivatives_and_volatility", "deriv", BRIGO_PATH, "primary-brigo")

def _check_07_stance_primary_glasserman_with_hull_mismatch_rejected() -> bool:
    return _stance_rejection("07_derivatives_and_volatility", "deriv", HULL_PATH, "primary-glasserman")

def _check_07_supporting_only_with_outside_primary_rejected() -> bool:
    return _stance_rejection("07_derivatives_and_volatility", "deriv", LANDO_PATH, "supporting-only", cfa_rel="core")


# --- Subcorpus 08 fixtures (9) ---

def _check_08_primary_calamos_admitted() -> bool:
    return _stance_admission("08_convertible_bonds", "cb", CALAMOS_PATH, "primary-calamos", "extension")

def _check_08_primary_despiegeleer_admitted() -> bool:
    return _stance_admission("08_convertible_bonds", "cb", DESPIEGELEER_PATH, "primary-despiegeleer", "core")

def _check_08_primary_anduquan_admitted() -> bool:
    return _stance_admission("08_convertible_bonds", "cb", ANDUQUAN_PATH, "primary-anduquan", "extension")

def _check_08_primary_lando_admitted() -> bool:
    return _stance_admission("08_convertible_bonds", "cb", LANDO_PATH, "primary-lando", "extension")

def _check_08_primary_glasserman_admitted() -> bool:
    return _stance_admission("08_convertible_bonds", "cb", GLASSERMAN_PATH, "primary-glasserman", "extension")

def _check_08_legacy_mixed_rejected() -> bool:
    return _stance_rejection("08_convertible_bonds", "cb", CALAMOS_PATH, "mixed")

def _check_08_cross_primary_damodaran_rejected() -> bool:
    return _stance_rejection("08_convertible_bonds", "cb", DAMODARAN_PATH, "primary-damodaran")

def _check_08_unused_primary_philips_rejected() -> bool:
    # Philips matrix row is supporting-only; the stance value is removed.
    return _stance_rejection("08_convertible_bonds", "cb", CALAMOS_PATH, "primary-philips")

def _check_08_stance_calamos_with_hull_mismatch_rejected() -> bool:
    return _stance_rejection("08_convertible_bonds", "cb", HULL_PATH, "primary-calamos")

def _check_08_primary_tao_tao_hai_admitted() -> bool:
    """v17: 08 admits primary-tao-tao-hai with the 攻守 PDF.

    Exercises both the per-08 admit-set helper (admission) AND the
    `_STANCE_PDF_SINGLE` stance→PDF coupling (path matches stance).
    """
    return _stance_admission(
        "08_convertible_bonds", "cb", TAO_TAO_HAI_PATH,
        "primary-tao-tao-hai", "extension",
    )

def _check_08_stance_tao_tao_hai_with_anduquan_mismatch_rejected() -> bool:
    """v17: primary-tao-tao-hai with the 安道全 2014 2ed PDF triggers FM006 coupling rejection.

    Exercises the `_STANCE_PDF_SINGLE` coupling-table mismatch branch:
    the stance is admitted by the per-08 admit-set, but the cited
    primary path is the wrong PDF for the stance, so coupling fails.
    """
    return _stance_rejection(
        "08_convertible_bonds", "cb", ANDUQUAN_PATH, "primary-tao-tao-hai",
    )

# --- v18 SOTA-distillation fixtures: 4 new per-08 stances ---

CSDC_SH_PATH = "20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf"
CSDC_SZ_PATH = "20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf"
SZSE_2025_PATH = "20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/szse-self-regulation-guideline-15-convertible-bonds-2025.pdf"
CHINA_GALAXY_PATH = "20_Chinese_Convertible_Bonds_Research/sell_side_research/China_Galaxy_Securities/china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf"
CLIFFORD_CHANCE_AP_PATH = "20_Chinese_Convertible_Bonds_Research/industry_reports/clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf"


def _check_08_primary_szse_2025_admitted() -> bool:
    """v18: 08 admits primary-szse-2025 with the SZSE Guideline 15 2025 PDF."""
    return _stance_admission(
        "08_convertible_bonds", "cb", SZSE_2025_PATH,
        "primary-szse-2025", "extension",
    )


def _check_08_stance_szse_2025_with_hull_mismatch_rejected() -> bool:
    """v18: primary-szse-2025 with Hull PDF triggers FM006 coupling rejection."""
    return _stance_rejection(
        "08_convertible_bonds", "cb", HULL_PATH, "primary-szse-2025",
    )


def _check_08_primary_csdc_sh_admitted() -> bool:
    """v18: 08 admits primary-csdc with CSDC Shanghai PDF (dual-stance, SH leg)."""
    return _stance_admission(
        "08_convertible_bonds", "cb", CSDC_SH_PATH,
        "primary-csdc", "extension",
    )


def _check_08_primary_csdc_sz_admitted() -> bool:
    """v18: 08 admits primary-csdc with CSDC Shenzhen PDF (dual-stance, SZ leg)."""
    return _stance_admission(
        "08_convertible_bonds", "cb", CSDC_SZ_PATH,
        "primary-csdc", "extension",
    )


def _check_08_stance_csdc_with_hull_mismatch_rejected() -> bool:
    """v18: primary-csdc with Hull PDF triggers FM006 dual-stance coupling rejection."""
    return _stance_rejection(
        "08_convertible_bonds", "cb", HULL_PATH, "primary-csdc",
    )


def _check_08_primary_china_galaxy_admitted() -> bool:
    """v18: 08 admits primary-china-galaxy with China Galaxy fund-suitability PDF."""
    return _stance_admission(
        "08_convertible_bonds", "cb", CHINA_GALAXY_PATH,
        "primary-china-galaxy", "extension",
    )


def _check_08_stance_china_galaxy_with_anduquan_mismatch_rejected() -> bool:
    """v18: primary-china-galaxy with 安道全 PDF triggers FM006 coupling rejection."""
    return _stance_rejection(
        "08_convertible_bonds", "cb", ANDUQUAN_PATH, "primary-china-galaxy",
    )


def _check_08_primary_clifford_chance_ap_admitted() -> bool:
    """v18: 08 admits primary-clifford-chance-ap with Clifford Chance APAC PDF."""
    return _stance_admission(
        "08_convertible_bonds", "cb", CLIFFORD_CHANCE_AP_PATH,
        "primary-clifford-chance-ap", "extension",
    )


def _check_08_stance_clifford_chance_ap_with_hull_mismatch_rejected() -> bool:
    """v18: primary-clifford-chance-ap with Hull PDF triggers FM006 coupling rejection."""
    return _stance_rejection(
        "08_convertible_bonds", "cb", HULL_PATH, "primary-clifford-chance-ap",
    )


def _check_06_primary_szse_2025_rejected_cross_vertical() -> bool:
    """v18: primary-szse-2025 stance MUST NOT leak into per-06 admit-set."""
    return _stance_rejection(
        "06_fixed_income_and_credit", "fi", SZSE_2025_PATH, "primary-szse-2025",
    )


def _check_11_primary_china_galaxy_rejected_cross_vertical() -> bool:
    """v18: primary-china-galaxy stance MUST NOT leak into per-11 admit-set."""
    return _stance_rejection(
        "11_risk_management", "rm", CHINA_GALAXY_PATH, "primary-china-galaxy",
    )


def _check_08_supporting_only_with_tao_tao_hai_primary_admitted() -> bool:
    """v17 Round 3: 08 admits supporting-only paired with the 攻守 PDF as
    Primary. Locks in the v17 SUBCORPUS_08_PRIMARIES extension: post-v17,
    TAO_TAO_HAI_PDF is one of the 08-admissible primary anchors, so a card
    declaring `Source Stance: supporting-only` with the 攻守 PDF as
    Primary raw source passes the per-08 supporting-only check (which
    requires Primary ∈ SUBCORPUS_08_PRIMARIES). Pre-v17-Round-3 this
    would have been rejected because TAO_TAO_HAI_PDF was missing from
    the anchor frozenset even though primary-tao-tao-hai was already
    admitted in the stance vocabulary.
    """
    return _stance_admission(
        "08_convertible_bonds", "cb", TAO_TAO_HAI_PATH, "supporting-only",
        cfa_rel="extension",
    )


# --- Cross-vertical sanity (4) ---

def _check_09_primary_cochrane_still_works() -> bool:
    """Regression: 09 admits primary-cochrane on extension cards."""
    cochrane = "09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf"
    return _stance_admission("09_portfolio_management_and_asset_pricing", "pm", cochrane, "primary-cochrane", "extension")

def _check_05_primary_damodaran_still_works() -> bool:
    """Regression: 05 admits primary-damodaran."""
    return _stance_admission("05_equity", "eq", DAMODARAN_PATH, "primary-damodaran", "core", primary_span="pp.1-2")

def _check_03_primary_penman_still_works() -> bool:
    """Regression: 03 admits primary-penman."""
    penman = "03_Financial_Reporting_Analysis/Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
    return _stance_admission("03_financial_reporting_analysis", "fra", penman, "primary-penman", "extension")


# --- Subcorpus 03 v16 Kieso-extension fixtures (10 paired): admit
# primary-kieso; reject all coupling mismatches; reject per-03-only
# stance leakage onto other verticals; admit primary-cfa-notes regression. ---

def _check_03_primary_kieso_admitted() -> bool:
    """03 admits primary-kieso with Kieso 2020 IFRS 4ed."""
    return _stance_admission(
        "03_financial_reporting_analysis", "fra", KIESO_PATH,
        "primary-kieso", cfa_rel="extension",
    )

def _check_03_primary_cfa_admitted() -> bool:
    """03 regression: primary-cfa admitted with CFA L1 combined PDF."""
    return _stance_admission(
        "03_financial_reporting_analysis", "fra", CFA_COMBINED_PATH,
        "primary-cfa", cfa_rel="core", primary_span="Vol.2/pp.1-30",
    )

def _check_03_primary_cfa_notes_admitted() -> bool:
    """03 regression: primary-cfa-notes admitted with CFA notes OCR
    (v5 DEC-2 hybrid policy — admit-only-defensive but enum-admitted)."""
    return _stance_admission(
        "03_financial_reporting_analysis", "fra", CFA_NOTES_PATH,
        "primary-cfa-notes", cfa_rel="core", primary_span="pp.68-75",
    )

def _check_03_stance_kieso_with_penman_mismatch_rejected() -> bool:
    """03 rejects primary-kieso paired with Penman PDF (FM006 coupling)."""
    return _stance_rejection(
        "03_financial_reporting_analysis", "fra", PENMAN_PATH,
        "primary-kieso", cfa_rel="extension",
    )

def _check_03_stance_kieso_with_cfa_combined_mismatch_rejected() -> bool:
    """03 rejects primary-kieso paired with CFA L1 combined PDF
    (FM006 coupling)."""
    return _stance_rejection(
        "03_financial_reporting_analysis", "fra", CFA_COMBINED_PATH,
        "primary-kieso", cfa_rel="extension",
    )

def _check_03_stance_kieso_with_cfa_notes_mismatch_rejected() -> bool:
    """03 rejects primary-kieso paired with CFA notes OCR
    (FM006 coupling)."""
    return _stance_rejection(
        "03_financial_reporting_analysis", "fra", CFA_NOTES_PATH,
        "primary-kieso", cfa_rel="extension",
    )

def _check_03_primary_kieso_on_01_rejected() -> bool:
    """01 rejects primary-kieso (per-03 stance not admissible on 01)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", KIESO_PATH, "primary-kieso",
        cfa_rel="extension",
    )

def _check_03_primary_kieso_on_06_rejected() -> bool:
    """06 rejects primary-kieso (per-03 stance not admissible on 06)."""
    return _stance_rejection(
        "06_fixed_income_and_credit", "fi", KIESO_PATH, "primary-kieso",
        cfa_rel="extension",
    )

def _check_03_primary_kieso_on_08_rejected() -> bool:
    """08 rejects primary-kieso (per-03 stance not admissible on 08)."""
    return _stance_rejection(
        "08_convertible_bonds", "cb", KIESO_PATH, "primary-kieso",
        cfa_rel="extension",
    )

def _check_03_inward_primary_tuckman_rejected() -> bool:
    """03 rejects primary-tuckman (per-06 v15-extension stance is not
    admissible on 03). Locks in the inward cross-vertical direction
    (mirrors the per-06 inward primary-esl test added in v15
    Round 7a [P2])."""
    return _stance_rejection(
        "03_financial_reporting_analysis", "fra", TUCKMAN_PATH,
        "primary-tuckman", cfa_rel="extension",
    )


# --- Subcorpus 03 v16 Round-2 HKICPA-extension fixtures (4 paired,
# post-Round-3 orphan-stance pruning): admit primary-hkas32 + primary-hkfrs7
# with their matching HKICPA PDFs; reject coupling mismatches (including
# primary-hkfrs7 paired with the HKFRS 9 PDF as wrong-Primary). The
# primary-hkfrs9 stance was removed in Round 3 because no accepted card
# uses it as Primary (HKFRS 9 is supporting-only on the boundary card). ---

def _check_03_primary_hkas32_admitted() -> bool:
    """03 admits primary-hkas32 with HKICPA HKAS 32."""
    return _stance_admission(
        "03_financial_reporting_analysis", "fra", HKAS32_PATH,
        "primary-hkas32", cfa_rel="extension",
    )

def _check_03_primary_hkfrs7_admitted() -> bool:
    """03 admits primary-hkfrs7 with HKICPA HKFRS 7."""
    return _stance_admission(
        "03_financial_reporting_analysis", "fra", HKFRS7_PATH,
        "primary-hkfrs7", cfa_rel="extension",
    )

def _check_03_stance_hkas32_with_kieso_mismatch_rejected() -> bool:
    """03 rejects primary-hkas32 paired with Kieso PDF (FM006 coupling)."""
    return _stance_rejection(
        "03_financial_reporting_analysis", "fra", KIESO_PATH,
        "primary-hkas32", cfa_rel="extension",
    )

def _check_03_stance_hkfrs7_with_hkfrs9_mismatch_rejected() -> bool:
    """03 rejects primary-hkfrs7 paired with HKFRS 9 PDF (FM006 coupling).
    Uses HKFRS9_PATH as the wrong-Primary path to test the dispatch
    helper's stance↔PDF coupling check on the surviving primary-hkfrs7
    stance."""
    return _stance_rejection(
        "03_financial_reporting_analysis", "fra", HKFRS9_PATH,
        "primary-hkfrs7", cfa_rel="extension",
    )


def _check_09_supporting_only_still_requires_cfa_combined() -> bool:
    """Regression: 09's supporting-only still requires CFA combined PDF (per v3 semantics)."""
    cochrane = "09_Portfolio_Management_and_Asset_Pricing/Cochrane_2005_Asset_Pricing_Revised.pdf"
    return _stance_rejection("09_portfolio_management_and_asset_pricing", "pm", cochrane, "supporting-only", cfa_rel="core")


# --- Subcorpus 02 fixtures (v10 plan AC-1: 12 fixtures, 4 positive + 8 negative) ---

def _check_02_primary_cfa_admitted() -> bool:
    """02 admits primary-cfa with CFA combined PDF."""
    return _stance_admission(
        "02_economics", "ec", CFA_COMBINED_PATH, "primary-cfa",
        cfa_rel="core", primary_span="Vol.1/pp.300-340",
    )

def _check_02_primary_mwg_admitted() -> bool:
    """02 admits primary-mwg with MWG Micro PDF."""
    return _stance_admission(
        "02_economics", "ec", MWG_PATH, "primary-mwg",
        cfa_rel="extension", primary_span="pp.1-30",
    )

def _check_02_primary_romer_admitted() -> bool:
    """02 admits primary-romer with Romer Macro PDF."""
    return _stance_admission(
        "02_economics", "ec", ROMER_PATH, "primary-romer",
        cfa_rel="extension", primary_span="pp.1-30",
    )

def _check_02_primary_cfa_notes_admitted() -> bool:
    """02 admits primary-cfa-notes with CFA OCR notes PDF (per matrix authorization)."""
    return _stance_admission(
        "02_economics", "ec", CFA_NOTES_PATH, "primary-cfa-notes",
        cfa_rel="core", primary_span="pp.90-99",
    )

def _check_02_supporting_only_rejected() -> bool:
    """02 rejects supporting-only (excluded per FRA-pattern parity)."""
    return _stance_rejection(
        "02_economics", "ec", MWG_PATH, "supporting-only",
        cfa_rel="extension",
    )

def _check_02_cross_primary_penman_rejected() -> bool:
    """02 rejects primary-penman (v5 stance reserved for 03)."""
    return _stance_rejection(
        "02_economics", "ec", PENMAN_PATH, "primary-penman",
        cfa_rel="extension",
    )

def _check_02_cross_primary_damodaran_rejected() -> bool:
    """02 rejects primary-damodaran (v4 stance reserved for 05)."""
    return _stance_rejection(
        "02_economics", "ec", DAMODARAN_PATH, "primary-damodaran",
        cfa_rel="core",
    )

def _check_02_cross_primary_cochrane_rejected() -> bool:
    """02 rejects primary-cochrane (v3 stance reserved for 09)."""
    return _stance_rejection(
        "02_economics", "ec", COCHRANE_PATH, "primary-cochrane",
        cfa_rel="extension",
    )

def _check_02_legacy_theoretical_rejected() -> bool:
    """02 rejects legacy theoretical stance."""
    return _stance_rejection(
        "02_economics", "ec", MWG_PATH, "theoretical",
        cfa_rel="extension",
    )

def _check_02_legacy_practitioner_rejected() -> bool:
    """02 rejects legacy practitioner stance."""
    return _stance_rejection(
        "02_economics", "ec", MWG_PATH, "practitioner",
        cfa_rel="extension",
    )

def _check_02_stance_mwg_with_romer_mismatch_rejected() -> bool:
    """02 rejects primary-mwg paired with Romer PDF as Primary (source-role coupling)."""
    return _stance_rejection(
        "02_economics", "ec", ROMER_PATH, "primary-mwg",
        cfa_rel="extension",
    )

def _check_02_stance_romer_with_mwg_mismatch_rejected() -> bool:
    """02 rejects primary-romer paired with MWG PDF as Primary (source-role coupling)."""
    return _stance_rejection(
        "02_economics", "ec", MWG_PATH, "primary-romer",
        cfa_rel="extension",
    )


# --- Subcorpus 11 fixtures (v11 plan AC-3: 13 fixtures, 3 positive + 9 negative + 1 coupling) ---

def _check_11_primary_cfa_admitted() -> bool:
    """11 admits primary-cfa with CFA combined PDF Vol.6 risk-relevant span."""
    return _stance_admission(
        "11_risk_management", "rm", CFA_COMBINED_PATH, "primary-cfa",
        cfa_rel="core", primary_span="Vol.6/pp.555-572",
    )

def _check_11_primary_mcneil_admitted() -> bool:
    """11 admits primary-mcneil with McNeil QRM 2015 Revised PDF."""
    return _stance_admission(
        "11_risk_management", "rm", MCNEIL_PATH, "primary-mcneil",
        cfa_rel="extension", primary_span="pp.1-30",
    )

def _check_11_primary_cfa_notes_admitted() -> bool:
    """11 admits primary-cfa-notes with CFA OCR notes PDF Ch.11 (pp.81-88)."""
    return _stance_admission(
        "11_risk_management", "rm", CFA_NOTES_PATH, "primary-cfa-notes",
        cfa_rel="core", primary_span="pp.81-88",
    )

def _check_11_supporting_only_rejected() -> bool:
    """11 rejects supporting-only (excluded per FRA-pattern parity)."""
    return _stance_rejection(
        "11_risk_management", "rm", MCNEIL_PATH, "supporting-only",
        cfa_rel="extension",
    )

def _check_11_cross_primary_crepey_rejected() -> bool:
    """11 rejects primary-crepey (Crepey is supporting-only on 11 per resolved per-11 vocabulary; matrix authorizes citation but stance is rejected)."""
    return _stance_rejection(
        "11_risk_management", "rm", CREPEY_PATH, "primary-crepey",
        cfa_rel="extension",
    )

def _check_11_cross_primary_penman_rejected() -> bool:
    """11 rejects primary-penman (v5 stance reserved for 03)."""
    return _stance_rejection(
        "11_risk_management", "rm", PENMAN_PATH, "primary-penman",
        cfa_rel="extension",
    )

def _check_11_cross_primary_damodaran_rejected() -> bool:
    """11 rejects primary-damodaran (v4 stance reserved for 05)."""
    return _stance_rejection(
        "11_risk_management", "rm", DAMODARAN_PATH, "primary-damodaran",
        cfa_rel="core",
    )

def _check_11_cross_primary_cochrane_rejected() -> bool:
    """11 rejects primary-cochrane (v3 stance reserved for 09)."""
    return _stance_rejection(
        "11_risk_management", "rm", COCHRANE_PATH, "primary-cochrane",
        cfa_rel="extension",
    )

def _check_11_cross_primary_pedersen_rejected() -> bool:
    """11 rejects primary-pedersen (v3 stance reserved for 09)."""
    return _stance_rejection(
        "11_risk_management", "rm", PEDERSEN_PATH, "primary-pedersen",
        cfa_rel="extension",
    )

def _check_11_cross_primary_mwg_rejected() -> bool:
    """11 rejects primary-mwg (v10 stance reserved for 02)."""
    return _stance_rejection(
        "11_risk_management", "rm", MWG_PATH, "primary-mwg",
        cfa_rel="extension",
    )

def _check_11_cross_primary_romer_rejected() -> bool:
    """11 rejects primary-romer (v10 stance reserved for 02)."""
    return _stance_rejection(
        "11_risk_management", "rm", ROMER_PATH, "primary-romer",
        cfa_rel="extension",
    )

def _check_11_legacy_theoretical_rejected() -> bool:
    """11 rejects legacy theoretical stance."""
    return _stance_rejection(
        "11_risk_management", "rm", MCNEIL_PATH, "theoretical",
        cfa_rel="extension",
    )

def _check_11_stance_mcneil_with_cfa_mismatch_rejected() -> bool:
    """11 rejects primary-mcneil paired with CFA combined PDF as Primary (source-role coupling)."""
    return _stance_rejection(
        "11_risk_management", "rm", CFA_COMBINED_PATH, "primary-mcneil",
        cfa_rel="core", primary_span="Vol.6/pp.555-572",
    )


# --- Subcorpus 10 (Behavioral Finance) fixtures (≥12 per the
# behavioral-finance stance vocabulary lock) ---
#
# The per-10 FM006 branch + FM006-COUPLING enforcement admits the four
# tetra-anchor stances {primary-shleifer, primary-gennaioli-shleifer,
# primary-cfa, primary-cfa-notes} and rejects all others via per-10
# vocabulary restriction PLUS strict startswith coupling between each
# admissible stance and its anchor PDF. Fixtures below split into 4
# positive admission cases, 4 wrong-primary (coupling-mismatch) negatives,
# 4 cross-subcorpus rejections, and 3 extras (supporting-only / legacy
# stance / cross-vertical primary-mcneil leak).

def _check_10_primary_shleifer_admitted() -> bool:
    """10 admits primary-shleifer with Shleifer 2000 Inefficient Markets primary."""
    return _stance_admission(
        "10_behavioral_finance", "be", SHLEIFER_PATH, "primary-shleifer",
        cfa_rel="extension",
    )

def _check_10_primary_gennaioli_shleifer_admitted() -> bool:
    """10 admits primary-gennaioli-shleifer with Gennaioli-Shleifer 2018 primary."""
    return _stance_admission(
        "10_behavioral_finance", "be", GENNAIOLI_SHLEIFER_PATH,
        "primary-gennaioli-shleifer", cfa_rel="extension",
    )

def _check_10_primary_cfa_admitted() -> bool:
    """10 admits primary-cfa with CFA L1 combined PDF primary (admit-only-defensive)."""
    return _stance_admission(
        "10_behavioral_finance", "be", CFA_COMBINED_PATH, "primary-cfa",
        cfa_rel="core", primary_span="Vol.6/pp.555-572",
    )

def _check_10_primary_cfa_notes_admitted() -> bool:
    """10 admits primary-cfa-notes with CFA notes OCR PDF primary (admit-only-defensive)."""
    return _stance_admission(
        "10_behavioral_finance", "be", CFA_NOTES_PATH, "primary-cfa-notes",
        cfa_rel="core",
    )

# Wrong-primary negatives (4): FM006-COUPLING mismatches
def _check_10_stance_shleifer_with_gennaioli_mismatch_rejected() -> bool:
    """10 rejects primary-shleifer paired with Gennaioli-Shleifer PDF (FM006-COUPLING)."""
    return _stance_rejection(
        "10_behavioral_finance", "be", GENNAIOLI_SHLEIFER_PATH,
        "primary-shleifer", cfa_rel="extension",
    )

def _check_10_stance_gennaioli_with_shleifer_mismatch_rejected() -> bool:
    """10 rejects primary-gennaioli-shleifer paired with Shleifer PDF (FM006-COUPLING)."""
    return _stance_rejection(
        "10_behavioral_finance", "be", SHLEIFER_PATH,
        "primary-gennaioli-shleifer", cfa_rel="extension",
    )

def _check_10_stance_cfa_with_shleifer_mismatch_rejected() -> bool:
    """10 rejects primary-cfa paired with Shleifer PDF (FM006-COUPLING startswith)."""
    return _stance_rejection(
        "10_behavioral_finance", "be", SHLEIFER_PATH, "primary-cfa",
        cfa_rel="core",
    )

def _check_10_stance_cfa_notes_with_cfa_mismatch_rejected() -> bool:
    """10 rejects primary-cfa-notes paired with CFA L1 combined PDF (FM006-COUPLING)."""
    return _stance_rejection(
        "10_behavioral_finance", "be", CFA_COMBINED_PATH, "primary-cfa-notes",
        cfa_rel="core", primary_span="Vol.6/pp.555-572",
    )

# Cross-subcorpus rejections (4): per-10 stance declared on non-10 cards
def _check_10_primary_shleifer_on_01_rejected() -> bool:
    """01 rejects primary-shleifer (per-10 stance not admissible on 01)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", SHLEIFER_PATH, "primary-shleifer",
        cfa_rel="extension",
    )

def _check_10_primary_shleifer_on_02_rejected() -> bool:
    """02 rejects primary-shleifer (per-10 stance not admissible on 02)."""
    return _stance_rejection(
        "02_economics", "ec", SHLEIFER_PATH, "primary-shleifer",
        cfa_rel="extension",
    )

def _check_10_primary_gennaioli_on_11_rejected() -> bool:
    """11 rejects primary-gennaioli-shleifer (per-10 stance not admissible on 11)."""
    return _stance_rejection(
        "11_risk_management", "rm", GENNAIOLI_SHLEIFER_PATH,
        "primary-gennaioli-shleifer", cfa_rel="extension",
    )

def _check_10_primary_gennaioli_on_17_rejected() -> bool:
    """17 rejects primary-gennaioli-shleifer (per-10 stance not admissible on 17)."""
    return _stance_rejection(
        "17_cross_cutting", "cc", GENNAIOLI_SHLEIFER_PATH,
        "primary-gennaioli-shleifer", cfa_rel="extension",
    )

# Extras: per-10 supporting-only / legacy stance / cross-vertical primary-mcneil
def _check_10_supporting_only_rejected() -> bool:
    """10 rejects supporting-only (FRA-pattern parity)."""
    return _stance_rejection(
        "10_behavioral_finance", "be", SHLEIFER_PATH, "supporting-only",
        cfa_rel="extension",
    )

def _check_10_legacy_theoretical_rejected() -> bool:
    """10 rejects legacy theoretical stance."""
    return _stance_rejection(
        "10_behavioral_finance", "be", SHLEIFER_PATH, "theoretical",
        cfa_rel="extension",
    )

def _check_10_cross_primary_mcneil_rejected() -> bool:
    """10 rejects primary-mcneil (per-11 stance not admissible on 10)."""
    return _stance_rejection(
        "10_behavioral_finance", "be", MCNEIL_PATH, "primary-mcneil",
        cfa_rel="extension",
    )


# --- Subcorpus 01 (Quantitative Methods) v7+ extension fixtures (15
# total per v7+ CB-arb extension: 7 positive admit covering the full 7-value
# vocabulary + 5 wrong-primary negatives + 3 cross-subcorpus rejections).
# Mirrors the v10 per-02 (12 fixtures) and v11 per-11 (13 fixtures)
# precedents. The 7-value vocabulary `{primary-cfa, primary-cfa-notes,
# primary-esl, primary-tsay, primary-wooldridge, primary-greene,
# primary-isl}` is enforced by the v7+ CB-arb extension per-01 FM006 extension
# in both lint_cards.py and build_manifest.py per the canonical CB-focus stance vocabulary. ---

def _check_01_primary_cfa_admitted() -> bool:
    """01 admits primary-cfa with CFA combined PDF primary (v7 base)."""
    return _stance_admission(
        "01_quantitative_methods", "qm", CFA_COMBINED_PATH, "primary-cfa",
        "core", primary_span="Vol.1/pp.300-360",
    )


def _check_01_primary_cfa_notes_admitted() -> bool:
    """01 admits primary-cfa-notes with notes/CFA_note_2.ocr.pdf primary (v7 base)."""
    return _stance_admission(
        "01_quantitative_methods", "qm", CFA_NOTES_PATH, "primary-cfa-notes",
        "core",
    )


def _check_01_primary_esl_admitted() -> bool:
    """01 admits primary-esl with ESL 2e primary (v7+ CB-arb extension)."""
    return _stance_admission(
        "01_quantitative_methods", "qm", ESL_PATH, "primary-esl",
        "extension",
    )


def _check_01_primary_tsay_admitted() -> bool:
    """01 admits primary-tsay with Tsay TSA 3e primary (v7+ CB-arb extension)."""
    return _stance_admission(
        "01_quantitative_methods", "qm", TSAY_TSA_PATH, "primary-tsay",
        "extension",
    )


def _check_01_primary_wooldridge_admitted() -> bool:
    """01 admits primary-wooldridge with Wooldridge Intro 8e primary (v7+ CB-arb)."""
    return _stance_admission(
        "01_quantitative_methods", "qm", WOOLDRIDGE_INTRO_PATH,
        "primary-wooldridge", "extension",
    )


def _check_01_primary_greene_admitted() -> bool:
    """01 admits primary-greene with Greene 8e primary (v7+ CB-arb extension)."""
    return _stance_admission(
        "01_quantitative_methods", "qm", GREENE_PATH, "primary-greene",
        "extension",
    )


def _check_01_primary_isl_admitted() -> bool:
    """01 admits primary-isl with ISLP Python primary (v7+ CB-arb extension,
    canonical Python Python edition)."""
    return _stance_admission(
        "01_quantitative_methods", "qm", ISLP_PATH, "primary-isl",
        "extension",
    )


def _check_01_stance_esl_with_tsay_mismatch_rejected() -> bool:
    """01 rejects primary-esl paired with Tsay TSA primary (FM006 coupling)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", TSAY_TSA_PATH, "primary-esl",
        cfa_rel="extension",
    )


def _check_01_stance_tsay_with_esl_mismatch_rejected() -> bool:
    """01 rejects primary-tsay paired with ESL primary (FM006 coupling)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", ESL_PATH, "primary-tsay",
        cfa_rel="extension",
    )


def _check_01_stance_wooldridge_with_greene_mismatch_rejected() -> bool:
    """01 rejects primary-wooldridge with Greene primary (FM006 coupling)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", GREENE_PATH, "primary-wooldridge",
        cfa_rel="extension",
    )


def _check_01_stance_greene_with_wooldridge_mismatch_rejected() -> bool:
    """01 rejects primary-greene with Wooldridge Intro primary (FM006 coupling)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", WOOLDRIDGE_INTRO_PATH, "primary-greene",
        cfa_rel="extension",
    )


def _check_01_stance_isl_with_esl_mismatch_rejected() -> bool:
    """01 rejects primary-isl with ESL primary (FM006 coupling; canonical Python
    Python ISLP must be cited, not its sibling ESL)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", ESL_PATH, "primary-isl",
        cfa_rel="extension",
    )


def _check_01_cross_primary_damodaran_rejected() -> bool:
    """01 rejects primary-damodaran (v4 stance valid only on 05)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", DAMODARAN_PATH, "primary-damodaran",
        cfa_rel="extension",
    )


def _check_01_cross_primary_mcneil_rejected() -> bool:
    """01 rejects primary-mcneil (v11 stance valid only on 11)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", MCNEIL_PATH, "primary-mcneil",
        cfa_rel="extension",
    )


def _check_01_cross_primary_esl_on_05_rejected() -> bool:
    """05 rejects primary-esl (v7+ CB-arb stance valid only on 01;
    per-subcorpus narrowing per the v10/v11 pattern)."""
    return _stance_rejection(
        "05_equity", "eq", ESL_PATH, "primary-esl",
        cfa_rel="extension",
    )


def _check_01_primary_tsay_multivariate_rejected() -> bool:
    """01 rejects primary-tsay-multivariate. The reserved stance is
    explicitly NOT admitted per the canonical CB-focus stance
    vocabulary (Tsay Multivariate is supporting-only on 01 cards;
    cards needing its multivariate-vol depth cite it in
    `Supporting sources:` while declaring `primary-tsay` paired to
    Tsay TSA 3e)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", TSAY_MULTIVARIATE_PATH,
        "primary-tsay-multivariate", cfa_rel="extension",
    )


def _check_01_legacy_theoretical_rejected() -> bool:
    """01 rejects legacy `theoretical` stance (admissible only on 06/07/08
    under the legacy vocabulary preserved for closed-vertical cards)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", ESL_PATH, "theoretical",
        cfa_rel="extension",
    )


def _check_01_cross_primary_penman_rejected() -> bool:
    """01 rejects primary-penman (the v5 03-FRA stance valid only on 03;
    per-subcorpus narrowing prevents leakage into 01)."""
    return _stance_rejection(
        "01_quantitative_methods", "qm", PENMAN_PATH, "primary-penman",
        cfa_rel="extension",
    )


def _check_10_fm006_coupling_literal_diagnostic_emitted() -> bool:
    """10 rejects primary-shleifer paired with Gennaioli-Shleifer PDF AND
    emits the literal `FM006-COUPLING` diagnostic code (not just generic
    `FM006`). The per-stance elif chain's substring `in` check would fire
    `FM006` for a mismatched primary; the per-10 subcorpus block's
    `startswith` check fires the more specific `FM006-COUPLING` code.
    This fixture verifies the distinct diagnostic code is wired correctly
    so reviewers can grep for the specific coupling-violation signature."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        relpath = _build_card(
            tmp, "10_behavioral_finance", "be", GENNAIOLI_SHLEIFER_PATH,
            "primary-shleifer", cfa_rel="extension",
        )
        code, out = _run_linter(tmp, relpath)
        return "FM006-COUPLING" in out


_FM006_FIXTURES = [
    ("06 primary-cfa admitted", _check_06_primary_cfa_admitted),
    ("06 primary-hull admitted", _check_06_primary_hull_admitted),
    ("06 primary-lando admitted", _check_06_primary_lando_admitted),
    ("06 primary-brigo admitted", _check_06_primary_brigo_admitted),
    ("06 primary-crepey admitted", _check_06_primary_crepey_admitted),
    ("06 legacy practitioner rejected", _check_06_legacy_practitioner_rejected),
    ("06 legacy theoretical rejected", _check_06_legacy_theoretical_rejected),
    ("06 cross-vertical primary-damodaran rejected", _check_06_cross_primary_damodaran_rejected),
    ("06 stance primary-hull with Lando primary rejected", _check_06_stance_primary_hull_with_lando_mismatch_rejected),
    ("06 supporting-only with non-06 primary rejected", _check_06_supporting_only_with_outside_primary_rejected),
    # v15 FI-extension per-06 fixtures (12 paired): admit + coupling-mismatch + cross-vertical
    ("06 v15 primary-tuckman admitted", _check_06_primary_tuckman_admitted),
    ("06 v15 primary-davidson-levin admitted", _check_06_primary_davidson_levin_admitted),
    ("06 v15 stance primary-tuckman with Davidson-Levin primary rejected (FM006 coupling)", _check_06_stance_tuckman_with_davidson_levin_mismatch_rejected),
    ("06 v15 stance primary-davidson-levin with Tuckman primary rejected (FM006 coupling)", _check_06_stance_davidson_levin_with_tuckman_mismatch_rejected),
    ("06 v15 stance primary-tuckman with Hull primary rejected (FM006 cross-extension coupling)", _check_06_stance_tuckman_with_hull_mismatch_rejected),
    ("06 v15 stance primary-davidson-levin with Lando primary rejected (FM006 cross-extension coupling)", _check_06_stance_davidson_levin_with_lando_mismatch_rejected),
    ("06 v15 stance primary-tuckman with CFA combined primary rejected (FM006 coupling)", _check_06_stance_tuckman_with_cfa_combined_mismatch_rejected),
    ("06 v15 stance primary-davidson-levin with CFA combined primary rejected (FM006 coupling)", _check_06_stance_davidson_levin_with_cfa_combined_mismatch_rejected),
    ("06 v15 cross-vertical primary-tuckman on 01 rejected", _check_06_primary_tuckman_on_01_rejected),
    ("06 v15 cross-vertical primary-tuckman on 07 rejected", _check_06_primary_tuckman_on_07_rejected),
    ("06 v15 cross-vertical primary-davidson-levin on 08 rejected", _check_06_primary_davidson_levin_on_08_rejected),
    ("06 v15 cross-vertical primary-davidson-levin on 11 rejected", _check_06_primary_davidson_levin_on_11_rejected),
    ("06 v15 inward cross-vertical primary-esl on 06 rejected", _check_06_inward_primary_esl_rejected),
    ("06 v15 supporting-only with Tuckman primary admitted (SUBCORPUS_06_PRIMARIES extension)", _check_06_supporting_only_with_tuckman_primary_admitted),
    ("07 primary-cfa admitted", _check_07_primary_cfa_admitted),
    ("07 primary-hull admitted", _check_07_primary_hull_admitted),
    ("07 primary-glasserman admitted", _check_07_primary_glasserman_admitted),
    ("07 legacy mixed rejected", _check_07_legacy_mixed_rejected),
    ("07 cross-vertical primary-brigo rejected", _check_07_cross_primary_brigo_rejected),
    ("07 stance primary-glasserman with Hull primary rejected", _check_07_stance_primary_glasserman_with_hull_mismatch_rejected),
    ("07 supporting-only with non-07 primary rejected", _check_07_supporting_only_with_outside_primary_rejected),
    ("08 primary-calamos admitted", _check_08_primary_calamos_admitted),
    ("08 primary-despiegeleer admitted", _check_08_primary_despiegeleer_admitted),
    ("08 primary-anduquan admitted", _check_08_primary_anduquan_admitted),
    ("08 primary-lando admitted", _check_08_primary_lando_admitted),
    ("08 primary-glasserman admitted", _check_08_primary_glasserman_admitted),
    ("08 legacy mixed rejected", _check_08_legacy_mixed_rejected),
    ("08 cross-vertical primary-damodaran rejected", _check_08_cross_primary_damodaran_rejected),
    ("08 unused-supporting-row primary-philips rejected (matrix supporting-only enforcement)", _check_08_unused_primary_philips_rejected),
    ("08 stance primary-calamos with Hull primary rejected", _check_08_stance_calamos_with_hull_mismatch_rejected),
    ("08 v17 primary-tao-tao-hai admitted", _check_08_primary_tao_tao_hai_admitted),
    ("08 v17 stance primary-tao-tao-hai with 安道全 2014 2ed primary rejected (FM006 coupling)", _check_08_stance_tao_tao_hai_with_anduquan_mismatch_rejected),
    ("08 v17 Round 3 supporting-only with 攻守 PDF primary admitted (SUBCORPUS_08_PRIMARIES extension)", _check_08_supporting_only_with_tao_tao_hai_primary_admitted),
    # v18 plan AC-5: per-08 stance-minimal fixtures (10 total: 4 admit positives + 4 coupling-mismatch rejections + 2 cross-vertical rejections)
    ("08 v18 primary-szse-2025 admitted", _check_08_primary_szse_2025_admitted),
    ("08 v18 stance primary-szse-2025 with Hull primary rejected (FM006 coupling)", _check_08_stance_szse_2025_with_hull_mismatch_rejected),
    ("08 v18 primary-csdc admitted with CSDC Shanghai PDF (dual-stance SH leg)", _check_08_primary_csdc_sh_admitted),
    ("08 v18 primary-csdc admitted with CSDC Shenzhen PDF (dual-stance SZ leg)", _check_08_primary_csdc_sz_admitted),
    ("08 v18 stance primary-csdc with Hull primary rejected (FM006 dual coupling)", _check_08_stance_csdc_with_hull_mismatch_rejected),
    ("08 v18 primary-china-galaxy admitted", _check_08_primary_china_galaxy_admitted),
    ("08 v18 stance primary-china-galaxy with 安道全 primary rejected (FM006 coupling)", _check_08_stance_china_galaxy_with_anduquan_mismatch_rejected),
    ("08 v18 primary-clifford-chance-ap admitted", _check_08_primary_clifford_chance_ap_admitted),
    ("08 v18 stance primary-clifford-chance-ap with Hull primary rejected (FM006 coupling)", _check_08_stance_clifford_chance_ap_with_hull_mismatch_rejected),
    ("08 v18 cross-vertical primary-szse-2025 on 06 rejected", _check_06_primary_szse_2025_rejected_cross_vertical),
    ("08 v18 cross-vertical primary-china-galaxy on 11 rejected", _check_11_primary_china_galaxy_rejected_cross_vertical),
    ("09 regression: primary-cochrane still admitted on extension", _check_09_primary_cochrane_still_works),
    ("05 regression: primary-damodaran still admitted", _check_05_primary_damodaran_still_works),
    ("03 regression: primary-penman still admitted", _check_03_primary_penman_still_works),
    # v16 plan AC-6: per-03 fixtures (10 total: 3 positive admit + 3 coupling mismatch + 3 cross-vertical + 1 inward)
    ("03 v16 primary-kieso admitted", _check_03_primary_kieso_admitted),
    ("03 v16 primary-cfa admitted", _check_03_primary_cfa_admitted),
    ("03 v16 primary-cfa-notes admitted (v5 DEC-2 hybrid)", _check_03_primary_cfa_notes_admitted),
    ("03 v16 stance primary-kieso with Penman primary rejected (FM006 coupling)", _check_03_stance_kieso_with_penman_mismatch_rejected),
    ("03 v16 stance primary-kieso with CFA combined primary rejected (FM006 coupling)", _check_03_stance_kieso_with_cfa_combined_mismatch_rejected),
    ("03 v16 stance primary-kieso with CFA notes primary rejected (FM006 coupling)", _check_03_stance_kieso_with_cfa_notes_mismatch_rejected),
    ("03 v16 cross-vertical primary-kieso on 01 rejected", _check_03_primary_kieso_on_01_rejected),
    ("03 v16 cross-vertical primary-kieso on 06 rejected", _check_03_primary_kieso_on_06_rejected),
    ("03 v16 cross-vertical primary-kieso on 08 rejected", _check_03_primary_kieso_on_08_rejected),
    ("03 v16 inward cross-vertical primary-tuckman on 03 rejected", _check_03_inward_primary_tuckman_rejected),
    # v16 Round-2 HKICPA-extension fixtures (4 paired, post-Round-3 pruning)
    ("03 v16r2 primary-hkas32 admitted", _check_03_primary_hkas32_admitted),
    ("03 v16r2 primary-hkfrs7 admitted", _check_03_primary_hkfrs7_admitted),
    ("03 v16r2 stance primary-hkas32 with Kieso primary rejected (FM006 coupling)", _check_03_stance_hkas32_with_kieso_mismatch_rejected),
    ("03 v16r2 stance primary-hkfrs7 with HKFRS 9 primary rejected (FM006 coupling)", _check_03_stance_hkfrs7_with_hkfrs9_mismatch_rejected),
    ("09 regression: supporting-only still requires CFA combined", _check_09_supporting_only_still_requires_cfa_combined),
    # v10 plan AC-1: per-02 fixtures (12 total: 4 positive + 8 negative)
    ("02 primary-cfa admitted", _check_02_primary_cfa_admitted),
    ("02 primary-mwg admitted", _check_02_primary_mwg_admitted),
    ("02 primary-romer admitted", _check_02_primary_romer_admitted),
    ("02 primary-cfa-notes admitted", _check_02_primary_cfa_notes_admitted),
    ("02 supporting-only rejected (FRA-pattern parity)", _check_02_supporting_only_rejected),
    ("02 cross-vertical primary-penman rejected", _check_02_cross_primary_penman_rejected),
    ("02 cross-vertical primary-damodaran rejected", _check_02_cross_primary_damodaran_rejected),
    ("02 cross-vertical primary-cochrane rejected", _check_02_cross_primary_cochrane_rejected),
    ("02 legacy theoretical rejected", _check_02_legacy_theoretical_rejected),
    ("02 legacy practitioner rejected", _check_02_legacy_practitioner_rejected),
    ("02 stance primary-mwg with Romer primary rejected (source-role coupling)", _check_02_stance_mwg_with_romer_mismatch_rejected),
    ("02 stance primary-romer with MWG primary rejected (source-role coupling)", _check_02_stance_romer_with_mwg_mismatch_rejected),
    # v11 plan AC-3: per-11 fixtures (13 total: 3 positive + 9 negative + 1 coupling-mismatch)
    ("11 primary-cfa admitted", _check_11_primary_cfa_admitted),
    ("11 primary-mcneil admitted", _check_11_primary_mcneil_admitted),
    ("11 primary-cfa-notes admitted", _check_11_primary_cfa_notes_admitted),
    ("11 supporting-only rejected (FRA-pattern parity)", _check_11_supporting_only_rejected),
    ("11 cross-vertical primary-crepey rejected (supporting-only on 11 per resolved per-11 vocabulary)", _check_11_cross_primary_crepey_rejected),
    ("11 cross-vertical primary-penman rejected", _check_11_cross_primary_penman_rejected),
    ("11 cross-vertical primary-damodaran rejected", _check_11_cross_primary_damodaran_rejected),
    ("11 cross-vertical primary-cochrane rejected", _check_11_cross_primary_cochrane_rejected),
    ("11 cross-vertical primary-pedersen rejected", _check_11_cross_primary_pedersen_rejected),
    ("11 cross-vertical primary-mwg rejected", _check_11_cross_primary_mwg_rejected),
    ("11 cross-vertical primary-romer rejected", _check_11_cross_primary_romer_rejected),
    ("11 legacy theoretical rejected", _check_11_legacy_theoretical_rejected),
    ("11 stance primary-mcneil with CFA combined PDF primary rejected (source-role coupling)", _check_11_stance_mcneil_with_cfa_mismatch_rejected),
    # Per-10 behavioral-finance fixtures (15 total: 4 positive admission + 4 wrong-primary
    # FM006-COUPLING negatives + 4 cross-subcorpus rejections + 3 extras)
    ("10 primary-shleifer admitted", _check_10_primary_shleifer_admitted),
    ("10 primary-gennaioli-shleifer admitted", _check_10_primary_gennaioli_shleifer_admitted),
    ("10 primary-cfa admitted (admit-only-defensive)", _check_10_primary_cfa_admitted),
    ("10 primary-cfa-notes admitted (admit-only-defensive)", _check_10_primary_cfa_notes_admitted),
    ("10 stance primary-shleifer with Gennaioli-Shleifer primary rejected (FM006-COUPLING)", _check_10_stance_shleifer_with_gennaioli_mismatch_rejected),
    ("10 stance primary-gennaioli-shleifer with Shleifer primary rejected (FM006-COUPLING)", _check_10_stance_gennaioli_with_shleifer_mismatch_rejected),
    ("10 stance primary-cfa with Shleifer primary rejected (FM006-COUPLING startswith)", _check_10_stance_cfa_with_shleifer_mismatch_rejected),
    ("10 stance primary-cfa-notes with CFA combined PDF primary rejected (FM006-COUPLING)", _check_10_stance_cfa_notes_with_cfa_mismatch_rejected),
    ("10 cross-vertical primary-shleifer on 01 rejected", _check_10_primary_shleifer_on_01_rejected),
    ("10 cross-vertical primary-shleifer on 02 rejected", _check_10_primary_shleifer_on_02_rejected),
    ("10 cross-vertical primary-gennaioli-shleifer on 11 rejected", _check_10_primary_gennaioli_on_11_rejected),
    ("10 cross-vertical primary-gennaioli-shleifer on 17 rejected", _check_10_primary_gennaioli_on_17_rejected),
    ("10 supporting-only rejected (FRA-pattern parity)", _check_10_supporting_only_rejected),
    ("10 legacy theoretical rejected", _check_10_legacy_theoretical_rejected),
    ("10 cross-vertical primary-mcneil on 10 rejected", _check_10_cross_primary_mcneil_rejected),
    ("10 FM006-COUPLING literal diagnostic code emitted for wrong-primary mismatch", _check_10_fm006_coupling_literal_diagnostic_emitted),
    # v7+ CB-arb extension: per-01 v7+ extension fixtures (15 total: 7 positive
    # admit covering the full 7-value vocabulary + 5 wrong-primary
    # negatives + 3 cross-subcorpus rejections)
    ("01 v7 base primary-cfa admitted", _check_01_primary_cfa_admitted),
    ("01 v7 base primary-cfa-notes admitted", _check_01_primary_cfa_notes_admitted),
    ("01 v7+ CB-arb primary-esl admitted", _check_01_primary_esl_admitted),
    ("01 v7+ CB-arb primary-tsay admitted", _check_01_primary_tsay_admitted),
    ("01 v7+ CB-arb primary-wooldridge admitted", _check_01_primary_wooldridge_admitted),
    ("01 v7+ CB-arb primary-greene admitted", _check_01_primary_greene_admitted),
    ("01 v7+ CB-arb primary-isl admitted (Python canonical)", _check_01_primary_isl_admitted),
    ("01 stance primary-esl with Tsay TSA primary rejected (FM006 coupling)", _check_01_stance_esl_with_tsay_mismatch_rejected),
    ("01 stance primary-tsay with ESL primary rejected (FM006 coupling)", _check_01_stance_tsay_with_esl_mismatch_rejected),
    ("01 stance primary-wooldridge with Greene primary rejected (FM006 coupling)", _check_01_stance_wooldridge_with_greene_mismatch_rejected),
    ("01 stance primary-greene with Wooldridge primary rejected (FM006 coupling)", _check_01_stance_greene_with_wooldridge_mismatch_rejected),
    ("01 stance primary-isl with ESL primary rejected (FM006 coupling, canonical-Python-ISLP must be cited)", _check_01_stance_isl_with_esl_mismatch_rejected),
    ("01 cross-vertical primary-damodaran rejected (v4 stance valid only on 05)", _check_01_cross_primary_damodaran_rejected),
    ("01 cross-vertical primary-mcneil rejected (v11 stance valid only on 11)", _check_01_cross_primary_mcneil_rejected),
    ("05 cross-vertical primary-esl rejected (v7+ CB-arb stance valid only on 01)", _check_01_cross_primary_esl_on_05_rejected),
    ("01 reserved primary-tsay-multivariate rejected (Tsay Multivariate is supporting-only on 01)", _check_01_primary_tsay_multivariate_rejected),
    ("01 legacy `theoretical` stance rejected (legacy vocabulary preserved only for 06/07/08)", _check_01_legacy_theoretical_rejected),
    ("01 cross-vertical primary-penman rejected (v5 stance valid only on 03)", _check_01_cross_primary_penman_rejected),
]


def test_main() -> None:
    failures = []
    for name, fn in _FM006_FIXTURES:
        ok = fn()
        tag = "PASS" if ok else "FAIL"
        print(f"  [{tag}] {name}")
        if not ok:
            failures.append(name)
    if failures:
        for f in failures:
            print(f"FAILURE: {f}")
        print(f"\n{len(failures)} test(s) failed")
    assert not failures, f"{len(failures)} FM006 fixtures failed"
