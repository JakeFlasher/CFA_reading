"""FM006 stance↔PDF coupling dispatch tables and verifier.

Centralizes the per-stance Primary-raw-source coupling check for the simple
(one-PDF-per-stance) and dual (two-PDF-per-stance, EITHER-OR) cases. Lint and
manifest validators delegate here so the canonical stance↔PDF pairing exists
in exactly one place.

Complex stances with extra conditional checks (primary-cfa subcorpus-09
extension narrowing; primary-cochrane / primary-pedersen relevance-vs-
extension guards; supporting-only subcorpus-aware semantics) remain inline
in `lint_cards.py` / `build_manifest.py` because their behavior is NOT pure
stance→PDF lookup.

Path strings here MUST stay byte-identical to the corresponding PDF-constant
values in `lint_cards.py` and `build_manifest.py`; the per-vertical fixture
file `scripts/kb/tests/test_fm006_per_vertical_stance.py` cross-checks this.
"""

# Dispatch tables. Keys are stance values; values are
# (path-string-or-tuple, optional-note-string-appended-to-error).

_STANCE_PDF_SINGLE: dict[str, tuple[str, str]] = {
    "primary-damodaran": (
        "05_Equity/Damodaran_Investment_Valuation_4ed.pdf", ""),
    "primary-penman": (
        "03_Financial_Reporting_Analysis/"
        "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf", ""),
    "primary-mwg": (
        "02_Economics/MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf", ""),
    "primary-romer": (
        "02_Economics/Romer_Advanced_Macroeconomics_5ed.pdf", ""),
    "primary-mcneil": (
        "11_Risk_Management/"
        "McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf", ""),
    "primary-shleifer": (
        "10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf", ""),
    "primary-gennaioli-shleifer": (
        "10_Behavioral_Finance/Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf", ""),
    "primary-cfa-notes": (
        "notes/CFA_note_2.ocr.pdf", " (the OCR'd CFA notes PDF)"),
    "primary-esl": (
        "01_Quantitative_Methods/ESLII_print12_toc.pdf", ""),
    "primary-tsay": (
        "01_Quantitative_Methods/Analysis of Financial Time Series.pdf",
        " (Tsay TSA 3e; Tsay Multivariate is supporting-only under "
        "the per-01 least-privilege stance policy)"),
    "primary-wooldridge": (
        "01_Quantitative_Methods/Introductory Econometrics A Modern Approach, 8e "
        "(Jeffrey M. Wooldridge) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
        " (Wooldridge Intro 8e; Cross/Panel 2e SCAN-row non-quotable)"),
    "primary-greene": (
        "01_Quantitative_Methods/William H. Greene - Econometric Analysis "
        "Global Edition (2019, Pearson-prentice Hall) - libgen.li.pdf", ""),
    "primary-isl": (
        "01_Quantitative_Methods/ISLP_website.pdf",
        " (ISLP 2e Python edition, DEC-6 canonical)"),
    "primary-hull": (
        "Convertible_Bonds/classic_pricing_books_english/"
        "Hull_Options_Futures_and_Other_Derivatives.pdf", ""),
    "primary-lando": (
        "Convertible_Bonds/classic_pricing_books_english/"
        "Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf", ""),
    "primary-brigo": (
        "06_Fixed_Income_and_Credit/"
        "Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf", ""),
    "primary-crepey": (
        "06_Fixed_Income_and_Credit/"
        "Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf", ""),
    "primary-glasserman": (
        "Convertible_Bonds/classic_pricing_books_english/"
        "Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf", ""),
    "primary-calamos": (
        "Convertible_Bonds/classic_books_CB_english/"
        "Calamos_2003_Convertible_Arbitrage.pdf", ""),
    "primary-despiegeleer": (
        "Convertible_Bonds/classic_books_CB_english/"
        "DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf", ""),
    "primary-anduquan": (
        "Convertible_Bonds/targeted_books_Chinese/"
        "安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf", ""),
    "primary-anduquan-3ed": (
        "Convertible_Bonds/targeted_books_Chinese/"
        "可转债投资魔法书”三线—复式”策略(第3版) (安道全) "
        "(z-library.sk, 1lib.sk, z-lib.sk).pdf", ""),
    "primary-csrc": (
        "20_Chinese_Convertible_Bonds_Research/exchange_rules/CSRC/"
        "csrc-disclosure-standard-no-60.pdf", ""),
    "primary-lianhe-research": (
        "20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/"
        "lianhe-cb-risk-reconstruction-2025.pdf", ""),
    "primary-nafmii-dajia": (
        "20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/"
        "dajia-cb-credit-risk-immune-2024.pdf", ""),
    "primary-sjtu-antai": (
        "20_Chinese_Convertible_Bonds_Research/academic_papers/SJTU_Antai/"
        "zhang-feng-cb-investment-strategy-2014.pdf", ""),
    "primary-tuckman": (
        "06_Fixed_Income_and_Credit/"
        "Wiley Finance  Fixed Income Securities  Tools for Todays Markets "
        "(University Edition) (3rd Edition) (Tuckman, Bruce(Author)) "
        "(z-library.sk, 1lib.sk, z-lib.sk).pdf", ""),
    "primary-davidson-levin": (
        "06_Fixed_Income_and_Credit/"
        "[Financial Management Association Survey and Synthesis] "
        "Andrew Davidson, Alexander Levin - Mortgage Valuation Models_ "
        "Embedded Options, Risk, and Uncertainty "
        "(2014, Oxford University Press) - libgen.li.pdf", ""),
}

_STANCE_PDF_DUAL: dict[str, tuple[tuple[str, str], str]] = {
    "primary-sse-szse": (
        ("20_Chinese_Convertible_Bonds_Research/exchange_rules/SSE/"
         "sse-cb-rules-compilation.pdf",
         "20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/"
         "szse-cb-trading-rules-2022.pdf"), ""),
    "primary-hkex": (
        ("20_Chinese_Convertible_Bonds_Research/offshore_HKEX/"
         "hkex-mb-listing-rules-ch16-convertible-equity.pdf",
         "20_Chinese_Convertible_Bonds_Research/offshore_HKEX/"
         "hkex-mb-listing-rules-ch28-convertible-debt.pdf"), ""),
}


def try_dispatch_simple_or_dual(
    v: str, primary_for_role: str, card, diags: list, Diagnostic
) -> bool:
    """Check FM006 stance↔PDF coupling for simple or dual-PDF stances.

    Returns True if the stance was handled (whether or not coupling passed).
    Appends an FM006 diagnostic to `diags` on coupling failure.
    Returns False if the stance is not in either dispatch table; caller falls
    through to inline complex-stance branches.
    """
    if v in _STANCE_PDF_SINGLE:
        pdf, note = _STANCE_PDF_SINGLE[v]
        if pdf not in primary_for_role:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                f"`Source Stance: {v}` requires `Primary raw source` to cite "
                f"`{pdf}`{note}; got `{primary_for_role.strip()}`"))
        return True
    if v in _STANCE_PDF_DUAL:
        (pdf1, pdf2), note = _STANCE_PDF_DUAL[v]
        if pdf1 not in primary_for_role and pdf2 not in primary_for_role:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                f"`Source Stance: {v}` requires `Primary raw source` to cite "
                f"either `{pdf1}` or `{pdf2}`{note}; got "
                f"`{primary_for_role.strip()}`"))
        return True
    return False


def try_dispatch_for_manifest(
    v: str, primary_for_role: str, row_path: str, errors: list
) -> bool:
    """Manifest-side mirror of `try_dispatch_simple_or_dual`.

    Same dispatch tables; different error-message format (manifest appends
    plain f-strings to a flat `errors` list instead of Diagnostic objects).
    Returns True if the stance was handled.
    """
    if v in _STANCE_PDF_SINGLE:
        pdf, note = _STANCE_PDF_SINGLE[v]
        if pdf not in primary_for_role:
            errors.append(
                f"{row_path}: `Source Stance: {v}` requires "
                f"`Primary raw source` to cite `{pdf}`{note}; got "
                f"`{primary_for_role.strip()}`"
            )
        return True
    if v in _STANCE_PDF_DUAL:
        (pdf1, pdf2), note = _STANCE_PDF_DUAL[v]
        if pdf1 not in primary_for_role and pdf2 not in primary_for_role:
            errors.append(
                f"{row_path}: `Source Stance: {v}` requires "
                f"`Primary raw source` to cite either `{pdf1}` or `{pdf2}`"
                f"{note}; got `{primary_for_role.strip()}`"
            )
        return True
    return False
