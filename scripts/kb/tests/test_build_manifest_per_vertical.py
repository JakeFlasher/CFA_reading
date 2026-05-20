#!/usr/bin/env python3
"""Per-vertical FM006 + SHA-mismatch retraction fixtures for build_manifest.py.

Extracted from `scripts/kb/tests/test_build_manifest.py` to keep both files
under the 2000-line modularity limit. Behavior is byte-identical to the
pre-extraction state; only the file boundary changed.

Covers:
- v4 AC-50 / AC-51 (subcorpus 05 Equity, Damodaran-anchor) manifest mirror fixtures
- v5 AC-67 / AC-68 (subcorpus 03 FRA, Penman-anchor) manifest mirror fixtures
- v11 AC-2 / AC-3 (subcorpus 11 Risk Management, McNeil-anchor) manifest mirror fixtures
- v7 AC-1 (subcorpus 01 QM, per-01 stance vocabulary) manifest mirror fixture
- v4/v5 SHA-mismatch retraction fixtures (Damodaran + Penman)

Run from repo root:

    python3 scripts/kb/tests/test_build_manifest_per_vertical.py
"""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]


def _run_build(repo_root: Path, *extra_args: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "kb" / "build_manifest.py"),
         "--root", str(repo_root), "--quiet", *extra_args],
        check=False, capture_output=True, text=True, encoding="utf-8",
    )
    return proc.returncode, proc.stdout + proc.stderr


def _check_v4_source_stance_primary_damodaran_accepted_by_manifest() -> bool:
    """v4 AC-50 positive (manifest defense-in-depth): a 05 card with
    `Source Stance: primary-damodaran` paired with the Damodaran PDF as
    Primary raw source is accepted by the manifest validator. Mirrors
    `_check_v3_source_stance_primary_cfa_accepted_by_manifest` for the
    v4 vocabulary (Round-17 manifest-mirrors-linter pattern)."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v4-stance-primary-damodaran-manifest-positive"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "05_equity").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "05_Equity/Damodaran_Investment_Valuation_4ed.pdf"
        (tmp / "05_Equity").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | core | `{sha}` | 05 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: primary-damodaran
            deliverable-ready: true
            ---

            # eq-v4-stance-manifest-positive

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "05_equity"
            / "eq-v4-stance-manifest-positive.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-damodaran" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_fm006_per_05_primary_cochrane_on_05_rejected_by_manifest() -> bool:
    """v4 AC-51 per-05-subcorpus FM006 negative (manifest defense-in-depth):
    a 05 card with `Source Stance: primary-cochrane` (a v3 stance reserved
    for 09 extension cards) is rejected by the manifest validator at the
    per-05 branch. Mirrors the lint_cards.py per-05 test."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-05-primary-cochrane-bypass-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "05_equity").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = (
            "09_Portfolio_Management_and_Asset_Pricing/"
            "Cochrane_2005_Asset_Pricing_Revised.pdf"
        )
        (tmp / "09_Portfolio_Management_and_Asset_Pricing").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha}` | 05, 09 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-cochrane
            deliverable-ready: true
            ---

            # eq-fm006-per-05-primary-cochrane-bypass-manifest

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "05_equity"
            / "eq-fm006-per-05-primary-cochrane-bypass-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        return ("subcorpus 05" in out
                and "primary-damodaran" in out
                and "primary-cochrane" in out)


def _check_fm006_per_05_supporting_only_on_05_rejected_by_manifest() -> bool:
    """v4 AC-51 per-05-subcorpus FM006 negative (manifest defense-in-depth):
    a 05 card with `Source Stance: supporting-only` is rejected by the
    manifest validator at the per-05 branch. Catches the v3-Round-9/10
    supporting-only bypass class on 05."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-05-supporting-only-bypass-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "05_equity").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 05 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} Vol.4/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            Source Stance: supporting-only
            deliverable-ready: true
            ---

            # eq-fm006-per-05-supporting-only-bypass-manifest

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "05_equity"
            / "eq-fm006-per-05-supporting-only-bypass-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        return ("subcorpus 05" in out
                and "primary-damodaran" in out
                and "supporting-only" in out)


def _check_fm006_per_05_legacy_practitioner_on_05_rejected_by_manifest() -> bool:
    """v4 AC-51 per-05-subcorpus FM006 negative (manifest defense-in-depth):
    a 05 card with the legacy `Source Stance: practitioner` is rejected by
    the manifest validator at the per-05 branch. Mirrors the v3 Round-12
    per-09-subcorpus rejection of legacy stances."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-05-legacy-practitioner-bypass-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "05_equity").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "05_Equity/Damodaran_Investment_Valuation_4ed.pdf"
        (tmp / "05_Equity").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | core | `{sha}` | 05 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: practitioner
            deliverable-ready: true
            ---

            # eq-fm006-per-05-legacy-practitioner-bypass-manifest

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "05_equity"
            / "eq-fm006-per-05-legacy-practitioner-bypass-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        return ("subcorpus 05" in out
                and "primary-damodaran" in out
                and "practitioner" in out)


def _check_v4_unknown_source_stance_rejected_after_damodaran_extension_by_manifest() -> bool:
    """v4 AC-50 negative (manifest defense-in-depth): an unknown
    `Source Stance:` value is rejected by the manifest validator even after
    the v4 enum extension added `primary-damodaran`. Mirrors
    `_check_unknown_source_stance_rejected_by_manifest` for the v4 surface."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v4-stance-unknown-after-damodaran-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "05_equity").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "05_Equity/Damodaran_Investment_Valuation_4ed.pdf"
        (tmp / "05_Equity").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | core | `{sha}` | 05 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-bogus
            deliverable-ready: true
            ---

            # eq-v4-stance-manifest-negative

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "05_equity"
            / "eq-v4-stance-manifest-negative.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        if "primary-bogus" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_v4_damodaran_cite012_unauthorized_subcorpus_rejected_by_manifest() -> bool:
    """v4 AC-50 negative: a 05 card cites the actual Damodaran PDF as
    Primary raw source, but the temp-repo source-matrix row's `subcorpora`
    cell omits `05` (lists only `09`, simulating a misconfigured matrix).
    Manifest validator must reject with CITE-012 / "not authorized for
    subcorpus" diagnostic. Mirrors the generic CITE-012 mirror check in
    `_check_subcorpus_authorization_rejected_by_manifest`, but specifically
    exercises the Damodaran path + 05 card pair Codex Round-0 review
    flagged as missing AC-50 negative coverage."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v4-damodaran-cite012-unauthorized"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "05_equity").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "05_Equity/Damodaran_Investment_Valuation_4ed.pdf"
        (tmp / "05_Equity").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        # The matrix row's subcorpora cell deliberately OMITS 05 — only
        # 09 is listed, simulating a misconfigured authorization scope.
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: primary-damodaran
            deliverable-ready: true
            ---

            # eq-v4-damodaran-cite012-unauthorized

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "05_equity"
            / "eq-v4-damodaran-cite012-unauthorized.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code != 1:
            return False
        if "not authorized for subcorpus" not in out and "CITE-012" not in out:
            return False
        if "05" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_v5_source_stance_primary_penman_accepted_by_manifest() -> bool:
    """v5 AC-67 positive (manifest defense-in-depth): a 03 card with
    `Source Stance: primary-penman` paired with the Penman 5ed PDF as
    Primary raw source is accepted by the manifest validator. Mirrors
    `_check_v4_source_stance_primary_damodaran_accepted_by_manifest` for
    the v5 vocabulary (Round-17 manifest-mirrors-linter pattern)."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v5-stance-primary-penman-manifest-positive"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = (
            "03_Financial_Reporting_Analysis/"
            "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
        )
        (tmp / "03_Financial_Reporting_Analysis").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | core | `{sha}` | 03 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-penman
            deliverable-ready: true
            ---

            # fra-v5-stance-manifest-positive

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
            / "fra-v5-stance-manifest-positive.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-penman" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_v5_unknown_source_stance_rejected_after_penman_extension_by_manifest() -> bool:
    """v5 AC-67 negative (manifest defense-in-depth): an unknown
    `Source Stance:` value still triggers the manifest's enum validator
    after `primary-penman` is added to ALLOWED_SOURCE_STANCE."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v5-stance-unknown-after-penman-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = (
            "03_Financial_Reporting_Analysis/"
            "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
        )
        (tmp / "03_Financial_Reporting_Analysis").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | core | `{sha}` | 03 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-bogus-v5
            deliverable-ready: true
            ---

            # fra-v5-stance-unknown-manifest-negative

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
            / "fra-v5-stance-unknown-manifest-negative.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        return "primary-bogus-v5" in out and "not in" in out


def _check_fm006_per_03_primary_cochrane_on_03_rejected_by_manifest() -> bool:
    """v5 AC-68 per-03-subcorpus FM006 negative (manifest defense-in-depth):
    a 03 card with `Source Stance: primary-cochrane` is rejected by the
    manifest validator at the per-03 branch. Mirrors the lint_cards.py
    per-03 test."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-03-primary-cochrane-bypass-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = (
            "09_Portfolio_Management_and_Asset_Pricing/"
            "Cochrane_2005_Asset_Pricing_Revised.pdf"
        )
        (tmp / "09_Portfolio_Management_and_Asset_Pricing").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha}` | 03, 09 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-cochrane
            deliverable-ready: true
            ---

            # fra-fm006-per-03-primary-cochrane-bypass-manifest

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
            / "fra-fm006-per-03-primary-cochrane-bypass-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        return ("subcorpus 03" in out
                and "primary-penman" in out
                and "primary-cochrane" in out)


def _check_v11_source_stance_primary_mcneil_accepted_by_manifest() -> bool:
    """v11 AC-2 positive (manifest defense-in-depth): an 11 card with
    `Source Stance: primary-mcneil` paired with the McNeil-Frey-Embrechts
    QRM 2015 Revised PDF as Primary raw source is accepted by the manifest
    validator. Mirrors `_check_v5_source_stance_primary_penman_accepted_by_manifest`
    for the v11 vocabulary (Round-17 manifest-mirrors-linter pattern)."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v11-stance-primary-mcneil-manifest-positive"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "11_risk_management").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = (
            "11_Risk_Management/"
            "McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf"
        )
        (tmp / "11_Risk_Management").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha}` | 11 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-mcneil
            deliverable-ready: true
            ---

            # rm-v11-stance-manifest-positive

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "11_risk_management"
            / "rm-v11-stance-manifest-positive.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-mcneil" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_v11_unknown_source_stance_rejected_after_mcneil_extension_by_manifest() -> bool:
    """v11 AC-2 negative (manifest defense-in-depth): an unknown
    `Source Stance:` value still triggers the manifest's enum validator
    after `primary-mcneil` is added to ALLOWED_SOURCE_STANCE. Mirrors
    `_check_v5_unknown_source_stance_rejected_after_penman_extension_by_manifest`
    for the v11 surface."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v11-stance-unknown-after-mcneil-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "11_risk_management").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = (
            "11_Risk_Management/"
            "McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf"
        )
        (tmp / "11_Risk_Management").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha}` | 11 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-bogus-v11
            deliverable-ready: true
            ---

            # rm-v11-stance-unknown-manifest-negative

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "11_risk_management"
            / "rm-v11-stance-unknown-manifest-negative.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        return "primary-bogus-v11" in out and "not in" in out


def _check_fm006_per_11_primary_crepey_on_11_rejected_by_manifest() -> bool:
    """v11 AC-3 per-11-subcorpus FM006 negative (manifest defense-in-depth):
    an 11 card with `Source Stance: primary-crepey` is rejected by the
    manifest validator at the per-11 branch even though Crepey is matrix-
    authorized for `06, 11`. This enforces the resolved per-11 stance
    vocabulary decision: Crepey is supporting-only on 11; `primary-crepey`
    stance is excluded. Mirrors the lint_cards.py per-11 test."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-11-primary-crepey-bypass-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "11_risk_management").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = (
            "06_Fixed_Income_and_Credit/"
            "Crepey_Bielecki_Brigo_Counterparty_Risk_and_Funding.pdf"
        )
        (tmp / "06_Fixed_Income_and_Credit").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | adjacent | `{sha}` | 06, 11 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-crepey
            deliverable-ready: true
            ---

            # rm-fm006-per-11-primary-crepey-bypass-manifest

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "11_risk_management"
            / "rm-fm006-per-11-primary-crepey-bypass-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        return ("subcorpus 11" in out
                and "primary-mcneil" in out
                and "primary-crepey" in out)


def _check_fm006_per_11_supporting_only_on_11_rejected_by_manifest() -> bool:
    """v11 AC-3 per-11-subcorpus FM006 negative (manifest defense-in-depth):
    an 11 card with `Source Stance: supporting-only` is rejected by the
    manifest validator at the per-11 branch. `supporting-only` is excluded
    on 11 per FRA-pattern parity (matches the v5 per-03 exclusion of
    `supporting-only`). Mirrors the lint_cards.py per-11 test."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-11-supporting-only-bypass-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "11_risk_management").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = (
            "11_Risk_Management/"
            "McNeil_Frey_Embrechts_Quantitative_Risk_Management.pdf"
        )
        (tmp / "11_Risk_Management").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha}` | 11 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: supporting-only
            deliverable-ready: true
            ---

            # rm-fm006-per-11-supporting-only-bypass-manifest

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "11_risk_management"
            / "rm-fm006-per-11-supporting-only-bypass-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        return ("subcorpus 11" in out
                and "primary-mcneil" in out
                and "FRA-pattern parity" in out)


def _check_fm006_per_01_legacy_theoretical_on_01_rejected_by_manifest() -> bool:
    """v7 AC-1 per-01-subcorpus FM006 negative (manifest defense-in-depth):
    a 01 card with legacy `Source Stance: theoretical` (an admissible
    value globally for 06/07/08 backwards compat) is rejected by the
    manifest validator at the per-01 branch. Mirrors the lint_cards.py
    per-01 test and the v5 Round-21 per-03 manifest mirror discipline.
    Guards the v7 AC-1 narrowing of admissible stances on 01 to
    `{primary-cfa-notes, primary-cfa}`."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-per-01-legacy-theoretical-bypass-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "01_quantitative_methods").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "notes/CFA_note_2.ocr.pdf"
        (tmp / "notes").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | core | `{sha}` | 01 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: theoretical
            deliverable-ready: true
            ---

            # qm-fm006-per-01-legacy-theoretical-bypass-manifest

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "01_quantitative_methods"
            / "qm-fm006-per-01-legacy-theoretical-bypass-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        return ("subcorpus 01" in out
                and "primary-cfa-notes" in out
                and "theoretical" in out)


def _check_v5_penman_sha_mismatch_retraction_by_manifest() -> bool:
    """v5 AC-67 negative: a 03 card cites the actual Penman PDF as Primary
    raw source. The temp source-matrix row carries a deliberately wrong
    SHA (different from the bytes on disk). The retraction-check
    invocation must exit 1 AND `.claude/retracted_cards.json` must
    contain an entry with `trigger: sha-mismatch`. Mirrors
    `_check_v4_damodaran_sha_mismatch_retraction_by_manifest` for the v5
    Penman path + 03 card pair Codex Round-0 review flagged as missing
    AC-67 negative coverage."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        actual_body = b"%PDF-1.4 v5-penman-actual-bytes"
        # Recorded SHA hashes a DIFFERENT byte sequence — guaranteed
        # mismatch against the on-disk file's actual hash.
        recorded_sha = hashlib.sha256(b"%PDF-1.4 v5-penman-corrupted-bytes").hexdigest()
        (tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = (
            "03_Financial_Reporting_Analysis/"
            "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
        )
        (tmp / "03_Financial_Reporting_Analysis").mkdir(parents=True)
        (tmp / src_label).write_bytes(actual_body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | core,extension | `{recorded_sha}` | 03 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-penman
            deliverable-ready: true
            ---

            # fra-v5-penman-sha-mismatch

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "03_financial_reporting_analysis"
            / "fra-v5-penman-sha-mismatch.md").write_text(card, encoding="utf-8")
        # Default invocation includes retraction-check; expect exit 1.
        code, _ = _run_build(tmp)
        if code != 1:
            return False
        retracted_path = tmp / ".claude" / "retracted_cards.json"
        if not retracted_path.exists():
            return False
        retracted = json.loads(retracted_path.read_text())
        return any(r.get("trigger") == "sha-mismatch" for r in retracted)


def _check_v4_damodaran_sha_mismatch_retraction_by_manifest() -> bool:
    """v4 AC-50 negative: a 05 card cites the actual Damodaran PDF as
    Primary raw source. The temp source-matrix row carries a deliberately
    wrong SHA (different from the bytes on disk). The retraction-check
    invocation must exit 1 AND `.claude/retracted_cards.json` must contain
    an entry with `trigger: sha-mismatch`. Mirrors the generic
    `_check_retraction_on_sha_mismatch` but specifically exercises the
    Damodaran path + 05 card pair Codex Round-0 review flagged as missing
    AC-50 negative coverage."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        actual_body = b"%PDF-1.4 v4-damodaran-actual-bytes"
        # Recorded SHA hashes a DIFFERENT byte sequence — guaranteed
        # mismatch against the on-disk file's actual hash.
        recorded_sha = hashlib.sha256(b"%PDF-1.4 v4-damodaran-corrupted-bytes").hexdigest()
        (tmp / ".claude" / "knowledge" / "05_equity").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "05_Equity/Damodaran_Investment_Valuation_4ed.pdf"
        (tmp / "05_Equity").mkdir(parents=True)
        (tmp / src_label).write_bytes(actual_body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | core | `{recorded_sha}` | 05 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            LOS: test-LOS
            Source Stance: primary-damodaran
            deliverable-ready: true
            ---

            # eq-v4-damodaran-sha-mismatch

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "05_equity"
            / "eq-v4-damodaran-sha-mismatch.md").write_text(card, encoding="utf-8")
        # Default invocation includes retraction-check; expect exit 1.
        code, _ = _run_build(tmp)
        if code != 1:
            return False
        retracted_path = tmp / ".claude" / "retracted_cards.json"
        if not retracted_path.exists():
            return False
        retracted = json.loads(retracted_path.read_text())
        return any(r.get("trigger") == "sha-mismatch" for r in retracted)




def _build_per_10_manifest_card(
    tmp: Path,
    sub_dir_name: str,
    card_prefix: str,
    matrix_subcorpora: str,
    primary_label: str,
    stance: str,
    cfa_rel: str,
    primary_span: str,
    body_tag: str,
) -> None:
    """Build a minimal repo for per-10 manifest fixtures: write a
    source-matrix row authorizing `primary_label` for the listed
    subcorpora, then write one synthetic card under `sub_dir_name` that
    cites `primary_label` as Primary raw source with the given stance.
    Caller invokes `_run_build` over the resulting repo.
    """
    import hashlib
    body = f"%PDF-1.4 {body_tag}".encode("utf-8")
    sha = hashlib.sha256(body).hexdigest()
    (tmp / ".claude" / "knowledge" / sub_dir_name).mkdir(parents=True)
    (tmp / "_corpus_planning").mkdir()
    (tmp / Path(primary_label).parent).mkdir(parents=True, exist_ok=True)
    (tmp / primary_label).write_bytes(body)
    (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
        # Source matrix (test)

        | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
        |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
        | `{primary_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha}` | {matrix_subcorpora} |
        """).strip(), encoding="utf-8")
    card = textwrap.dedent(f"""
        ---
        Use when: test
        Primary raw source: {primary_label} {primary_span}
        Supporting sources: -
        Repo touchpoints: -
        Out of scope: -
        Version family: testfix
        CFA Relevance: {cfa_rel}
        Source Stance: {stance}
        deliverable-ready: true
        ---

        # {card_prefix}-{body_tag}

        ## Intuition

        ```
        []
        ```

        Test paragraph. **Source:** test (2026) §1 pp.1-2.

        ## Definition

        Test. **Source:** test (2026) §1 pp.1-2.

        ## Mathematical Reasoning

        Test. **Source:** test (2026) §1 pp.1-2.

        ## See Also

        - none

        ## Escalate to Raw When

        Test fixture.
        """).strip()
    (tmp / ".claude" / "knowledge" / sub_dir_name
        / f"{card_prefix}-{body_tag}.md").write_text(card, encoding="utf-8")


_SHLEIFER_LABEL = (
    "10_Behavioral_Finance/Shleifer_2000_Inefficient_Markets.pdf"
)
_GENNAIOLI_SHLEIFER_LABEL = (
    "10_Behavioral_Finance/Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf"
)
_CFA_COMBINED_LABEL = (
    "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
)
_CFA_NOTES_LABEL = "notes/CFA_note_2.ocr.pdf"


def _check_per_10_source_stance_primary_shleifer_accepted_by_manifest() -> bool:
    """Behavioral-finance positive (manifest defense-in-depth): a 10 card
    with `Source Stance: primary-shleifer` paired with Shleifer 2000 as
    Primary raw source is accepted by the manifest validator. Mirrors the
    per-11 primary-mcneil positive fixture (manifest-mirrors-linter
    defense-in-depth pattern)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "10_behavioral_finance", "be", "10",
            _SHLEIFER_LABEL, "primary-shleifer", "extension", "pp.5-25",
            "be-shleifer-positive",
        )
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-shleifer" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_per_10_source_stance_primary_gennaioli_shleifer_accepted_by_manifest() -> bool:
    """Behavioral-finance positive: a 10 card with `Source Stance:
    primary-gennaioli-shleifer` paired with Gennaioli-Shleifer 2018 as
    Primary raw source is accepted by the manifest validator."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "10_behavioral_finance", "be", "10",
            _GENNAIOLI_SHLEIFER_LABEL, "primary-gennaioli-shleifer",
            "extension", "pp.5-25",
            "be-gennaioli-shleifer-positive",
        )
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-gennaioli-shleifer" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_fm006_per_10_supporting_only_on_10_rejected_by_manifest() -> bool:
    """Behavioral-finance negative (manifest defense-in-depth): a 10 card
    with `Source Stance: supporting-only` is rejected by the manifest's
    per-10 branch (FRA-pattern parity excludes supporting-only from
    per-10 admissible stances). Mirrors the per-11 supporting-only
    rejection."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "10_behavioral_finance", "be", "10",
            _SHLEIFER_LABEL, "supporting-only", "extension", "pp.5-25",
            "be-supporting-only-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return "subcorpus 10 requires" in out and "supporting-only" in out


def _check_per_10_source_stance_primary_cfa_accepted_by_manifest() -> bool:
    """Behavioral-finance positive: a 10 card with `Source Stance:
    primary-cfa` paired with the CFA L1 combined PDF as Primary raw
    source is accepted by the manifest validator. The per-10 admission
    is admit-only-defensive (no current be-* card uses this stance) but
    the validator must still accept correctly-coupled cards."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "10_behavioral_finance", "be", "10",
            _CFA_COMBINED_LABEL, "primary-cfa", "core", "Vol.6/pp.555-572",
            "be-cfa-positive",
        )
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-cfa" in out and "START WITH" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_per_10_source_stance_primary_cfa_notes_accepted_by_manifest() -> bool:
    """Behavioral-finance positive: a 10 card with `Source Stance:
    primary-cfa-notes` paired with `notes/CFA_note_2.ocr.pdf` as Primary
    raw source is accepted by the manifest validator. The per-10
    admission is admit-only-defensive (OCR audit found zero anchorable
    chapters) but the validator must still accept correctly-coupled
    cards."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "10_behavioral_finance", "be", "10",
            _CFA_NOTES_LABEL, "primary-cfa-notes", "core", "pp.1-10",
            "be-cfa-notes-positive",
        )
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-cfa-notes" in out and "START WITH" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_fm006_per_10_coupling_shleifer_with_gennaioli_rejected_by_manifest() -> bool:
    """Behavioral-finance negative (FM006-COUPLING): a 10 card with
    `Source Stance: primary-shleifer` paired with the Gennaioli-Shleifer
    PDF as Primary raw source is rejected by the manifest's
    FM006-COUPLING enforcement. The matrix authorizes Gennaioli-Shleifer
    for 10 so CITE-012 does not fire — the failure isolates the
    coupling mismatch."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "10_behavioral_finance", "be", "10",
            _GENNAIOLI_SHLEIFER_LABEL, "primary-shleifer", "extension",
            "pp.5-25", "be-shleifer-with-gennaioli-coupling-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "FM006-COUPLING" in out
            and "primary-shleifer" in out
            and "Shleifer_2000_Inefficient_Markets.pdf" in out
        )


def _check_fm006_per_10_coupling_gennaioli_with_shleifer_rejected_by_manifest() -> bool:
    """Behavioral-finance negative (FM006-COUPLING): a 10 card with
    `Source Stance: primary-gennaioli-shleifer` paired with the Shleifer
    PDF as Primary raw source is rejected by the manifest's
    FM006-COUPLING enforcement."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "10_behavioral_finance", "be", "10",
            _SHLEIFER_LABEL, "primary-gennaioli-shleifer", "extension",
            "pp.5-25", "be-gennaioli-with-shleifer-coupling-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "FM006-COUPLING" in out
            and "primary-gennaioli-shleifer" in out
            and "Gennaioli_Shleifer_A_Crisis_of_Beliefs.pdf" in out
        )


def _check_fm006_per_10_coupling_cfa_notes_with_cfa_rejected_by_manifest() -> bool:
    """Behavioral-finance negative (FM006-COUPLING): a 10 card with
    `Source Stance: primary-cfa-notes` paired with the CFA L1 combined
    PDF as Primary raw source is rejected by the manifest's
    FM006-COUPLING enforcement (the per-10 coupling demands the OCR
    notes PDF for primary-cfa-notes, not the CFA L1 combined PDF)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "10_behavioral_finance", "be", "10",
            _CFA_COMBINED_LABEL, "primary-cfa-notes", "core",
            "Vol.6/pp.555-572", "be-cfa-notes-with-cfa-coupling-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "FM006-COUPLING" in out
            and "primary-cfa-notes" in out
            and "CFA_note_2.ocr.pdf" in out
        )


def _check_fm006_per_10_cross_subcorpus_shleifer_on_01_rejected_by_manifest() -> bool:
    """Behavioral-finance negative (cross-subcorpus): a 01 card with
    `Source Stance: primary-shleifer` is rejected by the manifest's
    per-01 branch (per-10 stance not admissible on 01). Matrix
    authorizes Shleifer for 01+10 so CITE-012 does not fire — the
    failure isolates per-NN stance vocabulary enforcement."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "01_quantitative_methods", "qm", "01, 10",
            _SHLEIFER_LABEL, "primary-shleifer", "extension", "pp.5-25",
            "qm-shleifer-cross-subcorpus-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "subcorpus 01 requires" in out
            and "primary-shleifer" in out
            and "CITE-012" not in out
        )


def _check_fm006_per_10_cross_subcorpus_shleifer_on_02_rejected_by_manifest() -> bool:
    """Behavioral-finance negative (cross-subcorpus): a 02 card with
    `Source Stance: primary-shleifer` is rejected by the manifest's
    per-02 branch (per-10 stance not admissible on 02)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "02_economics", "ec", "02, 10",
            _SHLEIFER_LABEL, "primary-shleifer", "extension", "pp.5-25",
            "ec-shleifer-cross-subcorpus-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "subcorpus 02 requires" in out
            and "primary-shleifer" in out
            and "CITE-012" not in out
        )


def _check_fm006_per_10_cross_subcorpus_gennaioli_on_11_rejected_by_manifest() -> bool:
    """Behavioral-finance negative (cross-subcorpus): an 11 card with
    `Source Stance: primary-gennaioli-shleifer` is rejected by the
    manifest's per-11 branch (per-10 stance not admissible on 11)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "11_risk_management", "rm", "10, 11",
            _GENNAIOLI_SHLEIFER_LABEL, "primary-gennaioli-shleifer",
            "extension", "pp.5-25",
            "rm-gennaioli-cross-subcorpus-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "subcorpus 11 requires" in out
            and "primary-gennaioli-shleifer" in out
            and "CITE-012" not in out
        )


def _check_fm006_per_10_cross_subcorpus_gennaioli_on_17_rejected_by_manifest() -> bool:
    """Behavioral-finance negative (cross-subcorpus): a 17 card with
    `Source Stance: primary-gennaioli-shleifer` is rejected by the
    manifest's per-17 branch (per-10 stance not admissible on 17)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "17_cross_cutting", "cc", "10, 17",
            _GENNAIOLI_SHLEIFER_LABEL, "primary-gennaioli-shleifer",
            "extension", "pp.5-25",
            "cc-gennaioli-cross-subcorpus-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "subcorpus 17 requires" in out
            and "primary-gennaioli-shleifer" in out
            and "CITE-012" not in out
        )


def _check_fm006_per_10_coupling_cfa_with_shleifer_rejected_by_manifest() -> bool:
    """Behavioral-finance negative (manifest defense-in-depth): a 10 card
    with `Source Stance: primary-cfa` paired with the Shleifer 2000 PDF
    as Primary raw source is rejected by the manifest's FM006-COUPLING
    enforcement (the per-10 startswith coupling demands the CFA L1
    combined PDF for primary-cfa)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # Author both PDFs in the matrix so the card's Primary raw source
        # (Shleifer) and the expected-coupling target (CFA L1) coexist.
        import hashlib
        body_shleifer = b"%PDF-1.4 be-coupling-cfa-with-shleifer"
        sha_shleifer = hashlib.sha256(body_shleifer).hexdigest()
        body_cfa = b"%PDF-1.4 be-coupling-cfa-placeholder"
        sha_cfa = hashlib.sha256(body_cfa).hexdigest()
        (tmp / ".claude" / "knowledge" / "10_behavioral_finance").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        (tmp / "10_Behavioral_Finance").mkdir(parents=True)
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / _SHLEIFER_LABEL).write_bytes(body_shleifer)
        (tmp / _CFA_COMBINED_LABEL).write_bytes(body_cfa)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{_SHLEIFER_LABEL}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha_shleifer}` | 10 |
            | `{_CFA_COMBINED_LABEL}` | PDF (combined) | testfix | GOOD (2178.9 cpp) | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha_cfa}` | 10 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {_SHLEIFER_LABEL} pp.5-25
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            Source Stance: primary-cfa
            deliverable-ready: true
            ---

            # be-coupling-cfa-with-shleifer

            ## Intuition

            ```
            []
            ```

            Test paragraph. **Source:** test (2026) §1 pp.1-2.

            ## Definition

            Test. **Source:** test (2026) §1 pp.1-2.

            ## Mathematical Reasoning

            Test. **Source:** test (2026) §1 pp.1-2.

            ## See Also

            - none

            ## Escalate to Raw When

            Test fixture.
            """).strip()
        (tmp / ".claude" / "knowledge" / "10_behavioral_finance"
            / "be-coupling-cfa-with-shleifer.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "subcorpus 10" in out
            and "primary-cfa" in out
            and "START WITH" in out
            and "FM006-COUPLING" in out
            and "CFA_2022_Level_I_Volumes_1-6.pdf" in out
        )


_TUCKMAN_LABEL = (
    "06_Fixed_Income_and_Credit/"
    "Wiley Finance  Fixed Income Securities  Tools for Todays Markets "
    "(University Edition) (3rd Edition) (Tuckman, Bruce(Author)) "
    "(z-library.sk, 1lib.sk, z-lib.sk).pdf"
)
_DAVIDSON_LEVIN_LABEL = (
    "06_Fixed_Income_and_Credit/"
    "[Financial Management Association Survey and Synthesis] "
    "Andrew Davidson, Alexander Levin - Mortgage Valuation Models_ "
    "Embedded Options, Risk, and Uncertainty "
    "(2014, Oxford University Press) - libgen.li.pdf"
)


def _check_v15_source_stance_primary_tuckman_accepted_by_manifest() -> bool:
    """Fixed-income positive (manifest defense-in-depth): a 06 card with
    `Source Stance: primary-tuckman` paired with the Tuckman+Serrat 3e
    PDF as Primary raw source is accepted by the manifest validator.
    Mirrors the per-11 primary-mcneil and per-10 primary-shleifer
    positive fixtures (manifest-mirrors-linter defense-in-depth)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "06_fixed_income_and_credit", "fi", "06",
            _TUCKMAN_LABEL, "primary-tuckman", "extension", "pp.207-227",
            "fi-tuckman-positive",
        )
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-tuckman" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_v15_source_stance_primary_davidson_levin_accepted_by_manifest() -> bool:
    """Fixed-income positive: a 06 card with `Source Stance:
    primary-davidson-levin` paired with the Davidson+Levin 2014 OUP PDF
    as Primary raw source is accepted by the manifest validator."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "06_fixed_income_and_credit", "fi", "06",
            _DAVIDSON_LEVIN_LABEL, "primary-davidson-levin",
            "extension", "pp.121-144", "fi-davidson-levin-positive",
        )
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-davidson-levin" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_v15_primary_tuckman_on_01_rejected_by_manifest() -> bool:
    """Fixed-income negative (cross-subcorpus): a 01 card with
    `Source Stance: primary-tuckman` is rejected by the manifest's
    per-01 branch (per-06 stance not admissible on 01). Matrix authorizes
    Tuckman for 01+06 so CITE-012 does not fire — the failure isolates
    per-NN stance-vocabulary enforcement (the hand-mirrored allowed_06
    block in build_manifest.py is the surface this fixture protects)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "01_quantitative_methods", "qm", "01, 06",
            _TUCKMAN_LABEL, "primary-tuckman", "extension", "pp.207-227",
            "qm-tuckman-cross-subcorpus-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "subcorpus 01 requires" in out
            and "primary-tuckman" in out
            and "CITE-012" not in out
        )


def _check_v15_primary_davidson_levin_on_08_rejected_by_manifest() -> bool:
    """Fixed-income negative (cross-subcorpus): an 08 card with
    `Source Stance: primary-davidson-levin` is rejected by the
    manifest's per-08 branch (per-06 stance not admissible on 08).
    Matrix authorizes Davidson+Levin for 06+08 so CITE-012 does not
    fire — the failure isolates per-NN stance-vocabulary enforcement."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "08_convertible_bonds", "cb", "06, 08",
            _DAVIDSON_LEVIN_LABEL, "primary-davidson-levin",
            "extension", "pp.121-144",
            "cb-davidson-levin-cross-subcorpus-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "subcorpus 08 requires" in out
            and "primary-davidson-levin" in out
            and "CITE-012" not in out
        )


_KIESO_LABEL = (
    "03_Financial_Reporting_Analysis/"
    "Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf"
)


def _check_v16_source_stance_primary_kieso_accepted_by_manifest() -> bool:
    """FRA positive (manifest defense-in-depth): a 03 card with
    `Source Stance: primary-kieso` paired with the Kieso 2020 IFRS 4ed
    PDF as Primary raw source is accepted by the manifest validator.
    Mirrors the v15 primary-tuckman / primary-davidson-levin positive
    fixtures (manifest-mirrors-linter defense-in-depth)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "03_financial_reporting_analysis", "fra", "03",
            _KIESO_LABEL, "primary-kieso", "extension", "pp.1255-1268",
            "fra-kieso-positive",
        )
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-kieso" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_v16_primary_kieso_on_01_rejected_by_manifest() -> bool:
    """FRA negative (cross-subcorpus): a 01 card with `Source Stance:
    primary-kieso` is rejected by the manifest's per-01 branch (per-03
    stance not admissible on 01). Matrix authorizes Kieso for 01+03 so
    CITE-012 does not fire — the failure isolates per-NN stance-
    vocabulary enforcement."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "01_quantitative_methods", "qm", "01, 03",
            _KIESO_LABEL, "primary-kieso", "extension", "pp.1255-1268",
            "qm-kieso-cross-subcorpus-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "subcorpus 01 requires" in out
            and "primary-kieso" in out
            and "CITE-012" not in out
        )


def _check_v16_primary_kieso_on_06_rejected_by_manifest() -> bool:
    """FRA negative (cross-subcorpus): a 06 card with `Source Stance:
    primary-kieso` is rejected by the manifest's per-06 branch
    (per-03 stance not admissible on 06). Matrix authorizes Kieso
    for 03+06 so CITE-012 does not fire."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "06_fixed_income_and_credit", "fi", "03, 06",
            _KIESO_LABEL, "primary-kieso", "extension", "pp.1255-1268",
            "fi-kieso-cross-subcorpus-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "subcorpus 06 requires" in out
            and "primary-kieso" in out
            and "CITE-012" not in out
        )


def _check_v16_stance_kieso_with_penman_mismatch_rejected_by_manifest() -> bool:
    """FRA negative (FM006-COUPLING mismatch): a 03 card with
    `Source Stance: primary-kieso` paired with Penman as Primary raw
    source is rejected by the manifest's coupling check (the dispatch
    helper rejects the stance↔PDF mismatch)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _PENMAN_LABEL = (
            "03_Financial_Reporting_Analysis/"
            "Penman_Financial_Statement_Analysis_and_Security_Valuation_5ed.pdf"
        )
        _build_per_10_manifest_card(
            tmp, "03_financial_reporting_analysis", "fra", "03",
            _PENMAN_LABEL, "primary-kieso", "extension", "pp.1-50",
            "fra-kieso-with-penman-coupling-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "primary-kieso" in out
            and "Kieso_Weygandt_Warfield_2020_IFRS_4ed.pdf" in out
        )


# --- v16 Round-2 HKICPA-extension manifest-mirror fixtures (3 paired
# post-Round-3 orphan-stance pruning) ---
#
# The primary-hkfrs9 stance was removed in Round 3 because no accepted
# card uses it as Primary; the associated admit / coupling-mismatch /
# cross-vertical fixtures are removed in lockstep. HKFRS 9 remains a
# supporting source citation on the boundary card.

_HKAS32_LABEL = (
    "03_Financial_Reporting_Analysis/"
    "HKICPA_HKAS_32_Financial_Instruments_Presentation_2022.pdf"
)
_HKFRS7_LABEL = (
    "03_Financial_Reporting_Analysis/"
    "HKICPA_HKFRS_7_Financial_Instruments_Disclosures_2018.pdf"
)


def _check_v16r2_source_stance_primary_hkas32_accepted_by_manifest() -> bool:
    """FRA positive (manifest defense-in-depth): a 03 card with
    `Source Stance: primary-hkas32` paired with the HKICPA HKAS 32 PDF
    as Primary raw source is accepted by the manifest validator."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "03_financial_reporting_analysis", "fra", "03",
            _HKAS32_LABEL, "primary-hkas32", "extension", "pp.17-19",
            "fra-hkas32-positive",
        )
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-hkas32" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_v16r2_source_stance_primary_hkfrs7_accepted_by_manifest() -> bool:
    """FRA positive (manifest defense-in-depth): a 03 card with
    `Source Stance: primary-hkfrs7` paired with the HKICPA HKFRS 7 PDF
    as Primary raw source is accepted by the manifest validator."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "03_financial_reporting_analysis", "fra", "03",
            _HKFRS7_LABEL, "primary-hkfrs7", "extension", "pp.14-16",
            "fra-hkfrs7-positive",
        )
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-hkfrs7" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_v16r2_primary_hkas32_on_06_rejected_by_manifest() -> bool:
    """FRA negative (cross-subcorpus): a 06 card with `Source Stance:
    primary-hkas32` is rejected by the manifest's per-06 branch (per-03
    stance not admissible on 06)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "06_fixed_income_and_credit", "fi", "03, 06",
            _HKAS32_LABEL, "primary-hkas32", "extension", "pp.17-19",
            "fi-hkas32-cross-subcorpus-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "subcorpus 06 requires" in out
            and "primary-hkas32" in out
            and "CITE-012" not in out
        )


# --- v17 sibling-merge 08 extension manifest-mirror fixtures (1 positive
# admit + 1 FM006-COUPLING mismatch). The new `primary-tao-tao-hai` stance
# is bound to the 攻守 PDF (matrix row 211); the 安道全 2014 2ed PDF
# (matrix row 208) is a coupling-mismatch counterexample for the same
# stance. ---

_TAO_TAO_HAI_LABEL = (
    "Convertible_Bonds/targeted_books_Chinese/"
    "饕饕海 & 优美 & 定风波 - 攻守：可转债投资实用手册（饕餮海、定风波、"
    "优美著，雪球大V带你全流程玩转可转债，攻守兼备的投资工具，涵盖基础知识、"
    "交易规则、操作流程、交易策略、实.pdf"
)
_ANDUQUAN_2ED_LABEL = (
    "Convertible_Bonds/targeted_books_Chinese/"
    "安道全 - 可转债投资魔法书（第2版） (2014, 电子工业出版社) - libgen.li.pdf"
)


def _check_v17_source_stance_primary_tao_tao_hai_accepted_by_manifest() -> bool:
    """08 positive (manifest defense-in-depth): a 08 card with
    `Source Stance: primary-tao-tao-hai` paired with the 攻守 PDF as
    Primary raw source is accepted by the manifest validator. Mirrors
    the v15/v16 per-vertical positive fixtures."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "08_convertible_bonds", "cb", "08",
            _TAO_TAO_HAI_LABEL, "primary-tao-tao-hai",
            "extension", "pp.63-86", "cb-tao-tao-hai-positive",
        )
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "primary-tao-tao-hai" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_v17_stance_tao_tao_hai_with_anduquan_mismatch_rejected_by_manifest() -> bool:
    """08 negative (FM006-COUPLING mismatch): a 08 card with
    `Source Stance: primary-tao-tao-hai` paired with the 安道全 2014 2ed PDF
    as Primary raw source is rejected by the manifest's coupling check.
    Exercises the `_STANCE_PDF_SINGLE` stance→PDF coupling-table
    mismatch branch defense-in-depth."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _build_per_10_manifest_card(
            tmp, "08_convertible_bonds", "cb", "08",
            _ANDUQUAN_2ED_LABEL, "primary-tao-tao-hai",
            "extension", "pp.1-10", "cb-tao-tao-hai-with-anduquan-coupling-rejected",
        )
        code, out = _run_build(tmp)
        if code != 1:
            return False
        return (
            "primary-tao-tao-hai" in out
            and "饕饕海" in out
        )


def main() -> int:
    tests = [
        ("v4 AC-50 Source Stance: primary-damodaran accepted by manifest on 05 card (positive)",
         _check_v4_source_stance_primary_damodaran_accepted_by_manifest),
        ("v4 AC-50 unknown Source Stance rejected by manifest after Damodaran extension (negative)",
         _check_v4_unknown_source_stance_rejected_after_damodaran_extension_by_manifest),
        ("v4 AC-51 per-05 FM006 primary-cochrane on 05 rejected by manifest (negative)",
         _check_fm006_per_05_primary_cochrane_on_05_rejected_by_manifest),
        ("v4 AC-51 per-05 FM006 supporting-only on 05 rejected by manifest (negative)",
         _check_fm006_per_05_supporting_only_on_05_rejected_by_manifest),
        ("v4 AC-51 per-05 FM006 legacy practitioner on 05 rejected by manifest (negative)",
         _check_fm006_per_05_legacy_practitioner_on_05_rejected_by_manifest),
        ("v4 AC-50 Damodaran CITE-012 unauthorized-subcorpus rejected by manifest (negative)",
         _check_v4_damodaran_cite012_unauthorized_subcorpus_rejected_by_manifest),
        ("v4 AC-50 Damodaran SHA-mismatch retraction (negative)",
         _check_v4_damodaran_sha_mismatch_retraction_by_manifest),
        ("v5 AC-67 Penman SHA-mismatch retraction (negative)",
         _check_v5_penman_sha_mismatch_retraction_by_manifest),
        ("v5 AC-67 Source Stance: primary-penman accepted by manifest on 03 card (positive)",
         _check_v5_source_stance_primary_penman_accepted_by_manifest),
        ("v5 AC-67 unknown Source Stance rejected by manifest after Penman extension (negative)",
         _check_v5_unknown_source_stance_rejected_after_penman_extension_by_manifest),
        ("v5 AC-68 per-03 FM006 primary-cochrane on 03 rejected by manifest (negative)",
         _check_fm006_per_03_primary_cochrane_on_03_rejected_by_manifest),
        ("v11 AC-2 Source Stance: primary-mcneil accepted by manifest on 11 card (positive)",
         _check_v11_source_stance_primary_mcneil_accepted_by_manifest),
        ("v11 AC-2 unknown Source Stance rejected by manifest after McNeil extension (negative)",
         _check_v11_unknown_source_stance_rejected_after_mcneil_extension_by_manifest),
        ("v11 AC-3 per-11 FM006 primary-crepey on 11 rejected by manifest (negative; supporting-only on 11)",
         _check_fm006_per_11_primary_crepey_on_11_rejected_by_manifest),
        ("v11 AC-3 per-11 FM006 supporting-only on 11 rejected by manifest (negative; FRA-pattern parity)",
         _check_fm006_per_11_supporting_only_on_11_rejected_by_manifest),
        ("v7 AC-1 per-01 FM006 legacy theoretical on 01 rejected by manifest (negative)",
         _check_fm006_per_01_legacy_theoretical_on_01_rejected_by_manifest),
        ("per-10 Source Stance: primary-shleifer accepted by manifest on 10 card (positive)",
         _check_per_10_source_stance_primary_shleifer_accepted_by_manifest),
        ("per-10 Source Stance: primary-gennaioli-shleifer accepted by manifest on 10 card (positive)",
         _check_per_10_source_stance_primary_gennaioli_shleifer_accepted_by_manifest),
        ("per-10 FM006 supporting-only on 10 rejected by manifest (negative; FRA-pattern parity)",
         _check_fm006_per_10_supporting_only_on_10_rejected_by_manifest),
        ("per-10 FM006-COUPLING primary-cfa with Shleifer primary rejected by manifest (negative; startswith)",
         _check_fm006_per_10_coupling_cfa_with_shleifer_rejected_by_manifest),
        ("per-10 Source Stance: primary-cfa accepted by manifest on 10 card (positive)",
         _check_per_10_source_stance_primary_cfa_accepted_by_manifest),
        ("per-10 Source Stance: primary-cfa-notes accepted by manifest on 10 card (positive)",
         _check_per_10_source_stance_primary_cfa_notes_accepted_by_manifest),
        ("per-10 FM006-COUPLING primary-shleifer with Gennaioli-Shleifer primary rejected by manifest (negative)",
         _check_fm006_per_10_coupling_shleifer_with_gennaioli_rejected_by_manifest),
        ("per-10 FM006-COUPLING primary-gennaioli-shleifer with Shleifer primary rejected by manifest (negative)",
         _check_fm006_per_10_coupling_gennaioli_with_shleifer_rejected_by_manifest),
        ("per-10 FM006-COUPLING primary-cfa-notes with CFA combined PDF primary rejected by manifest (negative)",
         _check_fm006_per_10_coupling_cfa_notes_with_cfa_rejected_by_manifest),
        ("per-10 cross-subcorpus primary-shleifer on 01 rejected by manifest (negative)",
         _check_fm006_per_10_cross_subcorpus_shleifer_on_01_rejected_by_manifest),
        ("per-10 cross-subcorpus primary-shleifer on 02 rejected by manifest (negative)",
         _check_fm006_per_10_cross_subcorpus_shleifer_on_02_rejected_by_manifest),
        ("per-10 cross-subcorpus primary-gennaioli-shleifer on 11 rejected by manifest (negative)",
         _check_fm006_per_10_cross_subcorpus_gennaioli_on_11_rejected_by_manifest),
        ("per-10 cross-subcorpus primary-gennaioli-shleifer on 17 rejected by manifest (negative)",
         _check_fm006_per_10_cross_subcorpus_gennaioli_on_17_rejected_by_manifest),
        ("v15 Source Stance: primary-tuckman accepted by manifest on 06 card (positive)",
         _check_v15_source_stance_primary_tuckman_accepted_by_manifest),
        ("v15 Source Stance: primary-davidson-levin accepted by manifest on 06 card (positive)",
         _check_v15_source_stance_primary_davidson_levin_accepted_by_manifest),
        ("v15 cross-subcorpus primary-tuckman on 01 rejected by manifest (negative)",
         _check_v15_primary_tuckman_on_01_rejected_by_manifest),
        ("v15 cross-subcorpus primary-davidson-levin on 08 rejected by manifest (negative)",
         _check_v15_primary_davidson_levin_on_08_rejected_by_manifest),
        ("v16 Source Stance: primary-kieso accepted by manifest on 03 card (positive)",
         _check_v16_source_stance_primary_kieso_accepted_by_manifest),
        ("v16 cross-subcorpus primary-kieso on 01 rejected by manifest (negative)",
         _check_v16_primary_kieso_on_01_rejected_by_manifest),
        ("v16 cross-subcorpus primary-kieso on 06 rejected by manifest (negative)",
         _check_v16_primary_kieso_on_06_rejected_by_manifest),
        ("v16 FM006-COUPLING primary-kieso with Penman primary rejected by manifest (negative)",
         _check_v16_stance_kieso_with_penman_mismatch_rejected_by_manifest),
        ("v16r2 Source Stance: primary-hkas32 accepted by manifest on 03 card (positive)",
         _check_v16r2_source_stance_primary_hkas32_accepted_by_manifest),
        ("v16r2 Source Stance: primary-hkfrs7 accepted by manifest on 03 card (positive)",
         _check_v16r2_source_stance_primary_hkfrs7_accepted_by_manifest),
        ("v16r2 cross-subcorpus primary-hkas32 on 06 rejected by manifest (negative)",
         _check_v16r2_primary_hkas32_on_06_rejected_by_manifest),
        ("v17 Source Stance: primary-tao-tao-hai accepted by manifest on 08 card (positive)",
         _check_v17_source_stance_primary_tao_tao_hai_accepted_by_manifest),
        ("v17 FM006-COUPLING primary-tao-tao-hai with 安道全 2014 2ed primary rejected by manifest (negative)",
         _check_v17_stance_tao_tao_hai_with_anduquan_mismatch_rejected_by_manifest),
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
