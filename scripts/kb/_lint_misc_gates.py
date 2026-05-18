"""Misc lint gates: skills / deps / primitives / role-maps / style-guide.

Extracted from `scripts/kb/lint_cards.py` to keep both files under the
2000-line modularity limit. Behavior is byte-identical to the
pre-extraction state; only the module boundary changed.

Cross-module dependencies (`Diagnostic`, `BANNED_FENCE_LANGS`, `_walk_cards`,
`_card_subcorpus`, `_parse_dep_graph`, `_load_source_matrix`,
`_is_auxiliary_file`) are imported from `lint_cards` at the bottom of this
module, resolved by Python's partial-import mechanism: `lint_cards.py`
imports this module from its last lines, after all the names below are
defined in the main module.
"""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path
from typing import Optional

_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))


def check_skills(repo_root: Path) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    skills_root = repo_root / ".claude" / "skills"
    knowledge_root = repo_root / ".claude" / "knowledge"
    if not skills_root.is_dir():
        return diags
    on_disk_cards: dict[str, set[Path]] = {}
    for sub in sorted(knowledge_root.iterdir()):
        if not sub.is_dir():
            continue
        cards = {
            p for p in sub.glob("*.md")
            if not p.name.startswith("_") and p.name != "INDEX.md" and p.name != "README.md"
        }
        on_disk_cards[sub.name] = cards
    for skill_md in sorted(skills_root.rglob("SKILL.md")):
        try:
            text = skill_md.read_text(encoding="utf-8")
        except OSError:
            continue
        anchors_subcorpora = (
            "## Cards (read in this order" in text
            or "## Anchor cards" in text
        )
        listed_paths = set(re.findall(
            r"\.claude/knowledge/(?:[a-zA-Z0-9_-]+/)+[\w._-]+\.md", text,
        ))
        if anchors_subcorpora:
            anchored = []
            for sub in on_disk_cards:
                if sub in text:
                    anchored.append(sub)
            for sub in anchored:
                for card in on_disk_cards[sub]:
                    rel = str(card.relative_to(repo_root)).replace("\\", "/")
                    if rel not in listed_paths:
                        diags.append(Diagnostic("ERROR", skill_md, 1, "SKILL-001",
                                                f"card `{rel}` exists on disk but is not "
                                                f"listed in this anchored SKILL.md"))
        for listed in listed_paths:
            full = repo_root / listed
            if not full.exists():
                diags.append(Diagnostic("ERROR", skill_md, 1, "SKILL-002",
                                        f"SKILL.md references `{listed}` but file does not exist"))
    return diags


def _parse_dep_graph(
    text: str,
) -> tuple[dict[str, list[str]], set[str], set[str]]:
    """Parse a `_dependency_order.md` text into (graph, planned_cards,
    first_batch_members).

    Round 4 [v4] (task55a): extracted from `check_deps` so both
    `--check-deps` and `--check-outline-topological` consume the same DAG
    parser without copy-pasting. The parser:

    - reads `- card: <name>.md` (with optional `(planned)` annotation per
      Round-3 [v4]) into `graph` (each declared card maps to its list of
      prerequisite card names);
    - reads `  - prerequisite: <name>.md|none` into the predecessor list;
    - tracks first-batch membership for callers that enforce DEP-003
      first-batch closure;
    - tracks `(planned)` cards for callers that exempt DEP-004 (declared-
      but-not-on-disk) for planning-skeleton declarations.
    """
    graph: dict[str, list[str]] = {}
    cur: str = ""
    first_batch_members: set[str] = set()
    planned_cards: set[str] = set()
    in_first_batch = False
    batch_heading_level = 0
    for line in text.splitlines():
        stripped = line.strip()
        m_open = re.match(r"^(#{2,3})\s+First batch", stripped)
        if m_open:
            in_first_batch = True
            batch_heading_level = len(m_open.group(1))
            continue
        if stripped.startswith("---") and in_first_batch:
            in_first_batch = False
            continue
        if in_first_batch:
            m_close = re.match(r"^(#{1,6})\s+", line)
            if m_close and len(m_close.group(1)) <= batch_heading_level:
                in_first_batch = False
        m = re.match(r"^- card:\s*`?([\w./_-]+\.md)`?(\s*\(planned\))?", line)
        if m:
            cur = m.group(1)
            graph.setdefault(cur, [])
            if m.group(2):
                planned_cards.add(cur)
            if in_first_batch:
                first_batch_members.add(cur)
            continue
        m2 = re.match(r"^\s+- prerequisite:\s*`?([\w./_-]+\.md|none|None)`?", line)
        if m2 and cur:
            pre = m2.group(1)
            if pre.lower() != "none":
                graph[cur].append(pre)
    return graph, planned_cards, first_batch_members


def check_deps(repo_root: Path) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    knowledge_root = repo_root / ".claude" / "knowledge"
    for dep_file in sorted(knowledge_root.rglob("_dependency_order.md")):
        text = dep_file.read_text(encoding="utf-8")
        subcorpus_dir = dep_file.parent
        existing = {
            p.name for p in subcorpus_dir.glob("*.md")
            if not p.name.startswith("_") and p.name != "README.md"
        }
        graph, planned_cards, first_batch_members = _parse_dep_graph(text)
        cycle = _find_cycle(graph)
        if cycle:
            diags.append(Diagnostic("ERROR", dep_file, 1, "DEP-001",
                                    f"cycle detected: {' -> '.join(cycle)}"))
        all_cards = set(graph)
        for card_name, prereqs in graph.items():
            for pre in prereqs:
                if pre not in all_cards:
                    diags.append(Diagnostic("ERROR", dep_file, 1, "DEP-002",
                                            f"prerequisite `{pre}` of `{card_name}` "
                                            f"is not declared as a graph node"))
        for member in first_batch_members:
            for pre in graph.get(member, []):
                if pre not in first_batch_members:
                    diags.append(Diagnostic("ERROR", dep_file, 1, "DEP-003",
                                            f"first-batch card `{member}` depends on "
                                            f"`{pre}` which is not in the first batch"))
        for card_name in graph:
            if card_name not in existing and card_name not in planned_cards:
                diags.append(Diagnostic("ERROR", dep_file, 1, "DEP-004",
                                        f"card `{card_name}` declared in "
                                        f"_dependency_order.md but file does not exist on disk"))
        for card_name in sorted(existing - all_cards):
            diags.append(Diagnostic("ERROR", dep_file, 1, "DEP-005",
                                    f"card `{card_name}` exists on disk but is not "
                                    f"declared in _dependency_order.md; every "
                                    f"deliverable card must appear in the prerequisite DAG"))
    return diags


def _find_cycle(graph: dict[str, list[str]]) -> Optional[list[str]]:
    WHITE, GRAY, BLACK = 0, 1, 2
    color: dict[str, int] = {n: WHITE for n in graph}

    def visit(n: str, stack: list[str]) -> Optional[list[str]]:
        if color.get(n, WHITE) == GRAY:
            i = stack.index(n) if n in stack else 0
            return stack[i:] + [n]
        if color.get(n, WHITE) == BLACK:
            return None
        color[n] = GRAY
        stack.append(n)
        for v in graph.get(n, []):
            res = visit(v, stack)
            if res:
                return res
        stack.pop()
        color[n] = BLACK
        return None

    for n in list(graph):
        res = visit(n, [])
        if res:
            return res
    return None


def check_primitives(repo_root: Path) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    knowledge_root = repo_root / ".claude" / "knowledge"
    primitive_files = list(knowledge_root.rglob("_diagram_primitives.md"))
    primitives: dict[str, str] = {}
    for prim_file in sorted(primitive_files):
        text = prim_file.read_text(encoding="utf-8")
        for m in re.finditer(
            r"<!--\s*primitive:\s*([\w-]+)\s*-->\s*\n```[a-zA-Z]*\n(.*?)\n```",
            text, re.DOTALL,
        ):
            name = m.group(1).strip()
            block = m.group(2)
            primitives[name] = _normalize_diagram(block)
            for line in block.splitlines():
                if len(line) > 80:
                    diags.append(Diagnostic("ERROR", prim_file, 1, "PRIM-001",
                                            f"primitive `{name}` exceeds 80 columns: line `{line[:60]}...`"))
                    break
    for sub in sorted(knowledge_root.iterdir()):
        if not sub.is_dir():
            continue
        for card in sub.glob("*.md"):
            if _is_auxiliary_file(card):
                continue
            text = card.read_text(encoding="utf-8")
            for m in re.finditer(r"```([a-zA-Z]*)\n(.*?)\n```", text, re.DOTALL):
                lang = m.group(1).lower()
                block = m.group(2)
                if lang in BANNED_FENCE_LANGS:
                    diags.append(Diagnostic("ERROR", card, 1, "PRIM-006",
                                            f"fenced block language `{lang}` is a banned "
                                            f"image/diagram generator (Critical Rule 3 / "
                                            f"`_style_guide.md`: ASCII diagrams only); "
                                            f"replace with a hand-drawn ASCII block"))
                    continue
                lines = block.splitlines()
                first_line = lines[0].strip() if lines else ""
                comment_match = re.match(
                    r"<!--\s*primitive:\s*([\w-]+)\s+source:\s*[\w./_-]+\s*-->", first_line
                )
                for line in lines:
                    if len(line) > 80:
                        diags.append(Diagnostic("ERROR", card, 1, "PRIM-003",
                                                f"diagram line exceeds 80 columns: "
                                                f"`{line[:60]}...` (col={len(line)})"))
                        break
                if comment_match:
                    name = comment_match.group(1).strip()
                    if name not in primitives:
                        diags.append(Diagnostic("ERROR", card, 1, "PRIM-004",
                                                f"card claims primitive `{name}` but no such "
                                                f"primitive exists in _diagram_primitives.md"))
                        continue
                    body_norm = _normalize_diagram("\n".join(lines[1:]))
                    if body_norm != primitives[name]:
                        detail = "empty body" if not body_norm else "drift"
                        diags.append(Diagnostic("ERROR", card, 1, "PRIM-005",
                                                f"card primitive-instantiation `{name}` "
                                                f"diverges from canonical primitive ({detail})"))
                    continue
                norm = _normalize_diagram(block)
                for name, prim_norm in primitives.items():
                    if norm and norm == prim_norm:
                        diags.append(Diagnostic("ERROR", card, 1, "PRIM-002",
                                                f"diagram block hash matches primitive `{name}` "
                                                f"but lacks instantiation comment "
                                                f"`<!-- primitive: {name} source: _diagram_primitives.md -->`"))
                        break
    return diags


def _normalize_diagram(block: str) -> str:
    norm = re.sub(r"\s+", "", block)
    return hashlib.sha256(norm.encode("utf-8")).hexdigest() if norm else ""


_RULE_ID_RE = re.compile(r"^Rule ID:\s*([A-Z][A-Z0-9_-]*)\s*$", re.MULTILINE)
_EXTENDS_RE = re.compile(
    r"^Extends:\s*([^\n]+?)\s*$", re.MULTILINE
)
_OVERRIDES_HEADER_RE = re.compile(r"^##\s+Overrides\s*$", re.MULTILINE)


def _load_shared_rule_ids(shared_path: Path) -> set[str]:
    if not shared_path.exists():
        return set()
    text = shared_path.read_text(encoding="utf-8")
    return set(_RULE_ID_RE.findall(text))


def _parse_overrides_table(text: str) -> list[tuple[int, list[str]]]:
    """Return (line_no, [Rule ID, Override Text, Rationale]) for each data row.

    Looks for the `## Overrides` heading; collects pipe-table rows after it
    until a blank line or the next H2 heading. The first table row is the
    column header (`| Rule ID | Override Text | Rationale |`); the second
    row is the markdown separator (`|------|------|------|`); subsequent rows
    are data. Cells are returned without backticks.
    """
    out: list[tuple[int, list[str]]] = []
    m = _OVERRIDES_HEADER_RE.search(text)
    if not m:
        return out
    after = text[m.end():]
    line_no = text[:m.end()].count("\n") + 1
    in_table = False
    seen_separator = False
    for offset_line in after.splitlines():
        line_no += 1
        s = offset_line.strip()
        if s.startswith("##") and offset_line.lstrip().startswith("##"):
            break
        if not s:
            if in_table:
                break
            continue
        if not s.startswith("|"):
            if in_table:
                break
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if not in_table:
            in_table = True
            continue
        if not seen_separator and all(set(c) <= set("-: ") for c in cells):
            seen_separator = True
            continue
        clean = [c.strip("`").strip() for c in cells]
        out.append((line_no, clean))
    return out


_ROLE_MAP_ACTIVATED_SUBCORPORA = {
    "01_quantitative_methods": "qm",
    "02_economics": "ec",
    "03_financial_reporting_analysis": "fra",
    "05_equity": "eq",
    "06_fixed_income_and_credit": "fi",
    "07_derivatives_and_volatility": "deriv",
    "08_convertible_bonds": "cb",
    "09_portfolio_management_and_asset_pricing": "pm",
    "10_behavioral_finance": "be",
    "11_risk_management": "rm",
    "17_cross_cutting": "cc",
}
_ROLE_MAP_AUX_BASENAMES = frozenset({
    "README.md", "INDEX.md",
})
_ROLE_MAP_AUX_PREFIX = "_"  # any basename starting with `_` is auxiliary
# Row-restricted parser: only rows starting with `|` whose first or second
# pipe-delimited cell contains a backticked `<prefix>-name.md` filename are
# interpreted as card-mapping rows. The first-cell case is the canonical
# row format (e.g., `| \`fi-foo.md\` | ...`); the second-cell case
# accommodates the `| <row#> | \`fra-name.md\` | ...` shape used by some
# role maps. Prose mentions of card-like tokens outside table rows do NOT
# trigger SCOPE diagnostics.
def _role_map_row_card_token(line: str, card_prefix: str):
    """Extract the card-stem token from a role-map row, or return None.

    Returns ``(card_stem, source_column_index)`` where
    ``source_column_index`` is 1-based among the pipe-delimited cells of
    the row. The stem is normalized by stripping an optional `.md`
    suffix so that `fi-foo.md` and `fi-foo` map to the same key.
    """
    stripped = line.lstrip()
    if not stripped.startswith("|"):
        return None
    cells = stripped.split("|")
    token_re = re.compile(
        rf"`({re.escape(card_prefix)}-[A-Za-z][\w\-]*(?:\.md)?)`"
    )
    for col_idx in (1, 2):
        if col_idx >= len(cells):
            break
        cell = cells[col_idx]
        m = token_re.search(cell)
        if m:
            stem = m.group(1)
            if stem.endswith(".md"):
                stem = stem[:-3]
            return stem, col_idx
    return None


def check_role_maps(repo_root: Path) -> list[Diagnostic]:
    """Validate `_source_role_map.md` <-> card-set symmetry across
    closed subcorpora. Emits SCOPE-001 / SCOPE-002 / SCOPE-003.

    SCOPE-001: a card on disk under a closed subcorpus has no row in that
    subcorpus's `_source_role_map.md`.
    SCOPE-002: a row in `_source_role_map.md` references a card filename
    that does not exist on disk in that subcorpus.
    SCOPE-003: two rows in the same `_source_role_map.md` share the same
    card-filename key (duplicate).

    Parser scope: only rows whose FIRST column contains a backticked `*.md`
    filename are interpreted as card-mapping rows. Reading-scope tables
    (`| Reading | Title | ... |`) and boundary-deferral tables
    (`| Pt.II | future-01 QM | ... |`) are skipped.

    Activation: this function is called by `main()` when (a) `--check-role-
    maps` is explicit OR (b) default whole-repo lint mode is in effect.
    Path-specific lint runs (single file or temp tree) do NOT trigger it
    unless `--check-role-maps` is explicit.
    """
    diags: list[Diagnostic] = []
    knowledge_root = repo_root / ".claude" / "knowledge"
    if not knowledge_root.is_dir():
        return diags
    for sub_name, card_prefix in _ROLE_MAP_ACTIVATED_SUBCORPORA.items():
        sub_dir = knowledge_root / sub_name
        if not sub_dir.is_dir():
            continue
        role_map = sub_dir / "_source_role_map.md"
        if not role_map.is_file():
            diags.append(Diagnostic("ERROR", role_map, 1, "SCOPE-001",
                                    f"subcorpus `{sub_name}` is in the "
                                    f"role-map activation set but has "
                                    f"no `_source_role_map.md` file; closed "
                                    f"verticals must declare a role map "
                                    f"covering every authored card"))
            continue
        try:
            text = role_map.read_text(encoding="utf-8")
        except OSError as exc:
            diags.append(Diagnostic("ERROR", role_map, 1, "SCOPE-001",
                                    f"`_source_role_map.md` is unreadable: {exc}"))
            continue
        # Row-restricted scan: only rows starting with `|` whose first or
        # second pipe-delimited cell contains a backticked card filename
        # are interpreted as card-mapping rows. Prose mentions outside
        # table rows are ignored entirely.
        map_cards: dict[str, list[int]] = {}
        for idx, raw_line in enumerate(text.splitlines(), start=1):
            result = _role_map_row_card_token(raw_line, card_prefix)
            if result is None:
                continue
            stem, _col = result
            map_cards.setdefault(stem, []).append(idx)
        # SCOPE-003: duplicate-row detection. A card-stem appearing as the
        # first-or-second-column token in two or more table rows of the
        # same role map signals a per-card-table duplicate.
        for stem, line_list in map_cards.items():
            if len(line_list) > 1:
                diags.append(Diagnostic("ERROR", role_map, line_list[1],
                                        "SCOPE-003",
                                        f"card `{stem}` appears as a "
                                        f"card-mapping token in "
                                        f"`_source_role_map.md` more than "
                                        f"once (table rows at lines "
                                        f"{', '.join(str(n) for n in line_list)}); "
                                        f"every card-mapping row's card-"
                                        f"stem key must be unique within "
                                        f"a single role map"))
        on_disk_card_stems: set[str] = set()
        on_disk_card_files: dict[str, str] = {}  # stem -> filename
        for entry in sub_dir.iterdir():
            if not entry.is_file():
                continue
            if entry.suffix != ".md":
                continue
            name = entry.name
            if name.startswith(_ROLE_MAP_AUX_PREFIX):
                continue
            if name in _ROLE_MAP_AUX_BASENAMES:
                continue
            stem = name[:-3] if name.endswith(".md") else name
            on_disk_card_stems.add(stem)
            on_disk_card_files[stem] = name
        mapped_stems = set(map_cards.keys())
        # SCOPE-001: cards on disk but missing from the role map.
        for stem in sorted(on_disk_card_stems - mapped_stems):
            card_path = sub_dir / on_disk_card_files[stem]
            diags.append(Diagnostic("ERROR", card_path, 1, "SCOPE-001",
                                    f"card `{on_disk_card_files[stem]}` "
                                    f"exists in subcorpus `{sub_name}` but "
                                    f"is NOT mentioned in `_source_role_map.md`; "
                                    f"every closed-vertical card must appear "
                                    f"by name (with or without `.md` suffix) "
                                    f"in the role map"))
        # SCOPE-002: role-map mentions a card that does not exist on disk.
        for stem in sorted(mapped_stems - on_disk_card_stems):
            diags.append(Diagnostic("ERROR", role_map, map_cards[stem][0],
                                    "SCOPE-002",
                                    f"`_source_role_map.md` mentions card "
                                    f"`{stem}` (or `{stem}.md`) which does "
                                    f"not exist under `{sub_name}/`; map "
                                    f"references must point to real on-disk "
                                    f"cards"))
    return diags


def check_style_guide(repo_root: Path) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    knowledge_root = repo_root / ".claude" / "knowledge"
    required = [
        "## Rigor Density Ceiling",
        "## ASCII Diagram Complexity",
        "## Citation Density Rule",
        "## Prohibited Patterns",
        "## Positive Exemplar",
        "## Negative Exemplar",
    ]
    shared_path = knowledge_root / "_style_guide_common.md"
    shared_resolved = shared_path.resolve()
    shared_rule_ids: set[str] = set()
    if not shared_path.exists():
        diags.append(Diagnostic("ERROR", shared_path, 1, "STYLE-001",
                                f"shared style guide `{shared_path}` is missing; "
                                f"AC-15 requires `_style_guide_common.md` to "
                                f"exist before any per-topic guide can extend it"))
    else:
        try:
            shared_text = shared_path.read_text(encoding="utf-8")
        except OSError as exc:
            diags.append(Diagnostic("ERROR", shared_path, 1, "STYLE-001",
                                    f"shared style guide is unreadable: {exc}"))
            shared_text = ""
        for sec in required:
            if sec not in shared_text:
                diags.append(Diagnostic("ERROR", shared_path, 1, "STYLE-001",
                                        f"shared style guide missing required "
                                        f"subsection `{sec}`"))
        shared_rule_ids = set(_RULE_ID_RE.findall(shared_text))
        if not shared_rule_ids:
            diags.append(Diagnostic("ERROR", shared_path, 1, "STYLE-001",
                                    f"shared style guide declares zero "
                                    f"`Rule ID:` values; per-topic Overrides "
                                    f"tables would have nothing to reference"))

    for sg in sorted(knowledge_root.rglob("_style_guide.md")):
        text = sg.read_text(encoding="utf-8")
        m = _EXTENDS_RE.search(text)
        if not m:
            diags.append(Diagnostic("ERROR", sg, 1, "STYLE-002",
                                    "per-topic `_style_guide.md` lacks `Extends:` "
                                    "declaration; must declare "
                                    "`Extends: ../_style_guide_common.md` in the "
                                    "preamble"))
        else:
            extends_target = m.group(1).strip()
            target_path = (sg.parent / extends_target).resolve()
            if target_path != shared_resolved:
                diags.append(Diagnostic("ERROR", sg, 1, "STYLE-002",
                                        f"`Extends: {extends_target}` does not "
                                        f"resolve to the shared guide "
                                        f"({shared_resolved}); per-topic guides "
                                        f"must extend the cross-cutting style "
                                        f"guide"))
            elif not target_path.exists():
                diags.append(Diagnostic("ERROR", sg, 1, "STYLE-002",
                                        f"`Extends: {extends_target}` resolves to "
                                        f"`{target_path}` but that file does not "
                                        f"exist on disk"))
        if not _OVERRIDES_HEADER_RE.search(text):
            continue
        rows = _parse_overrides_table(text)
        for line_no, cells in rows:
            if len(cells) < 3:
                diags.append(Diagnostic("ERROR", sg, line_no, "STYLE-003",
                                        f"`## Overrides` row has fewer than 3 "
                                        f"columns (expected `Rule ID | Override "
                                        f"Text | Rationale`): {cells}"))
                continue
            rule_id, _, rationale = cells[0], cells[1], cells[2]
            if rule_id and rule_id not in shared_rule_ids:
                diags.append(Diagnostic("ERROR", sg, line_no, "STYLE-003",
                                        f"`## Overrides` references unknown "
                                        f"shared rule ID `{rule_id}`; declared "
                                        f"shared IDs are "
                                        f"{sorted(shared_rule_ids) if shared_rule_ids else '∅'}"))
            if not rationale:
                diags.append(Diagnostic("ERROR", sg, line_no, "STYLE-003",
                                        f"`## Overrides` row for rule `{rule_id}` "
                                        f"has empty rationale; every override must "
                                        f"document why the per-topic value differs "
                                        f"from the shared default"))
    return diags



# Cross-module dependencies (imported at end; see module docstring for the
# partial-import rationale).
from lint_cards import (  # noqa: E402, F401
    Diagnostic,
    BANNED_FENCE_LANGS,
    _walk_cards,
    _card_subcorpus,
    _parse_dep_graph,
    _load_source_matrix,
    _is_auxiliary_file,
)
