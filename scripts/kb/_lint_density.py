"""Citation-density (DENS-001) helpers for card body sections.

Extracted from `scripts/kb/lint_cards.py` to keep both files under the
2000-line modularity limit. Behavior is byte-identical to the
pre-extraction state; only the module boundary changed.

Cross-module dependencies (`Diagnostic`, `CITATION_IGNORE_RE`,
`SOURCE_LINE_RE`) are imported from `lint_cards` at the bottom of this
module, resolved by Python's partial-import mechanism: `lint_cards.py`
imports this module from its last lines, after all the names below are
defined in the main module.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Optional

_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))


def _is_citation_like(line: str) -> bool:
    """Return True for lines whose only digits come from citation patterns."""
    cleaned = CITATION_IGNORE_RE.sub("", line)
    return not re.search(r"\d", cleaned)


_FORMULA_ONLY_RE = re.compile(
    r"^\s*[A-Za-z_∑∫∂∆∇·\-+()\[\]{}|=<>≤≥≠≈→↦∈∀∃∞,;:.\s\d/√*∙"
    r"ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ"
    r"αβγδεζηθικλμνξοπρστυφχψω"
    r"^_]+\s*$"
)
_PROSE_STOP_WORDS_RE = re.compile(
    r"\b(?:the|is|are|was|were|when|if|where|while|because|with|"
    r"from|that|this|these|those|has|have|had|does|do|did|can|"
    r"could|should|would|will|may|might|must|shall|of|to|for|in|"
    r"on|at|by|as|into|onto|between|among|through|during|before|"
    r"after|since|until|although|though|but|however|implies|"
    r"means|shows|denotes|represents|equals|contains|holds|"
    r"gives|yields|requires|ensures|guarantees|otherwise|"
    r"hence|therefore|thus|so|then|either|neither|both|all|"
    r"every|each|some|any|no|not|only|just|also|even)\b",
    re.IGNORECASE,
)


def _is_formula_only(text: str) -> bool:
    if "**" in text:
        return False
    if not text.strip():
        return False
    if _PROSE_STOP_WORDS_RE.search(text):
        return False
    return bool(_FORMULA_ONLY_RE.match(text)) and any(
        ch in text for ch in "=∑∫∂≤≥≈→·<>"
    )


ANCHORED_LINK_RE = re.compile(
    r"\((?:\.{1,2}/)?[\w./_-]+\.md#[\w-]+\)"
)
FOOTNOTE_DEF_RE = re.compile(r"^\s*\[\^([A-Za-z0-9_\-]+)\]:", re.MULTILINE)
HEADING_RE = re.compile(r"^#+\s+(.+?)\s*$", re.MULTILINE)
_HEADINGS_CACHE: dict[Path, set[str]] = {}
_SOURCED_SECTIONS_CACHE: dict[Path, set[str]] = {}


def _collect_footnote_definitions(text: str) -> set[str]:
    return set(FOOTNOTE_DEF_RE.findall(text))


def _slugify_heading(title: str) -> str:
    """Slugify a heading title to a GitHub-style anchor."""
    s = title.strip().lower()
    s = re.sub(r"[^\w\s\-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s.strip("-")


def _collect_card_headings(card_path: Path) -> set[str]:
    """Return the set of slugified heading anchors for the given card; cached."""
    if card_path in _HEADINGS_CACHE:
        return _HEADINGS_CACHE[card_path]
    slugs: set[str] = set()
    if card_path.exists() and card_path.is_file():
        try:
            text = card_path.read_text(encoding="utf-8")
        except OSError:
            text = ""
        for m in HEADING_RE.finditer(text):
            slugs.add(_slugify_heading(m.group(1)))
    _HEADINGS_CACHE[card_path] = slugs
    return slugs


def _collect_sourced_sections(card_path: Path) -> set[str]:
    """Return slugified heading anchors whose section body contains a `**Source:**`
    marker. A section runs from a heading until the next heading (any level)."""
    if card_path in _SOURCED_SECTIONS_CACHE:
        return _SOURCED_SECTIONS_CACHE[card_path]
    sourced: set[str] = set()
    if not (card_path.exists() and card_path.is_file()):
        _SOURCED_SECTIONS_CACHE[card_path] = sourced
        return sourced
    try:
        text = card_path.read_text(encoding="utf-8")
    except OSError:
        _SOURCED_SECTIONS_CACHE[card_path] = sourced
        return sourced
    cur_slug: Optional[str] = None
    cur_lines: list[str] = []
    sections: list[tuple[str, str]] = []
    for line in text.splitlines():
        m = re.match(r"^#+\s+(.+?)\s*$", line)
        if m:
            if cur_slug is not None:
                sections.append((cur_slug, "\n".join(cur_lines)))
            cur_slug = _slugify_heading(m.group(1))
            cur_lines = []
        else:
            cur_lines.append(line)
    if cur_slug is not None:
        sections.append((cur_slug, "\n".join(cur_lines)))
    for slug, body in sections:
        if SOURCE_LINE_RE.search(body):
            sourced.add(slug)
    _SOURCED_SECTIONS_CACHE[card_path] = sourced
    return sourced


def _has_resolvable_footnote(snippet: str, defined: set[str]) -> bool:
    for m in FOOTNOTE_RE.finditer(snippet):
        label = m.group()[2:-1]
        if label in defined:
            return True
    return False


def _has_existing_relative_link(snippet: str, card_dir: Path) -> bool:
    """Return True iff the snippet contains at least one relative-path link
    whose target file exists on disk. Cross-subcorpus paths (e.g.
    `(../06_fixed_income_and_credit/<card>.md)` or with `#anchor`) are
    resolved against the card's directory via standard path arithmetic.

    Used by the `## See Also` (DENS-002) and `## Escalate to Raw When`
    (DENS-003) checks to close the Round-24 [P2] gap where a syntactically
    well-formed link to a nonexistent file silently passed lint.
    """
    for m in RELATIVE_LINK_RE.finditer(snippet):
        inner = m.group()[1:-1]
        path_part, _, _ = inner.rpartition("#") if "#" in inner else (inner, "", "")
        if not path_part:
            continue
        target = (card_dir / path_part).resolve()
        if target.is_file():
            return True
    return False


def _has_resolvable_anchored_link(snippet: str, card_dir: Path) -> bool:
    """Return True iff `snippet` contains an anchored relative-path link whose
    target file exists, whose `#anchor` matches a heading in the target, AND
    whose target section contains a `**Source:**` marker (transitive evidence)."""
    for m in ANCHORED_LINK_RE.finditer(snippet):
        inner = m.group()[1:-1]
        path_part, _, anchor = inner.rpartition("#")
        if not path_part or not anchor:
            continue
        target = (card_dir / path_part).resolve()
        if not target.is_file():
            continue
        if anchor not in _collect_card_headings(target):
            continue
        if anchor in _collect_sourced_sections(target):
            return True
    return False


def _ends_with_evidence(text: str, defined_footnotes: set[str], card_dir: Path) -> bool:
    """Return True iff `text` (a paragraph or list item) ends with a citation
    marker — i.e. no substantive uncited prose follows the LAST marker's scope.

    For Source markers, the marker's scope extends through the LAST `pp.<N-M>`
    citation reference in the post-marker tail. For footnote and anchored-link
    markers, the scope is just the marker itself. After the scope, anything
    remaining (post-strip) with three or more alphabetic words is rejected as
    trailing uncited prose — independent of capitalization or punctuation glue.
    """
    p = text.rstrip()
    last_pos = -1
    last_marker_end = -1
    last_marker_type: Optional[str] = None
    for m in SOURCE_LINE_RE.finditer(p):
        if m.start() > last_pos:
            last_pos = m.start()
            last_marker_end = m.end()
            last_marker_type = "source"
    for m in FOOTNOTE_RE.finditer(p):
        if m.group()[2:-1] in defined_footnotes and m.start() > last_pos:
            last_pos = m.start()
            last_marker_end = m.end()
            last_marker_type = "footnote"
    for m in ANCHORED_LINK_RE.finditer(p):
        inner = m.group()[1:-1]
        path_part, _, anchor = inner.rpartition("#")
        if not path_part or not anchor:
            continue
        target = (card_dir / path_part).resolve()
        if (target.is_file()
                and anchor in _collect_card_headings(target)
                and anchor in _collect_sourced_sections(target)
                and m.start() > last_pos):
            last_pos = m.start()
            last_marker_end = m.end()
            last_marker_type = "anchored"
    if last_pos < 0:
        return False
    if last_marker_type == "source":
        after_marker = p[last_marker_end:]
        cite_matches = list(re.finditer(r"pp\.\d+(?:-\d+)?", after_marker))
        if not cite_matches:
            return False
        last_cite_end = cite_matches[-1].end()
        while True:
            paren_match = re.match(r"\s*\([^)]*\)", after_marker[last_cite_end:])
            if not paren_match:
                break
            last_cite_end += paren_match.end()
        tail = after_marker[last_cite_end:]
    else:
        tail = p[last_marker_end:]
    tail = tail.strip(" .;,:\t\n")
    if not tail:
        return True
    if len(re.findall(r"\b[a-zA-Z]{2,}\b", tail)) >= 3:
        return False
    return True


def _check_citation_density(
    card: Path, body: str, body_start: int, fm: Optional[dict]
) -> list[Diagnostic]:
    if fm and fm.get("deliverable-ready", "").strip().lower() != "true":
        return []
    diags: list[Diagnostic] = []
    paragraphs = re.split(r"\n\s*\n", body)
    line_offsets: list[int] = []
    cur = body_start
    for para in paragraphs:
        line_offsets.append(cur)
        cur += para.count("\n") + 2
    defined_footnotes = _collect_footnote_definitions(body)
    card_dir = card.parent
    in_escalate_section = False
    in_see_also = False
    fence_depth = 0
    for idx, para in enumerate(paragraphs):
        stripped = para.strip()
        if stripped.startswith("## Escalate to Raw When"):
            in_escalate_section = True
            in_see_also = False
            continue
        if stripped.startswith("## See Also"):
            in_see_also = True
            in_escalate_section = False
            continue
        if stripped.startswith("## "):
            in_escalate_section = False
            in_see_also = False
            continue
        fence_count = len(re.findall(r"^```", para, flags=re.MULTILINE))
        if fence_depth > 0 or stripped.startswith("```"):
            fence_depth = (fence_depth + fence_count) % 2
            continue
        fence_depth = (fence_depth + fence_count) % 2
        if not stripped:
            continue
        if stripped.startswith(("#", "|", "<!--")):
            continue
        if _is_formula_only(stripped):
            continue
        if re.match(r"^\[\^[A-Za-z0-9_-]+\]:", stripped):
            continue
        if in_see_also:
            for line in stripped.splitlines():
                ls = line.strip()
                if ls.startswith(("- ", "* ")) or re.match(r"^\d+\.\s", ls):
                    if not RELATIVE_LINK_RE.search(ls):
                        diags.append(Diagnostic("ERROR", card, line_offsets[idx], "DENS-002",
                                                f"`## See Also` bullet must contain a "
                                                f"relative-path markdown link to another card; "
                                                f"got `{ls[:80]}`"))
                    elif not _has_existing_relative_link(ls, card_dir):
                        diags.append(Diagnostic("ERROR", card, line_offsets[idx], "DENS-002",
                                                f"`## See Also` bullet's relative-path link "
                                                f"does not resolve to an existing file on disk; "
                                                f"got `{ls[:80]}`"))
            continue
        if in_escalate_section:
            has_source_e = bool(SOURCE_LINE_RE.search(para))
            has_link_e = bool(RELATIVE_LINK_RE.search(para))
            if not (has_source_e or has_link_e):
                diags.append(Diagnostic("ERROR", card, line_offsets[idx], "DENS-003",
                                        f"`## Escalate to Raw When` paragraph or list item "
                                        f"must carry `**Source:**` or a relative-path link "
                                        f"to back the escalation criterion; first line: "
                                        f"`{stripped.splitlines()[0][:80]}`"))
            elif has_link_e and not has_source_e and not _has_existing_relative_link(para, card_dir):
                diags.append(Diagnostic("ERROR", card, line_offsets[idx], "DENS-003",
                                        f"`## Escalate to Raw When` paragraph's only "
                                        f"backing is a relative-path link, but the link "
                                        f"target does not exist on disk; first line: "
                                        f"`{stripped.splitlines()[0][:80]}`"))
            continue
        list_items = _collect_list_items(para)
        if list_items:
            first_item_line = list_items[0][0]
            lead_in = "\n".join(para.splitlines()[:first_item_line]).strip()
            if lead_in and not lead_in.startswith(("#", "|", "<!--")) and not _is_formula_only(lead_in):
                if not _ends_with_evidence(lead_in, defined_footnotes, card_dir):
                    diags.append(Diagnostic(
                        "ERROR", card, line_offsets[idx], "DENS-001",
                        f"prose preceding list lacks terminal citation evidence "
                        f"(`**Source:**` / defined footnote / anchored link to existing card section "
                        f"must be in the LAST sentence); "
                        f"first line: `{lead_in.splitlines()[0][:80]}`",
                    ))
            for line_no_offset, item in list_items:
                if not _ends_with_evidence(item, defined_footnotes, card_dir):
                    diags.append(Diagnostic(
                        "ERROR", card, line_offsets[idx] + line_no_offset,
                        "DENS-001",
                        f"list item lacks terminal citation evidence "
                        f"(`**Source:**` / defined footnote / anchored link to existing card section "
                        f"must be in the LAST sentence); "
                        f"text: `{item.strip()[:80]}`",
                    ))
            continue
        if not _ends_with_evidence(para, defined_footnotes, card_dir):
            diags.append(Diagnostic("ERROR", card, line_offsets[idx], "DENS-001",
                                    f"non-heading paragraph lacks terminal citation evidence "
                                    f"(`**Source:**` / defined footnote / anchored link to existing card section "
                                    f"must be in the LAST sentence); "
                                    f"first line: `{stripped.splitlines()[0][:80]}`"))
    return diags


def _collect_list_items(paragraph: str) -> list[tuple[int, str]]:
    """Return (line-offset-within-paragraph, full-item-text) per top-level list item."""
    out: list[tuple[int, str]] = []
    lines = paragraph.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^\s{0,3}[-*]\s+", line) or re.match(r"^\s{0,3}\d+\.\s+", line):
            start = i
            buf = [line]
            j = i + 1
            while j < len(lines):
                nxt = lines[j]
                if re.match(r"^\s{0,3}[-*]\s+", nxt) or re.match(r"^\s{0,3}\d+\.\s+", nxt):
                    break
                if not nxt.strip():
                    break
                buf.append(nxt)
                j += 1
            out.append((start, "\n".join(buf)))
            i = j
        else:
            i += 1
    return out


def _has_uncited_marker(body: str, fm: Optional[dict]) -> bool:
    """Return True if the card is `deliverable-ready: true` and the body
    contains any `[UNCITED <dash> verify]` placeholder variant.

    Uses the same `_UNCITED_PLACEHOLDER_RE` matcher as the CITE-013 WARNING
    surface (`_check_uncited_placeholders`) so the CITE-008 ERROR path
    rejects every placeholder variant — em-dash `—`, en-dash `–`, and
    hyphen `-` — for deliverable-ready cards. Default lint must NOT exit 0
    on a deliverable-ready card with a placeholder, regardless of which
    dash glyph the author typed (Codex Round-23 review [P2] fix per
    BL-20260504-marker-resolution-check Round 16/23 surface-form coverage
    generalization).
    """
    if fm and fm.get("deliverable-ready", "").strip().lower() == "true":
        return _UNCITED_PLACEHOLDER_RE.search(body) is not None
    return False




# Cross-module dependencies (imported at end; see module docstring for the
# partial-import rationale).
from lint_cards import (  # noqa: E402, F401
    Diagnostic,
    CITATION_IGNORE_RE,
    SOURCE_LINE_RE,
    FOOTNOTE_RE,
    RELATIVE_LINK_RE,
    _UNCITED_PLACEHOLDER_RE,
)
