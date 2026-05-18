#!/usr/bin/env python3
"""Tests for `--check-deps` and `--check-primitives` lint modes.

Sets up minimal `.claude/knowledge/<sub>/` directories per test, writes a
canonical `_dependency_order.md` or `_diagram_primitives.md`, and verifies
the linter emits the expected diagnostic codes (DEP-001..004, PRIM-001..005).

Run from repo root:

    python3 scripts/kb/tests/test_check_deps_primitives.py
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]


def _run(repo_root: Path, *args: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "kb" / "lint_cards.py"),
         "--root", str(repo_root), *args],
        check=False, capture_output=True, text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def _make_skeleton(tmp: Path) -> Path:
    sub = tmp / ".claude" / "knowledge" / "00_test_subcorpus"
    sub.mkdir(parents=True)
    return sub


def _check_deps_clean_passes() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            ## First batch

            - card: `a.md`
              - prerequisite: none
            - card: `b.md`
              - prerequisite: `a.md`
            """).strip(), encoding="utf-8")
        (sub / "a.md").write_text("# a\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        (sub / "b.md").write_text("# b\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        code, _out = _run(tmp, "--check-deps")
        return code == 0


def _check_deps_cycle_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            - card: `a.md`
              - prerequisite: `b.md`
            - card: `b.md`
              - prerequisite: `a.md`
            """).strip(), encoding="utf-8")
        code, out = _run(tmp, "--check-deps")
        return code == 1 and "DEP-001" in out


def _check_deps_missing_prerequisite_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            - card: `a.md`
              - prerequisite: `nonexistent.md`
            """).strip(), encoding="utf-8")
        code, out = _run(tmp, "--check-deps")
        return code == 1 and "DEP-002" in out


def _check_deps_first_batch_external_prereq_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            ## First batch

            - card: `a.md`
              - prerequisite: `later.md`

            ---

            ## Later

            - card: `later.md`
              - prerequisite: none
            """).strip(), encoding="utf-8")
        code, out = _run(tmp, "--check-deps")
        return code == 1 and "DEP-003" in out


def _check_deps_h3_first_batch_external_prereq_rejected() -> bool:
    """Codex Round-24 review [P2] regression: 06 / 07 dependency files use
    `### First batch` (H3) under a `## Planned topic flow` (H2) wrapper. The
    H2-only parser silently disabled DEP-003 for these subcorpora; the
    Round-25 parser fix accepts both H2 and H3 first-batch headings."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            ## Planned topic flow

            ### First batch

            - card: `a.md`
              - prerequisite: `later.md`

            ### Later batch

            - card: `later.md`
              - prerequisite: none
            """).strip(), encoding="utf-8")
        code, out = _run(tmp, "--check-deps")
        return code == 1 and "DEP-003" in out


def _check_deps_missing_non_first_batch_card_on_disk_rejected() -> bool:
    """A card listed in `_dependency_order.md` outside the first batch but
    absent from disk must trip DEP-004. The Round 13 (and earlier) version of
    the linter gated DEP-004 on first-batch membership, so a deleted or
    misspelled non-first-batch filename silently passed the dependency check
    even though the volume now declares all later batches as authored."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            ## First batch

            - card: `a.md`
              - prerequisite: none

            ---

            ## Later

            - card: `b.md`
              - prerequisite: `a.md`
            """).strip(), encoding="utf-8")
        (sub / "a.md").write_text("# a\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        # b.md deliberately not written to disk — it is in the graph but
        # outside the first batch.
        code, out = _run(tmp, "--check-deps")
        return code == 1 and "DEP-004" in out and "b.md" in out


def _check_deps_undeclared_on_disk_card_rejected() -> bool:
    """A card file present on disk but missing from `_dependency_order.md` must
    trip DEP-005. The Round 14 fix closed the inverse direction (declared but
    missing on disk → DEP-004); Round 20 closes this side so the dependency
    DAG is authoritative in both directions."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            ## First batch

            - card: `a.md`
              - prerequisite: none
            """).strip(), encoding="utf-8")
        (sub / "a.md").write_text("# a\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        # b.md exists on disk but is NOT declared in _dependency_order.md.
        (sub / "b.md").write_text("# b\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        code, out = _run(tmp, "--check-deps")
        return code == 1 and "DEP-005" in out and "b.md" in out


def _check_deps_readme_md_not_required_in_graph() -> bool:
    """Baseline: a `README.md` present in the subcorpus directory must NOT trip
    DEP-005, even though it is not declared in the dependency order file.
    Confirms the auxiliary-file exclusion (README.md, _*.md) is in effect."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            ## First batch

            - card: `a.md`
              - prerequisite: none
            """).strip(), encoding="utf-8")
        (sub / "a.md").write_text("# a\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        (sub / "README.md").write_text("# README\n", encoding="utf-8")
        code, _ = _run(tmp, "--check-deps")
        return code == 0


def _check_deps_missing_first_batch_card_on_disk_rejected() -> bool:
    """Baseline: a card declared in the first batch but absent from disk must
    still trip DEP-004 after the gate ungating. Confirms Round 14 fix did not
    regress the original first-batch case."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            ## First batch

            - card: `a.md`
              - prerequisite: none
            """).strip(), encoding="utf-8")
        # a.md deliberately not written.
        code, out = _run(tmp, "--check-deps")
        return code == 1 and "DEP-004" in out and "a.md" in out


def _check_deps_planned_card_exempts_dep004() -> bool:
    """Round 3 [v4]: a card declared with the `(planned)` annotation must NOT
    trip DEP-004 even when its file is absent from disk. The annotation is the
    M1-planning-skeleton mechanism that lets AC-52 land the dependency graph
    before any `eq-*.md` card exists. Once the round that authors the card
    removes the marker in lockstep, DEP-004 immediately catches drift."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            ## First batch

            - card: `a.md` (planned)
              - prerequisite: none
            - card: `b.md` (planned)
              - prerequisite: `a.md`

            ---

            ## Later

            - card: `c.md` (planned)
              - prerequisite: `a.md`
            """).strip(), encoding="utf-8")
        # No card files written; all three are (planned).
        code, out = _run(tmp, "--check-deps")
        return code == 0 and "DEP-004" not in out


def _check_deps_cycle_in_planned_graph_rejected() -> bool:
    """Round 3 [v4]: the `(planned)` annotation only exempts DEP-004; DEP-001
    (cycle detection) still applies. A cycle between two planned cards must be
    rejected just like a cycle between on-disk cards."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            - card: `a.md` (planned)
              - prerequisite: `b.md`
            - card: `b.md` (planned)
              - prerequisite: `a.md`
            """).strip(), encoding="utf-8")
        code, out = _run(tmp, "--check-deps")
        return code == 1 and "DEP-001" in out


def _check_deps_planned_card_unknown_prereq_rejected() -> bool:
    """Round 3 [v4]: the `(planned)` annotation only exempts DEP-004; DEP-002
    (prereq-resolves-to-graph-node) still applies. A planned card whose
    prerequisite points at a card neither declared in this file nor `none`
    must be rejected."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            - card: `a.md` (planned)
              - prerequisite: `nonexistent.md`
            """).strip(), encoding="utf-8")
        code, out = _run(tmp, "--check-deps")
        return code == 1 and "DEP-002" in out


def _check_deps_full_24_planned_05_dag_passes() -> bool:
    """Round 4 [v4] (task52g): the full 24-card 05 planned DAG (lifted verbatim
    from `.claude/knowledge/05_equity/_dependency_order.md` modulo whitespace)
    must lint clean against `--check-deps` with no `eq-*.md` files on disk.
    This protects the AC-52 contract at the full-graph shape; the smaller
    3-card `_check_deps_planned_card_exempts_dep004` fixture is the unit
    test for the `(planned)` annotation semantic."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps — full 05 planned DAG (24 cards)

            ## First batch

            - card: `eq-intrinsic-value.md` (planned)
              - prerequisite: none
            - card: `eq-discount-rate-and-required-return-foundations.md` (planned)
              - prerequisite: none
            - card: `eq-equity-risk-premium-intuition.md` (planned)
              - prerequisite: `eq-discount-rate-and-required-return-foundations.md`
            - card: `eq-dividend-discount-models.md` (planned)
              - prerequisite: `eq-intrinsic-value.md`
              - prerequisite: `eq-discount-rate-and-required-return-foundations.md`
            - card: `eq-payout-policy-and-growth.md` (planned)
              - prerequisite: `eq-dividend-discount-models.md`
            - card: `eq-pe-and-relative-valuation.md` (planned)
              - prerequisite: `eq-intrinsic-value.md`
            - card: `eq-pb-and-multiples-taxonomy.md` (planned)
              - prerequisite: `eq-pe-and-relative-valuation.md`

            ## Second batch

            - card: `eq-dcf-mechanics.md` (planned)
              - prerequisite: `eq-dividend-discount-models.md`
              - prerequisite: `eq-discount-rate-and-required-return-foundations.md`
            - card: `eq-fcfe-fcff-decomposition.md` (planned)
              - prerequisite: `eq-dcf-mechanics.md`
            - card: `eq-terminal-value-and-sensitivity.md` (planned)
              - prerequisite: `eq-dcf-mechanics.md`
              - prerequisite: `eq-payout-policy-and-growth.md`
            - card: `eq-comparable-company-analysis.md` (planned)
              - prerequisite: `eq-pe-and-relative-valuation.md`
              - prerequisite: `eq-pb-and-multiples-taxonomy.md`
            - card: `eq-sum-of-parts-valuation.md` (planned)
              - prerequisite: `eq-dcf-mechanics.md`
              - prerequisite: `eq-comparable-company-analysis.md`
            - card: `eq-cyclicality-and-cycle-adjustment.md` (planned)
              - prerequisite: `eq-fcfe-fcff-decomposition.md`
              - prerequisite: `eq-payout-policy-and-growth.md`

            ## Third batch

            - card: `eq-implied-cost-of-capital-foundations.md` (planned)
              - prerequisite: `eq-dividend-discount-models.md`
              - prerequisite: `eq-dcf-mechanics.md`
            - card: `eq-multiples-dispersion.md` (planned)
              - prerequisite: `eq-pb-and-multiples-taxonomy.md`
              - prerequisite: `eq-comparable-company-analysis.md`
            - card: `eq-cross-sectional-multiples-distribution.md` (planned)
              - prerequisite: `eq-multiples-dispersion.md`
            - card: `eq-equity-cost-of-capital-estimation.md` (planned)
              - prerequisite: `eq-discount-rate-and-required-return-foundations.md`
            - card: `eq-private-vs-public-equity-valuation-l1.md` (planned)
              - prerequisite: `eq-dcf-mechanics.md`
              - prerequisite: `eq-comparable-company-analysis.md`
            - card: `eq-share-count-and-per-share-effects.md` (planned)
              - prerequisite: `eq-dividend-discount-models.md`
              - prerequisite: `eq-fcfe-fcff-decomposition.md`

            ## Fourth batch

            - card: `eq-fama-french-construction-at-security-level.md` (planned)
              - prerequisite: `eq-discount-rate-and-required-return-foundations.md`
              - prerequisite: `eq-pb-and-multiples-taxonomy.md`
            - card: `eq-value-and-momentum-factor-scoring.md` (planned)
              - prerequisite: `eq-pe-and-relative-valuation.md`
              - prerequisite: `eq-pb-and-multiples-taxonomy.md`
              - prerequisite: `eq-fama-french-construction-at-security-level.md`
            - card: `eq-quality-and-low-vol-factor-scoring.md` (planned)
              - prerequisite: `eq-equity-cost-of-capital-estimation.md`
              - prerequisite: `eq-fama-french-construction-at-security-level.md`
            - card: `eq-implied-cost-of-capital-from-market-prices.md` (planned)
              - prerequisite: `eq-implied-cost-of-capital-foundations.md`
            - card: `eq-industry-and-sector-factor-models.md` (planned)
              - prerequisite: `eq-multiples-dispersion.md`
              - prerequisite: `eq-fama-french-construction-at-security-level.md`
            """).strip(), encoding="utf-8")
        # Zero `eq-*.md` files written — every node is (planned).
        code, out = _run(tmp, "--check-deps")
        return code == 0 and "DEP-001" not in out and "DEP-002" not in out \
            and "DEP-003" not in out and "DEP-004" not in out \
            and "DEP-005" not in out


def _check_outline_topological_dag_respecting_order_passes() -> bool:
    """Round 4 [v4] (task55b / AC-55 positive fixture): a synthetic outline
    whose backing-card leaves appear in DAG-respecting order (`a` before `b`
    when `b` depends on `a`) must lint clean against `--check-outline-
    topological`."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            - card: `a.md`
              - prerequisite: none
            - card: `b.md`
              - prerequisite: `a.md`
            """).strip(), encoding="utf-8")
        (sub / "a.md").write_text("# a\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        (sub / "b.md").write_text("# b\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        outline = tmp / "volumes" / "test-outline.md"
        outline.parent.mkdir(parents=True, exist_ok=True)
        # `a` appears in §1.1, `b` in §1.2 — DAG order respected.
        outline.write_text(textwrap.dedent("""
            # Test Outline

            ## Chapter 1

            ### 1.1 Topic A

            - Backing: [`.claude/knowledge/00_test_subcorpus/a.md`](../.claude/knowledge/00_test_subcorpus/a.md)

            ### 1.2 Topic B

            - Backing: [`.claude/knowledge/00_test_subcorpus/b.md`](../.claude/knowledge/00_test_subcorpus/b.md)
            """).strip(), encoding="utf-8")
        code, _ = _run(tmp, "--check-outline-topological", str(outline))
        return code == 0


def _check_outline_topological_card_before_prereq_rejected() -> bool:
    """Round 4 [v4] (task55b / AC-55 negative fixture): a synthetic outline
    that places card `b` BEFORE its declared prerequisite `a` must fire
    OUTLINE-003 with both card names in the diagnostic."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            - card: `a.md`
              - prerequisite: none
            - card: `b.md`
              - prerequisite: `a.md`
            """).strip(), encoding="utf-8")
        (sub / "a.md").write_text("# a\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        (sub / "b.md").write_text("# b\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        outline = tmp / "volumes" / "test-outline.md"
        outline.parent.mkdir(parents=True, exist_ok=True)
        # b appears in §1.1, a in §1.2 — prerequisite a appears AFTER its
        # dependent b.
        outline.write_text(textwrap.dedent("""
            # Test Outline

            ## Chapter 1

            ### 1.1 Topic B (out of order)

            - Backing: [`.claude/knowledge/00_test_subcorpus/b.md`](../.claude/knowledge/00_test_subcorpus/b.md)

            ### 1.2 Topic A

            - Backing: [`.claude/knowledge/00_test_subcorpus/a.md`](../.claude/knowledge/00_test_subcorpus/a.md)
            """).strip(), encoding="utf-8")
        code, out = _run(tmp, "--check-outline-topological", str(outline))
        return (code == 1
                and "OUTLINE-003" in out
                and "b.md" in out
                and "a.md" in out)


def _check_outline_topological_same_leaf_prerequisite_passes() -> bool:
    """Round 32 [v4] (task69 / AC-55 carry-forward positive fixture): a
    synthetic outline that places a card and its declared prerequisite on the
    same leaf (multi-card-per-leaf pattern, e.g., the CB outline's parity /
    floor / conversion-premium leaf) must lint clean against
    `--check-outline-topological`. Pre-Round-32 the predicate used `>=` and
    falsely fired OUTLINE-003 on this case; the Round-32 repair changes the
    predicate to `>` (strict) so same-leaf prereqs are accepted."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            - card: `a.md`
              - prerequisite: none
            - card: `b.md`
              - prerequisite: `a.md`
            """).strip(), encoding="utf-8")
        (sub / "a.md").write_text("# a\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        (sub / "b.md").write_text("# b\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        outline = tmp / "volumes" / "test-outline.md"
        outline.parent.mkdir(parents=True, exist_ok=True)
        # Both `a` and `b` are backed by the same leaf (§1.1). With `b`
        # depending on `a`, the same-leaf placement is legitimate (multi-card
        # leaf) and must NOT fire OUTLINE-003.
        outline.write_text(textwrap.dedent("""
            # Test Outline

            ## Chapter 1

            ### 1.1 Topic A and B

            - Backing: [`.claude/knowledge/00_test_subcorpus/a.md`](../.claude/knowledge/00_test_subcorpus/a.md)
            - Backing: [`.claude/knowledge/00_test_subcorpus/b.md`](../.claude/knowledge/00_test_subcorpus/b.md)
            """).strip(), encoding="utf-8")
        code, out = _run(tmp, "--check-outline-topological", str(outline))
        return code == 0 and "OUTLINE-003" not in out


def _check_outline_topological_appendix_flag_per_line_only() -> bool:
    """Round 33 [v4] (task70 / AC-55 carry-forward regression fixture):
    when an outline leaf contains BOTH an appendix-flagged link AND a
    non-flagged backing-card link, the topological check must skip ONLY the
    flagged line — the non-flagged sibling must still participate in the
    topology audit. Pre-Round-33 the predicate also tested
    `leaf_has_appendix_flag`, which over-broadly skipped every line in any
    leaf containing any flagged link, silently masking topology violations
    on non-flagged sibling links."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_dependency_order.md").write_text(textwrap.dedent("""
            # Test deps

            - card: `a.md`
              - prerequisite: none
            - card: `b.md`
              - prerequisite: `a.md`
            - card: `c.md`
              - prerequisite: none
            """).strip(), encoding="utf-8")
        (sub / "a.md").write_text("# a\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        (sub / "b.md").write_text("# b\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        (sub / "c.md").write_text("# c\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        outline = tmp / "volumes" / "test-outline.md"
        outline.parent.mkdir(parents=True, exist_ok=True)
        # §1.1 has TWO backing links: `c` (appendix-flagged, must be skipped)
        # AND `b` (non-flagged, must participate in topology). `b`'s
        # prerequisite `a` appears in the strictly later §1.2 leaf → topology
        # violation on `b`. Pre-Round-33 the whole-leaf skip silently masked
        # the violation; post-Round-33 OUTLINE-003 fires for `b`.
        outline.write_text(textwrap.dedent("""
            # Test Outline

            ## Chapter 1

            ### 1.1 Topic B (with reference link)

            - Backing: [`.claude/knowledge/00_test_subcorpus/c.md`](../.claude/knowledge/00_test_subcorpus/c.md) [reference-only]
            - Backing: [`.claude/knowledge/00_test_subcorpus/b.md`](../.claude/knowledge/00_test_subcorpus/b.md)

            ### 1.2 Topic A

            - Backing: [`.claude/knowledge/00_test_subcorpus/a.md`](../.claude/knowledge/00_test_subcorpus/a.md)
            """).strip(), encoding="utf-8")
        code, out = _run(tmp, "--check-outline-topological", str(outline))
        return (code == 1
                and "OUTLINE-003" in out
                and "b.md" in out
                and "a.md" in out)


def _check_outline_topological_no_dep_file_controlled_error() -> bool:
    """Round 4 [v4] (task55b / AC-55 negative fixture, controlled-error path):
    when the outline references a subcorpus that has no `_dependency_order.md`,
    the check must emit a controlled error (sys.exit(2) + stderr message)
    rather than letting a Python traceback escape — per BL-20260504
    controlled-error-contract Round-17 generalization."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        # Card exists on disk but NO _dependency_order.md file.
        (sub / "a.md").write_text("# a\n\n## Intuition\n\nx **Source:** y.\n",
                                  encoding="utf-8")
        outline = tmp / "volumes" / "test-outline.md"
        outline.parent.mkdir(parents=True, exist_ok=True)
        outline.write_text(textwrap.dedent("""
            # Test Outline

            ## Chapter 1

            ### 1.1 Topic A

            - Backing: [`.claude/knowledge/00_test_subcorpus/a.md`](../.claude/knowledge/00_test_subcorpus/a.md)
            """).strip(), encoding="utf-8")
        code, out = _run(tmp, "--check-outline-topological", str(outline))
        return (code == 2
                and "Traceback" not in out
                and "_dependency_order.md" in out
                and "00_test_subcorpus" in out)


def _check_primitives_overwide_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        long_line = "x" * 90
        (sub / "_diagram_primitives.md").write_text(
            "# Primitives\n\n<!-- primitive: too-wide -->\n```\n"
            + long_line + "\n```\n",
            encoding="utf-8",
        )
        code, out = _run(tmp, "--check-primitives")
        return code == 1 and "PRIM-001" in out


def _check_primitives_missing_comment_in_card_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        prim_body_lines = ["  payoff", "   ^", "   |", "   +---->"]
        prim_body = "\n".join(prim_body_lines)
        (sub / "_diagram_primitives.md").write_text(
            "# Primitives\n\n<!-- primitive: simple -->\n```\n"
            + prim_body + "\n```\n",
            encoding="utf-8",
        )
        (sub / "card.md").write_text(
            "# Card\n\n```\n" + prim_body + "\n```\n",
            encoding="utf-8",
        )
        code, out = _run(tmp, "--check-primitives")
        return code == 1 and "PRIM-002" in out


def _check_primitives_unknown_name_in_card_rejected() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_diagram_primitives.md").write_text(
            "# Primitives\n\n<!-- primitive: known -->\n```\n"
            "payoff line 1\npayoff line 2\n```\n",
            encoding="utf-8",
        )
        (sub / "card.md").write_text(
            "# Card\n\n```\n"
            "<!-- primitive: unknown source: _diagram_primitives.md -->\n"
            "payoff line 1\npayoff line 2\n"
            "```\n",
            encoding="utf-8",
        )
        code, out = _run(tmp, "--check-primitives")
        return code == 1 and "PRIM-004" in out


def _check_primitives_empty_body_in_card_rejected() -> bool:
    """A card with the primitive instantiation comment but an empty/whitespace-
    only body must trip PRIM-005 (drift)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = _make_skeleton(tmp)
        (sub / "_diagram_primitives.md").write_text(
            "# Primitives\n\n<!-- primitive: simple -->\n```\n"
            "payoff line 1\npayoff line 2\n```\n",
            encoding="utf-8",
        )
        (sub / "card.md").write_text(
            "# Card\n\n```\n"
            "<!-- primitive: simple source: _diagram_primitives.md -->\n"
            "   \n"
            "```\n",
            encoding="utf-8",
        )
        code, out = _run(tmp, "--check-primitives")
        return code == 1 and "PRIM-005" in out and "empty body" in out


import re

_PRIMITIVE_HEADER_RE = re.compile(r"<!--\s*primitive:\s*([A-Za-z0-9_\-]+)\s*-->")


def _live_primitive_names(registry_path: Path) -> set[str]:
    """Parse the canonical primitive names from a live registry file.

    Returns the set of names that appear as `<!-- primitive: <name> -->`
    anchors in the registry. Used by the AC-70 v5 regression tests below.
    """
    text = registry_path.read_text(encoding="utf-8")
    return set(_PRIMITIVE_HEADER_RE.findall(text))


def _check_v5_03_canonical_primitives_present() -> bool:
    """v5 AC-70 regression: 03's `_diagram_primitives.md` MUST declare the
    canonical primitive set required by the v5 plan AC-70.

    The plan-required canonical names are: t-account, accrual-to-cash-bridge,
    statement-articulation-map, ratio-decomposition-tree,
    reporting-quality-ladder. The Round-1/2 implementation also added
    inventory-cost-flow as the 6th primitive (Batch-2 inventory card support).
    Any future rename or omission of a plan-required name fires this test.

    Round 2 closed AC-70 by renaming 08's prior `t-account` to `cb-t-account`
    and 03's prior `fra-t-account` to `t-account`; this test locks the
    post-remediation contract so a future regression cannot silently drop
    `t-account` from 03's registry.
    """
    registry = REPO_ROOT / ".claude" / "knowledge" / \
        "03_financial_reporting_analysis" / "_diagram_primitives.md"
    if not registry.exists():
        return False
    names = _live_primitive_names(registry)
    required = {
        "t-account",
        "accrual-to-cash-bridge",
        "statement-articulation-map",
        "ratio-decomposition-tree",
        "reporting-quality-ladder",
        "inventory-cost-flow",
    }
    return required.issubset(names)


def _check_v5_08_t_account_renamed_to_cb_t_account() -> bool:
    """v5 AC-70 regression: 08's `_diagram_primitives.md` MUST declare
    `cb-t-account` and MUST NOT declare a generic `t-account`.

    Codex Round-2 review's Blocking Side Issue 1 required deterministic
    coverage of the Round-2 split: 03 owns the canonical `t-account`; 08's
    CB-specific issuer T-account is renamed to `cb-t-account` to clear the
    name. A future regression that re-adds a generic `t-account` to 08
    (which would re-collide with 03 via PRIM-005 anyway) is caught here
    BEFORE the collision check fires, with a clearer name-contract error
    surface.
    """
    registry = REPO_ROOT / ".claude" / "knowledge" / \
        "08_convertible_bonds" / "_diagram_primitives.md"
    if not registry.exists():
        return False
    names = _live_primitive_names(registry)
    return "cb-t-account" in names and "t-account" not in names


def _check_v5_08_generic_t_account_would_be_rejected() -> bool:
    """v5 AC-70 negative companion: a hypothetical 08 registry that
    re-introduces a generic `t-account` MUST be rejected by
    `_check_v5_08_t_account_renamed_to_cb_t_account`.

    This is a self-referential test on the live regression test above:
    we synthesize a temp registry with the wrong name and assert the
    parser surfaces the stale name. The check verifies our parser
    detection logic, not the lint runner.
    """
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        bad = tmp / "_diagram_primitives.md"
        bad.write_text(
            "# Primitives\n\n<!-- primitive: t-account -->\n```\nx\n```\n",
            encoding="utf-8",
        )
        names = _live_primitive_names(bad)
        # The parser detects the stale name; cb-t-account would NOT be present
        # and generic t-account WOULD be present, so the AC-70 contract test
        # would (correctly) return False.
        return "t-account" in names and "cb-t-account" not in names


def main() -> int:
    tests = [
        ("deps clean passes", _check_deps_clean_passes),
        ("deps cycle rejected", _check_deps_cycle_rejected),
        ("deps missing prerequisite rejected", _check_deps_missing_prerequisite_rejected),
        ("deps first-batch external prereq rejected", _check_deps_first_batch_external_prereq_rejected),
        ("deps H3 first-batch external prereq rejected (Round 25 fix)",
         _check_deps_h3_first_batch_external_prereq_rejected),
        ("deps missing non-first-batch card rejected",
         _check_deps_missing_non_first_batch_card_on_disk_rejected),
        ("deps missing first-batch card rejected",
         _check_deps_missing_first_batch_card_on_disk_rejected),
        ("deps undeclared on-disk card rejected",
         _check_deps_undeclared_on_disk_card_rejected),
        ("deps README.md not required in graph",
         _check_deps_readme_md_not_required_in_graph),
        ("deps (planned) card exempts DEP-004 (Round 3 v4 fix)",
         _check_deps_planned_card_exempts_dep004),
        ("deps cycle in planned graph still rejected (Round 3 v4)",
         _check_deps_cycle_in_planned_graph_rejected),
        ("deps planned card with unknown prereq still rejected (Round 3 v4)",
         _check_deps_planned_card_unknown_prereq_rejected),
        ("deps full 24-card 05 planned DAG passes (Round 4 v4 task52g)",
         _check_deps_full_24_planned_05_dag_passes),
        ("outline-topological DAG-respecting order passes (Round 4 v4 task55b)",
         _check_outline_topological_dag_respecting_order_passes),
        ("outline-topological card before prereq rejected (Round 4 v4 task55b)",
         _check_outline_topological_card_before_prereq_rejected),
        ("outline-topological same-leaf prerequisite passes (Round 32 v4 task69)",
         _check_outline_topological_same_leaf_prerequisite_passes),
        ("outline-topological appendix flag per-line only (Round 33 v4 task70)",
         _check_outline_topological_appendix_flag_per_line_only),
        ("outline-topological no dep file controlled error (Round 4 v4 task55b)",
         _check_outline_topological_no_dep_file_controlled_error),
        ("primitives overwide rejected", _check_primitives_overwide_rejected),
        ("primitives missing comment rejected", _check_primitives_missing_comment_in_card_rejected),
        ("primitives unknown-name rejected", _check_primitives_unknown_name_in_card_rejected),
        ("primitives empty-body rejected", _check_primitives_empty_body_in_card_rejected),
        ("v5 AC-70 03 canonical primitive set present (Round-3 regression)",
         _check_v5_03_canonical_primitives_present),
        ("v5 AC-70 08 t-account renamed to cb-t-account (Round-3 regression)",
         _check_v5_08_t_account_renamed_to_cb_t_account),
        ("v5 AC-70 negative: generic 08 t-account would be rejected (Round-3)",
         _check_v5_08_generic_t_account_would_be_rejected),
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
