"""Outline + chapter-overview + explicit-map (TRANS-001/002) lint helpers.

Extracted from `scripts/kb/lint_cards.py` to keep both files under the
2000-line modularity limit. Behavior is byte-identical to the
pre-extraction state; only the module boundary changed.

Cross-module dependencies (`Diagnostic`, `_walk_cards`, etc.) are imported
from `lint_cards` at the bottom of this module, resolved by Python's
partial-import mechanism: `lint_cards.py` imports this module from its
last lines, after all the names below are defined in the main module.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Optional

# Ensure the sibling `lint_cards.py` (in the same directory) is importable
# regardless of how this module was loaded.
_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))


# Outline regex constants (moved from `lint_cards.py` as part of the
# extraction so the outline functions below remain self-contained).
_OUTLINE_LINK_RE = re.compile(r"\(((?:\.{1,2}/)?[\w./_-]+\.md)(?:#[\w-]+)?\)")
_APPENDIX_FLAG_RE = re.compile(
    r"\[(appendix-only|reference-only)\]", re.IGNORECASE
)
_OUTLINE_HEADING_RE = re.compile(r"^(#+)\s+(.+?)\s*$")


def _qualifies_as_backing_card(target: Path, repo_root: Path) -> bool:
    """Return True iff `target` is a real knowledge card.

    A "knowledge card" is a `.md` file under `.claude/knowledge/<NN>_*/`
    whose immediate-child component matches the `<NN>_<topic>` subcorpus
    pattern AND whose filename does not start with `_` (auxiliary
    `_dependency_order.md`, `_diagram_primitives.md`, `_style_guide.md`)
    AND is not `README.md` / `INDEX.md`.

    Volume drafts under `volumes/`, top-level `INDEX.md` files, and
    arbitrary other markdown are NOT qualifying backing cards for an
    outline leaf.
    """
    if not target.is_file():
        return False
    if target.suffix != ".md":
        return False
    name = target.name
    if name.startswith("_") or name in ("README.md", "INDEX.md"):
        return False
    knowledge_root = (repo_root / ".claude" / "knowledge").resolve()
    try:
        rel = target.resolve().relative_to(knowledge_root)
    except ValueError:
        return False
    parts = rel.parts
    if len(parts) < 2:
        return False
    return bool(_SUBCORPUS_DIR_RE.match(parts[0]))


def check_outline(outline_path: Path, repo_root: Path) -> list[Diagnostic]:
    """Validate that every outline leaf names an existing backing card AND
    every card in the outline's target subcorpus is reachable by some leaf
    (or explicitly flagged appendix/reference-only).

    The "target subcorpus" is inferred from the most common
    `.claude/knowledge/<NN>_<topic>/` directory referenced by the outline's
    backing-card links. If the outline references multiple subcorpora,
    coverage is verified for each one.

    Diagnostics:
        OUTLINE-001  leaf names a backing-card path that does not exist
        OUTLINE-002  on-disk card in the outline's target subcorpus is
                     not referenced by any leaf and is not flagged
                     appendix-only / reference-only
    """
    if not outline_path.exists():
        print(f"error: outline not found: {outline_path}", file=sys.stderr)
        sys.exit(2)
    diags: list[Diagnostic] = []
    text = outline_path.read_text(encoding="utf-8")
    outline_dir = outline_path.parent
    lines = text.splitlines()

    leaves = _split_outline_leaves(lines)
    existing_card_targets: set[Path] = set()
    appendix_paths: set[Path] = set()

    for leaf in leaves:
        is_leaf = leaf["is_leaf"]
        leaf_links_card = False
        leaf_has_appendix_flag = any(
            _APPENDIX_FLAG_RE.search(line)
            for line in lines[leaf["start_idx"] + 1: leaf["end_idx"]]
        )
        for line_idx in range(leaf["start_idx"] + 1, leaf["end_idx"]):
            line = lines[line_idx]
            line_has_flag = bool(_APPENDIX_FLAG_RE.search(line))
            for m in _OUTLINE_LINK_RE.finditer(line):
                # AC-17 backing-card contract: H3+ leaves are the
                # canonical location. In H1 / H2 non-leaf sections (chapter
                # preamble, About, etc.) only `[appendix-only]` /
                # `[reference-only]`-flagged links contribute to the
                # coverage maps. Codex Round-27 review [P2]: a plain
                # (non-flagged) link in chapter intro text must NOT count
                # as covering an orphan card under OUTLINE-002. Flagged
                # appendix links remain honored anywhere in the outline
                # so the AC-17 appendix exemption is usable from H2
                # sections too.
                if not is_leaf and not line_has_flag:
                    continue
                path_part = m.group(1)
                target = (outline_dir / path_part).resolve()
                if _qualifies_as_backing_card(target, repo_root):
                    existing_card_targets.add(target)
                    leaf_links_card = True
                    if line_has_flag:
                        appendix_paths.add(target)
                elif is_leaf:
                    # OUTLINE-001 broken-link error fires only inside
                    # leaves. H1 / H2 may legitimately reference non-card
                    # paths (`plans/...`, `_corpus_planning/...`) without
                    # tripping the gate.
                    diags.append(Diagnostic(
                        "ERROR", outline_path, line_idx + 1, "OUTLINE-001",
                        f"outline link `{path_part}` does not qualify as a "
                        f"knowledge-card backing path (must be a real `.md` "
                        f"file under `.claude/knowledge/<NN>_*/`, excluding "
                        f"auxiliary `_*.md`, `README.md`, `INDEX.md`)",
                    ))
        if is_leaf and not leaf_links_card and not leaf_has_appendix_flag:
            diags.append(Diagnostic(
                "ERROR", outline_path, leaf["start_idx"] + 1, "OUTLINE-001",
                f"outline leaf `{leaf['title']}` has no backing-card "
                f"link to an existing knowledge card and is not flagged "
                f"`[appendix-only]` / `[reference-only]`",
            ))

    knowledge_root = repo_root / ".claude" / "knowledge"
    target_subcorpora: set[Path] = set()
    for target in existing_card_targets:
        try:
            rel = target.relative_to(knowledge_root.resolve())
        except ValueError:
            continue
        parts = rel.parts
        if not parts:
            continue
        if _SUBCORPUS_DIR_RE.match(parts[0]):
            target_subcorpora.add(knowledge_root / parts[0])
    for sub_dir in sorted(target_subcorpora):
        if not sub_dir.is_dir():
            continue
        for card_path in sorted(sub_dir.glob("*.md")):
            if card_path.name.startswith("_") or card_path.name in (
                    "README.md", "INDEX.md"):
                continue
            resolved = card_path.resolve()
            if resolved in existing_card_targets:
                continue
            if resolved in appendix_paths:
                continue
            diags.append(Diagnostic("ERROR", outline_path, 1, "OUTLINE-002",
                                    f"on-disk card "
                                    f"`{resolved.relative_to(repo_root.resolve())}` "
                                    f"is in the outline's target subcorpus "
                                    f"`{sub_dir.name}` but is not referenced "
                                    f"by any outline leaf and is not flagged "
                                    f"`[appendix-only]` / `[reference-only]`"))
    return diags


def check_outline_topological(outline_path: Path,
                              repo_root: Path) -> list[Diagnostic]:
    """Validate that every backing card appears in the outline AFTER all of
    its declared prerequisites from `_dependency_order.md`.

    Round 4 [v4] (task55a / AC-55). Implements the BL-20260505-volume-
    topological-order proposed flag. Reuses `_split_outline_leaves` for
    outline walking and `_parse_dep_graph` for DAG parsing — no copy-pasted
    parsers.

    Diagnostics:
        OUTLINE-003  the leaf containing card X appears in the outline
                     BEFORE the leaf containing one of X's declared
                     prerequisites; the diagnostic names X, the prerequisite,
                     and both leaf indexes.

    Controlled error: if the outline's target subcorpus has no
    `_dependency_order.md`, the function prints a message to stderr and
    calls `sys.exit(2)` per BL-20260504 controlled-error-contract Round-17
    generalization (no Python traceback escapes for documented missing-
    dependency cases).
    """
    if not outline_path.exists():
        print(f"error: outline not found: {outline_path}", file=sys.stderr)
        sys.exit(2)
    diags: list[Diagnostic] = []
    text = outline_path.read_text(encoding="utf-8")
    outline_dir = outline_path.parent
    lines = text.splitlines()

    knowledge_root = repo_root / ".claude" / "knowledge"
    leaves = _split_outline_leaves(lines)
    # card filename (basename) -> first leaf index where the backing link
    # appears. Leaf index is the position in the leaves list (outline order).
    card_first_leaf_idx: dict[str, int] = {}
    # card filename -> subcorpus directory name (e.g. `09_portfolio_...`).
    card_subcorpus: dict[str, str] = {}
    for leaf_idx, leaf in enumerate(leaves):
        if not leaf["is_leaf"]:
            continue
        for line_idx in range(leaf["start_idx"] + 1, leaf["end_idx"]):
            line = lines[line_idx]
            # Skip only lines that themselves carry an appendix-only /
            # reference-only flag — those document deferral, not topological
            # inclusion in the chapter sequence. Sibling non-flagged backing
            # links in the same leaf must still participate in the topology
            # check (e.g., a multi-card leaf where one link is a deferred
            # appendix and the other is a chapter-line backing card).
            if _APPENDIX_FLAG_RE.search(line):
                continue
            for m in _OUTLINE_LINK_RE.finditer(line):
                path_part = m.group(1)
                target = (outline_dir / path_part).resolve()
                if not _qualifies_as_backing_card(target, repo_root):
                    continue
                try:
                    rel = target.relative_to(knowledge_root.resolve())
                except ValueError:
                    continue
                parts = rel.parts
                if len(parts) < 2:
                    continue
                if not _SUBCORPUS_DIR_RE.match(parts[0]):
                    continue
                card_basename = parts[-1]
                if card_basename in card_first_leaf_idx:
                    # Card appears in multiple leaves; the topological
                    # constraint uses its first appearance — that is the
                    # earliest point a reader encounters its content.
                    continue
                card_first_leaf_idx[card_basename] = leaf_idx
                card_subcorpus[card_basename] = parts[0]

    if not card_first_leaf_idx:
        # Outline has no backing-card links — no topology to check. This is
        # a structural defect caught by `--check-outline` (OUTLINE-001) but
        # is not OUTLINE-003's concern.
        return diags

    # Group cards by subcorpus and validate per-subcorpus topology against
    # that subcorpus's `_dependency_order.md`.
    subcorpora_in_outline: set[str] = set(card_subcorpus.values())
    for sub_name in sorted(subcorpora_in_outline):
        dep_file = knowledge_root / sub_name / "_dependency_order.md"
        if not dep_file.exists():
            print(
                f"error: outline references subcorpus `{sub_name}` but "
                f"`{dep_file.relative_to(repo_root.resolve())}` does not "
                f"exist; --check-outline-topological cannot validate "
                f"topology without the prerequisite DAG",
                file=sys.stderr,
            )
            sys.exit(2)
        graph, _planned_cards, _first_batch = _parse_dep_graph(
            dep_file.read_text(encoding="utf-8"))
        for card_basename, card_leaf_idx in sorted(card_first_leaf_idx.items()):
            if card_subcorpus[card_basename] != sub_name:
                continue
            for prereq in graph.get(card_basename, []):
                # Only enforce topology for prerequisites that ALSO appear in
                # the outline. A prerequisite missing from the outline is a
                # coverage defect surfaced by --check-outline (OUTLINE-002),
                # not by --check-outline-topological.
                if prereq not in card_first_leaf_idx:
                    continue
                if card_subcorpus[prereq] != sub_name:
                    continue
                prereq_leaf_idx = card_first_leaf_idx[prereq]
                # Use strict `>` so a prerequisite and dependent that share the
                # same outline leaf (multi-card-per-leaf pattern, e.g., CB
                # outline's parity / floor / conversion-premium leaf) are
                # accepted; only flag when the prerequisite STRICTLY follows
                # the dependent in outline order.
                if prereq_leaf_idx > card_leaf_idx:
                    diags.append(Diagnostic(
                        "ERROR", outline_path,
                        leaves[card_leaf_idx]["start_idx"] + 1,
                        "OUTLINE-003",
                        f"card `{card_basename}` (leaf #{card_leaf_idx + 1}: "
                        f"`{leaves[card_leaf_idx]['title']}`) appears in the "
                        f"outline BEFORE its declared prerequisite "
                        f"`{prereq}` (leaf #{prereq_leaf_idx + 1}: "
                        f"`{leaves[prereq_leaf_idx]['title']}`); reorder so "
                        f"the prerequisite appears in an earlier or same leaf",
                    ))
    return diags


def _split_outline_leaves(lines: list[str]) -> list[dict]:
    """Identify outline leaf headings.

    A "leaf" is an H3-or-deeper heading whose body extends until the next
    heading at the same depth or shallower. The body is the half-open
    line range `[start_idx + 1, end_idx)`. Only H3+ headings are
    considered leaves (H1 = title, H2 = chapter; backings live at H3).

    Returns a list of dicts with keys:
        depth      heading depth (3 = H3, 4 = H4, ...)
        title      heading text
        start_idx  line index of the heading (0-indexed)
        end_idx    half-open end of the leaf body
        is_leaf    True iff depth >= 3
    """
    headings: list[dict] = []
    for idx, line in enumerate(lines):
        m = _OUTLINE_HEADING_RE.match(line)
        if m:
            depth = len(m.group(1))
            title = m.group(2).strip()
            headings.append({
                "depth": depth,
                "title": title,
                "start_idx": idx,
                "is_leaf": depth >= 3,
            })
    out: list[dict] = []
    for i, h in enumerate(headings):
        end_idx = len(lines)
        for j in range(i + 1, len(headings)):
            if headings[j]["depth"] <= h["depth"]:
                end_idx = headings[j]["start_idx"]
                break
        out.append({**h, "end_idx": end_idx})
    return out


_BACKING_CARD_LINK_RE = re.compile(
    r"\[Backing card\]\((?P<href>(?P<path>[^)#]+)#(?P<slug>chapter-(?P<chap>\d+)-overview))\)"
)
_CHAPTER_SUBSECTION_RE = re.compile(r"^###\s+(\d+)\.\d+(?:\s|$)", re.MULTILINE)
_CHAPTER_HEADING_RE = re.compile(r"^##\s+Chapter\s+(\d+)\b", re.MULTILINE)
# TRANS-002-EXPLICIT-MAP routing: targets whose body opens with this named
# HTML comment block route through the explicit-map diagnostic instead of
# the FRA dependency-order-slicing path.
_EXPLICIT_MAP_BLOCK_RE = re.compile(
    r"<!--\s*CHAPTER_OVERVIEW_MAP_V1\s*\n(.*?)\n-->", re.DOTALL
)


_DEP_CARD_LINE_RE = re.compile(r"^-\s+card:\s*`([\w./-]+\.md)`")

# Topic-stem aliases for FRA cards whose chapter-overview prose paraphrases
# the card basename (shorter form, "vs"->"versus" expansion, or noun-class
# substitution like "balance-sheet" instead of "balance-sheet-foundations").
# Cards not listed here use the default normalization: strip "fra-" prefix
# and ".md" suffix, lowercase. Keys are case-sensitive basenames; alias
# values are matched case-insensitively as substrings of the section body.
FRA_CARD_TOPIC_ALIASES: dict[str, list[str]] = {
    "fra-financial-statement-objectives.md": ["statement-objectives"],
    "fra-articulation-of-financial-statements.md": ["articulation"],
    "fra-cash-vs-accrual-accounting.md": ["cash-versus-accrual"],
    "fra-balance-sheet-foundations.md": ["balance-sheet"],
    "fra-income-statement-foundations.md": ["income-statement"],
    "fra-ifrs-vs-us-gaap-framework.md": ["ifrs-versus-us-gaap-framework"],
    "fra-cash-flow-statement-mechanics.md": ["cash-flow-statement"],
}

# Topic-stem aliases for CB cards whose chapter-overview prose paraphrases
# the card basename (shorter form, abbreviated noun). Cards not listed here
# use the default normalization: strip "cb-" prefix and ".md" suffix,
# lowercase. Used by TRANS-002-EXPLICIT-MAP; FRA TRANS-001 is unaffected.
CB_CARD_TOPIC_ALIASES: dict[str, list[str]] = {
    "cb-bond-anatomy-and-cashflows.md": ["bond-anatomy"],
    "cb-greeks-delta-gamma-vega.md": ["greeks"],
}


def _extract_h2_section_body(text: str, slug: str) -> str:
    """Extract the body text of the H2 section whose heading slugifies to
    `slug`, bounded by the next H2 heading.

    Returns "" if the section is missing.
    """
    body_lines: list[str] = []
    in_section = False
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            heading_slug = _slugify_heading(m.group(1))
            if in_section:
                break
            if heading_slug == slug:
                in_section = True
                continue
            continue
        if in_section:
            body_lines.append(line)
    return "\n".join(body_lines)


def _count_source_markers(section_body: str) -> int:
    """Count `**Source:**` markers in a section body."""
    return len(SOURCE_LINE_RE.findall(section_body))


def _parse_dependency_cards(dep_file: Path) -> list[str]:
    r"""Parse ``- card: `<basename>.md` `` declarations from a dependency-order
    file in the order they appear.

    Returns a deduplicated ordered list (each card appears once even if the
    file declares it multiple times for whatever reason). Returns [] if the
    file is missing or unreadable.
    """
    if not dep_file.is_file():
        return []
    try:
        text = dep_file.read_text(encoding="utf-8")
    except OSError:
        return []
    cards: list[str] = []
    seen: set[str] = set()
    for line in text.splitlines():
        m = _DEP_CARD_LINE_RE.match(line)
        if not m:
            continue
        name = m.group(1)
        if name in seen:
            continue
        seen.add(name)
        cards.append(name)
    return cards


def _slice_dependency_cards_by_chapter(
    cards: list[str], chapter_subsection_count: dict[int, int]
) -> dict[int, list[str]]:
    """Slice an ordered card list into chapters by the volume's per-chapter
    H3 subsection count. Cursor advances chapter-by-chapter; each chapter
    consumes its subsection-count worth of cards from the head of the list.

    Returns an empty dict if the slicing would over- or under-consume the
    card list (defensive: avoid emitting confused diagnostics when the
    volume's chapter shape and the dependency list size are out of sync).
    """
    if not cards or not chapter_subsection_count:
        return {}
    chapters_sorted = sorted(chapter_subsection_count.keys())
    total_expected = sum(chapter_subsection_count[c] for c in chapters_sorted)
    if total_expected != len(cards):
        return {}
    result: dict[int, list[str]] = {}
    cursor = 0
    for chap in chapters_sorted:
        size = chapter_subsection_count[chap]
        result[chap] = cards[cursor:cursor + size]
        cursor += size
    return result


def _card_topic_aliases(card_basename: str) -> list[str]:
    """Return lowercase topic-stem aliases for a card. Defaults to the
    `fra-`-stripped, `.md`-stripped, lowercased basename when no explicit
    alias is registered."""
    aliases = FRA_CARD_TOPIC_ALIASES.get(card_basename)
    if aliases:
        return [a.lower() for a in aliases]
    stem = card_basename
    if stem.startswith("fra-"):
        stem = stem[len("fra-"):]
    if stem.endswith(".md"):
        stem = stem[:-len(".md")]
    return [stem.lower()]


def _missing_card_topics_in_sourced_paragraphs(
    expected_cards: list[str], section_body: str
) -> list[str]:
    """Return cards whose topic alias is NOT present in any paragraph of
    the section body that contains a `**Source:**` marker.

    The match is restricted to sourced paragraphs so an incidental mention
    of a topic stem in the section's introductory paragraph does not mask
    a missing per-card sourced paragraph (which is what the discipline
    actually requires)."""
    paragraphs = re.split(r"\n\s*\n", section_body)
    sourced_text_lower = "\n".join(
        p.lower() for p in paragraphs if SOURCE_LINE_RE.search(p)
    )
    missing: list[str] = []
    for card in expected_cards:
        if not any(alias in sourced_text_lower for alias in _card_topic_aliases(card)):
            missing.append(card)
    return missing


def _check_chapter_overview_coverage(doc_path: Path, body: str) -> list[Diagnostic]:
    """TRANS-001: backing-card chapter-overview coverage check.

    For each `[Backing card](.../_chapter_overviews.md#chapter-N-overview)`
    link in a volume draft, four failure modes apply:

    (a) **Marker undercount**: the resolved chapter-overview section has
        fewer `**Source:**` markers than the volume's chapter has
        `### N.k` subsections (one card per subsection by convention).

    (b) **Per-card identity coverage gap**: an expected FRA card identity
        (sliced from the auxiliary file's adjacent `_dependency_order.md`
        by the volume's chapter subsection counts) is missing from the
        chapter-overview section's sourced paragraphs.

    (c) **Missing / unreadable target**: the resolved backing-card target
        file does not exist or cannot be read. The chapter lead's
        transitivity cannot be validated when the auxiliary file is
        absent (typo, stale path) or unreadable (filesystem error). The
        diagnostic emits an explicit error rather than silently skipping
        the link, because `--check-document` mode does not otherwise
        validate these anchored link targets.

    (d) **Chapter mismatch**: the link's fragment chapter number
        disagrees with the enclosing volume H2 `## Chapter <M>` heading.
        Without this guard, a stale or typo'd lead inside Chapter 1
        that links to `#chapter-2-overview` would validate Chapter 2's
        overview and silently pass, leaving Chapter 1's claim unbacked.

    When any failure mode triggers, the multi-card chapter lead is not
    transitively sourced and the discipline of one-level backing-card
    transitivity is broken.

    Discipline note: this is a one-level transitivity check. The diagnostic
    does NOT follow chained backing-card links (A -> B -> C); chaining is
    forbidden by repo convention.
    """
    diags: list[Diagnostic] = []
    doc_dir = doc_path.parent

    chapter_subsection_count: dict[int, int] = {}
    for m in _CHAPTER_SUBSECTION_RE.finditer(body):
        chap = int(m.group(1))
        chapter_subsection_count[chap] = chapter_subsection_count.get(chap, 0) + 1

    # Precompute volume H2 chapter heading positions so each backing-card
    # link can be located inside the correct enclosing chapter; trusting
    # only the link's fragment chapter would let a typo'd lead point at
    # another valid overview and pass silently.
    chapter_heading_offsets: list[tuple[int, int]] = [
        (m.start(), int(m.group(1)))
        for m in _CHAPTER_HEADING_RE.finditer(body)
    ]

    dep_cache: dict[Path, dict[int, list[str]]] = {}

    for m in _BACKING_CARD_LINK_RE.finditer(body):
        chap = int(m.group("chap"))
        path_part = m.group("path")
        slug = m.group("slug")
        line_no = body.count("\n", 0, m.start()) + 1

        # TRANS-002-EXPLICIT-MAP routing: if the target overview file uses
        # an explicit chapter→card JSON map (named comment block at file
        # top), the explicit-map diagnostic owns it. Skip from FRA path so
        # this function never emits TRANS-001 diagnostics against an
        # explicit-map target. FRA TRANS-001 semantics for FRA-style
        # targets (no comment block) remain unchanged.
        target_for_routing = (doc_dir / path_part).resolve()
        if _target_has_explicit_map(target_for_routing):
            continue

        # (d) Chapter mismatch: the link's fragment chapter must match
        # the enclosing volume H2 chapter heading. Without this guard,
        # a stale or typo'd lead such as Chapter 1 -> #chapter-2-overview
        # would validate Chapter 2's overview against Chapter 2's
        # subsection count and silently pass, leaving the actual Chapter
        # 1 lead unbacked.
        enclosing_chap: Optional[int] = None
        for h_start, h_chap in chapter_heading_offsets:
            if h_start <= m.start():
                enclosing_chap = h_chap
            else:
                break
        if enclosing_chap is not None and enclosing_chap != chap:
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-001",
                f"backing-card link points to `#{slug}` but the enclosing "
                f"volume chapter is `## Chapter {enclosing_chap}`. The "
                f"link's fragment chapter ({chap}) must match the enclosing "
                f"H2 chapter ({enclosing_chap}); a mismatch leaves the "
                f"enclosing chapter unbacked even when the linked overview "
                f"is well-formed. Update the link to "
                f"`#chapter-{enclosing_chap}-overview` or move the lead "
                f"into the chapter the link references."
            ))
            continue

        target = (doc_dir / path_part).resolve()
        if not target.is_file():
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-001",
                f"backing-card link target does not exist: `{path_part}` "
                f"(resolved from chapter lead at line {line_no} relative to "
                f"`{doc_dir}`). The chapter lead's transitivity cannot be "
                f"validated when the auxiliary chapter-overview file is "
                f"missing or the path has a typo. Check the link path or "
                f"create the missing auxiliary file."
            ))
            continue
        try:
            target_text = target.read_text(encoding="utf-8")
        except OSError as exc:
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-001",
                f"backing-card link target unreadable: `{path_part}` "
                f"({exc.__class__.__name__}: {exc}). The chapter lead's "
                f"transitivity cannot be validated when the auxiliary "
                f"chapter-overview file cannot be read. Check filesystem "
                f"permissions or repair the file."
            ))
            continue

        section_body = _extract_h2_section_body(target_text, slug)
        marker_count = _count_source_markers(section_body)
        subsection_count = chapter_subsection_count.get(chap, 0)
        if subsection_count == 0:
            continue

        # (a) Marker undercount.
        if marker_count < subsection_count:
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-001",
                f"chapter overview at `{path_part}#{slug}` has "
                f"{marker_count} **Source:** marker(s); chapter {chap} of the "
                f"volume has {subsection_count} subsections (one card per "
                f"`### {chap}.k` heading) and the multi-card backing claim "
                f"requires at least one **Source:** marker per card-paragraph "
                f"in the chapter overview section. Add the missing per-card "
                f"sourced paragraph to restore one-level backing-card "
                f"transitivity coverage."
            ))

        # (b) Per-card identity coverage gap.
        dep_file = (target.parent / "_dependency_order.md").resolve()
        if dep_file not in dep_cache:
            ordered = _parse_dependency_cards(dep_file)
            dep_cache[dep_file] = _slice_dependency_cards_by_chapter(
                ordered, chapter_subsection_count
            )
        expected_by_chapter = dep_cache[dep_file]
        expected_for_chap = expected_by_chapter.get(chap, [])
        if expected_for_chap:
            missing = _missing_card_topics_in_sourced_paragraphs(
                expected_for_chap, section_body
            )
            if missing:
                missing_list = ", ".join(missing)
                diags.append(Diagnostic(
                    "ERROR", doc_path, line_no, "TRANS-001",
                    f"chapter overview at `{path_part}#{slug}` is missing "
                    f"per-card topic coverage in sourced paragraphs for: "
                    f"{missing_list}. Each expected chapter card (sliced "
                    f"from `{dep_file.name}` adjacent to the chapter overview "
                    f"by the volume's subsection counts) must have a "
                    f"corresponding sourced paragraph in the chapter overview "
                    f"section. Adding the missing per-card sourced paragraph "
                    f"(or the appropriate alias entry in "
                    f"`FRA_CARD_TOPIC_ALIASES` if the chapter-overview prose "
                    f"paraphrases the basename) restores backing-card identity "
                    f"coverage."
                ))
    return diags


def _target_has_explicit_map(target_path: Path) -> bool:
    """Return True if the target overview file contains a named
    `CHAPTER_OVERVIEW_MAP_V1` comment block.

    This is the routing predicate for TRANS-002-EXPLICIT-MAP: targets with
    the block are owned by the explicit-map diagnostic; targets without it
    (the original FRA pattern) remain owned by TRANS-001.
    """
    if not target_path.is_file():
        return False
    try:
        text = target_path.read_text(encoding="utf-8")
    except OSError:
        return False
    return _EXPLICIT_MAP_BLOCK_RE.search(text) is not None


def _explicit_map_card_topic_aliases(card_basename_with_md: str) -> list[str]:
    """Return lowercase topic-stem aliases for explicit-map cards.

    Defaults to the subcorpus-prefix-stripped, `.md`-stripped, lowercased
    basename. CB-specific aliases live in `CB_CARD_TOPIC_ALIASES` for
    cases where the chapter-overview prose paraphrases the basename. This
    helper is separate from `_card_topic_aliases()` so FRA's TRANS-001
    behavior is unaffected.
    """
    aliases = CB_CARD_TOPIC_ALIASES.get(card_basename_with_md)
    if aliases:
        return [a.lower() for a in aliases]
    stem = card_basename_with_md
    for prefix in ("cb-",):
        if stem.startswith(prefix):
            stem = stem[len(prefix):]
            break
    if stem.endswith(".md"):
        stem = stem[:-len(".md")]
    return [stem.lower()]


def _explicit_map_missing_card_topics(
    expected_cards_md: list[str], section_body: str
) -> list[str]:
    """Return card basenames whose topic alias is NOT present in any
    sourced paragraph of the section body. Restricted to sourced
    paragraphs so an incidental mention in the intro paragraph does not
    mask a missing per-card sourced paragraph.
    """
    paragraphs = re.split(r"\n\s*\n", section_body)
    sourced_text_lower = "\n".join(
        p.lower() for p in paragraphs if SOURCE_LINE_RE.search(p)
    )
    missing: list[str] = []
    for card_md in expected_cards_md:
        if not any(
            alias in sourced_text_lower
            for alias in _explicit_map_card_topic_aliases(card_md)
        ):
            missing.append(card_md)
    return missing


def _check_explicit_map_overview_coverage(
    doc_path: Path, body: str
) -> list[Diagnostic]:
    """TRANS-002-EXPLICIT-MAP: backing-card chapter-overview coverage check
    using an EXPLICIT chapter→card JSON map embedded as a named HTML comment
    at the top of the target overview file (`<!-- CHAPTER_OVERVIEW_MAP_V1
    ... -->`).

    Routes ONLY when the target overview file contains the named comment
    block; FRA-style overview files (no block) route through
    `_check_chapter_overview_coverage` (TRANS-001) instead. The two
    diagnostics are mutually exclusive per-link and never both emit
    against the same backing-card link.

    Failure modes (each emits a distinct labeled error inside
    `TRANS-002-EXPLICIT-MAP`):

    - `MALFORMED_EXPLICIT_MAP`: JSON parse fails, required keys absent,
      or `chapters` shape invalid (not a non-empty list of `{n, title,
      cards}` with unique chapter numbers; original CB usage assumed 6
      chapters, v10 02-economics introduced 4-chapter usage).
    - `MISSING_CHAPTER_SECTION`: the link's chapter is not declared in
      the map's `chapters` array, OR the body of the target file does
      not contain the expected `## Chapter N Overview` H2 section.
    - `CHAPTER_LINK_MISMATCH`: the link's fragment chapter number
      disagrees with the enclosing volume H2 `## Chapter <M>` heading.
    - `MISSING_CARD_COVERAGE`: a card declared in
      `_dependency_order.md` is absent from every chapter's `cards[]`
      array (also covers preface/closing); OR a chapter section's
      sourced paragraphs do not name a card declared in that chapter's
      `cards[]` array (per-card identity coverage gap).
    - `UNKNOWN_CARD_COVERAGE`: a card listed in the explicit map's
      `cards[]` is absent from `_dependency_order.md`.
    - `PARAGRAPH_COUNT_MISMATCH`: the chapter section's
      `**Source:**` marker count does not equal the explicit map's
      `cards[]` array length for that chapter.
    - `WITHIN_CHAPTER_DUPLICATE`: a chapter's `cards[]` array lists
      the same card twice. The `allow_duplicate_card_coverage` flag
      permits cross-chapter card reuse only; it never permits a card
      to appear twice within a single chapter's array.
    - `OUT_OF_SCOPE_MARKER_MISSING` (WARNING): a section listed in
      `out_of_scope[]` lacks an out-of-scope marker (the literal string
      "out-of-scope" or "out of scope" within ~500 chars of the
      `### N.M` heading) in the volume body.
    """
    diags: list[Diagnostic] = []
    doc_dir = doc_path.parent

    chapter_heading_offsets: list[tuple[int, int]] = [
        (m.start(), int(m.group(1)))
        for m in _CHAPTER_HEADING_RE.finditer(body)
    ]

    # Per-target cache so each unique overview file is parsed and validated
    # once even when multiple chapter links reference it.
    target_cache: dict[Path, dict] = {}
    # Codex Round-15 [P3]: per-target dedupe set for OOS-marker checks.
    # The OUT_OF_SCOPE_MARKER_MISSING warning was emitted inside the
    # per-link outer loop, so a single missing marker fired the same
    # warning once per chapter-lead (6× on the CB volume). Track
    # (target, section_id) pairs and emit at most once per unique pair.
    # Pattern: BL-20260504-marker-resolution-check (per-target
    # deduplication of marker-existence diagnostics; diagnostic clarity
    # = surface each problem exactly once).
    seen_oos_keys: set[tuple[Path, str]] = set()

    for m in _BACKING_CARD_LINK_RE.finditer(body):
        chap = int(m.group("chap"))
        path_part = m.group("path")
        slug = m.group("slug")
        line_no = body.count("\n", 0, m.start()) + 1

        target = (doc_dir / path_part).resolve()
        if not _target_has_explicit_map(target):
            # FRA TRANS-001 path owns this link.
            continue

        # CHAPTER_LINK_MISMATCH
        enclosing_chap: Optional[int] = None
        for h_start, h_chap in chapter_heading_offsets:
            if h_start <= m.start():
                enclosing_chap = h_chap
            else:
                break
        if enclosing_chap is not None and enclosing_chap != chap:
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"CHAPTER_LINK_MISMATCH: backing-card link points to "
                f"`#{slug}` but the enclosing volume chapter is "
                f"`## Chapter {enclosing_chap}`. The link's fragment "
                f"chapter ({chap}) must match the enclosing H2 chapter "
                f"({enclosing_chap}). Update the link to "
                f"`#chapter-{enclosing_chap}-overview` or move the lead "
                f"into the chapter the link references."
            ))
            continue

        # Parse + cache the target's schema and body
        if target not in target_cache:
            target_cache[target] = _load_explicit_map_target(
                target, path_part, doc_path, line_no, diags
            )

        cache = target_cache[target]
        if cache.get("error"):
            continue

        chapter_index = cache["chapter_index"]
        target_text = cache["text"]
        payload = cache["payload"]

        ch_entry = chapter_index.get(chap)
        if ch_entry is None:
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"MISSING_CHAPTER_SECTION: link references chapter {chap} "
                f"in `{path_part}#{slug}` but the explicit map declares "
                f"only chapters {sorted(chapter_index.keys())}."
            ))
            continue

        section_body = _extract_h2_section_body(target_text, slug)
        if not section_body.strip():
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"MISSING_CHAPTER_SECTION: H2 section `{slug}` is declared "
                f"in the explicit map's chapter {chap} but the body of "
                f"`{path_part}` does not contain `## Chapter {chap} Overview` "
                f"or the section is empty."
            ))
            continue

        marker_count = _count_source_markers(section_body)
        expected_count = len(ch_entry.get("cards", []))

        if marker_count != expected_count:
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"PARAGRAPH_COUNT_MISMATCH: chapter {chap} section in "
                f"`{path_part}` has {marker_count} **Source:** marker(s) "
                f"but the explicit map declares {expected_count} card(s). "
                f"Each card in the chapter's `cards[]` array must have "
                f"exactly one sourced paragraph in the chapter body."
            ))

        expected_cards_md = [c + ".md" for c in ch_entry.get("cards", [])]
        missing = _explicit_map_missing_card_topics(expected_cards_md, section_body)
        if missing:
            missing_list = ", ".join(
                c[:-3] if c.endswith(".md") else c for c in missing
            )
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"MISSING_CARD_COVERAGE: chapter {chap} section in "
                f"`{path_part}` is missing per-card topic coverage in "
                f"sourced paragraphs for: {missing_list}. Each card in the "
                f"chapter's `cards[]` array must have a corresponding "
                f"sourced paragraph in the chapter body (or an alias entry "
                f"in `CB_CARD_TOPIC_ALIASES` if the prose paraphrases the "
                f"basename)."
            ))

        # OUT_OF_SCOPE_MARKER_MISSING (warning) — Codex Round-15 [P3]:
        # dedupe by (target, section_id). The check is target-level
        # (only the volume body and the explicit map's out_of_scope
        # declaration matter; chapter-lead link count is irrelevant),
        # so each unique (target, section_id) emits at most one warning
        # per run regardless of how many chapter-leads reference the
        # same target. Mark `seen` at the END of each iteration so the
        # next chapter-link skips the entire regex scan, eliminating
        # both duplicate diagnostics AND wasted re-checks.
        for oos in payload.get("out_of_scope", []):
            section_id = oos.get("section", "")
            oos_key = (target, section_id)
            if oos_key in seen_oos_keys:
                continue
            section_match = re.search(
                rf"^###\s+{re.escape(section_id)}(?:\s|$)",
                body, re.MULTILINE,
            )
            if section_match:
                window = body[section_match.start():section_match.start() + 600]
                if "out-of-scope" not in window.lower() and \
                   "out of scope" not in window.lower():
                    diags.append(Diagnostic(
                        "WARNING", doc_path, line_no,
                        "TRANS-002-EXPLICIT-MAP",
                        f"OUT_OF_SCOPE_MARKER_MISSING: section {section_id} "
                        f"is declared `out_of_scope` in the explicit map "
                        f"of `{path_part}` but the volume body lacks an "
                        f"out-of-scope marker near `### {section_id}`."
                    ))
            seen_oos_keys.add(oos_key)

    return diags


def _load_explicit_map_target(
    target: Path,
    path_part: str,
    doc_path: Path,
    line_no: int,
    diags: list[Diagnostic],
) -> dict:
    """Parse + schema-validate an explicit-map overview target. Mutates
    ``diags`` to append errors discovered during validation. Returns a
    cache entry with keys ``error`` (bool), and on success ``payload``,
    ``text``, ``chapter_index``.
    """
    try:
        target_text = target.read_text(encoding="utf-8")
    except OSError as exc:
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"backing-card link target unreadable: `{path_part}` "
            f"({exc.__class__.__name__}: {exc})."
        ))
        return {"error": True}

    schema_match = _EXPLICIT_MAP_BLOCK_RE.search(target_text)
    if not schema_match:
        return {"error": True}

    try:
        payload = json.loads(schema_match.group(1))
    except json.JSONDecodeError as exc:
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"MALFORMED_EXPLICIT_MAP: JSON parse error in `{path_part}` "
            f"`CHAPTER_OVERVIEW_MAP_V1` block: {exc}."
        ))
        return {"error": True}

    # Codex Round-4 [P2] #2: a JSON payload whose top level is not an
    # object (e.g. `[]`, `42`, `"string"`) is valid JSON but cannot be
    # validated against the required-keys schema. Calling `.keys()` on
    # a non-dict would raise AttributeError; instead emit the documented
    # MALFORMED_EXPLICIT_MAP diagnostic with a useful actionable message.
    if not isinstance(payload, dict):
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"MALFORMED_EXPLICIT_MAP: top-level payload in `{path_part}` "
            f"`CHAPTER_OVERVIEW_MAP_V1` block must be a JSON object "
            f"(found `{type(payload).__name__}`)."
        ))
        return {"error": True}

    required_keys = {
        "schema_version", "subcorpus", "chapters",
        "preface_cards", "closing_cards", "out_of_scope",
        "allow_duplicate_card_coverage",
    }
    missing_keys = required_keys - set(payload.keys())
    if missing_keys:
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"MALFORMED_EXPLICIT_MAP: missing required keys in `{path_part}` "
            f"schema: {sorted(missing_keys)}."
        ))
        return {"error": True}

    # Codex Round-7 [P2] #1: validate the SHAPE of each top-level
    # value beyond mere key presence. Downstream code assumes
    # `preface_cards` / `closing_cards` are lists of strings and
    # `out_of_scope` is a list of dicts. A scalar or wrong-element-type
    # value would raise a TypeError deep inside the validator instead
    # of emitting the documented MALFORMED_EXPLICIT_MAP diagnostic.
    for list_key in ("preface_cards", "closing_cards"):
        value = payload.get(list_key)
        if not isinstance(value, list):
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"MALFORMED_EXPLICIT_MAP: `{list_key}` must be a JSON "
                f"array in `{path_part}` (found `{type(value).__name__}`)."
            ))
            return {"error": True}
        for idx, entry in enumerate(value):
            if not isinstance(entry, str):
                diags.append(Diagnostic(
                    "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                    f"MALFORMED_EXPLICIT_MAP: `{list_key}[{idx}]` must be "
                    f"a string in `{path_part}` (found "
                    f"`{type(entry).__name__}` for value `{entry!r}`)."
                ))
                return {"error": True}
    oos_value = payload.get("out_of_scope")
    if not isinstance(oos_value, list):
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"MALFORMED_EXPLICIT_MAP: `out_of_scope` must be a JSON "
            f"array in `{path_part}` (found `{type(oos_value).__name__}`)."
        ))
        return {"error": True}
    for idx, entry in enumerate(oos_value):
        if not isinstance(entry, dict):
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"MALFORMED_EXPLICIT_MAP: `out_of_scope[{idx}]` must be "
                f"a JSON object in `{path_part}` (found "
                f"`{type(entry).__name__}`)."
            ))
            return {"error": True}
        # Codex Round-8 [P2] #2: the `section` value is later passed
        # to re.escape() in the volume-body OOS-marker scan. A natural
        # JSON number like `6.4` (without quotes) is a float and
        # raises TypeError. Validate the value is a string here so the
        # diagnostic is clean.
        section_val = entry.get("section")
        if not isinstance(section_val, str):
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"MALFORMED_EXPLICIT_MAP: `out_of_scope[{idx}].section` "
                f"must be a string in `{path_part}` (found "
                f"`{type(section_val).__name__}` for value "
                f"`{section_val!r}`)."
            ))
            return {"error": True}

    # Codex Round-12 [P2] #1: type-check `allow_duplicate_card_coverage`
    # as a boolean. The schema's required-keys block only verifies the
    # key is present, so a string like `"yes"` would silently pass and
    # downstream code would treat it as truthy regardless of intent.
    # `isinstance(value, bool)` excludes plain integers because Python
    # `bool` is a subclass of `int` but `True`/`False` are the only bool
    # instances; `isinstance(True, int)` is True but `isinstance(1, bool)`
    # is False, so the type check is precise.
    adcc_value = payload.get("allow_duplicate_card_coverage")
    if not isinstance(adcc_value, bool):
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"MALFORMED_EXPLICIT_MAP: `allow_duplicate_card_coverage` "
            f"must be a boolean in `{path_part}` (found "
            f"`{type(adcc_value).__name__}` for value `{adcc_value!r}`)."
        ))
        return {"error": True}

    chapters = payload.get("chapters", [])
    # Codex Round-5 [P2] #3: split the non-list and the wrong-length
    # cases so the diagnostic message never calls len() on a non-list.
    # Previously a scalar like `42` or `null` reached len(chapters) and
    # raised TypeError instead of emitting the documented
    # MALFORMED_EXPLICIT_MAP diagnostic.
    if not isinstance(chapters, list):
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"MALFORMED_EXPLICIT_MAP: `chapters` must be a JSON array in "
            f"`{path_part}` (found `{type(chapters).__name__}`)."
        ))
        return {"error": True}
    if len(chapters) < 1:
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"MALFORMED_EXPLICIT_MAP: `chapters` array must have at least 1 "
            f"entry in `{path_part}` (found {len(chapters)})."
        ))
        return {"error": True}

    # Codex Round-6 [P2] #2: validate every chapter's `n` is an
    # integer BEFORE building the index. If `n` is a string (e.g.,
    # `"1"`) while other entries use integers, `sorted(chapter_index.
    # keys())` later raises TypeError because Python 3 cannot compare
    # mixed str/int types. Emit MALFORMED_EXPLICIT_MAP and bail out
    # cleanly instead.
    for ch_entry in chapters:
        if not isinstance(ch_entry, dict):
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"MALFORMED_EXPLICIT_MAP: chapter entry must be a JSON "
                f"object in `{path_part}` (found `{type(ch_entry).__name__}`)."
            ))
            return {"error": True}
        n_val = ch_entry.get("n")
        if not isinstance(n_val, int) or isinstance(n_val, bool):
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"MALFORMED_EXPLICIT_MAP: chapter `n` must be an integer "
                f"in `{path_part}` (found `{type(n_val).__name__}` for "
                f"value `{n_val!r}`)."
            ))
            return {"error": True}

    chapter_index = {ch.get("n"): ch for ch in chapters if isinstance(ch, dict)}
    expected_chapter_numbers = set(range(1, len(chapters) + 1))
    if set(chapter_index.keys()) != expected_chapter_numbers:
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"MALFORMED_EXPLICIT_MAP: chapters must be numbered "
            f"1-{len(chapters)} uniquely in `{path_part}` (found "
            f"{sorted(chapter_index.keys())})."
        ))
        return {"error": True}

    # WITHIN_CHAPTER_DUPLICATE (with Codex Round-6 [P2] #3 guard:
    # validate cards is a list before iterating; Round-7 [P2] #1
    # adds per-entry str validation so downstream string operations
    # cannot raise TypeError on a non-string entry like `42`).
    for ch_num, ch in chapter_index.items():
        cards = ch.get("cards", [])
        if not isinstance(cards, list):
            diags.append(Diagnostic(
                "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                f"MALFORMED_EXPLICIT_MAP: chapter {ch_num} `cards` field "
                f"must be a JSON array in `{path_part}` (found "
                f"`{type(cards).__name__}`)."
            ))
            return {"error": True}
        for idx, entry in enumerate(cards):
            if not isinstance(entry, str):
                diags.append(Diagnostic(
                    "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                    f"MALFORMED_EXPLICIT_MAP: chapter {ch_num} "
                    f"`cards[{idx}]` must be a string in `{path_part}` "
                    f"(found `{type(entry).__name__}` for value "
                    f"`{entry!r}`)."
                ))
                return {"error": True}
        seen: set[str] = set()
        for card in cards:
            if card in seen:
                diags.append(Diagnostic(
                    "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                    f"WITHIN_CHAPTER_DUPLICATE: card `{card}` listed more "
                    f"than once in chapter {ch_num}'s `cards[]` array in "
                    f"`{path_part}`. `allow_duplicate_card_coverage` "
                    f"permits cross-chapter reuse, not within-chapter "
                    f"duplicates."
                ))
            seen.add(card)

    # Codex Round-12 [P2] #1: enforce `allow_duplicate_card_coverage`.
    # When the flag is False, a card may appear in AT MOST ONE chapter's
    # `cards[]` array. The previous implementation only caught
    # within-chapter duplicates (via the per-chapter `seen` set above)
    # and silently flattened cross-chapter duplicates into a set during
    # the dep-order coverage check below, making the flag's `false`
    # mode a no-op. Build the cross-chapter occurrence map and emit one
    # CROSS_CHAPTER_DUPLICATE per offending card. Sorted iteration
    # keeps the diagnostic output deterministic.
    if adcc_value is False:
        card_to_chapters: dict[str, list[int]] = {}
        for ch_num, ch in chapter_index.items():
            for card in ch.get("cards", []):
                card_to_chapters.setdefault(card, []).append(ch_num)
        for card in sorted(card_to_chapters.keys()):
            chs = sorted(set(card_to_chapters[card]))
            if len(chs) > 1:
                diags.append(Diagnostic(
                    "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
                    f"CROSS_CHAPTER_DUPLICATE: card `{card}` appears in "
                    f"chapters {chs} in `{path_part}` but "
                    f"`allow_duplicate_card_coverage` is `false`. Either "
                    f"flip the flag to `true` to permit cross-chapter "
                    f"reuse, or remove the card from all but one chapter."
                ))

    # Dep-order coverage: missing + unknown
    dep_file = (target.parent / "_dependency_order.md").resolve()
    dep_cards = _parse_dependency_cards(dep_file)
    dep_cards_bare = {
        c[:-3] if c.endswith(".md") else c for c in dep_cards
    }
    map_cards: set[str] = set()
    for ch in chapter_index.values():
        for c in ch.get("cards", []):
            map_cards.add(c)
    for c in payload.get("preface_cards", []):
        map_cards.add(c)
    for c in payload.get("closing_cards", []):
        map_cards.add(c)

    for missing_card in sorted(dep_cards_bare - map_cards):
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"MISSING_CARD_COVERAGE: card `{missing_card}` is in "
            f"`{dep_file.name}` but absent from the explicit map in "
            f"`{path_part}`. Every deliverable card must appear in at "
            f"least one chapter's `cards[]` array (or `preface_cards` / "
            f"`closing_cards`)."
        ))
    for unknown_card in sorted(map_cards - dep_cards_bare):
        diags.append(Diagnostic(
            "ERROR", doc_path, line_no, "TRANS-002-EXPLICIT-MAP",
            f"UNKNOWN_CARD_COVERAGE: card `{unknown_card}` is in the "
            f"explicit map of `{path_part}` but absent from "
            f"`{dep_file.name}`. Remove it from the map or add it to "
            f"the dependency order if it is a real deliverable."
        ))

    return {
        "error": False,
        "payload": payload,
        "text": target_text,
        "chapter_index": chapter_index,
    }




# Cross-module dependencies (imported at end, resolved by Python's partial-
# import mechanism since `lint_cards.py` imports this module at its end,
# after `Diagnostic` / `_parse_dep_graph` / `_slugify_heading` are defined
# in the main module).
from lint_cards import (  # noqa: E402, F401
    Diagnostic,
    SOURCE_LINE_RE,
    _SUBCORPUS_DIR_RE,
    _parse_dep_graph,
    _slugify_heading,
)
