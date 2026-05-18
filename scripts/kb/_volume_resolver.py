"""Volume-draft backing-card section resolver.

Used by ``scripts/kb/build_html_volumes.py`` to resolve each
``[Backing card](path.md#anchor)`` link in a volume draft to the underlying
card section it points to. Returns a structured :class:`CardSection`
with the section body markdown, the source-marker line for traceability,
the card basename and anchor slug, and an ``error`` discriminator for the
three observable failure modes:

- ``CARD_FILE_NOT_FOUND``: the path does not resolve to an existing file.
- ``ANCHOR_NOT_FOUND``: the file exists but no heading slugifies to the
  requested anchor.
- ``SECTION_MISSING_SOURCE_MARKER``: the heading exists but the section
  body does not contain a ``**Source:**`` marker.

The resolver reuses the slugification + heading-collection + sourced-
section primitives from :mod:`check_volume_citations` so the resolver's
view of a card matches what the volume citation checker validates.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


__all__ = ["CardSection", "resolve_card_section"]


# These three primitives are byte-compatible with the equivalents in
# `scripts/kb/check_volume_citations.py` so the resolver's view of a
# card matches what the volume citation checker validates. They are
# inlined (rather than imported) because `scripts/kb/` is not a Python
# package; turning it into one would require adding `__init__.py` and
# potentially affecting the existing standalone scripts.

_HEADING_RE = re.compile(r"^(#+)\s+(.+?)\s*$", re.MULTILINE)
_SOURCE_LINE_RE = re.compile(r"\*\*Source(?:s)?\:\*\*", re.IGNORECASE)


def _slugify_heading(title: str) -> str:
    s = title.strip().lower()
    s = re.sub(r"[^\w\s\-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s.strip("-")


def _collect_card_headings(card_path: Path) -> set[str]:
    if not (card_path.exists() and card_path.is_file()):
        return set()
    try:
        text = card_path.read_text(encoding="utf-8")
    except OSError:
        return set()
    slugs: set[str] = set()
    for m in _HEADING_RE.finditer(text):
        slugs.add(_slugify_heading(m.group(2)))
    return slugs


@dataclass(frozen=True)
class CardSection:
    """Resolved backing-card section, or a structured error.

    On success: ``body_md`` is the section body (everything after the
    matching heading and before the next heading at the same or higher
    level), ``source_marker_line`` is the first ``**Source:**`` line in
    the body, ``card_basename`` is the basename of the card file with
    ``.md`` stripped, ``anchor_slug`` is the slugified anchor, and
    ``error`` is None.

    On failure: ``body_md`` is the empty string, ``source_marker_line``
    is None, ``card_basename`` and ``anchor_slug`` echo the inputs, and
    ``error`` is one of the documented sentinel codes.
    """

    body_md: str
    source_marker_line: Optional[str]
    card_basename: str
    anchor_slug: str
    error: Optional[str]


def _basename_of(card_path: Path) -> str:
    name = card_path.name
    if name.endswith(".md"):
        name = name[:-3]
    return name


def _extract_section_body(text: str, target_slug: str) -> Optional[str]:
    """Return the body markdown of the section whose heading slugifies to
    ``target_slug``, bounded by the next heading at any level. Returns
    None when no matching heading is found.

    The body starts after the matching heading line (exclusive) and ends
    at the next heading line (exclusive). A heading at any depth
    terminates the section, so a deeper heading nested under the matched
    heading also ends the body — this mirrors the
    :func:`_extract_h2_section_body` behavior used in
    ``lint_cards.py``'s TRANS-001/TRANS-002 diagnostics.
    """
    lines = text.splitlines()
    in_section = False
    body: list[str] = []
    matched_depth: Optional[int] = None
    for line in lines:
        m = re.match(r"^(#+)\s+(.+?)\s*$", line)
        if m:
            depth = len(m.group(1))
            heading_slug = _slugify_heading(m.group(2))
            if in_section:
                # Round-3 fix: terminate only on a heading at the
                # SAME OR SHALLOWER depth than the matched heading.
                # A deeper heading (e.g. `### Embedded-Call Payoff
                # Diagram` nested inside `## Mathematical Reasoning`)
                # stays IN the section body so primitive instantiations
                # are inlined with the section.
                if matched_depth is not None and depth > matched_depth:
                    body.append(line)
                    continue
                break
            if heading_slug == target_slug:
                in_section = True
                matched_depth = depth
                continue
            continue
        if in_section:
            body.append(line)
    if not in_section:
        return None
    # Trim leading + trailing blank lines so callers can rely on a
    # normalized body.
    while body and not body[0].strip():
        body.pop(0)
    while body and not body[-1].strip():
        body.pop()
    return "\n".join(body)


def _find_source_marker_line(body_md: str) -> Optional[str]:
    """Return the first line in ``body_md`` containing a `**Source:**`
    marker, or None if no such line exists."""
    for line in body_md.splitlines():
        if _SOURCE_LINE_RE.search(line):
            return line.strip()
    return None


def resolve_card_section(card_path: Path, anchor: str) -> CardSection:
    """Resolve a backing-card section to a :class:`CardSection`.

    ``card_path`` is the on-disk path to the card markdown file.
    ``anchor`` is the URL-fragment-style anchor following the ``#`` in a
    backing-card link (e.g., ``definition``, ``mathematical-reasoning``).

    Returns a :class:`CardSection` with ``error`` set on failure. The
    function never raises for the three observable failure modes; it
    only raises on unexpected programmer errors (e.g., a non-Path
    argument).
    """
    basename = _basename_of(card_path)
    if not card_path.is_file():
        return CardSection(
            body_md="",
            source_marker_line=None,
            card_basename=basename,
            anchor_slug=anchor,
            error="CARD_FILE_NOT_FOUND",
        )
    try:
        text = card_path.read_text(encoding="utf-8")
    except OSError:
        return CardSection(
            body_md="",
            source_marker_line=None,
            card_basename=basename,
            anchor_slug=anchor,
            error="CARD_FILE_NOT_FOUND",
        )

    headings = _collect_card_headings(card_path)
    if anchor not in headings:
        return CardSection(
            body_md="",
            source_marker_line=None,
            card_basename=basename,
            anchor_slug=anchor,
            error="ANCHOR_NOT_FOUND",
        )

    body = _extract_section_body(text, anchor)
    if body is None:
        return CardSection(
            body_md="",
            source_marker_line=None,
            card_basename=basename,
            anchor_slug=anchor,
            error="ANCHOR_NOT_FOUND",
        )

    source_line = _find_source_marker_line(body)
    if source_line is None:
        return CardSection(
            body_md=body,
            source_marker_line=None,
            card_basename=basename,
            anchor_slug=anchor,
            error="SECTION_MISSING_SOURCE_MARKER",
        )

    return CardSection(
        body_md=body,
        source_marker_line=source_line,
        card_basename=basename,
        anchor_slug=anchor,
        error=None,
    )
