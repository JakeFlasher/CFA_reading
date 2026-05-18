#!/usr/bin/env python3
"""Validate `_corpus_planning/06_rule_registry.md` (AC-18).

Contract:

- Every shared `Rule ID:` declaration in
  `.claude/knowledge/_style_guide_common.md` has at least one row in the
  registry's `## Registry` table.
- Every `automatic` row names a diagnostic code that appears as the
  fourth positional argument of a `Diagnostic(...)` call in
  `scripts/kb/lint_cards.py` (grep-resolved by literal `"<code>"`
  token).
- Every `human-review-only` row carries a non-empty rationale.
- Every row carries a Rule ID that exists in the shared style guide.
  Per-topic-only rules are out of scope (handled by per-topic guides
  and their own diagnostics).

Exit codes:
    0  registry valid
    1  at least one violation
    2  usage error
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


_RULE_ID_RE = re.compile(r"^Rule ID:\s*([A-Z][A-Z0-9_-]*)\s*$", re.MULTILINE)
_REGISTRY_HEADER_RE = re.compile(r"^##\s+Registry\s*$", re.MULTILINE)
_NEXT_HEADING_RE = re.compile(r"^##\s+", re.MULTILINE)

EXPECTED_COLUMNS = ["Rule ID", "Source", "Enforcement", "Diagnostic Code",
                    "Rationale", "Last Audit"]
EXPECTED_COLUMN_COUNT = len(EXPECTED_COLUMNS)


def _load_shared_rule_ids(shared_path: Path) -> set[str]:
    if not shared_path.exists():
        return set()
    text = shared_path.read_text(encoding="utf-8")
    return set(_RULE_ID_RE.findall(text))


def _registry_section(text: str) -> tuple[int, int]:
    """Return (start_line, end_line) of the `## Registry` section."""
    m = _REGISTRY_HEADER_RE.search(text)
    if not m:
        return (1, len(text.splitlines()) + 1)
    start_offset = m.end()
    nxt = _NEXT_HEADING_RE.search(text, start_offset)
    end_offset = nxt.start() if nxt else len(text)
    return (text[:start_offset].count("\n") + 1,
            text[:end_offset].count("\n") + 1)


def _is_separator_row(cells: list[str]) -> bool:
    return all(c and set(c) <= set("-: ") for c in cells)


def _is_header_row(cells: list[str]) -> bool:
    if not cells:
        return False
    return cells[0].strip() == "Rule ID"


def _parse_registry_rows(
    registry_path: Path,
) -> tuple[list[tuple[int, list[str]]], list[tuple[int, int]]]:
    """Return ((line_no, cells) data rows, (line_no, cell_count) malformed rows)."""
    data: list[tuple[int, list[str]]] = []
    malformed: list[tuple[int, int]] = []
    if not registry_path.exists():
        return data, malformed
    text = registry_path.read_text(encoding="utf-8")
    start_line, end_line = _registry_section(text)
    for line_no, line in enumerate(text.splitlines(), start=1):
        if line_no < start_line or line_no >= end_line:
            continue
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().split("|")[1:-1]]
        if not cells:
            continue
        if _is_header_row(cells) or _is_separator_row(cells):
            continue
        first = cells[0].strip().strip("`").strip()
        if not first or first.startswith("---"):
            continue
        if len(cells) != EXPECTED_COLUMN_COUNT:
            malformed.append((line_no, len(cells)))
            continue
        data.append((line_no, [c.strip().strip("`").strip() for c in cells]))
    return data, malformed


def _diagnostic_codes_in_linter(linter_path: Path) -> set[str]:
    """Extract every diagnostic code that appears as a quoted string literal
    in the linter source.

    Diagnostic codes are project-conventional `[A-Z]{2,}(-?\\d+)?` tokens
    (e.g. `DENS-001`, `FM001`, `CITE-012`, `STYLE-003`). Searching for
    quoted-literal occurrences is more robust than positional-argument
    parsing because `Diagnostic(...)` calls may span multiple lines and the
    third argument can be an arbitrary expression like `line_offsets[idx]`.

    Scans `lint_cards.py` plus every sibling `_lint_*.py` module under the
    same directory (the v11 Round-0 split moved gate-check functions into
    `_lint_misc_gates.py` and `_lint_doc_overview.py` to keep each file
    under the 2000-line modularity limit; diagnostic codes instantiated in
    those siblings are part of the linter's surface).
    """
    pattern = re.compile(r"\"([A-Z]{2,}-?\d+)\"")
    codes: set[str] = set()
    candidate_paths = [linter_path]
    if linter_path.exists():
        for sibling in sorted(linter_path.parent.glob("_lint_*.py")):
            candidate_paths.append(sibling)
    for path in candidate_paths:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        codes.update(pattern.findall(text))
    return codes


def _check(repo_root: Path) -> list[str]:
    diags: list[str] = []
    shared_path = repo_root / ".claude" / "knowledge" / "_style_guide_common.md"
    registry_path = repo_root / "_corpus_planning" / "06_rule_registry.md"
    linter_path = repo_root / "scripts" / "kb" / "lint_cards.py"

    if not registry_path.exists():
        diags.append(f"{registry_path}: registry file not found (AC-18 requires it)")
        return diags
    if not shared_path.exists():
        diags.append(f"{shared_path}: shared style guide not found "
                     f"(prerequisite for the rule-registry contract)")
        return diags

    shared_rule_ids = _load_shared_rule_ids(shared_path)
    if not shared_rule_ids:
        diags.append(f"{shared_path}: no `Rule ID:` declarations found "
                     f"(prerequisite for the rule-registry contract)")

    rows, malformed = _parse_registry_rows(registry_path)
    for line_no, cell_count in malformed:
        diags.append(
            f"{registry_path}:{line_no}: registry data row has {cell_count} "
            f"column(s) but the schema requires exactly "
            f"{EXPECTED_COLUMN_COUNT} ({' | '.join(EXPECTED_COLUMNS)})"
        )

    declared_codes = _diagnostic_codes_in_linter(linter_path)
    rule_ids_in_registry: set[str] = set()
    for line_no, cells in rows:
        rule_id, source, enforcement, code, rationale, _last = cells
        rule_ids_in_registry.add(rule_id)
        if rule_id not in shared_rule_ids:
            diags.append(
                f"{registry_path}:{line_no}: row references rule ID "
                f"`{rule_id}` not declared in `_style_guide_common.md`"
            )
        if enforcement == "automatic":
            if not code or code in ("-", "n/a", "none"):
                diags.append(
                    f"{registry_path}:{line_no}: `automatic` row for rule "
                    f"`{rule_id}` lacks a diagnostic code"
                )
            elif code not in declared_codes:
                diags.append(
                    f"{registry_path}:{line_no}: `automatic` row for rule "
                    f"`{rule_id}` names diagnostic code `{code}` which is "
                    f"NOT instantiated in `scripts/kb/lint_cards.py` "
                    f"(no `Diagnostic(\"...\", ..., ..., \"{code}\", ...)` "
                    f"call found)"
                )
        elif enforcement == "human-review-only":
            if not rationale or rationale in ("-", "n/a", "none"):
                diags.append(
                    f"{registry_path}:{line_no}: `human-review-only` row "
                    f"for rule `{rule_id}` has empty rationale; every "
                    f"non-automatic rule must explain why no machine "
                    f"check exists"
                )
        else:
            diags.append(
                f"{registry_path}:{line_no}: enforcement value "
                f"`{enforcement}` is invalid; must be `automatic` or "
                f"`human-review-only`"
            )

    missing = shared_rule_ids - rule_ids_in_registry
    for rule_id in sorted(missing):
        diags.append(
            f"{registry_path}: shared `Rule ID: {rule_id}` declared in "
            f"`{shared_path}` has no row in the registry; every shared "
            f"rule must be either `automatic` or `human-review-only`"
        )
    return diags


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--root", default=".", help="Repo root (default: cwd).")
    args = parser.parse_args()
    repo_root = Path(args.root).resolve()
    diags = _check(repo_root)
    for d in diags:
        print(d)
    if diags:
        print(f"\n{len(diags)} violation(s)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
