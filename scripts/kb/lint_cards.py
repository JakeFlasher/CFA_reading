#!/usr/bin/env python3
"""Lint distilled knowledge cards under `.claude/knowledge/<NN>/*.md`.

Validates frontmatter schema, citation existence against the source matrix,
body-section structure, citation density, EPUB blacklist, and the
numerical-example heuristic. Outputs are deterministic — same inputs yield
the same exit code and the same diagnostic lines.

Modes:

    (default)            Lint cards under .claude/knowledge/ (or supplied paths).
    --check-skills       Cross-check that skill SKILL.md files list every card.
    --check-deps         Validate _dependency_order.md DAG (no cycles).
    --check-primitives   Validate _diagram_primitives.md instantiation comments.
    --check-style-guide  Validate _style_guide.md required subsections.
    --check-document <path>
                         Lint a single document (volume draft) for prohibited
                         patterns (numerical examples, EPUB citations).
    --strict             Treat warnings as errors.

Exit codes:

    0  no violations
    1  at least one violation
    2  usage error

Diagnostic-code surface (49 codes across 12 categories; the project's gate
contract):

    FM001..FM005     Frontmatter: missing/malformed YAML, required field
                     empty, CFA Relevance / Source Stance enum violations,
                     `core` relevance without a CFA L1 citation or LOS.
    CITE-001..013    Citation: unparseable PDF path, path not listed in
                     `_corpus_planning/05_source_matrix.md`, `quotable: no`,
                     audit_rating not OK/GOOD, missing pp.<N-M>, page out
                     of bounds, CFA volume-disambiguation, supporting-as-
                     primary role mismatch, reversed page range, Hull
                     pp.602-615 banned span (credit-derivatives content),
                     subcorpus not authorized to cite this source (matrix
                     `subcorpora` column), `[UNCITED — verify]`
                     placeholder in card body (WARNING during drafting,
                     ERROR under `--strict` at AC closure).
    EPUB-001..003    EPUB blacklist: frontmatter cites .epub, body inline
                     cites .epub, body **Source:** marker uses author-year
                     form for a blacklisted EPUB (Maitland, 饕餮海/饕饕海,
                     攻守).
    NUM-001..002     Numerical example: inline `therefore var = num`
                     worked-arithmetic line; multi-line numeric streak in
                     a non-primitive-instantiation fenced block.
    SEC-001..003     Body section structure: missing required heading,
                     wrong order, missing `## Intuition` ASCII diagram.
    DENS-001..003    Citation density: paragraph / list-item lacks
                     resolvable terminal evidence; `## See Also` bullet
                     not a relative-path link; `## Escalate to Raw When`
                     paragraph lacks Source / link.
    SKILL-001..002   Skill cross-check: a card not listed in any
                     SKILL.md card table; SKILL.md frontmatter malformed.
    EDGE-001         Malformed `edges:` syntax detected pre-flatten in the
                     raw frontmatter text (object-array YAML, inline list,
                     missing `- ` bullet, missing `type:target` colon).
    EDGE-002         `edges:` target does not resolve to an existing `.md`
                     file (tried sibling basename and repo-relative path).
    EDGE-004         `edges:` type not in the registered set
                     (`defines`, `depends_on`, `contrasts_with`, `part_of`,
                     `applies_to`, `prerequisite_for`, `extends`,
                     `motivates`, `cited_by`).
    FM007            `Node type:` value not in the registered set
                     (`Concept`, `Definition`, `Formula`, `Mnemonic`,
                     `Example`, `Section`).
    DEP-001..005     Dependency graph: malformed _dependency_order.md,
                     unknown predecessor, cycle detected, declared node
                     missing on disk, on-disk card not declared in graph.
    PRIM-001..006    Diagram primitives: missing primitive registry,
                     instantiated primitive not declared, drift between
                     declared body and instantiation, unique-name
                     violation, empty-body primitive, banned image-
                     generator fence language (mermaid, plantuml,
                     graphviz, dot, d2, kroki, vega, vegalite).
    STYLE-001..003   Style guide: required subsection missing in the
                     shared `_style_guide_common.md`; per-topic
                     `_style_guide.md` lacks `Extends:` declaration;
                     per-topic `## Overrides` table references unknown
                     shared `Rule ID:` or has empty rationale.
    OUTLINE-001..003 Volume outline: a leaf has no backing-card link
                     to an existing knowledge card under
                     `.claude/knowledge/<NN>_*/`, AND is not flagged
                     `[appendix-only]` / `[reference-only]`; OR a
                     leaf links to a non-card markdown path; OR a
                     card in the outline's target subcorpus is not
                     referenced by any leaf and is not flagged
                     `[appendix-only]` / `[reference-only]`. OUTLINE-003
                     (Round-4 v4): a card's leaf appears in the outline
                     BEFORE the leaf containing one of its declared
                     `_dependency_order.md` prerequisites — surfaced by
                     the new `--check-outline-topological` mode.
    TRANS-001        Backing-card transitivity: under `--check-document`,
                     a chapter lead in a volume draft links to a
                     `_chapter_overviews.md#chapter-N-overview` section
                     that fails one of four coverage modes:
                     (a) marker undercount — the section body has fewer
                     `**Source:**` markers than the volume's chapter has
                     `### N.k` subsections; OR
                     (b) per-card identity gap — an expected FRA card
                     identity (sliced from the auxiliary file's adjacent
                     `_dependency_order.md` by the volume's chapter
                     subsection counts) is missing from the chapter
                     overview section's sourced paragraphs (a duplicated
                     paragraph could preserve marker count while dropping
                     one card's coverage; identity check catches this); OR
                     (c) missing target — the resolved backing-card target
                     file does not exist or cannot be read (typo / stale
                     path / filesystem error). Document mode does not
                     otherwise validate these anchored links, so TRANS-001
                     emits an explicit error rather than silently skipping;
                     OR
                     (d) chapter mismatch — the link's fragment chapter
                     number disagrees with the enclosing volume H2
                     `## Chapter <M>` heading. Without this guard, a
                     stale or typo'd lead (e.g., Chapter 1 →
                     `#chapter-2-overview`) would validate Chapter 2's
                     overview and silently pass, leaving the actual
                     Chapter 1 lead unbacked.
                     Any mode breaks the discipline of one-level backing-
                     card transitivity. Chained backing-card links A→B→C
                     are NOT followed.

Defense-in-depth: every CITE-* invariant is mirrored by `build_manifest.py`'s
`_validate_rows`, so a card cannot publish to the SQLite/JSON manifest if
the linter would have rejected it.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Optional

REQUIRED_FRONTMATTER = [
    "Use when",
    "Primary raw source",
    "Supporting sources",
    "Repo touchpoints",
    "Out of scope",
    "Version family",
    "CFA Relevance",
    "Source Stance",
]
OPTIONAL_FRONTMATTER = [
    "LOS",
    "Default skill",
    "Also relevant skills",
    "Routing tags",
    "deliverable-ready",
    "Node type",
    "edges",
    "topic_area",
]
ALLOWED_CFA_RELEVANCE = {"core", "adjacent", "extension"}
# Legacy stance vocabulary admissible in 06/07/08 only; rejected for
# subcorpus 09 (the v3 source-role map mandates the v3 vocabulary on
# every 09 card per Round-12 closure of Codex Round-11 [P2]).
LEGACY_SOURCE_STANCES = {
    "theoretical",
    "practitioner",
    "mixed",
}
ALLOWED_SOURCE_STANCE = {
    # Legacy {theoretical, practitioner, mixed} removed from
    # ALLOWED_SOURCE_STANCE after 06/07/08 cards migrated to per-subcorpus
    # vocabularies. Any card declaring a legacy value now fails FM005
    # (unknown stance) regardless of subcorpus.
    # v3 plan vocabulary required by AC-35 / AC-39 for subcorpus 09.
    # primary-cfa: card's Primary raw source is the CFA L1 combined PDF.
    # primary-cochrane / primary-pedersen: extension-card primaries.
    # supporting-only: source appears only in Supporting sources.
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
    # FM006 branch rejects every other admissible value.
    "primary-penman",
    # v10 plan vocabulary required by AC-1 for subcorpus 02 Economics.
    # primary-mwg: card's Primary raw source is the Mas-Colell+Whinston+
    # Green Microeconomic Theory PDF. Used by 02 micro-foundation cards
    # (consumer / firm / equilibrium / welfare / externalities / market
    # structure) and by 02 utility-theory bridge cards per resolved DEC-4.
    # primary-romer: card's Primary raw source is Romer's Advanced
    # Macroeconomics 5ed PDF. Used by 02 macro-foundation cards (Solow /
    # Ramsey / RBC / NK / fiscal / monetary / exchange-rate / business-
    # cycle). Per the v10 FRA-mirror tri-anchor design, 02 cards may
    # declare one of `{primary-cfa, primary-mwg, primary-romer,
    # primary-cfa-notes}`; the per-02 FM006 branch rejects every other
    # value including `supporting-only` (excluded for FRA-pattern parity).
    "primary-mwg",
    "primary-romer",
    # v11 plan vocabulary required by AC-2 for subcorpus 11 Risk Management.
    # primary-mcneil: card's Primary raw source is the McNeil+Frey+Embrechts
    # Quantitative Risk Management 2015 Revised Edition PDF. Per the v11
    # FRA-mirror bi-anchor design (mirroring v5 FRA's primary-penman +
    # primary-cfa pair), 11 cards may declare one of `{primary-cfa,
    # primary-mcneil, primary-cfa-notes}`; the per-11 FM006 branch rejects
    # every other value. Crepey is supporting-only on 11 (matrix authorizes
    # `Crepey: 06, 11` so cards may cite Crepey in `Supporting sources:`
    # for portfolio-XVA aggregation, but `primary-crepey` stance is rejected
    # on 11 per the resolved per-11 stance vocabulary).
    "primary-mcneil",
    # Behavioral Finance subcorpus 10 stance vocabulary (see
    # `_corpus_planning/08_subcorpus_10_stance_vocabulary.md` for the
    # authoritative tetra-anchor design).
    # primary-shleifer: card's Primary raw source is Shleifer 2000
    # Inefficient Markets PDF (the noise-trader / limits-of-arbitrage /
    # sentiment-driven mispricing anchor for academic-theory cards).
    # primary-gennaioli-shleifer: card's Primary raw source is the
    # Gennaioli + Shleifer 2018 A Crisis of Beliefs PDF (the diagnostic-
    # expectations / belief-driven-crisis anchor for narrative-empirical
    # crisis-postmortem cards). Subcorpus 10 cards may declare one of
    # `{primary-shleifer, primary-gennaioli-shleifer, primary-cfa,
    # primary-cfa-notes}`; the per-10 FM006 branch rejects every other
    # value. Hart+Mas-Colell is supporting-source-only on 10 (matrix
    # authorizes Hart+Mas-Colell for `02, 10` so cards may cite
    # Hart+Mas-Colell in `Supporting sources:` for adaptive-strategies /
    # regret-matching topics, but `primary-hart-mascolell` stance is
    # rejected globally per CITE-009 because the matrix row is
    # `primary_or_supporting: supporting`).
    "primary-shleifer",
    "primary-gennaioli-shleifer",
    # CFA_note_2 vocabulary: card's Primary raw source is the OCR'd
    # CFA personal-notes PDF. Admissible across the multi-topic
    # subcorpora listed in the source-matrix row for
    # `notes/CFA_note_2.ocr.pdf` (01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 17).
    "primary-cfa-notes",
    # Per-subcorpus stance vocabularies for 06/07/08. Per-subcorpus FM006
    # branches narrow each subcorpus to its admissible subset; this global
    # set lists every legal value across all subcorpora. Inventory-exact:
    # every stance below is used by at least one closed-vertical card.
    # The Philips / Thorp+Kassouf / Zubulake source-matrix rows are
    # `primary_or_supporting: supporting`, so their corresponding primary
    # stance values are NOT admitted (CITE-009 would reject the citation
    # anyway). Koziol is `primary` in the matrix but unused; reserved
    # for a future plan to admit if a new card anchors on it.
    "primary-hull",           # 06/07/08 (Hull derivatives anchor)
    "primary-lando",          # 06/08 (Lando reduced-form credit anchor)
    "primary-brigo",          # 06 (Brigo+Mercurio rate-model anchor)
    "primary-crepey",         # 06 (Crepey+Bielecki+Brigo counterparty/CVA anchor)
    "primary-glasserman",     # 07/08 (Glasserman Monte Carlo anchor)
    "primary-calamos",        # 08 (Calamos convertible-arbitrage anchor)
    "primary-despiegeleer",   # 08 (DeSpiegeleer+Schoutens+Van Hulle anchor)
    "primary-anduquan",       # 08 (安道全 2014 2ed Chinese-market anchor)
    "primary-anduquan-3ed",   # 08 (安道全 2023 3ed Chinese-market anchor; post-2022 rule regime)
    "primary-csrc",           # 08 (CSRC regulatory anchor — Standard No. 60)
    "primary-lianhe-research", # 08 (Lianhe Ratings 2025 distressed-CB thematic research anchor)
    "primary-nafmii-dajia",   # 08 (NAFMII journal Dajia AM 2024 life-cycle credit-risk taxonomy anchor)
    "primary-sse-szse",       # 08 (SSE compilation + SZSE 2022 final exchange-rule anchor)
    "primary-sjtu-antai",     # 08 (SJTU Antai Zhang+Feng 2014 CB-investment-strategy paper anchor)
    "primary-hkex",           # 08 (HKEX Main Board Listing Rules Ch.16/Ch.28 convertible-securities anchor)
}
CFA_NOTES_PDF = "notes/CFA_note_2.ocr.pdf"

# Registered Node-type vocabulary for the optional `Node type:` frontmatter
# field. Cards default to `Concept` in the manifest layer when the field is
# absent. Any out-of-registry value fires FM007.
NODE_TYPE_REGISTRY = frozenset({
    "Concept", "Definition", "Formula", "Mnemonic", "Example", "Section",
})

# Registered edge-type vocabulary for the optional `edges:` frontmatter
# field. Adding a new type means extending this set in both
# `lint_cards.py` and `build_manifest.py` (defense in depth), plus
# updating `_corpus_planning/06_rule_registry.md`.
EDGE_TYPE_REGISTRY = frozenset({
    "defines", "depends_on", "contrasts_with", "part_of", "applies_to",
    "prerequisite_for", "extends", "motivates", "cited_by",
})


def parse_edges(raw: str) -> list[dict]:
    """Re-parse the `"; "`-joined edges blob into typed `{type, target}`
    triplets. Mirrors `scripts/kb/build_manifest.py:parse_edges` (Round-17
    manifest-mirrors-linter pattern). Parsing is permissive (drops empty
    pieces, skips entries missing `:`); strict validation is in
    `_check_edges_validated` (EDGE-002 / EDGE-004)."""
    out: list[dict] = []
    if not raw:
        return out
    for piece in raw.split(";"):
        piece = piece.strip()
        if not piece or ":" not in piece:
            continue
        kind, _, target = piece.partition(":")
        kind = kind.strip()
        target = target.strip()
        if not kind or not target:
            continue
        out.append({"type": kind, "target": target})
    return out

REQUIRED_SECTIONS = [
    "## Intuition",
    "## Definition",
    "## Mathematical Reasoning",
    "## See Also",
    "## Escalate to Raw When",
]

CFA_COMBINED_PDF = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
CFA_VOLUME_RE = re.compile(
    r"CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6\.pdf\s+Vol\.\d+/pp\.\d+(-\d+)?"
)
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
SHLEIFER_PDF = (
    "10_Behavioral_Finance/"
    "Shleifer_2000_Inefficient_Markets.pdf"
)
GENNAIOLI_SHLEIFER_PDF = (
    "10_Behavioral_Finance/"
    "Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf"
)
HULL_PDF = (
    "Convertible_Bonds/classic_pricing_books_english/"
    "Hull_Options_Futures_and_Other_Derivatives.pdf"
)
HULL_BANNED_RANGE = (602, 615)
# Per-subcorpus primary-anchor paths used by the per-06 / per-07 / per-08
# FM006 branches below.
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
# Admissible Primary raw source paths for subcorpus 06.
# Used by the per-06 FM006 branch to enforce stance↔primary-source coupling.
SUBCORPUS_06_PRIMARIES = frozenset({
    CFA_COMBINED_PDF, HULL_PDF, LANDO_PDF, BRIGO_MERCURIO_PDF, CREPEY_PDF,
})
# Admissible Primary raw source paths for subcorpus 07.
SUBCORPUS_07_PRIMARIES = frozenset({
    CFA_COMBINED_PDF, HULL_PDF, GLASSERMAN_PDF,
})
# Admissible Primary raw source paths for subcorpus 08 (inventory-exact;
# matches the seven admitted stances in
# `_corpus_planning/07_subcorpus_08_stance_vocabulary.md`).
SUBCORPUS_08_PRIMARIES = frozenset({
    HULL_PDF, LANDO_PDF, GLASSERMAN_PDF,
    CALAMOS_PDF, DESPIEGELEER_PDF, ANDUQUAN_PDF,
    ANDUQUAN_3ED_PDF, CSRC_STANDARD_60_PDF,
    LIANHE_2025_PDF, NAFMII_DAJIA_2024_PDF,
    SSE_COMPILATION_PDF, SZSE_RULE_PDF,
    SJTU_ANTAI_2014_PDF,
    HKEX_CH16_PDF, HKEX_CH28_PDF,
})
BANNED_FENCE_LANGS = frozenset({
    "mermaid", "plantuml", "graphviz", "dot", "d2", "kroki", "vega", "vegalite",
})
EPUB_BLACKLIST_CITE_PATTERNS = [
    re.compile(r"\bMaitland\b"),
    re.compile(r"饕餮海|饕饕海"),
    re.compile(r"攻守[:：]"),
]
SOURCE_TEXT_RE = re.compile(
    r"\*\*Source(?:s)?\:\*\*([^\n]+)", re.IGNORECASE
)
PAGE_RE = re.compile(r"pp\.\d+(?:-\d+)?")
SOURCE_LINE_RE = re.compile(
    r"\*\*Source(?:s)?\:\*\*", re.IGNORECASE
)
FOOTNOTE_RE = re.compile(r"\[\^[A-Za-z0-9_\-]+\]")
RELATIVE_LINK_RE = re.compile(
    r"\((?:\.{1,2}/)?[\w./_-]+\.md(?:#[\w-]+)?\)"
)

PROHIBITED_NUMERIC_LEADERS = re.compile(
    r"^\s*(Example\s+\d+\s*:|Suppose\s+|Compute\s+|Assume\s+\w+\s+is\s+[-+]?\d+|"
    r"Let\s+\w+\s*=\s*\d|Therefore\s+\w*\s*=\s*[-+]?\d|"
    r"Therefore\s+[-+]?\d|"
    r"Step\s+\d+\s*:?\s*\d|Solution:\s*\d|Answer:\s*\d)",
    re.IGNORECASE | re.MULTILINE,
)

PROHIBITED_NUMERIC_INLINE = re.compile(
    r"\btherefore\s+\w+\s*=\s*[-+]?\d+(?:\.\d+)?\s*[%$]?",
    re.IGNORECASE,
)
NUMERIC_EQUALITY_RE = re.compile(
    r"^\s*[A-Za-z][\w·\s∂∆Σπµσ\^_·\-+\(\)\[\],]*\s*=\s*[-+]?\d+(?:\.\d+)?\s*[%$]?\s*$",
    re.MULTILINE,
)
NUMERIC_KV_RE = re.compile(
    r"\b(?:coupon|price|yield|maturity|n|N|T|principal|face|notional|spread|"
    r"vol|volatility|rate|premium|parity)\s*=\s*[-+]?\d+(?:\.\d+)?",
    re.IGNORECASE,
)
ARITHMETIC_LINE_RE = re.compile(r"[\d].*[+\-*/×÷].*[\d]")

CITATION_IGNORE_RE = re.compile(
    r"(?:pp\.\d+(?:-\d+)?|\(\d{4}\)|\d+ed\b|LOS\s+[\d.]+|Vol\.\d+|Algorithm\s+\d|"
    r"§\d+(?:\.\d+)?(?:[-–]§?\d+(?:\.\d+)?)?|Ch\.\d+|Ch\s+\d+|Eq\.\s*\d+|Fig\.\s*\d+|"
    r"Table\s+\d+(?:\.\d+)?)"
)


@dataclass
class Diagnostic:
    severity: str
    file: Path
    line: int
    code: str
    message: str

    def render(self) -> str:
        return f"{self.severity}: {self.file}:{self.line}: [{self.code}] {self.message}"


def _split_frontmatter(text: str) -> tuple[Optional[dict], int, str]:
    """Parse YAML-ish frontmatter; returns (fields, body_start_line, body)."""
    if not text.startswith("---\n"):
        return None, 0, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, 0, text
    raw = text[4:end]
    body = text[end + 5:]
    body_start = text[: end + 5].count("\n") + 1

    fields: dict[str, str] = {}
    current_key: Optional[str] = None
    accumulator: list[str] = []
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z][A-Za-z_\- ]+):\s*(.*)$", line)
        if m and m.group(1).strip() in REQUIRED_FRONTMATTER + OPTIONAL_FRONTMATTER:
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
    return fields, body_start, body


_SUBCORPORA_TOKEN_RE = re.compile(r"[,\s]+")


def _parse_subcorpora_cell(cell: str) -> set[str]:
    """Tokenize a `subcorpora` matrix cell into a set of topic numbers."""
    raw = cell.strip().strip("`").strip()
    if not raw:
        return set()
    return {tok for tok in _SUBCORPORA_TOKEN_RE.split(raw) if tok}


def _load_source_matrix(repo_root: Path) -> dict:
    matrix_path = repo_root / "_corpus_planning" / "05_source_matrix.md"
    if not matrix_path.exists():
        return {
            "paths": set(),
            "quotable": {},
            "rating": {},
            "role": {},
            "subcorpora": {},
            "epub_paths": set(),
        }
    paths: set[str] = set()
    quotable: dict[str, str] = {}
    rating: dict[str, str] = {}
    role: dict[str, str] = {}
    subcorpora: dict[str, set[str]] = {}
    epub_paths: set[str] = set()
    for line in matrix_path.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().split("|")[1:-1]]
        if len(cells) < 9:
            continue
        path_cell = cells[0].strip()
        if path_cell.startswith("`") and path_cell.endswith("`"):
            path_cell = path_cell[1:-1]
        if path_cell in ("path", "------") or path_cell.startswith("---"):
            continue
        if path_cell == "":
            continue
        paths.add(path_cell)
        rating[path_cell] = cells[3]
        quotable[path_cell] = cells[5]
        role[path_cell] = cells[6].strip().lower()
        subcorpora[path_cell] = (
            _parse_subcorpora_cell(cells[9]) if len(cells) >= 10 else set()
        )
        if path_cell.lower().endswith(".epub"):
            epub_paths.add(path_cell)
    return {
        "paths": paths,
        "quotable": quotable,
        "rating": rating,
        "role": role,
        "subcorpora": subcorpora,
        "epub_paths": epub_paths,
    }


_SUBCORPUS_DIR_RE = re.compile(r"^(\d{2})_[a-z][a-z0-9_]*$")


def _card_subcorpus(card: Path, repo_root: Path) -> Optional[str]:
    """Return the two-digit subcorpus number for a card under .claude/knowledge/.

    A card at `.claude/knowledge/08_convertible_bonds/cb-foo.md` returns `"08"`.
    Cards outside `.claude/knowledge/<NN>_*/` (fixtures, top-level INDEX.md,
    etc.) return None — CITE-012 only fires for cards under the canonical
    topic-prefixed tree.
    """
    try:
        rel = card.resolve().relative_to(repo_root.resolve())
    except ValueError:
        return None
    parts = rel.parts
    if len(parts) < 4:
        return None
    if parts[0] != ".claude" or parts[1] != "knowledge":
        return None
    m = _SUBCORPUS_DIR_RE.match(parts[2])
    return m.group(1) if m else None


def _check_frontmatter(
    card: Path, fm: Optional[dict], src_matrix: dict, repo_root: Path
) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    if fm is None:
        diags.append(Diagnostic("ERROR", card, 1, "FM001",
                                "missing or malformed YAML frontmatter (must start with --- and end with ---)"))
        return diags
    for field in REQUIRED_FRONTMATTER:
        if field not in fm or not fm[field].strip():
            diags.append(Diagnostic("ERROR", card, 1, "FM002",
                                    f"required frontmatter field missing or empty: `{field}:`"))
    if "CFA Relevance" in fm:
        v = fm["CFA Relevance"].strip().lower()
        if v not in ALLOWED_CFA_RELEVANCE:
            diags.append(Diagnostic("ERROR", card, 1, "FM003",
                                    f"`CFA Relevance: {v}` not in {sorted(ALLOWED_CFA_RELEVANCE)}"))
        elif v == "core":
            primary = fm.get("Primary raw source", "")
            supporting = fm.get("Supporting sources", "")
            los = fm.get("LOS", "").strip()
            cited_cfa = (CFA_COMBINED_PDF in primary) or (CFA_COMBINED_PDF in supporting)
            if not cited_cfa and not los:
                diags.append(Diagnostic("ERROR", card, 1, "FM004",
                                        "`CFA Relevance: core` requires either a CFA L1 curriculum citation "
                                        "(Vol.<N>/pp.<P-Q> qualifier) or a `LOS:` frontmatter field"))
    if "Node type" in fm:
        nt = fm["Node type"].strip()
        if nt and nt not in NODE_TYPE_REGISTRY:
            diags.append(Diagnostic("ERROR", card, 1, "FM007",
                                    f"`Node type: {nt}` not in "
                                    f"{sorted(NODE_TYPE_REGISTRY)} "
                                    f"(the registered node-type vocabulary "
                                    f"emitted by `build_html_cards.py` into "
                                    f"the INDEX `by-node-type` view; defaults "
                                    f"to `Concept` when the field is absent)"))
    if "Source Stance" in fm:
        v = fm["Source Stance"].strip().lower()
        if v not in ALLOWED_SOURCE_STANCE:
            diags.append(Diagnostic("ERROR", card, 1, "FM005",
                                    f"`Source Stance: {v}` not in {sorted(ALLOWED_SOURCE_STANCE)}"))
        else:
            primary_for_role = fm.get("Primary raw source", "")
            relevance_for_role = fm.get("CFA Relevance", "").strip().lower()
            if v == "primary-cfa":
                if CFA_COMBINED_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-cfa` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{CFA_COMBINED_PDF}` (the CFA L1 combined PDF) "
                                            f"with the AC-2.1 `Vol.<N>/pp.<P-Q>` qualifier; "
                                            f"got `{primary_for_role.strip()}`"))
                # The "primary-cfa reserved for non-extension" check is
                # 09-specific (the 09 source-role map routes extension
                # cards to primary-cochrane / primary-pedersen). On 06 /
                # 07 / 08, CFA-anchored cards may legitimately be
                # `CFA Relevance: extension` (e.g., 06 OAS card or
                # relative-value screens that extend beyond the core
                # curriculum but still anchor on Vol.5).
                primary_cfa_card_sub = _card_subcorpus(card, repo_root)
                if primary_cfa_card_sub == "09" and relevance_for_role == "extension":
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"subcorpus 09 `Source Stance: primary-cfa` "
                                            f"is reserved for non-extension cards (the 09 "
                                            f"source-role map declares CFA-core cards use "
                                            f"primary-cfa and extension cards use "
                                            f"primary-cochrane or primary-pedersen per "
                                            f"DEC-16/17); got `CFA Relevance: extension`"))
            elif v == "primary-cochrane":
                if relevance_for_role != "extension":
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-cochrane` is reserved "
                                            f"for `CFA Relevance: extension` cards (DEC-16); "
                                            f"got `CFA Relevance: {relevance_for_role}`"))
                if COCHRANE_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-cochrane` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{COCHRANE_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-pedersen":
                if relevance_for_role != "extension":
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-pedersen` is reserved "
                                            f"for `CFA Relevance: extension` cards (DEC-17); "
                                            f"got `CFA Relevance: {relevance_for_role}`"))
                if PEDERSEN_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-pedersen` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{PEDERSEN_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-damodaran":
                if DAMODARAN_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-damodaran` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{DAMODARAN_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-penman":
                if PENMAN_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-penman` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{PENMAN_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-mwg":
                if MWG_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-mwg` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{MWG_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-romer":
                if ROMER_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-romer` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{ROMER_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-mcneil":
                if MCNEIL_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-mcneil` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{MCNEIL_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-shleifer":
                if SHLEIFER_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-shleifer` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{SHLEIFER_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-gennaioli-shleifer":
                if GENNAIOLI_SHLEIFER_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-gennaioli-shleifer` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{GENNAIOLI_SHLEIFER_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-cfa-notes":
                if CFA_NOTES_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-cfa-notes` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{CFA_NOTES_PDF}` (the OCR'd CFA notes PDF); "
                                            f"got `{primary_for_role.strip()}`"))
            elif v == "primary-hull":
                if HULL_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-hull` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{HULL_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-lando":
                if LANDO_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-lando` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{LANDO_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-brigo":
                if BRIGO_MERCURIO_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-brigo` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{BRIGO_MERCURIO_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-crepey":
                if CREPEY_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-crepey` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{CREPEY_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-glasserman":
                if GLASSERMAN_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-glasserman` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{GLASSERMAN_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-calamos":
                if CALAMOS_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-calamos` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{CALAMOS_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-despiegeleer":
                if DESPIEGELEER_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-despiegeleer` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{DESPIEGELEER_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-anduquan":
                if ANDUQUAN_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-anduquan` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{ANDUQUAN_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-anduquan-3ed":
                if ANDUQUAN_3ED_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-anduquan-3ed` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{ANDUQUAN_3ED_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-csrc":
                if CSRC_STANDARD_60_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-csrc` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{CSRC_STANDARD_60_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-lianhe-research":
                if LIANHE_2025_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-lianhe-research` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{LIANHE_2025_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-nafmii-dajia":
                if NAFMII_DAJIA_2024_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-nafmii-dajia` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{NAFMII_DAJIA_2024_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-sse-szse":
                if (SSE_COMPILATION_PDF not in primary_for_role
                        and SZSE_RULE_PDF not in primary_for_role):
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-sse-szse` requires "
                                            f"`Primary raw source` to cite either "
                                            f"`{SSE_COMPILATION_PDF}` or "
                                            f"`{SZSE_RULE_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-sjtu-antai":
                if SJTU_ANTAI_2014_PDF not in primary_for_role:
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-sjtu-antai` requires "
                                            f"`Primary raw source` to cite "
                                            f"`{SJTU_ANTAI_2014_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "primary-hkex":
                if (HKEX_CH16_PDF not in primary_for_role
                        and HKEX_CH28_PDF not in primary_for_role):
                    diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                            f"`Source Stance: primary-hkex` requires "
                                            f"`Primary raw source` to cite either "
                                            f"`{HKEX_CH16_PDF}` or "
                                            f"`{HKEX_CH28_PDF}`; got "
                                            f"`{primary_for_role.strip()}`"))
            elif v == "supporting-only":
                # `supporting-only` semantics are subcorpus-aware. 09
                # retains the existing CFA-combined-PDF-required
                # semantics. 06 / 07 / 08 supporting-only semantics are
                # enforced by their respective per-subcorpus FM006
                # branches further below; those branches admit a per-
                # subcorpus set of admissible primary-source paths
                # instead of the single CFA combined PDF.
                supporting_card_sub = _card_subcorpus(card, repo_root)
                if supporting_card_sub == "09":
                    if relevance_for_role == "extension":
                        diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                                f"`Source Stance: supporting-only` is reserved "
                                                f"for CFA-core cards on subcorpus 09; extension "
                                                f"cards must declare `Source Stance: primary-cochrane` "
                                                f"or `Source Stance: primary-pedersen` per "
                                                f"DEC-16/17 and the 09 source-role map; got "
                                                f"`CFA Relevance: extension`"))
                    if (COCHRANE_PDF in primary_for_role
                            or PEDERSEN_PDF in primary_for_role):
                        diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                                f"subcorpus 09 `Source Stance: supporting-only` "
                                                f"forbids Cochrane / Pedersen as `Primary raw source` "
                                                f"(the 09 source-role map reserves those primaries "
                                                f"for `primary-cochrane` / `primary-pedersen` "
                                                f"extension cards per DEC-16/17); supporting-only "
                                                f"09 cards anchor on the CFA L1 combined PDF and "
                                                f"may cite Cochrane / Pedersen only in "
                                                f"`Supporting sources:`. Got "
                                                f"`{primary_for_role.strip()}`"))
                    if CFA_COMBINED_PDF not in primary_for_role:
                        diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                                f"subcorpus 09 `Source Stance: supporting-only` "
                                                f"requires `Primary raw source` to cite "
                                                f"`{CFA_COMBINED_PDF}` (the 09 source-role map "
                                                f"defines supporting-only as a stance whose "
                                                f"Primary raw source is the CFA L1 combined "
                                                f"PDF); got `{primary_for_role.strip()}`"))

    # FM006 per-subcorpus enforcement: independent of `Source Stance` value.
    # The 09 source-role map reserves Cochrane / Pedersen Primary raw source
    # for `CFA Relevance: extension` cards (DEC-16 / DEC-17). The per-stance
    # branches above only fire on v3 stance values, leaving a bypass for
    # legacy stances (`mixed` / `theoretical` / `practitioner`). This block
    # closes that bypass by checking the (subcorpus, relevance, primary)
    # tuple directly.
    card_sub = _card_subcorpus(card, repo_root)
    if card_sub == "09":
        # Round 12 closure of Codex Round-11 [P2]: the 09 source-role map
        # mandates the v3 stance vocabulary (primary-cfa / primary-cochrane
        # / primary-pedersen / supporting-only) on every 09 card. Legacy
        # stance values (`theoretical` / `practitioner` / `mixed`) remain
        # admissible globally for 06/07/08 backwards compat but are
        # rejected on 09 specifically — they bypass every per-stance
        # FM006 branch above and the Round-11 per-09-subcorpus primary-PDF
        # branch only catches a subset of resulting leakage shapes.
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
        if stance_for_sub in LEGACY_SOURCE_STANCES:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 09 requires v3 stance vocabulary "
                                    f"(primary-cfa / primary-cochrane / "
                                    f"primary-pedersen / supporting-only) per "
                                    f"`_source_role_map.md`; got legacy "
                                    f"`Source Stance: {stance_for_sub}` "
                                    f"(legacy stances remain allowed in 06/07/08 "
                                    f"only)"))
        relevance_for_sub = fm.get("CFA Relevance", "").strip().lower()
        primary_for_sub = fm.get("Primary raw source", "")
        if relevance_for_sub != "extension":
            if COCHRANE_PDF in primary_for_sub:
                diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                        f"subcorpus 09 reserves the Cochrane primary "
                                        f"anchor for `CFA Relevance: extension` cards "
                                        f"(per DEC-16); got `CFA Relevance: "
                                        f"{relevance_for_sub}` with "
                                        f"`{COCHRANE_PDF}` as Primary raw source"))
            if PEDERSEN_PDF in primary_for_sub:
                diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                        f"subcorpus 09 reserves the Pedersen primary "
                                        f"anchor for `CFA Relevance: extension` cards "
                                        f"(per DEC-17); got `CFA Relevance: "
                                        f"{relevance_for_sub}` with "
                                        f"`{PEDERSEN_PDF}` as Primary raw source"))
    if card_sub == "05":
        # v4 AC-51 per-05-subcorpus stance vocabulary enforcement.
        # The 05 source-role map mandates `Source Stance: primary-damodaran`
        # on every 05 card (CFA-core AND extension). Legacy stances
        # (`theoretical` / `practitioner` / `mixed`) remain admissible
        # globally for 06/07/08 backwards compat; v3 stances
        # (`primary-cfa` / `primary-cochrane` / `primary-pedersen` /
        # `supporting-only`) remain admissible globally for 09; but on
        # 05 specifically every other admissible value bypasses the
        # source-role-map's single-value contract, so the per-05 branch
        # rejects them all. Mirrors the v3 Round-12 per-09-subcorpus
        # stance vocabulary discipline (see
        # `BL-20260505-stance-enum-vs-plan-vocabulary` Round-12
        # generalization).
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
        if stance_for_sub and stance_for_sub not in {
            "primary-damodaran", "primary-cfa-notes",
        }:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 05 requires `Source Stance` ∈ "
                                    f"{{primary-damodaran, primary-cfa-notes}} "
                                    f"per `_source_role_map.md` (primary-cfa-notes "
                                    f"is admissible because the source matrix "
                                    f"authorizes `notes/CFA_note_2.ocr.pdf` for 05); "
                                    f"got `Source Stance: {stance_for_sub}` "
                                    f"(legacy `theoretical`/`practitioner`/"
                                    f"`mixed` remain allowed in 06/07/08; v3 "
                                    f"`primary-cfa`/`primary-cochrane`/"
                                    f"`primary-pedersen`/`supporting-only` "
                                    f"remain allowed in 09; both sets are "
                                    f"rejected on 05)"))
    if card_sub == "03":
        # v5 AC-68 per-03-subcorpus stance vocabulary enforcement.
        # The 03 source-role map applies the v5 DEC-2 hybrid policy:
        # admissible stances on 03 cards are `primary-penman` (analytical
        # / extension cards anchored on Penman 5ed) and `primary-cfa`
        # (CFA-curriculum-anchored standards / mechanics cards). Every
        # other admissible value bypasses the source-role-map's hybrid
        # contract: legacy stances (`theoretical` / `practitioner` /
        # `mixed`) remain admissible globally for 06/07/08; v3 stances
        # (`primary-cochrane` / `primary-pedersen` / `supporting-only`)
        # remain admissible globally for 09; v4 stance
        # (`primary-damodaran`) remains admissible globally for 05; but
        # on 03 specifically every value outside the hybrid set is
        # rejected. Mirrors the v3 Round-12 per-09 and v4 per-05
        # stance vocabulary discipline (see
        # `BL-20260505-stance-enum-vs-plan-vocabulary`).
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
        if stance_for_sub and stance_for_sub not in {
            "primary-penman", "primary-cfa", "primary-cfa-notes",
        }:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 03 requires "
                                    f"`Source Stance` ∈ {{primary-penman, "
                                    f"primary-cfa, primary-cfa-notes}} per "
                                    f"the v5 DEC-2 hybrid policy in "
                                    f"`_source_role_map.md` "
                                    f"(primary-cfa-notes is admissible because "
                                    f"the source matrix authorizes "
                                    f"`notes/CFA_note_2.ocr.pdf` for 03); got "
                                    f"`Source Stance: {stance_for_sub}` "
                                    f"(legacy `theoretical`/`practitioner`/"
                                    f"`mixed` remain allowed in 06/07/08; "
                                    f"v3 `primary-cochrane`/"
                                    f"`primary-pedersen`/`supporting-only` "
                                    f"remain allowed in 09; v4 "
                                    f"`primary-damodaran` remains allowed "
                                    f"in 05; all are rejected on 03)"))
    if card_sub == "01":
        # v7 AC-1 per-01-subcorpus stance vocabulary enforcement.
        # The 01 source-role map narrows admissible stances to
        # `primary-cfa-notes` (the default for cards anchored on the
        # OCR'd CFA notes PDF) and `primary-cfa` (reserved for cards
        # whose Vol.1 narrow span has been verified). Every other
        # admissible value bypasses the source-role-map's single-
        # source-family contract: legacy stances (`theoretical` /
        # `practitioner` / `mixed`) remain admissible globally for
        # 06/07/08; v3 stances (`primary-cochrane` /
        # `primary-pedersen` / `supporting-only`) remain admissible
        # globally for 09; v4 stance (`primary-damodaran`) remains
        # admissible globally for 05; v5 stance (`primary-penman`)
        # remains admissible globally for 03; but on 01 specifically
        # every value outside the two-element set is rejected. Mirrors
        # the v3 Round-12 per-09, v4 per-05, and v5 per-03 stance
        # vocabulary discipline (see
        # `BL-20260505-stance-enum-vs-plan-vocabulary`).
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
        if stance_for_sub and stance_for_sub not in {
            "primary-cfa-notes", "primary-cfa",
        }:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 01 requires "
                                    f"`Source Stance` ∈ {{primary-cfa-notes, "
                                    f"primary-cfa}} per the v7 plan's AC-1 "
                                    f"audit-stance invariant in "
                                    f"`_source_role_map.md`; got "
                                    f"`Source Stance: {stance_for_sub}` "
                                    f"(legacy `theoretical`/`practitioner`/"
                                    f"`mixed` remain allowed in 06/07/08; "
                                    f"v3 `primary-cochrane`/"
                                    f"`primary-pedersen`/`supporting-only` "
                                    f"remain allowed in 09; v4 "
                                    f"`primary-damodaran` remains allowed "
                                    f"in 05; v5 `primary-penman` remains "
                                    f"allowed in 03; all are rejected on 01)"))
    if card_sub == "17":
        # v8 AC-0 per-17-subcorpus stance vocabulary enforcement
        # (Ethics & Professional Standards). The 17 source-role map
        # narrows admissible stances to `primary-cfa` (the default for
        # Standards / Code / GIPS doctrine cards anchored on CFA L1
        # Vol.6 Readings 56-60) and `primary-cfa-notes` (reserved for
        # application case cards anchored on `notes/CFA_note_2.ocr.pdf`
        # pp.115-117). Every other admissible value bypasses the
        # source-role-map's single-source-family contract: legacy
        # stances (`theoretical` / `practitioner` / `mixed`) remain
        # admissible globally for 06/07/08; v3 stances (`primary-
        # cochrane` / `primary-pedersen` / `supporting-only`) remain
        # admissible globally for 09; v4 stance (`primary-damodaran`)
        # remains admissible globally for 05; v5 stance (`primary-
        # penman`) remains admissible globally for 03; but on 17
        # specifically every value outside the two-element set is
        # rejected. Mirrors the v7 AC-1 per-01 stance discipline.
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
        if stance_for_sub and stance_for_sub not in {
            "primary-cfa", "primary-cfa-notes",
        }:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 17 requires "
                                    f"`Source Stance` ∈ {{primary-cfa, "
                                    f"primary-cfa-notes}} per the v8 plan's "
                                    f"AC-1 audit-stance invariant in "
                                    f"`_source_role_map.md`; got "
                                    f"`Source Stance: {stance_for_sub}` "
                                    f"(legacy `theoretical`/`practitioner`/"
                                    f"`mixed` remain allowed in 06/07/08; "
                                    f"v3 `primary-cochrane`/"
                                    f"`primary-pedersen`/`supporting-only` "
                                    f"remain allowed in 09; v4 "
                                    f"`primary-damodaran` remains allowed "
                                    f"in 05; v5 `primary-penman` remains "
                                    f"allowed in 03; all are rejected on 17)"))
    if card_sub == "02":
        # v10 AC-1 per-02-subcorpus stance vocabulary enforcement
        # (Economics). The 02 source-role map applies the v10 FRA-mirror
        # tri-anchor design: admissible stances on 02 cards are
        # `primary-cfa` (CFA L1 Vol.1-2 Economics readings),
        # `primary-mwg` (Mas-Colell+Whinston+Green micro-foundation cards
        # and utility-theory bridge cards per resolved DEC-4),
        # `primary-romer` (Romer Advanced Macroeconomics macro-foundation
        # cards), and `primary-cfa-notes` (notes/CFA_note_2.ocr.pdf for
        # cards anchored on the personal-notes economics chapters
        # pp.90-99). Every other admissible value bypasses the
        # source-role-map's tri-anchor contract: legacy stances
        # (`theoretical` / `practitioner` / `mixed`) remain admissible
        # globally for 06/07/08; v3 stances (`primary-cochrane` /
        # `primary-pedersen` / `supporting-only`) remain admissible
        # globally for 09; v4 stance (`primary-damodaran`) remains
        # admissible globally for 05; v5 stance (`primary-penman`)
        # remains admissible globally for 03; but on 02 specifically
        # every value outside the four-element set is rejected.
        # `supporting-only` is excluded for FRA-pattern parity (matches
        # v5 per-03 exclusion of `supporting-only`). Mirrors the v5 AC-68
        # per-03, v4 per-05, v7 per-01, and v8 per-17 stance vocabulary
        # discipline.
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
        if stance_for_sub and stance_for_sub not in {
            "primary-cfa", "primary-mwg", "primary-romer", "primary-cfa-notes",
        }:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 02 requires "
                                    f"`Source Stance` ∈ {{primary-cfa, "
                                    f"primary-mwg, primary-romer, "
                                    f"primary-cfa-notes}} per the v10 "
                                    f"FRA-mirror tri-anchor design in "
                                    f"`_source_role_map.md` (primary-cfa-notes "
                                    f"is admissible because the source matrix "
                                    f"authorizes `notes/CFA_note_2.ocr.pdf` "
                                    f"for 02); got `Source Stance: "
                                    f"{stance_for_sub}` (legacy `theoretical`/"
                                    f"`practitioner`/`mixed` remain allowed "
                                    f"in 06/07/08; v3 `primary-cochrane`/"
                                    f"`primary-pedersen`/`supporting-only` "
                                    f"remain allowed in 09; v4 "
                                    f"`primary-damodaran` remains allowed "
                                    f"in 05; v5 `primary-penman` remains "
                                    f"allowed in 03; all are rejected on 02; "
                                    f"`supporting-only` is excluded for "
                                    f"FRA-pattern parity)"))
    if card_sub == "11":
        # v11 AC-2 per-11-subcorpus stance vocabulary enforcement
        # (Risk Management). The 11 source-role map applies the v11
        # FRA-mirror bi-anchor design (mirroring v5 FRA's primary-penman
        # + primary-cfa pair, extended with primary-cfa-notes for the
        # 5 ledger-mapped Batch 1 cards from notes Ch.11 pp.81-88):
        # admissible stances on 11 cards are `primary-cfa` (CFA L1
        # Vol.6 risk-relevant readings), `primary-mcneil` (McNeil+Frey+
        # Embrechts QRM 2015 Revised cards), and `primary-cfa-notes`
        # (notes/CFA_note_2.ocr.pdf pp.81-88 for Batch 1 mechanics
        # cards). Every other admissible value bypasses the source-
        # role-map's bi-anchor + notes-bridge contract: legacy stances
        # (`theoretical` / `practitioner` / `mixed`) remain admissible
        # globally for 06/07/08; v3 stances (`primary-cochrane` /
        # `primary-pedersen` / `supporting-only`) remain admissible
        # globally for 09; v4 stance (`primary-damodaran`) remains
        # admissible globally for 05; v5 stance (`primary-penman`)
        # remains admissible globally for 03; v10 stances (`primary-mwg`
        # / `primary-romer`) remain admissible globally for 02; but on
        # 11 specifically every value outside the three-element set is
        # rejected. `primary-crepey` is explicitly excluded per the
        # resolved per-11 stance vocabulary (matrix authorizes Crepey
        # for `06, 11` so cards may cite Crepey in `Supporting sources:`
        # for portfolio-XVA aggregation, but `primary-crepey` stance is
        # rejected on 11). `supporting-only` is excluded for FRA-pattern
        # parity (matches v5 per-03 exclusion). Mirrors the v5 AC-68
        # per-03, v4 per-05, v7 per-01, v8 per-17, and v10 per-02
        # stance vocabulary discipline.
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
        if stance_for_sub and stance_for_sub not in {
            "primary-cfa", "primary-mcneil", "primary-cfa-notes",
        }:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 11 requires "
                                    f"`Source Stance` ∈ {{primary-cfa, "
                                    f"primary-mcneil, primary-cfa-notes}} per "
                                    f"the v11 FRA-mirror bi-anchor design in "
                                    f"`_source_role_map.md` (primary-cfa-notes "
                                    f"is admissible because the source matrix "
                                    f"authorizes `notes/CFA_note_2.ocr.pdf` "
                                    f"for 11); got `Source Stance: "
                                    f"{stance_for_sub}` (legacy `theoretical`/"
                                    f"`practitioner`/`mixed` remain allowed "
                                    f"in 06/07/08; v3 `primary-cochrane`/"
                                    f"`primary-pedersen`/`supporting-only` "
                                    f"remain allowed in 09; v4 "
                                    f"`primary-damodaran` remains allowed "
                                    f"in 05; v5 `primary-penman` remains "
                                    f"allowed in 03; v10 `primary-mwg`/"
                                    f"`primary-romer` remain allowed in 02; "
                                    f"all are rejected on 11; "
                                    f"`primary-crepey` is excluded per the "
                                    f"resolved per-11 stance vocabulary "
                                    f"(Crepey is supporting-only on 11); "
                                    f"`supporting-only` is excluded for "
                                    f"FRA-pattern parity)"))
    if card_sub == "10":
        # Per-subcorpus 10 stance vocabulary enforcement (Behavioral
        # Finance). The 10 source-role map applies a tetra-anchor design:
        # admissible stances on 10 cards are `primary-shleifer` (Shleifer
        # 2000 Inefficient Markets — noise-trader / limits-of-arbitrage /
        # sentiment-driven mispricing anchor for academic-theory cards),
        # `primary-gennaioli-shleifer` (Gennaioli + Shleifer 2018 A Crisis
        # of Beliefs — diagnostic-expectations / belief-driven-crisis
        # anchor for narrative-empirical crisis-postmortem cards),
        # `primary-cfa` (admit-only-defensive — admitted by enum + per-10
        # branch but no current be-* card cites CFA L1 because no
        # canonical behavioral Vol/Reading is mapped), and
        # `primary-cfa-notes` (admit-only-defensive — admitted but the
        # OCR audit found zero anchorable behavioral chapters in
        # `notes/CFA_note_2.ocr.pdf`; see
        # `_corpus_planning/08_subcorpus_10_stance_vocabulary.md` for the
        # audit documentation). Every other admissible value bypasses
        # the source-role-map's tetra-anchor contract: legacy stances
        # (`theoretical` / `practitioner` / `mixed`) are rejected under
        # the closed-vertical stance policy; subcorpus-09 stances
        # (`primary-cochrane` / `primary-pedersen` / `supporting-only`)
        # remain allowed only on 09; `primary-damodaran` remains
        # allowed only on 05; `primary-penman` remains allowed only on
        # 03; subcorpus-02 stances (`primary-mwg` / `primary-romer`)
        # remain allowed only on 02; `primary-mcneil` remains allowed
        # only on 11; but on 10 specifically every value outside the
        # four-element set is rejected. `supporting-only` is excluded
        # for FRA-pattern parity (matches the per-03, per-02, per-11
        # exclusions). Mirrors the same per-NN stance vocabulary
        # discipline used across the other closed verticals.
        #
        # Additionally, FM006-COUPLING enforces strict `startswith`
        # coupling between each admissible stance and its anchor PDF
        # path (stricter than the existing per-mcneil substring
        # containment). A stance / Primary-raw-source mismatch emits
        # an FM006-COUPLING diagnostic naming the expected and actual
        # PDF paths. The coupling is defense-in-depth alongside the
        # per-stance elif branches at the top of FM006 (those branches
        # use substring `in` for cross-subcorpus integrity; the per-10
        # block adds startswith strictness for behavioral cards).
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
        if stance_for_sub and stance_for_sub not in {
            "primary-shleifer", "primary-gennaioli-shleifer",
            "primary-cfa", "primary-cfa-notes",
        }:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 10 requires "
                                    f"`Source Stance` ∈ {{primary-shleifer, "
                                    f"primary-gennaioli-shleifer, "
                                    f"primary-cfa, primary-cfa-notes}} per "
                                    f"the behavioral-finance tetra-anchor "
                                    f"stance vocabulary in "
                                    f"`_corpus_planning/08_subcorpus_10_"
                                    f"stance_vocabulary.md`; got "
                                    f"`Source Stance: {stance_for_sub}` "
                                    f"(legacy `theoretical`/`practitioner`/"
                                    f"`mixed` are rejected under the "
                                    f"closed-vertical stance policy; "
                                    f"subcorpus-09 `primary-cochrane`/"
                                    f"`primary-pedersen`/`supporting-only` "
                                    f"remain allowed only in 09; "
                                    f"`primary-damodaran` remains allowed "
                                    f"only in 05; `primary-penman` remains "
                                    f"allowed only in 03; subcorpus-02 "
                                    f"`primary-mwg`/`primary-romer` remain "
                                    f"allowed only in 02; `primary-mcneil` "
                                    f"remains allowed only in 11; all are "
                                    f"rejected on 10; "
                                    f"`primary-hart-mascolell` is excluded "
                                    f"globally per CITE-009 because the "
                                    f"matrix row is "
                                    f"`primary_or_supporting: supporting`; "
                                    f"`supporting-only` is excluded for "
                                    f"FRA-pattern parity)"))
        # FM006-COUPLING: per-10 startswith coupling for the 4 admissible
        # stances. The check passes if and only if the (stripped) Primary
        # raw source starts with the corresponding PDF path. Stricter
        # than the per-mcneil / per-mwg / per-penman substring `in`
        # checks because forward-position coupling is the strongest
        # safeguard against accidental path-prefix drift (e.g., a card
        # citing `notes/old_dir/Shleifer_2000_Inefficient_Markets.pdf`
        # would pass `in` substring containment but fail startswith,
        # surfacing the path drift immediately).
        primary_raw = fm.get("Primary raw source", "").strip()
        _PER_10_COUPLING = {
            "primary-shleifer": SHLEIFER_PDF,
            "primary-gennaioli-shleifer": GENNAIOLI_SHLEIFER_PDF,
            "primary-cfa": CFA_COMBINED_PDF,
            "primary-cfa-notes": CFA_NOTES_PDF,
        }
        expected_pdf = _PER_10_COUPLING.get(stance_for_sub)
        if expected_pdf and not primary_raw.startswith(expected_pdf):
            diags.append(Diagnostic("ERROR", card, 1, "FM006-COUPLING",
                                    f"subcorpus 10 `Source Stance: "
                                    f"{stance_for_sub}` requires "
                                    f"`Primary raw source` to START WITH "
                                    f"`{expected_pdf}` (strict startswith "
                                    f"FM006-COUPLING for the behavioral-"
                                    f"finance stance vocabulary); "
                                    f"got `{primary_raw}`"))
    if card_sub == "06":
        # Per-subcorpus 06 stance vocabulary enforcement (Fixed Income &
        # Credit). The 06 source-role map narrows admissible stances to
        # `{primary-cfa, primary-hull, primary-lando, primary-brigo,
        # primary-crepey, supporting-only}` per the enforced-vocabulary
        # decision. `supporting-only` on 06 additionally requires the
        # Primary raw source to be in `SUBCORPUS_06_PRIMARIES`.
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
        allowed_06 = {
            "primary-cfa", "primary-hull", "primary-lando",
            "primary-brigo", "primary-crepey", "supporting-only",
        }
        if stance_for_sub and stance_for_sub not in allowed_06:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 06 requires "
                                    f"`Source Stance` ∈ {{primary-cfa, "
                                    f"primary-hull, primary-lando, "
                                    f"primary-brigo, primary-crepey, "
                                    f"supporting-only}} per the "
                                    f"enforced stance vocabulary in "
                                    f"`_source_role_map.md`; got "
                                    f"`Source Stance: {stance_for_sub}` "
                                    f"(legacy stances and cross-subcorpus "
                                    f"stances are rejected on 06)"))
        if stance_for_sub == "supporting-only":
            primary_for_sub = fm.get("Primary raw source", "")
            if not any(pdf in primary_for_sub for pdf in SUBCORPUS_06_PRIMARIES):
                diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                        f"subcorpus 06 `Source Stance: "
                                        f"supporting-only` requires "
                                        f"`Primary raw source` to cite one "
                                        f"of the 06-admissible primary "
                                        f"anchors (CFA L1 combined PDF / "
                                        f"Hull / Lando / Brigo+Mercurio / "
                                        f"Crepey+Bielecki+Brigo); got "
                                        f"`{primary_for_sub.strip()}`"))
    if card_sub == "07":
        # Per-subcorpus 07 stance vocabulary enforcement (Derivatives &
        # Volatility). Admissible stances on 07 are `{primary-cfa,
        # primary-hull, primary-glasserman, supporting-only}`.
        # `supporting-only` on 07 additionally requires the Primary raw
        # source to be in `SUBCORPUS_07_PRIMARIES`.
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
        allowed_07 = {
            "primary-cfa", "primary-hull", "primary-glasserman",
            "supporting-only",
        }
        if stance_for_sub and stance_for_sub not in allowed_07:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 07 requires "
                                    f"`Source Stance` ∈ {{primary-cfa, "
                                    f"primary-hull, primary-glasserman, "
                                    f"supporting-only}} per the "
                                    f"enforced stance vocabulary in "
                                    f"`_source_role_map.md`; got "
                                    f"`Source Stance: {stance_for_sub}`"))
        if stance_for_sub == "supporting-only":
            primary_for_sub = fm.get("Primary raw source", "")
            if not any(pdf in primary_for_sub for pdf in SUBCORPUS_07_PRIMARIES):
                diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                        f"subcorpus 07 `Source Stance: "
                                        f"supporting-only` requires "
                                        f"`Primary raw source` to cite one "
                                        f"of the 07-admissible primary "
                                        f"anchors (CFA L1 combined PDF / "
                                        f"Hull / Glasserman); got "
                                        f"`{primary_for_sub.strip()}`"))
    if card_sub == "08":
        # Per-subcorpus 08 stance vocabulary enforcement (Convertible
        # Bonds, specialty drill). Admissible stances are inventory-
        # derived from the 24 `cb-*.md` cards' `Primary raw source:`
        # distribution plus `supporting-only`. See
        # `_corpus_planning/07_subcorpus_08_stance_vocabulary.md` for the
        # finalized set rationale.
        stance_for_sub = fm.get("Source Stance", "").strip().lower()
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
        if stance_for_sub and stance_for_sub not in allowed_08:
            diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                    f"subcorpus 08 requires "
                                    f"`Source Stance` ∈ {{primary-calamos, "
                                    f"primary-despiegeleer, primary-hull, "
                                    f"primary-lando, primary-glasserman, "
                                    f"primary-anduquan, primary-anduquan-3ed, "
                                    f"primary-csrc, primary-lianhe-research, "
                                    f"primary-nafmii-dajia, primary-sse-szse, "
                                    f"primary-sjtu-antai, primary-hkex, "
                                    f"supporting-only}} "
                                    f"per the finalized 08 vocabulary in "
                                    f"`_corpus_planning/07_subcorpus_08_stance_vocabulary.md`; "
                                    f"got `Source Stance: {stance_for_sub}`"))
        if stance_for_sub == "supporting-only":
            primary_for_sub = fm.get("Primary raw source", "")
            if not any(pdf in primary_for_sub for pdf in SUBCORPUS_08_PRIMARIES):
                diags.append(Diagnostic("ERROR", card, 1, "FM006",
                                        f"subcorpus 08 `Source Stance: "
                                        f"supporting-only` requires "
                                        f"`Primary raw source` to cite one "
                                        f"of the 08-admissible primary "
                                        f"anchors; got "
                                        f"`{primary_for_sub.strip()}`"))

    primary_raw = fm.get("Primary raw source", "")
    diags.extend(_check_citation(card, primary_raw, "Primary raw source", src_matrix, repo_root))
    supporting_raw = fm.get("Supporting sources", "")
    if supporting_raw and supporting_raw.strip() not in ("-", "none", "None", "n/a"):
        for piece in re.split(r";\s*", supporting_raw):
            if piece.strip() and piece.strip() not in ("-", "none", "None"):
                diags.extend(_check_citation(card, piece, "Supporting sources", src_matrix, repo_root))
    return diags


def _check_citation(
    card: Path, citation: str, label: str, src_matrix: dict, repo_root: Path
) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    if not citation.strip():
        return diags
    if ".epub" in citation.lower():
        diags.append(Diagnostic("ERROR", card, 1, "EPUB-001",
                                f"`{label}` cites an EPUB ({citation.strip()}); "
                                f"EPUBs are non-quotable per DEC-2 (CLAUDE.md Critical Rule 4)"))
        return diags
    cited_path = re.match(
        r"([\w./_\-一-鿿（）()\s&,"
        r"—“”"  # em dash, curly double quotes
        r"　-〿"        # CJK symbols & punctuation (、 etc.)
        r"＀-￯"        # halfwidth/fullwidth forms (： ， etc.)
        r"]+\.pdf)",
        citation.strip(),
    )
    if not cited_path:
        diags.append(Diagnostic("ERROR", card, 1, "CITE-001",
                                f"`{label}: {citation.strip()}` does not start with a recognizable PDF path"))
        return diags
    path_str = cited_path.group(1).strip()
    if path_str not in src_matrix["paths"]:
        diags.append(Diagnostic("ERROR", card, 1, "CITE-002",
                                f"`{label}` path `{path_str}` is not listed in "
                                f"`_corpus_planning/05_source_matrix.md`"))
        return diags
    if src_matrix["quotable"].get(path_str) != "yes":
        diags.append(Diagnostic("ERROR", card, 1, "CITE-003",
                                f"`{label}` path `{path_str}` is marked `quotable: "
                                f"{src_matrix['quotable'].get(path_str)}` in the source matrix"))
        return diags
    card_sub = _card_subcorpus(card, repo_root)
    if card_sub is not None:
        authorized = src_matrix.get("subcorpora", {}).get(path_str, set())
        if card_sub not in authorized:
            diags.append(Diagnostic("ERROR", card, 1, "CITE-012",
                                    f"`{label}` path `{path_str}` is not authorized for "
                                    f"subcorpus `{card_sub}`; the source matrix's "
                                    f"`subcorpora` column lists "
                                    f"{sorted(authorized) if authorized else '∅'}. "
                                    f"Extend the row's `subcorpora` cell when this "
                                    f"vertical begins authoring "
                                    f"(`_corpus_planning/05_source_matrix.md`)"))
    role = src_matrix.get("role", {}).get(path_str, "")
    if label == "Primary raw source" and role == "supporting":
        diags.append(Diagnostic("ERROR", card, 1, "CITE-009",
                                f"`Primary raw source:` cites `{path_str}` which is "
                                f"`primary_or_supporting: supporting` in "
                                f"`_corpus_planning/05_source_matrix.md`; supporting "
                                f"sources are allowed only in `Supporting sources:`"))
    rating = src_matrix["rating"].get(path_str, "")
    if rating and not (rating.startswith("OK") or rating.startswith("GOOD")):
        diags.append(Diagnostic("ERROR", card, 1, "CITE-004",
                                f"`{label}` path `{path_str}` has audit rating `{rating}`; "
                                f"only OK or GOOD sources are quotable"))
    if path_str == CFA_COMBINED_PDF:
        if not CFA_VOLUME_RE.search(citation):
            diags.append(Diagnostic("ERROR", card, 1, "CITE-005",
                                    f"citation against the combined CFA L1 PDF must use the "
                                    f"`Vol.<N>/pp.<P-Q>` qualifier (AC-2.1); got `{citation.strip()}`"))
    elif not PAGE_RE.search(citation):
        diags.append(Diagnostic("ERROR", card, 1, "CITE-006",
                                f"`{label}` requires a `pp.<N-M>` page range; got `{citation.strip()}`"))
    m = re.search(r"pp\.(\d+)(?:-(\d+))?", citation)
    if m:
        start_page = int(m.group(1))
        end_page = int(m.group(2)) if m.group(2) else start_page
        if end_page < start_page:
            diags.append(Diagnostic("ERROR", card, 1, "CITE-010",
                                    f"`{label}` page range `pp.{start_page}-{end_page}` "
                                    f"has start > end; ranges must be non-decreasing "
                                    f"(got `{citation.strip()}`)"))
        else:
            banned_lo, banned_hi = HULL_BANNED_RANGE
            if (path_str == HULL_PDF
                    and start_page <= banned_hi and end_page >= banned_lo):
                diags.append(Diagnostic("ERROR", card, 1, "CITE-011",
                                        f"`{label}` cites Hull `pp.{start_page}-{end_page}` "
                                        f"which overlaps the banned span "
                                        f"pp.{banned_lo}-{banned_hi}; those pages cover "
                                        f"credit derivatives, not convertibles. Use "
                                        f"Hull §10.11 pp.241-242 (embedded-call view) or "
                                        f"§27.4 pp.650-653 (convertible tree with credit) "
                                        f"per `_style_guide.md`"))
            if path_str != CFA_COMBINED_PDF:
                file_path = repo_root / path_str
                if file_path.exists():
                    pages = _pdf_page_count(file_path)
                    if pages is not None and end_page > pages:
                        diags.append(Diagnostic("ERROR", card, 1, "CITE-007",
                                                f"`{label}` page {end_page} exceeds PDF page count {pages} "
                                                f"for `{path_str}`"))
    return diags


_PDF_PAGES_CACHE: dict[Path, Optional[int]] = {}


def _pdf_page_count(path: Path) -> Optional[int]:
    if path in _PDF_PAGES_CACHE:
        return _PDF_PAGES_CACHE[path]
    try:
        proc = subprocess.run(
            ["pdfinfo", str(path)],
            check=False, capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=20,
        )
        for line in proc.stdout.splitlines():
            if line.startswith("Pages:"):
                pages = int(line.split(":", 1)[1].strip())
                _PDF_PAGES_CACHE[path] = pages
                return pages
    except (OSError, ValueError, subprocess.TimeoutExpired):
        pass
    _PDF_PAGES_CACHE[path] = None
    return None


def _check_body_sections(card: Path, body: str, body_start: int) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    last_index = -1
    for section in REQUIRED_SECTIONS:
        idx = body.find("\n" + section)
        if idx == -1 and not body.startswith(section):
            diags.append(Diagnostic("ERROR", card, body_start, "SEC-001",
                                    f"required section `{section}` missing"))
            continue
        if idx == -1:
            idx = 0
        if idx < last_index:
            diags.append(Diagnostic("ERROR", card, body_start, "SEC-002",
                                    f"section `{section}` appears out of canonical order"))
        last_index = idx
    intuition_pos = body.find("## Intuition")
    if intuition_pos != -1:
        defn_pos = body.find("## Definition", intuition_pos)
        if defn_pos == -1:
            defn_pos = len(body)
        intuition_section = body[intuition_pos:defn_pos]
        if "```" not in intuition_section:
            diags.append(Diagnostic("ERROR", card, body_start, "SEC-003",
                                    "## Intuition section must include at least one fenced code block "
                                    "(ASCII diagram)"))
    return diags


_UNCITED_PLACEHOLDER_RE = re.compile(
    r"\[UNCITED\s+[—\-–]\s+verify\]", re.IGNORECASE
)


def _check_uncited_placeholders(card: Path, body: str,
                                body_start: int) -> list[Diagnostic]:
    """AC-20 / CITE-013: warn for every `[UNCITED — verify]` placeholder.

    The token is allowed during card drafting but must be removed before
    AC-23 / AC-26 closure. The diagnostic is emitted at WARNING severity;
    the existing `--strict` flag elevates WARNINGs to ERRORs at closure
    time. The pattern accepts em-dash, en-dash, and hyphen between
    `UNCITED` and `verify` so authors don't trip on punctuation choice.
    """
    diags: list[Diagnostic] = []
    for m in _UNCITED_PLACEHOLDER_RE.finditer(body):
        # Compute the line number relative to the card by counting
        # newlines in body[:m.start()].
        line_offset = body[:m.start()].count("\n")
        line_no = body_start + line_offset
        snippet = body[m.start():m.start() + 80].splitlines()[0]
        diags.append(Diagnostic(
            "WARNING", card, line_no, "CITE-013",
            f"`[UNCITED — verify]` placeholder present (line context: "
            f"`{snippet}`). The token is permitted during drafting but "
            f"must be removed before AC-23 / AC-26 closure; under "
            f"`--strict`, this WARNING is elevated to ERROR.",
        ))
    return diags


def _check_body_text_for_epub(card: Path, body: str, body_start: int) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    epub_hits = re.findall(r"\b[\w./_-]*\.epub\b", body)
    for hit in epub_hits:
        diags.append(Diagnostic("ERROR", card, body_start, "EPUB-002",
                                f"card body cites an EPUB (`{hit}`); EPUBs are non-quotable per DEC-2"))
    for m in SOURCE_TEXT_RE.finditer(body):
        source_text = m.group(1)
        for pattern in EPUB_BLACKLIST_CITE_PATTERNS:
            pm = pattern.search(source_text)
            if pm:
                diags.append(Diagnostic("ERROR", card, body_start, "EPUB-003",
                                        f"card body `**Source:**` marker cites a blacklisted "
                                        f"EPUB by author/title (matched `{pm.group()}`); "
                                        f"EPUBs are non-quotable per DEC-2 — see "
                                        f"`_corpus_planning/05_source_matrix.md` `quotable: no` "
                                        f"rows for the blacklisted set"))
                break
    return diags


def _classify_numeric_line(line: str) -> str:
    """Return one of `prohibited`, `allowed`, `ignored` for a single line."""
    stripped = line.strip()
    if not stripped:
        return "ignored"
    if CITATION_IGNORE_RE.search(stripped) and not re.search(r"\d+\s*[%$]\s*$", stripped):
        cleaned = CITATION_IGNORE_RE.sub("", stripped)
        if not re.search(r"\d", cleaned):
            return "ignored"
    if PROHIBITED_NUMERIC_LEADERS.match(stripped):
        return "prohibited"
    if PROHIBITED_NUMERIC_INLINE.search(stripped):
        return "prohibited"
    if NUMERIC_KV_RE.search(stripped) and not stripped.startswith("|"):
        return "prohibited"
    if NUMERIC_EQUALITY_RE.match(stripped) and not re.search(r"[A-Za-z_]\(", stripped):
        return "prohibited"
    return "allowed"


_PRIMITIVE_INSTANTIATION_RE = re.compile(
    r"<!--\s*primitive:\s*[\w-]+\s+source:\s*[\w./_-]+\s*-->"
)


def _check_numerical_examples(card: Path, body: str, body_start: int) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    in_code = False
    fence_is_primitive = False
    fence_first_line = False
    arithmetic_streak = 0
    streak_first_line = 0
    for offset, line in enumerate(body.splitlines()):
        line_no = body_start + offset
        if line.strip().startswith("```"):
            in_code = not in_code
            fence_first_line = in_code
            fence_is_primitive = False
            arithmetic_streak = 0
            continue
        if in_code and fence_first_line:
            fence_first_line = False
            if _PRIMITIVE_INSTANTIATION_RE.search(line):
                fence_is_primitive = True
                continue
        if in_code and fence_is_primitive:
            continue
        kind = _classify_numeric_line(line)
        if kind == "prohibited":
            diags.append(Diagnostic("ERROR", card, line_no, "NUM-001",
                                    f"prohibited numerical example: `{line.strip()[:80]}`"))
        if ARITHMETIC_LINE_RE.search(line) and not _is_citation_like(line):
            if arithmetic_streak == 0:
                streak_first_line = line_no
            arithmetic_streak += 1
            if arithmetic_streak >= 3:
                diags.append(Diagnostic("ERROR", card, streak_first_line, "NUM-002",
                                        "consecutive arithmetic block (>=3 lines with both operators "
                                        "and numerals); convert to symbolic reasoning or move to a "
                                        "raw-source escalation note"))
                arithmetic_streak = 0
        else:
            arithmetic_streak = 0
    return diags


def _walk_cards(roots: list[Path], repo_root: Path) -> list[Path]:
    del repo_root
    found: list[Path] = []
    for root in roots:
        if root.is_file():
            if root.suffix == ".md":
                found.append(root.resolve())
            continue
        if not root.exists():
            print(f"error: path does not exist: {root}", file=sys.stderr)
            sys.exit(2)
        for p in sorted(root.rglob("*.md")):
            found.append(p.resolve())
    return found


def _is_auxiliary_file(card: Path) -> bool:
    return card.name.startswith("_") or card.name == "INDEX.md" or card.name == "README.md"


_OBJECT_ARRAY_TOKEN_RE = re.compile(r"[{}\[\]]")


def _check_edges_raw(card: Path, text: str) -> list[Diagnostic]:
    """EDGE-001 — pre-flatten raw-frontmatter scan for malformed `edges:`
    syntax. Runs before `_split_frontmatter` joins bulleted edge lines
    with `"; "`, so it can still see object-array YAML / inline-JSON
    intent.

    Accepts ONLY the bulleted form:

        edges:
          - <edge_type>:<target>
          - <edge_type>:<target>

    Object-array YAML (`- {type: ..., target: ...}`) or inline list
    (`[{type: ..., target: ...}]`) is rejected with EDGE-001 because the
    `_split_frontmatter` flattener cannot round-trip it."""
    diags: list[Diagnostic] = []
    if not text.startswith("---\n"):
        return diags
    end = text.find("\n---\n", 4)
    if end == -1:
        return diags
    raw_fm = text[4:end]
    in_edges = False
    edges_start_line = -1
    for offset, line in enumerate(raw_fm.splitlines(), start=2):
        m = re.match(r"^([A-Za-z][A-Za-z_\- ]+):\s*(.*)$", line)
        if m and m.group(1).strip() in REQUIRED_FRONTMATTER + OPTIONAL_FRONTMATTER:
            key = m.group(1).strip()
            if key == "edges":
                in_edges = True
                edges_start_line = offset
                value = m.group(2).strip()
                if value:
                    if _OBJECT_ARRAY_TOKEN_RE.search(value):
                        diags.append(Diagnostic("ERROR", card, offset, "EDGE-001",
                            f"`edges:` value uses object-array or inline-list "
                            f"YAML syntax (`{value}`); the existing "
                            f"`_split_frontmatter` parser flattens bulleted "
                            f"continuation lines into a `\"; \"`-joined string, "
                            f"so the typed-edge schema MUST use bulleted form "
                            f"(`- <edge_type>:<target>`) instead"))
                    else:
                        diags.append(Diagnostic("ERROR", card, offset, "EDGE-001",
                            f"`edges:` field uses inline scalar syntax "
                            f"(`{value}`); the schema requires the `edges:` "
                            f"line to be empty and each edge to live on its "
                            f"own bulleted continuation line `- <type>:<target>`"))
            else:
                in_edges = False
        elif in_edges:
            stripped = line.strip()
            if not stripped:
                continue
            if _OBJECT_ARRAY_TOKEN_RE.search(stripped):
                diags.append(Diagnostic("ERROR", card, offset, "EDGE-001",
                    f"`edges:` continuation line uses object-array or "
                    f"inline-list YAML syntax (`{stripped}`); the schema "
                    f"requires bulleted `- <edge_type>:<target>` lines"))
                continue
            if not stripped.startswith("- "):
                diags.append(Diagnostic("ERROR", card, offset, "EDGE-001",
                    f"`edges:` continuation line `{stripped}` does not "
                    f"start with `- ` (bulleted form)"))
                continue
            body_part = stripped[2:].strip()
            if ":" not in body_part:
                diags.append(Diagnostic("ERROR", card, offset, "EDGE-001",
                    f"`edges:` entry `{body_part}` missing the "
                    f"`<edge_type>:<target>` colon separator"))
    return diags


def _resolve_edge_target(card: Path, target: str, repo_root: Path) -> Optional[Path]:
    """Return the on-disk Path the edge target resolves to, or None.
    Per DEC-2: basenames resolve within the card's subcorpus; paths
    containing `/` resolve repo-relative. Optional `#anchor` fragments
    are stripped before file lookup (Codex round-2 NEW_ISSUES fix)."""
    target = target.strip()
    if not target:
        return None
    if "#" in target:
        target = target.split("#", 1)[0].strip()
    if not target:
        return None
    if "/" in target:
        cand = repo_root / target
        if cand.is_file():
            return cand
        if not target.endswith(".md"):
            cand_md = repo_root / (target + ".md")
            if cand_md.is_file():
                return cand_md
        return None
    sibling = card.parent / target
    if sibling.is_file():
        return sibling
    if not target.endswith(".md"):
        sibling_md = card.parent / (target + ".md")
        if sibling_md.is_file():
            return sibling_md
    return None


def _check_edges_parsed(
    card: Path, fm: Optional[dict], repo_root: Path,
) -> list[Diagnostic]:
    """EDGE-002 — target not found. EDGE-004 — unknown edge type. Both
    operate on the `"; "`-joined value emitted by `_split_frontmatter`
    after EDGE-001 has already validated the raw bulleted syntax."""
    diags: list[Diagnostic] = []
    if not fm:
        return diags
    raw_edges = fm.get("edges", "").strip()
    if not raw_edges:
        return diags
    for edge in parse_edges(raw_edges):
        etype = edge["type"]
        target = edge["target"]
        if etype not in EDGE_TYPE_REGISTRY:
            diags.append(Diagnostic("ERROR", card, 1, "EDGE-004",
                f"`edges:` type `{etype}` is not in the registered set "
                f"{sorted(EDGE_TYPE_REGISTRY)}"))
            continue
        resolved = _resolve_edge_target(card, target, repo_root)
        if resolved is None:
            diags.append(Diagnostic("ERROR", card, 1, "EDGE-002",
                f"`edges:` target `{target}` does not resolve to an existing "
                f"`.md` file (tried sibling basename "
                f"`{card.parent.name}/{target}` and repo-relative path "
                f"`{target}`); per DEC-2 same-subcorpus targets are "
                f"basenames and cross-subcorpus targets are repo-relative "
                f"paths under `.claude/knowledge/`"))
    return diags


def _check_fence_languages(card: Path, body: str, body_start: int) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    for m in re.finditer(r"```([a-zA-Z]*)", body):
        lang = m.group(1).lower()
        if lang in BANNED_FENCE_LANGS:
            diags.append(Diagnostic("ERROR", card, body_start, "PRIM-006",
                                    f"fenced block language `{lang}` is a banned "
                                    f"image/diagram generator (Critical Rule 3 / "
                                    f"`_style_guide.md`: ASCII diagrams only); "
                                    f"replace with a hand-drawn ASCII block"))
    return diags


def lint_cards_path(card_paths: Iterable[Path],
                    repo_root: Path) -> list[Diagnostic]:
    src_matrix = _load_source_matrix(repo_root)
    diags: list[Diagnostic] = []
    for card in card_paths:
        if _is_auxiliary_file(card):
            continue
        text = card.read_text(encoding="utf-8")
        fm, body_start, body = _split_frontmatter(text)
        diags.extend(_check_edges_raw(card, text))
        diags.extend(_check_frontmatter(card, fm, src_matrix, repo_root))
        diags.extend(_check_edges_parsed(card, fm, repo_root))
        diags.extend(_check_body_sections(card, body, body_start))
        diags.extend(_check_body_text_for_epub(card, body, body_start))
        diags.extend(_check_numerical_examples(card, body, body_start))
        diags.extend(_check_uncited_placeholders(card, body, body_start))
        diags.extend(_check_citation_density(card, body, body_start, fm))
        diags.extend(_check_fence_languages(card, body, body_start))
        if _has_uncited_marker(body, fm):
            diags.append(Diagnostic("ERROR", card, body_start, "CITE-008",
                                    "`deliverable-ready: true` card still contains "
                                    "`[UNCITED — verify]` markers"))
    return diags


def _promote_warnings(diags: list[Diagnostic]) -> None:
    """Convert every WARNING-severity diagnostic to ERROR in place.

    Used by `main()` when `--strict` is set, so the promotion applies
    uniformly across all linter modes (default card lint, document
    mode, outline, skills, deps, primitives, style-guide).
    """
    for d in diags:
        if d.severity == "WARNING":
            d.severity = "ERROR"


def check_document(doc_path: Path, repo_root: Path) -> list[Diagnostic]:
    del repo_root
    if not doc_path.exists():
        print(f"error: document not found: {doc_path}", file=sys.stderr)
        sys.exit(2)
    diags: list[Diagnostic] = []
    text = doc_path.read_text(encoding="utf-8")
    diags.extend(_check_body_text_for_epub(doc_path, text, 1))
    diags.extend(_check_numerical_examples(doc_path, text, 1))
    diags.extend(_check_uncited_placeholders(doc_path, text, 1))
    diags.extend(_check_chapter_overview_coverage(doc_path, text))
    diags.extend(_check_explicit_map_overview_coverage(doc_path, text))
    return diags


# Sibling-module imports. Three sibling modules under `scripts/kb/` carry
# the bulk of the lint logic to keep this file under the 2000-line
# modularity limit:
#   `_lint_misc_gates.py`        — skills / deps / primitives / role-maps /
#                                   style-guide top-level gate entry points
#                                   (also re-exports `_parse_dep_graph`,
#                                   which `_lint_doc_overview` consumes).
#   `_lint_density.py`           — citation-density (DENS-001) helpers,
#                                   including `_slugify_heading` consumed
#                                   by `_lint_doc_overview`.
#   `_lint_doc_overview.py`      — outline + chapter-overview + explicit-map
#                                   (TRANS-001 / TRANS-002) helpers.
# Load order is intentional: `_lint_misc_gates` first (defines
# `_parse_dep_graph`), then `_lint_density` (defines `_slugify_heading`),
# then `_lint_doc_overview` (which imports both from this module's
# now-extended namespace).
_THIS_DIR_LC = Path(__file__).resolve().parent
if str(_THIS_DIR_LC) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR_LC))
from _lint_misc_gates import (  # noqa: E402, F401
    check_skills,
    check_deps,
    check_primitives,
    check_role_maps,
    check_style_guide,
    _parse_dep_graph,
    _find_cycle,
    _normalize_diagram,
    _load_shared_rule_ids,
    _parse_overrides_table,
    _role_map_row_card_token,
    _ROLE_MAP_ACTIVATED_SUBCORPORA,
    _ROLE_MAP_AUX_BASENAMES,
    _ROLE_MAP_AUX_PREFIX,
)
from _lint_density import (  # noqa: E402, F401
    _is_citation_like,
    _is_formula_only,
    _collect_footnote_definitions,
    _slugify_heading,
    _collect_card_headings,
    _collect_sourced_sections,
    _has_resolvable_footnote,
    _has_existing_relative_link,
    _has_resolvable_anchored_link,
    _ends_with_evidence,
    _check_citation_density,
    _collect_list_items,
    _has_uncited_marker,
)
from _lint_doc_overview import (  # noqa: E402, F401
    _qualifies_as_backing_card,
    check_outline,
    check_outline_topological,
    _split_outline_leaves,
    _extract_h2_section_body,
    _count_source_markers,
    _parse_dependency_cards,
    _slice_dependency_cards_by_chapter,
    _card_topic_aliases,
    _missing_card_topics_in_sourced_paragraphs,
    _check_chapter_overview_coverage,
    _target_has_explicit_map,
    _explicit_map_card_topic_aliases,
    _explicit_map_missing_card_topics,
    _check_explicit_map_overview_coverage,
    _load_explicit_map_target,
    FRA_CARD_TOPIC_ALIASES,
    CB_CARD_TOPIC_ALIASES,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="*",
                        help="Card files or directories to lint "
                             "(default: .claude/knowledge/).")
    parser.add_argument("--root", default=".", help="Repo root (default: cwd).")
    parser.add_argument("--check-skills", action="store_true",
                        help="Cross-check SKILL.md card lists against on-disk cards.")
    parser.add_argument("--check-deps", action="store_true",
                        help="Validate _dependency_order.md DAG (no cycles).")
    parser.add_argument("--check-primitives", action="store_true",
                        help="Validate _diagram_primitives.md instantiation comments.")
    parser.add_argument("--check-style-guide", action="store_true",
                        help="Validate _style_guide.md required subsections.")
    parser.add_argument("--check-role-maps", action="store_true",
                        help="Validate `_source_role_map.md` <-> card-set "
                             "symmetry across closed subcorpora . "
                             "Emits SCOPE-001 (card missing from map), "
                             "SCOPE-002 (map row dangling to nonexistent "
                             "card), SCOPE-003 (duplicate card key in one "
                             "map). The parser only ingests tables whose "
                             "first column contains a backticked `*.md` "
                             "filename; reading-scope and boundary-deferral "
                             "tables are skipped.")
    parser.add_argument("--check-document", default="",
                        help="Lint a single document (e.g. a volume draft) for prohibited "
                             "patterns and EPUB citations.")
    parser.add_argument("--check-outline", default="",
                        help="Validate volume-outline coverage: every leaf "
                             "names an existing backing-card path AND every "
                             "card in the outline's target subcorpus is "
                             "referenced (or flagged appendix-only).")
    parser.add_argument("--check-outline-topological", default="",
                        nargs="?", const="__ALL_CLOSED__",
                        help="Validate volume-outline topological order "
                             "against the target subcorpus's "
                             "`_dependency_order.md` DAG. Every backing "
                             "card must appear in the outline AFTER all of "
                             "its declared prerequisites. Emits OUTLINE-003 "
                             "naming the violating card and the later-"
                             "appearing prerequisite. With no path argument, "
                             "iterates every `volumes/cfa-quick-read-*-volume-"
                             "outline.md` file under the repo's volumes "
                             "directory.")
    parser.add_argument("--check-trans", action="store_true",
                        help="Run TRANS-001 (backing-card transitivity) and "
                             "TRANS-002 (chapter-count vs CHAPTER_OVERVIEW_MAP_V1) "
                             "verification across every "
                             "`volumes/*-volume-draft.md` plus "
                             "its target subcorpus `_chapter_overviews.md`. "
                             "This is the named verification path required by "
                             "plan AC-15 / AC-19; dispatches to the existing "
                             "check_document(...) implementation per volume. "
                             "Errors if no volume drafts are found under "
                             "`volumes/`.")
    parser.add_argument("--strict", action="store_true",
                        help="Treat warnings as errors.")
    args = parser.parse_args()

    repo_root = Path(args.root).resolve()
    diags: list[Diagnostic] = []

    if args.check_document:
        diags.extend(check_document(Path(args.check_document), repo_root))
    if args.check_outline:
        diags.extend(check_outline(Path(args.check_outline), repo_root))
    if args.check_outline_topological:
        if args.check_outline_topological == "__ALL_CLOSED__":
            outline_glob = sorted(
                (repo_root / "volumes").glob("cfa-quick-read-*-volume-outline.md")
            )
            for outline_path in outline_glob:
                diags.extend(check_outline_topological(outline_path, repo_root))
        else:
            diags.extend(check_outline_topological(
                Path(args.check_outline_topological), repo_root))
    if args.check_skills:
        diags.extend(check_skills(repo_root))
    if args.check_deps:
        diags.extend(check_deps(repo_root))
    if args.check_primitives:
        diags.extend(check_primitives(repo_root))
    if args.check_style_guide:
        diags.extend(check_style_guide(repo_root))
    if args.check_role_maps:
        diags.extend(check_role_maps(repo_root))
    if args.check_trans:
        draft_glob = sorted(
            (repo_root / "volumes").glob("*-volume-draft.md")
        )
        if not draft_glob:
            print("ERROR: --check-trans found no volume drafts under "
                  f"{repo_root / 'volumes'}; expected pattern "
                  "'volumes/*-volume-draft.md'.", file=sys.stderr)
            sys.exit(2)
        for draft_path in draft_glob:
            diags.extend(check_document(draft_path, repo_root))

    # SCOPE checks also fire in default whole-repo lint mode (no
    # paths argument). Path-specific lint runs opt out unless --check-role-
    # maps is explicit. Temp fixture paths outside .claude/knowledge/<NN>_*/
    # are ignored even when --check-role-maps is explicit.
    _default_whole_repo_mode = not (
        args.check_document or args.check_outline
        or args.check_outline_topological or args.check_skills
        or args.check_deps or args.check_primitives
        or args.check_style_guide or args.check_role_maps
        or args.check_trans
        or args.paths
    )
    if _default_whole_repo_mode:
        diags.extend(check_role_maps(repo_root))

    if not (args.check_document or args.check_outline
            or args.check_outline_topological or args.check_skills
            or args.check_deps or args.check_primitives
            or args.check_style_guide or args.check_role_maps
            or args.check_trans) or args.paths:
        roots: list[Path] = []
        if args.paths:
            roots = [Path(p) for p in args.paths]
        else:
            roots = [repo_root / ".claude" / "knowledge"]
        cards = _walk_cards(roots, repo_root)
        diags.extend(lint_cards_path(cards, repo_root))

    if args.strict:
        _promote_warnings(diags)

    for d in sorted(diags, key=lambda x: (str(x.file), x.line, x.code)):
        print(d.render())
    errors = [d for d in diags if d.severity == "ERROR"]
    warnings = [d for d in diags if d.severity == "WARNING"]
    if diags:
        print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
