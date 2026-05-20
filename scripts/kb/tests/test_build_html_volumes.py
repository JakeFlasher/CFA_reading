"""Tests for ``scripts/kb/build_html_volumes.py`` and
``scripts/kb/_volume_resolver.py``.

Coverage:
- Resolver success + each documented failure mode
- Card-body sanitizer pass-through (raw <script> stripped during card
  sanitization; builder-generated <details>/<summary> preserved in the
  final composite because the composite is NOT re-sanitized)
- ``_safe_href_volume`` allow-list (rejects http/https/mailto/data/JS/
  protocol-relative; accepts fragments, relative .html, ../dist/cards/x.html)
- Cross-subcorpus backing-card link in the volume draft → renders as
  relative ``../dist/cards/<basename>.html`` and appears in the manifest
  cross-references appendix
- ``--no-cross-subcorpus`` suppression
- Post-render invariant scanner catches synthesized ``onclick=`` injection
- Deterministic double build → byte-identical SHA256s
- Anchor namespacing collision: two cards' ``#definition`` anchors must
  produce distinct prefixed IDs
- End-to-end clean build against live CB repo passes

Run from repo root:

    python3 scripts/kb/tests/test_build_html_volumes.py
"""

from __future__ import annotations

import hashlib
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
BUILDER = REPO_ROOT / "scripts" / "kb" / "build_html_volumes.py"
RESOLVER = REPO_ROOT / "scripts" / "kb" / "_volume_resolver.py"
CB_VOLUME = REPO_ROOT / "volumes" / "cb-volume-draft.md"
CB_OVERVIEW = REPO_ROOT / ".claude" / "knowledge" / \
    "08_convertible_bonds" / "_chapter_overviews.md"


def _python_with_markdown() -> str:
    """Return a Python interpreter that has the `markdown` library
    installed. Prefer ``sys.executable`` but fall back to ``/usr/bin/python3``
    when called from a pytest environment that lacks the library."""
    candidates = [sys.executable, "/usr/bin/python3", shutil.which("python3") or ""]
    for candidate in candidates:
        if not candidate or not Path(candidate).exists():
            continue
        try:
            proc = subprocess.run(
                [candidate, "-c", "import markdown"],
                check=False, capture_output=True, text=True, timeout=5,
            )
            if proc.returncode == 0:
                return candidate
        except (OSError, subprocess.TimeoutExpired):
            continue
    return sys.executable  # let the call fail with a clear error


def _import_module(module_path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, module_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


_resolver = _import_module(RESOLVER, "_volume_resolver_for_tests")
_builder = _import_module(BUILDER, "_build_html_volumes_for_tests")


# ------------------------ resolver tests ------------------------


def test_resolver_success() -> None:
    card_path = (
        REPO_ROOT / ".claude" / "knowledge" / "08_convertible_bonds"
        / "cb-bond-anatomy-and-cashflows.md"
    )
    section = _resolver.resolve_card_section(card_path, "intuition")
    assert section.error is None, f"unexpected error: {section.error}"
    assert section.body_md, "expected non-empty body"
    assert section.source_marker_line is not None
    assert section.card_basename == "cb-bond-anatomy-and-cashflows"
    assert section.anchor_slug == "intuition"


def test_resolver_card_file_not_found() -> None:
    card_path = REPO_ROOT / ".claude" / "knowledge" / \
        "08_convertible_bonds" / "cb-does-not-exist.md"
    section = _resolver.resolve_card_section(card_path, "intuition")
    assert section.error == "CARD_FILE_NOT_FOUND", \
        f"expected CARD_FILE_NOT_FOUND, got {section.error}"


def test_resolver_anchor_not_found() -> None:
    card_path = (
        REPO_ROOT / ".claude" / "knowledge" / "08_convertible_bonds"
        / "cb-bond-anatomy-and-cashflows.md"
    )
    section = _resolver.resolve_card_section(card_path, "this-anchor-cannot-exist")
    assert section.error == "ANCHOR_NOT_FOUND", \
        f"expected ANCHOR_NOT_FOUND, got {section.error}"


def test_resolver_section_missing_source_marker() -> None:
    with tempfile.TemporaryDirectory(prefix="resolver-no-src-") as tmp:
        p = Path(tmp) / "fake-card.md"
        p.write_text(
            "# Header\n\n## Intuition\n\nSome prose with no source.\n", encoding="utf-8"
        )
        section = _resolver.resolve_card_section(p, "intuition")
        assert section.error == "SECTION_MISSING_SOURCE_MARKER", \
            f"expected SECTION_MISSING_SOURCE_MARKER, got {section.error}"


# ------------------------ _safe_href_volume tests ------------------------


def test_safe_href_volume_accepts_fragment() -> None:
    assert _builder._safe_href_volume("#abc") == "#abc"


def test_safe_href_volume_accepts_relative_html() -> None:
    assert _builder._safe_href_volume("foo.html#bar") == "foo.html#bar"
    assert _builder._safe_href_volume("./foo.html") == "./foo.html"
    assert _builder._safe_href_volume("../dist/cards/cb-x.html") == "../dist/cards/cb-x.html"


def test_safe_href_volume_rejects_remote() -> None:
    assert _builder._safe_href_volume("https://example.com/x") is None
    assert _builder._safe_href_volume("http://example.com/x") is None
    assert _builder._safe_href_volume("mailto:a@b.c") is None
    assert _builder._safe_href_volume("javascript:alert(1)") is None
    assert _builder._safe_href_volume("data:text/html,<script>") is None
    assert _builder._safe_href_volume("//evil.com/x") is None
    assert _builder._safe_href_volume("/abs/path") is None


def test_safe_href_volume_rejects_non_html() -> None:
    assert _builder._safe_href_volume("foo.txt") is None
    assert _builder._safe_href_volume("foo") is None


# ------------------------ namespacing tests ------------------------


def test_namespace_collision() -> None:
    a = _builder._namespace_section_id("cb-parity-and-conversion-value",
                                       "definition")
    b = _builder._namespace_section_id("cb-bond-floor-investment-value",
                                       "definition")
    assert a != b, "two cards with #definition must produce distinct ids"
    assert a == "cb-parity-and-conversion-value--definition"
    assert b == "cb-bond-floor-investment-value--definition"


# ------------------------ card-body sanitizer tests ------------------------


def test_sanitizer_strips_script() -> None:
    html = '<p>safe</p><script>alert(1)</script><p>more</p>'
    out = _builder._sanitize_card_body(html)
    assert "<script>" not in out.lower()
    assert "alert(1)" not in out
    assert "safe" in out


def test_sanitizer_strips_event_handlers() -> None:
    html = '<a href="#x" onclick="evil()">link</a>'
    out = _builder._sanitize_card_body(html)
    assert "onclick" not in out.lower()


def test_sanitizer_strips_details_from_card_body() -> None:
    """Builder-generated <details> survive; raw <details> in card BODY
    is stripped because details/summary are not in the card-body allow list."""
    html = '<details><summary>x</summary><p>body</p></details>'
    out = _builder._sanitize_card_body(html)
    assert "<details" not in out.lower()
    assert "<summary" not in out.lower()


def test_safe_href_volume_filters_links_in_sanitized_body() -> None:
    html = '<a href="https://evil.com/x">bad</a><a href="#good">ok</a>'
    out = _builder._sanitize_card_body(html)
    assert "evil.com" not in out
    assert "#good" in out


# ------------------------ post-render invariant scanner ------------------------


def test_post_render_scan_detects_event_handler() -> None:
    bad = '<html><body><div onclick="x()">foo</div></body></html>'
    hits = _builder.post_render_scan(bad)
    assert "EVENT_HANDLER_ATTR" in hits, f"expected hit, got {hits}"


def test_post_render_scan_detects_script() -> None:
    bad = '<html><body><script>alert(1)</script></body></html>'
    hits = _builder.post_render_scan(bad)
    assert "SCRIPT_TAG" in hits


def test_post_render_scan_clean() -> None:
    good = '<html><body><div><p>clean prose</p></div></body></html>'
    hits = _builder.post_render_scan(good)
    assert not hits, f"expected no hits, got {hits}"


def test_post_render_scan_detects_duplicate_ids() -> None:
    bad = '<div id="x">a</div><div id="x">b</div>'
    hits = _builder.post_render_scan(bad)
    assert any(h.startswith("DUPLICATE_ID") for h in hits), \
        f"expected DUPLICATE_ID hit, got {hits}"


# ------------------------ end-to-end builder tests ------------------------


def test_clean_cb_build_passes() -> None:
    """The live CB volume + chapter overview should build cleanly."""
    with tempfile.TemporaryDirectory(prefix="builder-clean-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, (
            f"expected exit 0, got {proc.returncode}\n"
            f"stdout:\n{proc.stdout}\nstderr:\n{proc.stderr}"
        )
        out_html = Path(out_dir) / "cb-book.html"
        out_json = Path(out_dir) / "volume_manifest.json"
        assert out_html.exists()
        assert out_json.exists()
        text = out_html.read_text(encoding="utf-8")
        assert "<script" not in text.lower()
        assert "javascript:" not in text.lower()
        # Builder-generated <details> survive (composite NOT re-sanitized)
        assert "<details" in text.lower()


def test_deterministic_double_build() -> None:
    """Two consecutive builds from unchanged sources → byte-identical."""
    with tempfile.TemporaryDirectory(prefix="builder-det-") as out_dir:
        def _build_once():
            subprocess.run(
                [_python_with_markdown(), str(BUILDER),
                 "--volume", str(CB_VOLUME),
                 "--subcorpus", "08_convertible_bonds",
                 "--out-dir", out_dir,
                 "--strict",
                 "--root", str(REPO_ROOT)],
                check=True, capture_output=True, text=True,
            )
            html_sha = hashlib.sha256(
                (Path(out_dir) / "cb-book.html").read_bytes()
            ).hexdigest()
            json_sha = hashlib.sha256(
                (Path(out_dir) / "volume_manifest.json").read_bytes()
            ).hexdigest()
            return html_sha, json_sha

        s1 = _build_once()
        s2 = _build_once()
        assert s1 == s2, f"non-deterministic: {s1} vs {s2}"


def test_subcorpus_validation() -> None:
    """Bare-number --subcorpus is rejected."""
    proc = subprocess.run(
        [_python_with_markdown(), str(BUILDER),
         "--volume", str(CB_VOLUME),
         "--subcorpus", "08",  # bare numeric — rejected
         "--out-dir", "/tmp/discard-volumes-test-fail",
         "--root", str(REPO_ROOT)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode == 2, (
        f"expected exit 2 for bare subcorpus, got {proc.returncode}\n"
        f"stderr: {proc.stderr}"
    )


def test_multi_page_emits_deferral_warning() -> None:
    """--multi-page flag is accepted but emits a deferral warning."""
    with tempfile.TemporaryDirectory(prefix="builder-mp-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--multi-page",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0
        assert "deferred" in proc.stderr.lower()


def test_no_cross_subcorpus_omits_appendix_section() -> None:
    """AC-13/AC-20: --no-cross-subcorpus must OMIT the appendix section
    entirely (not just leave a suppression note). Inline external links
    must be replaced with [external: basename] text markers."""
    with tempfile.TemporaryDirectory(prefix="builder-ncs-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--no-cross-subcorpus",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0
        html = (Path(out_dir) / "cb-book.html").read_text(encoding="utf-8")
        assert 'id="cross-subcorpus-references"' not in html, (
            "--no-cross-subcorpus must omit the appendix section entirely "
            "(AC-13/AC-20)"
        )


def test_all_24_dependency_order_cards_inlined() -> None:
    """AC-12 / Codex Gap 1: every card in _dependency_order.md must have
    at least one namespaced inlined section id in the rendered book."""
    import re as _re
    with tempfile.TemporaryDirectory(prefix="builder-coverage-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        html = (Path(out_dir) / "cb-book.html").read_text(encoding="utf-8")
        # Parse dep-order for the 24 deliverable basenames
        dep_text = (
            REPO_ROOT / ".claude" / "knowledge" / "08_convertible_bonds"
            / "_dependency_order.md"
        ).read_text(encoding="utf-8")
        dep_cards = sorted(set(_re.findall(r"`(cb-[a-z0-9-]+)\.md`", dep_text)))
        assert len(dep_cards) >= 20, f"unexpected dep card count: {len(dep_cards)}"
        # Each card must appear as a namespaced id in the rendered HTML
        ids = set(_re.findall(r'\sid="([^"]+)"', html))
        missing = []
        for card in dep_cards:
            if not any(i.startswith(card + "--") for i in ids):
                missing.append(card)
        assert not missing, (
            f"{len(missing)} dependency-order cards missing inlined ids: {missing}"
        )


def test_post_render_scanner_detects_unresolved_fragments() -> None:
    """Codex Gap 2: scanner must reject any href='#x' whose target id is
    not emitted somewhere in the document."""
    bad = '<div id="present"><a href="#missing">bad</a><a href="#present">ok</a></div>'
    hits = _builder.post_render_scan(bad)
    assert any("UNRESOLVED_FRAGMENT" in h or "MISSING" in h for h in hits), (
        f"expected unresolved-fragment diagnostic, got {hits}"
    )


def test_strict_build_has_no_unresolved_fragments() -> None:
    """Codex Gap 2: the live strict build of cb-book.html must have zero
    unresolved fragment hrefs."""
    import re as _re
    with tempfile.TemporaryDirectory(prefix="builder-frag-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        html = (Path(out_dir) / "cb-book.html").read_text(encoding="utf-8")
        ids = set(_re.findall(r'\sid="([^"]+)"', html))
        frag_hrefs = [
            m for m in _re.findall(r'href="#([^"]+)"', html) if m
        ]
        unresolved = [f for f in frag_hrefs if f not in ids]
        assert not unresolved, (
            f"{len(unresolved)} unresolved fragment hrefs in cb-book.html: "
            f"{sorted(set(unresolved))[:10]}"
        )


def test_cross_subcorpus_extracted_from_metadata() -> None:
    """Codex Gap 3: cb-greeks-delta-gamma-vega touchpoints include 07 cards;
    the manifest cross_references must list them."""
    import json as _json
    with tempfile.TemporaryDirectory(prefix="builder-xref-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        manifest = _json.loads(
            (Path(out_dir) / "volume_manifest.json").read_text(encoding="utf-8")
        )
        xrefs = manifest.get("cross_references", [])
        assert xrefs, (
            "cross_references must be non-empty; CB cards reference "
            "07_derivatives and 06_fixed_income cards"
        )
        # Confirm at least one 07_derivatives target
        target_subcs = {x.get("target_subcorpus", "") for x in xrefs}
        assert any("07_derivatives" in s for s in target_subcs), (
            f"expected 07_derivatives target in cross_references, got: {target_subcs}"
        )
        # Sort order: lexicographic by (from_chapter, from_section, target_basename)
        sorted_xrefs = sorted(
            xrefs,
            key=lambda r: (r.get("from_chapter", 0),
                           r.get("from_section", ""),
                           r.get("target_basename", "")),
        )
        assert xrefs == sorted_xrefs, "cross_references must be sorted deterministically"


def test_math_post_processor_inline_code_rewritten() -> None:
    """AC-9 / Codex Gap 5: inline `<code>σ^2</code>` must become
    `<code>σ<sup>2</sup></code>` after math post-processing."""
    html_in = "<p>The variance is <code>σ^2</code> and time is <code>X_t</code>.</p>"
    out = _builder._mathify_code_blocks_volume(html_in)
    assert "<sup>2</sup>" in out, f"expected <sup>2</sup> in output:\n{out}"
    assert "<sub>t</sub>" in out, f"expected <sub>t</sub> in output:\n{out}"


def test_math_post_processor_pre_blocks_protected() -> None:
    """AC-8 / AC-9: `<pre>` blocks must be exempt from math post-processing
    (ASCII alignment must not be disturbed)."""
    html_in = "<pre>raw  σ^2  ASCII\nX_t   layout</pre>"
    out = _builder._mathify_code_blocks_volume(html_in)
    assert "σ^2" in out, f"<pre> content must be preserved verbatim:\n{out}"
    assert "X_t" in out, f"<pre> content must be preserved verbatim:\n{out}"
    assert "<sup>" not in out, f"<pre> must not contain math substitution:\n{out}"
    assert "<sub>" not in out, f"<pre> must not contain math substitution:\n{out}"


def test_variant_label_backing_link_parsed() -> None:
    """Codex Gap 1: anchored card links with non-'Backing card' labels
    must be detected by the generalized link parser."""
    sample_md = (
        "Some prose with a "
        "[Backing card on parity](../.claude/knowledge/08_convertible_bonds/"
        "cb-parity-and-conversion-value.md#definition) "
        "and [the Greeks card](../.claude/knowledge/08_convertible_bonds/"
        "cb-greeks-delta-gamma-vega.md#mathematical-reasoning) here."
    )
    links = _builder._extract_anchored_card_links(sample_md)
    assert len(links) == 2, f"expected 2 links, found {len(links)}: {links}"
    basenames = {ln[1] for ln in links}
    assert "cb-parity-and-conversion-value" in basenames
    assert "cb-greeks-delta-gamma-vega" in basenames


# ------------------------ Round 3 (Codex Round-2 directive) tests ------------------------


def test_all_six_diagram_primitives_rendered_in_pre_blocks() -> None:
    """AC-8 / Codex Round-2 Gap 1: each of the 6 canonical primitives must
    appear inside at least one <pre> block in the rendered cb-book.html."""
    import re as _re
    primitives = [
        "call-payoff", "put-payoff", "parity-and-floor",
        "conversion-decision", "cb-cashflow-ladder", "cb-t-account",
    ]
    with tempfile.TemporaryDirectory(prefix="builder-prim-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        html = (Path(out_dir) / "cb-book.html").read_text(encoding="utf-8")
        pre_blocks = _re.findall(r"<pre[^>]*>(.*?)</pre>", html, _re.DOTALL)
        pre_text = "\n".join(pre_blocks)
        missing = [p for p in primitives if p not in pre_text]
        assert not missing, f"primitives missing from rendered <pre> blocks: {missing}"


def test_cross_subcorpus_missing_manifest_target_fails_strict(tmp_path) -> None:
    """AC-13 / Codex Round-2 Gap 2: a cross-subcorpus touchpoint to a card
    NOT in the manifest must warn AND fail under --strict."""
    # Make a synthetic card with a frontmatter touchpoint to a fake target
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist*", "kb_manifest*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    _shutil.copy(REPO_ROOT / ".claude" / "kb_manifest.sqlite",
                 sandbox / ".claude" / "kb_manifest.sqlite")
    # Inject a non-existent touchpoint into cb-greeks-delta-gamma-vega.md
    target_card = sandbox / ".claude" / "knowledge" / \
        "08_convertible_bonds" / "cb-greeks-delta-gamma-vega.md"
    text = target_card.read_text(encoding="utf-8")
    text = text.replace(
        ".claude/knowledge/07_derivatives_and_volatility/deriv-greeks-overview.md",
        ".claude/knowledge/07_derivatives_and_volatility/deriv-does-not-exist.md",
        1,
    )
    target_card.write_text(text, encoding="utf-8")
    proc = subprocess.run(
        [_python_with_markdown(), str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(sandbox / "volumes" / "cb-volume-draft.md"),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes"),
         "--strict",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode != 0, (
        "expected non-zero exit under --strict when cross-subcorpus target "
        "is not in manifest"
    )
    assert "CROSS_TARGET_NOT_IN_MANIFEST" in (proc.stdout + proc.stderr) or \
           "deriv-does-not-exist" in (proc.stdout + proc.stderr), (
        f"expected CROSS_TARGET_NOT_IN_MANIFEST diagnostic; got:\n"
        f"stdout: {proc.stdout}\nstderr: {proc.stderr}"
    )


def test_safe_href_volume_rejects_path_traversal() -> None:
    """AC-7 / Codex Round-2 Gap 3: _safe_href_volume must reject
    relative paths that escape the volume's dist subtree."""
    assert _builder._safe_href_volume("../other.html") is None, (
        "must reject ../other.html (escapes dist_volumes/)"
    )
    assert _builder._safe_href_volume("../../outside.html") is None, (
        "must reject ../../outside.html"
    )
    assert _builder._safe_href_volume("subdir/x.html") is None, (
        "must reject nested-subdir paths"
    )
    assert _builder._safe_href_volume("..\\windows\\path.html") is None, (
        "must reject backslash-normalized traversal"
    )
    # Canonical cross-subcorpus form is OK
    assert _builder._safe_href_volume("../dist/cards/cb-x.html") == "../dist/cards/cb-x.html"
    # Same-directory form is OK
    assert _builder._safe_href_volume("x.html") == "x.html"
    assert _builder._safe_href_volume("./x.html") == "./x.html"
    # Fragment is OK
    assert _builder._safe_href_volume("#abc") == "#abc"


def test_safe_href_volume_rejects_evil_traversal_dist_cards() -> None:
    """Codex Round-19 [P2] (build_html_volumes.py:130): Rounds 17/18
    widened _CANONICAL_CROSS_SUBC_HREF_RE to accommodate the builder's
    os.path.relpath() output for non-default --out-dir. But
    _safe_href_volume is also called by the card-body sanitizer
    (_HtmlSanitizer._format_tag), so the widening accidentally
    relaxed safety for untrusted authored card content. A crafted
    href like `../../evil/dist/cards/pwn.html` passed the widened
    regex even though it points OUTSIDE the legitimate
    `.claude/dist/cards/` tree.

    The fix splits the validator: `_safe_href_volume` (used by the
    card-body sanitizer) restores the original strict
    `^\\.\\./dist/cards/[\\w.-]+\\.html$` regex; a new
    `_safe_href_volume_builder` (used only by the builder-emitted
    cross-subc sites) carries the Round-18 widened form for trusted
    relpaths."""
    # Evil traversal: arbitrary `evil/` segment before dist/cards/ is
    # NOT the canonical card path. Card-body validator must reject.
    assert _builder._safe_href_volume(
        "../../evil/dist/cards/pwn.html"
    ) is None, (
        "must reject ../../evil/dist/cards/pwn.html (arbitrary "
        "traversal-shaped path that pretends to be a card href)"
    )
    # Deeper version with multiple intermediate segments.
    assert _builder._safe_href_volume(
        "../../../../etc/dist/cards/passwd.html"
    ) is None, (
        "must reject deeply-nested traversal-shaped card path"
    )
    # The .claude/ prefix form was also widened in Round 17 and
    # similarly leaked to the card-body path. Reject in card-body
    # context (the canonical card-body form is just `../dist/cards/`
    # without the `.claude/` prefix — that prefix appears only in
    # builder-computed relpaths for non-default --out-dir).
    assert _builder._safe_href_volume(
        "../../.claude/dist/cards/cb-x.html"
    ) is None, (
        "card-body validator must reject the `.claude/` prefix form "
        "(builder paths use _safe_href_volume_builder; card-body "
        "authored hrefs should stay in the canonical ../dist/cards/ "
        "form)"
    )
    # The canonical pre-Round-17 strict form continues to be accepted.
    assert _builder._safe_href_volume(
        "../dist/cards/cb-x.html"
    ) == "../dist/cards/cb-x.html"


def test_safe_href_volume_builder_accepts_relpath_forms() -> None:
    """Codex Round-19 [P2]: the new `_safe_href_volume_builder`
    function carries the Round-17/18 widened regex for builder-
    constructed relpaths (where the builder vouches for the path
    via os.path.relpath). Used ONLY at builder cross-subc emission
    sites — never at the card-body sanitizer."""
    # Default --out-dir: 1 hop, no prefix.
    assert _builder._safe_href_volume_builder(
        "../dist/cards/cb-x.html"
    ) == "../dist/cards/cb-x.html"
    # Custom --out-dir inside sandbox: N hops + .claude/ prefix.
    assert _builder._safe_href_volume_builder(
        "../../../.claude/dist/cards/cb-x.html"
    ) == "../../../.claude/dist/cards/cb-x.html"
    # Out-of-repo --out-dir: N hops + intermediate segments + .claude/.
    assert _builder._safe_href_volume_builder(
        "../../home/user/repo/.claude/dist/cards/cb-x.html"
    ) == "../../home/user/repo/.claude/dist/cards/cb-x.html"
    # Fragments preserved through both validators.
    assert _builder._safe_href_volume_builder(
        "../dist/cards/cb-x.html#mathematical-reasoning"
    ) == "../dist/cards/cb-x.html#mathematical-reasoning"
    # Still rejects schemes/netloc/query (shared urlsplit gate).
    assert _builder._safe_href_volume_builder(
        "https://evil.com/dist/cards/x.html"
    ) is None
    assert _builder._safe_href_volume_builder(
        "../dist/cards/x.html?evil=../../etc"
    ) is None


def test_safe_href_volume_rejects_query_string_escapes() -> None:
    """AC-7 / Codex Round-3 final gap: _safe_href_volume must reject
    any href with a non-empty query string. Query payloads can carry
    escape sequences that bypass the path validation (the path part
    looks safe but the query carries the actual escape)."""
    assert _builder._safe_href_volume("x.html?next=../../outside.html") is None, (
        "query payload with path traversal must be rejected"
    )
    assert _builder._safe_href_volume("./x.html?next=https://example.com") is None, (
        "query payload pointing to a remote URL must be rejected"
    )
    assert _builder._safe_href_volume("../dist/cards/foo.html?x=../../outside") is None, (
        "canonical cross-subc path with query escape must be rejected"
    )
    assert _builder._safe_href_volume("../dist/cards/foo.html?next=https://example.com") is None, (
        "canonical cross-subc path with remote-URL query payload must be rejected"
    )


def test_direct_cross_subcorpus_backing_link_missing_manifest_fails_strict(tmp_path) -> None:
    """Codex Round-4 [P2] #1 (build_html_volumes.py:1133-1142): direct
    cross-subcorpus backing-card links in the volume draft must be
    validated against the manifest the same way frontmatter touchpoints
    are. A typo'd link to a nonexistent target must fail --strict."""
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist", "dist_*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    _shutil.copy(REPO_ROOT / ".claude" / "kb_manifest.sqlite",
                 sandbox / ".claude" / "kb_manifest.sqlite")
    # Inject a direct cross-subcorpus backing-card link pointing to a
    # NONEXISTENT card in 07_derivatives_and_volatility.
    vol = sandbox / "volumes" / "cb-volume-draft.md"
    text = vol.read_text(encoding="utf-8")
    # Insert the bad link inside section 1.1 (the first H3 block after Ch 1).
    bad_link = (
        "[Backing card](../.claude/knowledge/07_derivatives_and_volatility/"
        "deriv-does-not-exist.md#definition).\n"
    )
    text = text.replace(
        "### 1.1 What a Convertible Is at Issuance\n",
        "### 1.1 What a Convertible Is at Issuance\n" + bad_link,
        1,
    )
    vol.write_text(text, encoding="utf-8")
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(vol),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes"),
         "--strict",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode != 0, (
        "expected non-zero exit under --strict when a direct cross-subc "
        "backing-card link targets a card not in the manifest; "
        f"got exit={proc.returncode}\nstderr:\n{proc.stderr}"
    )
    assert "CROSS_TARGET_NOT_IN_MANIFEST" in (proc.stdout + proc.stderr), (
        f"expected CROSS_TARGET_NOT_IN_MANIFEST diagnostic; got:\n"
        f"stdout: {proc.stdout}\nstderr: {proc.stderr}"
    )


def test_cross_subcorpus_missing_rendered_html_warns_but_emits_link(tmp_path) -> None:
    """AC-19.2 / Codex Round-3 final gap: when the manifest target
    exists but `.claude/dist/cards/<basename>.html` is NOT built,
    the builder must:
      - log CROSS_TARGET_HTML_MISSING informational warning
      - exit 0 even under --strict (info, not error)
      - still emit the cross-reference in the manifest
      - still emit the relative ../dist/cards/<basename>.html link in
        the rendered appendix."""
    import shutil as _shutil
    import json as _json
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    # Copy enough of the repo to build a self-contained sandbox WITHOUT
    # any .claude/dist/cards directory (which simulates the
    # build_html_cards.py-has-not-run yet scenario).
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist", "dist_*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    _shutil.copy(REPO_ROOT / ".claude" / "kb_manifest.sqlite",
                 sandbox / ".claude" / "kb_manifest.sqlite")
    out_dir = sandbox / ".claude" / "dist_volumes"
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(sandbox / "volumes" / "cb-volume-draft.md"),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(out_dir),
         "--strict",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        f"strict build with missing rendered HTML targets must still "
        f"exit 0 (CROSS_TARGET_HTML_MISSING is informational, not "
        f"strict-fatal); got exit={proc.returncode}\nstderr:\n{proc.stderr}"
    )
    assert "CROSS_TARGET_HTML_MISSING" in proc.stderr, (
        f"expected CROSS_TARGET_HTML_MISSING in stderr; got:\n{proc.stderr}"
    )
    manifest = _json.loads(
        (out_dir / "volume_manifest.json").read_text(encoding="utf-8")
    )
    xrefs = manifest.get("cross_references", [])
    assert xrefs, "manifest must still contain at least one cross_reference row"
    html = (out_dir / "cb-book.html").read_text(encoding="utf-8")
    assert "../dist/cards/" in html, (
        "rendered appendix must still emit the ../dist/cards/<basename>.html "
        "relative link even when the target HTML is not built"
    )


def test_cross_subcorpus_appendix_deduplicated() -> None:
    """AC-20 / Codex Round-2 Gap 5: appendix rows must be unique by
    (from_chapter, from_section, target_subcorpus, target_basename,
    via_card)."""
    import json as _json
    with tempfile.TemporaryDirectory(prefix="builder-dedup-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        manifest = _json.loads(
            (Path(out_dir) / "volume_manifest.json").read_text(encoding="utf-8")
        )
        xrefs = manifest.get("cross_references", [])
        keys = [
            (r["from_chapter"], r["from_section"], r["target_subcorpus"],
             r["target_basename"], r.get("via_card", ""))
            for r in xrefs
        ]
        dupes = [k for k in set(keys) if keys.count(k) > 1]
        assert not dupes, f"duplicate cross_references rows: {dupes}"


def test_variant_label_backing_links_stripped_from_prose() -> None:
    """AC-12 / Codex Round-2 Gap 4: backing-card metadata labels from
    the volume draft (patterns like 'Backing card on X' / lowercase
    'backing card on X') MUST NOT appear as visible text in the
    rendered cb-book.html.

    NOTE: short prose labels like 'Greeks card' that appear in CARD
    BODIES (not the volume draft) are intentionally preserved per
    Codex Round-5 [P2] #1 — stripping them would corrupt the
    surrounding prose (e.g. `(see the )` instead of
    `(see the Greeks card)`). Card-body cross-references render as
    fragment hyperlinks via `_render_card_body_markdown`'s rewriter.
    """
    with tempfile.TemporaryDirectory(prefix="builder-strip-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        html = (Path(out_dir) / "cb-book.html").read_text(encoding="utf-8")
        # Volume-draft metadata patterns must NOT appear as visible
        # text. These are unambiguously metadata (not legitimate prose
        # labels) and are the labels Codex Round-2 Gap-4 targeted.
        bad_phrases = [
            "Backing card on parity",
            "backing card on bond floor",
            "Backing card on Greeks",
            "backing card on credit-spread machinery",
            "backing card on credit-equity decomposition",
        ]
        leaked = [p for p in bad_phrases if p in html]
        assert not leaked, (
            f"backing-card metadata labels leaked into rendered prose: {leaked}"
        )


def test_out_of_scope_aside_renders_markdown_cleanly() -> None:
    """AC-14 (cleanup): the out-of-scope 6.4 aside body must be rendered
    Markdown (no literal '**out-of-scope**' or raw `[link](path)` syntax
    visible as text)."""
    with tempfile.TemporaryDirectory(prefix="builder-oos-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        html = (Path(out_dir) / "cb-book.html").read_text(encoding="utf-8")
        # Find the aside element
        import re as _re
        aside_match = _re.search(
            r'<aside class="out-of-scope"[^>]*>(.*?)</aside>',
            html, _re.DOTALL,
        )
        assert aside_match, "expected <aside class=\"out-of-scope\"> in output"
        aside_body = aside_match.group(1)
        # Raw markdown bold/link syntax should not appear as literal text
        assert "**out-of-scope**" not in aside_body, (
            "literal '**out-of-scope**' markdown syntax visible in aside"
        )
        # No raw link syntax that wasn't converted to HTML
        bad_link = _re.search(r'\[[^\]]+\]\([^)]+\)', aside_body)
        assert bad_link is None, (
            f"raw markdown link syntax visible in aside: {bad_link.group(0)}"
        )


def test_strict_build_fails_on_unresolved_closing_card(tmp_path) -> None:
    """Codex Round-7 [P2] #2 (build_html_volumes.py:1326-1327): the
    closing-card branch must mirror the preface-card handling — strict
    raises, non-strict warns. Previously the closing branch silently
    ignored resolver errors, so a typo'd closing_cards entry exited 0
    under --strict while omitting the closing backing content."""
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist", "dist_*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    _shutil.copy(REPO_ROOT / ".claude" / "kb_manifest.sqlite",
                 sandbox / ".claude" / "kb_manifest.sqlite")
    # Inject a closing_cards entry pointing to a nonexistent CB card.
    overview = sandbox / ".claude" / "knowledge" / \
        "08_convertible_bonds" / "_chapter_overviews.md"
    text = overview.read_text(encoding="utf-8")
    text = text.replace(
        '"closing_cards": ["cb-bond-anatomy-and-cashflows"]',
        '"closing_cards": ["cb-does-not-exist"]',
    )
    overview.write_text(text, encoding="utf-8")
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(sandbox / "volumes" / "cb-volume-draft.md"),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes"),
         "--strict",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode != 0, (
        f"expected non-zero exit under --strict when a closing_cards "
        f"entry points to a nonexistent card; got exit={proc.returncode}\n"
        f"stderr:\n{proc.stderr}"
    )
    assert ("closing card" in (proc.stdout + proc.stderr).lower() or
            "cb-does-not-exist" in (proc.stdout + proc.stderr)), (
        f"expected closing-card resolver error message; got:\n"
        f"stdout: {proc.stdout}\nstderr: {proc.stderr}"
    )


def test_strict_no_cross_subc_passes_with_direct_link(tmp_path) -> None:
    """Codex Round-9 [P2] (build_html_volumes.py:1187-1195): when
    --no-cross-subcorpus is used with a volume section that contains
    a direct cross-subc backing-card link, the manifest membership
    check at the direct-link branch still ran against the empty
    manifest_cards (intentionally empty under --no-cross-subcorpus),
    emitting CROSS_TARGET_NOT_IN_MANIFEST and failing strict. The fix
    handles --no-cross-subcorpus FIRST in the direct-link branch,
    skipping validation and rendering the [external: <basename>]
    suppression marker."""
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist", "dist_*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    _shutil.copy(REPO_ROOT / ".claude" / "kb_manifest.sqlite",
                 sandbox / ".claude" / "kb_manifest.sqlite")
    # Inject a direct cross-subc backing-card link pointing to a
    # nonexistent target so the manifest check would normally fire.
    vol = sandbox / "volumes" / "cb-volume-draft.md"
    text = vol.read_text(encoding="utf-8")
    bad_link = (
        "[Backing card](../.claude/knowledge/07_derivatives_and_volatility/"
        "deriv-does-not-exist.md#definition).\n"
    )
    text = text.replace(
        "### 1.1 What a Convertible Is at Issuance\n",
        "### 1.1 What a Convertible Is at Issuance\n" + bad_link,
        1,
    )
    vol.write_text(text, encoding="utf-8")
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(vol),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes"),
         "--strict",
         "--no-cross-subcorpus",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        f"strict + --no-cross-subcorpus with a direct cross-subc link "
        f"must exit 0 (the suppression flag implies the manifest is not "
        f"needed for that link); got exit={proc.returncode}\n"
        f"stderr:\n{proc.stderr}"
    )
    assert "CROSS_TARGET_NOT_IN_MANIFEST" not in proc.stderr, (
        f"CROSS_TARGET_NOT_IN_MANIFEST must NOT fire under "
        f"--no-cross-subcorpus; got:\n{proc.stderr}"
    )
    html = (sandbox / ".claude" / "dist_volumes" / "cb-book.html").read_text(
        encoding="utf-8"
    )
    assert "[external: deriv-does-not-exist]" in html, (
        f"expected [external: deriv-does-not-exist] suppression marker "
        f"in rendered output"
    )


def test_strict_no_cross_subc_passes_without_manifest(tmp_path) -> None:
    """Codex Round-8 [P2] #1 (build_html_volumes.py:1014-1020): when
    --no-cross-subcorpus is set, the manifest is intentionally not
    needed (all cross-subc emission is suppressed). A strict build
    with --no-cross-subcorpus in a checkout WITHOUT
    .claude/kb_manifest.sqlite must exit 0 (no MANIFEST_UNAVAILABLE
    warning escalates)."""
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    # Omit kb_manifest.sqlite to simulate the not-yet-built state.
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns(
                         "dist", "dist_*", "kb_manifest.*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(sandbox / "volumes" / "cb-volume-draft.md"),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes"),
         "--strict",
         "--no-cross-subcorpus",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        f"strict + --no-cross-subcorpus build must exit 0 even when "
        f".claude/kb_manifest.sqlite is missing (the manifest is only "
        f"needed for cross-subc validation, which is suppressed); "
        f"got exit={proc.returncode}\nstderr:\n{proc.stderr}"
    )
    assert "MANIFEST_UNAVAILABLE" not in proc.stderr, (
        f"MANIFEST_UNAVAILABLE warning must NOT fire under "
        f"--no-cross-subcorpus; got:\n{proc.stderr}"
    )


def test_strict_build_fails_when_manifest_unavailable(tmp_path) -> None:
    """Codex Round-6 [P2] #1 (build_html_volumes.py:1150): when
    .claude/kb_manifest.sqlite is missing or unreadable,
    _load_manifest_card_set returns an empty set that bypasses
    CROSS_TARGET_NOT_IN_MANIFEST validation entirely. Under --strict,
    a typo'd cross-subc link then exits 0 with only the
    CROSS_TARGET_HTML_MISSING info, emitting a broken link. The fix
    distinguishes 'manifest unavailable' (None) from 'valid empty
    manifest' (set()) and fails strict on the former."""
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    # Copy enough of the repo to build, BUT explicitly omit the
    # kb_manifest.sqlite file so the manifest is unavailable.
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns(
                         "dist", "dist_*", "kb_manifest.*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    # Inject a direct cross-subc backing-card link so the manifest
    # validation would actually fire (without it the bug would not
    # manifest under --strict).
    vol = sandbox / "volumes" / "cb-volume-draft.md"
    text = vol.read_text(encoding="utf-8")
    bad_link = (
        "[Backing card](../.claude/knowledge/07_derivatives_and_volatility/"
        "deriv-does-not-exist.md#definition).\n"
    )
    text = text.replace(
        "### 1.1 What a Convertible Is at Issuance\n",
        "### 1.1 What a Convertible Is at Issuance\n" + bad_link,
        1,
    )
    vol.write_text(text, encoding="utf-8")
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(vol),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes"),
         "--strict",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode != 0, (
        f"expected non-zero exit under --strict when manifest is "
        f"unavailable; got exit={proc.returncode}\nstderr:\n{proc.stderr}"
    )
    assert "MANIFEST_UNAVAILABLE" in (proc.stdout + proc.stderr), (
        f"expected MANIFEST_UNAVAILABLE diagnostic; got:\n"
        f"stdout: {proc.stdout}\nstderr: {proc.stderr}"
    )


def test_card_body_prose_around_kb_link_not_corrupted() -> None:
    """Codex Round-5 [P2] #1 (build_html_volumes.py:674): when an
    inlined card body contains a normal prose link to another KB card
    (e.g., `(see the [conversion-mechanics card](path) for details)`),
    the renderer must preserve the surrounding prose. The over-aggressive
    strip in Round 3 removed the entire link including the visible label,
    producing fragments like `(see the \n).` in the output."""
    import re as _re
    with tempfile.TemporaryDirectory(prefix="builder-prose-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        html = (Path(out_dir) / "cb-book.html").read_text(encoding="utf-8")
        # Corruption patterns: a "see the" / "see also" prose lead-in
        # followed by stripped-link wreckage like "\n)." or "\n for"
        # (the label and href are gone, leaving the surrounding
        # parenthesis/punctuation orphaned).
        corruption_patterns = [
            r"\(see the\s*\n\s*\)",
            r"\(see the\s+\n\s+\)",
            r"\(see the\s*\n\s*for ",
            r"\(see also\s*\n\s*\)",
            r"\(see\s*\n\s*\)",
        ]
        leaks = []
        for pat in corruption_patterns:
            m = _re.search(pat, html)
            if m:
                leaks.append((pat, m.group(0)[:80]))
        assert not leaks, (
            f"card-body prose corruption detected (over-aggressive label "
            f"strip removed the link including its visible label): {leaks}"
        )


def test_reused_cards_recorded_in_cards_resolved() -> None:
    """Codex Round-5 [P2] #2 (build_html_volumes.py:1191-1196): the
    explicit chapter→card map allows cross-chapter reuse via
    allow_duplicate_card_coverage=true. Chapters that reuse cards via
    back-references must still record those cards in the manifest's
    per-chapter cards_resolved array (the chapter depends on the card
    even when rendered as a navigational shortcut)."""
    import json as _json
    with tempfile.TemporaryDirectory(prefix="builder-reuse-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        manifest = _json.loads(
            (Path(out_dir) / "volume_manifest.json").read_text(encoding="utf-8")
        )
        chapters_by_n = {c["n"]: c for c in manifest["chapters"]}
        # Per the CB explicit map: cb-credit-vs-equity-decomposition is
        # in Chapter 3 AND Chapter 4 (duplicate coverage). The manifest's
        # Chapter 4 cards_resolved must include it even though the
        # first inlining occurred in Chapter 3.
        ch4 = chapters_by_n.get(4, {}).get("cards_resolved", [])
        assert "cb-credit-vs-equity-decomposition" in ch4, (
            f"Chapter 4 cards_resolved is missing cb-credit-vs-equity-"
            f"decomposition (declared by the explicit map but the "
            f"back-reference branch skipped the accounting). Got: {ch4}"
        )
        # cb-greeks-delta-gamma-vega is in Chapters 3, 4, AND 5.
        ch5 = chapters_by_n.get(5, {}).get("cards_resolved", [])
        assert "cb-greeks-delta-gamma-vega" in ch5, (
            f"Chapter 5 cards_resolved is missing cb-greeks-delta-gamma-vega "
            f"(declared by the explicit map but the back-reference "
            f"branch skipped the accounting). Got: {ch5}"
        )


def test_chapter_cards_resolved_includes_explicit_map_cards() -> None:
    """Codex Round-11 [P2] #1 (build_html_volumes.py:1333-1337): the
    manifest's chapters[].cards_resolved must report the canonical
    chapter→card coverage, which per AC-2 / TRANS-002-EXPLICIT-MAP is
    the explicit map in _chapter_overviews.md. Under the prior
    implementation, cards_resolved only contained cards that were
    inlined via per-section H3 backing-card links — so a card declared
    in the explicit map but lacking a per-section H3 backing link was
    silently omitted from the manifest.

    Concrete case: Chapter 3 declares cb-greeks-delta-gamma-vega in
    _chapter_overviews.md but Chapter 3 of cb-volume-draft.md has no
    per-section [Backing card](.../cb-greeks-delta-gamma-vega.md...)
    link. After the fix, chapters[2].cards_resolved must be the union
    of rendered cards AND the explicit-map cards array."""
    import json as _json
    import re as _re
    with tempfile.TemporaryDirectory(prefix="builder-canon-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        manifest = _json.loads(
            (Path(out_dir) / "volume_manifest.json").read_text(encoding="utf-8")
        )
        # Load the live explicit map to compute the expected superset.
        overview_text = (
            REPO_ROOT / ".claude" / "knowledge" / "08_convertible_bonds"
            / "_chapter_overviews.md"
        ).read_text(encoding="utf-8")
        m = _re.search(
            r"<!--\s*CHAPTER_OVERVIEW_MAP_V1\s*(\{.*?\})\s*-->",
            overview_text, _re.DOTALL,
        )
        assert m is not None, "explicit map block not found"
        explicit_map = _json.loads(m.group(1))
        declared_by_n: dict[int, set[str]] = {
            ch["n"]: set(ch["cards"]) for ch in explicit_map["chapters"]
        }
        chapters_by_n = {c["n"]: c for c in manifest["chapters"]}
        for n, declared in declared_by_n.items():
            resolved = set(chapters_by_n[n]["cards_resolved"])
            missing = declared - resolved
            assert not missing, (
                f"Chapter {n} cards_resolved omits explicit-map cards: "
                f"{sorted(missing)}. Got: {sorted(resolved)}"
            )
        # Specifically: Chapter 3's cb-greeks-delta-gamma-vega case
        # from the Codex finding.
        ch3 = set(chapters_by_n[3]["cards_resolved"])
        assert "cb-greeks-delta-gamma-vega" in ch3, (
            f"Chapter 3 cards_resolved is missing cb-greeks-delta-gamma-"
            f"vega (declared in explicit map but lacks per-section H3 "
            f"backing link in volume draft). Got: {sorted(ch3)}"
        )


def test_backing_link_trailing_punctuation_stripped() -> None:
    """Codex Round-13 [P2] #1 (build_html_volumes.py:1145): the
    `_ANCHORED_CARD_LINK_RE.sub("", body)` strip pattern removes the
    markdown link itself but leaves trailing sentence-end punctuation
    (`.` / `;`) behind. In the live cb-volume-draft.md, most per-section
    backing-card links sit on their own line followed by a sentence-end
    period, so stripping the link leaves a paragraph that ends with a
    standalone `.` (`<p>...\\n.</p>` in the rendered HTML — visible as
    "text. ." to readers).

    The fix uses a separate strip-time regex (`_ANCHORED_CARD_LINK_STRIP_RE`)
    that absorbs an optional trailing single-punctuation char and trailing
    whitespace including the newline. The metadata-extracting regex used
    by `finditer()` (line 452) remains pure so its capture groups stay
    intact.

    This test builds the live CB book and asserts ZERO paragraphs end
    with the `\\n.</p>` (or `\\n;</p>`) artifact shape."""
    import re as _re
    with tempfile.TemporaryDirectory(prefix="builder-strippunct-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        html_text = (Path(out_dir) / "cb-book.html").read_text(encoding="utf-8")
        # Count dangling-punctuation-on-newline artifacts. These shapes
        # arise only when a stripped backing link sat on its own line
        # after a sentence-ending period or semicolon in the source.
        period_artifacts = len(_re.findall(r"\.\n\.\s*</p>", html_text))
        semi_artifacts = len(_re.findall(r";\n\.\s*</p>", html_text))
        # Also catch the multi-link "; <newline> [link]" case where the
        # post-link `;` lands at end of paragraph.
        trailing_semi = len(_re.findall(r";\s*</p>", html_text))
        # Standalone `<p>.</p>` or `<p>and\n.</p>` shapes from the 6.4
        # OOS multi-link sentence (Codex's specific call-out).
        standalone_dot = len(_re.findall(r"<p>\s*\.\s*</p>", html_text))
        all_count = period_artifacts + semi_artifacts + trailing_semi + standalone_dot
        assert all_count == 0, (
            f"backing-link trailing-punctuation artifacts in cb-book.html: "
            f"period-newline-period={period_artifacts}, "
            f"semi-newline-period={semi_artifacts}, "
            f"trailing-semi={trailing_semi}, "
            f"standalone-dot={standalone_dot} "
            f"(total {all_count}; expected 0 after Round-13 fix)"
        )


def test_cross_subc_direct_link_preserves_fragment(tmp_path) -> None:
    """Codex Round-13 [P2] #2 (build_html_volumes.py:1223 + 1432):
    a direct cross-subcorpus backing-card link like
    `[Backing card](.../07_*/deriv-anatomy-and-instrument-types.md
    #mathematical-reasoning)` was rendered as
    `<a href="../dist/cards/deriv-anatomy-and-instrument-types.html">…</a>`
    — the `#mathematical-reasoning` fragment was silently dropped,
    sending the reader to the top of the target card instead of the
    cited section. The same drop occurred in the cross-subc appendix.

    The fix appends `#anchor` to rel_href (validated via the existing
    `_safe_href_volume` which supports fragments). Typoed fragments
    now propagate to output where the user can see them."""
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist_*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    # Inject a direct cross-subc backing-card link to a REAL 07-card
    # that exists in the manifest AND has a rendered HTML. The anchor
    # `#mathematical-reasoning` is a standard card section.
    vol = sandbox / "volumes" / "cb-volume-draft.md"
    text = vol.read_text(encoding="utf-8")
    cross_link = (
        "[Backing card](../.claude/knowledge/07_derivatives_and_volatility/"
        "deriv-anatomy-and-instrument-types.md#mathematical-reasoning).\n"
    )
    text = text.replace(
        "### 1.1 What a Convertible Is at Issuance\n",
        "### 1.1 What a Convertible Is at Issuance\n" + cross_link,
        1,
    )
    vol.write_text(text, encoding="utf-8")
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(vol),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes"),
         "--strict",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        f"strict build with direct cross-subc anchored link must exit 0; "
        f"got exit={proc.returncode}\nstderr:\n{proc.stderr}"
    )
    html_text = (sandbox / ".claude" / "dist_volumes" / "cb-book.html").read_text(
        encoding="utf-8"
    )
    # The inline link must carry the fragment.
    expected_inline = (
        '<a href="../dist/cards/deriv-anatomy-and-instrument-types.html'
        '#mathematical-reasoning">'
    )
    assert expected_inline in html_text, (
        f"expected inline cross-subc link to preserve "
        f"`#mathematical-reasoning` fragment; rendered HTML does not "
        f"contain `{expected_inline}` — fragment was silently dropped"
    )
    # The appendix link must ALSO carry the fragment.
    import re as _re
    appendix_match = _re.search(
        r'<a href="\.\./dist/cards/deriv-anatomy-and-instrument-types\.html'
        r'(#[\w-]+)?">[^<]*deriv-anatomy-and-instrument-types</a>',
        html_text,
    )
    assert appendix_match is not None, (
        "expected appendix entry for deriv-anatomy-and-instrument-types"
    )
    assert appendix_match.group(1) == "#mathematical-reasoning", (
        f"expected appendix link to carry `#mathematical-reasoning` "
        f"fragment; got `{appendix_match.group(1)}`"
    )


def test_cross_subc_dedupe_preserves_distinct_anchors(tmp_path) -> None:
    """Codex Round-14 [P2] (build_html_volumes.py:1430-1442): the
    dedupe tuple `(from_chapter, from_section, target_subcorpus,
    target_basename, via_card)` silently collapses two direct
    cross-subc backing-card links to DIFFERENT anchors on the same
    target card. Both rows share an empty `via_card` (the direct-link
    branch leaves `via_card` unset) and identical first five fields,
    so the second `target_anchor` is lost during dedupe.

    Round 13's fragment-preservation fix made `target_anchor` material
    to the rendered href; Round 14 propagates it to the dedupe key so
    distinct cited sections produce distinct manifest rows AND
    distinct appendix list items. The fix is symmetric with the
    href-renderer change."""
    import json as _json
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist_*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    # Inject TWO direct cross-subc backing-card links to the SAME
    # 07_derivatives card but DIFFERENT anchors. Pre-fix, only one
    # entry survives dedupe.
    vol = sandbox / "volumes" / "cb-volume-draft.md"
    text = vol.read_text(encoding="utf-8")
    cross_links = (
        "[Backing card](../.claude/knowledge/07_derivatives_and_volatility/"
        "deriv-anatomy-and-instrument-types.md#definition).\n"
        "[Backing card](../.claude/knowledge/07_derivatives_and_volatility/"
        "deriv-anatomy-and-instrument-types.md#mathematical-reasoning).\n"
    )
    text = text.replace(
        "### 1.1 What a Convertible Is at Issuance\n",
        "### 1.1 What a Convertible Is at Issuance\n" + cross_links,
        1,
    )
    vol.write_text(text, encoding="utf-8")
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(vol),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes"),
         "--strict",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        f"strict build with two distinct-anchor cross-subc links must "
        f"exit 0; got exit={proc.returncode}\nstderr:\n{proc.stderr}"
    )
    # Manifest must preserve BOTH cross_references rows.
    manifest = _json.loads(
        (sandbox / ".claude" / "dist_volumes" / "volume_manifest.json")
        .read_text(encoding="utf-8")
    )
    deriv_anatomy_rows = [
        r for r in manifest.get("cross_references", [])
        if r["target_basename"] == "deriv-anatomy-and-instrument-types"
        and r["from_chapter"] == 1 and r["from_section"] == "1.1"
    ]
    anchors_seen = sorted(r.get("target_anchor", "") for r in deriv_anatomy_rows)
    assert anchors_seen == ["definition", "mathematical-reasoning"], (
        f"manifest must preserve both distinct anchors for direct "
        f"cross-subc links to the same card; got {anchors_seen} "
        f"(rows: {deriv_anatomy_rows})"
    )
    # Appendix must render BOTH entries (one per anchor).
    html_text = (sandbox / ".claude" / "dist_volumes" / "cb-book.html").read_text(
        encoding="utf-8"
    )
    import re as _re
    appendix_hrefs = _re.findall(
        r'<a href="(\.\./dist/cards/deriv-anatomy-and-instrument-types\.html'
        r'(?:#[\w-]+)?)">[^<]*deriv-anatomy-and-instrument-types</a>',
        html_text,
    )
    # Filter to only those WITH a fragment (i.e., the appendix rows
    # from the direct-link branch; touchpoint rows lack fragments).
    fragment_hrefs = sorted(set(h for h in appendix_hrefs if "#" in h))
    expected = sorted([
        "../dist/cards/deriv-anatomy-and-instrument-types.html#definition",
        "../dist/cards/deriv-anatomy-and-instrument-types.html"
        "#mathematical-reasoning",
    ])
    assert fragment_hrefs == expected, (
        f"appendix must render BOTH distinct-anchor entries; got "
        f"{fragment_hrefs}, expected {expected}"
    )


def test_cross_subc_appendix_links_resolve_under_out_of_repo_out_dir(tmp_path) -> None:
    """Codex Round-18 [P2] (build_html_volumes.py:1569-1576): Round 17
    extended the cross-subc href regex to accept relpaths inside the
    sandbox tree (e.g. `../../../.claude/dist/cards/...`), but for an
    --out-dir OUTSIDE the sandbox tree entirely (e.g. a sibling
    `tmp_path/out_far/` while the sandbox lives at `tmp_path/sandbox/`),
    `os.path.relpath` produces paths with intermediate non-traversal
    segments like `../sandbox/.claude/dist/cards/x.html` that the
    Round-17 regex still rejects.

    `_safe_href_volume` then returns None, the appendix's `or "#"`
    fallback emits `href="#"`, and `_resolve_internal_fragment_hrefs`
    strips the broken-anchor link into a plain <span>. Under --strict
    the build still exits 0 with a silently broken appendix.

    The fix relaxes the regex to accept intermediate segments AND
    replaces the `or "#"` fallback with an explicit warning + plain-
    text rendering, making any future rejection visible in the
    warnings stream and escalated under --strict."""
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist_*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    # Place the output directory OUTSIDE the sandbox tree (sibling
    # under tmp_path). The relpath from out_far to
    # sandbox/.claude/dist/cards/ is `../sandbox/.claude/dist/cards/`
    # — has an intermediate `sandbox/` segment that the Round-17
    # regex does not match.
    out_far = tmp_path / "out_far"
    out_far.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(sandbox / "volumes" / "cb-volume-draft.md"),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(out_far),
         "--strict",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        f"strict build with out-of-repo --out-dir must exit 0; got "
        f"exit={proc.returncode}\nstderr:\n{proc.stderr}"
    )
    html_text = (out_far / "cb-book.html").read_text(encoding="utf-8")
    # The live CB build has frontmatter-derived cross-subc refs to
    # 07_derivatives_and_volatility cards. After the fix, the appendix
    # entries must render as REAL clickable links (not href="#" or
    # stripped <span>). Probe at least one known appendix entry.
    import re as _re
    # Appendix structure: <li>Ch.X §Y → <a href="...">subc/basename</a>
    appendix_anchors = _re.findall(
        r'<li>Ch\.\d+ §\d+\.\d+ → '
        r'<a href="([^"]+)">07_derivatives_and_volatility/'
        r'([\w.-]+)</a>',
        html_text,
    )
    assert appendix_anchors, (
        "expected at least one cross-subc appendix anchor for "
        "07_derivatives_and_volatility cards; the appendix may have "
        "collapsed to <span> text (silent rejection by safe_href)"
    )
    # No appendix anchor should resolve to "#" (the silently-broken
    # placeholder).
    placeholder_hrefs = [h for h, _ in appendix_anchors if h == "#"]
    assert not placeholder_hrefs, (
        f"appendix anchors must not fall back to href=\"#\"; the "
        f"or \"#\" silent fallback was Codex's Round-18 finding. Got "
        f"{len(placeholder_hrefs)} placeholder hrefs out of "
        f"{len(appendix_anchors)} total."
    )
    # Each href should be a real relative path to the sandbox's
    # rendered card location.
    for href, basename in appendix_anchors:
        assert "dist/cards/" in href, (
            f"appendix href `{href}` must contain `dist/cards/` "
            f"segment; got malformed path"
        )
        assert href.endswith(f"{basename}.html"), (
            f"appendix href `{href}` must end with `{basename}.html`; "
            f"got mismatched basename"
        )


def test_cross_card_href_resolves_under_custom_out_dir(tmp_path) -> None:
    """Codex Round-17 [P2] (build_html_volumes.py:1262, ~1465): the
    cross-subcorpus inline link and appendix link both hard-code
    `../dist/cards/<basename>.html` regardless of the --out-dir value.
    Under the default --out-dir = .claude/dist_volumes/, that relpath
    happens to resolve to the real .claude/dist/cards/ tree. But
    under any other --out-dir (e.g. a tmp_path in CI), the href points
    to a nonexistent <out_dir_parent>/dist/cards/... — the rendered
    book has broken cross-subc links.

    The fix plumbs the resolved out_dir into _render_volume() and
    computes rel_href via os.path.relpath against the actual
    .claude/dist/cards/ directory.

    This test injects a direct cross-subc backing-card link, runs the
    builder with --out-dir = tmp_path/custom_out (NOT under .claude),
    and asserts the rendered inline href resolves back to the real
    .claude/dist/cards/<basename>.html (via the appropriate ../../
    prefix), not to a phantom tmp_path/dist/cards/ path."""
    import os as _os
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist_*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    # Inject a direct cross-subc backing-card link so the inline
    # cross-subc emission path runs.
    vol = sandbox / "volumes" / "cb-volume-draft.md"
    text = vol.read_text(encoding="utf-8")
    cross_link = (
        "[Backing card](../.claude/knowledge/07_derivatives_and_volatility/"
        "deriv-anatomy-and-instrument-types.md#mathematical-reasoning).\n"
    )
    text = text.replace(
        "### 1.1 What a Convertible Is at Issuance\n",
        "### 1.1 What a Convertible Is at Issuance\n" + cross_link,
        1,
    )
    vol.write_text(text, encoding="utf-8")
    # Pick a non-default out_dir that is NOT under .claude — when the
    # builder hard-codes ../dist/cards/, the path resolves to
    # sandbox/non/dist/cards/ which doesn't exist; the fix should
    # produce a path resolving to sandbox/.claude/dist/cards/.
    custom_out = sandbox / "non" / "default" / "out"
    custom_out.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(vol),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(custom_out),
         "--strict",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        f"strict build with custom --out-dir must exit 0; got "
        f"exit={proc.returncode}\nstderr:\n{proc.stderr}"
    )
    html_text = (custom_out / "cb-book.html").read_text(encoding="utf-8")
    # Compute the expected relative path from custom_out to the real
    # cards directory in the sandbox.
    real_card = (sandbox / ".claude" / "dist" / "cards"
                 / "deriv-anatomy-and-instrument-types.html")
    expected_rel = _os.path.relpath(real_card, custom_out)
    # The rendered inline link should carry the expected relpath plus
    # the fragment.
    expected_inline = (
        f'<a href="{expected_rel}#mathematical-reasoning">'
    )
    assert expected_inline in html_text, (
        f"expected inline cross-subc href to resolve relative to the "
        f"custom out-dir ({custom_out}); the rendered HTML does not "
        f"contain `{expected_inline}`. The hard-coded `../dist/cards/` "
        f"href is broken for any --out-dir outside `.claude/dist_volumes/`."
    )
    # The appendix link should ALSO use the relpath (the appendix is
    # the second hard-coded site Codex flagged at ~line 1465).
    import re as _re
    appendix_re = _re.compile(
        r'<a href="([^"]*deriv-anatomy-and-instrument-types\.html'
        r'(?:#[\w-]+)?)">[^<]*deriv-anatomy-and-instrument-types</a>',
    )
    appendix_hrefs = appendix_re.findall(html_text)
    # Filter to fragment-bearing href (direct-link appendix row).
    appendix_with_frag = [h for h in appendix_hrefs if "#" in h]
    assert appendix_with_frag, (
        "expected appendix entry with #fragment for the direct cross-subc "
        "link"
    )
    expected_appendix = f"{expected_rel}#mathematical-reasoning"
    assert expected_appendix in appendix_with_frag, (
        f"appendix href must compute relative to custom out-dir; got "
        f"{appendix_with_frag}, expected `{expected_appendix}` present"
    )


def test_explicit_map_card_missing_from_disk_fails_strict(tmp_path) -> None:
    """Codex Round-16 [P2] (build_html_volumes.py:1391-1396): the
    Round-11 union of rendered cards with explicit-map cards must
    NOT include cards that have no .md file on disk. A stale map entry
    or typo (e.g. `cb-does-not-exist`) lets the builder silently
    label a nonexistent card as `cards_resolved`, so the manifest
    lies and --strict still exits 0.

    The fix validates each explicit-map-only delta card has a real
    .md file before unioning into cards_resolved. Missing → warn
    always; --strict → SystemExit with EXPLICIT_MAP_CARD_MISSING_FROM_DISK.
    Rendered cards are not re-validated (they were already inlined,
    so their file is guaranteed to exist by the resolver gate above).

    This test exercises both arms of the fix:
    1. Strict path: must exit non-zero with the documented code.
    2. Non-strict path: must exit 0, emit the warning, and OMIT the
       fake card from cards_resolved."""
    import json as _json
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist_*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    # Mutate the sandbox's _chapter_overviews.md to inject a typo'd
    # card name into Chapter 6 (the smallest chapter — minimal blast
    # radius). The card name `cb-does-not-exist` is deliberately
    # absent from disk.
    overview = (sandbox / ".claude" / "knowledge"
                / "08_convertible_bonds" / "_chapter_overviews.md")
    text = overview.read_text(encoding="utf-8")
    new_text = text.replace(
        '"cb-china-vs-asian-equity-linked-comparative"\n    ]}',
        '"cb-china-vs-asian-equity-linked-comparative",\n      "cb-does-not-exist"\n    ]}',
        1,
    )
    assert new_text != text, "mutator failed to inject fake card"
    overview.write_text(new_text, encoding="utf-8")
    builder_path = sandbox / "scripts" / "kb" / "build_html_volumes.py"

    # --- Arm 1: --strict must fail closed ---
    proc_strict = subprocess.run(
        [_python_with_markdown(), str(builder_path),
         "--volume", str(sandbox / "volumes" / "cb-volume-draft.md"),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes_strict"),
         "--strict",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc_strict.returncode != 0, (
        f"--strict must fail when an explicit-map card is missing "
        f"from disk; got exit=0. stderr:\n{proc_strict.stderr}"
    )
    combined_strict = proc_strict.stdout + proc_strict.stderr
    assert "EXPLICIT_MAP_CARD_MISSING_FROM_DISK" in combined_strict, (
        f"expected EXPLICIT_MAP_CARD_MISSING_FROM_DISK diagnostic in "
        f"strict-mode output; got:\n{combined_strict}"
    )
    assert "cb-does-not-exist" in combined_strict, (
        f"expected the offending basename in the diagnostic; got:\n"
        f"{combined_strict}"
    )

    # --- Arm 2: non-strict must warn and omit the fake card ---
    proc_lax = subprocess.run(
        [_python_with_markdown(), str(builder_path),
         "--volume", str(sandbox / "volumes" / "cb-volume-draft.md"),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes_lax"),
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc_lax.returncode == 0, (
        f"non-strict mode must exit 0 even with missing explicit-map "
        f"card; got exit={proc_lax.returncode}. stderr:\n{proc_lax.stderr}"
    )
    combined_lax = proc_lax.stdout + proc_lax.stderr
    assert "EXPLICIT_MAP_CARD_MISSING_FROM_DISK" in combined_lax, (
        f"non-strict must still emit the warning; got:\n{combined_lax}"
    )
    manifest = _json.loads(
        (sandbox / ".claude" / "dist_volumes_lax" / "volume_manifest.json")
        .read_text(encoding="utf-8")
    )
    ch6 = next(c for c in manifest["chapters"] if c["n"] == 6)
    assert "cb-does-not-exist" not in ch6["cards_resolved"], (
        f"cards_resolved must EXCLUDE the missing-from-disk card; "
        f"got {ch6['cards_resolved']}"
    )


def test_chapter_5_explicit_map_includes_bond_floor() -> None:
    """Codex Round-15 [P2] (_chapter_overviews.md:36-39): §5.3 of
    cb-volume-draft.md cites cb-bond-floor-investment-value, but the
    canonical Chapter 5 cards[] array in _chapter_overviews.md omits
    it. The Round-11 union-with-explicit-map fix makes the manifest
    report 4 cards for Chapter 5 (3 declared + 1 from the §5.3 H3
    backing link); after Round 15's fix the explicit map declares all
    4 directly, eliminating the canonical-vs-derived gap.

    This test pins the post-fix invariant: Chapter 5's cards_resolved
    is a 4-card superset including cb-bond-floor-investment-value."""
    import json as _json
    with tempfile.TemporaryDirectory(prefix="builder-ch5bf-") as out_dir:
        proc = subprocess.run(
            [_python_with_markdown(), str(BUILDER),
             "--volume", str(CB_VOLUME),
             "--subcorpus", "08_convertible_bonds",
             "--out-dir", out_dir,
             "--strict",
             "--root", str(REPO_ROOT)],
            check=False, capture_output=True, text=True,
        )
        assert proc.returncode == 0, f"build failed: {proc.stderr}"
        manifest = _json.loads(
            (Path(out_dir) / "volume_manifest.json").read_text(encoding="utf-8")
        )
        ch5 = next(c for c in manifest["chapters"] if c["n"] == 5)
        assert "cb-bond-floor-investment-value" in ch5["cards_resolved"], (
            f"Chapter 5 cards_resolved must include cb-bond-floor-"
            f"investment-value (cited at §5.3 of the volume draft). "
            f"Got: {sorted(ch5['cards_resolved'])}"
        )
        # The explicit map should now declare it directly too — verify
        # by re-parsing the overview file.
        import re as _re
        overview_text = (
            REPO_ROOT / ".claude" / "knowledge" / "08_convertible_bonds"
            / "_chapter_overviews.md"
        ).read_text(encoding="utf-8")
        m = _re.search(
            r"<!--\s*CHAPTER_OVERVIEW_MAP_V1\s*(\{.*?\})\s*-->",
            overview_text, _re.DOTALL,
        )
        explicit_map = _json.loads(m.group(1))
        ch5_em = next(c for c in explicit_map["chapters"] if c["n"] == 5)
        assert "cb-bond-floor-investment-value" in ch5_em["cards"], (
            f"Chapter 5 explicit-map cards[] must declare cb-bond-floor-"
            f"investment-value (the canonical chapter→card source). "
            f"Got: {ch5_em['cards']}"
        )


def test_no_cross_subcorpus_omits_toc_entry(tmp_path) -> None:
    """Codex Round-14 [P3] (build_html_volumes.py:1090-1093): under
    --no-cross-subcorpus, the appendix section is omitted but the TOC
    entry was added unconditionally. The downstream fragment fixup
    strips the now-dangling href into a plain <span>, leaving
    Contents advertising a suppressed section as static text.

    The fix gates the TOC `<li>` on the same `no_cross_subcorpus`
    condition as the appendix, so both are omitted together."""
    import shutil as _shutil
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    _shutil.copytree(REPO_ROOT / ".claude", sandbox / ".claude",
                     ignore=_shutil.ignore_patterns("dist_*"))
    _shutil.copytree(REPO_ROOT / "volumes", sandbox / "volumes")
    _shutil.copytree(REPO_ROOT / "scripts", sandbox / "scripts")
    proc = subprocess.run(
        [_python_with_markdown(),
         str(sandbox / "scripts" / "kb" / "build_html_volumes.py"),
         "--volume", str(sandbox / "volumes" / "cb-volume-draft.md"),
         "--subcorpus", "08_convertible_bonds",
         "--out-dir", str(sandbox / ".claude" / "dist_volumes"),
         "--strict",
         "--no-cross-subcorpus",
         "--root", str(sandbox)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        f"strict + --no-cross-subcorpus build failed: {proc.stderr}"
    )
    html_text = (sandbox / ".claude" / "dist_volumes" / "cb-book.html").read_text(
        encoding="utf-8"
    )
    # The appendix section is correctly omitted (pre-existing AC-20).
    assert 'id="cross-subcorpus-references"' not in html_text, (
        "appendix section must be omitted under --no-cross-subcorpus"
    )
    # The TOC entry must ALSO be omitted (Round-14 fix).
    assert 'href="#cross-subcorpus-references"' not in html_text, (
        "TOC entry must be omitted under --no-cross-subcorpus "
        "(was orphaned text after fragment fixup pre-fix)"
    )
    # The TOC entry's label text must not appear in the nav block
    # (the static "Cross-Subcorpus References" string would survive
    # the fragment fixup as a plain <span> if the TOC wrapper still
    # emitted the <li>).
    import re as _re
    nav_m = _re.search(r"<nav[^>]*>(.*?)</nav>", html_text, _re.DOTALL)
    assert nav_m is not None, "expected a <nav> block in cb-book.html"
    nav_block = nav_m.group(1)
    assert "Cross-Subcorpus References" not in nav_block, (
        "TOC nav must not contain 'Cross-Subcorpus References' text "
        "under --no-cross-subcorpus"
    )


def test_fra_regression_unchanged_round3() -> None:
    """Belt-and-suspenders: FRA TRANS-001 path remains green after all
    Round-3 changes (no accidental regression in the FRA fixture)."""
    fra = REPO_ROOT / "volumes" / "fra-volume-draft.md"
    if not fra.exists():
        print("[skip] FRA volume not present")
        return
    proc = subprocess.run(
        [_python_with_markdown(), str(REPO_ROOT / "scripts" / "kb" / "lint_cards.py"),
         "--check-document", str(fra), "--strict",
         "--root", str(REPO_ROOT)],
        check=False, capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        f"FRA TRANS-001 regression: exit={proc.returncode}\n"
        f"stdout:{proc.stdout}\nstderr:{proc.stderr}"
    )


# ------------------------ test runner ------------------------


def main() -> int:
    tests = [
        # Resolver
        test_resolver_success,
        test_resolver_card_file_not_found,
        test_resolver_anchor_not_found,
        test_resolver_section_missing_source_marker,
        # _safe_href_volume
        test_safe_href_volume_accepts_fragment,
        test_safe_href_volume_accepts_relative_html,
        test_safe_href_volume_rejects_remote,
        test_safe_href_volume_rejects_non_html,
        # Namespacing
        test_namespace_collision,
        # Card-body sanitizer
        test_sanitizer_strips_script,
        test_sanitizer_strips_event_handlers,
        test_sanitizer_strips_details_from_card_body,
        test_safe_href_volume_filters_links_in_sanitized_body,
        # Post-render scanner
        test_post_render_scan_detects_event_handler,
        test_post_render_scan_detects_script,
        test_post_render_scan_clean,
        test_post_render_scan_detects_duplicate_ids,
        # End-to-end builder
        test_clean_cb_build_passes,
        test_deterministic_double_build,
        test_subcorpus_validation,
        test_multi_page_emits_deferral_warning,
        test_no_cross_subcorpus_omits_appendix_section,
        # Round 2 repair tests (Codex Gaps 1-5)
        test_all_24_dependency_order_cards_inlined,
        test_post_render_scanner_detects_unresolved_fragments,
        test_strict_build_has_no_unresolved_fragments,
        test_cross_subcorpus_extracted_from_metadata,
        test_math_post_processor_inline_code_rewritten,
        test_math_post_processor_pre_blocks_protected,
        test_variant_label_backing_link_parsed,
        # Round 3 repair tests (Codex Round-2 Gaps 1-5 + side issues)
        test_all_six_diagram_primitives_rendered_in_pre_blocks,
        test_safe_href_volume_rejects_path_traversal,
        test_safe_href_volume_rejects_query_string_escapes,
        test_cross_subcorpus_appendix_deduplicated,
        test_variant_label_backing_links_stripped_from_prose,
        test_out_of_scope_aside_renders_markdown_cleanly,
        test_card_body_prose_around_kb_link_not_corrupted,
        test_reused_cards_recorded_in_cards_resolved,
        test_fra_regression_unchanged_round3,
        # Note: test_strict_build_fails_when_manifest_unavailable uses
        # tmp_path so it runs only under pytest, not main()
        # Note: test_cross_subcorpus_missing_manifest_target_fails_strict
        # and test_cross_subcorpus_missing_rendered_html_warns_but_emits_link
        # use tmp_path fixture so they run only under pytest, not main()
    ]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"[pass] {test.__name__}")
        except AssertionError as exc:
            failed += 1
            print(f"[FAIL] {test.__name__}: {exc}")
        except Exception as exc:
            failed += 1
            print(f"[ERROR] {test.__name__}: {exc.__class__.__name__}: {exc}")
    print(f"\n{len(tests) - failed}/{len(tests)} tests passed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
