#!/usr/bin/env python3
"""Tests for `scripts/kb/check_source_matrix.py` (AC-2 + AC-14 negative tests).

Covers:
- A row marked `quotable: yes` with a missing on-disk path is rejected.
- A malformed (non-64-hex) `source_sha256` is rejected.
- A `source_sha256` that disagrees with the on-disk file is rejected.
- A row with empty `subcorpora` is rejected (AC-14).
- A row with `subcorpora` outside the 17-area enum is rejected (AC-14).
- A clean matrix (with `subcorpora` populated) passes.

Run from repo root:

    python3 scripts/kb/tests/test_check_source_matrix.py
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]


def _write_repo(tmp: Path,
                matrix_rows: list[tuple[str, str, str, str]]) -> Path:
    """Build a minimal repo with (path, quotable, sha, subcorpora) rows."""
    (tmp / "_corpus_planning").mkdir()
    head = textwrap.dedent("""
        # source matrix (test)

        | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
        |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
        """).strip()
    rows_text = "\n".join(
        f"| `{p}` | PDF | testfix | GOOD | `pp.<N-M>` | {q} | primary | extension | `{s}` | {sub} |"
        for (p, q, s, sub) in matrix_rows
    )
    (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(
        head + "\n" + rows_text + "\n", encoding="utf-8",
    )
    return tmp


def _run(repo_root: Path, *args: str) -> int:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "kb" / "check_source_matrix.py"),
         "--root", str(repo_root), *args],
        check=False, capture_output=True, text=True,
    )
    return proc.returncode


def _check_clean_matrix_passes() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 sample"
        sha = hashlib.sha256(body).hexdigest()
        path = "Convertible_Bonds/test/sample.pdf"
        (tmp / "Convertible_Bonds" / "test").mkdir(parents=True)
        (tmp / path).write_bytes(body)
        _write_repo(tmp, [(path, "yes", sha, "08")])
        return _run(tmp) == 0


def _check_missing_path_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 sample"
        sha = hashlib.sha256(body).hexdigest()
        path = "Convertible_Bonds/missing/file.pdf"
        _write_repo(tmp, [(path, "yes", sha, "08")])
        return _run(tmp) == 1


def _check_malformed_sha_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 sample"
        path = "Convertible_Bonds/test/sample.pdf"
        (tmp / "Convertible_Bonds" / "test").mkdir(parents=True)
        (tmp / path).write_bytes(body)
        _write_repo(tmp, [(path, "yes", "deadbeef", "08")])
        return _run(tmp) == 1


def _check_sha_mismatch_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 actual"
        recorded = hashlib.sha256(b"%PDF-1.4 different").hexdigest()
        path = "Convertible_Bonds/test/sample.pdf"
        (tmp / "Convertible_Bonds" / "test").mkdir(parents=True)
        (tmp / path).write_bytes(body)
        _write_repo(tmp, [(path, "yes", recorded, "08")])
        return _run(tmp) == 1


def _check_quotable_no_row_passes_without_sha() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        path = "Convertible_Bonds/test/blacklisted.epub"
        _write_repo(tmp, [(path, "no", "", "08")])
        return _run(tmp) == 0


def _check_empty_subcorpora_rejected() -> bool:
    """AC-14 negative test: a row with empty subcorpora cell is rejected."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 sample"
        sha = hashlib.sha256(body).hexdigest()
        path = "Convertible_Bonds/test/sample.pdf"
        (tmp / "Convertible_Bonds" / "test").mkdir(parents=True)
        (tmp / path).write_bytes(body)
        _write_repo(tmp, [(path, "yes", sha, "")])
        return _run(tmp) == 1


def _check_invalid_subcorpora_enum_rejected() -> bool:
    """AC-14 negative test: a row with subcorpora outside 01..17 is rejected."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 sample"
        sha = hashlib.sha256(body).hexdigest()
        path = "Convertible_Bonds/test/sample.pdf"
        (tmp / "Convertible_Bonds" / "test").mkdir(parents=True)
        (tmp / path).write_bytes(body)
        _write_repo(tmp, [(path, "yes", sha, "99")])
        return _run(tmp) == 1


def _check_multi_subcorpora_passes() -> bool:
    """AC-14 positive test: a row authorized for multiple subcorpora passes."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 hull-like"
        sha = hashlib.sha256(body).hexdigest()
        path = "Convertible_Bonds/test/multi.pdf"
        (tmp / "Convertible_Bonds" / "test").mkdir(parents=True)
        (tmp / path).write_bytes(body)
        _write_repo(tmp, [(path, "yes", sha, "06, 07, 08")])
        return _run(tmp) == 0


def _check_mixed_schema_legacy_row_rejected() -> bool:
    """AC-14 strict-row-shape: a matrix that mixes a valid 10-column row with
    a legacy 9-column row (no `subcorpora` cell) must be rejected. Otherwise
    a stale row inherited from before the AC-14 schema would silently pass
    and undermine the AC-14 closure gate."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 mixed-schema"
        sha = hashlib.sha256(body).hexdigest()
        valid_path = "Convertible_Bonds/test/valid.pdf"
        legacy_path = "Convertible_Bonds/test/legacy.pdf"
        (tmp / "Convertible_Bonds" / "test").mkdir(parents=True)
        (tmp / valid_path).write_bytes(body)
        (tmp / legacy_path).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        # Hand-build a matrix where one row is the new 10-col schema and
        # another is the legacy 9-col schema (missing the `subcorpora` cell).
        head = (
            "# matrix (mixed-schema test)\n\n"
            "| path | format | edition | audit_rating | citation_method | "
            "quotable | primary_or_supporting | cfa_relevance_hint | "
            "source_sha256 | subcorpora |\n"
            "|------|--------|---------|--------------|-----------------|"
            "----------|------------------------|---------------------|"
            "---------------|------------|\n"
        )
        valid_row = (
            f"| `{valid_path}` | PDF | testfix | GOOD | `pp.<N-M>` | yes "
            f"| primary | extension | `{sha}` | 08 |\n"
        )
        legacy_row = (
            f"| `{legacy_path}` | PDF | testfix | GOOD | `pp.<N-M>` | yes "
            f"| primary | extension | `{sha}` |\n"
        )
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(
            head + valid_row + legacy_row, encoding="utf-8")
        return _run(tmp) == 1


def _check_v5_penman_row_contract() -> bool:
    """v5 AC-67 row-contract regression: the live Penman row in
    `_corpus_planning/05_source_matrix.md` must carry the exact 8-field
    contract AC-67 specifies. Locks the row against future drift; if
    any field regresses the test fails even when `check_source_matrix.py`
    exits 0 (which only validates schema-level invariants, not row
    contents). Covers Codex Round-0 review's AC-67 row-contract
    finding (cfa_relevance_hint must be `core,extension`)."""
    matrix_path = REPO_ROOT / "_corpus_planning" / "05_source_matrix.md"
    text = matrix_path.read_text(encoding="utf-8")
    penman_path = (
        "03_Financial_Reporting_Analysis/"
        "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
    )
    expected_sha = (
        "70f51ee693949a6810f3f42960ae162505723040267bbf4ab1f7d7720d673522"
    )
    penman_row = None
    for line in text.splitlines():
        if penman_path in line and line.strip().startswith("|"):
            penman_row = line
            break
    if penman_row is None:
        print(f"  [debug] Penman row not found in {matrix_path}")
        return False
    cells = [c.strip().strip("`").strip() for c in penman_row.split("|")[1:-1]]
    if len(cells) != 10:
        print(f"  [debug] Penman row has {len(cells)} cells, expected 10")
        return False
    path, fmt, edition, audit, citation, quotable, role, hint, sha, sub = cells
    contract_checks = [
        (path == penman_path, f"path: {path!r}"),
        (fmt == "PDF", f"format: {fmt!r}"),
        (edition == "Penman 2013 5ed", f"edition: {edition!r}"),
        (audit.startswith("GOOD"), f"audit_rating: {audit!r}"),
        (citation == "pp.<N-M>", f"citation_method: {citation!r}"),
        (quotable == "yes", f"quotable: {quotable!r}"),
        (role == "primary", f"primary_or_supporting: {role!r}"),
        (hint == "core,extension", f"cfa_relevance_hint: {hint!r}"),
        (sha == expected_sha, f"source_sha256: {sha!r}"),
        ("03" in {tok.strip() for tok in sub.split(",")},
         f"subcorpora: {sub!r}"),
    ]
    failed = [msg for ok, msg in contract_checks if not ok]
    if failed:
        for msg in failed:
            print(f"  [debug] AC-67 row contract violation: {msg}")
        return False
    return True


def _check_v5_cfa_row_subcorpora_includes_03() -> bool:
    """v5 AC-67 row-contract regression: the live CFA combined-PDF row in
    `_corpus_planning/05_source_matrix.md` must have its `subcorpora`
    cell extended to include `03` per AC-67. Locks the row against
    accidental removal of the 03 authorization."""
    matrix_path = REPO_ROOT / "_corpus_planning" / "05_source_matrix.md"
    text = matrix_path.read_text(encoding="utf-8")
    cfa_path = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
    cfa_row = None
    for line in text.splitlines():
        if cfa_path in line and line.strip().startswith("|"):
            cfa_row = line
            break
    if cfa_row is None:
        print(f"  [debug] CFA combined-PDF row not found in {matrix_path}")
        return False
    cells = [c.strip().strip("`").strip() for c in cfa_row.split("|")[1:-1]]
    if len(cells) != 10:
        print(f"  [debug] CFA row has {len(cells)} cells, expected 10")
        return False
    sub = cells[9]
    sub_set = {tok.strip() for tok in sub.split(",")}
    if "03" not in sub_set:
        print(f"  [debug] CFA row subcorpora missing 03: {sub!r}")
        return False
    # All five Codex-verified-complete subcorpora must remain authorized.
    for required in {"03", "05", "06", "07", "08", "09"}:
        if required not in sub_set:
            print(f"  [debug] CFA row subcorpora missing {required}: {sub!r}")
            return False
    return True


def _check_extra_column_row_rejected() -> bool:
    """AC-14 strict-row-shape: a row with 11 columns (one extra) is also
    rejected — schema is exactly 10."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 extra-col"
        sha = hashlib.sha256(body).hexdigest()
        path = "Convertible_Bonds/test/extra.pdf"
        (tmp / "Convertible_Bonds" / "test").mkdir(parents=True)
        (tmp / path).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        head = (
            "# matrix (extra-col test)\n\n"
            "| path | format | edition | audit_rating | citation_method | "
            "quotable | primary_or_supporting | cfa_relevance_hint | "
            "source_sha256 | subcorpora |\n"
            "|------|--------|---------|--------------|-----------------|"
            "----------|------------------------|---------------------|"
            "---------------|------------|\n"
        )
        bad_row = (
            f"| `{path}` | PDF | testfix | GOOD | `pp.<N-M>` | yes "
            f"| primary | extension | `{sha}` | 08 | extra-cell |\n"
        )
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(
            head + bad_row, encoding="utf-8")
        return _run(tmp) == 1


def main() -> int:
    tests = [
        ("clean matrix passes", _check_clean_matrix_passes),
        ("missing path rejected", _check_missing_path_rejected),
        ("malformed sha rejected", _check_malformed_sha_rejected),
        ("sha mismatch rejected", _check_sha_mismatch_rejected),
        ("quotable: no without sha passes", _check_quotable_no_row_passes_without_sha),
        ("empty subcorpora rejected (AC-14)", _check_empty_subcorpora_rejected),
        ("invalid subcorpora enum rejected (AC-14)", _check_invalid_subcorpora_enum_rejected),
        ("multi-vertical subcorpora passes (AC-14)", _check_multi_subcorpora_passes),
        ("mixed 10/9-col schema rejected (AC-14 strict)",
         _check_mixed_schema_legacy_row_rejected),
        ("11-col row rejected (AC-14 strict)", _check_extra_column_row_rejected),
        ("v5 AC-67 Penman row contract (live row)", _check_v5_penman_row_contract),
        ("v5 AC-67 CFA row subcorpora includes 03 (live row)",
         _check_v5_cfa_row_subcorpora_includes_03),
    ]
    failures = 0
    for name, fn in tests:
        try:
            ok = fn()
        except Exception as e:
            print(f"  [FAIL] {name}: {e!r}")
            failures += 1
            continue
        tag = "PASS" if ok else "FAIL"
        print(f"  [{tag}] {name}")
        if not ok:
            failures += 1
    if failures:
        print(f"\n{failures} test(s) failed")
        return 1
    print("\nAll tests passed")
    return 0



def test_main() -> None:
    """Pytest entry point: the file's own runner must exit 0."""
    assert main() == 0

if __name__ == "__main__":
    sys.exit(main())
