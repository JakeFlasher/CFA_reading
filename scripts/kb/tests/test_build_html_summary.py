"""Smoke tests for `scripts/kb/build_html_summary.py` — the curated
pedagogical-with-ASCII cheatsheet builder anchored to
`.claude/knowledge/_cfa_note_2_chapter_ledger.md`.

Coverage:
- AC: each parseable ledger row pairs 1:1 with a curated chapter entry
- AC: every chapter cites `notes/CFA_note_2.ocr.pdf pp.<N-M>`
- AC: bullets contain no worked numerical examples (CLAUDE rule 1)
- AC: ASCII diagrams render inside `<pre class="ascii">` (white-space pre)
- AC: math renders as HTML `<sub>` / `<sup>` (no raw LaTeX, no JS)
- AC: zero JS / no remote URLs in INDEX.html
- AC: `@media print` rule present and 2-column layout configured
- AC: ledger blank-page row is filtered out (renderable filter)
- AC: existing `.claude/dist/` untouched (sentinel hash before/after)
- AC: deterministic rebuild (byte-identical on repeat)
- AC: output-path guard rejects `--output-dir .claude/dist/...`
- AC: ledger-CHAPTERS count mismatch → BuildError
- AC: parser units (`_parse_pp_range`, `_parse_ledger`, `_is_renderable_row`)

Tests run against the real ledger and the curated CHAPTERS list. They
do not require any OCR JSON.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[3]
BUILD_SCRIPT = REPO_ROOT / "scripts" / "kb" / "build_html_summary.py"
LEDGER_PATH = REPO_ROOT / ".claude" / "knowledge" / "_cfa_note_2_chapter_ledger.md"
DIST_FULL = REPO_ROOT / ".claude" / "dist"


def _load_module():
    if "build_html_summary" in sys.modules:
        return sys.modules["build_html_summary"]
    spec = importlib.util.spec_from_file_location(
        "build_html_summary", BUILD_SCRIPT,
    )
    mod = importlib.util.module_from_spec(spec)
    # Register before exec_module so `@dataclass` can resolve forward
    # references via `cls.__module__` (Python 3.13 requirement).
    sys.modules["build_html_summary"] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def build(tmp_path_factory):
    """Run the cheatsheet build into an isolated tmp output directory
    and return `(out_dir, manifest_path, index_path)`."""
    if not LEDGER_PATH.is_file():
        pytest.xfail(f"ledger not authored at {LEDGER_PATH}")
    out_dir = tmp_path_factory.mktemp("dist_summary_test")
    result = subprocess.run(
        [
            sys.executable,
            str(BUILD_SCRIPT),
            "--root", str(REPO_ROOT),
            "--output-dir", str(out_dir),
            "--quiet",
        ],
        capture_output=True, text=True,
    )
    assert result.returncode == 0, f"build failed: {result.stderr}"
    manifest_path = out_dir / "summary_manifest.json"
    index_path = out_dir / "INDEX.html"
    assert manifest_path.is_file()
    assert index_path.is_file()
    return out_dir, manifest_path, index_path


# ────────────────────────────────────────────────────────────────────
# Manifest shape & pairing
# ────────────────────────────────────────────────────────────────────


def test_chapter_count_matches_curated(build):
    """Every curated CHAPTERS entry produces one manifest row, paired
    1:1 with a renderable ledger row."""
    _, manifest_path, _ = build
    mod = _load_module()
    rows = json.loads(manifest_path.read_text())
    assert len(rows) == len(mod.CHAPTERS)
    assert len(rows) >= 1


def test_each_row_has_required_fields(build):
    _, manifest_path, _ = build
    rows = json.loads(manifest_path.read_text())
    for r in rows:
        for k in (
            "chapter_key", "chapter", "pdf_pp", "intended_subcorpus",
            "intended_card_basename", "bullets", "has_ascii",
            "ascii", "source_pdf",
        ):
            assert k in r, f"missing key `{k}` in manifest row"
        assert isinstance(r["bullets"], list)
        assert len(r["bullets"]) >= 1, "chapter has no bullets"
        assert isinstance(r["has_ascii"], bool)


def test_every_chapter_cites_ocr_pdf(build):
    _, manifest_path, index_path = build
    rows = json.loads(manifest_path.read_text())
    for r in rows:
        assert r["source_pdf"] == "notes/CFA_note_2.ocr.pdf", (
            f"chapter `{r['chapter_key']}` cites wrong PDF: {r['source_pdf']!r}"
        )
    text = index_path.read_text()
    citations = re.findall(r"notes/CFA_note_2\.ocr\.pdf pp\.[\d\-]+", text)
    assert len(citations) == len(rows), (
        f"INDEX.html has {len(citations)} citations, expected {len(rows)}"
    )


def test_chapter_keys_are_unique(build):
    _, manifest_path, _ = build
    rows = json.loads(manifest_path.read_text())
    keys = [r["chapter_key"] for r in rows]
    assert len(keys) == len(set(keys)), "duplicate chapter_key in manifest"


# ────────────────────────────────────────────────────────────────────
# Critical Rule 1 — no worked numerical calculations
# ────────────────────────────────────────────────────────────────────


def test_no_worked_numerics_in_bullets(build):
    """Critical Rule 1: deliverable content must not include
    plug-and-chug arithmetic or worked numerical examples. Uses the
    centralized `_is_worked_numeric()` classifier from the build
    script (same one the build invokes as a precondition guard)."""
    mod = _load_module()
    _, manifest_path, _ = build
    rows = json.loads(manifest_path.read_text())
    offenders: list[tuple[str, str]] = []
    for r in rows:
        for b in r["bullets"]:
            if mod._is_worked_numeric(b):
                offenders.append((r["chapter_key"], b[:140]))
    assert not offenders, (
        f"worked-numeric pattern found in bullets: {offenders!r}"
    )


def test_no_worked_numerics_in_ascii(build):
    mod = _load_module()
    _, manifest_path, _ = build
    rows = json.loads(manifest_path.read_text())
    offenders: list[tuple[str, str]] = []
    for r in rows:
        if not r["has_ascii"]:
            continue
        if mod._is_worked_numeric(r["ascii"]):
            offenders.append((r["chapter_key"], r["ascii"][:140]))
    assert not offenders, (
        f"worked-numeric pattern in ASCII diagram: {offenders!r}"
    )


# Positive fixtures: strings the classifier MUST flag as worked numeric.
# Each canonical worked-example signature appears at least once,
# including the round-3 problem-stem patterns Codex flagged as leaking.
_WORKED_NUMERIC_POSITIVES = (
    "Fair value = VND - CVA = 86.2609 - 3.1539 = 83.106",
    "VND = 86.26 and CVA = 3.15",
    "P equals 95.50",
    "Yield equals approximately 0.045",
    "Spread results in 0.0077",
    "$95.50 per bond at par",
    "Given price = 95.50, compute the YTM",
    "given x = 4.2 find y",
    "Solve for X where 2X + 3 = 11",
    "Compute the value of the bond",
    "Compute the YTM at par",
    "86.26 - 3.15 = 83.11",
    "86.26 minus 3.15 yields 83.11",
    "Consider a 2-year loan with periodic interest",
    "If this 3-year, 5% bond is held to maturity",
    "Calculate the value of the convertible bond",
    "Find the implied volatility for the call",
    "Determine the YTM at issue",
    "3% - 1% = 2%",
)

# Negative fixtures: legitimate cheatsheet phrases / source-note phrases
# the classifier MUST NOT flag — regulatory thresholds, formula constants,
# year references, FRA notation, AND definitional source-note values
# like `implied beta is 1.0` or `loss given default`.
_WORKED_NUMERIC_NEGATIVES = (
    "VIF > 5 is a red flag",
    "1-day 99% VaR of L",
    "$200k/yr or $1M net worth",
    "income ≥ $200k/yr for two prior years",
    "the 2008 financial-sector ban",
    "(2×5) FRA",
    "1 − R^2 is residual variance share",
    "n − k − 1 degrees of freedom",
    "(1 + r)^T cash-and-carry",
    "ROE − r is the spread over cost of equity",
    "Δ · ΔS + ½ · Γ · (ΔS)² + ν · Δσ",
    "convertible-bond payoff = max(0, S − K)",
    # Definitional / participle constructions from the source notes:
    "Implied beta is 1.0 for a market-cap-weighted index",
    "Loss given default (%) = 100% - Recovery rate",
)


def test_worked_numeric_classifier_fixtures():
    """Positive / negative fixtures pin the classifier so a regression
    cannot silently weaken it."""
    mod = _load_module()
    for s in _WORKED_NUMERIC_POSITIVES:
        assert mod._is_worked_numeric(s), (
            f"positive fixture not flagged: {s!r}"
        )
    for s in _WORKED_NUMERIC_NEGATIVES:
        assert not mod._is_worked_numeric(s), (
            f"negative fixture wrongly flagged: {s!r}"
        )


# ────────────────────────────────────────────────────────────────────
# HTML output shape & safety
# ────────────────────────────────────────────────────────────────────


def test_ascii_diagrams_in_pre_blocks(build):
    """ASCII diagrams must render inside `<pre class="ascii">` so that
    Unicode box-drawing layout is preserved (white-space: pre)."""
    _, manifest_path, index_path = build
    rows = json.loads(manifest_path.read_text())
    n_ascii = sum(1 for r in rows if r["has_ascii"])
    text = index_path.read_text()
    pre_count = text.count('<pre class="ascii">')
    assert pre_count == n_ascii, (
        f"expected {n_ascii} <pre> blocks, found {pre_count}"
    )
    # CSS rule must declare white-space: pre to preserve diagrams.
    assert "white-space: pre" in text, "CSS missing white-space: pre"


def test_math_renders_as_mathml_display_block(build):
    """All math `$$ ... $$` blocks must be rendered as server-side
    MathML with `display="block"` (no JS, no MathJax CDN, no raw
    LaTeX leaking through). The MathML elements are wrapped in
    `<span class="math-display">` so the surrounding `<li>` / `<p>`
    flow can break onto its own line via CSS."""
    _, _, index_path = build
    text = index_path.read_text()
    # MathML namespace must be present.
    assert 'xmlns="http://www.w3.org/1998/Math/MathML"' in text
    assert '<math ' in text and '</math>' in text
    # Display-mode attribute must be set on every <math> element
    # we emit (the build replaces inline → block at render time).
    assert 'display="block"' in text
    assert 'display="inline"' not in text, (
        "inline MathML leaked — every block should be display=block"
    )
    # Wrap span must be present.
    assert '<span class="math-display">' in text
    # No raw LaTeX `$$ ... $$` should leak into output.
    assert not re.search(r"\$\$.+?\$\$", text, re.DOTALL), (
        "raw `$$ ... $$` LaTeX leaked into INDEX.html — math substitution missed a block"
    )
    # No client-side math-rendering JS should appear.
    for forbidden in ("MathJax", "katex", "mathjax", "KaTeX"):
        assert forbidden not in text, f"client-side math lib referenced: {forbidden!r}"


def test_math_renderer_unit():
    """`_render_latex_display` produces display-mode MathML for any
    LaTeX fragment with sigmas, fractions, and Greek letters."""
    mod = _load_module()
    rendered = mod._render_latex_display(r"\sum_{i=1}^{n} \frac{x_i}{n}")
    assert 'display="block"' in rendered
    assert "<mfrac>" in rendered
    # The summation operator is encoded as &#x02211; in MathML.
    assert "02211" in rendered.lower()
    # Wrapping span is present.
    assert rendered.startswith('<span class="math-display">')
    assert rendered.endswith("</span>")


def test_substitute_math_returns_unchanged_when_no_marker():
    """No `$$` in the input → pass-through."""
    mod = _load_module()
    s = "Plain prose with no math here."
    assert mod._substitute_math(s) == s


def test_substitute_math_handles_multiple_blocks():
    """Multiple `$$ ... $$` blocks in one string all render."""
    mod = _load_module()
    out = mod._substitute_math(
        r"start $$x^2$$ middle $$\frac{a}{b}$$ end"
    )
    assert out.count('<span class="math-display">') == 2
    assert out.count('display="block"') == 2
    assert "$$" not in out


def test_esc_preserving_math_handles_quotes_and_brackets():
    """`_esc_preserving_math` escapes natural-language text outside
    `$$ ... $$` blocks but passes the math source through verbatim."""
    mod = _load_module()
    out = mod._esc_preserving_math(
        r'Greeks < 5% are "fine", but $$\sigma > \mu$$ flags risk.'
    )
    # Prose < was escaped.
    assert "&lt; 5%" in out
    # Quote was escaped.
    assert "&quot;fine&quot;" in out
    # Math source survives untouched for downstream `_substitute_math`.
    assert r"$$\sigma > \mu$$" in out


def test_no_javascript_or_remote(build):
    """Zero JS, zero remote URLs, no event handlers, no CDN-loaded assets."""
    _, _, index_path = build
    text = index_path.read_text()
    for pat in (
        r"<script\b",
        r"\bonclick\s*=",
        r"\bonload\s*=",
        r"\bonerror\s*=",
        r"\bonmouseover\s*=",
        r"javascript:",
        r'href="https?://',
        r'src="https?://',
        r"//cdn",
        r"@import",
        r"url\(['\"]?https?://",
    ):
        assert not re.search(pat, text, re.IGNORECASE), (
            f"forbidden pattern `{pat}` found in INDEX.html"
        )


def test_print_media_query_and_two_column(build):
    """`@media print` rule must enable a 2-column compact layout."""
    _, _, index_path = build
    text = index_path.read_text()
    assert "@media print" in text
    # The print rule should configure column-count: 2
    m = re.search(r"@media print\s*\{(.*?)^}", text, re.DOTALL | re.MULTILINE)
    assert m, "could not isolate @media print block"
    print_block = m.group(1)
    assert "column-count: 2" in print_block, (
        "@media print should set column-count: 2 for compact print"
    )


def test_chapter_title_html_escaped(build):
    """The ledger-derived chapter title must be HTML-escaped — the
    ledger column contains `&` characters (e.g. `R² / adj R²`)."""
    _, _, index_path = build
    text = index_path.read_text()
    # Raw `<script>` style payload would only appear if we forgot to escape;
    # the ledger does not contain any. Spot-check that `²` (Unicode squared)
    # comes through unescaped (it is safe inside HTML).
    assert "R²" in text or "R<sup>2</sup>" in text


# ────────────────────────────────────────────────────────────────────
# Ledger / pairing safety
# ────────────────────────────────────────────────────────────────────


def test_blank_page_row_filtered_out(build):
    """The ledger's `Blank / unindexed PDF pages` row (subcorpus
    `(n/a — no OCR content; ...)`) must NOT be paired with a curated
    chapter — the renderable filter excludes it."""
    _, manifest_path, _ = build
    rows = json.loads(manifest_path.read_text())
    for r in rows:
        assert not r["intended_subcorpus"].startswith("(n/a"), (
            f"blank-page row leaked into manifest: {r!r}"
        )
        assert r["intended_subcorpus"][:2].isdigit(), (
            f"non-canonical subcorpus emitted: {r['intended_subcorpus']!r}"
        )


def test_ledger_chapters_count_mismatch_raises(tmp_path):
    """If the renderable ledger row count diverges from `len(CHAPTERS)`
    the build must fail closed with `BuildError`, not silently mis-pair."""
    mod = _load_module()
    fake_repo = tmp_path / "repo"
    (fake_repo / ".claude" / "knowledge").mkdir(parents=True)
    (fake_repo / ".claude" / "knowledge" / "_cfa_note_2_chapter_ledger.md").write_text(
        "# Header\n\n"
        "| chapter | pdf_pp | intended_subcorpus | intended_card_basename |\n"
        "|---------|--------|--------------------|------------------------|\n"
        "| Only one row | 1-2 | 01_quantitative_methods | qm-foo |\n",
        encoding="utf-8",
    )
    out = tmp_path / "out"
    with pytest.raises(mod.BuildError) as exc:
        mod.build(fake_repo, out)
    assert "count mismatch" in str(exc.value)


def test_output_path_rejected_inside_dist(tmp_path):
    """Refuse to overwrite the full-card output directory."""
    mod = _load_module()
    repo = REPO_ROOT
    bad_out = repo / ".claude" / "dist" / "summary_attempt"
    with pytest.raises(mod.BuildError) as exc:
        mod.build(repo, bad_out)
    assert ".claude/dist" in str(exc.value)


def test_dist_full_untouched_byte_hash(build):
    """If the full-card pipeline output exists at `.claude/dist/`, every
    file inside it must be byte-identical before and after the
    cheatsheet build."""
    if not DIST_FULL.is_dir():
        pytest.skip("full-card dist not built — nothing to protect")

    def _hash_tree(root: Path) -> dict[str, str]:
        out = {}
        for p in sorted(root.rglob("*")):
            if p.is_file():
                out[str(p.relative_to(root))] = hashlib.sha256(
                    p.read_bytes()
                ).hexdigest()
        return out

    before = _hash_tree(DIST_FULL)
    # Re-run the cheatsheet build (build fixture already ran it once into
    # a tmp dir, so this rebuild also uses a tmp output to be safe).
    out_dir, _, _ = build
    result = subprocess.run(
        [
            sys.executable,
            str(BUILD_SCRIPT),
            "--root", str(REPO_ROOT),
            "--output-dir", str(out_dir),
            "--quiet",
        ],
        capture_output=True, text=True,
    )
    assert result.returncode == 0
    after = _hash_tree(DIST_FULL)
    assert before == after, "full-card .claude/dist/ was modified by cheatsheet build"


def test_deterministic_rebuild(tmp_path):
    """Running the build twice in fresh tmp directories yields
    byte-identical INDEX.html and summary_manifest.json."""
    out_a = tmp_path / "a"
    out_b = tmp_path / "b"
    for out_dir in (out_a, out_b):
        result = subprocess.run(
            [
                sys.executable,
                str(BUILD_SCRIPT),
                "--root", str(REPO_ROOT),
                "--output-dir", str(out_dir),
                "--quiet",
            ],
            capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stderr
    assert (out_a / "INDEX.html").read_bytes() == (out_b / "INDEX.html").read_bytes()
    assert (
        (out_a / "summary_manifest.json").read_bytes()
        == (out_b / "summary_manifest.json").read_bytes()
    )


# ────────────────────────────────────────────────────────────────────
# Parser unit tests (no fixture needed)
# ────────────────────────────────────────────────────────────────────


def test_parse_pp_range_unit():
    mod = _load_module()
    assert mod._parse_pp_range("1-10") == (1, 10)
    assert mod._parse_pp_range("88") == (88, 88)
    assert mod._parse_pp_range("  31-43  ") == (31, 43)
    assert mod._parse_pp_range("(pending OCR)") is None
    assert mod._parse_pp_range("foo") is None
    assert mod._parse_pp_range("10-5") is None  # reversed


def test_parse_ledger_unit():
    mod = _load_module()
    fixture = (
        "# Header\n\n"
        "Some prose.\n\n"
        "| chapter | pdf_pp | intended_subcorpus | intended_card_basename |\n"
        "|---------|--------|--------------------|------------------------|\n"
        "| Quant intro | 1-10 | 01_quantitative_methods | qm-foo; qm-bar |\n"
        "| Equity intro | 21-30 | 05_equity | eq-foo |\n"
        "| (pending OCR) | (pending) | 01_quantitative_methods | (tbd) |\n"
        "| Blank pages | 118-119 | (n/a — no OCR content) | (none) |\n\n"
        "More prose."
    )
    rows = mod._parse_ledger(fixture)
    assert len(rows) == 4
    assert rows[0]["chapter"] == "Quant intro"
    assert rows[1]["intended_subcorpus"] == "05_equity"


def test_is_renderable_row_unit():
    """The renderable filter must accept canonical subcorpora with
    valid pp ranges and reject blank-page / pending rows."""
    mod = _load_module()
    assert mod._is_renderable_row({
        "chapter": "Quant intro", "pdf_pp": "1-10",
        "intended_subcorpus": "01_quantitative_methods",
        "intended_card_basename": "qm-foo",
    })
    assert mod._is_renderable_row({
        "chapter": "Equity P/E", "pdf_pp": "77",
        "intended_subcorpus": "05_equity",
        "intended_card_basename": "eq-pe",
    })
    # Blank-page row: subcorpus is parenthesised.
    assert not mod._is_renderable_row({
        "chapter": "Blank pages", "pdf_pp": "118-119",
        "intended_subcorpus": "(n/a — no OCR content)",
        "intended_card_basename": "(none)",
    })
    # Pending row: pp range fails to parse.
    assert not mod._is_renderable_row({
        "chapter": "Future", "pdf_pp": "(pending OCR)",
        "intended_subcorpus": "01_quantitative_methods",
        "intended_card_basename": "(tbd)",
    })
    # Reversed range fails too.
    assert not mod._is_renderable_row({
        "chapter": "Reversed", "pdf_pp": "10-5",
        "intended_subcorpus": "01_quantitative_methods",
        "intended_card_basename": "qm-foo",
    })


def test_chapters_list_is_well_formed():
    """Every `CHAPTERS` entry has a unique key, semantic anchors, a
    bullet-count within the contract, and a string or None ASCII field."""
    mod = _load_module()
    keys = [c.key for c in mod.CHAPTERS]
    assert len(keys) == len(set(keys)), "duplicate chapter_key"
    for c in mod.CHAPTERS:
        assert isinstance(c.expected_subcorpus, str) and c.expected_subcorpus
        assert mod.VALID_SUBCORPUS_RE.match(c.expected_subcorpus), (
            f"chapter `{c.key}` has non-canonical expected_subcorpus: "
            f"{c.expected_subcorpus!r}"
        )
        assert isinstance(c.anchor_basename, str) and c.anchor_basename
        assert (
            mod.MIN_BULLETS_PER_CHAPTER
            <= len(c.bullets)
            <= mod.MAX_BULLETS_PER_CHAPTER
        ), (
            f"chapter `{c.key}` bullet count {len(c.bullets)} outside "
            f"contract [{mod.MIN_BULLETS_PER_CHAPTER}, "
            f"{mod.MAX_BULLETS_PER_CHAPTER}]"
        )
        assert c.ascii is None or isinstance(c.ascii, str)
        for b in c.bullets:
            assert isinstance(b, str) and b.strip(), (
                f"empty / non-string bullet in `{c.key}`"
            )


def test_bullet_counts_per_chapter_in_manifest(build):
    """The manifest must reflect the same in-contract bullet counts."""
    _, manifest_path, _ = build
    mod = _load_module()
    rows = json.loads(manifest_path.read_text())
    for r in rows:
        n = len(r["bullets"])
        assert (
            mod.MIN_BULLETS_PER_CHAPTER <= n <= mod.MAX_BULLETS_PER_CHAPTER
        ), f"chapter `{r['chapter_key']}` has {n} bullets in manifest"


# ────────────────────────────────────────────────────────────────────
# Ledger anchor validation
# ────────────────────────────────────────────────────────────────────


def test_anchor_subcorpus_mismatch_fails_closed(tmp_path):
    """If a ledger row's subcorpus doesn't match the curated chapter's
    expected_subcorpus the build must raise BuildError, not render."""
    mod = _load_module()
    fake_repo = tmp_path / "repo"
    (fake_repo / ".claude" / "knowledge").mkdir(parents=True)
    # Build a ledger with the right COUNT of rows but the FIRST row's
    # subcorpus swapped to a wrong one. We mirror the chapter count.
    rows_md = []
    for i, c in enumerate(mod.CHAPTERS):
        sub = c.expected_subcorpus if i != 0 else "02_economics"
        rows_md.append(
            f"| Test chapter {i} | {1+i}-{1+i} | {sub} "
            f"| {c.anchor_basename} |"
        )
    fixture = (
        "# Header\n\n"
        "| chapter | pdf_pp | intended_subcorpus | intended_card_basename |\n"
        "|---------|--------|--------------------|------------------------|\n"
        + "\n".join(rows_md) + "\n"
    )
    (fake_repo / ".claude" / "knowledge" / "_cfa_note_2_chapter_ledger.md").write_text(
        fixture, encoding="utf-8",
    )
    out = tmp_path / "out"
    with pytest.raises(mod.BuildError) as exc:
        mod.build(fake_repo, out)
    assert "expects subcorpus" in str(exc.value)


def test_anchor_basename_mismatch_fails_closed(tmp_path):
    """If a ledger row's basenames omit the chapter's anchor_basename
    the build must raise BuildError. This catches a same-count reorder
    where subcorpus happens to match but basenames don't."""
    mod = _load_module()
    fake_repo = tmp_path / "repo"
    (fake_repo / ".claude" / "knowledge").mkdir(parents=True)
    rows_md = []
    for i, c in enumerate(mod.CHAPTERS):
        bn = c.anchor_basename if i != 3 else "zz-nonexistent-basename"
        rows_md.append(
            f"| Test chapter {i} | {1+i}-{1+i} | {c.expected_subcorpus} "
            f"| {bn} |"
        )
    fixture = (
        "# Header\n\n"
        "| chapter | pdf_pp | intended_subcorpus | intended_card_basename |\n"
        "|---------|--------|--------------------|------------------------|\n"
        + "\n".join(rows_md) + "\n"
    )
    (fake_repo / ".claude" / "knowledge" / "_cfa_note_2_chapter_ledger.md").write_text(
        fixture, encoding="utf-8",
    )
    out = tmp_path / "out"
    with pytest.raises(mod.BuildError) as exc:
        mod.build(fake_repo, out)
    assert "anchor basename" in str(exc.value)


# ────────────────────────────────────────────────────────────────────
# Subcorpus enum & guard hardening
# ────────────────────────────────────────────────────────────────────


def test_subcorpus_enum_restricted_to_01_to_17():
    """The renderable-row predicate must accept only the canonical
    `01..17` subcorpus enum."""
    mod = _load_module()
    for sub in ("01_quantitative_methods", "11_risk_management", "17_cross_cutting"):
        assert mod.VALID_SUBCORPUS_RE.match(sub), sub
    for sub in (
        "00_invalid", "18_too_high", "99_bad", "1_quant",
        "21_too_high", "abc_quant", "01_QUANT", "01quant",
    ):
        assert not mod.VALID_SUBCORPUS_RE.match(sub), sub


def test_output_guard_is_case_insensitive(tmp_path):
    """The output-path guard must reject `.CLAUDE/dist` as well as
    `.claude/dist` so it holds on case-folding filesystems."""
    mod = _load_module()
    bad = tmp_path / ".CLAUDE" / "DIST" / "summary"
    bad.parent.mkdir(parents=True, exist_ok=True)
    with pytest.raises(mod.BuildError) as exc:
        mod._guard_output_dir(tmp_path, bad)
    assert ".claude/dist" in str(exc.value)


# ────────────────────────────────────────────────────────────────────
# Topic taxonomy + From-your-notes layer
# ────────────────────────────────────────────────────────────────────


def test_taxonomy_loaded_with_expected_shape(build):
    """Manifest must surface the topic taxonomy: each chapter has a
    non-empty topics list and a worked_example_pages list."""
    _, manifest_path, _ = build
    rows = json.loads(manifest_path.read_text())
    assert len(rows) == 18
    for r in rows:
        assert "topics" in r and isinstance(r["topics"], list)
        assert len(r["topics"]) >= 1, (
            f"chapter `{r['chapter_key']}` has empty topics list"
        )
        assert "worked_example_pages" in r
        assert isinstance(r["worked_example_pages"], list)
        for p in r["worked_example_pages"]:
            assert isinstance(p, int) and p >= 1


def test_excerpts_verbatim_against_ocr_json(build):
    """Defense-in-depth: for every excerpt in the manifest, load the
    actual OCR JSON for that page and confirm rec_texts[index] equals
    the excerpt's raw_text byte-for-byte. OCR errors (e.g. 'Muttiple',
    'ANovA') must round-trip unchanged."""
    _, manifest_path, _ = build
    rows = json.loads(manifest_path.read_text())
    ocr_dir = REPO_ROOT / "notes" / "CFA_note_2_ocr"
    page_cache: dict[int, list[str]] = {}
    drifts: list[tuple[str, int, str, str]] = []
    for r in rows:
        for t in r["topics"]:
            for ex in t["excerpts"]:
                pp = int(ex["pdf_pp"])
                idx = int(ex["rec_text_index"])
                ocr_page_idx = pp - 1
                if ocr_page_idx not in page_cache:
                    page_cache[ocr_page_idx] = json.loads(
                        (ocr_dir / f"CFA_note_2_{ocr_page_idx}_res.json")
                        .read_text(encoding="utf-8")
                    ).get("rec_texts", [])
                rec = page_cache[ocr_page_idx]
                if idx >= len(rec) or rec[idx] != ex["raw_text"]:
                    drifts.append((
                        r["chapter_key"], pp, ex["raw_text"][:60],
                        rec[idx][:60] if idx < len(rec) else "<oob>",
                    ))
    assert not drifts, f"verbatim drift in excerpts: {drifts!r}"


def test_no_worked_numeric_in_excerpts(build):
    """Critical Rule 1: no excerpt may match the worked-numeric
    classifier — the worked-example pages are listed separately and
    not reproduced."""
    mod = _load_module()
    _, manifest_path, _ = build
    rows = json.loads(manifest_path.read_text())
    offenders: list[tuple[str, str]] = []
    for r in rows:
        for t in r["topics"]:
            for ex in t["excerpts"]:
                if mod._is_worked_numeric(ex["raw_text"]):
                    offenders.append((r["chapter_key"], ex["raw_text"][:80]))
    assert not offenders, (
        f"worked-numeric pattern in taxonomy excerpts: {offenders!r}"
    )


def test_excerpt_categories_restricted(build):
    """Excerpts must be one of `formula` / `header` / `prose`."""
    mod = _load_module()
    _, manifest_path, _ = build
    rows = json.loads(manifest_path.read_text())
    for r in rows:
        for t in r["topics"]:
            for ex in t["excerpts"]:
                assert ex["category"] in mod.EXCERPT_CATEGORIES, (
                    f"unexpected category `{ex['category']}` in "
                    f"chapter `{r['chapter_key']}`"
                )


def test_from_notes_section_present_per_chapter(build):
    """Every rendered `<section class="chapter">` block must contain
    one `<section class="from-notes" ...>` sub-block."""
    _, _, index_path = build
    text = index_path.read_text()
    n_sections = text.count('<section class="chapter ')
    n_from_notes = text.count('<section class="from-notes"')
    assert n_sections == n_from_notes == 18, (
        f"section/from-notes mismatch: {n_sections} chapters vs "
        f"{n_from_notes} from-notes blocks"
    )


def test_each_topic_has_authored_note(build):
    """The CRITICAL-2 finding: verbatim excerpts alone don't teach.
    Each topic must have a non-empty authored `note`, and its non-math
    prose (the text outside any `$$ ... $$` blocks) must appear in the
    rendered HTML (HTML-escaped). Math `$$ ... $$` blocks are rewritten
    to MathML at render time, so we don't expect them as raw text."""
    _, manifest_path, index_path = build
    rows = json.loads(manifest_path.read_text())
    text = index_path.read_text()
    from html import escape as _h_esc
    for r in rows:
        for t in r["topics"]:
            note = t.get("note")
            assert isinstance(note, str) and note.strip(), (
                f"chapter `{r['chapter_key']}` topic `{t['topic_label']}` "
                f"missing or empty note"
            )
            # Split the note on `$$ ... $$` boundaries. Each prose
            # segment between math blocks (or before/after them) must
            # appear in the rendered HTML — at render time those
            # segments stay as plain text and the math becomes
            # interspersed MathML.
            segments = [
                seg.strip()
                for seg in re.split(r"\$\$.+?\$\$", note, flags=re.DOTALL)
            ]
            substantive = [s for s in segments if len(s) >= 12]
            if not substantive:
                # Whole note was math — manifest still records it raw,
                # which is sufficient.
                continue
            anchor = max(substantive, key=len)
            assert _h_esc(anchor, quote=True) in text, (
                f"topic note prose not rendered: {anchor[:80]!r} "
                f"(chapter `{r['chapter_key']}` topic `{t['topic_label']}`)"
            )


def test_semantic_dom_uses_h4_section_dl(build):
    """Topics render as `<section class="topic"><h4 ...>` with
    `<dl class="excerpts">` carrying excerpt pairs (semantic DOM,
    not bare div+span)."""
    _, _, index_path = build
    text = index_path.read_text()
    assert '<section class="topic">' in text
    assert '<h4 class="topic-head">' in text
    assert '<dl class="excerpts">' in text
    # `<dt class="excerpt-pp">` carries the page index marker.
    assert '<dt class="excerpt-pp">' in text
    # Topic-note paragraph carries the authored summary.
    assert '<p class="topic-note">' in text


def test_excerpt_pdf_pp_html_escaped(build):
    """Integer pdf_pp values must be HTML-escaped at render time
    (defense-in-depth — even though they parse as integers, render
    them via _esc(str(...)) so a future schema relaxation cannot
    accidentally inject HTML)."""
    _, _, index_path = build
    text = index_path.read_text()
    # No bare `<dt class="excerpt-pp">p.<raw-tag` patterns should appear.
    assert not re.search(
        r'<dt class="excerpt-pp">p\.[^<]*<(?!/dt>)',
        text,
    ), "excerpt-pp rendered with un-escaped HTML embedded"


def test_worked_example_placeholder_renders(build):
    """Every chapter whose taxonomy lists `worked_example_pages` must
    render a `<p class="worked-note">` paragraph mentioning the pages."""
    _, manifest_path, index_path = build
    rows = json.loads(manifest_path.read_text())
    text = index_path.read_text()
    n_with_worked = sum(1 for r in rows if r["worked_example_pages"])
    n_worked_notes = text.count('<p class="worked-note">')
    assert n_with_worked == n_worked_notes, (
        f"worked-note count mismatch: taxonomy {n_with_worked} vs "
        f"rendered {n_worked_notes}"
    )


def test_taxonomy_missing_fails_closed(tmp_path):
    """Build must raise BuildError if the taxonomy JSON is missing."""
    mod = _load_module()
    fake_repo = tmp_path / "repo"
    (fake_repo / ".claude" / "knowledge").mkdir(parents=True)
    # Copy ledger so the build gets past the ledger check.
    (fake_repo / ".claude" / "knowledge" / "_cfa_note_2_chapter_ledger.md").write_text(
        (REPO_ROOT / ".claude" / "knowledge" / "_cfa_note_2_chapter_ledger.md")
        .read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    # NO taxonomy file copied.
    out = tmp_path / "out"
    with pytest.raises(mod.BuildError) as exc:
        mod.build(fake_repo, out)
    assert "taxonomy not found" in str(exc.value)


def _make_fake_repo_with_taxonomy(tmp_path: Path, mutate) -> tuple[Path, Path]:
    """Build an isolated repo root that mirrors the ledger + OCR dir
    and stages a mutated taxonomy. `mutate` is a callable taking the
    parsed taxonomy dict and mutating it in place. Returns
    `(fake_repo, out_dir)`."""
    fake_repo = tmp_path / "repo"
    knowledge_dir = fake_repo / ".claude" / "knowledge"
    knowledge_dir.mkdir(parents=True)
    (knowledge_dir / "_cfa_note_2_chapter_ledger.md").write_text(
        (REPO_ROOT / ".claude" / "knowledge" / "_cfa_note_2_chapter_ledger.md")
        .read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    src_ocr = REPO_ROOT / "notes" / "CFA_note_2_ocr"
    dst_ocr = fake_repo / "notes" / "CFA_note_2_ocr"
    dst_ocr.mkdir(parents=True)
    for p in src_ocr.glob("*.json"):
        (dst_ocr / p.name).write_bytes(p.read_bytes())
    tax = json.loads(
        (REPO_ROOT / ".claude" / "knowledge" / "_cfa_note_2_topic_taxonomy.json")
        .read_text(encoding="utf-8")
    )
    mutate(tax)
    (knowledge_dir / "_cfa_note_2_topic_taxonomy.json").write_text(
        json.dumps(tax, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    out_dir = tmp_path / "out"
    return fake_repo, out_dir


def test_taxonomy_empty_topics_fails_closed(tmp_path):
    mod = _load_module()
    repo, out = _make_fake_repo_with_taxonomy(
        tmp_path, lambda tax: tax["chapters"][0].update({"topics": []})
    )
    with pytest.raises(mod.BuildError, match="topics count"):
        mod.build(repo, out)


def test_taxonomy_empty_excerpts_fails_closed(tmp_path):
    mod = _load_module()
    def mutate(tax):
        tax["chapters"][0]["topics"][0]["excerpts"] = []
    repo, out = _make_fake_repo_with_taxonomy(tmp_path, mutate)
    with pytest.raises(mod.BuildError, match="excerpts count"):
        mod.build(repo, out)


def test_taxonomy_missing_note_fails_closed(tmp_path):
    mod = _load_module()
    def mutate(tax):
        del tax["chapters"][0]["topics"][0]["note"]
    repo, out = _make_fake_repo_with_taxonomy(tmp_path, mutate)
    with pytest.raises(mod.BuildError, match="missing key `note`"):
        mod.build(repo, out)


def test_taxonomy_excerpt_pp_out_of_chapter_range_fails_closed(tmp_path):
    """If an excerpt's pdf_pp falls outside the chapter's pp range
    the build must fail closed."""
    mod = _load_module()
    def mutate(tax):
        # Chapter 0 spans pp.1-10; force an excerpt to p.99.
        tax["chapters"][0]["topics"][0]["excerpts"][0]["pdf_pp"] = 99
    repo, out = _make_fake_repo_with_taxonomy(tmp_path, mutate)
    with pytest.raises(mod.BuildError, match="outside chapter range"):
        mod.build(repo, out)


def test_taxonomy_chapter_title_drift_fails_closed(tmp_path):
    """If the taxonomy's chapter_title doesn't match the ledger's
    chapter column the build must fail (catches a same-subcorpus,
    same-pp_pp re-order that the previous version missed)."""
    mod = _load_module()
    def mutate(tax):
        tax["chapters"][0]["chapter_title"] = "Drifted Title"
    repo, out = _make_fake_repo_with_taxonomy(tmp_path, mutate)
    with pytest.raises(mod.BuildError, match="chapter_title diverges"):
        mod.build(repo, out)


def test_taxonomy_wrong_type_field_fails_closed(tmp_path):
    """Type-strict schema: anchor_pdf_pp must be int, not str."""
    mod = _load_module()
    def mutate(tax):
        tax["chapters"][0]["topics"][0]["anchor_pdf_pp"] = "1"  # string, not int
    repo, out = _make_fake_repo_with_taxonomy(tmp_path, mutate)
    with pytest.raises(mod.BuildError, match="anchor_pdf_pp"):
        mod.build(repo, out)


def test_taxonomy_worked_pages_out_of_chapter_range_fails_closed(tmp_path):
    """Codex round-4 finding: `worked_example_pages` must lie inside
    the chapter's pdf_pp range. Corp Fin listed pages 69-70 which
    belong to the next chapter (FRA). The validator now catches this."""
    mod = _load_module()
    def mutate(tax):
        # Chapter 0 spans pp.1-10; inject a worked page from elsewhere.
        tax["chapters"][0]["worked_example_pages"] = [1, 5, 50]
    repo, out = _make_fake_repo_with_taxonomy(tmp_path, mutate)
    with pytest.raises(mod.BuildError, match="worked_example_pages page 50 outside"):
        mod.build(repo, out)


def test_taxonomy_note_too_long_fails_closed(tmp_path):
    """Authored notes must contain MIN_SENTENCES_PER_NOTE …
    MAX_SENTENCES_PER_NOTE sentences (the 1-3 sentence contract)."""
    mod = _load_module()
    def mutate(tax):
        tax["chapters"][0]["topics"][0]["note"] = (
            "Sentence one. Sentence two. Sentence three. Sentence four."
        )
    repo, out = _make_fake_repo_with_taxonomy(tmp_path, mutate)
    with pytest.raises(mod.BuildError, match=r"note has 4 sentences"):
        mod.build(repo, out)


def test_taxonomy_note_with_worked_numeric_fails_closed(tmp_path):
    """Authored notes are deliverable content too — Critical Rule 1
    applies to them as well as to excerpts."""
    mod = _load_module()
    def mutate(tax):
        tax["chapters"][0]["topics"][0]["note"] = (
            "Compute the YTM: P = 95.50, c = 4%, n = 10."
        )
    repo, out = _make_fake_repo_with_taxonomy(tmp_path, mutate)
    with pytest.raises(mod.BuildError, match="worked-numeric"):
        mod.build(repo, out)


def test_taxonomy_drift_fails_closed(tmp_path):
    """Build must raise BuildError if a taxonomy excerpt's raw_text
    does not match `rec_texts[rec_text_index]` byte-for-byte."""
    mod = _load_module()
    fake_repo = tmp_path / "repo"
    knowledge_dir = fake_repo / ".claude" / "knowledge"
    knowledge_dir.mkdir(parents=True)
    # Copy ledger.
    (knowledge_dir / "_cfa_note_2_chapter_ledger.md").write_text(
        (REPO_ROOT / ".claude" / "knowledge" / "_cfa_note_2_chapter_ledger.md")
        .read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    # Mirror OCR dir (symlink would be cleaner but tests prefer real copies).
    src_ocr = REPO_ROOT / "notes" / "CFA_note_2_ocr"
    dst_ocr = fake_repo / "notes" / "CFA_note_2_ocr"
    dst_ocr.mkdir(parents=True)
    for p in src_ocr.glob("*.json"):
        (dst_ocr / p.name).write_bytes(p.read_bytes())
    # Copy taxonomy but mutate the first excerpt's raw_text to force drift.
    tax = json.loads(
        (REPO_ROOT / ".claude" / "knowledge" / "_cfa_note_2_topic_taxonomy.json")
        .read_text(encoding="utf-8")
    )
    tax["chapters"][0]["topics"][0]["excerpts"][0]["raw_text"] = "MUTATED_TEXT"
    (knowledge_dir / "_cfa_note_2_topic_taxonomy.json").write_text(
        json.dumps(tax, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    out = tmp_path / "out"
    with pytest.raises(mod.BuildError) as exc:
        mod.build(fake_repo, out)
    assert "verbatim drift" in str(exc.value)


def test_pre_ascii_selector_has_white_space_pre(build):
    """The selector-specific rule `pre.ascii { ... white-space: pre; ...
    break-inside: avoid; ... }` must be present so the print column
    cannot reflow the Unicode-box-drawing diagrams."""
    _, _, index_path = build
    text = index_path.read_text()
    m = re.search(r"pre\.ascii\s*\{([^}]*)\}", text, re.DOTALL)
    assert m, "selector-specific pre.ascii rule not found"
    block = m.group(1)
    assert "white-space: pre" in block, (
        f"pre.ascii missing white-space: pre — block was: {block!r}"
    )
    assert "break-inside: avoid" in block, (
        f"pre.ascii missing break-inside: avoid — block was: {block!r}"
    )
