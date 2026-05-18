"""Role-map coverage fixtures for SCOPE-001 / SCOPE-002 / SCOPE-003 diagnostics.

Each fixture builds a minimal temp-repo with one or two closed-vertical
subcorpus directories and exercises the `--check-role-maps` linter mode.
The diagnostics are activated for the 10 closed-vertical subcorpora
registered in `_ROLE_MAP_ACTIVATED_SUBCORPORA`; for test isolation, every
fixture sets up at least one expected subcorpus directory under
`<tmp>/.claude/knowledge/<NN>_<topic>/`.

Total fixtures: 16 — 11 pre-existing closed-subcorpus role-map coverage
cases plus 5 per-10 (Behavioral Finance) activation fixtures (1 positive
clean-pass + 4 SCOPE-001 / SCOPE-002 / SCOPE-003 negatives).
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
LINTER = REPO_ROOT / "scripts" / "kb" / "lint_cards.py"


def _run_linter(tmp_root: Path, *extra_args: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(LINTER), "--root", str(tmp_root), *extra_args],
        check=False, capture_output=True, text=True, encoding="utf-8",
    )
    return proc.returncode, proc.stdout + proc.stderr


def _build_closed_vertical(
    tmp_root: Path,
    sub_name: str,
    card_prefix: str,
    card_basename_stems: list[str],
    role_map_text: str | None = None,
) -> Path:
    """Build a minimal closed-vertical subcorpus tree.

    - Creates `<tmp>/.claude/knowledge/<sub_name>/`.
    - Writes a placeholder card file per `card_basename_stems` entry
      (no frontmatter; SCOPE only inspects role-map presence + name set).
    - Writes a default minimal `_source_role_map.md` if `role_map_text`
      is None, listing each card as a per-card table row.
    """
    sub_dir = tmp_root / ".claude" / "knowledge" / sub_name
    sub_dir.mkdir(parents=True, exist_ok=True)
    for stem in card_basename_stems:
        (sub_dir / f"{card_prefix}-{stem}.md").write_text(
            "placeholder card body — SCOPE only inspects role-map vs disk-name set\n",
            encoding="utf-8",
        )
    if role_map_text is None:
        rows = "\n".join(
            f"| `{card_prefix}-{s}.md` | role-map-row |" for s in card_basename_stems
        )
        role_map_text = (
            "# role map\n\n## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n" + rows + "\n"
        )
    (sub_dir / "_source_role_map.md").write_text(role_map_text, encoding="utf-8")
    return sub_dir


def _check_clean_subcorpus_passes() -> bool:
    """Positive: closed subcorpus with role map covering every card passes."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_closed_vertical(tmp, "06_fixed_income_and_credit", "fi", ["alpha", "beta"])
        code, out = _run_linter(tmp, "--check-role-maps")
        return code == 0 and "SCOPE-" not in out


def _check_missing_role_map_file_emits_scope001() -> bool:
    """Negative: closed-vertical subcorpus dir present but `_source_role_map.md`
    is missing — SCOPE-001 fires with "no role-map file" variant."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub_dir = tmp / ".claude" / "knowledge" / "06_fixed_income_and_credit"
        sub_dir.mkdir(parents=True)
        (sub_dir / "fi-alpha.md").write_text("card body\n", encoding="utf-8")
        code, out = _run_linter(tmp, "--check-role-maps")
        return code == 1 and "SCOPE-001" in out and "no `_source_role_map.md`" in out


def _check_card_missing_from_map_emits_scope001() -> bool:
    """Negative: card exists on disk but not mentioned in role map → SCOPE-001."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # Build a 06 vertical with two cards but role map mentions only one.
        role_map = (
            "# role map\n\n## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n"
            "| `fi-alpha.md` | only this one mentioned |\n"
        )
        _build_closed_vertical(
            tmp, "06_fixed_income_and_credit", "fi",
            ["alpha", "beta"], role_map_text=role_map,
        )
        code, out = _run_linter(tmp, "--check-role-maps")
        return (code == 1 and "SCOPE-001" in out and "fi-beta.md" in out
                and "is NOT mentioned" in out)


def _check_dangling_map_row_emits_scope002() -> bool:
    """Negative: role map references a card that doesn't exist on disk → SCOPE-002."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        role_map = (
            "# role map\n\n## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n"
            "| `fi-alpha.md` | exists on disk |\n"
            "| `fi-ghost.md` | does NOT exist on disk |\n"
        )
        _build_closed_vertical(
            tmp, "06_fixed_income_and_credit", "fi",
            ["alpha"], role_map_text=role_map,
        )
        code, out = _run_linter(tmp, "--check-role-maps")
        return (code == 1 and "SCOPE-002" in out and "fi-ghost" in out
                and "does not exist" in out)


def _check_duplicate_card_key_emits_scope003() -> bool:
    """Negative: same card-stem appears in the first/second column of two table
    rows → SCOPE-003."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        role_map = (
            "# role map\n\n## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n"
            "| `fi-alpha.md` | first row |\n"
            "| `fi-alpha.md` | duplicate row |\n"
        )
        _build_closed_vertical(
            tmp, "06_fixed_income_and_credit", "fi",
            ["alpha"], role_map_text=role_map,
        )
        code, out = _run_linter(tmp, "--check-role-maps")
        return code == 1 and "SCOPE-003" in out and "fi-alpha" in out


def _check_aux_files_ignored() -> bool:
    """Positive: auxiliary files (`_dependency_order.md`, `_diagram_primitives.md`,
    `_style_guide.md`, `_chapter_overviews.md`, `README.md`, `INDEX.md`) are
    ignored by SCOPE and do not require role-map entries."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub_dir = _build_closed_vertical(
            tmp, "06_fixed_income_and_credit", "fi", ["alpha"],
        )
        for aux in (
            "_dependency_order.md", "_diagram_primitives.md",
            "_style_guide.md", "_chapter_overviews.md",
            "README.md", "INDEX.md",
        ):
            (sub_dir / aux).write_text("aux content\n", encoding="utf-8")
        code, out = _run_linter(tmp, "--check-role-maps")
        return code == 0 and "SCOPE-" not in out


def _check_path_specific_mode_skips_scope() -> bool:
    """Positive: path-specific lint (passing a single card path) does NOT run
    SCOPE checks unless `--check-role-maps` is explicit."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # Build subcorpus with a card NOT in role map (would normally trigger
        # SCOPE-001 under whole-repo lint).
        role_map = (
            "# role map\n\n## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n"
            "| `fi-alpha.md` | only |\n"
        )
        _build_closed_vertical(
            tmp, "06_fixed_income_and_credit", "fi",
            ["alpha", "beta"], role_map_text=role_map,
        )
        # Lint just the orphan card (path-specific). SCOPE should NOT fire.
        beta_path = tmp / ".claude" / "knowledge" / "06_fixed_income_and_credit" / "fi-beta.md"
        code, out = _run_linter(tmp, str(beta_path))
        return "SCOPE-001" not in out and "SCOPE-002" not in out and "SCOPE-003" not in out


def _check_path_specific_with_explicit_flag_runs_scope() -> bool:
    """Positive: when `--check-role-maps` is explicit, SCOPE runs regardless of
    path-specific paths argument."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        role_map = (
            "# role map\n\n## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n"
            "| `fi-alpha.md` | only |\n"
        )
        _build_closed_vertical(
            tmp, "06_fixed_income_and_credit", "fi",
            ["alpha", "beta"], role_map_text=role_map,
        )
        beta_path = tmp / ".claude" / "knowledge" / "06_fixed_income_and_credit" / "fi-beta.md"
        code, out = _run_linter(tmp, "--check-role-maps", str(beta_path))
        return "SCOPE-001" in out and "fi-beta" in out


def _check_06_07_08_in_activation_set() -> bool:
    """Positive: each of 06, 07, 08 is in the activation set; a missing role
    map in any of them fires SCOPE-001."""
    results = []
    for sub_name, prefix in (
        ("06_fixed_income_and_credit", "fi"),
        ("07_derivatives_and_volatility", "deriv"),
        ("08_convertible_bonds", "cb"),
    ):
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            sub_dir = tmp / ".claude" / "knowledge" / sub_name
            sub_dir.mkdir(parents=True)
            (sub_dir / f"{prefix}-alpha.md").write_text("card\n", encoding="utf-8")
            # NO role map written.
            code, out = _run_linter(tmp, "--check-role-maps")
            results.append(code == 1 and "SCOPE-001" in out and sub_name in out)
    return all(results)


def _check_card_without_md_suffix_in_map_still_resolves() -> bool:
    """Positive: 17's role map format uses card-keys WITHOUT `.md` suffix
    (e.g., `cc-ethics-and-trust`). The permissive prose-scan strips the
    optional `.md` so the on-disk card resolves correctly."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        role_map = (
            "# role map\n\n## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n"
            "| `cc-ethics-and-trust` | no .md suffix |\n"
            "| `cc-code-of-ethics` | no .md suffix |\n"
        )
        _build_closed_vertical(
            tmp, "17_cross_cutting", "cc",
            ["ethics-and-trust", "code-of-ethics"], role_map_text=role_map,
        )
        code, out = _run_linter(tmp, "--check-role-maps")
        return code == 0 and "SCOPE-" not in out


def _check_per_10_missing_role_map_emits_scope001() -> bool:
    """Negative: per-10 closed-vertical subcorpus dir present but
    `_source_role_map.md` is missing — SCOPE-001 fires with "no role-map
    file" variant. Mirrors the per-06 missing-role-map fixture for the
    newly activated `10_behavioral_finance` registry entry."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub_dir = tmp / ".claude" / "knowledge" / "10_behavioral_finance"
        sub_dir.mkdir(parents=True)
        (sub_dir / "be-alpha.md").write_text("card body\n", encoding="utf-8")
        code, out = _run_linter(tmp, "--check-role-maps")
        return (code == 1 and "SCOPE-001" in out
                and "no `_source_role_map.md`" in out)


def _check_per_10_card_missing_from_map_emits_scope001() -> bool:
    """Negative: per-10 card exists on disk but not mentioned in role
    map → SCOPE-001. Mirrors the per-06 card-missing-from-map fixture
    for the newly activated `10_behavioral_finance` registry entry."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        role_map = (
            "# role map\n\n## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n"
            "| `be-alpha.md` | only this one mentioned |\n"
        )
        _build_closed_vertical(
            tmp, "10_behavioral_finance", "be",
            ["alpha", "beta"], role_map_text=role_map,
        )
        code, out = _run_linter(tmp, "--check-role-maps")
        return (code == 1 and "SCOPE-001" in out and "be-beta.md" in out
                and "is NOT mentioned" in out)


def _check_per_10_dangling_map_row_emits_scope002() -> bool:
    """Negative: per-10 role map references a card that doesn't exist on
    disk → SCOPE-002. Mirrors the per-06 dangling-row fixture for the
    newly activated `10_behavioral_finance` registry entry."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        role_map = (
            "# role map\n\n## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n"
            "| `be-alpha.md` | exists on disk |\n"
            "| `be-ghost.md` | does NOT exist on disk |\n"
        )
        _build_closed_vertical(
            tmp, "10_behavioral_finance", "be",
            ["alpha"], role_map_text=role_map,
        )
        code, out = _run_linter(tmp, "--check-role-maps")
        return (code == 1 and "SCOPE-002" in out and "be-ghost" in out
                and "does not exist" in out)


def _check_per_10_clean_role_map_passes() -> bool:
    """Positive: per-10 subcorpus with role map mapping every be-card on
    disk exits 0 with no SCOPE-* diagnostics. Mirrors the per-06
    `_check_clean_subcorpus_passes` for the per-10 activation."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_closed_vertical(
            tmp, "10_behavioral_finance", "be",
            ["limits-of-arbitrage", "noise-trader-risk"],
        )
        code, out = _run_linter(tmp, "--check-role-maps")
        return code == 0 and "SCOPE-" not in out


def _check_per_10_duplicate_card_key_emits_scope003() -> bool:
    """Negative: same per-10 card-stem appears in two role-map rows →
    SCOPE-003. Mirrors the per-06 duplicate-card-key fixture for the
    newly activated `10_behavioral_finance` registry entry."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        role_map = (
            "# role map\n\n## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n"
            "| `be-alpha.md` | first row |\n"
            "| `be-alpha.md` | duplicate row |\n"
        )
        _build_closed_vertical(
            tmp, "10_behavioral_finance", "be",
            ["alpha"], role_map_text=role_map,
        )
        code, out = _run_linter(tmp, "--check-role-maps")
        return code == 1 and "SCOPE-003" in out and "be-alpha" in out


def _check_distribution_table_does_not_trigger_scope003() -> bool:
    """Positive: a stance-distribution table whose first column is the stance
    (not a card-key) and the cards appear in a later column does NOT trigger
    SCOPE-003 even though the per-card table later lists the same cards."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        role_map = (
            "# role map\n\n"
            "## Stance distribution\n\n"
            "| Stance | Count | Cards |\n|--------|------:|-------|\n"
            "| `primary-cfa` | 2 | fi-alpha, fi-beta |\n\n"
            "## Per-card table\n\n"
            "| Card | Notes |\n|------|-------|\n"
            "| `fi-alpha.md` | per-card |\n"
            "| `fi-beta.md` | per-card |\n"
        )
        _build_closed_vertical(
            tmp, "06_fixed_income_and_credit", "fi",
            ["alpha", "beta"], role_map_text=role_map,
        )
        code, out = _run_linter(tmp, "--check-role-maps")
        return code == 0 and "SCOPE-" not in out


_SCOPE_FIXTURES = [
    ("SCOPE clean closed subcorpus passes", _check_clean_subcorpus_passes),
    ("SCOPE missing role-map file emits SCOPE-001", _check_missing_role_map_file_emits_scope001),
    ("SCOPE card missing from map emits SCOPE-001", _check_card_missing_from_map_emits_scope001),
    ("SCOPE dangling map row emits SCOPE-002", _check_dangling_map_row_emits_scope002),
    ("SCOPE duplicate card key emits SCOPE-003", _check_duplicate_card_key_emits_scope003),
    ("SCOPE auxiliary files ignored", _check_aux_files_ignored),
    ("SCOPE path-specific mode skips SCOPE", _check_path_specific_mode_skips_scope),
    ("SCOPE path-specific with explicit flag runs SCOPE", _check_path_specific_with_explicit_flag_runs_scope),
    ("SCOPE 06/07/08 in activation set", _check_06_07_08_in_activation_set),
    ("SCOPE card without .md suffix in map still resolves", _check_card_without_md_suffix_in_map_still_resolves),
    ("SCOPE distribution table does not trigger SCOPE-003", _check_distribution_table_does_not_trigger_scope003),
    ("SCOPE per-10 clean role map passes (positive)", _check_per_10_clean_role_map_passes),
    ("SCOPE per-10 missing role-map file emits SCOPE-001", _check_per_10_missing_role_map_emits_scope001),
    ("SCOPE per-10 card missing from map emits SCOPE-001", _check_per_10_card_missing_from_map_emits_scope001),
    ("SCOPE per-10 dangling map row emits SCOPE-002", _check_per_10_dangling_map_row_emits_scope002),
    ("SCOPE per-10 duplicate card key emits SCOPE-003", _check_per_10_duplicate_card_key_emits_scope003),
]


def test_main() -> None:
    failures = []
    for name, fn in _SCOPE_FIXTURES:
        ok = fn()
        tag = "PASS" if ok else "FAIL"
        print(f"  [{tag}] {name}")
        if not ok:
            failures.append(name)
    if failures:
        for f in failures:
            print(f"FAILURE: {f}")
        print(f"\n{len(failures)} test(s) failed")
    assert not failures, f"{len(failures)} SCOPE fixtures failed"
