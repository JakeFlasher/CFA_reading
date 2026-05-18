#!/usr/bin/env python3
"""Tests for `scripts/kb/check_volume_citations.py`.

Verifies the resolution-aware citation gate that backs AC-13's
volume-draft paragraph-level evidence rule.

Run from repo root:

    python3 scripts/kb/tests/test_check_volume_citations.py
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
SCRIPT = REPO_ROOT / "scripts" / "kb" / "check_volume_citations.py"


def _run(doc: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), str(doc), "--root", str(REPO_ROOT)],
        check=False, capture_output=True, text=True, encoding="utf-8",
        cwd=str(REPO_ROOT),
    )
    return proc.returncode, proc.stdout + proc.stderr


def _check_unresolved_footnote_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\nA claim with an undefined footnote. [^missing]\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "lacks terminal citation evidence" in out


def _check_unresolved_anchored_link_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\nA claim with a missing target. (./does-not-exist.md#definition)\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "lacks terminal citation evidence" in out


def _check_resolvable_anchored_link_accepted() -> bool:
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        target = Path(td) / "card.md"
        target.write_text(
            "# Card\n\n## Definition\n\nText. **Source:** Calamos (2003) §1 pp.10-12.\n",
            encoding="utf-8",
        )
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\nA claim with a resolvable target. (./card.md#definition)\n",
            encoding="utf-8",
        )
        code, _ = _run(doc)
        return code == 0


def _check_anchored_link_to_uncited_section_rejected() -> bool:
    """Transitive-evidence: a link that resolves file+anchor but whose target
    section lacks `**Source:**` must be rejected."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        target = Path(td) / "card.md"
        target.write_text(
            "# Card\n\n## Definition\n\nText with no Source marker.\n",
            encoding="utf-8",
        )
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\nA claim with an anchor to an uncited section. (./card.md#definition)\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "lacks terminal citation evidence" in out


def _check_lint_cards_subprocess_failure_surfaces() -> bool:
    """When lint_cards.py --check-document exits non-zero with no captured
    ERROR/WARNING (e.g., usage error landing on stderr), the wrapper must
    treat it as a violation rather than silently exiting 0."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\nA paragraph with a Source. "
            "**Source:** Hull (2014) §1 pp.10-12.\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), str(doc), "--root", str(Path(td) / "nonexistent")],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(REPO_ROOT),
        )
        return proc.returncode != 0


def _check_trailing_prose_after_source_rejected() -> bool:
    """End-of-paragraph rule: a paragraph with substantive prose AFTER the last
    Source marker must be rejected."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n"
            "Claim A is supported. **Source:** Hull (2014) §1 pp.10-12. "
            "Claim B is unsupported and trails after the Source marker.\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "lacks terminal citation evidence" in out


def _check_prose_with_operator_not_classified_as_formula() -> bool:
    """A paragraph like `CB price V > bond floor B when conversion option has
    value.` consists of letters / spaces / `>` / `.` and previously was treated
    as formula-only by the broad classifier (so DENS-001 was skipped). After
    the prose-stop-word disqualifier, the paragraph is re-classified as prose
    and rejected for lacking a terminal citation."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n"
            "CB price V > bond floor B when conversion option has value.\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "lacks terminal citation evidence" in out


def _check_source_without_pp_anchor_rejected() -> bool:
    """A paragraph ending with `**Source:** Hull.` (no `pp.<N-M>` anchor) must
    be rejected. The Round-13 citation-tail algorithm previously left
    last_cite_end=0 and the short tail passed the 3-word check, accepting a
    sparse marker without page anchors."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n"
            "A claim that is supposedly supported. **Source:** Hull.\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "lacks terminal citation evidence" in out


def _check_source_with_section_only_rejected() -> bool:
    """A paragraph ending with `**Source:** Hull (2014) §1.` (year + section
    but no `pp.<N-M>`) must be rejected. Same root cause as
    `_check_source_without_pp_anchor_rejected`."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n"
            "Another claim. **Source:** Hull (2014) §1.\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "lacks terminal citation evidence" in out


def _check_defined_footnote_accepted() -> bool:
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\nA claim with a defined footnote. [^src1]\n\n[^src1]: Definition.\n",
            encoding="utf-8",
        )
        code, _ = _run(doc)
        return code == 0


def _check_ac16_cross_subcorpus_link_accepted() -> bool:
    """AC-16: a volume-draft paragraph linking to a cross-subcorpus card
    (`(../../knowledge/06_*/<card>.md#section)`) is accepted when the
    target file, heading, and source marker all resolve."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # Mimic a volume-draft layout where the doc lives under plans/
        # and the card lives under .claude/knowledge/06_*/.
        plans = tmp / "plans"
        kb = tmp / ".claude" / "knowledge" / "06_fixed_income_and_credit"
        plans.mkdir(parents=True)
        kb.mkdir(parents=True)
        (kb / "fi-target.md").write_text(
            "# Card\n\n## Yield Curve\n\n"
            "Body. **Source:** Brigo (2006) §1 pp.10-12.\n",
            encoding="utf-8",
        )
        doc = plans / "fi-volume-draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n"
            "Cross-subcorpus claim. "
            "(../.claude/knowledge/06_fixed_income_and_credit/fi-target.md#yield-curve)\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code == 0 and "lacks terminal citation evidence" not in out


def _check_ac16_cross_subcorpus_missing_target_rejected() -> bool:
    """AC-16: a volume-draft paragraph linking to a non-existent
    cross-subcorpus card path is rejected."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        plans = tmp / "plans"
        plans.mkdir(parents=True)
        doc = plans / "fi-volume-draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n"
            "Cross-subcorpus claim. "
            "(../.claude/knowledge/06_fixed_income_and_credit/MISSING.md#section)\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "lacks terminal citation evidence" in out


def _check_ac16_cross_subcorpus_missing_heading_rejected() -> bool:
    """AC-16: a cross-subcorpus link whose target file exists but whose
    heading anchor does not exist in the target is rejected."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        plans = tmp / "plans"
        kb = tmp / ".claude" / "knowledge" / "06_fixed_income_and_credit"
        plans.mkdir(parents=True)
        kb.mkdir(parents=True)
        (kb / "fi-target.md").write_text(
            "# Card\n\n## Yield Curve\n\nBody. **Source:** test pp.1-2.\n",
            encoding="utf-8",
        )
        doc = plans / "fi-volume-draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n"
            "Cross-subcorpus claim. "
            "(../.claude/knowledge/06_fixed_income_and_credit/fi-target.md#nonexistent-heading)\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "lacks terminal citation evidence" in out


_VOL_BODY_LINE = (
    "A short prose paragraph describing some financial concept. "
    "**Source:** Hull (2014) §10 pp.241-242.\n\n"
)


def _check_ac19_oversize_draft_rejected() -> bool:
    """AC-19 / VOL-001: a volume-draft larger than 200 KB is rejected.

    The body uses citation-only digits (year, section, page range) so the
    NUM-002 arithmetic-streak heuristic (3+ consecutive lines with
    operators and non-citation numerals) does not fire.
    """
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        # Each line ≈ 100 bytes; aim for ~210 KB.
        body = _VOL_BODY_LINE * 2200
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n" + body,
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "VOL-001" in out


def _check_ac19_warning_at_80_percent_passes() -> bool:
    """AC-19 / VOL-001 warning: a draft at 80-99% of the size threshold
    passes the gate (warning is informational, not blocking) but emits
    the warning text on stdout."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        # Aim for ~170 KB (85% of 200 KB) — about 1700 lines.
        body = _VOL_BODY_LINE * 1700
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n" + body,
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code == 0 and "VOL-001 WARNING" in out


def _check_ac19_chapter_overcount_rejected() -> bool:
    """AC-19 / VOL-002: a draft with more than 12 chapters is rejected."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        chapters = "\n".join(
            f"## Chapter {i}\n\nBody. **Source:** test (2026) §1 pp.1-2."
            for i in range(1, 14)  # 13 chapters
        )
        doc.write_text("# Draft\n\n" + chapters + "\n", encoding="utf-8")
        code, out = _run(doc)
        return code != 0 and "VOL-002" in out


def _check_ac19_size_at_exact_threshold_rejected() -> bool:
    """AC-19 (Round-3 repair): a draft of exactly 200 KB triggers
    VOL-001 ERROR (not just a warning). The Codex Round-2 review found
    the boundary check used `>` instead of `>=`."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        target_bytes = 200 * 1024
        # Build under-target citation-clean body, then pad with ASCII
        # whitespace to land exactly at target_bytes (UTF-8 size = char
        # count for ASCII content).
        body_unit = (
            "A short prose paragraph describing some financial concept. "
            "**Source:** Hull (2014) ch.10 pp.241-242.\n\n"
        )
        head = "# Draft\n\n## Chapter 1\n\n"
        text = head
        while len(text.encode("utf-8")) + len(body_unit.encode("utf-8")) <= target_bytes:
            text += body_unit
        pad = target_bytes - len(text.encode("utf-8"))
        if pad > 0:
            text = text + " " * pad
        doc.write_bytes(text.encode("utf-8"))
        if doc.stat().st_size != target_bytes:
            return False
        code, out = _run(doc)
        return code != 0 and "VOL-001 ERROR" in out


def _check_ac19_chapters_at_exact_threshold_rejected() -> bool:
    """AC-19 (Round-3 repair): a draft with exactly 12 `## Chapter N`
    headings triggers VOL-002 ERROR."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        chapters = "\n".join(
            f"## Chapter {i}\n\nBody. **Source:** test (2026) §1 pp.1-2."
            for i in range(1, 13)  # exactly 12 chapters
        )
        doc.write_text("# Draft\n\n" + chapters + "\n", encoding="utf-8")
        code, out = _run(doc)
        return code != 0 and "VOL-002 ERROR" in out


def _check_ac19_chapter_warning_at_80_percent_passes() -> bool:
    """AC-19 / VOL-002 warning: 80-99% of 12 chapters passes with warning."""
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        # 11 chapters: 11/12 ≈ 91% — over 80% threshold, under 100%.
        chapters = "\n".join(
            f"## Chapter {i}\n\nBody. **Source:** test (2026) §1 pp.1-2."
            for i in range(1, 12)
        )
        doc.write_text("# Draft\n\n" + chapters + "\n", encoding="utf-8")
        code, out = _run(doc)
        return code == 0 and "VOL-002 WARNING" in out


def _check_ac16_cross_subcorpus_unsourced_section_rejected() -> bool:
    """AC-16: a cross-subcorpus link to a target section that lacks a
    `**Source:**` marker is rejected (transitive evidence)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        plans = tmp / "plans"
        kb = tmp / ".claude" / "knowledge" / "06_fixed_income_and_credit"
        plans.mkdir(parents=True)
        kb.mkdir(parents=True)
        (kb / "fi-target.md").write_text(
            "# Card\n\n## Yield Curve\n\nBody with no source marker.\n",
            encoding="utf-8",
        )
        doc = plans / "fi-volume-draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n"
            "Cross-subcorpus claim. "
            "(../.claude/knowledge/06_fixed_income_and_credit/fi-target.md#yield-curve)\n",
            encoding="utf-8",
        )
        code, out = _run(doc)
        return code != 0 and "lacks terminal citation evidence" in out


def main() -> int:
    tests = [
        ("unresolved footnote rejected", _check_unresolved_footnote_rejected),
        ("unresolved anchored link rejected", _check_unresolved_anchored_link_rejected),
        ("resolvable anchored link accepted", _check_resolvable_anchored_link_accepted),
        ("defined footnote accepted", _check_defined_footnote_accepted),
        ("anchored link to uncited section rejected",
         _check_anchored_link_to_uncited_section_rejected),
        ("trailing prose after source rejected",
         _check_trailing_prose_after_source_rejected),
        ("lint_cards subprocess failure surfaces",
         _check_lint_cards_subprocess_failure_surfaces),
        ("prose with operator not classified as formula",
         _check_prose_with_operator_not_classified_as_formula),
        ("source without pp.<N-M> anchor rejected",
         _check_source_without_pp_anchor_rejected),
        ("source with §section but no pp anchor rejected",
         _check_source_with_section_only_rejected),
        ("AC-16 cross-subcorpus link accepted",
         _check_ac16_cross_subcorpus_link_accepted),
        ("AC-16 cross-subcorpus missing target rejected",
         _check_ac16_cross_subcorpus_missing_target_rejected),
        ("AC-16 cross-subcorpus missing heading rejected",
         _check_ac16_cross_subcorpus_missing_heading_rejected),
        ("AC-16 cross-subcorpus unsourced section rejected",
         _check_ac16_cross_subcorpus_unsourced_section_rejected),
        ("AC-19 oversize draft rejected (VOL-001)",
         _check_ac19_oversize_draft_rejected),
        ("AC-19 warning at 80% size passes (VOL-001 WARNING)",
         _check_ac19_warning_at_80_percent_passes),
        ("AC-19 chapter overcount rejected (VOL-002)",
         _check_ac19_chapter_overcount_rejected),
        ("AC-19 warning at 80% chapters passes (VOL-002 WARNING)",
         _check_ac19_chapter_warning_at_80_percent_passes),
        ("AC-19 exact-100% size rejected (Round-3 boundary repair)",
         _check_ac19_size_at_exact_threshold_rejected),
        ("AC-19 exact-100% chapters rejected (Round-3 boundary repair)",
         _check_ac19_chapters_at_exact_threshold_rejected),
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
    """Pytest entry point: the file's own runner must exit 0."""
    assert main() == 0

if __name__ == "__main__":
    sys.exit(main())
