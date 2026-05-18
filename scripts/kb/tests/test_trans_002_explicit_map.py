"""Tests for the TRANS-002-EXPLICIT-MAP diagnostic in `scripts/kb/lint_cards.py`.

The diagnostic validates volume-draft chapter-lead `[Backing card]` links
whose target overview file uses an EXPLICIT chapter→card JSON map embedded
as a `<!-- CHAPTER_OVERVIEW_MAP_V1 ... -->` named comment block. The
diagnostic is a sibling to the FRA-pattern TRANS-001 check and dispatches
per-link based on the presence of the named comment block in the target.

The fixtures here are built in temporary directories rather than under a
shared `lint_cards_fixtures/` tree because the diagnostic operates on a
volume-plus-target-file pair (two coordinated files) rather than on a
single card. The clean-fixture asserts the diagnostic passes on the live
CB repo files; the negative fixtures perturb a copy of the clean fixture
to exercise each documented error code.

Run from repo root:

    python3 scripts/kb/tests/test_trans_002_explicit_map.py
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
LINTER = REPO_ROOT / "scripts" / "kb" / "lint_cards.py"
CB_OVERVIEWS = REPO_ROOT / ".claude" / "knowledge" / "08_convertible_bonds" / "_chapter_overviews.md"
CB_DEP_ORDER = REPO_ROOT / ".claude" / "knowledge" / "08_convertible_bonds" / "_dependency_order.md"
CB_VOLUME_DRAFT = REPO_ROOT / "volumes" / "cb-volume-draft.md"
FRA_VOLUME_DRAFT = REPO_ROOT / "volumes" / "fra-volume-draft.md"


def _run_check_document(volume_path: Path, repo_root: Path, strict: bool = True) -> tuple[int, str]:
    args = [
        sys.executable, str(LINTER),
        "--root", str(repo_root),
        "--check-document", str(volume_path),
    ]
    if strict:
        args.append("--strict")
    proc = subprocess.run(
        args, check=False, capture_output=True, text=True, encoding="utf-8",
        cwd=str(repo_root),
    )
    return proc.returncode, proc.stdout + proc.stderr


def _make_isolated_fixture(tmp_root: Path, *, mutator=None) -> tuple[Path, Path]:
    """Copy the live CB closure into ``tmp_root`` and return (volume_path,
    overview_path). The mutator callback receives (overview_path,
    volume_path) and can edit either file to exercise a negative case.
    Other repo files remain at their original location; the volume's
    backing-card link uses ``../`` resolution into the original repo
    tree so per-section citations still resolve.

    To keep the diagnostic's behavior identical to the live setup, the
    copy mirrors the repo layout: the volume goes under
    ``tmp_root/volumes/cb-volume-draft.md`` and the overview goes under
    ``tmp_root/.claude/knowledge/08_convertible_bonds/_chapter_overviews.md``.
    The fixture also copies the dependency-order file so the
    diagnostic's dep-order coverage check has a real source.
    """
    (tmp_root / "volumes").mkdir(parents=True, exist_ok=True)
    kb_dir = tmp_root / ".claude" / "knowledge" / "08_convertible_bonds"
    kb_dir.mkdir(parents=True, exist_ok=True)

    overview_dst = kb_dir / "_chapter_overviews.md"
    dep_dst = kb_dir / "_dependency_order.md"
    volume_dst = tmp_root / "volumes" / "cb-volume-draft.md"

    shutil.copyfile(CB_OVERVIEWS, overview_dst)
    shutil.copyfile(CB_DEP_ORDER, dep_dst)
    shutil.copyfile(CB_VOLUME_DRAFT, volume_dst)

    if mutator is not None:
        mutator(overview_dst, volume_dst)

    return volume_dst, overview_dst


# ------------------------ positive cases ------------------------


def test_clean_cb_fixture_passes() -> None:
    """The live CB explicit map should pass the diagnostic cleanly."""
    code, out = _run_check_document(CB_VOLUME_DRAFT, REPO_ROOT)
    assert code == 0, (
        f"clean CB fixture failed unexpectedly:\nexit={code}\noutput:\n{out}"
    )
    assert "TRANS-002-EXPLICIT-MAP" not in out, (
        f"unexpected TRANS-002 diagnostics on clean fixture:\n{out}"
    )


def test_fra_regression_still_passes() -> None:
    """The original FRA TRANS-001 path must remain unchanged: the FRA
    volume draft passes the strict document check exactly as it did
    before TRANS-002 was added."""
    if not FRA_VOLUME_DRAFT.exists():
        # Skip if FRA volume isn't checked in to this branch.
        print("[skip] FRA volume draft not present")
        return
    code, out = _run_check_document(FRA_VOLUME_DRAFT, REPO_ROOT)
    assert code == 0, (
        f"FRA TRANS-001 regression: FRA volume draft failed unexpectedly:\n"
        f"exit={code}\noutput:\n{out}"
    )


# ------------------------ negative cases ------------------------


def test_malformed_json_block_fails() -> None:
    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        # Drop the closing brace of the JSON payload — guaranteed to
        # produce a JSONDecodeError on the next linter pass.
        broken = text.replace('"allow_duplicate_card_coverage": true',
                              '"allow_duplicate_card_coverage": true,')
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-malformed-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MALFORMED_EXPLICIT_MAP" in out, (
            f"expected MALFORMED_EXPLICIT_MAP code in output:\n{out}"
        )


def test_missing_card_in_map_fails() -> None:
    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        # Remove cb-issuer-motives (a non-last entry in Chapter 1's
        # cards array) along with its trailing comma so the JSON
        # remains syntactically valid. The diagnostic should then
        # report MISSING_CARD_COVERAGE because the card is in
        # _dependency_order.md but no longer in the explicit map.
        import re as _re
        broken = _re.sub(
            r'\s*"cb-issuer-motives",\n', '\n', text, count=1,
        )
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-missing-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MISSING_CARD_COVERAGE" in out, (
            f"expected MISSING_CARD_COVERAGE code in output:\n{out}"
        )


def test_unknown_card_in_map_fails() -> None:
    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        # Inject a card that does not exist in _dependency_order.md.
        broken = text.replace(
            '"cb-investor-clientele"\n    ]},\n    {"n": 2',
            '"cb-investor-clientele",\n      "cb-nonexistent-fake-card"\n    ]},\n    {"n": 2',
            1,
        )
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-unknown-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "UNKNOWN_CARD_COVERAGE" in out, (
            f"expected UNKNOWN_CARD_COVERAGE code in output:\n{out}"
        )


def test_stale_chapter_anchor_fails() -> None:
    def mutator(overview: Path, volume: Path) -> None:
        # Remove the Chapter 3 H2 entirely from the overview body so the
        # volume's Chapter 3 link resolves to an empty section body. The
        # diagnostic should emit MISSING_CHAPTER_SECTION.
        text = overview.read_text(encoding="utf-8")
        # Strip from "## Chapter 3 Overview" up to (but not including) "## Chapter 4 Overview"
        import re as _re
        broken = _re.sub(
            r"## Chapter 3 Overview\n.*?(?=## Chapter 4 Overview)",
            "", text, count=1, flags=_re.DOTALL,
        )
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-stale-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MISSING_CHAPTER_SECTION" in out, (
            f"expected MISSING_CHAPTER_SECTION code in output:\n{out}"
        )


def test_oos_marker_missing_emits_warning() -> None:
    def mutator(overview: Path, volume: Path) -> None:
        # Remove the out-of-scope marker prose around section 6.4 in the
        # volume draft so the warning fires.
        text = volume.read_text(encoding="utf-8")
        scrubbed = text.replace("out-of-scope", "REMOVED-MARKER")
        scrubbed = scrubbed.replace("out of scope", "REMOVED-MARKER")
        volume.write_text(scrubbed, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-oos-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        # Run WITHOUT --strict; warning should appear but exit code may be 0.
        code, out = _run_check_document(volume, Path(tmp), strict=False)
        assert "OUT_OF_SCOPE_MARKER_MISSING" in out, (
            f"expected OUT_OF_SCOPE_MARKER_MISSING warning in output:\n{out}"
        )


def test_non_string_out_of_scope_section_emits_malformed_diagnostic_no_crash() -> None:
    """Codex Round-8 [P2] #2 (lint_cards.py:2852-2854): if an
    out_of_scope entry's `section` value is a non-string (e.g., a JSON
    number like 6.4 without quotes), re.escape() raises TypeError
    instead of emitting the documented MALFORMED_EXPLICIT_MAP
    diagnostic. The fix adds per-entry section-type validation."""
    import re as _re

    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        # Change "section": "6.9" (string) to "section": 6.9 (float).
        broken = _re.sub(
            r'"section":\s*"6\.9"',
            '"section": 6.9',
            text, count=1,
        )
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-oossecnum-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MALFORMED_EXPLICIT_MAP" in out, (
            f"expected MALFORMED_EXPLICIT_MAP diagnostic; got:\n{out}"
        )
        assert "Traceback" not in out, (
            f"linter must not raise an unhandled exception; got:\n{out}"
        )
        assert "TypeError" not in out, (
            f"linter must not raise TypeError; got:\n{out}"
        )


def test_non_string_card_entry_emits_malformed_diagnostic_no_crash() -> None:
    """Codex Round-7 [P2] #1 (lint_cards.py:2923-2928): a chapter's
    cards[] containing a non-string entry like `["cb-x", 42]` must
    emit MALFORMED_EXPLICIT_MAP without a TypeError traceback (from
    downstream string operations on the int)."""
    import re as _re

    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        # Inject an integer 42 into the first chapter's cards array.
        broken = text.replace(
            '"cb-bond-anatomy-and-cashflows",',
            '"cb-bond-anatomy-and-cashflows", 42,', 1,
        )
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-cardint-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MALFORMED_EXPLICIT_MAP" in out, (
            f"expected MALFORMED_EXPLICIT_MAP diagnostic; got:\n{out}"
        )
        assert "Traceback" not in out, (
            f"linter must not raise an unhandled exception; got:\n{out}"
        )
        assert "TypeError" not in out, (
            f"linter must not raise TypeError; got:\n{out}"
        )


def test_scalar_out_of_scope_emits_malformed_diagnostic_no_crash() -> None:
    """Codex Round-7 [P2] #1 (lint_cards.py:2923-2928): a scalar
    out_of_scope field (e.g., `42` instead of a list) must emit
    MALFORMED_EXPLICIT_MAP without a TypeError traceback."""
    import re as _re

    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        broken = _re.sub(
            r'"out_of_scope":\s*\[\s*{[^}]*}\s*\]',
            '"out_of_scope": 42',
            text, count=1,
        )
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-oosint-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MALFORMED_EXPLICIT_MAP" in out, (
            f"expected MALFORMED_EXPLICIT_MAP diagnostic; got:\n{out}"
        )
        assert "Traceback" not in out, (
            f"linter must not raise an unhandled exception; got:\n{out}"
        )
        assert "TypeError" not in out, (
            f"linter must not raise TypeError; got:\n{out}"
        )


def test_non_integer_chapter_number_emits_malformed_diagnostic_no_crash() -> None:
    """Codex Round-6 [P2] #2 (lint_cards.py:2958-2963): if a chapter
    entry uses a string `n` like `"1"` while other entries use
    integers, sorted(chapter_index.keys()) crashes with TypeError
    (Python 3 cannot compare mixed str/int). The diagnostic path must
    emit MALFORMED_EXPLICIT_MAP without a traceback."""
    import re as _re

    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        # Change the first chapter's `n` from 1 to "1" (string). The
        # rest of the schema is unchanged so we hit the chapter-index
        # building path with mixed-type keys.
        broken = text.replace('{"n": 1, "title": "Structure',
                              '{"n": "1", "title": "Structure', 1)
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-strn-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MALFORMED_EXPLICIT_MAP" in out, (
            f"expected MALFORMED_EXPLICIT_MAP diagnostic; got:\n{out}"
        )
        assert "Traceback" not in out, (
            f"linter must not raise an unhandled exception; got:\n{out}"
        )
        assert "TypeError" not in out, (
            f"linter must not raise TypeError from mixed-type sort; got:\n{out}"
        )


def test_non_list_cards_field_emits_malformed_diagnostic_no_crash() -> None:
    """Codex Round-6 [P2] #3 (lint_cards.py:2969-2971): if a chapter
    entry has all required keys but `cards` is scalar (e.g., 42), the
    within-chapter-duplicate check iterates `for card in cards:` and
    raises TypeError: 'int' object is not iterable. The diagnostic
    path must emit MALFORMED_EXPLICIT_MAP without a traceback."""
    import re as _re

    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        # Replace the first chapter's "cards": [...] array with a
        # scalar integer so the iteration would crash.
        broken = _re.sub(
            r'{"n": 1, "title": "Structure and Mechanics", "cards": \[[^\]]+\]\}',
            '{"n": 1, "title": "Structure and Mechanics", "cards": 42}',
            text, count=1,
        )
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-cardsint-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MALFORMED_EXPLICIT_MAP" in out, (
            f"expected MALFORMED_EXPLICIT_MAP diagnostic; got:\n{out}"
        )
        assert "Traceback" not in out, (
            f"linter must not raise an unhandled exception; got:\n{out}"
        )
        assert "TypeError" not in out, (
            f"linter must not raise TypeError on non-iterable cards; got:\n{out}"
        )


def test_non_list_chapters_emits_malformed_diagnostic_no_crash() -> None:
    """Codex Round-5 [P2] #3 (lint_cards.py:2938-2942): if the explicit
    map has all required keys but `chapters` is a scalar (42, null,
    "x") instead of a JSON array, the diagnostic message must not
    raise TypeError from calling len() on the scalar; it must emit
    a clean MALFORMED_EXPLICIT_MAP diagnostic."""
    import re as _re

    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        # Replace the entire JSON object with one whose `chapters` value
        # is a scalar integer (42). All other required keys preserved.
        bad_payload = """{
  "schema_version": 1,
  "subcorpus": "08_convertible_bonds",
  "chapters": 42,
  "preface_cards": [],
  "closing_cards": [],
  "out_of_scope": [],
  "allow_duplicate_card_coverage": true
}"""
        broken = _re.sub(
            r"<!-- CHAPTER_OVERVIEW_MAP_V1\n.*?\n-->",
            "<!-- CHAPTER_OVERVIEW_MAP_V1\n" + bad_payload + "\n-->",
            text, count=1, flags=_re.DOTALL,
        )
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-scalar-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MALFORMED_EXPLICIT_MAP" in out, (
            f"expected MALFORMED_EXPLICIT_MAP diagnostic; got:\n{out}"
        )
        assert "Traceback" not in out, (
            f"linter must not raise an unhandled exception; got:\n{out}"
        )
        assert "TypeError" not in out, (
            f"linter must not raise TypeError from len() on scalar; got:\n{out}"
        )


def test_non_dict_json_emits_malformed_diagnostic_no_crash() -> None:
    """Codex Round-4 [P2] #2 (lint_cards.py:2914): a CHAPTER_OVERVIEW_MAP_V1
    payload that is valid JSON but NOT a dict (e.g. `[]`) must emit the
    MALFORMED_EXPLICIT_MAP diagnostic instead of raising AttributeError
    from .keys() on a list."""
    import re as _re

    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        # Replace the whole JSON object with an empty JSON array.
        broken = _re.sub(
            r"<!-- CHAPTER_OVERVIEW_MAP_V1\n.*?\n-->",
            "<!-- CHAPTER_OVERVIEW_MAP_V1\n[]\n-->",
            text, count=1, flags=_re.DOTALL,
        )
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-nondict-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MALFORMED_EXPLICIT_MAP" in out, (
            f"expected MALFORMED_EXPLICIT_MAP diagnostic; got:\n{out}"
        )
        assert "Traceback" not in out, (
            f"linter must not raise an unhandled exception; got traceback:\n{out}"
        )
        assert "AttributeError" not in out, (
            f"linter must not raise AttributeError; got:\n{out}"
        )


def test_within_chapter_duplicate_fails() -> None:
    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        # Duplicate a card within Chapter 1's cards array — should fail
        # even though allow_duplicate_card_coverage=true.
        broken = text.replace(
            '"cb-investor-clientele"\n    ]},\n    {"n": 2',
            '"cb-investor-clientele",\n      "cb-investor-clientele"\n    ]},\n    {"n": 2',
            1,
        )
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-wcdup-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "WITHIN_CHAPTER_DUPLICATE" in out, (
            f"expected WITHIN_CHAPTER_DUPLICATE code in output:\n{out}"
        )


def test_out_of_scope_marker_missing_emitted_once_per_target() -> None:
    """Codex Round-15 [P3] (lint_cards.py:2850-2861): the
    OUT_OF_SCOPE_MARKER_MISSING warning was emitted inside the per-
    chapter-link outer loop, so a single missing marker fires the same
    warning once per chapter-lead (6 times on the CB volume because it
    has 6 chapter-leads). The fix tracks `seen_oos_keys` so each
    (target, section_id) emits the warning at most once.

    This test mutates the CB volume body to remove the out-of-scope
    marker from §6.9 (without otherwise editing the explicit map's
    `out_of_scope` declaration) and asserts the linter emits exactly
    one warning, not six."""
    def mutator(overview: Path, volume: Path) -> None:
        text = volume.read_text(encoding="utf-8")
        # Strip the out-of-scope marker line + any "out of scope"
        # phrases from §6.9 body so the OOS marker check fails.
        # Heuristic: replace the "out-of-scope" substring with a
        # neutral placeholder so the marker scan finds nothing within
        # ~500 chars of the `### 6.9` heading.
        # The CB §6.9 body is short (~8 lines), so a wholesale
        # substring substitution is safe and surgical.
        broken = text.replace("out-of-scope", "deferred").replace(
            "out of scope", "deferred"
        )
        assert broken != text, "mutator failed to strip OOS markers"
        volume.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-oos-dedup-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp), strict=False)
        # OOS marker missing is a WARNING, not ERROR, so the linter
        # exits 0 in non-strict mode. The dedupe assertion is about
        # warning count, not exit code.
        oos_warnings = out.count("OUT_OF_SCOPE_MARKER_MISSING")
        assert oos_warnings == 1, (
            f"expected exactly 1 OUT_OF_SCOPE_MARKER_MISSING warning "
            f"for the single missing §6.9 marker; got {oos_warnings} "
            f"(noise from the per-chapter-link loop). Full output:\n{out}"
        )


def test_allow_duplicate_non_bool_emits_malformed_diagnostic() -> None:
    """Codex Round-12 [P2] #1: schema validation must type-check
    `allow_duplicate_card_coverage` as a boolean. Before the fix, the
    flag's value was only presence-checked (line 2923-2934), so a string
    like `"yes"` would pass schema validation silently and downstream
    code would treat it as truthy regardless of intent."""
    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        broken = text.replace(
            '"allow_duplicate_card_coverage": true',
            '"allow_duplicate_card_coverage": "yes"',
            1,
        )
        assert broken != text, "mutator failed to substitute the flag value"
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-flagtype-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "MALFORMED_EXPLICIT_MAP" in out, (
            f"expected MALFORMED_EXPLICIT_MAP code in output:\n{out}"
        )
        assert "allow_duplicate_card_coverage" in out, (
            f"expected the flag name in the diagnostic:\n{out}"
        )
        assert "boolean" in out or "bool" in out, (
            f"expected a 'boolean' / 'bool' hint in the diagnostic:\n{out}"
        )
        assert "Traceback" not in out, (
            f"expected graceful failure, got crash:\n{out}"
        )


def test_allow_duplicate_false_rejects_cross_chapter_dup() -> None:
    """Codex Round-12 [P2] #1: when `allow_duplicate_card_coverage`
    is `false`, a card appearing in more than one chapter's `cards[]`
    array must emit a CROSS_CHAPTER_DUPLICATE diagnostic. The CB live
    fixture already has `cb-greeks-delta-gamma-vega` in Chapters 3, 4,
    and 5 — flipping the flag to false (without otherwise editing the
    chapter arrays) must immediately surface the cross-chapter
    duplication."""
    def mutator(overview: Path, volume: Path) -> None:
        text = overview.read_text(encoding="utf-8")
        broken = text.replace(
            '"allow_duplicate_card_coverage": true',
            '"allow_duplicate_card_coverage": false',
            1,
        )
        assert broken != text, "mutator failed to flip the flag"
        overview.write_text(broken, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="trans002-xchdup-") as tmp:
        volume, _ = _make_isolated_fixture(Path(tmp), mutator=mutator)
        code, out = _run_check_document(volume, Path(tmp))
        assert code != 0, f"expected failure but got exit 0:\n{out}"
        assert "CROSS_CHAPTER_DUPLICATE" in out, (
            f"expected CROSS_CHAPTER_DUPLICATE code in output:\n{out}"
        )
        assert "cb-greeks-delta-gamma-vega" in out, (
            f"expected the offending card name in the diagnostic:\n{out}"
        )
        assert "Traceback" not in out, (
            f"expected graceful failure, got crash:\n{out}"
        )


# ------------------------ test runner ------------------------


def main() -> int:
    tests = [
        test_clean_cb_fixture_passes,
        test_fra_regression_still_passes,
        test_malformed_json_block_fails,
        test_missing_card_in_map_fails,
        test_unknown_card_in_map_fails,
        test_stale_chapter_anchor_fails,
        test_oos_marker_missing_emits_warning,
        test_within_chapter_duplicate_fails,
        test_non_dict_json_emits_malformed_diagnostic_no_crash,
        test_non_list_chapters_emits_malformed_diagnostic_no_crash,
        test_non_integer_chapter_number_emits_malformed_diagnostic_no_crash,
        test_non_list_cards_field_emits_malformed_diagnostic_no_crash,
        test_non_string_card_entry_emits_malformed_diagnostic_no_crash,
        test_scalar_out_of_scope_emits_malformed_diagnostic_no_crash,
        test_non_string_out_of_scope_section_emits_malformed_diagnostic_no_crash,
        test_allow_duplicate_non_bool_emits_malformed_diagnostic,
        test_allow_duplicate_false_rejects_cross_chapter_dup,
        test_out_of_scope_marker_missing_emitted_once_per_target,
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
