#!/usr/bin/env python3
"""Validate `_corpus_planning/05_source_matrix.md` (AC-2 + AC-14 negative tests).

Rejects (default):

- Rows marked `quotable: yes` whose `path` does not resolve on disk.
- Rows marked `quotable: yes` with empty `source_sha256` (use
  `--allow-missing-sha` to opt out).
- Recorded `source_sha256` that is not 64 hex characters.
- `source_sha256` that disagrees with the on-disk file's actual SHA256
  (case-insensitive comparison).
- Rows whose `subcorpora` cell is empty.
- Rows whose `subcorpora` cell contains a value outside the 17-area
  enum (`01`..`17` per `_corpus_planning/02_recommended_books.md`).

Exit codes:
    0  every row valid
    1  at least one violation
    2  usage error
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path


VALID_SUBCORPORA = {f"{n:02d}" for n in range(1, 18)}


def _parse_subcorpora(cell: str) -> list[str]:
    """Tokenize a `subcorpora` cell. Tokens are comma- or whitespace-separated.

    Backticks and surrounding whitespace are stripped from the cell first.
    Empty cells return an empty list (the caller decides whether that is a
    violation).
    """
    raw = cell.strip().strip("`").strip()
    if not raw:
        return []
    return [tok for tok in re.split(r"[,\s]+", raw) if tok]


EXPECTED_COLUMN_COUNT = 10


def _is_separator_row(cells: list[str]) -> bool:
    """A markdown table separator row: every cell is dashes/colons/spaces."""
    return all(c and set(c) <= set("-: ") for c in cells)


def _is_header_row(cells: list[str]) -> bool:
    """The header row's first cell is exactly `path`."""
    if not cells:
        return False
    first = cells[0].strip().strip("`").strip()
    return first == "path"


_MATRIX_HEADER_RE = re.compile(r"^##\s+Matrix\s*$", re.MULTILINE)
_NEXT_HEADING_RE = re.compile(r"^##\s+", re.MULTILINE)


def _matrix_section_lines(text: str) -> tuple[int, int]:
    """Return (start_line, end_line) of the `## Matrix` section (1-indexed).

    The matrix table is whatever pipe-table appears after the `## Matrix`
    heading and before the next H2 heading. Tables in the preamble (e.g. the
    Volume scopes table inside `## Matrix preamble`) are deliberately
    excluded.
    """
    m = _MATRIX_HEADER_RE.search(text)
    if not m:
        return (1, len(text.splitlines()) + 1)
    start_offset = m.end()
    nxt = _NEXT_HEADING_RE.search(text, start_offset)
    end_offset = nxt.start() if nxt else len(text)
    start_line = text[:start_offset].count("\n") + 1
    end_line = text[:end_offset].count("\n") + 1
    return (start_line, end_line)


def _load_matrix_rows(
    matrix_path: Path,
) -> tuple[list[tuple[int, dict]], list[tuple[int, int]]]:
    """Return ((line_no, row) pairs, (line_no, cell_count) malformed rows).

    A "malformed row" is a pipe-table data row in the `## Matrix` section
    whose cell count is not exactly `EXPECTED_COLUMN_COUNT`. Header and
    separator rows are excluded. Empty `path` cells are excluded. Tables
    outside the `## Matrix` section (e.g. the volume-scopes table in the
    preamble) are not parsed.
    """
    out: list[tuple[int, dict]] = []
    malformed: list[tuple[int, int]] = []
    if not matrix_path.exists():
        return out, malformed
    text = matrix_path.read_text(encoding="utf-8")
    section_start, section_end = _matrix_section_lines(text)
    for line_no, line in enumerate(text.splitlines(), start=1):
        if line_no < section_start or line_no >= section_end:
            continue
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().split("|")[1:-1]]
        if not cells:
            continue
        if _is_header_row(cells) or _is_separator_row(cells):
            continue
        path_cell = cells[0].strip()
        if path_cell.startswith("`") and path_cell.endswith("`"):
            path_cell = path_cell[1:-1]
        if not path_cell or path_cell.startswith("---"):
            continue
        if len(cells) != EXPECTED_COLUMN_COUNT:
            malformed.append((line_no, len(cells)))
            continue
        out.append((line_no, {
            "path": path_cell,
            "format": cells[1],
            "edition": cells[2],
            "audit_rating": cells[3],
            "citation_method": cells[4],
            "quotable": cells[5],
            "primary_or_supporting": cells[6],
            "cfa_relevance_hint": cells[7],
            "source_sha256": cells[8].strip("`"),
            "subcorpora_raw": cells[9],
            "subcorpora": _parse_subcorpora(cells[9]),
        }))
    return out, malformed


_HEX_RE = re.compile(r"^[0-9a-f]{64}$", re.IGNORECASE)


def _check(matrix_path: Path, repo_root: Path, allow_missing_sha: bool) -> list[str]:
    rows, malformed = _load_matrix_rows(matrix_path)
    diags: list[str] = []
    for line_no, cell_count in malformed:
        diags.append(
            f"{matrix_path}:{line_no}: matrix data row has {cell_count} "
            f"column(s) but the AC-14 schema requires exactly "
            f"{EXPECTED_COLUMN_COUNT} (path | format | edition | audit_rating "
            f"| citation_method | quotable | primary_or_supporting | "
            f"cfa_relevance_hint | source_sha256 | subcorpora). Every row "
            f"must declare every column, including `subcorpora`"
        )
    if not rows and not malformed:
        diags.append(f"{matrix_path}: contains no parseable rows")
        return diags
    for line_no, row in rows:
        path_cell = row["path"]
        subcorpora = row["subcorpora"]
        if not subcorpora:
            diags.append(
                f"{matrix_path}:{line_no}: row `{path_cell}` has empty "
                f"`subcorpora` — every row must list at least one "
                f"two-digit topic number (01..17) authorized to cite it"
            )
        else:
            invalid = [tok for tok in subcorpora if tok not in VALID_SUBCORPORA]
            if invalid:
                diags.append(
                    f"{matrix_path}:{line_no}: row `{path_cell}` has "
                    f"`subcorpora` value(s) outside the 17-area enum: "
                    f"{', '.join(repr(t) for t in invalid)}; allowed "
                    f"tokens are 01..17"
                )
        quotable = row["quotable"].strip().lower()
        sha = row["source_sha256"].strip()
        if quotable == "yes":
            full = repo_root / path_cell
            if not full.exists():
                diags.append(
                    f"{matrix_path}:{line_no}: row marked `quotable: yes` but path "
                    f"does not exist on disk: `{path_cell}`"
                )
                continue
            if not sha:
                if not allow_missing_sha:
                    diags.append(
                        f"{matrix_path}:{line_no}: `quotable: yes` row missing "
                        f"`source_sha256` — every quotable row must record a "
                        f"64-hex SHA256 (use --allow-missing-sha to opt out)"
                    )
                continue
            if not _HEX_RE.match(sha):
                diags.append(
                    f"{matrix_path}:{line_no}: `source_sha256: {sha[:16]}...` "
                    f"is not 64 hex chars"
                )
                continue
            actual = hashlib.sha256(full.read_bytes()).hexdigest()
            if actual.lower() != sha.lower():
                diags.append(
                    f"{matrix_path}:{line_no}: `source_sha256` mismatch for "
                    f"`{path_cell}` — recorded `{sha[:16]}...` but on-disk file "
                    f"hashes to `{actual[:16]}...`"
                )
        elif quotable == "no":
            if sha and not _HEX_RE.match(sha):
                diags.append(
                    f"{matrix_path}:{line_no}: `quotable: no` row carries malformed "
                    f"`source_sha256`: `{sha[:16]}...`"
                )
    return diags


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=".", help="Repo root (default: cwd)")
    parser.add_argument("--matrix",
                        default="_corpus_planning/05_source_matrix.md",
                        help="Source-matrix path relative to --root.")
    parser.add_argument("--allow-missing-sha", action="store_true",
                        help="Allow quotable rows that have an empty source_sha256 "
                             "(default: empty SHA on quotable:yes is an error).")
    args = parser.parse_args()

    repo_root = Path(args.root).resolve()
    matrix_path = repo_root / args.matrix
    if not matrix_path.exists():
        print(f"error: source matrix not found: {matrix_path}", file=sys.stderr)
        return 2
    diags = _check(matrix_path, repo_root, args.allow_missing_sha)
    for d in diags:
        print(d)
    if diags:
        print(f"\n{len(diags)} violation(s)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
