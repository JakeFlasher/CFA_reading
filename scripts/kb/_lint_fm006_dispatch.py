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
    "primary-tao-tao-hai": (
        "Convertible_Bonds/targeted_books_Chinese/"
        "饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、优美著，"
        "雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、交易规则、"
        "操作流程、交易策略、实.pdf", ""),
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
    "primary-szse-2025": (
        "20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/"
        "szse-self-regulation-guideline-15-convertible-bonds-2025.pdf",
        " (SZSE 自律监管指引第15号 2025年修订; v18 self-regulation update)"),
    "primary-china-galaxy": (
        "20_Chinese_Convertible_Bonds_Research/sell_side_research/"
        "China_Galaxy_Securities/"
        "china-galaxy-securities-fund-suitability-rating-2025-10-29.pdf",
        " (中国银河证券 公募基金产品适当性风险等级 2025-10-29 版; v18 CB-fund-suitability anchor)"),
    "primary-clifford-chance-ap": (
        "20_Chinese_Convertible_Bonds_Research/industry_reports/"
        "clifford-chance-asia-pacific-equity-linked-products-2e-feb2025.pdf",
        " (Clifford Chance Asia-Pacific Equity-Linked Products 2e Feb 2025; v18 Asia-comparative anchor)"),
    "primary-kieso": (
        "03_Financial_Reporting_Analysis/"
        "Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf", ""),
    "primary-hkas32": (
        "03_Financial_Reporting_Analysis/"
        "HKICPA_HKAS_32_Financial_Instruments_Presentation_2022.pdf",
        " (HKICPA HKAS 32; HK-aligned with IAS 32 per HKICPA copyright "
        "notice; v16 5th-stance extension)"),
    "primary-hkfrs7": (
        "03_Financial_Reporting_Analysis/"
        "HKICPA_HKFRS_7_Financial_Instruments_Disclosures_2018.pdf",
        " (HKICPA HKFRS 7; HK-aligned with IFRS 7 per HKICPA copyright "
        "notice; v16 6th-stance extension)"),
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
    "primary-csdc": (
        ("20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/"
         "csdc-shanghai-settlement-account-cash-settlement-business-guide-2023.pdf",
         "20_Chinese_Convertible_Bonds_Research/exchange_rules/CSDC/"
         "csdc-shenzhen-securities-issuer-business-guide-2025-03.pdf"),
        " (CSDC Shanghai 2023 settlement business guide OR CSDC Shenzhen 2025 issuer business guide; v18 settlement-depth dual-stance per primary-sse-szse precedent)"),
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


# Per-subcorpus admit-set table for the per-NN FM006 vocabulary enforcement
# branches in `lint_cards.py` + `build_manifest.py`. Each entry maps a
# 2-digit subcorpus code (e.g., "03") to a tuple of:
#   (frozenset of admitted stance values, error-suffix-context string).
# The error-suffix-context is appended after the generic
# "subcorpus N requires `Source Stance` ∈ {...}" prefix in the FM006
# diagnostic, preserving the per-vertical-specific justification text that
# pre-v16 inline branches carried verbatim.
#
# Subcorpora with admit-set-only branches (no additional logic like
# supporting-only PRIMARIES checks or FM006-COUPLING startswith gates)
# fully delegate the admit-set check to `admit_set_check()` below; the
# call site in `lint_cards.py` shrinks to ~3 lines.
#
# Subcorpora WITH additional per-NN logic (per-06's SUBCORPUS_06_PRIMARIES
# supporting-only check; per-10's FM006-COUPLING startswith strictness;
# per-09's legacy-stance + relevance-gate composite) still delegate the
# admit-set check to `admit_set_check()` but keep their additional logic
# inline in `lint_cards.py`.
#
# Per-09 (complex multi-stage check with legacy-stance + Cochrane/Pedersen
# relevance gates) is intentionally OMITTED from this table; its branch
# remains entirely inline because the admit-set semantics differ (rejects
# LEGACY_SOURCE_STANCES rather than checking membership of an admit-set).
_PER_NN_ADMIT_INFO: dict[str, tuple[frozenset[str], str]] = {
    "01": (
        frozenset({
            "primary-cfa", "primary-cfa-notes",
            "primary-esl", "primary-tsay", "primary-wooldridge",
            "primary-greene", "primary-isl",
        }),
        " per the per-01 source-role-map stance policy in "
        "`_source_role_map.md`",
    ),
    "02": (
        frozenset({
            "primary-cfa", "primary-mwg", "primary-romer",
            "primary-cfa-notes",
        }),
        " per the v10 FRA-mirror tri-anchor design in "
        "`_source_role_map.md` (primary-cfa-notes is admissible because "
        "the source matrix authorizes `notes/CFA_note_2.ocr.pdf` for 02)",
    ),
    "03": (
        frozenset({
            "primary-penman", "primary-cfa", "primary-cfa-notes",
            "primary-kieso",
            "primary-hkas32", "primary-hkfrs7",
        }),
        " per the v5 DEC-2 hybrid policy in `_source_role_map.md` "
        "(primary-cfa-notes is admissible because the source matrix "
        "authorizes `notes/CFA_note_2.ocr.pdf` for 03; primary-kieso "
        "is the v16 4th-stance extension anchored on Kieso 2020 IFRS "
        "4ed for issuer-side CB compound-instrument accounting cards; "
        "primary-hkas32 + primary-hkfrs7 are the v16 Round-2 5th and "
        "6th stance extensions anchored on HKICPA HK-aligned versions "
        "of IAS 32 + IFRS 7 for the IAS-32-vs-IFRS-9 classification "
        "boundary card and the IFRS 7 disclosure-baseline card per "
        "Codex Round-1 directive; HKFRS 9 supplies supporting context "
        "on the boundary card but does not have a primary stance "
        "because no accepted card uses it as Primary)",
    ),
    "05": (
        frozenset({
            "primary-damodaran", "primary-cfa-notes",
        }),
        " per `_source_role_map.md` (primary-cfa-notes is admissible "
        "because the source matrix authorizes `notes/CFA_note_2.ocr.pdf` "
        "for 05)",
    ),
    "06": (
        frozenset({
            "primary-cfa", "primary-hull", "primary-lando",
            "primary-brigo", "primary-crepey",
            "primary-tuckman", "primary-davidson-levin",
            "supporting-only",
        }),
        " per the enforced stance vocabulary in `_source_role_map.md`",
    ),
    "07": (
        frozenset({
            "primary-cfa", "primary-hull", "primary-glasserman",
            "supporting-only",
        }),
        " per the enforced stance vocabulary in `_source_role_map.md`",
    ),
    "08": (
        frozenset({
            "primary-calamos", "primary-despiegeleer",
            "primary-hull", "primary-lando",
            "primary-glasserman", "primary-anduquan",
            "primary-anduquan-3ed", "primary-tao-tao-hai",
            "primary-csrc",
            "primary-lianhe-research", "primary-nafmii-dajia",
            "primary-sse-szse", "primary-sjtu-antai",
            "primary-hkex",
            "primary-csdc", "primary-szse-2025",
            "primary-china-galaxy", "primary-clifford-chance-ap",
            "supporting-only",
        }),
        " per `_corpus_planning/07_subcorpus_08_stance_vocabulary.md`",
    ),
    "10": (
        frozenset({
            "primary-shleifer", "primary-gennaioli-shleifer",
            "primary-cfa", "primary-cfa-notes",
        }),
        " per `_corpus_planning/08_subcorpus_10_stance_vocabulary.md` "
        "(`primary-cfa` and `primary-cfa-notes` are admit-only-defensive "
        "per the audit documented in the stance-vocabulary file)",
    ),
    "11": (
        frozenset({
            "primary-cfa", "primary-mcneil", "primary-cfa-notes",
        }),
        " per the v11 FRA-mirror bi-anchor design in "
        "`_source_role_map.md` (primary-cfa-notes is admissible because "
        "the source matrix authorizes `notes/CFA_note_2.ocr.pdf` for 11; "
        "`supporting-only` is excluded for FRA-pattern parity matching "
        "the v5 per-03 exclusion; `primary-crepey` is excluded per the "
        "resolved per-11 stance vocabulary)",
    ),
    "17": (
        frozenset({
            "primary-cfa", "primary-cfa-notes",
        }),
        " per the v8 plan's AC-1 audit-stance invariant in "
        "`_source_role_map.md`",
    ),
}


def admit_set_check(
    card_sub: str, stance: str, card, diags: list, Diagnostic
) -> bool:
    """Per-subcorpus FM006 admit-set check (lint side).

    Returns True if the subcorpus has no admit-set entry in
    `_PER_NN_ADMIT_INFO` OR the stance is empty OR the stance is in the
    per-NN admit-set. Returns False after appending an FM006 diagnostic
    to `diags` when the stance is non-empty and NOT in the admit-set.
    """
    info = _PER_NN_ADMIT_INFO.get(card_sub)
    if info is None or not stance:
        return True
    admit_set, suffix = info
    if stance in admit_set:
        return True
    admit_list = ", ".join(sorted(admit_set))
    diags.append(Diagnostic("ERROR", card, 1, "FM006",
        f"subcorpus {card_sub} requires `Source Stance` ∈ "
        f"{{{admit_list}}}{suffix}; got `Source Stance: {stance}`"))
    return False


def admit_set_check_manifest(
    card_sub: str, stance: str, row_path: str, errors: list
) -> bool:
    """Manifest-side mirror of `admit_set_check`.

    Same dispatch table (`_PER_NN_ADMIT_INFO`); appends errors as plain
    f-strings instead of Diagnostic objects.
    """
    info = _PER_NN_ADMIT_INFO.get(card_sub)
    if info is None or not stance:
        return True
    admit_set, suffix = info
    if stance in admit_set:
        return True
    admit_list = ", ".join(sorted(admit_set))
    errors.append(
        f"{row_path}: subcorpus {card_sub} requires `Source Stance` ∈ "
        f"{{{admit_list}}}{suffix}; got `Source Stance: {stance}`"
    )
    return False
