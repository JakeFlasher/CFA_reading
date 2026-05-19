#!/usr/bin/env python3
"""Build a SQLite FTS5 manifest of distilled CFA-reading knowledge cards.

Reads every `.claude/knowledge/**/*.md` card, parses its YAML-ish frontmatter
(the canonical schema: `Use when`, `Primary raw source`, `Supporting sources`,
`Repo touchpoints`, `Out of scope`, `Version family`, plus the CFA-domain
extensions `CFA Relevance`, `Source Stance`, optional `LOS`, `Default skill`,
`Also relevant skills`, `Routing tags`, optional `deliverable-ready`), plus
all markdown headings, and writes:

    .claude/kb_manifest.sqlite     — FTS5 + metadata table (primary)
    .claude/kb_manifest.json       — parallel JSON dump for non-SQLite consumers
    .claude/retracted_cards.json   — cards marked retracted by SHA256 mismatch
                                     (when --retraction-check is on)

The build is **atomic**: the script writes `.tmp` files first, validates with a
round-trip FTS5 query and a JSON parse, then atomically renames into place. A
crashed build never leaves a partial manifest at the canonical path. Defense
in depth against EPUB-blacklist (DEC-2): any card citing a `.epub` path is
rejected.

Usage:
    python3 scripts/kb/build_manifest.py [--root REPO_ROOT] [--quiet]
                                          [--retraction-check]
                                          [--no-retraction-check]
                                          [--allow-retractions]

Retraction is on by default; any SHA mismatch, missing quotable source, or
audit-rating downgrade exits 1 after writing the manifests and
`.claude/retracted_cards.json`. Pass `--allow-retractions` to opt out of the
non-zero exit (build still succeeds and retracted_cards.json is still written).
Pass `--no-retraction-check` to skip the retraction pass entirely.

Exit codes:
    0  manifest written, no retraction triggered (or `--allow-retractions`)
    1  build error (no manifest written) OR retraction triggered (default)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
from pathlib import Path
from typing import Optional


FRONTMATTER_FIELDS = [
    "Use when",
    "Primary raw source",
    "Supporting sources",
    "Repo touchpoints",
    "Out of scope",
    "Version family",
    "CFA Relevance",
    "Source Stance",
    "LOS",
    "Default skill",
    "Also relevant skills",
    "Routing tags",
    "deliverable-ready",
    "Node type",
    "edges",
    "topic_area",
]

NODE_TYPE_REGISTRY = {
    "Concept",
    "Definition",
    "Formula",
    "Mnemonic",
    "Example",
    "Section",
}
NODE_TYPE_DEFAULT = "Concept"


def parse_edges(raw: str) -> list[dict]:
    """Re-parse the `"; "`-joined edges blob into typed triplets.

    Input shape (after `_split_frontmatter` flattens bullets):
        "depends_on:cb-foo.md; contrasts_with:cb-bar.md"

    Each triplet is `{"type": ..., "target": ...}`. Targets are kept
    verbatim (basename within subcorpus or repo-relative path); the
    renderer resolves them.
    """
    out: list[dict] = []
    if not raw:
        return out
    for piece in raw.split(";"):
        piece = piece.strip()
        if not piece:
            continue
        if ":" not in piece:
            continue
        kind, _, target = piece.partition(":")
        kind = kind.strip()
        target = target.strip()
        if not kind or not target:
            continue
        out.append({"type": kind, "target": target})
    return out

ALLOWED_CFA_RELEVANCE = {"core", "adjacent", "extension"}
# Legacy stance vocabulary admissible in 06/07/08 only; rejected for
# subcorpus 09 per Round-12 closure of Codex Round-11 [P2].
LEGACY_SOURCE_STANCES = {
    "theoretical",
    "practitioner",
    "mixed",
}
ALLOWED_SOURCE_STANCE = {
    # Legacy {theoretical, practitioner, mixed} removed from
    # ALLOWED_SOURCE_STANCE; replaced by per-subcorpus vocabularies for
    # 06/07/08.
    # v3 plan vocabulary required by AC-35 / AC-39 for subcorpus 09.
    "primary-cfa",
    "primary-cochrane",
    "primary-pedersen",
    "supporting-only",
    # v4 plan vocabulary required by AC-50 / AC-51 for subcorpus 05.
    # primary-damodaran: card's Primary raw source is the Damodaran
    # Investment Valuation PDF; the sole stance admissible on 05 cards
    # (the per-05-subcorpus FM006 branch rejects every other value).
    "primary-damodaran",
    # v5 plan vocabulary required by AC-67 / AC-68 for subcorpus 03.
    # primary-penman: card's Primary raw source is the Penman 5ed PDF.
    # Per the v5 DEC-2 hybrid policy, 03 cards may declare either
    # `primary-penman` (analytical / extension) or `primary-cfa`
    # (CFA-curriculum-anchored standards / mechanics); the per-03
    # FM006 branch rejects every other admissible value. Mirrors the
    # lint_cards.py extension (Round-17 manifest-mirrors-linter pattern).
    "primary-penman",
    # v10 plan vocabulary required by AC-1 for subcorpus 02 Economics.
    # primary-mwg: card's Primary raw source is the Mas-Colell+Whinston+
    # Green Microeconomic Theory PDF (used by 02 micro-foundation cards
    # and 02 utility-theory bridge cards per resolved DEC-4).
    # primary-romer: card's Primary raw source is Romer's Advanced
    # Macroeconomics 5ed PDF (used by 02 macro-foundation cards).
    # Per the v10 FRA-mirror tri-anchor design, 02 cards declare one of
    # `{primary-cfa, primary-mwg, primary-romer, primary-cfa-notes}`; the
    # per-02 FM006 branch rejects every other value including
    # `supporting-only` (excluded for FRA-pattern parity). Mirrors the
    # lint_cards.py extension (Round-17 manifest-mirrors-linter pattern).
    "primary-mwg",
    "primary-romer",
    # v11 plan vocabulary required by AC-2 for subcorpus 11 Risk Management.
    # primary-mcneil: card's Primary raw source is the McNeil+Frey+Embrechts
    # Quantitative Risk Management 2015 Revised Edition PDF. Per the v11
    # FRA-mirror bi-anchor design (mirroring v5 FRA's primary-penman +
    # primary-cfa pair, extended with primary-cfa-notes for Batch 1), 11
    # cards may declare one of `{primary-cfa, primary-mcneil,
    # primary-cfa-notes}`; the per-11 FM006 branch rejects every other
    # value. Crepey is supporting-only on 11 (matrix authorizes Crepey
    # for 06,11 so cards may cite Crepey in `Supporting sources:`, but
    # `primary-crepey` stance is rejected on 11). Mirrors the lint_cards.py
    # extension (Round-17 manifest-mirrors-linter pattern).
    "primary-mcneil",
    # Behavioral Finance subcorpus 10 stance vocabulary (see
    # `_corpus_planning/08_subcorpus_10_stance_vocabulary.md` for the
    # authoritative tetra-anchor design; mirrors the lint_cards.py
    # extension per the manifest-mirrors-linter defense-in-depth pattern).
    # primary-shleifer: card's Primary raw source is Shleifer 2000
    # Inefficient Markets PDF (noise-trader / limits-of-arbitrage /
    # sentiment-driven mispricing anchor for academic-theory cards).
    # primary-gennaioli-shleifer: card's Primary raw source is the
    # Gennaioli + Shleifer 2018 A Crisis of Beliefs PDF (diagnostic-
    # expectations / belief-driven-crisis anchor for narrative-empirical
    # crisis-postmortem cards). Subcorpus 10 cards declare one of
    # `{primary-shleifer, primary-gennaioli-shleifer, primary-cfa,
    # primary-cfa-notes}`; the per-10 FM006 branch rejects every other
    # value. Hart+Mas-Colell is supporting-source-only on 10 (matrix
    # row is `primary_or_supporting: supporting` so
    # `primary-hart-mascolell` is rejected globally per CITE-009).
    "primary-shleifer",
    "primary-gennaioli-shleifer",
    # CFA_note_2 vocabulary: card's Primary raw source is the OCR'd
    # CFA personal-notes PDF (`notes/CFA_note_2.ocr.pdf`). Admissible
    # across the multi-topic subcorpora listed in that source-matrix
    # row (01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 17). Mirrors the linter.
    "primary-cfa-notes",
    # v14 plan vocabulary required by AC-5 for subcorpus 01
    # Quantitative Methods extension (CB-Arb synthesis capstone).
    # The 5 stance values below pair with the 5 GOOD-rated
    # `01_Quantitative_Methods/` PDFs (ESL / Tsay TSA 3e / Wooldridge
    # Intro 8e / Greene 8e Global / ISLP 2e Python). The per-01 FM006
    # branch admits `{primary-cfa, primary-cfa-notes, primary-esl,
    # primary-tsay, primary-wooldridge, primary-greene, primary-isl}`
    # under least-privilege coupling (Wooldridge Cross/Panel 2e SCAN
    # is NOT a primary anchor; cards declaring `primary-wooldridge`
    # must cite Wooldridge Intro 8e). Mirrors the linter.
    "primary-esl",
    "primary-tsay",
    "primary-wooldridge",
    "primary-greene",
    "primary-isl",
    # Per-subcorpus stance vocabularies for 06/07/08 (inventory-exact).
    # Philips / Thorp+Kassouf / Zubulake are not admitted because their
    # source-matrix rows are `primary_or_supporting: supporting`. Koziol
    # is `primary` in the matrix but unused; reserved for future re-admission.
    "primary-hull",
    "primary-lando",
    "primary-brigo",
    "primary-crepey",
    "primary-glasserman",
    "primary-calamos",
    "primary-despiegeleer",
    "primary-anduquan",
    "primary-anduquan-3ed",
    "primary-csrc",
    "primary-lianhe-research",
    "primary-nafmii-dajia",
    "primary-sse-szse",
    "primary-sjtu-antai",
    "primary-hkex",
}

CFA_NOTES_PDF = "notes/CFA_note_2.ocr.pdf"

CFA_COMBINED_PDF = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
COCHRANE_PDF = (
    "09_Portfolio_Management_and_Asset_Pricing/"
    "Cochrane_2005_Asset_Pricing_Revised.pdf"
)
PEDERSEN_PDF = (
    "09_Portfolio_Management_and_Asset_Pricing/"
    "Pedersen_2015_Efficiently_Inefficient.pdf"
)
DAMODARAN_PDF = (
    "05_Equity/"
    "Damodaran_Investment_Valuation_4ed.pdf"
)
HULL_PDF = (
    "Convertible_Bonds/classic_pricing_books_english/"
    "Hull_Options_Futures_and_Other_Derivatives.pdf"
)
LANDO_PDF = (
    "Convertible_Bonds/classic_pricing_books_english/"
    "Lando_Credit_Risk_Modeling_Theory_and_Applications.pdf"
)
BRIGO_MERCURIO_PDF = (
    "06_Fixed_Income_and_Credit/"
    "Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf"
)
CREPEY_PDF = (
    "06_Fixed_Income_and_Credit/"
    "Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf"
)
GLASSERMAN_PDF = (
    "Convertible_Bonds/classic_pricing_books_english/"
    "Glasserman_2003_Monte_Carlo_Methods_in_Financial_Engineering.pdf"
)
CALAMOS_PDF = (
    "Convertible_Bonds/classic_books_CB_english/"
    "Calamos_2003_Convertible_Arbitrage.pdf"
)
DESPIEGELEER_PDF = (
    "Convertible_Bonds/classic_books_CB_english/"
    "DeSpiegeleer_Schoutens_VanHulle_2014_Handbook_of_Hybrid_Securities.pdf"
)
KOZIOL_PDF = (
    "Convertible_Bonds/classic_pricing_books_english/"
    "Koziol_2004_Valuation_of_Convertible_Bonds_Strategic_Investors.pdf"
)
PHILIPS_PDF = (
    "Convertible_Bonds/classic_books_CB_english/"
    "Philips_1997_Convertible_Bond_Markets.pdf"
)
THORP_KASSOUF_PDF = (
    "Convertible_Bonds/classic_books_CB_english/"
    "Thorp_Kassouf_1967_Beat_the_Market.pdf"
)
ZUBULAKE_PDF = (
    "Convertible_Bonds/classic_books_CB_english/"
    "Zubulake_Complete_Guide_to_Convertible_Securities_Worldwide.pdf"
)
ANDUQUAN_PDF = (
    "Convertible_Bonds/targeted_books_Chinese/"
    "安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf"
)
ANDUQUAN_3ED_PDF = (
    "Convertible_Bonds/targeted_books_Chinese/"
    "可转债投资魔法书”三线—复式”策略(第3版) (安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
)
CSRC_STANDARD_60_PDF = (
    "20_Chinese_Convertible_Bonds_Research/exchange_rules/CSRC/"
    "csrc-disclosure-standard-no-60.pdf"
)
LIANHE_2025_PDF = (
    "20_Chinese_Convertible_Bonds_Research/sell_side_research/Lianhe/"
    "lianhe-cb-risk-reconstruction-2025.pdf"
)
NAFMII_DAJIA_2024_PDF = (
    "20_Chinese_Convertible_Bonds_Research/sell_side_research/NAFMII_Dajia/"
    "dajia-cb-credit-risk-immune-2024.pdf"
)
SSE_COMPILATION_PDF = (
    "20_Chinese_Convertible_Bonds_Research/exchange_rules/SSE/"
    "sse-cb-rules-compilation.pdf"
)
SZSE_RULE_PDF = (
    "20_Chinese_Convertible_Bonds_Research/exchange_rules/SZSE/"
    "szse-cb-trading-rules-2022.pdf"
)
SJTU_ANTAI_2014_PDF = (
    "20_Chinese_Convertible_Bonds_Research/academic_papers/SJTU_Antai/"
    "zhang-feng-cb-investment-strategy-2014.pdf"
)
HKEX_CH16_PDF = (
    "20_Chinese_Convertible_Bonds_Research/offshore_HKEX/"
    "hkex-mb-listing-rules-ch16-convertible-equity.pdf"
)
HKEX_CH28_PDF = (
    "20_Chinese_Convertible_Bonds_Research/offshore_HKEX/"
    "hkex-mb-listing-rules-ch28-convertible-debt.pdf"
)
SUBCORPUS_06_PRIMARIES = frozenset({
    CFA_COMBINED_PDF, HULL_PDF, LANDO_PDF, BRIGO_MERCURIO_PDF, CREPEY_PDF,
})
SUBCORPUS_07_PRIMARIES = frozenset({
    CFA_COMBINED_PDF, HULL_PDF, GLASSERMAN_PDF,
})
SUBCORPUS_08_PRIMARIES = frozenset({
    HULL_PDF, LANDO_PDF, GLASSERMAN_PDF,
    CALAMOS_PDF, DESPIEGELEER_PDF, ANDUQUAN_PDF,
    ANDUQUAN_3ED_PDF, CSRC_STANDARD_60_PDF,
    LIANHE_2025_PDF, NAFMII_DAJIA_2024_PDF,
    SSE_COMPILATION_PDF, SZSE_RULE_PDF,
    SJTU_ANTAI_2014_PDF,
    HKEX_CH16_PDF, HKEX_CH28_PDF,
})
PENMAN_PDF = (
    "03_Financial_Reporting_Analysis/"
    "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
)
MWG_PDF = (
    "02_Economics/"
    "MasColell_Whinston_Green_1995_Microeconomic_Theory.pdf"
)
ROMER_PDF = (
    "02_Economics/"
    "Romer_Advanced_Macroeconomics_5ed.pdf"
)
MCNEIL_PDF = (
    "11_Risk_Management/"
    "McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf"
)
# v14 plan per-01 v7+ CB-arb extension PDF constants (defense-in-depth
# mirror of lint_cards.py). FM006 coupling enforces stance↔PDF pairing.
ESL_PDF = (
    "01_Quantitative_Methods/"
    "ESLII_print12_toc.pdf"
)
TSAY_TSA_PDF = (
    "01_Quantitative_Methods/"
    "Analysis of Financial Time Series.pdf"
)
TSAY_MULTIVARIATE_PDF = (
    "01_Quantitative_Methods/"
    "Multivariate Time Series Analysis "
    "(Ruey S. Tsay) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
)
WOOLDRIDGE_INTRO_PDF = (
    "01_Quantitative_Methods/"
    "Introductory Econometrics A Modern Approach, 8e "
    "(Jeffrey M. Wooldridge) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
)
GREENE_PDF = (
    "01_Quantitative_Methods/"
    "William H. Greene - Econometric Analysis Global Edition "
    "(2019, Pearson-prentice Hall) - libgen.li.pdf"
)
ISLP_PDF = (
    "01_Quantitative_Methods/"
    "ISLP_website.pdf"
)
SHLEIFER_PDF = (
    "10_Behavioral_Finance/"
    "Shleifer_2000_Inefficient_Markets.pdf"
)
GENNAIOLI_SHLEIFER_PDF = (
    "10_Behavioral_Finance/"
    "Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf"
)
def _split_frontmatter(text: str) -> tuple[Optional[dict], str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    raw = text[4:end]
    body = text[end + 5:]

    fields: dict[str, str] = {}
    current_key: Optional[str] = None
    accumulator: list[str] = []
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z][A-Za-z_\- ]+):\s*(.*)$", line)
        if m and m.group(1).strip() in FRONTMATTER_FIELDS:
            if current_key is not None:
                fields[current_key] = "; ".join(s for s in accumulator if s).strip()
            current_key = m.group(1).strip()
            accumulator = [m.group(2).strip()] if m.group(2).strip() else []
        elif current_key is not None:
            cont = line.strip()
            if not cont:
                continue
            bullet = re.match(r"^[-*]\s+(.*)$", cont)
            if bullet:
                accumulator.append(bullet.group(1).strip())
            else:
                if accumulator:
                    accumulator[-1] = (accumulator[-1] + " " + cont).strip()
                else:
                    accumulator.append(cont)
    if current_key is not None:
        fields[current_key] = "; ".join(s for s in accumulator if s).strip()
    return fields, body


_HEADING_RE = re.compile(r"^(#{2,6})\s+(.+?)\s*$", re.MULTILINE)


def _extract_headings(body: str, max_headings: int = 50) -> list[str]:
    out: list[str] = []
    for m in _HEADING_RE.finditer(body):
        text = m.group(2).strip()
        text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
        text = re.sub(r"`([^`]+)`", r"\1", text)
        out.append(text)
        if len(out) >= max_headings:
            break
    return out


def _extract_referenced_paths(text: str) -> list[str]:
    paths: set[str] = set()
    for m in re.finditer(
        r"`([\w./_-]+\.(?:md|pdf|py|sh|toml|json|sqlite|txt))`", text,
    ):
        paths.add(m.group(1))
    for m in re.finditer(
        r"\b((?:references|\.claude/knowledge|\.claude/skills|\.claude/hooks|"
        r"plans|tools|scripts|tests|configs|results|"
        r"Convertible_Bonds|CFA_Program_Curriculum|"
        r"_corpus_planning)/[\w./_\-]+\.\w{1,5})\b", text,
    ):
        paths.add(m.group(1))
    return sorted(paths)


def _epub_in_text(text: str) -> Optional[str]:
    m = re.search(r"\b[\w./_\-一-鿿（）()]*\.epub\b", text)
    return m.group(0) if m else None


_SUBCORPORA_TOKEN_RE = re.compile(r"[,\s]+")


def _parse_subcorpora_cell(cell: str) -> set[str]:
    raw = cell.strip().strip("`").strip()
    if not raw:
        return set()
    return {tok for tok in _SUBCORPORA_TOKEN_RE.split(raw) if tok}


def _load_source_matrix(repo_root: Path) -> dict:
    matrix_path = repo_root / "_corpus_planning" / "05_source_matrix.md"
    if not matrix_path.exists():
        return {}
    rows: dict[str, dict] = {}
    for line in matrix_path.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().split("|")[1:-1]]
        if len(cells) < 9:
            continue
        path_cell = cells[0].strip()
        if path_cell.startswith("`") and path_cell.endswith("`"):
            path_cell = path_cell[1:-1]
        if path_cell in ("path", "------") or path_cell.startswith("---") or not path_cell:
            continue
        rows[path_cell] = {
            "format": cells[1],
            "edition": cells[2],
            "audit_rating": cells[3],
            "citation_method": cells[4],
            "quotable": cells[5],
            "primary_or_supporting": cells[6],
            "cfa_relevance_hint": cells[7],
            "source_sha256": cells[8].strip("`"),
            "subcorpora": (
                _parse_subcorpora_cell(cells[9]) if len(cells) >= 10 else set()
            ),
        }
    return rows


def _is_auxiliary(name: str) -> bool:
    return (
        name.startswith("_")
        or name == "README.md"
        or name == "INDEX.md"
    )


def _scan_cards(knowledge_root: Path, src_matrix: dict) -> list[dict]:
    rows: list[dict] = []
    for md_path in sorted(knowledge_root.rglob("*.md")):
        if _is_auxiliary(md_path.name):
            continue
        relpath = md_path.relative_to(knowledge_root.parent.parent)
        rows.append(_card_row(md_path, relpath, src_matrix, is_index=False))
    return rows


_SOURCE_PATH_RE = re.compile(
    r"([\w./_\-一-鿿（）()\s&,"
    r"—“”"  # em dash, curly double quotes
    r"　-〿"  # CJK symbols & punctuation (、 etc.)
    r"＀-￯"  # halfwidth/fullwidth forms (： ， etc.)
    r"]+\.(?:pdf|epub))",
    re.UNICODE,
)
_SUBCORPUS_DIR_RE = re.compile(r"^(\d{2})_[a-z][a-z0-9_]*$")


def _extract_cited_source_paths(citation_blob: str) -> list[str]:
    """Pull source paths out of `Primary raw source:` / `Supporting sources:` blob."""
    paths: list[str] = []
    if not citation_blob:
        return paths
    for piece in re.split(r";\s*", citation_blob):
        piece = piece.strip()
        if not piece or piece in ("-", "none", "None", "n/a"):
            continue
        m = _SOURCE_PATH_RE.match(piece)
        if m:
            path = m.group(1).strip()
            if path not in paths:
                paths.append(path)
    return paths


def _resolve_card_source_hashes(
    fm: dict, src_matrix: dict
) -> tuple[list[dict], list[dict]]:
    """For each cited source in the card's frontmatter, return matrix metadata.

    Returns `(resolved, unresolved)`.

    `resolved` entries have `path`, `recorded_sha256`, `audit_rating`,
    `quotable`, `primary_or_supporting`, plus `role` (`primary` or
    `supporting`). `unresolved` entries are cited paths that are NOT
    listed in the source matrix; each entry has `path` and `role`. The
    caller MUST surface unresolved paths as a validation error — the
    source-eligibility gate's contract is "every cited path is
    matrix-listed", and silently dropping unresolved paths would let
    typo'd or unlisted PDFs publish with empty `source_sha256`.
    """
    resolved: list[dict] = []
    unresolved: list[dict] = []
    primary = fm.get("Primary raw source", "")
    for p in _extract_cited_source_paths(primary):
        row = src_matrix.get(p)
        if row is not None:
            resolved.append({
                "path": p,
                "role": "primary",
                "recorded_sha256": row.get("source_sha256", ""),
                "audit_rating": row.get("audit_rating", ""),
                "quotable": row.get("quotable", ""),
                "primary_or_supporting": row.get("primary_or_supporting", ""),
                "authorized_subcorpora": sorted(row.get("subcorpora", set())),
            })
        else:
            unresolved.append({"path": p, "role": "primary"})
    supporting = fm.get("Supporting sources", "")
    for p in _extract_cited_source_paths(supporting):
        row = src_matrix.get(p)
        if row is not None:
            resolved.append({
                "path": p,
                "role": "supporting",
                "recorded_sha256": row.get("source_sha256", ""),
                "audit_rating": row.get("audit_rating", ""),
                "quotable": row.get("quotable", ""),
                "primary_or_supporting": row.get("primary_or_supporting", ""),
                "authorized_subcorpora": sorted(row.get("subcorpora", set())),
            })
        else:
            unresolved.append({"path": p, "role": "supporting"})
    return resolved, unresolved


def _card_row(md_path: Path, relpath: Path, src_matrix: dict, *, is_index: bool) -> dict:
    text = md_path.read_text(encoding="utf-8")
    fm, body = _split_frontmatter(text)
    title_match = re.search(r"^#\s+(.+?)\s*$", body, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else md_path.stem
    title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title)

    parts = relpath.parts
    if len(parts) >= 3 and parts[0] == ".claude" and parts[1] == "knowledge":
        subcorpus = parts[2] if len(parts) >= 4 else "_root"
    else:
        subcorpus = "_root"

    headings = _extract_headings(body)
    referenced = _extract_referenced_paths(text)
    line_count = text.count("\n") + 1
    cited_sources, unresolved_sources = _resolve_card_source_hashes(
        fm or {}, src_matrix
    )

    return {
        "path": str(relpath).replace("\\", "/"),
        "name": md_path.stem,
        "subcorpus": subcorpus,
        "is_index": is_index,
        "title": title,
        "line_count": line_count,
        "frontmatter": fm or {},
        "headings": headings,
        "referenced_paths": referenced,
        "epub_hit_in_body": _epub_in_text(body),
        "cited_sources": cited_sources,
        "unresolved_sources": unresolved_sources,
    }


def _validate_rows(rows: list[dict]) -> list[str]:
    errors: list[str] = []
    for r in rows:
        if r["is_index"] or r["name"].startswith("_") or r["name"] == "README":
            continue
        fm = r["frontmatter"]
        primary = fm.get("Primary raw source", "")
        if ".epub" in primary.lower():
            errors.append(
                f"{r['path']}: Primary raw source cites EPUB ({primary}); "
                f"DEC-2 EPUB-blacklist forbids this"
            )
        supporting = fm.get("Supporting sources", "")
        if ".epub" in supporting.lower():
            errors.append(
                f"{r['path']}: Supporting sources cite EPUB; DEC-2 EPUB-blacklist "
                f"forbids this"
            )
        if r["epub_hit_in_body"]:
            errors.append(
                f"{r['path']}: card body mentions `{r['epub_hit_in_body']}`; "
                f"DEC-2 EPUB-blacklist forbids inline EPUB citations"
            )
        cfa_rel = fm.get("CFA Relevance", "").strip().lower()
        if cfa_rel and cfa_rel not in ALLOWED_CFA_RELEVANCE:
            errors.append(
                f"{r['path']}: `CFA Relevance: {cfa_rel}` not in {sorted(ALLOWED_CFA_RELEVANCE)}"
            )
        stance = fm.get("Source Stance", "").strip().lower()
        if stance and stance not in ALLOWED_SOURCE_STANCE:
            errors.append(
                f"{r['path']}: `Source Stance: {stance}` not in {sorted(ALLOWED_SOURCE_STANCE)}"
            )
        elif stance:
            primary_for_role = fm.get("Primary raw source", "")
            if stance == "primary-cfa":
                if CFA_COMBINED_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-cfa` requires "
                        f"`Primary raw source` to cite `{CFA_COMBINED_PDF}` "
                        f"(the CFA L1 combined PDF); got "
                        f"`{primary_for_role.strip()}`"
                    )
                # The "primary-cfa reserved for non-
                # extension" check is 09-specific.
                primary_cfa_sub_dir = r.get("subcorpus", "")
                primary_cfa_sub_match = (
                    _SUBCORPUS_DIR_RE.match(primary_cfa_sub_dir)
                    if primary_cfa_sub_dir else None
                )
                primary_cfa_sub_num = (
                    primary_cfa_sub_match.group(1) if primary_cfa_sub_match else None
                )
                if primary_cfa_sub_num == "09" and cfa_rel == "extension":
                    errors.append(
                        f"{r['path']}: subcorpus 09 `Source Stance: primary-cfa` "
                        f"is reserved for non-extension cards; extension cards "
                        f"use primary-cochrane or primary-pedersen per "
                        f"DEC-16/17; got `CFA Relevance: extension`"
                    )
            elif stance == "primary-cochrane":
                if cfa_rel != "extension":
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-cochrane` is "
                        f"reserved for `CFA Relevance: extension` cards (DEC-16); "
                        f"got `CFA Relevance: {cfa_rel}`"
                    )
                if COCHRANE_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-cochrane` requires "
                        f"`Primary raw source` to cite `{COCHRANE_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-pedersen":
                if cfa_rel != "extension":
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-pedersen` is "
                        f"reserved for `CFA Relevance: extension` cards (DEC-17); "
                        f"got `CFA Relevance: {cfa_rel}`"
                    )
                if PEDERSEN_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-pedersen` requires "
                        f"`Primary raw source` to cite `{PEDERSEN_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-damodaran":
                if DAMODARAN_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-damodaran` requires "
                        f"`Primary raw source` to cite `{DAMODARAN_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-penman":
                if PENMAN_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-penman` requires "
                        f"`Primary raw source` to cite `{PENMAN_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-mwg":
                if MWG_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-mwg` requires "
                        f"`Primary raw source` to cite `{MWG_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-romer":
                if ROMER_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-romer` requires "
                        f"`Primary raw source` to cite `{ROMER_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-mcneil":
                if MCNEIL_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-mcneil` requires "
                        f"`Primary raw source` to cite `{MCNEIL_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-shleifer":
                if SHLEIFER_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-shleifer` requires "
                        f"`Primary raw source` to cite `{SHLEIFER_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-gennaioli-shleifer":
                if GENNAIOLI_SHLEIFER_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-gennaioli-shleifer` requires "
                        f"`Primary raw source` to cite `{GENNAIOLI_SHLEIFER_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-cfa-notes":
                if CFA_NOTES_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-cfa-notes` requires "
                        f"`Primary raw source` to cite `{CFA_NOTES_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-esl":
                if ESL_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-esl` requires "
                        f"`Primary raw source` to cite `{ESL_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-tsay":
                if TSAY_TSA_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-tsay` requires "
                        f"`Primary raw source` to cite `{TSAY_TSA_PDF}` "
                        f"(Tsay 3e Analysis of Financial Time Series; the v14 "
                        f"CB-arb `primary-tsay` stance maps to Tsay TSA 3e only "
                        f"— Tsay Multivariate is supporting-only per the v14 "
                        f"AC-5 least-privilege coupling); got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-wooldridge":
                if WOOLDRIDGE_INTRO_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-wooldridge` requires "
                        f"`Primary raw source` to cite `{WOOLDRIDGE_INTRO_PDF}` "
                        f"(Wooldridge Intro Econometrics 8e; Wooldridge "
                        f"Cross/Panel 2e is SCAN-row non-quotable per the SCAN "
                        f"row policy); got `{primary_for_role.strip()}`"
                    )
            elif stance == "primary-greene":
                if GREENE_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-greene` requires "
                        f"`Primary raw source` to cite `{GREENE_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-isl":
                if ISLP_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-isl` requires "
                        f"`Primary raw source` to cite `{ISLP_PDF}` (ISLP 2e "
                        f"Python edition; DEC-6 Python-canonical); got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-hull":
                if HULL_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-hull` requires "
                        f"`Primary raw source` to cite `{HULL_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-lando":
                if LANDO_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-lando` requires "
                        f"`Primary raw source` to cite `{LANDO_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-brigo":
                if BRIGO_MERCURIO_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-brigo` requires "
                        f"`Primary raw source` to cite `{BRIGO_MERCURIO_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-crepey":
                if CREPEY_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-crepey` requires "
                        f"`Primary raw source` to cite `{CREPEY_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-glasserman":
                if GLASSERMAN_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-glasserman` requires "
                        f"`Primary raw source` to cite `{GLASSERMAN_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-calamos":
                if CALAMOS_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-calamos` requires "
                        f"`Primary raw source` to cite `{CALAMOS_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-despiegeleer":
                if DESPIEGELEER_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-despiegeleer` requires "
                        f"`Primary raw source` to cite `{DESPIEGELEER_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-anduquan":
                if ANDUQUAN_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-anduquan` requires "
                        f"`Primary raw source` to cite `{ANDUQUAN_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-anduquan-3ed":
                if ANDUQUAN_3ED_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-anduquan-3ed` requires "
                        f"`Primary raw source` to cite `{ANDUQUAN_3ED_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-csrc":
                if CSRC_STANDARD_60_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-csrc` requires "
                        f"`Primary raw source` to cite `{CSRC_STANDARD_60_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-lianhe-research":
                if LIANHE_2025_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-lianhe-research` requires "
                        f"`Primary raw source` to cite `{LIANHE_2025_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-nafmii-dajia":
                if NAFMII_DAJIA_2024_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-nafmii-dajia` requires "
                        f"`Primary raw source` to cite `{NAFMII_DAJIA_2024_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-sse-szse":
                if (SSE_COMPILATION_PDF not in primary_for_role
                        and SZSE_RULE_PDF not in primary_for_role):
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-sse-szse` requires "
                        f"`Primary raw source` to cite either `{SSE_COMPILATION_PDF}` "
                        f"or `{SZSE_RULE_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-sjtu-antai":
                if SJTU_ANTAI_2014_PDF not in primary_for_role:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-sjtu-antai` requires "
                        f"`Primary raw source` to cite `{SJTU_ANTAI_2014_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "primary-hkex":
                if (HKEX_CH16_PDF not in primary_for_role
                        and HKEX_CH28_PDF not in primary_for_role):
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-hkex` requires "
                        f"`Primary raw source` to cite either `{HKEX_CH16_PDF}` "
                        f"or `{HKEX_CH28_PDF}`; got "
                        f"`{primary_for_role.strip()}`"
                    )
            elif stance == "supporting-only":
                # `supporting-only` semantics are subcorpus-aware.
                # 09 retains the existing CFA-combined-PDF-required semantics
                # (the v3 source-role map's DEC-16 / DEC-17 contract). 06 / 07
                # / 08 supporting-only semantics are enforced by their
                # respective per-subcorpus FM006 branches further below.
                supporting_sub_dir = r.get("subcorpus", "")
                supporting_sub_match = (
                    _SUBCORPUS_DIR_RE.match(supporting_sub_dir)
                    if supporting_sub_dir else None
                )
                supporting_sub_num = (
                    supporting_sub_match.group(1) if supporting_sub_match else None
                )
                if supporting_sub_num == "09":
                    if cfa_rel == "extension":
                        errors.append(
                            f"{r['path']}: subcorpus 09 `Source Stance: "
                            f"supporting-only` is reserved for CFA-core "
                            f"cards; extension cards must declare "
                            f"`Source Stance: primary-cochrane` or "
                            f"`Source Stance: primary-pedersen` per "
                            f"DEC-16/17 and the 09 source-role map; got "
                            f"`CFA Relevance: extension`"
                        )
                    if (COCHRANE_PDF in primary_for_role
                            or PEDERSEN_PDF in primary_for_role):
                        errors.append(
                            f"{r['path']}: subcorpus 09 `Source Stance: "
                            f"supporting-only` forbids Cochrane / Pedersen "
                            f"as `Primary raw source` (the 09 source-role "
                            f"map reserves those primaries for "
                            f"primary-cochrane / primary-pedersen extension "
                            f"cards per DEC-16/17); supporting-only 09 cards "
                            f"anchor on the CFA L1 combined PDF. Got "
                            f"`{primary_for_role.strip()}`"
                        )
                    if CFA_COMBINED_PDF not in primary_for_role:
                        errors.append(
                            f"{r['path']}: subcorpus 09 `Source Stance: "
                            f"supporting-only` requires `Primary raw source` "
                            f"to cite `{CFA_COMBINED_PDF}`; got "
                            f"`{primary_for_role.strip()}`"
                        )

        # FM006 per-subcorpus enforcement: independent of `Source Stance`.
        # Round 11 closes the legacy-stance bypass surfaced by Codex
        # Round-10 review. The 09 source-role map reserves Cochrane /
        # Pedersen Primary anchors for extension cards (DEC-16/17); the
        # check fires regardless of stance value (legacy mixed/theoretical/
        # practitioner or v3 primary-cfa/etc.).
        sub_dir = r.get("subcorpus", "")
        sub_match = _SUBCORPUS_DIR_RE.match(sub_dir) if sub_dir else None
        sub_num = sub_match.group(1) if sub_match else None
        if sub_num == "09":
            # Round-12 closure of Codex Round-11 [P2]: subcorpus 09
            # mandates the v3 stance vocabulary per `_source_role_map.md`.
            # Legacy stances remain admissible globally (06/07/08 still
            # use them) but bypass the per-stance FM006 chain and the
            # per-09-subcorpus primary-PDF check, so they must be
            # rejected here at the manifest level too.
            if stance in LEGACY_SOURCE_STANCES:
                errors.append(
                    f"{r['path']}: subcorpus 09 requires v3 stance "
                    f"vocabulary (primary-cfa / primary-cochrane / "
                    f"primary-pedersen / supporting-only) per "
                    f"`_source_role_map.md`; got legacy "
                    f"`Source Stance: {stance}` (legacy stances remain "
                    f"allowed in 06/07/08 only)"
                )
            primary_for_sub = fm.get("Primary raw source", "")
            if cfa_rel != "extension":
                if COCHRANE_PDF in primary_for_sub:
                    errors.append(
                        f"{r['path']}: subcorpus 09 reserves the Cochrane "
                        f"primary anchor for `CFA Relevance: extension` "
                        f"cards (per DEC-16); got `CFA Relevance: {cfa_rel}` "
                        f"with `{COCHRANE_PDF}` as Primary raw source"
                    )
                if PEDERSEN_PDF in primary_for_sub:
                    errors.append(
                        f"{r['path']}: subcorpus 09 reserves the Pedersen "
                        f"primary anchor for `CFA Relevance: extension` "
                        f"cards (per DEC-17); got `CFA Relevance: {cfa_rel}` "
                        f"with `{PEDERSEN_PDF}` as Primary raw source"
                    )
        if sub_num == "05":
            # v4 AC-51 per-05-subcorpus stance vocabulary enforcement
            # (manifest defense-in-depth mirror of the lint_cards.py
            # per-05 branch). The 05 source-role map mandates
            # `Source Stance: primary-damodaran` on every 05 card; the
            # per-05 branch rejects every other admissible value (legacy
            # `theoretical`/`practitioner`/`mixed` from 06/07/08, AND v3
            # `primary-cfa`/`primary-cochrane`/`primary-pedersen`/
            # `supporting-only` from 09). Mirrors the v3 Round-12
            # per-09-subcorpus discipline.
            if stance and stance not in {"primary-damodaran", "primary-cfa-notes"}:
                errors.append(
                    f"{r['path']}: subcorpus 05 requires `Source Stance` ∈ "
                    f"{{primary-damodaran, primary-cfa-notes}} per "
                    f"`_source_role_map.md` (primary-cfa-notes is admissible "
                    f"because the source matrix authorizes "
                    f"`notes/CFA_note_2.ocr.pdf` for 05); got "
                    f"`Source Stance: {stance}` "
                    f"(legacy `theoretical`/`practitioner`/`mixed` remain "
                    f"allowed in 06/07/08; v3 `primary-cfa`/"
                    f"`primary-cochrane`/`primary-pedersen`/"
                    f"`supporting-only` remain allowed in 09; both sets "
                    f"are rejected on 05)"
                )
        if sub_num == "03":
            # v5 AC-68 per-03-subcorpus stance vocabulary enforcement
            # (manifest defense-in-depth mirror of the lint_cards.py
            # per-03 branch). The 03 source-role map applies the v5
            # DEC-2 hybrid policy: admissible stances on 03 cards are
            # `primary-penman` (analytical / extension cards anchored
            # on Penman 5ed) and `primary-cfa` (CFA-curriculum-anchored
            # standards / mechanics cards). Every other admissible
            # value is rejected on 03 (legacy stances from 06/07/08, v3
            # stances from 09, v4 stance from 05). Mirrors the v3
            # Round-12 per-09 and v4 per-05 discipline.
            if stance and stance not in {
                "primary-penman", "primary-cfa", "primary-cfa-notes",
            }:
                errors.append(
                    f"{r['path']}: subcorpus 03 requires `Source Stance` "
                    f"∈ {{primary-penman, primary-cfa, primary-cfa-notes}} "
                    f"per the v5 DEC-2 hybrid policy in "
                    f"`_source_role_map.md` (primary-cfa-notes is admissible "
                    f"because the source matrix authorizes "
                    f"`notes/CFA_note_2.ocr.pdf` for 03); got "
                    f"`Source Stance: {stance}` "
                    f"(legacy `theoretical`/`practitioner`/`mixed` remain "
                    f"allowed in 06/07/08; v3 `primary-cochrane`/"
                    f"`primary-pedersen`/`supporting-only` remain allowed "
                    f"in 09; v4 `primary-damodaran` remains allowed in "
                    f"05; all are rejected on 03)"
                )
        if sub_num == "01":
            # v7 AC-1 per-01-subcorpus stance vocabulary enforcement;
            # v14 AC-5 extension admits the 5 CB-arb-synthesis stances
            # (primary-esl, primary-tsay, primary-wooldridge,
            # primary-greene, primary-isl) under least-privilege
            # coupling. Manifest defense-in-depth mirror of the
            # lint_cards.py per-01 branch.
            #
            # The 01 source-role map narrows admissible stances to the
            # 7-value set: primary-cfa-notes, primary-cfa, primary-esl,
            # primary-tsay, primary-wooldridge, primary-greene,
            # primary-isl. Every other admissible value is rejected on
            # 01 (legacy stances from 06/07/08, v3 stances from 09, v4
            # stance from 05, v5 stance from 03). Mirrors the v3
            # Round-12 per-09, v4 per-05, and v5 per-03 discipline.
            if stance and stance not in {
                "primary-cfa-notes", "primary-cfa",
                "primary-esl", "primary-tsay", "primary-wooldridge",
                "primary-greene", "primary-isl",
            }:
                errors.append(
                    f"{r['path']}: subcorpus 01 requires `Source Stance` "
                    f"∈ {{primary-cfa, primary-cfa-notes, primary-esl, "
                    f"primary-tsay, primary-wooldridge, primary-greene, "
                    f"primary-isl}} per the v14 plan's AC-5 audit-stance "
                    f"invariant in `_source_role_map.md`; got "
                    f"`Source Stance: {stance}` "
                    f"(legacy `theoretical`/`practitioner`/`mixed` remain "
                    f"allowed in 06/07/08; v3 `primary-cochrane`/"
                    f"`primary-pedersen`/`supporting-only` remain allowed "
                    f"in 09; v4 `primary-damodaran` remains allowed in "
                    f"05; v5 `primary-penman` remains allowed in 03; all "
                    f"are rejected on 01)"
                )
        if sub_num == "17":
            # v8 AC-0 per-17-subcorpus stance vocabulary enforcement
            # (Ethics & Professional Standards; manifest defense-in-depth
            # mirror of the lint_cards.py per-17 branch). The 17 source-
            # role map narrows admissible stances to `primary-cfa`
            # (default for Standards / Code / GIPS doctrine cards anchored
            # on CFA L1 Vol.6 Readings 56-60) and `primary-cfa-notes`
            # (reserved for application case cards anchored on
            # `notes/CFA_note_2.ocr.pdf` pp.115-117). Every other
            # admissible value is rejected on 17 (legacy stances from
            # 06/07/08, v3 stances from 09, v4 stance from 05, v5 stance
            # from 03). Mirrors the v7 AC-1 per-01 stance discipline.
            if stance and stance not in {
                "primary-cfa", "primary-cfa-notes",
            }:
                errors.append(
                    f"{r['path']}: subcorpus 17 requires `Source Stance` "
                    f"∈ {{primary-cfa, primary-cfa-notes}} per the v8 "
                    f"plan's AC-1 audit-stance invariant in "
                    f"`_source_role_map.md`; got "
                    f"`Source Stance: {stance}` "
                    f"(legacy `theoretical`/`practitioner`/`mixed` remain "
                    f"allowed in 06/07/08; v3 `primary-cochrane`/"
                    f"`primary-pedersen`/`supporting-only` remain allowed "
                    f"in 09; v4 `primary-damodaran` remains allowed in "
                    f"05; v5 `primary-penman` remains allowed in 03; all "
                    f"are rejected on 17)"
                )
        if sub_num == "02":
            # v10 AC-1 per-02-subcorpus stance vocabulary enforcement
            # (Economics; manifest defense-in-depth mirror of the
            # lint_cards.py per-02 branch per BL-20260504-marker-
            # resolution-check). The 02 source-role map applies the v10
            # FRA-mirror tri-anchor design: admissible stances are
            # `primary-cfa` (CFA L1 Vol.1-2 Economics readings),
            # `primary-mwg` (Mas-Colell+Whinston+Green micro-foundation
            # cards and utility-theory bridge cards per resolved DEC-4),
            # `primary-romer` (Romer Advanced Macroeconomics macro-
            # foundation cards), and `primary-cfa-notes` (notes/
            # CFA_note_2.ocr.pdf for cards anchored on personal-notes
            # economics chapters pp.90-99). Every other admissible value
            # is rejected on 02 (legacy stances from 06/07/08, v3 stances
            # from 09, v4 stance from 05, v5 stance from 03;
            # `supporting-only` excluded for FRA-pattern parity).
            if stance and stance not in {
                "primary-cfa", "primary-mwg", "primary-romer",
                "primary-cfa-notes",
            }:
                errors.append(
                    f"{r['path']}: subcorpus 02 requires `Source Stance` "
                    f"∈ {{primary-cfa, primary-mwg, primary-romer, "
                    f"primary-cfa-notes}} per the v10 plan's FRA-mirror "
                    f"tri-anchor design in `_source_role_map.md`; got "
                    f"`Source Stance: {stance}` "
                    f"(legacy `theoretical`/`practitioner`/`mixed` remain "
                    f"allowed in 06/07/08; v3 `primary-cochrane`/"
                    f"`primary-pedersen`/`supporting-only` remain allowed "
                    f"in 09; v4 `primary-damodaran` remains allowed in "
                    f"05; v5 `primary-penman` remains allowed in 03; all "
                    f"are rejected on 02; `supporting-only` is excluded "
                    f"for FRA-pattern parity)"
                )
            if stance == "primary-mwg":
                primary_for_sub = fm.get("Primary raw source", "")
                if MWG_PDF not in primary_for_sub:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-mwg` "
                        f"requires `Primary raw source` to cite "
                        f"`{MWG_PDF}`; got `{primary_for_sub.strip()}`"
                    )
            if stance == "primary-romer":
                primary_for_sub = fm.get("Primary raw source", "")
                if ROMER_PDF not in primary_for_sub:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-romer` "
                        f"requires `Primary raw source` to cite "
                        f"`{ROMER_PDF}`; got `{primary_for_sub.strip()}`"
                    )
        if sub_num == "11":
            # v11 AC-2 per-11-subcorpus stance vocabulary enforcement
            # (Risk Management; manifest defense-in-depth mirror of
            # lint_cards.py per-11 branch per BL-20260504-marker-
            # resolution-check). The 11 source-role map applies the v11
            # FRA-mirror bi-anchor design: admissible stances are
            # `primary-cfa` (CFA L1 Vol.6 risk-relevant readings),
            # `primary-mcneil` (McNeil+Frey+Embrechts QRM 2015 Revised
            # cards), and `primary-cfa-notes` (notes/CFA_note_2.ocr.pdf
            # pp.81-88 for Batch 1 mechanics cards). Every other
            # admissible value is rejected on 11 (legacy stances from
            # 06/07/08, v3 stances from 09, v4 stance from 05, v5 stance
            # from 03, v10 stances from 02; `primary-crepey` explicitly
            # excluded per the resolved per-11 stance vocabulary;
            # `supporting-only` excluded for FRA-pattern parity).
            if stance and stance not in {
                "primary-cfa", "primary-mcneil", "primary-cfa-notes",
            }:
                errors.append(
                    f"{r['path']}: subcorpus 11 requires `Source Stance` "
                    f"∈ {{primary-cfa, primary-mcneil, primary-cfa-notes}} "
                    f"per the v11 plan's FRA-mirror bi-anchor design in "
                    f"`_source_role_map.md`; got `Source Stance: {stance}` "
                    f"(legacy `theoretical`/`practitioner`/`mixed` remain "
                    f"allowed in 06/07/08; v3 `primary-cochrane`/"
                    f"`primary-pedersen`/`supporting-only` remain allowed "
                    f"in 09; v4 `primary-damodaran` remains allowed in "
                    f"05; v5 `primary-penman` remains allowed in 03; v10 "
                    f"`primary-mwg`/`primary-romer` remain allowed in 02; "
                    f"all are rejected on 11; `primary-crepey` is excluded "
                    f"per the resolved per-11 stance vocabulary (Crepey is "
                    f"supporting-only on 11); `supporting-only` is excluded "
                    f"for FRA-pattern parity)"
                )
            if stance == "primary-mcneil":
                primary_for_sub = fm.get("Primary raw source", "")
                if MCNEIL_PDF not in primary_for_sub:
                    errors.append(
                        f"{r['path']}: `Source Stance: primary-mcneil` "
                        f"requires `Primary raw source` to cite "
                        f"`{MCNEIL_PDF}`; got `{primary_for_sub.strip()}`"
                    )
        if sub_num == "10":
            # Per-subcorpus 10 stance vocabulary enforcement (Behavioral
            # Finance; manifest defense-in-depth mirror of lint_cards.py
            # per-10 branch). The 10 source-role map applies a
            # tetra-anchor design: admissible stances are
            # `primary-shleifer` (Shleifer 2000 Inefficient Markets),
            # `primary-gennaioli-shleifer` (Gennaioli + Shleifer 2018 A
            # Crisis of Beliefs), `primary-cfa` (admit-only-defensive),
            # and `primary-cfa-notes` (admit-only-defensive; the OCR
            # audit found zero anchorable behavioral chapters).
            # Every other admissible value is rejected on 10 (legacy
            # stances are rejected under the closed-vertical stance
            # policy; subcorpus-09 stances stay on 09, `primary-damodaran`
            # stays on 05, `primary-penman` stays on 03, subcorpus-02
            # stances stay on 02, `primary-mcneil` stays on 11;
            # `primary-hart-mascolell` excluded globally per CITE-009
            # because matrix row is `primary_or_supporting: supporting`;
            # `supporting-only` excluded for FRA-pattern parity).
            # Additionally, FM006-COUPLING enforces strict `startswith`
            # coupling between each admissible stance and its anchor
            # PDF path.
            if stance and stance not in {
                "primary-shleifer", "primary-gennaioli-shleifer",
                "primary-cfa", "primary-cfa-notes",
            }:
                errors.append(
                    f"{r['path']}: subcorpus 10 requires `Source Stance` "
                    f"∈ {{primary-shleifer, primary-gennaioli-shleifer, "
                    f"primary-cfa, primary-cfa-notes}} per the "
                    f"behavioral-finance tetra-anchor stance vocabulary "
                    f"in "
                    f"`_corpus_planning/08_subcorpus_10_stance_vocabulary.md`; "
                    f"got `Source Stance: {stance}` (legacy "
                    f"`theoretical`/`practitioner`/`mixed` are rejected "
                    f"under the closed-vertical stance policy; "
                    f"subcorpus-09 `primary-cochrane`/`primary-pedersen`/"
                    f"`supporting-only` remain allowed only in 09; "
                    f"`primary-damodaran` remains allowed only in 05; "
                    f"`primary-penman` remains allowed only in 03; "
                    f"subcorpus-02 `primary-mwg`/`primary-romer` remain "
                    f"allowed only in 02; `primary-mcneil` remains "
                    f"allowed only in 11; all are rejected on 10; "
                    f"`primary-hart-mascolell` is excluded globally per "
                    f"CITE-009; `supporting-only` is excluded for "
                    f"FRA-pattern parity)"
                )
            # FM006-COUPLING: per-10 startswith coupling for the 4
            # admissible stances. Stricter than the per-mcneil substring
            # `in` check above; forward-position coupling catches
            # path-prefix drift that substring containment would miss.
            primary_for_sub_raw = fm.get("Primary raw source", "").strip()
            _per_10_coupling = {
                "primary-shleifer": SHLEIFER_PDF,
                "primary-gennaioli-shleifer": GENNAIOLI_SHLEIFER_PDF,
                "primary-cfa": CFA_COMBINED_PDF,
                "primary-cfa-notes": CFA_NOTES_PDF,
            }
            expected_pdf = _per_10_coupling.get(stance)
            if expected_pdf and not primary_for_sub_raw.startswith(expected_pdf):
                errors.append(
                    f"{r['path']}: subcorpus 10 `Source Stance: {stance}` "
                    f"requires `Primary raw source` to START WITH "
                    f"`{expected_pdf}` (strict startswith FM006-COUPLING "
                    f"for the behavioral-finance stance vocabulary); "
                    f"got `{primary_for_sub_raw}`"
                )
        if sub_num == "06":
            # Per-06-subcorpus stance vocabulary enforcement (Fixed
            # Income & Credit; manifest defense-in-depth mirror of
            # lint_cards.py per-06 branch).
            allowed_06 = {
                "primary-cfa", "primary-hull", "primary-lando",
                "primary-brigo", "primary-crepey", "supporting-only",
            }
            if stance and stance not in allowed_06:
                errors.append(
                    f"{r['path']}: subcorpus 06 requires `Source Stance` "
                    f"∈ {{primary-cfa, primary-hull, primary-lando, "
                    f"primary-brigo, primary-crepey, supporting-only}} "
                    f"per the enforced 06 vocabulary in "
                    f"`_source_role_map.md`; got `Source Stance: {stance}`"
                )
            if stance == "supporting-only":
                if not any(pdf in primary_for_role for pdf in SUBCORPUS_06_PRIMARIES):
                    errors.append(
                        f"{r['path']}: subcorpus 06 `Source Stance: "
                        f"supporting-only` requires `Primary raw source` "
                        f"to cite one of the 06-admissible primary anchors "
                        f"(CFA L1 combined PDF / Hull / Lando / "
                        f"Brigo+Mercurio / Crepey+Bielecki+Brigo); got "
                        f"`{primary_for_role.strip()}`"
                    )
        if sub_num == "07":
            # Per-07-subcorpus stance vocabulary enforcement
            # (Derivatives & Volatility).
            allowed_07 = {
                "primary-cfa", "primary-hull", "primary-glasserman",
                "supporting-only",
            }
            if stance and stance not in allowed_07:
                errors.append(
                    f"{r['path']}: subcorpus 07 requires `Source Stance` "
                    f"∈ {{primary-cfa, primary-hull, primary-glasserman, "
                    f"supporting-only}} per the enforced "
                    f"vocabulary in `_source_role_map.md`; got "
                    f"`Source Stance: {stance}`"
                )
            if stance == "supporting-only":
                if not any(pdf in primary_for_role for pdf in SUBCORPUS_07_PRIMARIES):
                    errors.append(
                        f"{r['path']}: subcorpus 07 `Source Stance: "
                        f"supporting-only` requires `Primary raw source` "
                        f"to cite one of the 07-admissible primary anchors "
                        f"(CFA L1 combined PDF / Hull / Glasserman); got "
                        f"`{primary_for_role.strip()}`"
                    )
        if sub_num == "08":
            # Per-subcorpus 08 stance vocabulary enforcement (Convertible
            # Bonds, specialty drill; manifest defense-in-depth mirror).
            allowed_08 = {
                "primary-calamos", "primary-despiegeleer",
                "primary-hull", "primary-lando",
                "primary-glasserman", "primary-anduquan",
                "primary-anduquan-3ed", "primary-csrc",
                "primary-lianhe-research", "primary-nafmii-dajia",
                "primary-sse-szse", "primary-sjtu-antai",
                "primary-hkex",
                "supporting-only",
            }
            if stance and stance not in allowed_08:
                errors.append(
                    f"{r['path']}: subcorpus 08 requires `Source Stance` "
                    f"∈ {{primary-calamos, primary-despiegeleer, "
                    f"primary-hull, primary-lando, primary-glasserman, "
                    f"primary-anduquan, primary-anduquan-3ed, "
                    f"primary-csrc, primary-lianhe-research, "
                    f"primary-nafmii-dajia, primary-sse-szse, "
                    f"primary-sjtu-antai, primary-hkex, "
                    f"supporting-only}} "
                    f"per the finalized 08 vocabulary in "
                    f"`_corpus_planning/07_subcorpus_08_stance_vocabulary.md`; "
                    f"got `Source Stance: {stance}`"
                )
            if stance == "supporting-only":
                if not any(pdf in primary_for_role for pdf in SUBCORPUS_08_PRIMARIES):
                    errors.append(
                        f"{r['path']}: subcorpus 08 `Source Stance: "
                        f"supporting-only` requires `Primary raw source` "
                        f"to cite one of the 08-admissible primary anchors; "
                        f"got `{primary_for_role.strip()}`"
                    )
        for cited in r["cited_sources"]:
            role_label = ("Primary raw source" if cited["role"] == "primary"
                          else "Supporting sources")
            if cited.get("quotable", "").strip().lower() != "yes":
                errors.append(
                    f"{r['path']}: {role_label} cites `{cited['path']}` which is "
                    f"`quotable: {cited.get('quotable', '')}` in source matrix; "
                    f"non-quotable sources are forbidden (CLAUDE.md Critical Rule 4)"
                )
                continue
            authorized = cited.get("authorized_subcorpora", [])
            card_subcorpus = r.get("subcorpus", "")
            sub_match = _SUBCORPUS_DIR_RE.match(card_subcorpus) if card_subcorpus else None
            if sub_match is not None:
                sub_num = sub_match.group(1)
                if sub_num not in authorized:
                    errors.append(
                        f"{r['path']}: {role_label} cites `{cited['path']}` "
                        f"which is not authorized for subcorpus `{sub_num}`; "
                        f"the source matrix's `subcorpora` column lists "
                        f"{sorted(authorized) if authorized else '∅'} "
                        f"(mirrors lint_cards.py CITE-012; AC-14)"
                    )
                    continue
            matrix_role = cited.get("primary_or_supporting", "").strip().lower()
            if cited["role"] == "primary" and matrix_role == "supporting":
                errors.append(
                    f"{r['path']}: Primary raw source cites `{cited['path']}` "
                    f"which is `primary_or_supporting: supporting` in source matrix; "
                    f"supporting sources are allowed only in Supporting sources: "
                    f"(mirrors lint_cards.py CITE-009; AC-2)"
                )
                continue
            recorded = cited.get("recorded_sha256", "").strip()
            if not (len(recorded) == 64
                    and all(c in "0123456789abcdefABCDEF" for c in recorded)):
                shown = recorded[:80] if recorded else "(empty)"
                errors.append(
                    f"{r['path']}: {role_label} cites `{cited['path']}` whose "
                    f"matrix-recorded `source_sha256` is empty or malformed "
                    f"(`{shown}`); every cited `quotable: yes` source must record "
                    f"a 64-char hex SHA256 before the manifest can verify integrity "
                    f"(AC-2 / AC-9)"
                )
                continue
            rating = cited.get("audit_rating", "").strip()
            if rating and not (rating.startswith("OK")
                               or rating.startswith("GOOD")):
                errors.append(
                    f"{r['path']}: {role_label} cites `{cited['path']}` with "
                    f"audit_rating `{rating}`; only OK or GOOD audit ratings "
                    f"are quotable (mirrors lint_cards.py CITE-004; AC-1 / AC-9 — "
                    f"the manifest validator must enforce this even when "
                    f"--no-retraction-check is in effect)"
                )
        for unres in r.get("unresolved_sources", []):
            role_label = ("Primary raw source" if unres["role"] == "primary"
                          else "Supporting sources")
            errors.append(
                f"{r['path']}: {role_label} cites `{unres['path']}` which is "
                f"NOT listed in `_corpus_planning/05_source_matrix.md`; "
                f"every cited source must be matrix-listed before the "
                f"source-eligibility gate can verify it (AC-2)"
            )
    return errors


_OK_RATINGS = ("OK", "GOOD")


def _retraction_check(rows: list[dict], src_matrix: dict,
                      repo_root: Path) -> tuple[list[dict], set[str]]:
    """Return (retraction events, set of retracted card paths).

    Triggers retraction on three kinds of source-side change:
      - SHA mismatch (matrix-recorded SHA256 ≠ on-disk SHA256)
      - Source missing on disk (matrix says quotable: yes, but file is gone)
      - Source rating downgraded below OK/GOOD

    For each affected source, every card citing it (Primary or Supporting) is
    listed as retracted. The cards are also marked `deliverable_ready=false`
    in the manifest's `cards` table by the caller.
    """
    retracted: list[dict] = []
    affected_cards: set[str] = set()
    for path, mrow in src_matrix.items():
        if mrow.get("quotable", "").strip().lower() != "yes":
            continue
        recorded_hash = mrow.get("source_sha256", "").strip()
        rating = mrow.get("audit_rating", "")
        rating_first = rating.split()[0] if rating else ""
        full = repo_root / path
        triggers: list[tuple[str, dict]] = []
        if not full.exists():
            triggers.append(("source-missing", {
                "recorded_sha256": recorded_hash,
                "actual_sha256": "",
                "reason": "source file no longer exists on disk",
            }))
        elif recorded_hash and len(recorded_hash) == 64 \
                and all(c in "0123456789abcdefABCDEF" for c in recorded_hash):
            sha = hashlib.sha256(full.read_bytes()).hexdigest()
            if sha.lower() != recorded_hash.lower():
                triggers.append(("sha-mismatch", {
                    "recorded_sha256": recorded_hash,
                    "actual_sha256": sha,
                    "reason": "source SHA256 changed since matrix recorded it",
                }))
        if rating_first and rating_first not in _OK_RATINGS:
            triggers.append(("rating-downgrade", {
                "recorded_sha256": recorded_hash,
                "actual_sha256": "",
                "reason": f"source audit rating `{rating_first}` is below OK/GOOD",
            }))
        for trigger_kind, payload in triggers:
            for r in rows:
                fm = r["frontmatter"]
                if path in fm.get("Primary raw source", "") \
                        or path in fm.get("Supporting sources", ""):
                    retracted.append({
                        "card_path": r["path"],
                        "source_path": path,
                        "trigger": trigger_kind,
                        **payload,
                    })
                    affected_cards.add(r["path"])
    return retracted, affected_cards


def _build_sqlite(rows: list[dict], retracted_cards: set[str], db_tmp: Path) -> None:
    db_tmp.parent.mkdir(parents=True, exist_ok=True)
    if db_tmp.exists():
        db_tmp.unlink()
    conn = sqlite3.connect(db_tmp)
    conn.executescript(
        """
        CREATE TABLE cards (
            path TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            subcorpus TEXT NOT NULL,
            is_index INTEGER NOT NULL,
            title TEXT,
            line_count INTEGER,
            use_when TEXT,
            primary_raw_source TEXT,
            supporting_sources TEXT,
            repo_touchpoints TEXT,
            out_of_scope TEXT,
            version_family TEXT,
            cfa_relevance TEXT,
            source_stance TEXT,
            los TEXT,
            default_skill TEXT,
            also_relevant_skills TEXT,
            routing_tags TEXT,
            deliverable_ready TEXT,
            source_sha256 TEXT,
            cited_source_paths TEXT,
            headings TEXT,
            referenced_paths TEXT,
            node_type TEXT,
            edges TEXT
        );
        CREATE VIRTUAL TABLE cards_fts USING fts5(
            path UNINDEXED,
            name,
            title,
            use_when,
            primary_raw_source,
            supporting_sources,
            cfa_relevance,
            source_stance,
            los,
            headings,
            -- node_type is indexed so `MATCH 'node_type:Formula'` filters
            -- the corpus by the registered Node-type vocabulary
            -- (Concept | Definition | Formula | Mnemonic | Example | Section).
            node_type,
            -- `edges` is deliberately NOT indexed in FTS5: it is structured
            -- link metadata (JSON triplets of {type, target}), not prose, so
            -- full-text tokenization would yield noise. Edge queries go
            -- through the canonical `cards.edges` column instead.
            tokenize = "unicode61 remove_diacritics 1"
        );
        """
    )
    for r in rows:
        fm = r["frontmatter"]
        cited = r.get("cited_sources", [])
        source_hashes = "\n".join(c["recorded_sha256"] for c in cited if c["recorded_sha256"])
        cited_paths = "\n".join(c["path"] for c in cited)
        original_ready = fm.get("deliverable-ready", "").strip().lower()
        if r["path"] in retracted_cards:
            ready_value = "false"
        elif original_ready == "true":
            ready_value = "true"
        else:
            ready_value = original_ready
        node_type_raw = fm.get("Node type", "").strip()
        node_type_value = (
            node_type_raw if node_type_raw in NODE_TYPE_REGISTRY else NODE_TYPE_DEFAULT
        )
        edges_value = json.dumps(parse_edges(fm.get("edges", "")), ensure_ascii=False)
        conn.execute(
            """INSERT INTO cards (
                path, name, subcorpus, is_index, title, line_count,
                use_when, primary_raw_source, supporting_sources,
                repo_touchpoints, out_of_scope, version_family,
                cfa_relevance, source_stance, los,
                default_skill, also_relevant_skills, routing_tags,
                deliverable_ready, source_sha256, cited_source_paths,
                headings, referenced_paths,
                node_type, edges
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                r["path"], r["name"], r["subcorpus"], int(r["is_index"]),
                r["title"], r["line_count"],
                fm.get("Use when", ""),
                fm.get("Primary raw source", ""),
                fm.get("Supporting sources", ""),
                fm.get("Repo touchpoints", ""),
                fm.get("Out of scope", ""),
                fm.get("Version family", ""),
                fm.get("CFA Relevance", ""),
                fm.get("Source Stance", ""),
                fm.get("LOS", ""),
                fm.get("Default skill", ""),
                fm.get("Also relevant skills", ""),
                fm.get("Routing tags", ""),
                ready_value,
                source_hashes,
                cited_paths,
                "\n".join(r["headings"]),
                "\n".join(r["referenced_paths"]),
                node_type_value,
                edges_value,
            ),
        )
        conn.execute(
            """INSERT INTO cards_fts (
                path, name, title, use_when, primary_raw_source,
                supporting_sources, cfa_relevance, source_stance, los, headings,
                node_type
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                r["path"], r["name"], r["title"],
                fm.get("Use when", ""),
                fm.get("Primary raw source", ""),
                fm.get("Supporting sources", ""),
                fm.get("CFA Relevance", ""),
                fm.get("Source Stance", ""),
                fm.get("LOS", ""),
                " ".join(r["headings"]),
                node_type_value,
            ),
        )
    conn.commit()
    conn.execute("SELECT count(*) FROM cards_fts WHERE cards_fts MATCH 'convertible'")
    conn.close()


def _build_json(rows: list[dict], retracted_cards: set[str], json_tmp: Path) -> None:
    json_tmp.parent.mkdir(parents=True, exist_ok=True)
    enriched: list[dict] = []
    for r in rows:
        fm = r["frontmatter"]
        original_ready = fm.get("deliverable-ready", "").strip().lower()
        if r["path"] in retracted_cards:
            ready_value = "false"
        elif original_ready == "true":
            ready_value = "true"
        else:
            ready_value = original_ready
        cited = r.get("cited_sources", [])
        sha_list = [c["recorded_sha256"] for c in cited if c["recorded_sha256"]]
        enriched.append({
            **{k: v for k, v in r.items() if k != "frontmatter"},
            "frontmatter": fm,
            "deliverable_ready": ready_value,
            "source_sha256": "\n".join(sha_list),
            "source_sha256_list": sha_list,
        })
    json_tmp.write_text(
        json.dumps(enriched, indent=2, ensure_ascii=False), encoding="utf-8",
    )
    json.loads(json_tmp.read_text(encoding="utf-8"))


def _publish_manifests_atomic(
    db_tmp: Path, db_path: Path,
    json_tmp: Path, json_path: Path,
) -> Optional[str]:
    """Replace both canonical manifest files atomically as a unit.

    Returns None on success, or an error message on failure. On failure both
    canonical paths are guaranteed to either retain their pre-call contents or
    remain absent; no partial publish is observable to consumers. Tmp files
    and rollback backups are cleaned up on either path.
    """
    for target in (db_path, json_path):
        if target.exists() and not target.is_file():
            for tmp in (db_tmp, json_tmp):
                try:
                    if tmp.is_file():
                        tmp.unlink()
                except (FileNotFoundError, OSError):
                    pass
            return f"canonical manifest path is not a regular file: {target}"

    db_bak = db_path.with_suffix(db_path.suffix + ".bak")
    json_bak = json_path.with_suffix(json_path.suffix + ".bak")
    backed_up_db = False
    backed_up_json = False
    bak_safe_to_delete = {db_bak: True, json_bak: True}
    try:
        if db_path.exists():
            os.replace(db_path, db_bak)
            backed_up_db = True
        if json_path.exists():
            os.replace(json_path, json_bak)
            backed_up_json = True
        os.replace(db_tmp, db_path)
        os.replace(json_tmp, json_path)
    except OSError as e:
        for new_path in (db_path, json_path):
            try:
                if new_path.is_file():
                    new_path.unlink()
            except (FileNotFoundError, OSError):
                pass
        if backed_up_db:
            try:
                os.replace(db_bak, db_path)
            except OSError:
                bak_safe_to_delete[db_bak] = False
        if backed_up_json:
            try:
                os.replace(json_bak, json_path)
            except OSError:
                bak_safe_to_delete[json_bak] = False
        for tmp in (db_tmp, json_tmp):
            try:
                if tmp.is_file():
                    tmp.unlink()
            except (FileNotFoundError, OSError):
                pass
        return f"manifest publish failed: {e}"
    finally:
        for bak in (db_bak, json_bak):
            if not bak_safe_to_delete[bak]:
                continue
            try:
                bak.unlink()
            except (FileNotFoundError, OSError):
                pass
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=".", help="Repo root (default: cwd)")
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--retraction-check", action="store_true",
                        help="Run the retraction check (default behavior; flag "
                             "kept for explicit invocation and backwards-compat).")
    parser.add_argument("--no-retraction-check", action="store_true",
                        help="Skip the source-side retraction check.")
    parser.add_argument("--allow-retractions", action="store_true",
                        help="Exit 0 even when cards are retracted (default: "
                             "exit 1 on any retraction event after writing the "
                             "manifests + retracted_cards.json).")
    args = parser.parse_args()

    repo_root = Path(args.root).resolve()
    knowledge_root = repo_root / ".claude" / "knowledge"
    if not knowledge_root.is_dir():
        print(f"error: {knowledge_root} not found", file=sys.stderr)
        return 1

    src_matrix = _load_source_matrix(repo_root)
    rows = _scan_cards(knowledge_root, src_matrix)
    errors = _validate_rows(rows)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if not args.no_retraction_check:
        retracted, affected = _retraction_check(rows, src_matrix, repo_root)
    else:
        retracted, affected = [], set()

    db_path = repo_root / ".claude" / "kb_manifest.sqlite"
    json_path = repo_root / ".claude" / "kb_manifest.json"
    db_tmp = db_path.with_suffix(db_path.suffix + ".tmp")
    json_tmp = json_path.with_suffix(json_path.suffix + ".tmp")

    try:
        _build_sqlite(rows, affected, db_tmp)
        _build_json(rows, affected, json_tmp)
    except (sqlite3.Error, OSError, json.JSONDecodeError) as e:
        print(f"error: build failed: {e}", file=sys.stderr)
        for tmp in (db_tmp, json_tmp):
            try:
                if tmp.is_file():
                    tmp.unlink()
            except (FileNotFoundError, OSError):
                pass
        return 1

    publish_err = _publish_manifests_atomic(db_tmp, db_path, json_tmp, json_path)
    if publish_err is not None:
        print(f"error: {publish_err}", file=sys.stderr)
        return 1

    retracted_path = repo_root / ".claude" / "retracted_cards.json"
    retracted_path.write_text(
        json.dumps(retracted, indent=2, ensure_ascii=False), encoding="utf-8",
    )

    if not args.quiet:
        n_with_fm = sum(1 for r in rows if r["frontmatter"])
        n_total = len(rows)
        by_subcorpus: dict[str, int] = {}
        for r in rows:
            by_subcorpus[r["subcorpus"]] = by_subcorpus.get(r["subcorpus"], 0) + 1
        print(f"Wrote {db_path.relative_to(repo_root)} ({db_path.stat().st_size} bytes)")
        print(f"Wrote {json_path.relative_to(repo_root)} ({json_path.stat().st_size} bytes)")
        print(f"Cards: {n_total}  with-frontmatter: {n_with_fm}  "
              f"missing-frontmatter: {n_total - n_with_fm}")
        for s, n in sorted(by_subcorpus.items()):
            print(f"  {s:30s} {n:3d}")
        if retracted:
            print(f"Retraction: {len(affected)} card(s) affected by "
                  f"{len(retracted)} source-side event(s); see "
                  f"{retracted_path.relative_to(repo_root)}")

    if retracted and not args.allow_retractions:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
