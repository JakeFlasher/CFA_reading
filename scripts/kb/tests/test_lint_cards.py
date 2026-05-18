#!/usr/bin/env python3
"""Fixture-driven tests for `scripts/kb/lint_cards.py`.

The fixture suite under `lint_cards_fixtures/` has three buckets — `prohibited`,
`allowed`, `ignored` — plus an `epub_blacklist` bucket. Each fixture's expected
verdict is encoded in its directory:

    prohibited/      → linter MUST exit non-zero (rejection)
    allowed/         → linter MUST exit 0 (clean pass)
    ignored/         → linter MUST exit 0 (numerical-looking citations are tolerated)
    epub_blacklist/  → linter MUST exit non-zero (EPUB rejection)

Run from repo root:

    python3 scripts/kb/tests/test_lint_cards.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def _run_linter(fixture: Path, repo_root: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, "scripts/kb/lint_cards.py", "--root", str(repo_root), str(fixture)],
        check=False, capture_output=True, text=True, encoding="utf-8",
        cwd=str(repo_root),
    )
    return proc.returncode, proc.stdout + proc.stderr


def _expected_outcome(bucket: str) -> bool:
    if bucket in (
        "prohibited",
        "epub_blacklist",
        "density_failure",
        "cfa_disambiguation",
    ):
        return False
    return True


def _run_linter_in_tmp(tmp_root: Path, card_relpath: str) -> tuple[int, str]:
    """Run lint_cards.py with --root pointing at a synthetic tmp tree."""
    proc = subprocess.run(
        [sys.executable, "scripts/kb/lint_cards.py", "--root", str(tmp_root),
         str(tmp_root / card_relpath)],
        check=False, capture_output=True, text=True, encoding="utf-8",
        cwd=str(Path(__file__).resolve().parents[3]),
    )
    return proc.returncode, proc.stdout + proc.stderr


def _run_check_document_in_tmp(tmp_root: Path, volume_path: Path) -> tuple[int, str]:
    """Run lint_cards.py --check-document --strict against a volume in a
    synthetic tmp tree. Used by the TRANS-001 fixtures."""
    repo_root = Path(__file__).resolve().parents[3]
    proc = subprocess.run(
        [sys.executable, str(repo_root / "scripts" / "kb" / "lint_cards.py"),
         "--root", str(tmp_root), "--check-document", str(volume_path), "--strict"],
        check=False, capture_output=True, text=True, encoding="utf-8",
        cwd=str(repo_root),
    )
    return proc.returncode, proc.stdout + proc.stderr


def _check_cite012_blocks_unauthorized_subcorpus() -> bool:
    """AC-14 / CITE-012: a card under `08_convertible_bonds/` citing a row
    whose `subcorpora` list does NOT include `08` is rejected."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 cite-012-fixture"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf"
        (tmp / "Convertible_Bonds" / "classic_pricing_books_english").mkdir(parents=True, exist_ok=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 06 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: practitioner
            ---

            # cb-cite012-fixture

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "cb-cite012-fixture.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/08_convertible_bonds/cb-cite012-fixture.md")
        return code != 0 and "CITE-012" in out


def _check_v3_source_stance_primary_cfa_passes() -> bool:
    """v3 AC-35 + Round-8 FM006: a card with `Source Stance: primary-cfa`
    paired with the CFA L1 combined PDF as Primary raw source is accepted
    by the linter without FM005 (enum) or FM006 (combination) violations."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v3-stance-positive"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} Vol.6/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            Source Stance: primary-cfa
            ---

            # pm-v3-stance-positive

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-v3-stance-positive.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-v3-stance-positive.md")
        return code == 0 and "FM005" not in out and "FM006" not in out


def _check_fm006_primary_cochrane_extension_passes() -> bool:
    """Round-8 FM006 positive: `CFA Relevance: extension` +
    `Source Stance: primary-cochrane` + Cochrane PDF as Primary raw source
    is the canonical valid combination for an asset-pricing-theory
    extension card. No FM006."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-cochrane-positive"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "09_Portfolio_Management_and_Asset_Pricing/"
            "Cochrane_2005_Asset_Pricing_Revised.pdf"
        )
        (tmp / "09_Portfolio_Management_and_Asset_Pricing").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-cochrane
            ---

            # pm-fm006-cochrane-positive

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-fm006-cochrane-positive.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-fm006-cochrane-positive.md")
        return code == 0 and "FM006" not in out


def _check_fm006_primary_cochrane_with_core_relevance_rejected() -> bool:
    """Round-8 FM006 negative: `CFA Relevance: core` + `Source Stance:
    primary-cochrane` violates DEC-16 and must fire FM006."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-cochrane-core-negative"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "09_Portfolio_Management_and_Asset_Pricing/"
            "Cochrane_2005_Asset_Pricing_Revised.pdf"
        )
        (tmp / "09_Portfolio_Management_and_Asset_Pricing").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: primary-cochrane
            ---

            # pm-fm006-cochrane-core-negative

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-fm006-cochrane-core-negative.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-fm006-cochrane-core-negative.md")
        return code != 0 and "FM006" in out and "primary-cochrane" in out


def _check_fm006_legacy_practitioner_with_cochrane_primary_in_09_rejected() -> bool:
    """Round-11 FM006 negative: a 09 card with legacy `Source Stance:
    practitioner` plus Cochrane PDF as Primary raw source plus
    `CFA Relevance: core` (with a LOS field to satisfy FM004) must
    fire FM006. The Round-8/9/10 per-stance checks did not cover
    legacy stances; the Codex Round-10 review surfaced this bypass.
    Round 11's per-subcorpus check fires independently of stance value."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-legacy-stance-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "09_Portfolio_Management_and_Asset_Pricing/"
            "Cochrane_2005_Asset_Pricing_Revised.pdf"
        )
        (tmp / "09_Portfolio_Management_and_Asset_Pricing").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: practitioner
            ---

            # pm-fm006-legacy-stance-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-fm006-legacy-stance-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-fm006-legacy-stance-bypass.md")
        return (code != 0
                and "FM006" in out
                and "Cochrane" in out
                and "DEC-16" in out)


def _check_fm006_legacy_mixed_with_cfa_primary_in_09_rejected() -> bool:
    """Round-12 FM006 negative: a 09 card with legacy `Source Stance:
    mixed` and the canonical CFA L1 combined PDF as Primary raw source
    must fire FM006. The Round-11 per-09-subcorpus primary-PDF branch
    only catches Cochrane / Pedersen primaries; a legacy stance with
    a CFA primary on a core card bypasses every Round-8/9/10/11
    branch. Round 12's per-09-subcorpus stance-vocabulary branch
    closes that bypass. The diagnostic must mention the v3 stance
    vocabulary and identify the legacy stance value."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-legacy-mixed-cfa-primary-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} Vol.6/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            Source Stance: mixed
            ---

            # pm-fm006-legacy-mixed-cfa-primary-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-fm006-legacy-mixed-cfa-primary-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-fm006-legacy-mixed-cfa-primary-bypass.md")
        return (code != 0
                and "FM006" in out
                and "v3 stance vocabulary" in out
                and "mixed" in out)


def _check_fm006_supporting_only_with_cfa_primary_passes() -> bool:
    """Round-10 FM006 positive: `Source Stance: supporting-only` paired
    with the CFA L1 combined PDF as Primary raw source is the canonical
    valid combination (the source-role map defines supporting-only as a
    stance for cards whose Primary raw source is CFA Vol.6 with Cochrane
    or Pedersen optionally appearing only in Supporting sources)."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-supporting-only-positive"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} Vol.6/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            Source Stance: supporting-only
            ---

            # pm-fm006-supporting-only-positive

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-fm006-supporting-only-positive.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-fm006-supporting-only-positive.md")
        return code == 0 and "FM006" not in out


def _check_fm006_supporting_only_with_cochrane_primary_rejected() -> bool:
    """Round-10 FM006 negative: `Source Stance: supporting-only` paired
    with the Cochrane PDF as Primary raw source must fire FM006. The
    Codex Round-9 review surfaced this as a validation loophole — the
    enum admission allowed core cards to publish with Cochrane /
    Pedersen as Primary, contradicting the source-role map's
    supporting-only-on-CFA-core constraint."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-supporting-only-cochrane-primary"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "09_Portfolio_Management_and_Asset_Pricing/"
            "Cochrane_2005_Asset_Pricing_Revised.pdf"
        )
        (tmp / "09_Portfolio_Management_and_Asset_Pricing").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: supporting-only
            ---

            # pm-fm006-supporting-only-cochrane-primary

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-fm006-supporting-only-cochrane-primary.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-fm006-supporting-only-cochrane-primary.md")
        return (code != 0
                and "FM006" in out
                and "supporting-only" in out
                and "Cochrane" in out)


def _check_fm006_supporting_only_on_extension_rejected() -> bool:
    """Round-13 FM006 negative: `Source Stance: supporting-only` paired
    with `CFA Relevance: extension` (and a CFA L1 combined PDF as
    Primary, otherwise the existing CFA-required check fires) must
    also fire FM006. Codex Round-12 review surfaced this loophole:
    the Round-10 supporting-only branch enforced the primary-anchor
    portion of the role-map contract but did not enforce the role
    map's CFA-core scope reservation. An extension card can only
    declare `primary-cochrane` or `primary-pedersen` per DEC-16/17;
    `supporting-only` is reserved for CFA-core cards."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-supporting-only-on-extension"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} Vol.6/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: supporting-only
            ---

            # pm-fm006-supporting-only-on-extension

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-fm006-supporting-only-on-extension.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-fm006-supporting-only-on-extension.md")
        return (code != 0
                and "FM006" in out
                and "supporting-only" in out
                and "DEC-16/17" in out
                and "extension" in out)


def _check_fm006_primary_cfa_on_extension_rejected() -> bool:
    """Round-9 FM006 negative: `CFA Relevance: extension` +
    `Source Stance: primary-cfa` violates the source-role map
    (extension cards must use primary-cochrane or primary-pedersen
    per DEC-16/17). Even when the Primary raw source is the CFA
    combined PDF, the combination must fire FM006."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-cfa-on-extension"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} Vol.6/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-cfa
            ---

            # pm-fm006-cfa-on-extension

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-fm006-cfa-on-extension.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-fm006-cfa-on-extension.md")
        return (code != 0
                and "FM006" in out
                and "primary-cfa" in out
                and "extension" in out)


def _check_fm006_primary_pedersen_with_wrong_primary_rejected() -> bool:
    """Round-8 FM006 negative: `Source Stance: primary-pedersen` paired
    with a non-Pedersen Primary raw source must fire FM006."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-pedersen-wrong-primary"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "test_subcorpus_09/fix.pdf"
        (tmp / "test_subcorpus_09").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-pedersen
            ---

            # pm-fm006-pedersen-wrong-primary

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-fm006-pedersen-wrong-primary.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-fm006-pedersen-wrong-primary.md")
        return code != 0 and "FM006" in out and "primary-pedersen" in out


def _check_unknown_source_stance_rejected() -> bool:
    """v3 AC-35 negative: an unknown `Source Stance:` value still triggers
    FM005 even after the enum extension. Guards against accidentally
    accepting any string."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v3-stance-negative"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "test_subcorpus_09/fix.pdf"
        (tmp / "test_subcorpus_09").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: invalid-foo-bar
            ---

            # pm-v3-stance-negative

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "pm-v3-stance-negative.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/09_portfolio_management_and_asset_pricing/pm-v3-stance-negative.md")
        return code != 0 and "FM005" in out and "invalid-foo-bar" in out


def _check_v4_source_stance_primary_damodaran_passes() -> bool:
    """v4 AC-50 positive: a 05 card with `Source Stance: primary-damodaran`
    paired with the Damodaran PDF as Primary raw source is accepted by the
    linter without FM005 (enum) or FM006 (per-stance combination)
    violations. Mirrors `_check_v3_source_stance_primary_cfa_passes` for
    the v4 vocabulary."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v4-stance-primary-damodaran-positive"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "05_Equity/Damodaran_Investment_Valuation_4ed.pdf"
        (tmp / "05_Equity").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 05 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "05_equity"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: primary-damodaran
            ---

            # eq-v4-stance-primary-damodaran-positive

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "eq-v4-stance-primary-damodaran-positive.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/05_equity/eq-v4-stance-primary-damodaran-positive.md")
        return code == 0 and "FM005" not in out and "FM006" not in out


def _check_fm006_per_05_primary_cochrane_on_05_rejected() -> bool:
    """v4 AC-51 per-05-subcorpus FM006 negative: a 05 card with
    `Source Stance: primary-cochrane` (a v3 stance reserved for 09
    extension cards) bypasses every per-stance and per-09-subcorpus
    branch, so the per-05 branch must fire FM006. Mirrors the v3
    Round-12 per-09-subcorpus stance vocabulary discipline.

    The diagnostic must mention subcorpus 05, the required
    `primary-damodaran` stance, and identify the offending stance
    value."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-05-primary-cochrane-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "09_Portfolio_Management_and_Asset_Pricing/"
            "Cochrane_2005_Asset_Pricing_Revised.pdf"
        )
        (tmp / "09_Portfolio_Management_and_Asset_Pricing").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 05, 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "05_equity"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-cochrane
            ---

            # eq-fm006-per-05-primary-cochrane-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "eq-fm006-per-05-primary-cochrane-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/05_equity/eq-fm006-per-05-primary-cochrane-bypass.md")
        return (code != 0
                and "FM006" in out
                and "subcorpus 05" in out
                and "primary-damodaran" in out
                and "primary-cochrane" in out)


def _check_fm006_per_05_supporting_only_on_05_rejected() -> bool:
    """v4 AC-51 per-05-subcorpus FM006 negative: a 05 card with
    `Source Stance: supporting-only` (a v3 meta-tag reserved for 09
    CFA-core cards) must fire FM006 at the per-05 branch. Catches the
    v3-Round-9/10 supporting-only bypass class on 05."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-05-supporting-only-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 05 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "05_equity"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} Vol.4/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            Source Stance: supporting-only
            ---

            # eq-fm006-per-05-supporting-only-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "eq-fm006-per-05-supporting-only-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/05_equity/eq-fm006-per-05-supporting-only-bypass.md")
        return (code != 0
                and "FM006" in out
                and "subcorpus 05" in out
                and "primary-damodaran" in out
                and "supporting-only" in out)


def _check_fm006_per_05_legacy_practitioner_on_05_rejected() -> bool:
    """v4 AC-51 per-05-subcorpus FM006 negative: a 05 card with the
    legacy `Source Stance: practitioner` (admissible globally for
    06/07/08) must fire FM006 at the per-05 branch. Mirrors the v3
    Round-12 per-09-subcorpus rejection of legacy stances."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-05-legacy-practitioner-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "05_Equity/Damodaran_Investment_Valuation_4ed.pdf"
        (tmp / "05_Equity").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 05 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "05_equity"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: practitioner
            ---

            # eq-fm006-per-05-legacy-practitioner-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "eq-fm006-per-05-legacy-practitioner-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/05_equity/eq-fm006-per-05-legacy-practitioner-bypass.md")
        return (code != 0
                and "FM006" in out
                and "subcorpus 05" in out
                and "primary-damodaran" in out
                and "practitioner" in out)


def _check_v5_source_stance_primary_penman_passes() -> bool:
    """v5 AC-67 positive: a 03 card with `Source Stance: primary-penman`
    paired with the Penman 5ed PDF as Primary raw source is accepted by
    the linter without FM005 (enum) or FM006 (per-stance combination)
    violations. Mirrors `_check_v4_source_stance_primary_damodaran_passes`
    for the v5 vocabulary."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v5-stance-primary-penman-positive"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "03_Financial_Reporting_Analysis/"
            "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
        )
        (tmp / "03_Financial_Reporting_Analysis").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 03 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-penman
            ---

            # fra-v5-stance-primary-penman-positive

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "fra-v5-stance-primary-penman-positive.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/03_financial_reporting_analysis/fra-v5-stance-primary-penman-positive.md")
        return code == 0 and "FM005" not in out and "FM006" not in out


def _check_v5_unknown_source_stance_rejected_after_penman_extension() -> bool:
    """v5 AC-67 negative: an unknown `Source Stance:` value still triggers
    FM005 even after the v5 enum extension added `primary-penman`. Guards
    against the enum extension accidentally widening admission."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v5-stance-unknown-after-penman"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "03_Financial_Reporting_Analysis/"
            "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
        )
        (tmp / "03_Financial_Reporting_Analysis").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 03 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-bogus-v5
            ---

            # fra-v5-stance-unknown-negative

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "fra-v5-stance-unknown-negative.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/03_financial_reporting_analysis/fra-v5-stance-unknown-negative.md")
        return code != 0 and "FM005" in out and "primary-bogus-v5" in out


def _check_v5_primary_penman_with_non_penman_primary_rejected() -> bool:
    """v5 AC-67 negative: a 03 card declaring `Source Stance: primary-penman`
    but pointing Primary raw source at a non-Penman PDF (e.g. the CFA L1
    combined PDF) must fire FM006 at the per-stance branch."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v5-primary-penman-wrong-pdf"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 03 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} Vol.2/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-penman
            ---

            # fra-v5-primary-penman-wrong-pdf

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "fra-v5-primary-penman-wrong-pdf.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/03_financial_reporting_analysis/fra-v5-primary-penman-wrong-pdf.md")
        return (code != 0
                and "FM006" in out
                and "primary-penman" in out)


def _check_v5_cite012_03_subcorpora_omitted_rejected() -> bool:
    """v5 AC-67 negative: a 03 card whose Primary raw source path IS in the
    matrix but whose `subcorpora` cell omits `03` triggers CITE-012. Probes
    the AC-14 / CITE-012 mechanism on the new 03 surface."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v5-cite012-03-omitted"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "03_Financial_Reporting_Analysis/"
            "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
        )
        (tmp / "03_Financial_Reporting_Analysis").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        # subcorpora cell deliberately omits 03 — the only authorized
        # subcorpus for this row is 99 (a placeholder that will not match
        # any real subcorpus dir), which forces CITE-012.
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 99 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-penman
            ---

            # fra-v5-cite012-03-omitted

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "fra-v5-cite012-03-omitted.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/03_financial_reporting_analysis/fra-v5-cite012-03-omitted.md")
        return code != 0 and "CITE-012" in out


def _check_fm006_per_03_primary_cochrane_on_03_rejected() -> bool:
    """v5 AC-68 per-03-subcorpus FM006 negative: a 03 card with
    `Source Stance: primary-cochrane` (a v3 stance reserved for 09
    extension cards) must fire FM006 at the per-03 branch. Mirrors the
    v3 Round-12 per-09 and v4 per-05 stance vocabulary discipline."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-03-primary-cochrane-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "09_Portfolio_Management_and_Asset_Pricing/"
            "Cochrane_2005_Asset_Pricing_Revised.pdf"
        )
        (tmp / "09_Portfolio_Management_and_Asset_Pricing").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 03, 09 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-cochrane
            ---

            # fra-fm006-per-03-primary-cochrane-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "fra-fm006-per-03-primary-cochrane-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/03_financial_reporting_analysis/fra-fm006-per-03-primary-cochrane-bypass.md")
        return (code != 0
                and "FM006" in out
                and "subcorpus 03" in out
                and "primary-penman" in out
                and "primary-cochrane" in out)


def _check_fm006_per_03_primary_damodaran_on_03_rejected() -> bool:
    """v5 AC-68 per-03-subcorpus FM006 negative: a 03 card with
    `Source Stance: primary-damodaran` (a v4 stance reserved for 05 cards)
    must fire FM006 at the per-03 branch."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-03-primary-damodaran-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "05_Equity/Damodaran_Investment_Valuation_4ed.pdf"
        (tmp / "05_Equity").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 03, 05 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: primary-damodaran
            ---

            # fra-fm006-per-03-primary-damodaran-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "fra-fm006-per-03-primary-damodaran-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/03_financial_reporting_analysis/fra-fm006-per-03-primary-damodaran-bypass.md")
        return (code != 0
                and "FM006" in out
                and "subcorpus 03" in out
                and "primary-penman" in out
                and "primary-damodaran" in out)


def _check_fm006_per_03_legacy_practitioner_on_03_rejected() -> bool:
    """v5 AC-68 per-03-subcorpus FM006 negative: a 03 card with the legacy
    `Source Stance: practitioner` (admissible globally for 06/07/08) must
    fire FM006 at the per-03 branch."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-03-legacy-practitioner-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "03_Financial_Reporting_Analysis/"
            "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
        )
        (tmp / "03_Financial_Reporting_Analysis").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 03 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: practitioner
            ---

            # fra-fm006-per-03-legacy-practitioner-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "fra-fm006-per-03-legacy-practitioner-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/03_financial_reporting_analysis/fra-fm006-per-03-legacy-practitioner-bypass.md")
        return (code != 0
                and "FM006" in out
                and "subcorpus 03" in out
                and "primary-penman" in out
                and "practitioner" in out)


def _check_fm006_per_01_legacy_theoretical_on_01_rejected() -> bool:
    """v7 AC-1 per-01-subcorpus FM006 negative: a 01 card with legacy
    `Source Stance: theoretical` (an admissible value globally for
    06/07/08 backwards compat) must fire FM006 at the per-01 branch.
    Mirrors the v3 Round-12 per-09, v4 per-05, and v5 per-03 stance
    vocabulary discipline. Guards the v7 AC-1 narrowing of admissible
    stances on 01 to `{primary-cfa-notes, primary-cfa}`."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-01-legacy-theoretical-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "notes/CFA_note_2.ocr.pdf"
        (tmp / "notes").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 01 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "01_quantitative_methods"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: theoretical
            ---

            # qm-fm006-per-01-legacy-theoretical-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "qm-fm006-per-01-legacy-theoretical-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/01_quantitative_methods/qm-fm006-per-01-legacy-theoretical-bypass.md")
        return (code != 0
                and "FM006" in out
                and "subcorpus 01" in out
                and "primary-cfa-notes" in out
                and "theoretical" in out)


def _check_fm006_per_17_legacy_practitioner_on_17_rejected() -> bool:
    """v8 AC-0 per-17-subcorpus FM006 negative: a 17 card with legacy
    `Source Stance: practitioner` (an admissible value globally for
    06/07/08 backwards compat) must fire FM006 at the per-17 branch.
    Mirrors the v3 Round-12 per-09, v4 per-05, v5 per-03, and v7 per-01
    stance vocabulary discipline. Guards the v8 AC-0 narrowing of
    admissible stances on 17 to `{primary-cfa, primary-cfa-notes}`."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-17-legacy-practitioner-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf")
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF (combined) | testfix | GOOD | `Vol.<N>/pp.<P-Q>` (per AC-2.1) | yes | primary | core | `{sha}` | 17 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "17_cross_cutting"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} Vol.6/pp.285-298
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: practitioner
            ---

            # cc-fm006-per-17-legacy-practitioner-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 Vol.6/pp.285-298.

            ## Definition

            Test definition. **Source:** test (2026) §1 Vol.6/pp.285-298.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 Vol.6/pp.285-298.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "cc-fm006-per-17-legacy-practitioner-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/17_cross_cutting/cc-fm006-per-17-legacy-practitioner-bypass.md")
        return (code != 0
                and "FM006" in out
                and "subcorpus 17" in out
                and "primary-cfa" in out
                and "practitioner" in out)


def _check_fm006_per_17_primary_damodaran_on_17_rejected() -> bool:
    """v8 AC-0 per-17-subcorpus FM006 negative: a 17 card with v4 stance
    `Source Stance: primary-damodaran` (an admissible value globally for
    05 backwards compat) must fire FM006 at the per-17 branch. Guards
    the v8 AC-0 narrowing of admissible stances on 17 to
    `{primary-cfa, primary-cfa-notes}` by rejecting cross-subcorpus
    stance leakage from 05."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-17-primary-damodaran-bypass"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = (
            "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf")
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF (combined) | testfix | GOOD | `Vol.<N>/pp.<P-Q>` (per AC-2.1) | yes | primary | core | `{sha}` | 17 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "17_cross_cutting"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} Vol.6/pp.285-298
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: primary-damodaran
            ---

            # cc-fm006-per-17-primary-damodaran-bypass

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 Vol.6/pp.285-298.

            ## Definition

            Test definition. **Source:** test (2026) §1 Vol.6/pp.285-298.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 Vol.6/pp.285-298.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "cc-fm006-per-17-primary-damodaran-bypass.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/17_cross_cutting/cc-fm006-per-17-primary-damodaran-bypass.md")
        return (code != 0
                and "FM006" in out
                and "subcorpus 17" in out
                and "primary-cfa-notes" in out
                and "primary-damodaran" in out)


def _check_fm006_per_17_primary_cfa_on_17_passes() -> bool:
    """v8 AC-0 per-17 FM006 positive: `Source Stance: primary-cfa` (the
    default for Standards / Code / GIPS doctrine cards anchored on CFA
    L1 Vol.6 Readings 56-60) must NOT fire FM006 on 17."""
    return _run_per_17_fm006_fixture("primary-cfa", expected_pass=True)


def _run_per_17_fm006_fixture(stance_value: str, *, expected_pass: bool) -> bool:
    """v8 AC-0 per-17-subcorpus FM006 helper: builds a minimal 17 card
    with the given `Source Stance` and asserts the per-17 FM006 branch
    behavior. `expected_pass=True` means the stance must be admitted
    (no FM006 fires at all — neither the per-17 branch nor any global
    branch); `expected_pass=False` means the stance must be rejected
    with a FM006 diagnostic mentioning `subcorpus 17` and the stance
    value verbatim.

    The positive `primary-cfa-notes` case must write the OCR'd notes
    PDF as `Primary raw source` to satisfy the global FM006 branch at
    `lint_cards.py:558-564` (`primary-cfa-notes` requires the notes
    PDF). All other cases use the CFA L1 combined PDF, which satisfies
    the global `primary-cfa` branch for the positive case and lets the
    negative cases trigger the per-17 rejection without interference
    from a separate global primary-source rule. Round-3 [P3] repair:
    the prior version unconditionally wrote the combined PDF, so the
    `primary-cfa-notes` positive case secretly tripped the global
    FM006 branch (whose message lacks the substring `subcorpus 17`)
    and the disjunctive predicate falsely reported PASS, leaving the
    actual notes-positive acceptance path untested."""
    import hashlib
    import tempfile
    import textwrap
    safe_stance = stance_value.replace(" ", "-").replace("/", "-")
    use_notes_pdf = expected_pass and stance_value == "primary-cfa-notes"
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = (f"%PDF-1.4 fm006-per-17-{safe_stance}-fixture").encode("utf-8")
        sha = hashlib.sha256(body).hexdigest()
        if use_notes_pdf:
            src_path_label = "notes/CFA_note_2.ocr.pdf"
            src_parent_dir = "notes"
            matrix_format = "PDF"
            matrix_citation = "pp.<N-M>"
            card_primary_citation = "pp.115-116"
            inline_citation = "pp.115-116"
        else:
            src_path_label = (
                "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf")
            src_parent_dir = "CFA_Program_Curriculum"
            matrix_format = "PDF (combined)"
            matrix_citation = "Vol.<N>/pp.<P-Q>` (per AC-2.1"
            card_primary_citation = "Vol.6/pp.285-298"
            inline_citation = "Vol.6/pp.285-298"
        (tmp / src_parent_dir).mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | {matrix_format} | testfix | GOOD | `{matrix_citation}` | yes | primary | core | `{sha}` | 17 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "17_cross_cutting"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} {card_primary_citation}
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: {stance_value}
            ---

            # cc-fm006-per-17-{safe_stance}-fixture

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 {inline_citation}.

            ## Definition

            Test definition. **Source:** test (2026) §1 {inline_citation}.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 {inline_citation}.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / f"cc-fm006-per-17-{safe_stance}-fixture.md").write_text(
            card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp,
            f".claude/knowledge/17_cross_cutting/cc-fm006-per-17-{safe_stance}-fixture.md")
        if expected_pass:
            return "FM006" not in out
        return (code != 0
                and "FM006" in out
                and "subcorpus 17" in out
                and stance_value in out)


def _check_fm006_per_17_primary_cfa_notes_on_17_passes() -> bool:
    """v8 AC-0 per-17 FM006 positive: `Source Stance: primary-cfa-notes`
    (the admissible stance for application case cards anchored on
    `notes/CFA_note_2.ocr.pdf` pp.115-117) must NOT fire FM006 on 17."""
    return _run_per_17_fm006_fixture("primary-cfa-notes", expected_pass=True)


def _check_fm006_per_17_legacy_theoretical_on_17_rejected() -> bool:
    """v8 AC-0 per-17 FM006 negative: legacy `theoretical` (admissible
    globally for 06/07/08) must fire FM006 on 17."""
    return _run_per_17_fm006_fixture("theoretical", expected_pass=False)


def _check_fm006_per_17_legacy_mixed_on_17_rejected() -> bool:
    """v8 AC-0 per-17 FM006 negative: legacy `mixed` (admissible globally
    for 06/07/08) must fire FM006 on 17."""
    return _run_per_17_fm006_fixture("mixed", expected_pass=False)


def _check_fm006_per_17_primary_cochrane_on_17_rejected() -> bool:
    """v8 AC-0 per-17 FM006 negative: v3 `primary-cochrane` (admissible
    globally for 09) must fire FM006 on 17."""
    return _run_per_17_fm006_fixture("primary-cochrane", expected_pass=False)


def _check_fm006_per_17_primary_pedersen_on_17_rejected() -> bool:
    """v8 AC-0 per-17 FM006 negative: v3 `primary-pedersen` (admissible
    globally for 09) must fire FM006 on 17."""
    return _run_per_17_fm006_fixture("primary-pedersen", expected_pass=False)


def _check_fm006_per_17_supporting_only_on_17_rejected() -> bool:
    """v8 AC-0 per-17 FM006 negative: v3 `supporting-only` (admissible
    globally for 09) must fire FM006 on 17."""
    return _run_per_17_fm006_fixture("supporting-only", expected_pass=False)


def _check_fm006_per_17_primary_penman_on_17_rejected() -> bool:
    """v8 AC-0 per-17 FM006 negative: v5 `primary-penman` (admissible
    globally for 03) must fire FM006 on 17."""
    return _run_per_17_fm006_fixture("primary-penman", expected_pass=False)


def _check_v4_unknown_source_stance_rejected_after_damodaran_extension() -> bool:
    """v4 AC-50 negative: an unknown `Source Stance:` value still triggers
    FM005 even after the v4 enum extension added `primary-damodaran`. Guards
    against the enum extension accidentally widening admission. Mirrors
    `_check_unknown_source_stance_rejected` for the v4 extension surface."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v4-stance-unknown-after-damodaran"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "05_Equity/Damodaran_Investment_Valuation_4ed.pdf"
        (tmp / "05_Equity").mkdir(parents=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 05 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "05_equity"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-bogus
            ---

            # eq-v4-stance-unknown-negative

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "eq-v4-stance-unknown-negative.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/05_equity/eq-v4-stance-unknown-negative.md")
        return code != 0 and "FM005" in out and "primary-bogus" in out


def _check_cite012_passes_when_subcorpus_is_authorized() -> bool:
    """AC-14 / CITE-012 positive path: subcorpus IS in the matrix's
    `subcorpora` list — citation passes (no CITE-012)."""
    import hashlib
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 cite-012-positive"
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf"
        (tmp / "Convertible_Bonds" / "classic_pricing_books_english").mkdir(parents=True, exist_ok=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 06, 08 |
            """).strip(), encoding="utf-8")
        sub = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
        sub.mkdir(parents=True)
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-hull
            ---

            # cb-cite012-positive

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test definition. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test math. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (sub / "cb-cite012-positive.md").write_text(card_text, encoding="utf-8")
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/08_convertible_bonds/cb-cite012-positive.md")
        return code == 0 and "CITE-012" not in out


_SHARED_GUIDE_TEMPLATE = """# Shared Style Guide

## Rigor Density Ceiling

text.

Rule ID: RULE-RIGOR-DENSITY

## ASCII Diagram Complexity

text.

Rule ID: RULE-ASCII-WIDTH

## Citation Density Rule

text.

Rule ID: RULE-CITE-TAIL

## Prohibited Patterns

text.

Rule ID: RULE-NUM-NO-WORKED-EXAMPLE

## Positive Exemplar

text.

## Negative Exemplar

text.
"""


def _setup_style_tree(tmp: Path, per_topic_text: str) -> None:
    knowledge = tmp / ".claude" / "knowledge"
    knowledge.mkdir(parents=True)
    (knowledge / "_style_guide_common.md").write_text(
        _SHARED_GUIDE_TEMPLATE, encoding="utf-8")
    sub = knowledge / "08_convertible_bonds"
    sub.mkdir()
    (sub / "_style_guide.md").write_text(per_topic_text, encoding="utf-8")


def _run_style_check(tmp: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, "scripts/kb/lint_cards.py",
         "--root", str(tmp), "--check-style-guide"],
        check=False, capture_output=True, text=True, encoding="utf-8",
        cwd=str(Path(__file__).resolve().parents[3]),
    )
    return proc.returncode, proc.stdout + proc.stderr


def _check_style002_missing_extends_rejected() -> bool:
    """STYLE-002: per-topic guide without `Extends:` is rejected."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _setup_style_tree(tmp, "# 08 guide\n\nNo extends declared.\n")
        code, out = _run_style_check(tmp)
        return code != 0 and "STYLE-002" in out


def _check_style002_present_passes() -> bool:
    """STYLE-002 positive: per-topic guide with `Extends:` passes."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _setup_style_tree(
            tmp,
            "# 08 guide\n\nExtends: ../_style_guide_common.md\n\nTopic prose.\n")
        code, out = _run_style_check(tmp)
        return code == 0 and "STYLE-002" not in out


def _check_style003_unknown_rule_id_rejected() -> bool:
    """STYLE-003: Overrides table references a rule ID not in shared guide."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        per_topic = (
            "# 08 guide\n\n"
            "Extends: ../_style_guide_common.md\n\n"
            "## Overrides\n\n"
            "| Rule ID | Override Text | Rationale |\n"
            "|---------|---------------|-----------|\n"
            "| RULE-NONEXISTENT | something | because |\n"
        )
        _setup_style_tree(tmp, per_topic)
        code, out = _run_style_check(tmp)
        return code != 0 and "STYLE-003" in out and "RULE-NONEXISTENT" in out


def _check_style003_empty_rationale_rejected() -> bool:
    """STYLE-003: Overrides row with empty rationale is rejected."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        per_topic = (
            "# 08 guide\n\n"
            "Extends: ../_style_guide_common.md\n\n"
            "## Overrides\n\n"
            "| Rule ID | Override Text | Rationale |\n"
            "|---------|---------------|-----------|\n"
            "| RULE-CITE-TAIL | per-topic override |  |\n"
        )
        _setup_style_tree(tmp, per_topic)
        code, out = _run_style_check(tmp)
        return code != 0 and "STYLE-003" in out and "empty rationale" in out


def _check_style003_valid_overrides_passes() -> bool:
    """STYLE-003 positive: a well-formed Overrides table passes."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        per_topic = (
            "# 08 guide\n\n"
            "Extends: ../_style_guide_common.md\n\n"
            "## Overrides\n\n"
            "| Rule ID | Override Text | Rationale |\n"
            "|---------|---------------|-----------|\n"
            "| RULE-CITE-TAIL | per-topic value | topic-specific reason |\n"
        )
        _setup_style_tree(tmp, per_topic)
        code, out = _run_style_check(tmp)
        return code == 0 and "STYLE-003" not in out


def _check_style001_missing_shared_guide_rejected() -> bool:
    """STYLE-001 (AC-15 repair): per-topic guide declaring `Extends:` to a
    nonexistent shared guide must NOT silently pass — the shared guide is
    a hard prerequisite for the inheritance contract."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        knowledge = tmp / ".claude" / "knowledge"
        knowledge.mkdir(parents=True)
        # Deliberately do NOT create _style_guide_common.md.
        sub = knowledge / "08_convertible_bonds"
        sub.mkdir()
        (sub / "_style_guide.md").write_text(
            "# 08\n\nExtends: ../_style_guide_common.md\n\nTopic prose.\n",
            encoding="utf-8")
        code, out = _run_style_check(tmp)
        return code != 0 and "STYLE-001" in out and "missing" in out


def _check_style001_zero_rule_ids_rejected() -> bool:
    """STYLE-001 (AC-15 repair): a shared guide that declares zero `Rule ID:`
    values is rejected — Overrides tables would have nothing to reference."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        knowledge = tmp / ".claude" / "knowledge"
        knowledge.mkdir(parents=True)
        # Shared guide with all 6 sections but NO Rule ID lines.
        no_rule_ids_shared = (
            "# Shared\n\n"
            "## Rigor Density Ceiling\n\nx\n\n"
            "## ASCII Diagram Complexity\n\nx\n\n"
            "## Citation Density Rule\n\nx\n\n"
            "## Prohibited Patterns\n\nx\n\n"
            "## Positive Exemplar\n\nx\n\n"
            "## Negative Exemplar\n\nx\n"
        )
        (knowledge / "_style_guide_common.md").write_text(
            no_rule_ids_shared, encoding="utf-8")
        sub = knowledge / "08_convertible_bonds"
        sub.mkdir()
        (sub / "_style_guide.md").write_text(
            "# 08\n\nExtends: ../_style_guide_common.md\n", encoding="utf-8")
        code, out = _run_style_check(tmp)
        return code != 0 and "STYLE-001" in out and "zero" in out


def _check_style002_extends_to_nonexistent_target_rejected() -> bool:
    """STYLE-002 (AC-15 repair): per-topic `Extends:` whose target resolves
    to the wrong path is rejected. Distinct from the missing-shared-guide
    case: here the shared guide DOES exist at the canonical path, but the
    per-topic guide names a different path."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _setup_style_tree(
            tmp,
            "# 08\n\n"
            "Extends: ../some_other_file.md\n\n"
            "Topic prose.\n",
        )
        code, out = _run_style_check(tmp)
        return code != 0 and "STYLE-002" in out


def _setup_two_subcorpus_tree(
    tmp: Path,
    src_card_text: str,
    target_card_text: str,
) -> None:
    """Build a minimal 2-subcorpus repo with a source card under 08 and a
    target card under 06 for AC-16 cross-subcorpus link tests."""
    import hashlib
    body = b"%PDF-1.4 ac16-cross"
    sha = hashlib.sha256(body).hexdigest()
    # v9 AC-3/4 alignment: synthetic test path matches the Hull constant so
    # the per-06 and per-08 FM006 branches admit `primary-hull` on the
    # test cards. Both 06 and 08 allow `primary-hull` per the v9 plan.
    src_path_label = "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf"
    (tmp / "Convertible_Bonds" / "classic_pricing_books_english").mkdir(parents=True)
    (tmp / src_path_label).write_bytes(body)
    (tmp / "_corpus_planning").mkdir()
    (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(
        "# matrix\n\n## Matrix\n\n"
        "| path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |\n"
        "|------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|\n"
        f"| `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | extension | `{sha}` | 06, 08 |\n",
        encoding="utf-8",
    )
    sub08 = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
    sub06 = tmp / ".claude" / "knowledge" / "06_fixed_income_and_credit"
    sub08.mkdir(parents=True)
    sub06.mkdir(parents=True)
    (sub08 / "cb-source.md").write_text(src_card_text, encoding="utf-8")
    (sub06 / "fi-target.md").write_text(target_card_text, encoding="utf-8")


def _ac16_target_card() -> str:
    """A 06 card with a heading anchor whose section carries `**Source:**`."""
    return (
        "---\n"
        "Use when: target\n"
        "Primary raw source: Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.1-2\n"
        "Supporting sources: -\n"
        "Repo touchpoints: -\n"
        "Out of scope: -\n"
        "Version family: testfix\n"
        "CFA Relevance: extension\n"
        "Source Stance: primary-hull\n"
        "deliverable-ready: true\n"
        "---\n\n"
        "# fi-target\n\n"
        "## Intuition\n\n"
        "```\n[]\n```\n\n"
        "Body. **Source:** test (2026) §1 pp.1-2.\n\n"
        "## Definition\n\n"
        "Body. **Source:** test (2026) §1 pp.1-2.\n\n"
        "## Mathematical Reasoning\n\n"
        "Body. **Source:** test (2026) §1 pp.1-2.\n\n"
        "## Yield Curve Detail\n\n"
        "Detail body. **Source:** test (2026) §1 pp.1-2.\n\n"
        "## See Also\n\n"
        "- none\n\n"
        "## Escalate to Raw When\n\n"
        "When in doubt. **Source:** test (2026) §1 pp.1-2.\n"
    )


def _ac16_source_card_with_see_also(link_path: str) -> str:
    """An 08 card whose `## See Also` bullet links across subcorpora."""
    return (
        "---\n"
        "Use when: source\n"
        "Primary raw source: Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.1-2\n"
        "Supporting sources: -\n"
        "Repo touchpoints: -\n"
        "Out of scope: -\n"
        "Version family: testfix\n"
        "CFA Relevance: extension\n"
        "Source Stance: primary-hull\n"
        "deliverable-ready: true\n"
        "---\n\n"
        "# cb-source\n\n"
        "## Intuition\n\n"
        "```\n[]\n```\n\n"
        "Body. **Source:** test (2026) §1 pp.1-2.\n\n"
        "## Definition\n\n"
        "Body. **Source:** test (2026) §1 pp.1-2.\n\n"
        "## Mathematical Reasoning\n\n"
        "Body. **Source:** test (2026) §1 pp.1-2.\n\n"
        "## See Also\n\n"
        f"- [fi-target]({link_path})\n\n"
        "## Escalate to Raw When\n\n"
        "When in doubt. **Source:** test (2026) §1 pp.1-2.\n"
    )


def _check_ac16_cross_subcorpus_see_also_resolves() -> bool:
    """AC-16 positive: a `## See Also` bullet linking across subcorpora to an
    existing file is accepted. The 08 card's link `(../06_*/fi-target.md)`
    must resolve."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _setup_two_subcorpus_tree(
            tmp,
            _ac16_source_card_with_see_also(
                "../06_fixed_income_and_credit/fi-target.md"),
            _ac16_target_card(),
        )
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/08_convertible_bonds/cb-source.md")
        return code == 0 and "DENS-002" not in out


def _check_ac16_cross_subcorpus_see_also_missing_target_rejected() -> bool:
    """AC-16 / Round-24 [P2]: a `## See Also` bullet whose link is
    syntactically valid but whose TARGET FILE does not exist is now
    rejected with DENS-002 (was the silently-passing [P2] defect)."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _setup_two_subcorpus_tree(
            tmp,
            _ac16_source_card_with_see_also(
                "../06_fixed_income_and_credit/MISSING.md"),
            _ac16_target_card(),
        )
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/08_convertible_bonds/cb-source.md")
        return code != 0 and "DENS-002" in out and "does not resolve" in out


def _check_ac17_outline_missing_backing_rejected() -> bool:
    """AC-17: outline leaf references a backing-card path that does not
    exist; gate emits OUTLINE-001."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
        sub.mkdir(parents=True)
        outline_dir = tmp / "plans"
        outline_dir.mkdir()
        outline = outline_dir / "test-outline.md"
        outline.write_text(
            "# Outline\n\n"
            "## Chapter 1\n\n"
            "### 1.1 Topic\n\n"
            "- Backing: [foo](../.claude/knowledge/08_convertible_bonds/MISSING.md)\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py", "--root", str(tmp),
             "--check-outline", str(outline)],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        return proc.returncode != 0 and "OUTLINE-001" in (proc.stdout + proc.stderr)


def _check_ac17_outline_orphan_card_rejected() -> bool:
    """AC-17: a card in the target subcorpus not referenced by any outline
    leaf is rejected with OUTLINE-002, unless flagged appendix/reference-only."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
        sub.mkdir(parents=True)
        # Two cards on disk, but the outline references only one.
        (sub / "cb-included.md").write_text("# included\n", encoding="utf-8")
        (sub / "cb-orphan.md").write_text("# orphan\n", encoding="utf-8")
        outline_dir = tmp / "plans"
        outline_dir.mkdir()
        outline = outline_dir / "test-outline.md"
        outline.write_text(
            "# Outline\n\n"
            "## Chapter 1\n\n"
            "### 1.1 Topic\n\n"
            "- Backing: [included](../.claude/knowledge/08_convertible_bonds/cb-included.md)\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py", "--root", str(tmp),
             "--check-outline", str(outline)],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        out = proc.stdout + proc.stderr
        return proc.returncode != 0 and "OUTLINE-002" in out and "cb-orphan" in out


def _check_ac17_unbacked_leaf_rejected() -> bool:
    """AC-17 (Round-3 repair): a leaf section with NO backing-card link
    is rejected with OUTLINE-001 unless flagged appendix/reference/
    out-of-scope. Codex Round-2 review found the gate accepted such leaves
    silently."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
        sub.mkdir(parents=True)
        (sub / "cb-included.md").write_text("# included\n", encoding="utf-8")
        outline_dir = tmp / "plans"
        outline_dir.mkdir()
        outline = outline_dir / "test-outline.md"
        outline.write_text(
            "# Outline\n\n"
            "## Chapter 1\n\n"
            "### 1.1 Included Topic\n\n"
            "- Backing: [included](../.claude/knowledge/08_convertible_bonds/cb-included.md)\n\n"
            "### 1.2 Unbacked Leaf\n\n"
            "Some prose explaining a topic with no backing card.\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py", "--root", str(tmp),
             "--check-outline", str(outline)],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        out = proc.stdout + proc.stderr
        return (proc.returncode != 0
                and "OUTLINE-001" in out
                and "1.2 Unbacked Leaf" in out)


def _check_ac17_unbacked_leaf_with_reference_only_flag_passes() -> bool:
    """AC-17 positive: an unbacked leaf flagged `[reference-only]` passes
    the gate. (Round 4: `[out-of-scope]` is no longer an exemption per
    the plan's appendix/reference-only contract.)"""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
        sub.mkdir(parents=True)
        (sub / "cb-included.md").write_text("# included\n", encoding="utf-8")
        outline_dir = tmp / "plans"
        outline_dir.mkdir()
        outline = outline_dir / "test-outline.md"
        outline.write_text(
            "# Outline\n\n"
            "## Chapter 1\n\n"
            "### 1.1 Included Topic\n\n"
            "- Backing: [included](../.claude/knowledge/08_convertible_bonds/cb-included.md)\n\n"
            "### 1.2 Out-of-scope Topic\n\n"
            "- [reference-only] covered by a separate volume\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py", "--root", str(tmp),
             "--check-outline", str(outline)],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        return proc.returncode == 0


def _check_ac17_non_card_markdown_leaf_rejected() -> bool:
    """AC-17 (Round-4 repair): a leaf whose only link is to an existing
    non-card markdown file (e.g. `plans/not-a-card.md` or `INDEX.md`)
    must be rejected with OUTLINE-001. The plan's leaf-coverage contract
    is "every leaf section maps to ≥1 existing CARD by relative path",
    not "any existing markdown file"."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
        sub.mkdir(parents=True)
        # Add a real card so target-subcorpus inference still works,
        # but the unbacked leaf links to a non-card file.
        (sub / "cb-real.md").write_text("# real\n", encoding="utf-8")
        outline_dir = tmp / "plans"
        outline_dir.mkdir()
        # Create a non-card markdown file under plans/.
        (outline_dir / "not-a-card.md").write_text(
            "# Not a card\n", encoding="utf-8")
        outline = outline_dir / "test-outline.md"
        outline.write_text(
            "# Outline\n\n"
            "## Chapter 1\n\n"
            "### 1.1 Real Topic\n\n"
            "- Backing: [real](../.claude/knowledge/08_convertible_bonds/cb-real.md)\n\n"
            "### 1.2 Non-card-only Leaf\n\n"
            "- Backing: [non-card](./not-a-card.md)\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py", "--root", str(tmp),
             "--check-outline", str(outline)],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        out = proc.stdout + proc.stderr
        return (proc.returncode != 0
                and "OUTLINE-001" in out
                and "does not qualify" in out)


def _check_cite013_placeholder_warning_default() -> bool:
    """AC-20 / CITE-013: a card body with `[UNCITED — verify]` token emits
    WARNING by default and exits 0 (drafting allowed)."""
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # Reuse minimal source matrix with a card under 06 subcorpus.
        sub = tmp / ".claude" / "knowledge" / "06_fixed_income_and_credit"
        sub.mkdir(parents=True)
        body = b"%PDF-1.4 cite-013-fix"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf"
        (tmp / "06_Fixed_Income_and_Credit").mkdir(parents=True, exist_ok=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(
            "# matrix\n\n## Matrix\n\n"
            "| path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |\n"
            "|------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|\n"
            f"| `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 06 |\n",
            encoding="utf-8",
        )
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-brigo
            ---

            # fi-test

            ## Intuition

            ```
            []
            ```

            Body. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            A claim with a placeholder. [UNCITED — verify]
            **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Body. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            When in doubt. **Source:** test (2026) §1 pp.1-2.
            """).strip()
        (sub / "fi-test.md").write_text(card_text, encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py", "--root", str(tmp),
             str(sub / "fi-test.md")],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        out = proc.stdout + proc.stderr
        return (proc.returncode == 0
                and "WARNING" in out
                and "CITE-013" in out)


def _check_cite013_document_mode_warning_default() -> bool:
    """AC-20 (Round-6 repair): `lint_cards.py --check-document <draft>`
    on a draft containing `[UNCITED — verify]` exits 0 with WARNING
    printed (drafting allowed). Codex Round-5 review found this path
    silently exited 0 because strict promotion only applied to
    `lint_cards_path`."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n"
            "Paragraph with [UNCITED — verify].\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py",
             "--check-document", str(doc)],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        out = proc.stdout + proc.stderr
        return (proc.returncode == 0
                and "WARNING" in out
                and "CITE-013" in out)


def _check_cite013_document_mode_strict_error() -> bool:
    """AC-20 (Round-6 repair): `lint_cards.py --check-document <draft>
    --strict` elevates CITE-013 WARNING to ERROR and exits 1.
    AC-26 closure depends on this path."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        doc = Path(td) / "draft.md"
        doc.write_text(
            "# Draft\n\n## Chapter 1\n\n"
            "Paragraph with [UNCITED — verify].\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py",
             "--check-document", str(doc), "--strict"],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        out = proc.stdout + proc.stderr
        return (proc.returncode != 0
                and "ERROR" in out
                and "CITE-013" in out)


def _check_cite013_placeholder_strict_error() -> bool:
    """AC-20 / CITE-013 closure-time: under `--strict`, the WARNING
    becomes an ERROR and exit code is 1."""
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = tmp / ".claude" / "knowledge" / "06_fixed_income_and_credit"
        sub.mkdir(parents=True)
        body = b"%PDF-1.4 cite-013-strict"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        src_path_label = "06_Fixed_Income_and_Credit/Brigo_Mercurio_Interest_Rate_Models_Theory_and_Practice.pdf"
        (tmp / "06_Fixed_Income_and_Credit").mkdir(parents=True, exist_ok=True)
        (tmp / src_path_label).write_bytes(body)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(
            "# matrix\n\n## Matrix\n\n"
            "| path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |\n"
            "|------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|\n"
            f"| `{src_path_label}` | PDF | testfix | GOOD | `pp.<N-M>` | yes | primary | core | `{sha}` | 06 |\n",
            encoding="utf-8",
        )
        card_text = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_path_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-brigo
            ---

            # fi-test

            ## Intuition

            ```
            []
            ```

            Body. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            A claim with a placeholder. [UNCITED — verify]
            **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Body. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            When in doubt. **Source:** test (2026) §1 pp.1-2.
            """).strip()
        (sub / "fi-test.md").write_text(card_text, encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py", "--root", str(tmp),
             "--strict", str(sub / "fi-test.md")],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        out = proc.stdout + proc.stderr
        return (proc.returncode != 0
                and "ERROR" in out
                and "CITE-013" in out)


def _check_ac17_out_of_scope_flag_no_longer_exempts() -> bool:
    """AC-17 (Round-4 repair): `[out-of-scope]` was removed from the
    appendix-flag regex. An unbacked leaf flagged only `[out-of-scope]`
    is now rejected with OUTLINE-001 (Codex Round-3 review found that
    Round-3 broadened the exemption set without plan authority)."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
        sub.mkdir(parents=True)
        (sub / "cb-included.md").write_text("# included\n", encoding="utf-8")
        outline_dir = tmp / "plans"
        outline_dir.mkdir()
        outline = outline_dir / "test-outline.md"
        outline.write_text(
            "# Outline\n\n"
            "## Chapter 1\n\n"
            "### 1.1 Included Topic\n\n"
            "- Backing: [included](../.claude/knowledge/08_convertible_bonds/cb-included.md)\n\n"
            "### 1.2 Out-of-scope Leaf\n\n"
            "- [out-of-scope] covered by a separate volume\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py", "--root", str(tmp),
             "--check-outline", str(outline)],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        out = proc.stdout + proc.stderr
        return (proc.returncode != 0
                and "OUTLINE-001" in out
                and "1.2 Out-of-scope Leaf" in out)


def _check_ac17_outline_appendix_only_passes() -> bool:
    """AC-17 positive: a card flagged `[appendix-only]` does not trigger
    OUTLINE-002 even if not referenced as a leaf backing."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sub = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
        sub.mkdir(parents=True)
        (sub / "cb-included.md").write_text("# included\n", encoding="utf-8")
        (sub / "cb-appendix.md").write_text("# appendix\n", encoding="utf-8")
        outline_dir = tmp / "plans"
        outline_dir.mkdir()
        outline = outline_dir / "test-outline.md"
        outline.write_text(
            "# Outline\n\n"
            "## Chapter 1\n\n"
            "### 1.1 Topic\n\n"
            "- Backing: [included](../.claude/knowledge/08_convertible_bonds/cb-included.md)\n\n"
            "## Appendix\n\n"
            "- [cb-appendix](../.claude/knowledge/08_convertible_bonds/cb-appendix.md) "
            "[appendix-only]\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, "scripts/kb/lint_cards.py", "--root", str(tmp),
             "--check-outline", str(outline)],
            check=False, capture_output=True, text=True, encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[3]),
        )
        return proc.returncode == 0


def _check_ac16_cross_subcorpus_anchored_link_in_paragraph_resolves() -> bool:
    """AC-16 positive: a non-See-Also paragraph closing with an anchored
    link to a cross-subcorpus card's sourced section satisfies DENS-001."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        src = (
            "---\n"
            "Use when: source\n"
            "Primary raw source: Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.1-2\n"
            "Supporting sources: -\n"
            "Repo touchpoints: -\n"
            "Out of scope: -\n"
            "Version family: testfix\n"
            "CFA Relevance: extension\n"
            "Source Stance: primary-hull\n"
            "---\n\n"
            "# cb-source\n\n"
            "## Intuition\n\n"
            "```\n[]\n```\n\n"
            "Body. **Source:** test (2026) §1 pp.1-2.\n\n"
            "## Definition\n\n"
            "Cross-subcorpus reference: see "
            "[`yield-curve`](../06_fixed_income_and_credit/fi-target.md#yield-curve-detail).\n\n"
            "## Mathematical Reasoning\n\n"
            "Body. **Source:** test (2026) §1 pp.1-2.\n\n"
            "## See Also\n\n"
            "- [fi-target](../06_fixed_income_and_credit/fi-target.md)\n\n"
            "## Escalate to Raw When\n\n"
            "When in doubt.\n"
        )
        _setup_two_subcorpus_tree(tmp, src, _ac16_target_card())
        code, out = _run_linter_in_tmp(
            tmp, ".claude/knowledge/08_convertible_bonds/cb-source.md")
        return code == 0 and "DENS-001" not in out


def _check_trans001_live_fra_volume_passes() -> bool:
    """TRANS-001 positive: the live FRA volume + auxiliary chapter overview
    pair satisfies the one-level backing-card transitivity coverage check.

    Each of the 6 chapter leads in `volumes/fra-volume-draft.md` ends with a
    `[Backing card](.../_chapter_overviews.md#chapter-N-overview)` link;
    each chapter overview section in `_chapter_overviews.md` has at least
    one `**Source:**` marker per `### N.k` volume subsection. The diagnostic
    must not fire."""
    repo_root = Path(__file__).resolve().parents[3]
    doc = repo_root / "volumes" / "fra-volume-draft.md"
    if not doc.is_file():
        return False
    proc = subprocess.run(
        [sys.executable, "scripts/kb/lint_cards.py", "--root", str(repo_root),
         "--check-document", str(doc), "--strict"],
        check=False, capture_output=True, text=True, encoding="utf-8",
        cwd=str(repo_root),
    )
    output = proc.stdout + proc.stderr
    return proc.returncode == 0 and "TRANS-001" not in output


def _check_trans001_chapter_overview_undercount_rejected() -> bool:
    """TRANS-001 negative (failure mode A — marker undercount): a synthetic
    volume + auxiliary file pair where the chapter-overview section has
    fewer `**Source:**` markers than the volume's chapter has `### N.k`
    subsections must trigger TRANS-001."""
    import tempfile
    import textwrap
    repo_root = Path(__file__).resolve().parents[3]
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        volumes_dir = tmp / "volumes"
        volumes_dir.mkdir()
        aux_dir = tmp / ".claude" / "knowledge" / "03_test"
        aux_dir.mkdir(parents=True)
        aux_text = textwrap.dedent("""
            # Test Auxiliary

            ## Chapter 1 Overview

            First card paragraph. **Source:** Test (2026) §1 pp.1-2.

            Second card paragraph (no source marker, deliberately).
            """).strip() + "\n"
        (aux_dir / "_chapter_overviews.md").write_text(aux_text, encoding="utf-8")
        # Volume draft with chapter 1 having THREE subsections (more than
        # the auxiliary's one Source marker), so TRANS-001 must fire.
        volume_text = textwrap.dedent("""
            # Test Volume

            ## Chapter 1 — Test Foundations

            Lead paragraph claims three cards. [Backing card](../.claude/knowledge/03_test/_chapter_overviews.md#chapter-1-overview)

            ### 1.1 First Subsection

            First subsection content. **Source:** Test (2026) §1 pp.1-2.

            ### 1.2 Second Subsection

            Second subsection content. **Source:** Test (2026) §1 pp.1-2.

            ### 1.3 Third Subsection

            Third subsection content. **Source:** Test (2026) §1 pp.1-2.
            """).strip() + "\n"
        volume_path = volumes_dir / "test-volume-draft.md"
        volume_path.write_text(volume_text, encoding="utf-8")
        code, output = _run_check_document_in_tmp(tmp, volume_path)
        return code != 0 and "TRANS-001" in output


def _check_trans001_chapter_overview_identity_gap_rejected() -> bool:
    """TRANS-001 negative (failure mode B — per-card identity gap): the
    chapter-overview section has the right marker count (matching the
    volume's chapter subsection count) BUT one expected card identity
    is missing because its paragraph was replaced with a duplicate of
    another card's paragraph. Per Codex's Review-Round-0 directive: a
    duplicated sourced paragraph can preserve marker count while dropping
    one card's coverage; TRANS-001 must catch this class.
    """
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        volumes_dir = tmp / "volumes"
        volumes_dir.mkdir()
        aux_dir = tmp / ".claude" / "knowledge" / "03_test"
        aux_dir.mkdir(parents=True)
        # Synthetic dependency order with 3 cards (alpha, beta, gamma).
        dep_text = textwrap.dedent("""
            # Test dependency order

            - card: `fra-card-alpha.md`
              - prerequisite: none
            - card: `fra-card-beta.md`
              - prerequisite: `fra-card-alpha.md`
            - card: `fra-card-gamma.md`
              - prerequisite: `fra-card-beta.md`
            """).strip() + "\n"
        (aux_dir / "_dependency_order.md").write_text(dep_text, encoding="utf-8")
        # Chapter overview with 3 **Source:** markers (matching the 3-
        # subsection volume) but the second card identity (card-beta)
        # is missing because its paragraph was replaced with a duplicate
        # of card-alpha's. Marker count is correct; identity coverage
        # has a gap.
        aux_text = textwrap.dedent("""
            # Test Auxiliary

            ## Chapter 1 Overview

            The card-alpha material covers alpha. **Source:** Test (2026) §1 pp.1-2.

            The card-alpha material is restated for emphasis here too. **Source:** Test (2026) §1 pp.3-4.

            The card-gamma material covers gamma. **Source:** Test (2026) §1 pp.5-6.
            """).strip() + "\n"
        (aux_dir / "_chapter_overviews.md").write_text(aux_text, encoding="utf-8")
        # Volume draft with chapter 1 having THREE subsections (matching
        # the dependency-order card count). The marker-count check passes
        # (3 markers >= 3 subsections) but the identity check must fire
        # because card-beta has no sourced paragraph in the section body.
        volume_text = textwrap.dedent("""
            # Test Volume

            ## Chapter 1 — Test

            Lead claims three cards. [Backing card](../.claude/knowledge/03_test/_chapter_overviews.md#chapter-1-overview)

            ### 1.1 Card Alpha

            Alpha content. **Source:** Test (2026) §1 pp.1-2.

            ### 1.2 Card Beta

            Beta content. **Source:** Test (2026) §1 pp.3-4.

            ### 1.3 Card Gamma

            Gamma content. **Source:** Test (2026) §1 pp.5-6.
            """).strip() + "\n"
        volume_path = volumes_dir / "test-volume-draft.md"
        volume_path.write_text(volume_text, encoding="utf-8")
        code, output = _run_check_document_in_tmp(tmp, volume_path)
        return (
            code != 0
            and "TRANS-001" in output
            and "fra-card-beta.md" in output
        )


def _check_trans001_missing_backing_card_target_rejected() -> bool:
    """TRANS-001 negative (failure mode C — missing target): a synthetic
    volume whose chapter lead links to a non-existent
    `_chapter_overviews.md` target must trigger TRANS-001 rather than
    silently `continue`-ing past the unresolvable link. Per Codex's
    Review-Phase finding: a typo or stale backing-card path was making
    `--check-document` succeed even though the chapter lead's
    transitivity cannot be validated. The diagnostic must emit an
    explicit error naming the missing path."""
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        volumes_dir = tmp / "volumes"
        volumes_dir.mkdir()
        # Volume references a backing-card target that does NOT exist on
        # disk (typo simulation). The diagnostic must emit TRANS-001
        # naming the unresolved path rather than silently skipping.
        volume_text = textwrap.dedent("""
            # Test Volume

            ## Chapter 1 — Test

            Lead claims one card via a stale link. [Backing card](../.claude/knowledge/03_test/_chapter_overviews.md#chapter-1-overview)

            ### 1.1 Single Subsection

            Subsection content. **Source:** Test (2026) §1 pp.1-2.
            """).strip() + "\n"
        volume_path = volumes_dir / "test-volume-draft.md"
        volume_path.write_text(volume_text, encoding="utf-8")
        code, output = _run_check_document_in_tmp(tmp, volume_path)
        return (
            code != 0
            and "TRANS-001" in output
            and "_chapter_overviews.md" in output
            and "does not exist" in output
        )


def _check_trans001_chapter_mismatch_rejected() -> bool:
    """TRANS-001 negative (failure mode D — chapter mismatch): a
    synthetic volume where Chapter 1's lead accidentally links to
    `#chapter-2-overview` (Chapter 2's overview is well-formed). Per
    Codex's Review-Phase finding: without this guard the diagnostic
    would validate Chapter 2's overview against Chapter 2's subsection
    count and silently pass, leaving Chapter 1's lead unbacked. The
    diagnostic must emit TRANS-001 naming both the fragment chapter and
    the enclosing chapter."""
    import tempfile
    import textwrap
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        volumes_dir = tmp / "volumes"
        volumes_dir.mkdir()
        aux_dir = tmp / ".claude" / "knowledge" / "03_test"
        aux_dir.mkdir(parents=True)
        # Synthetic dependency order with 2 cards (1 per chapter).
        dep_text = textwrap.dedent("""
            # Test dependency order

            - card: `fra-card-alpha.md`
            - card: `fra-card-beta.md`
            """).strip() + "\n"
        (aux_dir / "_dependency_order.md").write_text(dep_text, encoding="utf-8")
        # Two well-formed chapter overviews.
        aux_text = textwrap.dedent("""
            # Test Auxiliary

            ## Chapter 1 Overview

            The card-alpha material covers alpha. **Source:** Test (2026) §1 pp.1-2.

            ## Chapter 2 Overview

            The card-beta material covers beta. **Source:** Test (2026) §2 pp.3-4.
            """).strip() + "\n"
        (aux_dir / "_chapter_overviews.md").write_text(aux_text, encoding="utf-8")
        # Volume where Chapter 1's lead links to #chapter-2-overview (typo).
        # Chapter 2's overview is well-formed (1 marker == 1 subsection),
        # so without the chapter-mismatch guard the diagnostic would
        # silently pass.
        volume_text = textwrap.dedent("""
            # Test Volume

            ## Chapter 1 — Test Chapter One

            Lead inside Chapter 1 but linking to Chapter 2 by mistake. [Backing card](../.claude/knowledge/03_test/_chapter_overviews.md#chapter-2-overview)

            ### 1.1 Card Alpha

            Alpha content. **Source:** Test (2026) §1 pp.1-2.

            ## Chapter 2 — Test Chapter Two

            Chapter 2 lead. [Backing card](../.claude/knowledge/03_test/_chapter_overviews.md#chapter-2-overview)

            ### 2.1 Card Beta

            Beta content. **Source:** Test (2026) §2 pp.3-4.
            """).strip() + "\n"
        volume_path = volumes_dir / "test-volume-draft.md"
        volume_path.write_text(volume_text, encoding="utf-8")
        code, output = _run_check_document_in_tmp(tmp, volume_path)
        return (
            code != 0
            and "TRANS-001" in output
            and "enclosing volume chapter" in output
            and "Chapter 1" in output
        )


def main() -> int:
    repo_root = Path(__file__).resolve().parents[3]
    fixtures_root = repo_root / "scripts" / "kb" / "tests" / "lint_cards_fixtures"
    if not fixtures_root.is_dir():
        print(f"error: fixtures dir missing: {fixtures_root}")
        return 2
    failures: list[str] = []
    for bucket_dir in sorted(p for p in fixtures_root.iterdir() if p.is_dir()):
        bucket = bucket_dir.name
        for fixture in sorted(bucket_dir.glob("*.md")):
            code, output = _run_linter(fixture, repo_root)
            expected_ok = _expected_outcome(bucket)
            actual_ok = (code == 0)
            ok = (expected_ok == actual_ok)
            tag = "PASS" if ok else "FAIL"
            print(f"  [{tag}] {bucket}/{fixture.name}: linter exit={code}")
            if not ok:
                snippet = "\n".join(output.splitlines()[:6])
                failures.append(f"{bucket}/{fixture.name}\n--- linter output ---\n{snippet}")

    unit_tests = [
        ("CITE-012 blocks unauthorized subcorpus (AC-14 negative)",
         _check_cite012_blocks_unauthorized_subcorpus),
        ("CITE-012 passes when subcorpus is authorized (AC-14 positive)",
         _check_cite012_passes_when_subcorpus_is_authorized),
        ("v3 AC-35 Source Stance: primary-cfa accepted (positive)",
         _check_v3_source_stance_primary_cfa_passes),
        ("v3 AC-35 unknown Source Stance still rejected (negative)",
         _check_unknown_source_stance_rejected),
        ("v4 AC-50 Source Stance: primary-damodaran accepted on 05 card (positive)",
         _check_v4_source_stance_primary_damodaran_passes),
        ("v4 AC-50 unknown Source Stance still rejected after Damodaran extension (negative)",
         _check_v4_unknown_source_stance_rejected_after_damodaran_extension),
        ("v4 AC-51 per-05 FM006 primary-cochrane on 05 rejected (negative)",
         _check_fm006_per_05_primary_cochrane_on_05_rejected),
        ("v4 AC-51 per-05 FM006 supporting-only on 05 rejected (negative)",
         _check_fm006_per_05_supporting_only_on_05_rejected),
        ("v4 AC-51 per-05 FM006 legacy practitioner on 05 rejected (negative)",
         _check_fm006_per_05_legacy_practitioner_on_05_rejected),
        ("v5 AC-67 Source Stance: primary-penman accepted on 03 card (positive)",
         _check_v5_source_stance_primary_penman_passes),
        ("v5 AC-67 unknown Source Stance still rejected after Penman extension (negative)",
         _check_v5_unknown_source_stance_rejected_after_penman_extension),
        ("v5 AC-67 primary-penman with non-Penman primary rejected by per-stance branch (negative)",
         _check_v5_primary_penman_with_non_penman_primary_rejected),
        ("v5 AC-67 CITE-012 fires when 03 card cites a path whose subcorpora omits 03 (negative)",
         _check_v5_cite012_03_subcorpora_omitted_rejected),
        ("v5 AC-68 per-03 FM006 primary-cochrane on 03 rejected (negative)",
         _check_fm006_per_03_primary_cochrane_on_03_rejected),
        ("v5 AC-68 per-03 FM006 primary-damodaran on 03 rejected (negative)",
         _check_fm006_per_03_primary_damodaran_on_03_rejected),
        ("v5 AC-68 per-03 FM006 legacy practitioner on 03 rejected (negative)",
         _check_fm006_per_03_legacy_practitioner_on_03_rejected),
        ("v7 AC-1 per-01 FM006 legacy theoretical on 01 rejected (negative)",
         _check_fm006_per_01_legacy_theoretical_on_01_rejected),
        ("v8 AC-0 per-17 FM006 legacy practitioner on 17 rejected (negative)",
         _check_fm006_per_17_legacy_practitioner_on_17_rejected),
        ("v8 AC-0 per-17 FM006 primary-damodaran on 17 rejected (negative)",
         _check_fm006_per_17_primary_damodaran_on_17_rejected),
        ("v8 AC-0 per-17 FM006 primary-cfa on 17 accepted (positive)",
         _check_fm006_per_17_primary_cfa_on_17_passes),
        ("v8 AC-0 per-17 FM006 primary-cfa-notes on 17 accepted (positive)",
         _check_fm006_per_17_primary_cfa_notes_on_17_passes),
        ("v8 AC-0 per-17 FM006 legacy theoretical on 17 rejected (negative)",
         _check_fm006_per_17_legacy_theoretical_on_17_rejected),
        ("v8 AC-0 per-17 FM006 legacy mixed on 17 rejected (negative)",
         _check_fm006_per_17_legacy_mixed_on_17_rejected),
        ("v8 AC-0 per-17 FM006 v3 primary-cochrane on 17 rejected (negative)",
         _check_fm006_per_17_primary_cochrane_on_17_rejected),
        ("v8 AC-0 per-17 FM006 v3 primary-pedersen on 17 rejected (negative)",
         _check_fm006_per_17_primary_pedersen_on_17_rejected),
        ("v8 AC-0 per-17 FM006 v3 supporting-only on 17 rejected (negative)",
         _check_fm006_per_17_supporting_only_on_17_rejected),
        ("v8 AC-0 per-17 FM006 v5 primary-penman on 17 rejected (negative)",
         _check_fm006_per_17_primary_penman_on_17_rejected),
        ("Round-8 FM006 primary-cochrane + extension + Cochrane primary accepted (positive)",
         _check_fm006_primary_cochrane_extension_passes),
        ("Round-8 FM006 primary-cochrane + core relevance rejected (negative)",
         _check_fm006_primary_cochrane_with_core_relevance_rejected),
        ("Round-9 FM006 primary-cfa + extension relevance rejected (negative)",
         _check_fm006_primary_cfa_on_extension_rejected),
        ("Round-10 FM006 supporting-only + CFA primary accepted (positive)",
         _check_fm006_supporting_only_with_cfa_primary_passes),
        ("Round-10 FM006 supporting-only + Cochrane primary rejected (negative)",
         _check_fm006_supporting_only_with_cochrane_primary_rejected),
        ("Round-13 FM006 supporting-only + extension relevance rejected (negative)",
         _check_fm006_supporting_only_on_extension_rejected),
        ("Round-11 FM006 legacy practitioner + Cochrane primary in 09 rejected (negative)",
         _check_fm006_legacy_practitioner_with_cochrane_primary_in_09_rejected),
        ("Round-12 FM006 legacy mixed + CFA primary in 09 rejected (negative)",
         _check_fm006_legacy_mixed_with_cfa_primary_in_09_rejected),
        ("Round-8 FM006 primary-pedersen + non-Pedersen primary rejected (negative)",
         _check_fm006_primary_pedersen_with_wrong_primary_rejected),
        ("STYLE-002 missing Extends rejected (AC-15 negative)",
         _check_style002_missing_extends_rejected),
        ("STYLE-002 present Extends passes (AC-15 positive)",
         _check_style002_present_passes),
        ("STYLE-003 unknown rule ID rejected (AC-15 negative)",
         _check_style003_unknown_rule_id_rejected),
        ("STYLE-003 empty rationale rejected (AC-15 negative)",
         _check_style003_empty_rationale_rejected),
        ("STYLE-003 valid Overrides passes (AC-15 positive)",
         _check_style003_valid_overrides_passes),
        ("STYLE-001 missing shared guide rejected (AC-15 repair)",
         _check_style001_missing_shared_guide_rejected),
        ("STYLE-001 zero Rule IDs in shared rejected (AC-15 repair)",
         _check_style001_zero_rule_ids_rejected),
        ("STYLE-002 Extends to nonexistent target rejected (AC-15 repair)",
         _check_style002_extends_to_nonexistent_target_rejected),
        ("AC-16 cross-subcorpus See Also link resolves (positive)",
         _check_ac16_cross_subcorpus_see_also_resolves),
        ("AC-16 / Round-24 [P2] See Also missing target rejected (negative)",
         _check_ac16_cross_subcorpus_see_also_missing_target_rejected),
        ("AC-16 cross-subcorpus anchored link in paragraph resolves (positive)",
         _check_ac16_cross_subcorpus_anchored_link_in_paragraph_resolves),
        ("AC-17 outline missing backing rejected",
         _check_ac17_outline_missing_backing_rejected),
        ("AC-17 outline orphan card rejected",
         _check_ac17_outline_orphan_card_rejected),
        ("AC-17 outline appendix-only flag passes",
         _check_ac17_outline_appendix_only_passes),
        ("AC-17 unbacked leaf rejected (Round-3 repair)",
         _check_ac17_unbacked_leaf_rejected),
        ("AC-17 unbacked leaf with [reference-only] passes",
         _check_ac17_unbacked_leaf_with_reference_only_flag_passes),
        ("AC-17 non-card markdown leaf rejected (Round-4 repair)",
         _check_ac17_non_card_markdown_leaf_rejected),
        ("AC-17 [out-of-scope] no longer exempts (Round-4 repair)",
         _check_ac17_out_of_scope_flag_no_longer_exempts),
        ("AC-20 CITE-013 placeholder warns by default",
         _check_cite013_placeholder_warning_default),
        ("AC-20 CITE-013 placeholder errors under --strict",
         _check_cite013_placeholder_strict_error),
        ("AC-20 CITE-013 --check-document warns by default (Round-6 repair)",
         _check_cite013_document_mode_warning_default),
        ("AC-20 CITE-013 --check-document --strict errors (Round-6 repair)",
         _check_cite013_document_mode_strict_error),
        ("TRANS-001 backing-card transitivity passes on live FRA volume (positive)",
         _check_trans001_live_fra_volume_passes),
        ("TRANS-001 fires when chapter overview has fewer Source markers than chapter subsections (negative — failure mode A)",
         _check_trans001_chapter_overview_undercount_rejected),
        ("TRANS-001 fires when chapter overview marker count is preserved but a card identity is missing from sourced paragraphs (negative — failure mode B)",
         _check_trans001_chapter_overview_identity_gap_rejected),
        ("TRANS-001 fires when chapter lead's backing-card link points to a non-existent target file (negative — failure mode C)",
         _check_trans001_missing_backing_card_target_rejected),
        ("TRANS-001 fires when chapter lead's backing-card link fragment chapter disagrees with enclosing volume H2 chapter (negative — failure mode D)",
         _check_trans001_chapter_mismatch_rejected),
    ]
    for name, fn in unit_tests:
        try:
            ok = fn()
        except Exception as e:
            print(f"  [FAIL] unit/{name}: exception {e!r}")
            failures.append(f"unit/{name}: {e!r}")
            continue
        tag = "PASS" if ok else "FAIL"
        print(f"  [{tag}] unit/{name}")
        if not ok:
            failures.append(f"unit/{name}")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print("  " + f)
        return 1
    print(f"\nAll fixture buckets + unit tests passed (root: {fixtures_root}).")
    return 0


def test_all_fixtures() -> None:
    """Pytest entry point: the entire fixture-driven suite must exit 0."""
    assert main() == 0


if __name__ == "__main__":
    sys.exit(main())
