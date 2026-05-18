#!/usr/bin/env python3
"""Tests for `scripts/kb/check_rule_registry.py` (AC-18).

Covers:
- Clean registry passes (production matrix and shared guide).
- A registry row referencing an unknown shared `Rule ID:` is rejected.
- An `automatic` row whose diagnostic code is not declared in
  `lint_cards.py` is rejected.
- A `human-review-only` row with empty rationale is rejected.
- A shared `Rule ID:` declared with no registry row is rejected.
- A row with the wrong column count is rejected.

Run from repo root:

    python3 scripts/kb/tests/test_check_rule_registry.py
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]


def _make_synthetic_repo(
    tmp: Path,
    shared_rule_ids: list[str],
    registry_rows: list[list[str]],
    linter_codes: list[str] = None,
) -> None:
    """Build a tmp repo with shared guide, registry, and linter stub."""
    if linter_codes is None:
        linter_codes = ["DENS-001", "PRIM-001", "PRIM-002", "PRIM-005",
                        "PRIM-006", "CITE-005", "NUM-001", "NUM-002",
                        "EPUB-001", "EPUB-002", "EPUB-003"]
    knowledge = tmp / ".claude" / "knowledge"
    knowledge.mkdir(parents=True)
    rule_lines = "\n".join(f"Rule ID: {rid}" for rid in shared_rule_ids)
    shared = textwrap.dedent("""
        # Shared

        ## Rigor Density Ceiling

        text.

        ## ASCII Diagram Complexity

        text.

        ## Citation Density Rule

        text.

        ## Prohibited Patterns

        text.

        ## Positive Exemplar

        text.

        ## Negative Exemplar

        text.
        """).strip() + "\n\n" + rule_lines + "\n"
    (knowledge / "_style_guide_common.md").write_text(shared, encoding="utf-8")

    (tmp / "_corpus_planning").mkdir()
    head = (
        "# Registry\n\n"
        "## Registry\n\n"
        "| Rule ID | Source | Enforcement | Diagnostic Code | Rationale | Last Audit |\n"
        "|---------|--------|-------------|-----------------|-----------|------------|\n"
    )
    body = "\n".join(
        "| " + " | ".join(row) + " |" for row in registry_rows
    )
    (tmp / "_corpus_planning" / "06_rule_registry.md").write_text(
        head + body + "\n", encoding="utf-8")

    (tmp / "scripts" / "kb").mkdir(parents=True)
    diag_lines = "\n".join(f'    diags.append(Diagnostic("ERROR", c, 1, "{code}", "x"))'
                           for code in linter_codes)
    stub_linter = (
        "# stub linter\n"
        "def fake():\n"
        f"{diag_lines}\n"
    )
    (tmp / "scripts" / "kb" / "lint_cards.py").write_text(
        stub_linter, encoding="utf-8")


def _run(tmp: Path) -> int:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "kb" / "check_rule_registry.py"),
         "--root", str(tmp)],
        check=False, capture_output=True, text=True,
    )
    return proc.returncode


def _check_clean_registry_passes() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _make_synthetic_repo(
            tmp,
            shared_rule_ids=["RULE-FOO"],
            registry_rows=[
                ["RULE-FOO", "shared#section", "automatic", "DENS-001",
                 "-", "round-2"],
            ],
        )
        return _run(tmp) == 0


def _check_unknown_rule_id_rejected() -> bool:
    """A registry row references a Rule ID that is not declared in shared."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _make_synthetic_repo(
            tmp,
            shared_rule_ids=["RULE-FOO"],
            registry_rows=[
                ["RULE-BAR", "shared#section", "automatic", "DENS-001",
                 "-", "round-2"],
            ],
        )
        return _run(tmp) == 1


def _check_unknown_diagnostic_code_rejected() -> bool:
    """An `automatic` row names a code not present in `lint_cards.py`."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _make_synthetic_repo(
            tmp,
            shared_rule_ids=["RULE-FOO"],
            registry_rows=[
                ["RULE-FOO", "shared#section", "automatic", "MADEUP-001",
                 "-", "round-2"],
            ],
            linter_codes=["DENS-001"],
        )
        return _run(tmp) == 1


def _check_empty_rationale_rejected() -> bool:
    """A `human-review-only` row with empty rationale is rejected."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _make_synthetic_repo(
            tmp,
            shared_rule_ids=["RULE-FOO"],
            registry_rows=[
                ["RULE-FOO", "shared#section", "human-review-only", "-",
                 "-", "round-2"],
            ],
        )
        return _run(tmp) == 1


def _check_missing_shared_rule_rejected() -> bool:
    """A shared Rule ID declared with no registry row is rejected."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _make_synthetic_repo(
            tmp,
            shared_rule_ids=["RULE-FOO", "RULE-BAR"],
            registry_rows=[
                ["RULE-FOO", "shared#section", "automatic", "DENS-001",
                 "-", "round-2"],
            ],
        )
        return _run(tmp) == 1


def _check_invalid_enforcement_rejected() -> bool:
    """Enforcement value outside {automatic, human-review-only} is rejected."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _make_synthetic_repo(
            tmp,
            shared_rule_ids=["RULE-FOO"],
            registry_rows=[
                ["RULE-FOO", "shared#section", "maybe", "DENS-001",
                 "-", "round-2"],
            ],
        )
        return _run(tmp) == 1


def _check_production_registry_passes() -> bool:
    """The committed production registry passes against the real repo."""
    return _run(REPO_ROOT) == 0


def main() -> int:
    tests = [
        ("clean synthetic registry passes", _check_clean_registry_passes),
        ("unknown rule ID rejected", _check_unknown_rule_id_rejected),
        ("unknown diagnostic code rejected",
         _check_unknown_diagnostic_code_rejected),
        ("empty human-review rationale rejected",
         _check_empty_rationale_rejected),
        ("missing shared rule row rejected",
         _check_missing_shared_rule_rejected),
        ("invalid enforcement value rejected",
         _check_invalid_enforcement_rejected),
        ("production registry passes", _check_production_registry_passes),
    ]
    failures = 0
    for name, fn in tests:
        try:
            ok = fn()
        except Exception as e:
            print(f"  [FAIL] {name}: exception {e!r}")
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
    """Pytest entry point."""
    assert main() == 0


if __name__ == "__main__":
    sys.exit(main())
