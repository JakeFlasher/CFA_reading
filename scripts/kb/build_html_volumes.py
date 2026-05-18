#!/usr/bin/env python3
"""Build the interactive single-page HTML book for a CFA-quick-read volume.

Reads:
- A volume draft markdown file (e.g. ``volumes/cb-volume-draft.md``) that
  contains chapter-lead ``[Backing card](...)`` links to a sibling
  ``_chapter_overviews.md`` plus per-section ``[Backing card](...)`` links
  to deliverable cards.
- The corresponding ``_chapter_overviews.md`` whose top contains a named
  ``<!-- CHAPTER_OVERVIEW_MAP_V1 ... -->`` JSON block declaring the
  explicit chapter→card mapping.

Resolves each backing-card link via :mod:`_volume_resolver`, inlines the
resolved card section bodies with builder-generated ``<details>/<summary>``
chapter/section scaffolding, applies a TIGHTER ``_safe_href_volume()``
than the per-card builder's ``_safe_href`` (no remote URLs at all), and
emits:
- ``<out-dir>/<volume-stem>-book.html`` — the single-page interactive book.
- ``<out-dir>/volume_manifest.json`` — deterministic sidecar with source
  SHA256s, chapter→cards-resolved map, cross-references appendix, and
  sanitization checksum. No timestamps, no author, no host.

Critical contracts (the implementation enforces these architecturally):
- The CARD-BODY sanitizer (``_sanitize_card_body``) runs on each resolved
  card section BEFORE composition; the FINAL composite HTML is NOT
  re-sanitized so the builder-generated ``<details>/<summary>`` survive.
- ``_safe_href_volume`` allows only fragments, relative ``.html`` paths,
  and explicit ``../dist/cards/<basename>.html`` cross-subcorpus paths.
  No ``http://``, ``https://``, ``mailto:``, ``data:``, ``javascript:``,
  or protocol-relative ``//host/x`` URLs survive.
- A post-render invariant scanner re-scans the final emitted HTML for
  the forbidden patterns and fails the build on any hit.
- Two consecutive builds from byte-identical inputs produce byte-
  identical outputs (sorted JSON keys, deterministic list ordering, no
  timestamps, no host/author/build-machine fields).

CLI:

    python3 scripts/kb/build_html_volumes.py \\
        --volume volumes/cb-volume-draft.md \\
        --subcorpus 08_convertible_bonds \\
        [--out-dir .claude/dist_volumes/] \\
        [--strict] \\
        [--no-cross-subcorpus] \\
        [--multi-page]

The ``--multi-page`` flag is accepted but emits a deferral warning and
runs single-page only in v1.

Exit codes:
    0  success
    1  build failure (resolver errors, invariant scanner hit, etc.)
    2  usage error
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Optional
from urllib.parse import urlsplit

# Deferred import: the `markdown` library is only required for actual
# rendering. Importing the module (e.g. from a test) without the library
# installed must not crash at import time so unit tests that exercise
# constants, helpers, and CLI-arg validation can still run in a minimal
# pytest environment.
try:
    import markdown  # type: ignore[import-not-found]
except ImportError:
    markdown = None  # type: ignore[assignment]

# Reuse the resolver. This file lives next to it under scripts/kb/.
_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))
from _volume_resolver import CardSection, resolve_card_section  # noqa: E402

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

_EXPLICIT_MAP_BLOCK_RE = re.compile(
    r"<!--\s*CHAPTER_OVERVIEW_MAP_V1\s*\n(.*?)\n-->", re.DOTALL
)
_BACKING_CARD_LINK_RE = re.compile(
    r"\[Backing card\]\(([^)]+)\)"
)


# Tighter URL allow-list than `build_html_cards.py:_safe_href`. The
# volume book is fully self-contained: no remote URLs of any kind.
# Codex Round-2 Gap 3 required tightening to reject path-traversal
# escapes that would leave the dist subtree.
_CANONICAL_CROSS_SUBC_HREF_RE = re.compile(
    # STRICT card-body form. Used by `_safe_href_volume` only.
    # This is the original pre-Round-17 form: exactly one `..` hop
    # into the sibling `dist/cards/` directory. Card-body authored
    # hrefs must stay within this canonical shape because the card-
    # body sanitizer runs on UNTRUSTED authored content; a relaxed
    # regex would let a card author smuggle arbitrary traversal-shaped
    # links into the rendered book (Codex Round-19 [P2]). Builder-
    # emitted hrefs use `_BUILDER_CROSS_SUBC_HREF_RE` and
    # `_safe_href_volume_builder` instead — they are trusted because
    # the builder constructs them via `os.path.relpath` against a
    # known cards directory.
    r"^\.\./dist/cards/[\w.-]+\.html$"
)

_BUILDER_CROSS_SUBC_HREF_RE = re.compile(
    # RELAXED builder form. Used by `_safe_href_volume_builder` only.
    # Codex Round-17 [P2]: allow N parent-dir hops and an optional
    # `.claude/` prefix so non-default --out-dir locations (computed
    # via os.path.relpath) still pass the canonical-form gate. The
    # default --out-dir = `.claude/dist_volumes/` produces
    # `../dist/cards/<basename>.html` (1 hop, no prefix); a custom
    # --out-dir under the repo produces e.g.
    # `../../../.claude/dist/cards/<basename>.html` (N hops, with
    # prefix).
    #
    # Codex Round-18 [P2]: extend further to allow intermediate non-
    # traversal path segments. When --out-dir is OUTSIDE the repo
    # tree (e.g. `/tmp/cfa_test/`), relpath produces
    # `../../home/user/CFA_reading/.claude/dist/cards/x.html` — has
    # intermediate `home/user/CFA_reading/` segments.
    #
    # Codex Round-19 [P2]: this widened form must NOT be the card-
    # body sanitizer's gate. The builder vouches for these relpaths
    # by construction (os.path.relpath against the verified
    # `dist_cards_dir`); a card-body author does not get the same
    # trust. Two functions enforce the trust boundary.
    r"^(?:\.\./)+(?:[\w][\w.-]*/)*(?:\.claude/)?dist/cards/[\w.-]+\.html$"
)
_SAME_DIR_VOLUME_HREF_RE = re.compile(r"^[\w.-]+\.html$")


def _safe_href_volume(value: Optional[str]) -> Optional[str]:
    """Return href if safe for the volume book, else None.

    Uses ``urllib.parse.urlsplit`` for structured parsing so the path,
    query, and fragment are validated separately (Codex Round-3 fix:
    the previous string-slicing implementation accepted query payloads
    like ``x.html?next=../../outside.html`` because the path part
    validated cleanly while the query payload carried the escape).

    Allows ONLY:
        - in-page fragments (``#...``)
        - same-directory ``x.html`` or ``./x.html`` (single filename
          component, no path traversal, no nested subdirs)
        - the canonical cross-subcorpus form
          ``../dist/cards/<basename>.html`` (exact pattern, no further
          traversal beyond ``../dist/cards/``)

    Disallows: any href with a non-empty query string, any scheme, any
    netloc, any protocol-relative form, any backslash, any absolute
    path, any ``..`` outside the canonical cross-subc prefix, any
    nested subdir under the volume's own dir, ``http://``, ``https://``,
    ``mailto:``, ``data:``, ``javascript:``, ``vbscript:``.
    """
    if value is None:
        return None
    v = value.strip()
    if not v:
        return None
    # Reject backslash-normalized variants (Windows-style traversal)
    # before urlsplit, which silently normalizes some backslash forms.
    if "\\" in v:
        return None
    # In-page fragments are safe; parse them through urlsplit too so
    # malformed fragment-bearing forms like `#x?q=...` are rejected.
    parts = urlsplit(v)
    # Reject any scheme (http/https/mailto/data/javascript/vbscript/...).
    if parts.scheme:
        return None
    # Reject any netloc (protocol-relative `//host/path` or
    # `:port`-style remnants).
    if parts.netloc:
        return None
    # Reject any non-empty query string. Query payloads can carry
    # escape sequences that bypass path validation; the volume book
    # has no use for query strings.
    if parts.query:
        return None
    path = parts.path
    # Pure-fragment form: empty path, fragment may be present.
    if path == "" and parts.fragment:
        return "#" + parts.fragment
    # Reject absolute filesystem paths.
    if path.startswith("/"):
        return None
    # Required: every non-fragment href ends in `.html`.
    if not path.endswith(".html"):
        return None
    # Canonical cross-subc form: exactly `../dist/cards/<basename>.html`.
    if _CANONICAL_CROSS_SUBC_HREF_RE.match(path):
        return _rebuild_href(path, parts.fragment)
    # Same-directory form: optional `./` prefix, single filename
    # component (no traversal, no nested dirs).
    normalized = path[2:] if path.startswith("./") else path
    if "/" in normalized or ".." in normalized:
        return None
    if not _SAME_DIR_VOLUME_HREF_RE.match(normalized):
        return None
    return _rebuild_href(path, parts.fragment)


def _rebuild_href(path: str, fragment: str) -> str:
    """Reassemble a path + optional fragment into an href string. Used
    after structured validation so the returned value reflects only the
    validated components (no query string survives)."""
    if fragment:
        return path + "#" + fragment
    return path


def _safe_href_volume_builder(value: Optional[str]) -> Optional[str]:
    """Builder-only variant of `_safe_href_volume`. Used at the two
    cross-subc emission sites where the href is constructed by the
    builder itself via `os.path.relpath(dist_cards_dir/x.html,
    out_dir)` and is therefore trusted by construction.

    Differs from `_safe_href_volume` ONLY in the canonical-path
    regex: this version uses `_BUILDER_CROSS_SUBC_HREF_RE` (the
    Round-17/18 widened form that supports N parent-dir hops,
    intermediate non-traversal segments, and the optional `.claude/`
    prefix). All other safety checks (urlsplit-based scheme/netloc/
    query rejection, backslash rejection, absolute-path rejection,
    `.html` requirement) are shared with `_safe_href_volume` — those
    protections are correct for both trust contexts.

    Codex Round-19 [P2]: splitting the two trust contexts ensures
    the card-body sanitizer keeps its strict no-traversal contract
    even though the builder needs to emit relpaths that escape the
    `dist_volumes/` directory.
    """
    if value is None:
        return None
    v = value.strip()
    if not v:
        return None
    if "\\" in v:
        return None
    parts = urlsplit(v)
    if parts.scheme:
        return None
    if parts.netloc:
        return None
    if parts.query:
        return None
    path = parts.path
    if path == "" and parts.fragment:
        return "#" + parts.fragment
    if path.startswith("/"):
        return None
    if not path.endswith(".html"):
        return None
    if _BUILDER_CROSS_SUBC_HREF_RE.match(path):
        return _rebuild_href(path, parts.fragment)
    # Same-directory form is also valid in builder paths (degenerate
    # case where out_dir is the same as dist_cards_dir; unusual but
    # harmless).
    normalized = path[2:] if path.startswith("./") else path
    if "/" in normalized or ".." in normalized:
        return None
    if not _SAME_DIR_VOLUME_HREF_RE.match(normalized):
        return None
    return _rebuild_href(path, parts.fragment)


# ---------------------------------------------------------------------------
# Sanitizer (card-body only). Mirrors `build_html_cards.py:_HtmlSanitizer`
# allow-list. The composite-page builder-generated <details>/<summary> are
# NOT routed through this; they are emitted directly into the final HTML.
# ---------------------------------------------------------------------------

_CARD_ALLOWED_TAGS = frozenset({
    "p", "br", "hr",
    "em", "strong", "b", "i", "u", "s", "del", "ins", "small",
    "code", "pre", "kbd", "samp", "var",
    "ul", "ol", "li",
    "h1", "h2", "h3", "h4", "h5", "h6",
    "a",
    "table", "thead", "tbody", "tfoot", "tr", "th", "td", "caption",
    "blockquote",
    "span", "div",
    "sup", "sub",
    "dl", "dt", "dd",
})

_CARD_FORBIDDEN_TAGS = frozenset({
    "script", "style", "iframe", "object", "embed", "link", "meta",
    "base", "form", "input", "button", "textarea", "select", "option",
    "video", "audio", "source", "track", "canvas", "svg", "math",
    "applet", "frame", "frameset",
})

_CARD_GLOBAL_ATTRS = frozenset({"id", "class", "title"})
_CARD_PER_TAG_ATTRS = {
    "a": frozenset({"href", "id", "class", "title", "rel"}),
    "th": frozenset({"id", "class", "title", "scope", "colspan", "rowspan", "align"}),
    "td": frozenset({"id", "class", "title", "colspan", "rowspan", "align"}),
}


class _CardBodySanitizer(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self._out: list[str] = []
        self._suppress_depth = 0

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in _CARD_FORBIDDEN_TAGS:
            self._suppress_depth += 1
            return
        if self._suppress_depth or tag not in _CARD_ALLOWED_TAGS:
            return
        self._out.append(self._format_tag(tag, attrs, self_closing=False))

    def handle_startendtag(self, tag, attrs):
        tag = tag.lower()
        if tag in _CARD_FORBIDDEN_TAGS or self._suppress_depth:
            return
        if tag not in _CARD_ALLOWED_TAGS:
            return
        self._out.append(self._format_tag(tag, attrs, self_closing=True))

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in _CARD_FORBIDDEN_TAGS:
            if self._suppress_depth > 0:
                self._suppress_depth -= 1
            return
        if self._suppress_depth or tag not in _CARD_ALLOWED_TAGS:
            return
        self._out.append(f"</{tag}>")

    def handle_data(self, data):
        if self._suppress_depth:
            return
        self._out.append(html.escape(data, quote=False))

    def handle_entityref(self, name):
        if self._suppress_depth:
            return
        self._out.append(f"&{name};")

    def handle_charref(self, name):
        if self._suppress_depth:
            return
        self._out.append(f"&#{name};")

    def _format_tag(self, tag, attrs, self_closing):
        allowed = _CARD_PER_TAG_ATTRS.get(tag, _CARD_GLOBAL_ATTRS)
        parts = [tag]
        for k, v in attrs:
            k = k.lower()
            if k.startswith("on"):
                continue
            if k in ("formaction", "srcdoc", "style"):
                continue
            if k not in allowed and k not in _CARD_GLOBAL_ATTRS:
                continue
            if k == "href":
                safe = _safe_href_volume(v)
                if safe is None:
                    continue
                v = safe
            parts.append(f'{k}="{html.escape(v or "", quote=True)}"')
        closing = " />" if self_closing else ">"
        return "<" + " ".join(parts) + closing

    def get_output(self) -> str:
        return "".join(self._out)


def _sanitize_card_body(card_html: str) -> str:
    p = _CardBodySanitizer()
    p.feed(card_html)
    p.close()
    return p.get_output()


# ---------------------------------------------------------------------------
# Section-id namespacing
# ---------------------------------------------------------------------------

def _slugify(s: str) -> str:
    s = s.strip().lower()
    s = re.sub(r"[^\w\s\-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s.strip("-")


def _namespace_section_id(card_basename: str, anchor: str) -> str:
    """Prefix the anchor with the card basename so multiple inlined cards
    with overlapping anchors (``#definition``, ``#mathematical-reasoning``)
    do not collide in the single-page output. Uses a double dash as the
    separator so the prefix is recognizable in the rendered HTML."""
    return f"{_slugify(card_basename)}--{_slugify(anchor)}"


# ---------------------------------------------------------------------------
# Volume-draft parsing
# ---------------------------------------------------------------------------

# Generalized anchored-card-link extractor: matches ANY markdown link
# (any visible label) whose href is an anchored backing target. Codex
# Round-1 found 13 of 67 anchored CB links in cb-volume-draft.md use
# variant labels like "Backing card on parity", "Greeks card", or other
# prose. Codex Round-2 further found that card bodies use SIBLING-style
# links (`./cb-X.md#anchor`) without the `.claude/knowledge/<subc>/`
# prefix. This generalized regex matches both forms:
#   - volume-draft style: `(../)?\.claude/knowledge/<subc>/<basename>.md#<anchor>`
#   - card-body sibling style: `(./)?<basename>.md#<anchor>` where the
#     basename starts with a known KB-card prefix (cb-, fra-, ...).
# In the sibling-style branch the `subc` group is None; callers infer
# the subcorpus from context (current subcorpus for sibling refs).
_ANCHORED_CARD_LINK_RE = re.compile(
    r"\[(?P<label>[^\]]+)\]\("
    r"(?P<path>"
    r"(?:\.\./)?\.claude/knowledge/(?P<subc>[^/]+)/(?P<basename>[\w.-]+)\.md"
    r"|"
    r"(?:\./)?(?P<basename_sib>(?:cb|fra|deriv|fi|equity|pm|qm|be|rm|ai|wi|mt|pa|esg|cc|ec|cf)-[\w.-]+)\.md"
    r")"
    r"#(?P<anchor>[\w-]+)\)"
)
# Codex Round-13 [P2] #1: strip-time variant of _ANCHORED_CARD_LINK_RE
# that absorbs the surrounding metadata-line cruft so removing a
# backing-card link does not leave dangling sentence-end punctuation
# (".", ";") on a line by itself. Wraps the same link body with
# leading `[ \t]*` (so a leading-indent variant is consumed), an
# optional trailing single punctuation char `[.;,:]?`, and trailing
# `[ \t]*\n?` (so the line terminator is consumed when the link is on
# its own line). Used ONLY at the `.sub("")` call sites (oos body and
# section body); the metadata-extracting `finditer()` site continues
# to use the pure `_ANCHORED_CARD_LINK_RE` so its named capture groups
# stay intact. Pattern: BL-20260504-marker-resolution-check Round-13
# generalization (explicit marker-scope absorption of trailing
# punctuation/whitespace).
_ANCHORED_CARD_LINK_STRIP_RE = re.compile(
    r"[ \t]*\[[^\]]+\]\("
    r"(?:"
    r"(?:\.\./)?\.claude/knowledge/[^/]+/[\w.-]+\.md"
    r"|"
    r"(?:\./)?(?:cb|fra|deriv|fi|equity|pm|qm|be|rm|ai|wi|mt|pa|esg|cc|ec|cf)-[\w.-]+\.md"
    r")"
    r"#[\w-]+\)"
    r"[.;,:]?[ \t]*\n?"
)
# Lead-link pattern: the chapter-overview backing-card link in the volume
# draft's chapter intro. Stripped from the rendered prose because it is
# metadata for the linter/citation checker, not user-facing nav, and the
# target overview file is not inlined as a book chapter.
_CHAPTER_OVERVIEW_LEAD_LINK_RE = re.compile(
    r"\[Backing card\]\([^)]*_chapter_overviews\.md#chapter-\d+-overview\)\.?"
)


_REPO_TOUCHPOINT_LINE_RE = re.compile(
    r"^\s*-\s+(\.claude/knowledge/(?P<subc>[^/]+)/(?P<basename>[\w.-]+)\.md)\s*$"
)
_FRONTMATTER_TOUCHPOINTS_RE = re.compile(
    r"(?ms)^Repo touchpoints:\s*\n((?:\s+-\s+.+\n?)+)"
)


def _load_manifest_card_set(manifest_path: Path) -> Optional[set[tuple[str, str]]]:
    """Load valid ``(subcorpus, basename)`` pairs from
    ``.claude/kb_manifest.sqlite`` so cross-subcorpus touchpoints can be
    validated against the published manifest.

    Returns:
        - A ``set[tuple[str, str]]`` of valid ``(subcorpus, basename)``
          pairs on success (may be empty if the manifest has no cards).
        - ``None`` if the manifest is unavailable (missing file, IO
          failure, or SQLite error). Callers must distinguish this from
          an empty set so they can emit a ``MANIFEST_UNAVAILABLE``
          warning instead of silently bypassing cross-subc validation
          (Codex Round-6 [P2] #1).
    """
    if not manifest_path.is_file():
        return None
    try:
        import sqlite3
        conn = sqlite3.connect(str(manifest_path))
        try:
            cur = conn.execute("SELECT subcorpus, name FROM cards")
            return {(row[0], row[1]) for row in cur.fetchall()}
        finally:
            conn.close()
    except Exception:
        return None


def _extract_cross_subcorpus_touchpoints(
    card_path: Path, current_subcorpus: str
) -> list[tuple[str, str]]:
    """Parse the card's frontmatter ``Repo touchpoints:`` field and
    return ``[(target_subcorpus, target_basename)]`` tuples for entries
    pointing to a DIFFERENT subcorpus than ``current_subcorpus``. Used
    by the volume builder to populate cross-subcorpus references AC-13
    requires (CB cards' touchpoints into 06/07/09).
    """
    if not card_path.is_file():
        return []
    try:
        text = card_path.read_text(encoding="utf-8")
    except OSError:
        return []
    # Frontmatter is bounded by --- at the top
    if not text.startswith("---"):
        return []
    end = text.find("\n---", 3)
    if end < 0:
        return []
    fm = text[3:end]
    m = _FRONTMATTER_TOUCHPOINTS_RE.search(fm)
    if not m:
        return []
    block = m.group(1)
    out: list[tuple[str, str]] = []
    for line in block.splitlines():
        lm = _REPO_TOUCHPOINT_LINE_RE.match(line)
        if not lm:
            continue
        subc = lm.group("subc")
        if subc == current_subcorpus:
            continue
        out.append((subc, lm.group("basename")))
    return out


def _extract_anchored_card_links(markdown_text: str) -> list[tuple[str, str, str, str]]:
    """Return [(href_no_fragment, basename, subcorpus, anchor)] tuples for
    every markdown link in ``markdown_text`` whose href is an anchored
    backing-card target, regardless of the visible link label. Order
    matches first-occurrence in the input. The ``_chapter_overviews.md``
    lead links are excluded — those use a different rendering path (see
    ``_CHAPTER_OVERVIEW_LEAD_LINK_RE``).

    Both volume-draft style (with `.claude/knowledge/<subc>/`) and
    card-body sibling style (`./<basename>.md`) are matched. For
    sibling-style links, the returned subcorpus is the empty string
    (callers infer it from context).
    """
    out: list[tuple[str, str, str, str]] = []
    for m in _ANCHORED_CARD_LINK_RE.finditer(markdown_text):
        basename = m.group("basename") or m.group("basename_sib")
        subc = m.group("subc") or ""
        if basename == "_chapter_overviews":
            continue
        out.append((m.group("path"), basename, subc, m.group("anchor")))
    return out


def _parse_explicit_map(overview_path: Path) -> dict:
    text = overview_path.read_text(encoding="utf-8")
    m = _EXPLICIT_MAP_BLOCK_RE.search(text)
    if not m:
        raise SystemExit(
            f"build_html_volumes: explicit map block not found in "
            f"{overview_path}. Looking for `<!-- CHAPTER_OVERVIEW_MAP_V1 ... -->`."
        )
    try:
        return json.loads(m.group(1))
    except json.JSONDecodeError as exc:
        raise SystemExit(
            f"build_html_volumes: CHAPTER_OVERVIEW_MAP_V1 JSON parse error "
            f"in {overview_path}: {exc}"
        ) from exc


def _parse_volume_draft(volume_path: Path) -> dict:
    """Parse the volume markdown into a structured AST.

    Returns: {
        "preface_text": str (raw markdown of the Preface body),
        "chapters": [ {"n": int, "title": str, "intro_md": str,
                       "lead_link": Optional[(path, anchor)],
                       "sections": [
                          {"id": str (e.g. "1.1"), "title": str,
                           "body_md": str,
                           "backing_links": [(path, anchor)],
                           "out_of_scope": bool}
                       ]} ],
        "closing_text": str (raw markdown of the Closing Note body),
    }
    """
    text = volume_path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)

    # Identify all H2 boundaries
    h2_indexes: list[tuple[int, str]] = []  # (line_index, heading_text)
    for i, line in enumerate(lines):
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            h2_indexes.append((i, m.group(1)))
    h2_indexes.append((len(lines), ""))  # sentinel

    preface_text = ""
    closing_text = ""
    chapters: list[dict] = []

    for k in range(len(h2_indexes) - 1):
        start_idx, title = h2_indexes[k]
        end_idx = h2_indexes[k + 1][0]
        body_lines = lines[start_idx + 1:end_idx]
        body = "".join(body_lines).strip("\n")

        if title.lower() == "preface":
            preface_text = body
        elif title.lower() == "closing note":
            closing_text = body
        else:
            m = re.match(r"Chapter\s+(\d+)(?:\s*[—\-:]\s*(.+))?", title)
            if not m:
                continue
            n = int(m.group(1))
            ch_title = m.group(2) or ""
            chapters.append(_parse_chapter_body(n, ch_title, body))

    return {
        "preface_text": preface_text,
        "chapters": chapters,
        "closing_text": closing_text,
    }


def _parse_chapter_body(n: int, title: str, body: str) -> dict:
    """Split a chapter body into (intro_md, lead_link, sections[])."""
    # Identify H3 subsection boundaries (### N.k Title)
    h3_pattern = re.compile(r"^###\s+(\d+\.\d+)(?:\s+(.+?))?\s*$", re.MULTILINE)
    h3_matches = list(h3_pattern.finditer(body))

    if h3_matches:
        intro_end = h3_matches[0].start()
    else:
        intro_end = len(body)
    intro_md = body[:intro_end].strip("\n")

    # Extract chapter-lead [Backing card] link from intro
    lead_link: Optional[tuple[str, str]] = None
    for lm in _BACKING_CARD_LINK_RE.finditer(intro_md):
        href = lm.group(1)
        if "_chapter_overviews.md#" in href and f"chapter-{n}-overview" in href:
            path, _, anchor = href.rpartition("#")
            lead_link = (path, anchor)
            break

    sections: list[dict] = []
    for i, hm in enumerate(h3_matches):
        sec_id = hm.group(1)
        sec_title = hm.group(2) or ""
        body_start = hm.end()
        body_end = h3_matches[i + 1].start() if i + 1 < len(h3_matches) else len(body)
        sec_body = body[body_start:body_end].strip("\n")

        backing_links: list[tuple[str, str]] = []
        # Codex Round-1 Gap 1: use the generalized anchored-card-link
        # extractor so variant-label links (e.g. "Backing card on parity",
        # "Greeks card") are not silently missed. The chapter-overview
        # lead link is excluded by _extract_anchored_card_links.
        for path, _basename, _subc, anchor in _extract_anchored_card_links(sec_body):
            backing_links.append((path, anchor))

        out_of_scope = (
            "out-of-scope" in sec_body.lower()
            or "out of scope" in sec_body.lower()
        )

        sections.append({
            "id": sec_id,
            "title": sec_title,
            "body_md": sec_body,
            "backing_links": backing_links,
            "out_of_scope": out_of_scope,
        })

    return {
        "n": n,
        "title": title.strip(),
        "intro_md": intro_md,
        "lead_link": lead_link,
        "sections": sections,
    }


# ---------------------------------------------------------------------------
# Card body rendering
# ---------------------------------------------------------------------------

_MD_HREF_RE = re.compile(r'href="([^"]+)"')


# Mathematical-notation post-processing, mirrored from
# `scripts/kb/build_html_cards.py:_mathify_code_blocks`. Rewrites
# LaTeX-flavored sub/sup notation in inline `<code>` to HTML
# `<sub>`/`<sup>` tags so the browser typesets correctly. `<pre>` blocks
# (ASCII diagrams) are protected by stash-and-restore placeholders.
# Codex Round-1 Gap 5 required this post-processor in the volume
# builder as well; previously the volume render skipped it, leaving
# raw `σ^2` / `S^*_conv(t)` notation visible in inline code.
_PRE_BLOCK_RE = re.compile(r"<pre(?:\s[^>]*)?>.*?</pre>", re.DOTALL)
_CODE_BLOCK_RE = re.compile(r"(<code(?:\s[^>]*)?>)(.*?)(</code>)", re.DOTALL)
_SUB_BRACE_RE = re.compile(r"(\b\w)_\{([^}]+)\}", re.UNICODE)
_SUB_RE = re.compile(r"(\b\w)_(\w+)", re.UNICODE)
_SUP_BRACE_RE = re.compile(r"(\b\w)\^\{([^}]+)\}", re.UNICODE)
_SUP_RE = re.compile(r"(\b\w)\^(\w+)", re.UNICODE)
_PRE_PLACEHOLDER_RE = re.compile(r"\x00PRE(\d+)\x00")


def _mathify_code_content(content: str) -> str:
    content = _SUB_BRACE_RE.sub(r"\1<sub>\2</sub>", content)
    content = _SUP_BRACE_RE.sub(r"\1<sup>\2</sup>", content)
    content = _SUB_RE.sub(r"\1<sub>\2</sub>", content)
    content = _SUP_RE.sub(r"\1<sup>\2</sup>", content)
    return content


def _mathify_code_blocks_volume(html_text: str) -> str:
    """Apply math post-processing to `<code>...</code>` while preserving
    `<pre>` blocks verbatim. Mirrors `build_html_cards._mathify_code_blocks`.
    """
    pre_blocks: list[str] = []

    def _save_pre(m: "re.Match[str]") -> str:
        pre_blocks.append(m.group(0))
        return f"\x00PRE{len(pre_blocks) - 1}\x00"

    protected = _PRE_BLOCK_RE.sub(_save_pre, html_text)

    def _sub(m: "re.Match[str]") -> str:
        return m.group(1) + _mathify_code_content(m.group(2)) + m.group(3)

    transformed = _CODE_BLOCK_RE.sub(_sub, protected)

    def _restore(m: "re.Match[str]") -> str:
        return pre_blocks[int(m.group(1))]

    return _PRE_PLACEHOLDER_RE.sub(_restore, transformed)


# Known-subcorpus-card basename prefix pattern (cb-, fra-, deriv-, fi-,
# equity-, pm-, qm-, etc.). Used by the link-rewriter to distinguish
# in-knowledge-base card refs (which become namespaced fragments) from
# unrelated .md links like CLAUDE.md, README.md, etc.
_KB_CARD_BASENAME_PREFIXES = (
    "cb-", "fra-", "deriv-", "fi-", "equity-", "pm-", "qm-", "be-", "rm-",
    "ai-", "wi-", "mt-", "pa-", "esg-", "cc-", "ec-", "cf-",
)


def _is_kb_card_basename(basename: str) -> bool:
    return any(basename.startswith(p) for p in _KB_CARD_BASENAME_PREFIXES)


def _render_card_body_markdown(body_md: str) -> str:
    if markdown is None:
        raise SystemExit(
            "build_html_volumes requires the `markdown` library 3.10.2+. "
            "Install via: uv tool install markdown"
        )
    # Strip the chapter-overview lead links (Codex Round-1 Gap 2): they
    # are metadata for the linter and citation checker only, not user-
    # facing navigation in the rendered book. Leaving them in would
    # produce broken `#_chapter_overviews--chapter-N-overview` fragment
    # hrefs that fail the internal-href integrity check.
    body_md = _CHAPTER_OVERVIEW_LEAD_LINK_RE.sub("", body_md)
    # Codex Round-5 [P2] #1: the Round-3 over-reach that also stripped
    # anchored card links from CARD BODIES is REVERTED here. Stripping
    # them entirely (including the visible label) corrupts the
    # surrounding prose: a card-body sentence like
    # `(see the [conversion-mechanics card](path) for details)` would
    # render as `(see the   for details)` with the link wreckage
    # leaving orphaned punctuation. Card-body cross-references now
    # remain intact; their hrefs are rewritten by `_rewrite()` below
    # to in-page fragments and resolved by
    # `_resolve_internal_fragment_hrefs()` (sibling-anchor fallback or
    # plain-span strip if no anchor matches).
    #
    # The volume-section-prose strip in `_render_volume()` is
    # UNAFFECTED — that strip targets backing-card metadata labels in
    # the volume draft only, not inlined card bodies.

    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "attr_list", "sane_lists"],
        output_format="html",
    )
    html_text = md.convert(body_md)
    # Rewrite any .md# anchored links to fragment-only form ("#" + anchor
    # namespaced by the target basename). For the single-page book, all
    # in-subcorpus cross-card links collapse to in-page fragments;
    # references to non-KB .md files (CLAUDE.md, README.md) become
    # plain-text spans because they have no in-book target.
    def _rewrite(m: re.Match) -> str:
        href = m.group(1)
        if href.startswith("#"):
            return m.group(0)
        md_match = re.match(
            r"(?:\.{1,2}/)?(?:\.claude/knowledge/[^/]+/)?([\w.-]+)\.md(?:#([\w-]+))?",
            href,
        )
        if not md_match:
            return m.group(0)
        basename = md_match.group(1)
        anchor = md_match.group(2) or ""
        # Drop non-KB-card .md refs (CLAUDE, README, …) to plain anchor
        # text. The post-processing pass below cleans these up later.
        if not _is_kb_card_basename(basename):
            return 'href="#__non_kb_link__"'
        if anchor:
            return f'href="#{_namespace_section_id(basename, anchor)}"'
        return f'href="#{_slugify(basename)}"'
    html_text = _MD_HREF_RE.sub(_rewrite, html_text)
    # Apply math post-processing AFTER markdown conversion + link
    # rewriting but BEFORE card-body sanitization (so `<sub>`/`<sup>`
    # introduced by the post-processor survive the allow-list filter).
    html_text = _mathify_code_blocks_volume(html_text)
    return _sanitize_card_body(html_text)


def _resolve_internal_fragment_hrefs(html_text: str) -> str:
    """Post-render fixup for fragment hrefs that did not get a matching
    inlined section id.

    Strategy:
    - Collect all emitted `id="..."` values in the document.
    - For each `href="#X"`:
        * If X is in the id set: keep as-is.
        * Else if X has the form `cb-<card>--<anchor>` and there is
          some id `cb-<card>--<other-anchor>` in the document, rewrite
          to that first-found same-card id (the reader can navigate to
          the same card and find the related section there).
        * Else: replace the anchor-bearing `<a>` element with a plain
          `<span>` carrying the visible text (drops the broken link).

    The same strategy applies to any `--`-namespaced fragment, regardless
    of subcorpus prefix.
    """
    ids = set(re.findall(r'\sid="([^"]+)"', html_text))

    # Process anchor by anchor; replace broken ones with plain spans
    anchor_re = re.compile(r'<a\b([^>]*?)>(.*?)</a>', re.DOTALL)
    href_attr_re = re.compile(r'\bhref="([^"]+)"')

    def _process_anchor(m: "re.Match[str]") -> str:
        attrs = m.group(1)
        visible = m.group(2)
        href_match = href_attr_re.search(attrs)
        if not href_match:
            return m.group(0)
        href = href_match.group(1)
        if not href.startswith("#"):
            return m.group(0)
        target = href[1:]
        if target in ids:
            return m.group(0)
        if "--" in target:
            prefix = target.split("--", 1)[0] + "--"
            siblings = sorted(i for i in ids if i.startswith(prefix))
            if siblings:
                fallback = siblings[0]
                new_attrs = href_attr_re.sub(
                    f'href="#{fallback}"', attrs, count=1,
                )
                return f'<a{new_attrs}>{visible}</a>'
        # No fallback available — drop the link, keep the visible text.
        return f"<span>{visible}</span>"

    return anchor_re.sub(_process_anchor, html_text)


# ---------------------------------------------------------------------------
# CSS (embedded, zero remote URLs)
# ---------------------------------------------------------------------------

_BOOK_CSS = """
:root {
    --bg: #fbfbfa;
    --fg: #1a1a1f;
    --muted: #555;
    --accent: #1d6da0;
    --border: #d6d6d3;
    --code-bg: #f4f4f2;
    --target-bg: #fffbe8;
}
@media (prefers-color-scheme: dark) {
    :root {
        --bg: #1a1a1f;
        --fg: #ececea;
        --muted: #a8a8a4;
        --accent: #6ab7e6;
        --border: #44444a;
        --code-bg: #25252b;
        --target-bg: #4a3a08;
    }
}
* { box-sizing: border-box; }
html { font-size: 16px; }
body {
    margin: 0;
    padding: 0;
    background: var(--bg);
    color: var(--fg);
    font-family: ui-sans-serif, system-ui, -apple-system, "Segoe UI",
                 "Helvetica Neue", Arial, sans-serif;
    line-height: 1.55;
}
.book-layout {
    display: grid;
    grid-template-columns: 280px 1fr;
    max-width: 1280px;
    margin: 0 auto;
}
nav.book-toc {
    position: sticky;
    top: 0;
    align-self: start;
    max-height: 100vh;
    overflow-y: auto;
    padding: 1.5rem 1rem;
    border-right: 1px solid var(--border);
    background: var(--bg);
    font-size: 0.9rem;
}
nav.book-toc h1 { font-size: 1rem; margin: 0 0 0.5rem; color: var(--accent); }
nav.book-toc ul { list-style: none; padding-left: 0; margin: 0; }
nav.book-toc li { margin: 0.25rem 0; }
nav.book-toc a { color: var(--fg); text-decoration: none; }
nav.book-toc a:hover { color: var(--accent); text-decoration: underline; }
nav.book-toc ul ul { padding-left: 1rem; font-size: 0.85rem; color: var(--muted); }
main.book-body {
    padding: 2rem 2.5rem 4rem;
    min-width: 0;
}
h1.book-title { color: var(--accent); margin-top: 0; }
article.preface, article.closing {
    border-left: 4px solid var(--accent);
    padding: 1rem 1.25rem;
    background: var(--code-bg);
    margin-bottom: 1.5rem;
}
article.chapter { margin-top: 2rem; }
article.chapter > h2 {
    color: var(--accent);
    border-bottom: 1px solid var(--border);
    padding-bottom: 0.25rem;
}
details.section {
    border: 1px solid var(--border);
    border-radius: 4px;
    margin: 1rem 0;
    padding: 0.75rem 1rem;
    background: transparent;
}
details.section[open] { background: var(--code-bg); }
details.section > summary {
    cursor: pointer;
    font-weight: 600;
    color: var(--accent);
}
details.card-inline {
    margin-top: 0.5rem;
    padding-left: 1rem;
    border-left: 2px solid var(--border);
}
details.card-inline > summary {
    cursor: pointer;
    color: var(--muted);
    font-size: 0.85rem;
}
aside.out-of-scope {
    border: 1px dashed var(--accent);
    padding: 0.75rem 1rem;
    background: var(--code-bg);
    margin: 1rem 0;
    color: var(--muted);
}
aside.out-of-scope p.oos-note { margin: 0; font-style: italic; }
a.back-reference {
    color: var(--accent);
    font-style: italic;
    text-decoration: none;
}
a.back-reference:hover { text-decoration: underline; }
pre {
    background: var(--code-bg);
    padding: 0.75rem;
    border: 1px solid var(--border);
    border-radius: 4px;
    overflow-x: auto;
    font-family: ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas,
                 "Liberation Mono", "Courier New", monospace;
    font-size: 0.85rem;
    line-height: 1.4;
    font-variant-ligatures: none;
}
code {
    background: var(--code-bg);
    padding: 0.1em 0.35em;
    border-radius: 3px;
    font-family: ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas,
                 monospace;
    font-size: 0.9em;
}
pre code { background: transparent; padding: 0; border-radius: 0; font-size: 1em; }
table {
    border-collapse: collapse;
    margin: 1rem 0;
}
th, td {
    border: 1px solid var(--border);
    padding: 0.4rem 0.6rem;
}
th { background: var(--code-bg); }
:target {
    background: var(--target-bg);
    padding: 0.2rem;
    border-radius: 3px;
}
section.cross-subcorpus-refs {
    margin-top: 3rem;
    padding-top: 1rem;
    border-top: 1px solid var(--border);
    font-size: 0.9rem;
}
section.cross-subcorpus-refs h2 { color: var(--accent); }
section.cross-subcorpus-refs ul { padding-left: 1.2rem; }
@media (max-width: 900px) {
    .book-layout { grid-template-columns: 1fr; }
    nav.book-toc {
        position: static;
        max-height: none;
        border-right: none;
        border-bottom: 1px solid var(--border);
    }
}
@media print {
    nav.book-toc { display: none; }
    main.book-body { padding: 0; }
    details.section, details.card-inline { border: none; }
    details.section[open], details.card-inline[open] { background: transparent; }
}
"""


# ---------------------------------------------------------------------------
# Render
# ---------------------------------------------------------------------------

def _emit_back_reference(first_id: str, first_section_label: str,
                         title_snippet: str) -> str:
    label = html.escape(first_section_label, quote=False)
    snip = html.escape(title_snippet[:60], quote=False)
    return (
        f'<a class="back-reference" href="#{html.escape(first_id, quote=True)}">'
        f"→ §{label}: {snip}</a>"
    )


def _render_volume(
    volume_ast: dict,
    explicit_map: dict,
    overview_path: Path,
    volume_path: Path,
    repo_root: Path,
    out_dir: Path,
    *,
    no_cross_subcorpus: bool = False,
    strict: bool = False,
) -> tuple[str, dict, list[str]]:
    """Render the full book HTML + manifest. Returns (html, manifest, warnings).

    Codex Round-17 [P2]: `out_dir` is the resolved CLI `--out-dir`
    value (post-mkdir). Cross-subc hrefs are computed via
    `os.path.relpath(dist_cards_dir / f"{basename}.html", out_dir)`
    so links resolve correctly regardless of where the book is
    written. Default `--out-dir = .claude/dist_volumes/` yields
    `../dist/cards/<basename>.html` — identical to the prior hard-
    coded form, so the live build output stays byte-identical.
    """
    warnings: list[str] = []
    first_occurrence: dict[tuple[str, str], tuple[str, str, str]] = {}
    # (basename, anchor) → (namespaced_id, section_label e.g. "1.1", title_snippet)
    cross_subcorpus_refs: list[dict] = []
    chapters_resolved: list[dict] = []

    # Codex Round-2 Gap 2 + Round-6 [P2] #1 + Round-8 [P2] #1: load
    # valid (subcorpus, basename) pairs from the published manifest so
    # cross-subcorpus touchpoints can be validated. `None` return
    # distinguishes "manifest unavailable" (file missing / IO failure
    # / SQLite error) from "valid empty manifest" (set()). On
    # unavailable, emit MANIFEST_UNAVAILABLE warning and DROP all
    # cross-subc references from output. When `--no-cross-subcorpus`
    # is set, the manifest is intentionally not needed (all cross-subc
    # emission is suppressed), so skip the load + warning entirely;
    # treat the manifest as "available with empty content" so
    # downstream guards work uniformly.
    if no_cross_subcorpus:
        manifest_cards = set()
        manifest_available = True
    else:
        manifest_cards = _load_manifest_card_set(
            repo_root / ".claude" / "kb_manifest.sqlite"
        )
        manifest_available = manifest_cards is not None
        if not manifest_available:
            warnings.append(
                "MANIFEST_UNAVAILABLE: .claude/kb_manifest.sqlite is missing "
                "or unreadable; cross-subcorpus references cannot be "
                "validated and will be dropped from the output. Run "
                "`python3 scripts/kb/build_manifest.py --retraction-check` "
                "to publish the manifest, then rebuild."
            )
            manifest_cards = set()
    dist_cards_dir = repo_root / ".claude" / "dist" / "cards"

    parts: list[str] = []
    parts.append("<!doctype html>")
    parts.append('<html lang="en"><head>')
    parts.append('<meta charset="utf-8" />')
    parts.append(
        '<meta name="viewport" content="width=device-width, initial-scale=1" />'
    )
    parts.append(
        f"<title>{html.escape('CFA Quick-Read Volume — ' + explicit_map.get('subcorpus', 'unknown'), quote=False)}</title>"
    )
    parts.append(f"<style>{_BOOK_CSS}</style>")
    parts.append("</head><body>")
    parts.append('<div class="book-layout">')

    # Sidebar TOC
    parts.append('<nav class="book-toc">')
    parts.append("<h1>Contents</h1><ul>")
    parts.append('<li><a href="#preface">Preface</a></li>')
    for ch in volume_ast["chapters"]:
        parts.append(
            f'<li><a href="#chapter-{ch["n"]}">Ch. {ch["n"]}: '
            f'{html.escape(ch["title"], quote=False)}</a>'
        )
        if ch["sections"]:
            parts.append("<ul>")
            for sec in ch["sections"]:
                parts.append(
                    f'<li><a href="#sec-{_slugify(sec["id"])}">'
                    f'{html.escape(sec["id"], quote=False)} '
                    f'{html.escape(sec["title"][:40], quote=False)}</a></li>'
                )
            parts.append("</ul>")
        parts.append("</li>")
    parts.append('<li><a href="#closing">Closing Note</a></li>')
    # Codex Round-14 [P3]: gate the TOC entry on the same
    # no_cross_subcorpus condition as the appendix (line ~1448).
    # Otherwise the TOC advertises a section that does not exist; the
    # downstream fragment fixup then strips the now-dangling href into
    # a plain <span>, leaving Contents with an orphan static-text
    # "Cross-Subcorpus References" entry. Symmetry repair per
    # BL-20260505-stance-enum-vs-plan-vocabulary (paired code paths
    # must be extended in lockstep with the same condition).
    if not no_cross_subcorpus:
        parts.append(
            '<li><a href="#cross-subcorpus-references">Cross-Subcorpus '
            "References</a></li>"
        )
    parts.append("</ul></nav>")

    # Main body
    parts.append('<main class="book-body">')
    parts.append(
        f'<h1 class="book-title">{html.escape(explicit_map.get("subcorpus", "Volume"), quote=False)} '
        "— Interactive Book</h1>"
    )

    # Preface
    parts.append('<article class="preface" id="preface"><h2>Preface</h2>')
    parts.append(_render_card_body_markdown(volume_ast["preface_text"]))
    # Inline preface_cards
    for card_basename in explicit_map.get("preface_cards", []):
        card_path = repo_root / ".claude" / "knowledge" / \
            explicit_map["subcorpus"] / (card_basename + ".md")
        section = resolve_card_section(card_path, "intuition")
        if section.error is None:
            ns_id = _namespace_section_id(card_basename, "intuition")
            first_occurrence[(card_basename, "intuition")] = \
                (ns_id, "Preface", section.card_basename)
            parts.append(_render_inlined_card(section, ns_id, header_label="Preface"))
        elif strict:
            raise SystemExit(
                f"build_html_volumes: failed to resolve preface card "
                f"{card_basename}: {section.error}"
            )
        else:
            warnings.append(
                f"preface card {card_basename} unresolved: {section.error}"
            )
    parts.append("</article>")

    # Chapters
    repo_dir = volume_path.parent
    for ch in volume_ast["chapters"]:
        cards_resolved_for_chapter: list[str] = []
        parts.append(
            f'<article class="chapter" id="chapter-{ch["n"]}">'
            f"<h2>Chapter {ch['n']}: {html.escape(ch['title'], quote=False)}</h2>"
        )
        if ch["intro_md"]:
            parts.append(_render_card_body_markdown(ch["intro_md"]))

        for sec in ch["sections"]:
            sec_anchor = f"sec-{_slugify(sec['id'])}"
            if sec["out_of_scope"]:
                # Codex Round-2 queued issue: render the 6.4 body through
                # Markdown + sanitizer (no card content inlined) so the
                # raw `**out-of-scope**` and link syntax do not appear as
                # literal text. The aside wrapper + h3 + oos-note class
                # remain unchanged.
                oos_body_md = _ANCHORED_CARD_LINK_STRIP_RE.sub("", sec["body_md"])
                oos_body_html = _render_card_body_markdown(oos_body_md)
                parts.append(
                    f'<aside class="out-of-scope" id="{sec_anchor}">'
                    f'<h3>{html.escape(sec["id"], quote=False)} '
                    f'{html.escape(sec["title"], quote=False)} '
                    "(out-of-scope)</h3>"
                    f'<div class="oos-note">{oos_body_html}</div>'
                    "</aside>"
                )
                continue

            parts.append(
                f'<details class="section" id="{sec_anchor}" open>'
                f'<summary>{html.escape(sec["id"], quote=False)} '
                f'{html.escape(sec["title"], quote=False)}</summary>'
            )
            # Render the section body's prose (excluding the backing-card
            # links). Codex Round-2 Gap 4 required using the generalized
            # _ANCHORED_CARD_LINK_RE here too — previously the exact-label
            # _PER_SECTION_BACKING_RE was used, which left variant labels
            # like "Backing card on parity" and "Greeks card" visible.
            body_no_links = _ANCHORED_CARD_LINK_STRIP_RE.sub("", sec["body_md"])
            parts.append(_render_card_body_markdown(body_no_links))

            # Inline backing-card content (first occurrence) or back-reference
            for (path, anchor) in sec["backing_links"]:
                # Determine target subcorpus
                m = re.match(
                    r"\.\./\.claude/knowledge/([^/]+)/([\w.-]+)\.md",
                    path,
                )
                if not m:
                    if strict:
                        raise SystemExit(
                            f"build_html_volumes: backing-card path "
                            f"unparseable: {path}"
                        )
                    warnings.append(f"backing-card path unparseable: {path}")
                    continue
                target_subc = m.group(1)
                target_basename = m.group(2)
                card_path = (repo_dir / path).resolve()

                if target_subc != explicit_map["subcorpus"]:
                    # Cross-subcorpus reference. Codex Round-10 [P2] #1:
                    # under --no-cross-subcorpus the manifest is
                    # intentionally empty (manifest_cards = set()), so
                    # the membership check below would fire
                    # CROSS_TARGET_NOT_IN_MANIFEST and strict-fail every
                    # build. Handle suppression FIRST — emit the
                    # [external: <basename>] marker, skip both manifest
                    # validation and cross_subcorpus_refs accounting,
                    # and continue. Symmetrical with the frontmatter
                    # touchpoint suppression already gated above.
                    if no_cross_subcorpus:
                        parts.append(
                            f'<p class="cross-ref-suppressed">'
                            f"[external: {html.escape(target_basename, quote=False)}]"
                            "</p>"
                        )
                        continue

                    # Codex Round-4 [P2] #1 + Round-6 [P2] #1: validate
                    # the direct backing-card link against the manifest
                    # the same way frontmatter touchpoints are
                    # validated. When the manifest is UNAVAILABLE, drop
                    # the cross-subc reference entirely (we cannot tell
                    # whether the target is valid; the
                    # MANIFEST_UNAVAILABLE warning above signals
                    # strict-fail). When the manifest is AVAILABLE but
                    # the target is not in it, emit
                    # CROSS_TARGET_NOT_IN_MANIFEST (escalates strict)
                    # and drop. When the target IS in the manifest but
                    # `.claude/dist/cards/<basename>.html` is missing,
                    # emit informational CROSS_TARGET_HTML_MISSING and
                    # still emit the link.
                    if not manifest_available:
                        # MANIFEST_UNAVAILABLE was already warned above.
                        # Drop every cross-subc reference rather than
                        # emit unvalidated links.
                        continue
                    if (target_subc, target_basename) not in manifest_cards:
                        warnings.append(
                            f"CROSS_TARGET_NOT_IN_MANIFEST:{target_subc}/{target_basename} "
                            f"(direct backing-card link in Ch.{ch['n']} §{sec['id']} "
                            f"points to a card absent from `.claude/kb_manifest.sqlite`)"
                        )
                        # Drop the broken link from output to keep the
                        # rendered book free of unresolved targets.
                        continue
                    target_html = dist_cards_dir / f"{target_basename}.html"
                    if not target_html.is_file():
                        warnings.append(
                            f"CROSS_TARGET_HTML_MISSING:{target_basename} "
                            f"(direct backing-card link in Ch.{ch['n']} §{sec['id']}; "
                            f"manifest target found but `.claude/dist/cards/"
                            f"{target_basename}.html` not built)"
                        )

                    # Codex Round-13 [P2] #2: carry the source anchor
                    # through to the rendered href so readers land at
                    # the cited section instead of the top of the card.
                    # Typoed fragments now propagate to the output where
                    # the user can see them (the previous silent-drop
                    # behavior masked fragment typos). `_safe_href_volume`
                    # already supports fragments via `_rebuild_href`.
                    #
                    # Codex Round-17 [P2]: compute the relative href
                    # against the actual out_dir so non-default
                    # --out-dir values do not produce broken
                    # `../dist/cards/...` paths.
                    rel_href = os.path.relpath(
                        dist_cards_dir / f"{target_basename}.html", out_dir
                    )
                    if anchor:
                        rel_href = f"{rel_href}#{anchor}"
                    # Codex Round-19 [P2]: use the builder-trust
                    # variant so out-of-repo relpath forms pass
                    # while the card-body sanitizer keeps its strict
                    # no-traversal contract.
                    safe = _safe_href_volume_builder(rel_href)
                    if safe is None:
                        warnings.append(
                            f"cross-subcorpus href rejected by safe_href: {rel_href}"
                        )
                    else:
                        parts.append(
                            f'<p><a href="{html.escape(safe, quote=True)}">'
                            f"See cross-subcorpus card: "
                            f"{html.escape(target_basename, quote=False)}"
                            "</a></p>"
                        )
                    cross_subcorpus_refs.append({
                        "from_chapter": ch["n"],
                        "from_section": sec["id"],
                        "target_subcorpus": target_subc,
                        "target_basename": target_basename,
                        "target_anchor": anchor,
                    })
                    continue

                # In-subcorpus card
                key = (target_basename, anchor)
                if key in first_occurrence:
                    first_id, first_section, snip = first_occurrence[key]
                    parts.append(
                        _emit_back_reference(first_id, first_section, snip)
                    )
                    # Codex Round-5 [P2] #2: reused cards still belong
                    # to this chapter per the explicit map's
                    # allow_duplicate_card_coverage=true semantics. The
                    # back-reference branch was previously skipping the
                    # manifest accounting, so Chapter 4's cards_resolved
                    # omitted cb-credit-vs-equity-decomposition and
                    # Chapter 5's omitted cb-greeks-delta-gamma-vega.
                    # Record the basename even when emitting only a
                    # back-reference (the chapter still depends on the
                    # card; the rendering shortcut is navigational).
                    cards_resolved_for_chapter.append(target_basename)
                    continue

                section = resolve_card_section(card_path, anchor)
                if section.error is not None:
                    msg = f"resolver error for {target_basename}#{anchor}: {section.error}"
                    if strict:
                        raise SystemExit(f"build_html_volumes: {msg}")
                    warnings.append(msg)
                    continue
                ns_id = _namespace_section_id(target_basename, anchor)
                first_occurrence[key] = (ns_id, sec["id"], target_basename)
                cards_resolved_for_chapter.append(target_basename)
                parts.append(_render_inlined_card(section, ns_id,
                                                  header_label=sec["id"]))

                # Codex Round-1 Gap 3 + Round-2 Gap 2: extract cross-
                # subcorpus refs from the inlined card's Repo touchpoints:
                # frontmatter, validate each against the published
                # manifest, and record warning codes for missing-manifest
                # / missing-rendered-HTML cases. Each first-inlined card
                # contributes its touchpoints once; the appendix
                # deduplicates after collection (Gap 5).
                # Round-8 [P2] #1: skip the entire touchpoint loop
                # under --no-cross-subcorpus. With cross-subc emission
                # suppressed in the appendix and inline rendering, the
                # frontmatter touchpoints contribute no output rows
                # either; running the manifest validation here would
                # surface CROSS_TARGET_NOT_IN_MANIFEST diagnostics for
                # references that the build is explicitly choosing not
                # to render.
                if not no_cross_subcorpus:
                    for tc_subc, tc_basename in _extract_cross_subcorpus_touchpoints(
                        card_path, explicit_map["subcorpus"]
                    ):
                        # Round-6 [P2] #1: skip frontmatter touchpoints
                        # entirely when the manifest is unavailable; we
                        # cannot tell whether the target is valid, and
                        # a MANIFEST_UNAVAILABLE warning was already
                        # raised.
                        if not manifest_available:
                            continue
                        if (tc_subc, tc_basename) not in manifest_cards:
                            warnings.append(
                                f"CROSS_TARGET_NOT_IN_MANIFEST:{tc_subc}/{tc_basename} "
                                f"(referenced by {target_basename} in Ch.{ch['n']} §{sec['id']})"
                            )
                            # Omit broken target from appendix + manifest:
                            # under --strict the build will fail below;
                            # in non-strict, the row is dropped entirely.
                            continue
                        target_html = dist_cards_dir / f"{tc_basename}.html"
                        if not target_html.is_file():
                            warnings.append(
                                f"CROSS_TARGET_HTML_MISSING:{tc_basename} "
                                f"(manifest target found but `.claude/dist/cards/"
                                f"{tc_basename}.html` not built; the appendix "
                                f"link will appear broken until "
                                f"`build_html_cards.py` runs)"
                            )
                        cross_subcorpus_refs.append({
                            "from_chapter": ch["n"],
                            "from_section": sec["id"],
                            "target_subcorpus": tc_subc,
                            "target_basename": tc_basename,
                            "via_card": target_basename,
                        })

            parts.append("</details>")

        # Codex Round-11 [P2] #1: chapters[].cards_resolved must report
        # the canonical chapter→card coverage (AC-2 / TRANS-002-EXPLICIT-
        # MAP). The prior implementation derived the field solely from
        # cards inlined via per-section H3 backing-card links, which
        # under-reported chapters whose explicit map declared cards
        # without a per-section backing link (e.g., CB Chapter 3
        # declares cb-greeks-delta-gamma-vega in _chapter_overviews.md
        # but has no per-section link to it). Reconcile by unioning
        # rendered cards with the explicit map's per-chapter cards
        # array. Match by ch["n"] to tolerate any ordering of the
        # explicit_map["chapters"] list. Pattern: BL-20260504-marker-
        # resolution-check derived-collection-dropout repair.
        explicit_chapter_cards: list[str] = []
        for em_ch in explicit_map.get("chapters", []):
            if em_ch.get("n") == ch["n"]:
                explicit_chapter_cards = list(em_ch.get("cards", []))
                break
        # Codex Round-16 [P2]: validate each explicit-map-only delta
        # card has a real .md file on disk before unioning into
        # cards_resolved. Cards already in cards_resolved_for_chapter
        # were inlined by the resolver above, so their file is
        # guaranteed to exist (the resolver would have failed strict
        # otherwise). The explicit-map-only delta is unvalidated raw
        # data from JSON, so a typo (e.g. `cb-does-not-exist`) or
        # stale entry would falsely label a nonexistent card as
        # resolved — the manifest would lie while the rendered HTML
        # has no such card. Validate file existence; emit a warning
        # always; escalate to SystemExit under --strict (consistent
        # with MANIFEST_UNAVAILABLE, CROSS_TARGET_NOT_IN_MANIFEST,
        # and missing preface/closing-card patterns). Pattern: BL-
        # 20260504-marker-resolution-check ("marker exists but does
        # not point to live content"; defense-in-depth for the
        # manifest validator).
        rendered_set = set(cards_resolved_for_chapter)
        validated_em_cards: list[str] = []
        for em_card in explicit_chapter_cards:
            if em_card in rendered_set:
                # Already inlined → file existence implicitly verified.
                validated_em_cards.append(em_card)
                continue
            card_disk_path = (
                repo_root / ".claude" / "knowledge"
                / explicit_map["subcorpus"] / f"{em_card}.md"
            )
            if card_disk_path.is_file():
                validated_em_cards.append(em_card)
            else:
                warnings.append(
                    f"EXPLICIT_MAP_CARD_MISSING_FROM_DISK:{em_card} "
                    f"(declared in chapter {ch['n']}'s `cards[]` array "
                    f"of `_chapter_overviews.md` but no file exists at "
                    f"`{card_disk_path}`). The card is excluded from "
                    f"`chapters[{ch['n']-1}].cards_resolved` in the "
                    f"manifest; fix the typo or add the card."
                )
                if strict:
                    raise SystemExit(
                        f"build_html_volumes: "
                        f"EXPLICIT_MAP_CARD_MISSING_FROM_DISK:{em_card} "
                        f"(declared in chapter {ch['n']}'s `cards[]` "
                        f"array of `_chapter_overviews.md` but no file "
                        f"exists at `{card_disk_path}`). Strict mode "
                        f"rejects this stale/typo'd map entry — fix the "
                        f"explicit map or remove the card."
                    )
        chapters_resolved.append({
            "n": ch["n"],
            "h3_count": len(ch["sections"]),
            "cards_resolved": sorted(rendered_set | set(validated_em_cards)),
        })
        parts.append("</article>")

    # Closing Note
    parts.append('<article class="closing" id="closing"><h2>Closing Note</h2>')
    if volume_ast["closing_text"]:
        parts.append(_render_card_body_markdown(volume_ast["closing_text"]))
    for card_basename in explicit_map.get("closing_cards", []):
        key = (card_basename, "intuition")
        if key in first_occurrence:
            first_id, first_section, snip = first_occurrence[key]
            parts.append(_emit_back_reference(first_id, first_section, snip))
        else:
            card_path = repo_root / ".claude" / "knowledge" / \
                explicit_map["subcorpus"] / (card_basename + ".md")
            section = resolve_card_section(card_path, "intuition")
            if section.error is None:
                ns_id = _namespace_section_id(card_basename, "intuition")
                first_occurrence[key] = (ns_id, "Closing", section.card_basename)
                parts.append(_render_inlined_card(section, ns_id,
                                                  header_label="Closing"))
            elif strict:
                # Codex Round-7 [P2] #2: mirror the preface-card
                # handling — silently ignoring a closing-card resolver
                # error meant strict builds exited 0 even when closing
                # backing content was missing.
                raise SystemExit(
                    f"build_html_volumes: failed to resolve closing card "
                    f"{card_basename}: {section.error}"
                )
            else:
                warnings.append(
                    f"closing card {card_basename} unresolved: {section.error}"
                )
    parts.append("</article>")

    # Codex Round-2 Gap 5: deduplicate cross_subcorpus_refs by
    # (from_chapter, from_section, target_subcorpus, target_basename,
    # via_card) before rendering the appendix and writing the manifest.
    # Duplicates arise because the same card is first-inlined once per
    # anchor (e.g., #definition AND #mathematical-reasoning) and each
    # first-inline contributes the same touchpoints.
    #
    # Codex Round-14 [P2]: extend the key to also include target_anchor
    # (normalized to "" when None). Round 13's [P2] #2 fix made
    # target_anchor material to the rendered href, but the dedupe key
    # still omitted it, so two direct cross-subc backing-card links to
    # DIFFERENT anchors on the same target collapsed into one entry
    # (both rows share an empty via_card from the direct-link branch,
    # so the 5-tuple was identical). Symmetry repair per
    # BL-20260504-marker-resolution-check Round-20 generalization: a
    # column added to one paired path must propagate to all symmetric
    # uses (here, both the renderer and the dedupe key consume
    # target_anchor).
    seen_xref_keys: set[tuple[int, str, str, str, str, str]] = set()
    deduped_xrefs: list[dict] = []
    for ref in cross_subcorpus_refs:
        key = (
            ref["from_chapter"], ref["from_section"],
            ref["target_subcorpus"], ref["target_basename"],
            ref.get("via_card", "") or "",
            ref.get("target_anchor", "") or "",
        )
        if key in seen_xref_keys:
            continue
        seen_xref_keys.add(key)
        deduped_xrefs.append(ref)
    cross_subcorpus_refs = deduped_xrefs

    # Cross-subcorpus references appendix (AC-13 + AC-20). Under
    # `--no-cross-subcorpus`, the section is OMITTED entirely (Codex
    # Round-1 Gap 4 — previously the section was always emitted with a
    # suppression note, which violated the AC).
    if not no_cross_subcorpus:
        parts.append(
            '<section class="cross-subcorpus-refs" '
            'id="cross-subcorpus-references">'
            "<h2>Cross-Subcorpus References</h2>"
        )
        if not cross_subcorpus_refs:
            parts.append("<p>None.</p>")
        else:
            sorted_refs = sorted(
                cross_subcorpus_refs,
                key=lambda r: (r["from_chapter"], r["from_section"],
                               r["target_basename"]),
            )
            parts.append("<ul>")
            for ref in sorted_refs:
                # Codex Round-13 [P2] #2: carry `target_anchor` through
                # to the appendix href when present. Touchpoint-derived
                # refs (frontmatter-resolved) lack an anchor so the
                # href stays as the bare card path; direct-link refs
                # populated by the per-section branch (lines ~1225-
                # 1245) carry the source link's anchor.
                #
                # Codex Round-17 [P2]: compute relative to actual
                # out_dir so non-default --out-dir values render valid
                # links (symmetric with the inline emission fix above).
                rel = os.path.relpath(
                    dist_cards_dir / f"{ref['target_basename']}.html",
                    out_dir,
                )
                anchor = ref.get("target_anchor") or ""
                if anchor:
                    rel = f"{rel}#{anchor}"
                # Codex Round-18 [P2]: replace silent `or "#"` fallback
                # with explicit warning + plain-text rendering. The
                # prior fallback emitted `href="#"`, which downstream
                # `_resolve_internal_fragment_hrefs` then stripped to
                # a plain <span> — masking rejection under --strict
                # (the build exited 0 with a silently broken appendix).
                # Now: emit a warning naming the rejected href so
                # --strict escalates, and render the appendix item as
                # plain <span> so the row is still present (just not
                # clickable). Symmetric with the inline-link warning-
                # and-skip pattern around line 1267.
                # Codex Round-19 [P2]: use the builder-trust variant
                # (same rationale as the inline site above) so out-of-
                # repo relpath forms pass without weakening the card-
                # body sanitizer.
                safe = _safe_href_volume_builder(rel)
                if safe is None:
                    warnings.append(
                        f"cross-subcorpus appendix href rejected by "
                        f"safe_href: {rel} (Ch.{ref['from_chapter']} "
                        f"§{ref['from_section']} → "
                        f"{ref['target_subcorpus']}/"
                        f"{ref['target_basename']}; appendix renders "
                        f"as plain text instead of a clickable link)"
                    )
                    parts.append(
                        f"<li>Ch.{ref['from_chapter']} §{ref['from_section']} → "
                        f'<span class="cross-ref-unlinked">'
                        f"{html.escape(ref['target_subcorpus'], quote=False)}/"
                        f"{html.escape(ref['target_basename'], quote=False)}</span> "
                        f"<small>(via {html.escape(ref.get('via_card', ''), quote=False)})</small>"
                        "</li>"
                    )
                else:
                    parts.append(
                        f"<li>Ch.{ref['from_chapter']} §{ref['from_section']} → "
                        f'<a href="{html.escape(safe, quote=True)}">'
                        f"{html.escape(ref['target_subcorpus'], quote=False)}/"
                        f"{html.escape(ref['target_basename'], quote=False)}</a> "
                        f"<small>(via {html.escape(ref.get('via_card', ''), quote=False)})</small>"
                        "</li>"
                    )
            parts.append("</ul>")
        parts.append("</section>")

    parts.append("</main></div></body></html>")
    html_text = "\n".join(parts)

    # Codex Round-1 Gap 2: resolve any internal fragment hrefs that
    # point to ids not emitted in the document. The fixup either
    # reroutes to a sibling section of the same card (e.g.,
    # `#cb-X--mathematical-reasoning` → `#cb-X--definition` when the
    # latter is the only anchor of cb-X that was inlined) or strips
    # the link to a plain `<span>` carrying the visible text. This
    # keeps the post_render_scan() internal-href invariant satisfiable
    # without requiring every (card, anchor) pair referenced in any
    # inlined card body to also be inlined as a first-occurrence.
    html_text = _resolve_internal_fragment_hrefs(html_text)

    # Build manifest
    def _sha256_of(path: Path) -> str:
        h = hashlib.sha256()
        h.update(path.read_bytes())
        return h.hexdigest()

    manifest = {
        "schema_version": 1,
        "subcorpus": explicit_map["subcorpus"],
        "source_draft": {
            "path": str(volume_path.relative_to(repo_root)),
            "sha256": _sha256_of(volume_path),
        },
        "chapter_overviews": {
            "path": str(overview_path.relative_to(repo_root)),
            "sha256": _sha256_of(overview_path),
        },
        "chapters": sorted(chapters_resolved, key=lambda c: c["n"]),
        "cross_references": sorted(
            cross_subcorpus_refs,
            key=lambda r: (r["from_chapter"], r["from_section"],
                           r["target_basename"]),
        ),
        "sanitization_checksum": hashlib.sha256(html_text.encode("utf-8")).hexdigest(),
    }
    return html_text, manifest, warnings


def _render_inlined_card(section: CardSection, ns_id: str,
                         *, header_label: str = "") -> str:
    body_html = _render_card_body_markdown(section.body_md)
    title = html.escape(
        f"From card: {section.card_basename}#{section.anchor_slug}",
        quote=False,
    )
    return (
        f'<details class="card-inline" id="{html.escape(ns_id, quote=True)}" open>'
        f"<summary>{title}</summary>"
        f"{body_html}"
        "</details>"
    )


# ---------------------------------------------------------------------------
# Post-render invariant scanner
# ---------------------------------------------------------------------------

_FORBIDDEN_PATTERNS = [
    (re.compile(r"<script\b", re.IGNORECASE), "SCRIPT_TAG"),
    (re.compile(r"\son[a-z]+\s*=", re.IGNORECASE), "EVENT_HANDLER_ATTR"),
    (re.compile(r'href="javascript:', re.IGNORECASE), "JAVASCRIPT_URL"),
    (re.compile(r'href="data:', re.IGNORECASE), "DATA_URL"),
    (re.compile(r'href="//', re.IGNORECASE), "PROTOCOL_RELATIVE_URL"),
    (re.compile(r'href="https?://', re.IGNORECASE), "REMOTE_URL"),
    (re.compile(r"<svg\b", re.IGNORECASE), "SVG_TAG"),
    (re.compile(r"<canvas\b", re.IGNORECASE), "CANVAS_TAG"),
    (re.compile(r"<iframe\b", re.IGNORECASE), "IFRAME_TAG"),
    (re.compile(r"<form\b", re.IGNORECASE), "FORM_TAG"),
    (re.compile(r"<input\b", re.IGNORECASE), "INPUT_TAG"),
    (re.compile(r"<button\b", re.IGNORECASE), "BUTTON_TAG"),
    (re.compile(r"<math\b", re.IGNORECASE), "MATHML_TAG"),
    (re.compile(r"<mrow\b", re.IGNORECASE), "MATHML_MROW"),
]


def post_render_scan(html_text: str) -> list[str]:
    hits: list[str] = []
    for pat, code in _FORBIDDEN_PATTERNS:
        if pat.search(html_text):
            hits.append(code)
    # Duplicate id check
    ids = re.findall(r'\sid="([^"]+)"', html_text)
    dup = [i for i in set(ids) if ids.count(i) > 1]
    if dup:
        hits.append(f"DUPLICATE_ID:{','.join(sorted(dup)[:5])}")
    # Codex Round-1 Gap 2: internal-href integrity. Every `href="#..."`
    # fragment must resolve to an emitted `id="..."`. An unresolved
    # fragment href is a broken link in the rendered book.
    id_set = set(ids)
    frag_targets = re.findall(r'href="#([^"]+)"', html_text)
    unresolved = sorted({f for f in frag_targets if f not in id_set})
    if unresolved:
        hits.append(f"UNRESOLVED_FRAGMENT:{','.join(unresolved[:5])}")
    return hits


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

_VALID_SUBCORPUS_RE = re.compile(r"^\d{2}_[a-z_]+$")


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build an interactive single-page HTML book for a "
                    "CFA quick-read volume.",
    )
    parser.add_argument("--volume", required=True,
                        help="Path to the volume draft markdown.")
    parser.add_argument("--subcorpus", required=True,
                        help="Full canonical subcorpus name (e.g. "
                             "'08_convertible_bonds'). Bare numbers are "
                             "rejected.")
    parser.add_argument("--out-dir", default=".claude/dist_volumes/",
                        help="Output directory (default: .claude/dist_volumes/).")
    parser.add_argument("--strict", action="store_true",
                        help="Treat warnings as errors.")
    parser.add_argument("--no-cross-subcorpus", action="store_true",
                        help="Suppress cross-subcorpus link generation.")
    parser.add_argument("--multi-page", action="store_true",
                        help="DEFERRED in v1: emits warning, runs single-page.")
    parser.add_argument("--root", default=".",
                        help="Repo root (default: cwd).")
    args = parser.parse_args(argv)

    if not _VALID_SUBCORPUS_RE.match(args.subcorpus):
        print(
            f"error: --subcorpus must match `NN_topic` form (e.g. "
            f"'08_convertible_bonds'), got: {args.subcorpus}",
            file=sys.stderr,
        )
        return 2

    if args.multi_page:
        print(
            "warning: --multi-page is deferred in v1; producing single-page output only.",
            file=sys.stderr,
        )

    repo_root = Path(args.root).resolve()
    volume_path = Path(args.volume).resolve()
    if not volume_path.is_file():
        print(f"error: volume draft not found: {args.volume}", file=sys.stderr)
        return 2

    overview_path = (
        repo_root / ".claude" / "knowledge" / args.subcorpus
        / "_chapter_overviews.md"
    )
    if not overview_path.is_file():
        print(
            f"error: chapter overviews file not found: {overview_path}",
            file=sys.stderr,
        )
        return 2

    explicit_map = _parse_explicit_map(overview_path)
    if explicit_map.get("subcorpus") != args.subcorpus:
        print(
            f"error: explicit map subcorpus '{explicit_map.get('subcorpus')}' "
            f"does not match --subcorpus '{args.subcorpus}'.",
            file=sys.stderr,
        )
        return 2

    volume_ast = _parse_volume_draft(volume_path)

    # Strict-mode chapter-lead presence check
    if args.strict:
        for ch in volume_ast["chapters"]:
            if ch["lead_link"] is None:
                print(
                    f"error: chapter {ch['n']} has no [Backing card] lead "
                    f"link to _chapter_overviews.md#chapter-{ch['n']}-overview",
                    file=sys.stderr,
                )
                return 1

    # Codex Round-17 [P2]: resolve out_dir BEFORE rendering so the
    # renderer can compute cross-card hrefs relative to the actual
    # output location instead of hard-coding `../dist/cards/`.
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    try:
        html_text, manifest, warnings = _render_volume(
            volume_ast, explicit_map, overview_path, volume_path, repo_root,
            out_dir,
            no_cross_subcorpus=args.no_cross_subcorpus,
            strict=args.strict,
        )
    except SystemExit:
        raise
    except Exception as exc:
        print(f"error: render failed: {exc}", file=sys.stderr)
        return 1

    # Post-render invariant scan
    invariant_hits = post_render_scan(html_text)
    if invariant_hits:
        print(
            f"error: post-render invariant scanner found forbidden patterns: "
            f"{invariant_hits}",
            file=sys.stderr,
        )
        return 1

    # Codex Round-2 Gap 2: CROSS_TARGET_HTML_MISSING is INFORMATIONAL
    # (the manifest target exists, only the rendered HTML file is
    # missing — which is expected when build_html_cards.py has not yet
    # run). It is logged but does NOT escalate to strict failure.
    # CROSS_TARGET_NOT_IN_MANIFEST and any other warning DOES escalate.
    info_codes = ("CROSS_TARGET_HTML_MISSING:",)
    strict_failing = [
        w for w in warnings
        if not any(w.startswith(p) for p in info_codes)
    ]
    if strict_failing and args.strict:
        for w in strict_failing:
            print(f"strict-mode warning treated as error: {w}", file=sys.stderr)
        return 1
    for w in warnings:
        prefix = "info" if any(w.startswith(p) for p in info_codes) else "warning"
        print(f"{prefix}: {w}", file=sys.stderr)

    volume_stem = volume_path.stem
    # cb-volume-draft → cb-book
    book_name = volume_stem.replace("-volume-draft", "-book")
    if book_name == volume_stem:
        book_name = volume_stem + "-book"
    html_out = out_dir / f"{book_name}.html"
    manifest_out = out_dir / "volume_manifest.json"

    html_out.write_text(html_text, encoding="utf-8")
    manifest_out.write_text(
        json.dumps(manifest, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"build_html_volumes: wrote {html_out} ({len(html_text)} bytes)")
    print(f"build_html_volumes: wrote {manifest_out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
