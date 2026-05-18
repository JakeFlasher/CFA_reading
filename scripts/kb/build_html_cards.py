#!/usr/bin/env python3
"""Render the validated KB manifest into a standalone HTML knowledge graph.

Reads `.claude/kb_manifest.sqlite` (built by `scripts/kb/build_manifest.py`)
and emits:

- `.claude/dist/cards/<basename>.html` — one self-contained page per
  deliverable-ready card. Body Markdown is rendered via the `markdown`
  library; all interpolated user content is HTML-escaped; ASCII diagrams
  live inside `<pre>`; cross-card links resolve via the typed `edges:`
  frontmatter when present, falling back to `Repo touchpoints:` + the
  `## See Also` section for un-migrated cards.
- `.claude/dist/INDEX.html` — single navigator with three filterable
  views (by-topic, by-node-type, by-chapter), built from `<details>` /
  `<summary>` and anchor links. Zero JavaScript, zero remote URLs.

Auxiliary files (basename starts with `_`, `INDEX.md`, `README.md`) are
skipped, mirroring `build_manifest.py:_is_auxiliary`. By default only
`deliverable-ready: true` cards are emitted; `--include-drafts` surfaces
draft cards with a visible banner.

Dependency: `markdown` 3.10.2 (installed via uv). Otherwise stdlib only.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sqlite3
import sys
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse

import markdown


REPO_ROOT_DEFAULT = Path(__file__).resolve().parents[2]
DIST_DIR = ".claude/dist"
CARDS_SUBDIR = "cards"
MANIFEST_DB = ".claude/kb_manifest.sqlite"

CSS = """\
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: ui-monospace, SFMono-Regular, "Cascadia Code", Menlo, Consolas,
               "DejaVu Sans Mono", monospace;
  font-size: 14px;
  line-height: 1.55;
  color: #1a1a1a;
  background: #fafafa;
}
header.kb-header {
  background: #1a1a2e;
  color: #fafafa;
  padding: 18px 28px;
  border-bottom: 4px solid #f4d35e;
}
header.kb-header h1 { margin: 0 0 4px 0; font-size: 18px; letter-spacing: 0.02em; }
header.kb-header .crumb { font-size: 12px; opacity: 0.75; }
main { max-width: 980px; margin: 0 auto; padding: 24px 28px 80px; }
h1, h2, h3, h4 { line-height: 1.25; }
h1.card-title { font-size: 22px; margin: 0 0 4px 0; }
h2 { font-size: 16px; border-bottom: 1px solid #d9d9d9; padding-bottom: 4px; margin-top: 28px; }
h3 { font-size: 14px; margin-top: 18px; color: #383838; }
.meta-grid {
  display: grid;
  grid-template-columns: max-content 1fr;
  gap: 4px 14px;
  font-size: 12px;
  background: #ffffff;
  border: 1px solid #d9d9d9;
  border-left: 4px solid #f4d35e;
  padding: 10px 14px;
  margin: 12px 0 20px;
  border-radius: 2px;
}
.meta-grid dt { font-weight: 600; color: #444; }
.meta-grid dd { margin: 0; color: #1a1a1a; word-break: break-word; }
.badge {
  display: inline-block;
  font-size: 11px;
  padding: 1px 8px;
  border-radius: 10px;
  background: #f4d35e;
  color: #1a1a2e;
  font-weight: 600;
  letter-spacing: 0.04em;
}
.badge.draft { background: #ee6c4d; color: #fafafa; }
.draft-banner {
  background: #ee6c4d;
  color: #fafafa;
  padding: 8px 14px;
  border-radius: 2px;
  margin: 8px 0 18px;
  font-weight: 600;
}
pre {
  background: #f0f0f0;
  border: 1px solid #d9d9d9;
  padding: 10px 14px;
  overflow-x: auto;
  font-size: 12.5px;
  line-height: 1.35;
  border-radius: 2px;
  /* Lock to the monospace stack and kill ligatures so box-drawing
     characters (┌ ─ ┐ │ └ ┘ ├ ┤ ┬ ┴ ┼) stay column-aligned and the
     ASCII diagrams in card bodies render with the same width as the
     surrounding prose monospace. */
  font-family: ui-monospace, SFMono-Regular, "Cascadia Code", Menlo,
               Consolas, "DejaVu Sans Mono", monospace;
  font-variant-ligatures: none;
  tab-size: 4;
  white-space: pre;
}
pre code {
  /* Reset any nested-code styling so the <pre><code> wrapper inherits
     pre's monospace + alignment without re-introducing borders or
     padding from inline-code defaults. */
  background: transparent;
  border: 0;
  padding: 0;
  font-size: inherit;
  font-family: inherit;
  font-variant-ligatures: none;
  white-space: inherit;
}
code { font-family: inherit; font-variant-ligatures: none; }
sub, sup {
  /* Math sub/sup inside inline <code> — keep them slightly smaller and
     lifted/lowered without distorting line height for prose. */
  font-size: 0.78em;
  line-height: 0;
}
sub { vertical-align: -0.22em; }
sup { vertical-align: 0.45em; }
table { border-collapse: collapse; margin: 12px 0; }
table th, table td { border: 1px solid #c7c7c7; padding: 4px 9px; text-align: left; }
table th { background: #efefef; }
nav.neighbors {
  margin-top: 28px;
  border-top: 1px dashed #c7c7c7;
  padding-top: 14px;
}
nav.neighbors h3 { margin-top: 0; }
nav.neighbors ul { padding-left: 20px; margin: 6px 0; }
nav.neighbors li { margin: 2px 0; }
nav.neighbors .edge-type {
  display: inline-block;
  font-size: 11px;
  background: #1a1a2e;
  color: #fafafa;
  padding: 0 6px;
  border-radius: 8px;
  margin-right: 6px;
  letter-spacing: 0.03em;
}
nav.neighbors .fallback-tag {
  font-size: 11px;
  color: #8a6d00;
  margin-left: 6px;
  font-style: italic;
}
details.view { margin: 12px 0 20px; }
details.view > summary {
  cursor: pointer;
  font-weight: 600;
  font-size: 15px;
  padding: 6px 10px;
  background: #ffffff;
  border: 1px solid #d9d9d9;
  border-left: 4px solid #1a1a2e;
}
details.view[open] > summary { background: #fffbe8; border-left-color: #f4d35e; }
details.group { margin: 6px 0 10px 14px; }
details.group > summary { font-weight: 500; cursor: pointer; padding: 3px 6px; }
details.group ul { padding-left: 24px; margin: 4px 0; }
details.group li { margin: 1px 0; }
a { color: #1f4ea8; text-decoration: none; }
a:hover { text-decoration: underline; }
footer.kb-footer {
  margin-top: 60px;
  padding: 14px 28px;
  font-size: 12px;
  color: #6a6a6a;
  text-align: center;
  border-top: 1px solid #d9d9d9;
}
"""


def _esc(s: str) -> str:
    return html.escape(s or "", quote=True)


class EdgesJsonError(Exception):
    """Raised when `cards.edges` JSON is corrupt; the renderer must abort
    rather than silently dropping edges (Codex round-2 OPTIONAL_IMPROVEMENT
    on `build_html_cards.py:171-180`)."""


def _parse_edges_json(raw: str, card_path: str) -> list[dict]:
    if not raw:
        return []
    try:
        v = json.loads(raw)
    except json.JSONDecodeError as e:
        raise EdgesJsonError(
            f"card `{card_path}` has corrupt `edges` JSON in the manifest: {e}"
        ) from e
    if not isinstance(v, list):
        raise EdgesJsonError(
            f"card `{card_path}` has non-list `edges` JSON in the manifest: {type(v).__name__}"
        )
    return [
        e for e in v
        if isinstance(e, dict) and "type" in e and "target" in e
    ]


# HTML sanitization — guard against `<script>`, `javascript:` URLs, and
# event-handler attributes leaking through `markdown` library output into
# rendered cards. The `markdown` library passes raw HTML through unchanged,
# so without this layer a card body containing `<script>` or
# `<a href="javascript:...">` would execute when the page is opened.
# AC-6 negative tests require HTML escape + zero `<script>`.

_ALLOWED_HTML_TAGS = frozenset({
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

_FORBIDDEN_HTML_TAGS = frozenset({
    "script", "style", "iframe", "object", "embed", "link", "meta",
    "base", "form", "input", "button", "textarea", "select", "option",
    "video", "audio", "source", "track", "canvas", "svg", "math",
    "applet", "frame", "frameset",
})

_ALLOWED_ATTRS_GLOBAL = frozenset({"id", "class", "title"})
_ALLOWED_ATTRS_PER_TAG = {
    "a": frozenset({"href", "id", "class", "title", "rel"}),
    "th": frozenset({"id", "class", "title", "scope", "colspan", "rowspan", "align"}),
    "td": frozenset({"id", "class", "title", "colspan", "rowspan", "align"}),
}

_SAFE_URL_SCHEMES = frozenset({"http", "https", "mailto"})


def _safe_href(value: str) -> Optional[str]:
    """Return the href if safe, otherwise None. Allows fragment / relative /
    absolute-path / `*.html` / explicitly-safe http(s) / mailto URLs;
    rejects `javascript:`, `data:`, `vbscript:`, protocol-relative `//host/x`
    URLs (which would otherwise bypass the scheme check) and any other
    unknown scheme."""
    if value is None:
        return None
    v = value.strip()
    if not v:
        return None
    # Protocol-relative URLs (//host/path) bypass the scheme check entirely;
    # reject them so the no-external-href invariant holds (Codex round-2).
    if v.startswith("//"):
        return None
    if v.startswith("#"):
        return v
    if v.startswith("./") or v.startswith("../"):
        return v
    if v.startswith("/"):
        return v
    parsed = urlparse(v)
    if parsed.scheme == "" and (parsed.path.endswith(".html") or parsed.path == ""):
        return v
    if parsed.scheme.lower() in _SAFE_URL_SCHEMES:
        return v
    return None


class _HtmlSanitizer(HTMLParser):
    """Stdlib allow-list HTML sanitizer. Re-emits only tags in
    `_ALLOWED_HTML_TAGS`, drops attributes outside the per-tag allow set,
    rejects `javascript:` / `data:` / `vbscript:` URLs, and suppresses all
    content nested inside `_FORBIDDEN_HTML_TAGS` (e.g. `<script>...</script>`,
    not just the opening tag).

    The sanitizer is deliberately conservative: an unknown tag is dropped
    silently and its text content is preserved (so card body prose is
    never destroyed by mismatched tag stripping). Forbidden tags suppress
    their entire subtree."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self._out: list[str] = []
        self._suppress_depth = 0

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in _FORBIDDEN_HTML_TAGS:
            self._suppress_depth += 1
            return
        if self._suppress_depth:
            return
        if tag not in _ALLOWED_HTML_TAGS:
            return
        self._out.append(self._format_tag(tag, attrs, self_closing=False))

    def handle_startendtag(self, tag, attrs):
        tag = tag.lower()
        if tag in _FORBIDDEN_HTML_TAGS or self._suppress_depth:
            return
        if tag not in _ALLOWED_HTML_TAGS:
            return
        self._out.append(self._format_tag(tag, attrs, self_closing=True))

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in _FORBIDDEN_HTML_TAGS:
            if self._suppress_depth > 0:
                self._suppress_depth -= 1
            return
        if self._suppress_depth:
            return
        if tag not in _ALLOWED_HTML_TAGS:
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

    def _format_tag(self, tag: str, attrs, self_closing: bool) -> str:
        allowed = _ALLOWED_ATTRS_PER_TAG.get(tag, _ALLOWED_ATTRS_GLOBAL)
        parts = [tag]
        for k, v in attrs:
            k = k.lower()
            if k.startswith("on"):
                continue
            if k in ("formaction", "srcdoc", "style"):
                continue
            if k not in allowed and k not in _ALLOWED_ATTRS_GLOBAL:
                continue
            if k == "href":
                safe = _safe_href(v)
                if safe is None:
                    continue
                v = safe
            parts.append(f'{k}="{html.escape(v or "", quote=True)}"')
        closing = " />" if self_closing else ">"
        return "<" + " ".join(parts) + closing

    def get_output(self) -> str:
        return "".join(self._out)


def _sanitize_html(html_input: str) -> str:
    p = _HtmlSanitizer()
    p.feed(html_input)
    p.close()
    return p.get_output()


_REPO_TOUCHPOINT_LINE_RE = re.compile(r"\.claude/knowledge/[\w./_\-]+\.md")
_SEE_ALSO_LINK_RE = re.compile(r"\[`?([\w./_\-]+\.md)`?\]\(([\w./_\-#]+\.md(?:#[\w-]+)?)\)")
_SEE_ALSO_SECTION_RE = re.compile(
    r"^##\s+See Also\s*$(.*?)(?=^##\s|\Z)", re.MULTILINE | re.DOTALL,
)
_SOURCE_INLINE_RE = re.compile(r"^\s*\*\*Source(?:s)?:\*\*\s*(.+)$", re.MULTILINE)


def _basename_to_href(basename: str) -> str:
    """Map an `.md` basename to its `.html` neighbor href."""
    if basename.endswith(".md"):
        basename = basename[:-3]
    return f"{basename}.html"


def _path_to_href(repo_relative_path: str) -> str:
    """Resolve a `.claude/knowledge/<NN>_<topic>/<basename>.md` link to `<basename>.html`."""
    name = Path(repo_relative_path).name
    if name.endswith(".md"):
        name = name[:-3]
    return f"{name}.html"


def _extract_repo_touchpoints(blob: str) -> list[str]:
    if not blob:
        return []
    return [m for m in _REPO_TOUCHPOINT_LINE_RE.findall(blob)]


def _extract_see_also_links(body: str) -> list[tuple[str, str]]:
    """Return `[(visible_text, basename)]` pairs from the `## See Also` section."""
    out: list[tuple[str, str]] = []
    sec = _SEE_ALSO_SECTION_RE.search(body)
    if not sec:
        return out
    chunk = sec.group(1)
    for m in _SEE_ALSO_LINK_RE.finditer(chunk):
        visible = m.group(1)
        target = m.group(2)
        bare = target.split("#", 1)[0]
        out.append((visible, bare))
    return out


def _split_frontmatter_body(text: str) -> str:
    if not text.startswith("---\n"):
        return text
    end = text.find("\n---\n", 4)
    if end == -1:
        return text
    return text[end + 5:]


# Mathematical-notation post-processing. Inside `<code>...</code>` (but
# not inside `<pre>...</pre>` — those carry ASCII diagrams whose column
# alignment must not be disturbed), rewrite common LaTeX-flavored
# subscript / superscript notation into HTML `<sub>` / `<sup>` tags so
# the browser typesets the expression correctly. The patterns handled:
#
#   `b_0`        → `b<sub>0</sub>`             (single-token subscript)
#   `x_{1i}`     → `x<sub>1i</sub>`            (brace subscript)
#   `X^T`        → `X<sup>T</sup>`             (single-token superscript)
#   `X^{-1}`     → `X<sup>-1</sup>`            (brace superscript)
#   `σ²`         → unchanged (already Unicode)
#
# The `\b\w` anchor ensures identifier names with embedded underscores
# (e.g. `day_count`, `cited_source_paths`) are NOT mistakenly
# subscripted — the regex requires a word boundary BEFORE the single
# base char and a `_` IMMEDIATELY after it, which can't match inside a
# multi-character word.
_PRE_BLOCK_RE = re.compile(r"<pre(?:\s[^>]*)?>.*?</pre>", re.DOTALL)
_CODE_BLOCK_RE = re.compile(r"(<code(?:\s[^>]*)?>)(.*?)(</code>)", re.DOTALL)
_SUB_BRACE_RE = re.compile(r"(\b\w)_\{([^}]+)\}", re.UNICODE)
_SUB_RE = re.compile(r"(\b\w)_(\w+)", re.UNICODE)
_SUP_BRACE_RE = re.compile(r"(\b\w)\^\{([^}]+)\}", re.UNICODE)
_SUP_RE = re.compile(r"(\b\w)\^(\w+)", re.UNICODE)
_PRE_PLACEHOLDER_RE = re.compile(r"\x00PRE(\d+)\x00")


def _mathify_code_content(content: str) -> str:
    # LaTeX-brace forms first so `_{1i}` captures the whole `1i` token
    # before the plain `_\w+` rule could grab just `1`.
    content = _SUB_BRACE_RE.sub(r"\1<sub>\2</sub>", content)
    content = _SUP_BRACE_RE.sub(r"\1<sup>\2</sup>", content)
    content = _SUB_RE.sub(r"\1<sub>\2</sub>", content)
    content = _SUP_RE.sub(r"\1<sup>\2</sup>", content)
    return content


def _mathify_code_blocks(html: str) -> str:
    """Apply `_mathify_code_content` to every inline `<code>...</code>`
    block. `<pre>` blocks (ASCII diagrams) are protected by stash-and-
    restore placeholders so multi-line monospace layout is preserved."""
    pre_blocks: list[str] = []

    def _save_pre(m: "re.Match[str]") -> str:
        pre_blocks.append(m.group(0))
        return f"\x00PRE{len(pre_blocks) - 1}\x00"

    protected = _PRE_BLOCK_RE.sub(_save_pre, html)

    def _sub(m: "re.Match[str]") -> str:
        return m.group(1) + _mathify_code_content(m.group(2)) + m.group(3)

    transformed = _CODE_BLOCK_RE.sub(_sub, protected)

    def _restore(m: "re.Match[str]") -> str:
        return pre_blocks[int(m.group(1))]

    return _PRE_PLACEHOLDER_RE.sub(_restore, transformed)


_MD_HREF_RE = re.compile(r'href="([^"]+)"')


def _rewrite_md_links_to_html(rendered_html: str) -> str:
    """Inside the rendered body, rewrite `<a href="foo.md#bar">` to
    `<a href="foo.html#bar">` so neighbor links resolve in the dist tree.
    Only basename portions are kept; full repo-relative paths collapse to
    the card's basename since every card renders flat under `dist/cards/`.

    Remote URLs (http://, https://, mailto:) are left untouched. Query
    strings and fragment identifiers are preserved."""
    def _sub(m: "re.Match[str]") -> str:
        original = m.group(1)
        parsed = urlparse(original)
        # Leave remote / non-relative URLs untouched.
        if parsed.scheme in ("http", "https", "mailto"):
            return m.group(0)
        path = parsed.path
        if not path.endswith(".md"):
            return m.group(0)
        basename = Path(path).name[:-len(".md")] + ".html"
        rebuilt = basename
        if parsed.query:
            rebuilt += "?" + parsed.query
        if parsed.fragment:
            rebuilt += "#" + parsed.fragment
        return f'href="{rebuilt}"'
    return _MD_HREF_RE.sub(_sub, rendered_html)


def _render_markdown(body: str) -> str:
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "attr_list", "sane_lists", "toc"],
        output_format="html5",
    )
    rendered = md.convert(body)
    # Order matters: (1) typeset inline math inside `<code>` blocks so
    # `b_0` / `x_{1i}` / `X^T` become real `<sub>` / `<sup>` tags before
    # the sanitizer sees them; (2) rewrite local `.md` neighbor links
    # to `.html` (the sanitizer's `_safe_href` only accepts `.html` paths
    # in the no-scheme-no-prefix bucket); (3) sanitize last as the
    # defense-in-depth pass — the sanitizer's allow-list includes
    # `sub` and `sup` so the math tags survive.
    rendered = _mathify_code_blocks(rendered)
    rendered = _rewrite_md_links_to_html(rendered)
    rendered = _sanitize_html(rendered)
    return rendered


def _load_rows(db_path: Path, include_drafts: bool) -> list[dict]:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cur = conn.execute(
        """SELECT path, name, subcorpus, title, line_count,
                  use_when, primary_raw_source, supporting_sources,
                  repo_touchpoints, cfa_relevance, source_stance,
                  los, deliverable_ready, source_sha256,
                  cited_source_paths, headings, node_type, edges
           FROM cards
           WHERE is_index = 0"""
    )
    out: list[dict] = []
    for r in cur:
        ready_raw = (r["deliverable_ready"] or "").strip().lower()
        ready = ready_raw == "true"
        if not ready and not include_drafts:
            continue
        out.append({
            "path": r["path"],
            "name": r["name"],
            "subcorpus": r["subcorpus"],
            "title": r["title"] or r["name"],
            "use_when": r["use_when"] or "",
            "primary_raw_source": r["primary_raw_source"] or "",
            "supporting_sources": r["supporting_sources"] or "",
            "repo_touchpoints": r["repo_touchpoints"] or "",
            "cfa_relevance": r["cfa_relevance"] or "",
            "source_stance": r["source_stance"] or "",
            "los": r["los"] or "",
            "deliverable_ready": ready,
            "cited_source_paths": (r["cited_source_paths"] or "").splitlines(),
            "node_type": (r["node_type"] or "Concept").strip() or "Concept",
            "edges": _parse_edges_json(r["edges"] or "", r["path"]),
        })
    conn.close()
    return out


def _build_neighbor_links(
    row: dict, body: str, basenames: set[str],
) -> tuple[list[dict], bool]:
    """Return `(neighbor_list, is_fallback)` where each neighbor is
    `{type, target_basename, target_href, visible}`."""
    if row["edges"]:
        out = []
        for e in row["edges"]:
            t = e["target"]
            bare = Path(t).name
            if bare.endswith(".md"):
                bare = bare[:-3]
            out.append({
                "type": e["type"],
                "target_basename": bare,
                "target_href": f"{bare}.html",
                "visible": bare,
                "resolved": bare in basenames,
            })
        return out, False

    out: list[dict] = []
    for p in _extract_repo_touchpoints(row["repo_touchpoints"]):
        bare = Path(p).name
        if bare.endswith(".md"):
            bare = bare[:-3]
        out.append({
            "type": "touchpoint",
            "target_basename": bare,
            "target_href": f"{bare}.html",
            "visible": bare,
            "resolved": bare in basenames,
        })
    for visible, target in _extract_see_also_links(body):
        bare = target
        if bare.endswith(".md"):
            bare = bare[:-3]
        bare_clean = bare.split("/")[-1]
        already = any(o["target_basename"] == bare_clean for o in out)
        if already:
            continue
        out.append({
            "type": "see-also",
            "target_basename": bare_clean,
            "target_href": f"{bare_clean}.html",
            "visible": visible,
            "resolved": bare_clean in basenames,
        })
    return out, True


def _build_chapter_buckets(rows: list[dict]) -> dict[str, list[dict]]:
    buckets: dict[str, list[dict]] = defaultdict(list)
    seen_per_bucket: dict[str, set[str]] = defaultdict(set)
    for r in rows:
        unique_sources: list[str] = []
        already = set()
        for p in r["cited_source_paths"]:
            p = p.strip()
            if not p or p in already:
                continue
            already.add(p)
            unique_sources.append(p)
        if not unique_sources:
            unique_sources = ["(no recorded source)"]
        for p in unique_sources:
            if r["name"] in seen_per_bucket[p]:
                continue
            seen_per_bucket[p].add(r["name"])
            buckets[p].append(r)
    return buckets


def _render_card_page(
    row: dict, body_md: str, neighbors: list[dict], fallback: bool,
) -> str:
    body_html = _render_markdown(body_md)
    title = row["title"] or row["name"]
    subcorpus = row["subcorpus"]
    primary = row["primary_raw_source"]
    supporting = row["supporting_sources"]
    use_when = row["use_when"]
    node_type = row["node_type"]
    relevance = row["cfa_relevance"]
    stance = row["source_stance"]
    los = row["los"]
    draft_banner = (
        "<div class=\"draft-banner\">DRAFT — this card is not deliverable-ready.</div>"
        if not row["deliverable_ready"] else ""
    )

    meta_pairs: list[tuple[str, str]] = [
        ("Subcorpus", subcorpus),
        ("Node type", node_type),
    ]
    if use_when:
        meta_pairs.append(("Use when", use_when))
    if primary:
        meta_pairs.append(("Primary raw source", primary))
    if supporting:
        meta_pairs.append(("Supporting sources", supporting))
    if relevance:
        meta_pairs.append(("CFA relevance", relevance))
    if stance:
        meta_pairs.append(("Source stance", stance))
    if los:
        meta_pairs.append(("LOS", los))

    meta_html = "\n".join(
        f"<dt>{_esc(k)}</dt><dd>{_esc(v)}</dd>" for k, v in meta_pairs
    )

    if neighbors:
        items = []
        for n in neighbors:
            edge_badge = (
                f"<span class=\"edge-type\">{_esc(n['type'])}</span>"
                if n["type"] not in ("touchpoint", "see-also")
                else ""
            )
            href = _esc(n["target_href"])
            label = _esc(n["visible"] or n["target_basename"])
            if n["resolved"]:
                items.append(
                    f"<li>{edge_badge}<a href=\"{href}\">{label}</a></li>"
                )
            else:
                items.append(
                    f"<li>{edge_badge}<span title=\"target not in deliverable manifest\">"
                    f"{label}</span> <em>(unresolved)</em></li>"
                )
        fb_tag = (
            "<span class=\"fallback-tag\">"
            "(neighbor links derived from Repo touchpoints + ## See Also; "
            "no typed edges declared)"
            "</span>"
            if fallback else ""
        )
        neighbors_html = (
            f"<nav class=\"neighbors\"><h3>Neighbors {fb_tag}</h3><ul>"
            + "".join(items)
            + "</ul></nav>"
        )
    else:
        neighbors_html = ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{_esc(title)}</title>
<style>{CSS}</style>
</head>
<body>
<header class="kb-header">
<h1>{_esc(title)} <span class="badge">{_esc(node_type)}</span></h1>
<div class="crumb"><a href="../INDEX.html">INDEX</a> &raquo; {_esc(subcorpus)} &raquo; {_esc(row['name'])}</div>
</header>
<main>
{draft_banner}
<dl class="meta-grid">
{meta_html}
</dl>
<article>
{body_html}
</article>
{neighbors_html}
</main>
<footer class="kb-footer">
Rendered from <code>{_esc(row['path'])}</code> via <code>scripts/kb/build_html_cards.py</code>.
</footer>
</body>
</html>
"""


def _render_index(
    rows: list[dict],
    by_topic: dict[str, list[dict]],
    by_node_type: dict[str, list[dict]],
    by_chapter: dict[str, list[dict]],
    n_deliverable: int,
    n_drafts: int,
) -> str:
    def _li(r: dict) -> str:
        href = _esc(f"cards/{r['name']}.html")
        return (
            f"<li><a href=\"{href}\">{_esc(r['title'])}</a> "
            f"<small>[{_esc(r['node_type'])}]</small></li>"
        )

    def _group(title: str, items: list[dict]) -> str:
        items_sorted = sorted(items, key=lambda r: (r["subcorpus"], r["name"]))
        body = "\n".join(_li(r) for r in items_sorted)
        return (
            f"<details class=\"group\"><summary>{_esc(title)} "
            f"<small>({len(items_sorted)} cards)</small></summary>"
            f"<ul>{body}</ul></details>"
        )

    topic_section = "\n".join(
        _group(k, by_topic[k]) for k in sorted(by_topic.keys())
    )
    node_section = "\n".join(
        _group(k, by_node_type[k]) for k in sorted(by_node_type.keys())
    )
    chapter_section = "\n".join(
        _group(k, by_chapter[k]) for k in sorted(by_chapter.keys())
    )

    summary_line = (
        f"{n_deliverable} deliverable-ready cards"
        + (f" + {n_drafts} drafts" if n_drafts else "")
        + f" across {len(by_topic)} subcorpora."
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>CFA Knowledge Base — Typed-Edges Graph INDEX</title>
<style>{CSS}</style>
</head>
<body>
<header class="kb-header">
<h1>CFA Knowledge Base — Typed-Edges Graph</h1>
<div class="crumb">{_esc(summary_line)}</div>
</header>
<main>
<p>
Three filterable views of the knowledge graph. Click a heading to expand.
All links are local; the page contains zero JavaScript and zero remote URLs.
</p>

<details class="view" open>
<summary>By topic (subcorpus)</summary>
{topic_section}
</details>

<details class="view">
<summary>By node type</summary>
{node_section}
</details>

<details class="view">
<summary>By chapter (source PDF / book)</summary>
{chapter_section}
</details>
</main>
<footer class="kb-footer">
Generated by <code>scripts/kb/build_html_cards.py</code>. Manifest:
<code>.claude/kb_manifest.sqlite</code>.
</footer>
</body>
</html>
"""


def _card_body_md(repo_root: Path, card_relpath: str) -> str:
    p = repo_root / card_relpath
    if not p.is_file():
        return ""
    text = p.read_text(encoding="utf-8")
    return _split_frontmatter_body(text)


def build(
    repo_root: Path,
    db_path: Path,
    dist_dir: Path,
    include_drafts: bool,
) -> tuple[int, int, int]:
    rows = _load_rows(db_path, include_drafts)
    basenames = {r["name"] for r in rows}

    cards_dir = dist_dir / CARDS_SUBDIR
    cards_dir.mkdir(parents=True, exist_ok=True)
    for existing in cards_dir.glob("*.html"):
        existing.unlink()

    by_topic: dict[str, list[dict]] = defaultdict(list)
    by_node_type: dict[str, list[dict]] = defaultdict(list)
    n_deliverable = 0
    n_drafts = 0
    for r in rows:
        body_md = _card_body_md(repo_root, r["path"])
        neighbors, fallback = _build_neighbor_links(r, body_md, basenames)
        html_doc = _render_card_page(r, body_md, neighbors, fallback)
        out_path = cards_dir / f"{r['name']}.html"
        out_path.write_text(html_doc, encoding="utf-8")
        by_topic[r["subcorpus"]].append(r)
        by_node_type[r["node_type"]].append(r)
        if r["deliverable_ready"]:
            n_deliverable += 1
        else:
            n_drafts += 1

    by_chapter = _build_chapter_buckets(rows)
    index_html = _render_index(
        rows, by_topic, by_node_type, by_chapter, n_deliverable, n_drafts,
    )
    (dist_dir / "INDEX.html").write_text(index_html, encoding="utf-8")

    return len(rows), n_deliverable, n_drafts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".",
                        help="Repo root (default: cwd).")
    parser.add_argument("--include-drafts", action="store_true",
                        help="Render `deliverable-ready: false` cards too "
                             "(with a visible DRAFT banner).")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    repo_root = Path(args.root).resolve()
    db_path = repo_root / MANIFEST_DB
    if not db_path.is_file():
        print(f"error: manifest not found at {db_path}; run "
              f"scripts/kb/build_manifest.py first", file=sys.stderr)
        return 1
    dist_dir = repo_root / DIST_DIR

    total, n_ready, n_drafts = build(
        repo_root, db_path, dist_dir, include_drafts=args.include_drafts,
    )
    if not args.quiet:
        print(f"build_html_cards: rendered {total} cards "
              f"({n_ready} deliverable-ready"
              + (f" + {n_drafts} drafts" if n_drafts else "")
              + f") → {dist_dir}")
        print(f"  INDEX: {dist_dir / 'INDEX.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
