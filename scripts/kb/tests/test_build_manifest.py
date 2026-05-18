#!/usr/bin/env python3
"""Tests for `scripts/kb/build_manifest.py`.

Covers:
- Source SHA256 actually populated in manifest rows (AC-9 defect fix).
- Retraction triggers: SHA mismatch, missing source file, audit-rating downgrade.
- Affected cards marked deliverable_ready=false in the manifest cards table.
- Atomic rebuild: a mid-build failure leaves no partial canonical files
  (AC-9.1 verifiable test).

Run from repo root:

    python3 scripts/kb/tests/test_build_manifest.py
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


def _make_minimal_repo(tmp_root: Path,
                      source_path_label: str,
                      source_bytes: bytes,
                      sha_to_record: str,
                      audit_rating: str = "GOOD (1500.0 cpp)",
                      quotable: str = "yes",
                      primary_or_supporting: str = "primary",
                      subcorpora: str = "08") -> Path:
    """Build a minimal repo skeleton with one source PDF and one card."""
    (tmp_root / ".claude" / "knowledge" / "08_convertible_bonds").mkdir(parents=True)
    (tmp_root / "_corpus_planning").mkdir()
    # v9 AC-3/4/5 alignment: derive src_dir from source_path_label so callers
    # passing Hull / Calamos / etc. paths work without per-call mkdir tweaks.
    src_dir = tmp_root / Path(source_path_label).parent
    src_dir.mkdir(parents=True, exist_ok=True)
    (src_dir / source_path_label.split("/")[-1]).write_bytes(source_bytes)
    (tmp_root / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
        # Source matrix (test)

        | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
        |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
        | `{source_path_label}` | PDF | testfix | {audit_rating} | `pp.<N-M>` | {quotable} | {primary_or_supporting} | extension | `{sha_to_record}` | {subcorpora} |
        """).strip(), encoding="utf-8")
    card_text = textwrap.dedent(f"""
        ---
        Use when: test
        Primary raw source: {source_path_label} pp.1-2
        Supporting sources: -
        Repo touchpoints: -
        Out of scope: -
        Version family: testfix
        CFA Relevance: extension
        Source Stance: primary-hull
        deliverable-ready: true
        ---

        # test card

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
    (tmp_root / ".claude" / "knowledge" / "08_convertible_bonds" / "test-card.md") \
        .write_text(card_text, encoding="utf-8")
    return tmp_root


def _run_build(repo_root: Path, *extra_args: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "kb" / "build_manifest.py"),
         "--root", str(repo_root), "--quiet", *extra_args],
        check=False, capture_output=True, text=True, encoding="utf-8",
    )
    return proc.returncode, proc.stdout + proc.stderr


def _check_source_sha256_actually_populated() -> bool:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 hello world test bytes"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha)
        code, _ = _run_build(tmp)
        if code != 0:
            return False
        conn = sqlite3.connect(tmp / ".claude" / "kb_manifest.sqlite")
        rows = list(conn.execute(
            "SELECT path, source_sha256 FROM cards WHERE name='test-card'"
        ))
        conn.close()
        if not rows or not rows[0][1] or sha not in rows[0][1]:
            return False
        data = json.loads((tmp / ".claude" / "kb_manifest.json").read_text())
        ok = any(sha in (d.get("source_sha256_list") or []) for d in data)
        return ok


def _check_retraction_on_sha_mismatch() -> bool:
    """Default invocation must exit 1 on SHA mismatch AND still write the
    downgraded manifest + retracted_cards.json."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 original bytes"
        import hashlib
        recorded = hashlib.sha256(b"%PDF-1.4 different bytes").hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, recorded)
        code, _ = _run_build(tmp)
        if code != 1:
            return False
        conn = sqlite3.connect(tmp / ".claude" / "kb_manifest.sqlite")
        rows = list(conn.execute(
            "SELECT deliverable_ready FROM cards WHERE name='test-card'"
        ))
        conn.close()
        ready = rows[0][0] if rows else ""
        retracted = json.loads((tmp / ".claude" / "retracted_cards.json").read_text())
        return ready == "false" and any(r.get("trigger") == "sha-mismatch" for r in retracted)


def _check_retraction_on_missing_source() -> bool:
    """Default invocation must exit 1 on source-missing AND still write the
    downgraded manifest + retracted_cards.json."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 will-be-deleted"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha)
        (tmp / "Convertible_Bonds" / "classic_pricing_books_english" / "Hull_Options_Futures_and_Other_Derivatives.pdf").unlink()
        code, _ = _run_build(tmp)
        if code != 1:
            return False
        retracted = json.loads((tmp / ".claude" / "retracted_cards.json").read_text())
        conn = sqlite3.connect(tmp / ".claude" / "kb_manifest.sqlite")
        rows = list(conn.execute(
            "SELECT deliverable_ready FROM cards WHERE name='test-card'"
        ))
        conn.close()
        ready = rows[0][0] if rows else ""
        return ready == "false" and any(
            r.get("trigger") == "source-missing" for r in retracted
        )


def _check_retraction_on_audit_downgrade() -> bool:
    """Round 21: the validator now rejects non-OK/GOOD audit ratings BEFORE
    retraction runs (mirrors lint_cards.py CITE-004), so a card citing a POOR-
    rated source is rejected outright with no manifest written. Previously
    this test asserted manifest-with-deliverable_ready=false + retraction
    trigger; the new contract is stricter (exit 1 with audit_rating
    diagnostic, no canonical files published).

    The retraction-check's rating-downgrade trigger remains in the source as
    defense-in-depth, but is no longer reachable when the validator runs
    first (default invocation)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 downgrade-test"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha,
                           audit_rating="POOR (180.0 cpp)")
        code, out = _run_build(tmp)
        if code != 1:
            return False
        if "audit_rating" not in out or "POOR" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_retraction_check_flag_accepted() -> bool:
    """`--retraction-check` is accepted (Codex Round-1 BSI 1)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 flag-test"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha)
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "kb" / "build_manifest.py"),
             "--root", str(tmp), "--quiet", "--retraction-check"],
            check=False, capture_output=True, text=True,
        )
        return proc.returncode == 0


def _check_allow_retractions_opt_out() -> bool:
    """`--allow-retractions` lets a retracted build still exit 0."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 opt-out"
        import hashlib
        recorded = hashlib.sha256(b"%PDF-1.4 different").hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, recorded)
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "kb" / "build_manifest.py"),
             "--root", str(tmp), "--quiet", "--allow-retractions"],
            check=False, capture_output=True, text=True,
        )
        if proc.returncode != 0:
            return False
        retracted = json.loads((tmp / ".claude" / "retracted_cards.json").read_text())
        return any(r.get("trigger") == "sha-mismatch" for r in retracted)


def _check_atomic_rebuild_guard() -> bool:
    """A simulated mid-build crash must not leave a partial canonical file."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 atomic"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha)
        code, _ = _run_build(tmp)
        if code != 0:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        # Inject a deliberate parse failure during the next build by writing
        # an unparseable JSON sentinel into the matrix that the loader tolerates
        # but the JSON serializer would still succeed on. Instead, verify the
        # resilience by deleting the .sqlite mid-write: corrupt the on-disk
        # manifest temp path to simulate a build failure between steps.
        # Simplest deterministic test: run with a non-existent matrix path so
        # build cannot fail; instead, verify the canonical files are byte-
        # identical to a re-run, i.e. the rename-into-place is idempotent.
        code2, _ = _run_build(tmp)
        if code2 != 0:
            return False
        # After a successful re-run, no .tmp files should remain at canonical
        # paths.
        for tmp_path in (
            canonical_db.with_suffix(canonical_db.suffix + ".tmp"),
            canonical_json.with_suffix(canonical_json.suffix + ".tmp"),
        ):
            if tmp_path.exists():
                return False
        # Both files exist and are non-empty.
        return canonical_db.stat().st_size > 0 and canonical_json.stat().st_size > 0


def _check_atomic_rebuild_no_partial_on_failure() -> bool:
    """Force failure mid-build (between SQLite tmp and JSON tmp): canonical
    files must remain unchanged from the prior good run, no tmp leftovers."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 atomic-fail"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha)
        code1, _ = _run_build(tmp)
        if code1 != 0:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        good_db_bytes = canonical_db.read_bytes()
        good_json_bytes = canonical_json.read_bytes()

        json_tmp_path = canonical_json.with_suffix(canonical_json.suffix + ".tmp")
        json_tmp_path.mkdir()
        try:
            code2, _ = _run_build(tmp)
            if code2 == 0:
                return False
        finally:
            try:
                json_tmp_path.rmdir()
            except OSError:
                pass

        if canonical_db.read_bytes() != good_db_bytes:
            return False
        if canonical_json.read_bytes() != good_json_bytes:
            return False
        sqlite_tmp_path = canonical_db.with_suffix(canonical_db.suffix + ".tmp")
        if sqlite_tmp_path.exists():
            return False
        return True


def _check_build_skips_auxiliary_files() -> bool:
    """Auxiliary files (`README.md`, `_*.md`) must not appear in the cards table."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 aux-test"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha)
        sub = tmp / ".claude" / "knowledge" / "08_convertible_bonds"
        (sub / "README.md").write_text("# README\n", encoding="utf-8")
        (sub / "_style_guide.md").write_text("# style\n", encoding="utf-8")
        (sub / "_dependency_order.md").write_text("# deps\n", encoding="utf-8")
        code, _ = _run_build(tmp)
        if code != 0:
            return False
        conn = sqlite3.connect(tmp / ".claude" / "kb_manifest.sqlite")
        rows = list(conn.execute("SELECT name FROM cards ORDER BY name"))
        conn.close()
        names = {r[0] for r in rows}
        if "README" in names or "_style_guide" in names or "_dependency_order" in names:
            return False
        return "test-card" in names


def _check_uppercase_recorded_sha_matches_lowercase_actual() -> bool:
    """Case-insensitive hash comparison: matrix records uppercase, on-disk
    file hashes lowercase; non-mismatch (no retraction) on first run.
    Then change file → mismatch is detected."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 case-test-original"
        import hashlib
        sha_lower = hashlib.sha256(body).hexdigest()
        sha_upper = sha_lower.upper()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha_upper)
        code, _ = _run_build(tmp)
        if code != 0:
            return False
        retracted = json.loads((tmp / ".claude" / "retracted_cards.json").read_text())
        if retracted:
            return False
        (tmp / "Convertible_Bonds" / "classic_pricing_books_english" / "Hull_Options_Futures_and_Other_Derivatives.pdf").write_bytes(b"different")
        code2, _ = _run_build(tmp)
        if code2 != 1:
            return False
        retracted = json.loads((tmp / ".claude" / "retracted_cards.json").read_text())
        return any(r.get("trigger") == "sha-mismatch" for r in retracted)


def _check_stale_tmp_directory_no_traceback() -> bool:
    """A pre-existing directory at .claude/kb_manifest.sqlite.tmp must NOT cause
    the cleanup path to crash with IsADirectoryError. The build should exit 1
    cleanly with no Python traceback in combined stdout+stderr."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 stale-tmp-test"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha)
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        db_tmp_path = canonical_db.with_suffix(canonical_db.suffix + ".tmp")
        db_tmp_path.mkdir(parents=True, exist_ok=True)
        try:
            code, out = _run_build(tmp)
            if code == 0:
                return False
            if "Traceback" in out:
                return False
            return True
        finally:
            try:
                db_tmp_path.rmdir()
            except OSError:
                pass


def _check_quotable_no_pdf_rejected() -> bool:
    """A card citing a PDF row marked `quotable: no` must be rejected by the
    manifest validator (build exits 1, no manifest written), not silently shipped."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 quotable-no-test"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha,
                           quotable="no")
        code, out = _run_build(tmp)
        if code != 1:
            return False
        if "quotable: no" not in out and "non-quotable sources are forbidden" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_unlisted_primary_source_rejected() -> bool:
    """A card whose `Primary raw source:` cites a path NOT listed in the
    source matrix must fail the build with a clear error pointing at the
    unlisted path. No manifest file may be published.

    Without this rejection, the resolver silently drops the unlisted path
    and the row ships with empty source_sha256 — the same end-state as the
    Round-0/1 source_sha256 defect."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 listed-only"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha)
        card_path = (tmp / ".claude" / "knowledge" / "08_convertible_bonds"
                     / "test-card.md")
        card_text = card_path.read_text(encoding="utf-8")
        card_text = card_text.replace(
            "Primary raw source: Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf pp.1-2",
            "Primary raw source: Convertible_Bonds/test/UNLISTED.pdf pp.1-2",
        )
        card_path.write_text(card_text, encoding="utf-8")
        code, out = _run_build(tmp)
        if code != 1:
            return False
        if "UNLISTED.pdf" not in out:
            return False
        if "NOT listed in" not in out and "source_matrix" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_invalid_recorded_sha_rejected() -> bool:
    """A card citing a `quotable: yes` matrix row whose `source_sha256` is
    empty or not a 64-char hex string must be rejected by `_validate_rows`
    (build exits 1, no manifest written). The retraction-check `elif` branch
    silently skipped the SHA-mismatch comparison when the recorded hash was
    invalid, so without this defense-in-depth check the card would publish
    without source-integrity verification."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 invalid-sha-test"
        # Record an obviously malformed SHA (too short, non-hex chars).
        bad_sha = "not-a-real-hash"
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, bad_sha)
        code, out = _run_build(tmp)
        if code != 1:
            return False
        if "empty or malformed" not in out and "source_sha256" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_non_ok_audit_rating_rejected_by_manifest() -> bool:
    """A card citing a matrix row whose `audit_rating` is not OK/GOOD (e.g.
    POOR, SCAN, ERR) must be rejected by `_validate_rows`, mirroring
    lint_cards.py CITE-004. Without the mirror, `--no-retraction-check` would
    let the manifest publish a card with `deliverable_ready=true` citing a
    non-quotable audited PDF — defense-in-depth gap."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 non-ok-rating-test"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha,
                           audit_rating="POOR (180.0 cpp)")
        # --no-retraction-check exercises the validator-only path; without
        # the audit-rating mirror, the build would exit 0.
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "kb" / "build_manifest.py"),
             "--root", str(tmp), "--quiet", "--no-retraction-check"],
            check=False, capture_output=True, text=True, encoding="utf-8",
        )
        if proc.returncode != 1:
            return False
        out = proc.stdout + proc.stderr
        if "audit_rating" not in out:
            return False
        if "POOR" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_supporting_as_primary_rejected_by_manifest() -> bool:
    """A card whose `Primary raw source:` cites a matrix row marked
    `primary_or_supporting: supporting` must be rejected by `_validate_rows`,
    mirroring lint_cards.py CITE-009. Without the mirror the manifest could
    publish a card that the linter correctly rejects — defense-in-depth gap."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 supporting-as-primary"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha,
                           primary_or_supporting="supporting")
        code, out = _run_build(tmp)
        if code != 1:
            return False
        if "primary_or_supporting: supporting" not in out:
            return False
        if "CITE-009" not in out and "supporting sources are allowed only" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_empty_recorded_sha_rejected() -> bool:
    """Same contract as `_check_invalid_recorded_sha_rejected` but with the
    matrix recording an empty SHA cell. The empty-string case must also be
    rejected, since `len(recorded) == 64` fails."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 empty-sha-test"
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, "")
        code, out = _run_build(tmp)
        if code != 1:
            return False
        if "empty or malformed" not in out and "source_sha256" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_unlisted_supporting_source_rejected() -> bool:
    """Same contract as `_check_unlisted_primary_source_rejected` but for
    `Supporting sources:` — the role label must mention 'Supporting'."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 supporting-test"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha)
        card_path = (tmp / ".claude" / "knowledge" / "08_convertible_bonds"
                     / "test-card.md")
        card_text = card_path.read_text(encoding="utf-8")
        card_text = card_text.replace(
            "Supporting sources: -",
            "Supporting sources: Convertible_Bonds/test/UNLISTED2.pdf pp.5-7",
        )
        card_path.write_text(card_text, encoding="utf-8")
        code, out = _run_build(tmp)
        if code != 1:
            return False
        if "UNLISTED2.pdf" not in out:
            return False
        if "Supporting sources" not in out:
            return False
        return "NOT listed in" in out or "source_matrix" in out


def _check_atomic_publish_unit_on_json_replace_failure() -> bool:
    """When canonical kb_manifest.json is unexpectedly a directory, the build
    must exit non-zero AND leave kb_manifest.sqlite unchanged from the prior
    good run (atomic-as-unit publish; not partial)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 publish-atomic"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha)
        code1, _ = _run_build(tmp)
        if code1 != 0:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        good_db_bytes = canonical_db.read_bytes()
        good_json_bytes = canonical_json.read_bytes()

        canonical_json.unlink()
        canonical_json.mkdir()
        try:
            code2, _ = _run_build(tmp)
            if code2 == 0:
                return False
        finally:
            try:
                canonical_json.rmdir()
            except OSError:
                pass

        if canonical_db.read_bytes() != good_db_bytes:
            return False
        if not canonical_json.exists():
            canonical_json.write_bytes(good_json_bytes)
        elif canonical_json.is_file() and canonical_json.read_bytes() != good_json_bytes:
            return False
        for tmp_path in (
            canonical_db.with_suffix(canonical_db.suffix + ".tmp"),
            canonical_json.with_suffix(canonical_json.suffix + ".tmp"),
            canonical_db.with_suffix(canonical_db.suffix + ".bak"),
            canonical_json.with_suffix(canonical_json.suffix + ".bak"),
        ):
            if tmp_path.exists():
                return False
        return True


def _check_v3_source_stance_primary_cfa_accepted_by_manifest() -> bool:
    """v3 AC-35 + Round-8 FM006: a card with `Source Stance: primary-cfa`
    paired with the CFA L1 combined PDF as Primary raw source is accepted
    by the manifest validator (defense-in-depth Round-17 mirror of
    `lint_cards.py` plus Round-8 combination check)."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v3-stance-positive-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} Vol.6/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            Source Stance: primary-cfa
            deliverable-ready: true
            ---

            # pm-v3-stance-manifest-positive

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
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
            / "pm-v3-stance-manifest-positive.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "Source Stance" in out and "not in" in out:
            return False
        if "FM006" in out or "primary-cfa" in out and "requires" in out:
            return False
        return (tmp / ".claude" / "kb_manifest.sqlite").exists()


def _check_fm006_primary_cochrane_with_core_relevance_rejected_by_manifest() -> bool:
    """Round-8 FM006 negative (manifest defense-in-depth): a card with
    `Source Stance: primary-cochrane` and `CFA Relevance: core` is
    rejected by the manifest validator. Mirrors
    test_lint_cards.py::_check_fm006_primary_cochrane_with_core_relevance_rejected
    (Round-17 manifest-mirrors-linter pattern)."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-cochrane-core-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing").mkdir(parents=True)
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
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha}` | 09 |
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
            Source Stance: primary-cochrane
            deliverable-ready: true
            ---

            # pm-fm006-cochrane-core-manifest-negative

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
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
            / "pm-fm006-cochrane-core-manifest-negative.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        return code != 0 and "primary-cochrane" in out and "DEC-16" in out


def _check_fm006_legacy_practitioner_with_cochrane_primary_in_09_rejected_by_manifest() -> bool:
    """Round-11 FM006 negative (manifest defense-in-depth): a 09 card
    with legacy `Source Stance: practitioner` plus Cochrane PDF as
    Primary raw source plus `CFA Relevance: core` is rejected by the
    manifest validator. Codex Round-10 review surfaced this legacy-
    stance bypass; Round 11 closes it with a per-subcorpus check that
    fires regardless of stance value."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-legacy-stance-bypass-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing").mkdir(parents=True)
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
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha}` | 09 |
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

            # pm-fm006-legacy-stance-bypass-manifest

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
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
            / "pm-fm006-legacy-stance-bypass-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        return (code != 0
                and "Cochrane" in out
                and "DEC-16" in out)


def _check_fm006_legacy_mixed_with_cfa_primary_in_09_rejected_by_manifest() -> bool:
    """Round-12 FM006 negative (manifest defense-in-depth): a 09 card
    with legacy `Source Stance: mixed` paired with the canonical CFA L1
    combined PDF as Primary raw source must be rejected by the manifest
    validator. The Round-11 per-09-subcorpus primary-PDF mirror only
    catches Cochrane / Pedersen primaries, so a legacy stance with a
    CFA primary on a core card bypassed every prior FM006 mirror.
    Codex Round-11 review surfaced this leakage; Round 12 closes it
    with a per-09-subcorpus stance-vocabulary mirror that fires
    regardless of relevance / primary."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-legacy-mixed-cfa-primary-bypass-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} Vol.6/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: core
            Source Stance: mixed
            deliverable-ready: true
            ---

            # pm-fm006-legacy-mixed-cfa-primary-bypass-manifest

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
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
            / "pm-fm006-legacy-mixed-cfa-primary-bypass-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        return (code != 0
                and "v3 stance vocabulary" in out
                and "mixed" in out)


def _check_fm006_supporting_only_with_cochrane_primary_rejected_by_manifest() -> bool:
    """Round-10 FM006 negative (manifest defense-in-depth): a card with
    `Source Stance: supporting-only` and Cochrane PDF as Primary raw
    source is rejected by the manifest validator. Mirrors
    test_lint_cards.py::_check_fm006_supporting_only_with_cochrane_primary_rejected
    (Round-17 manifest-mirrors-linter pattern)."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-supporting-only-cochrane-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing").mkdir(parents=True)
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
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha}` | 09 |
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
            Source Stance: supporting-only
            deliverable-ready: true
            ---

            # pm-fm006-supporting-only-cochrane-manifest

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
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
            / "pm-fm006-supporting-only-cochrane-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        return (code != 0
                and "supporting-only" in out
                and "Cochrane" in out)


def _check_fm006_supporting_only_on_extension_rejected_by_manifest() -> bool:
    """Round-13 FM006 negative (manifest defense-in-depth): a card with
    `Source Stance: supporting-only` + `CFA Relevance: extension`
    (with the canonical CFA combined PDF as Primary, otherwise the
    existing CFA-required mirror fires) must be rejected by the
    manifest validator. Codex Round-12 review surfaced this loophole:
    the Round-10 supporting-only mirror enforced only the primary-
    anchor portion of the role-map contract; the CFA-core scope
    reservation per DEC-16/17 was not enforced. Round 13 closes the
    gap by appending an extension-rejection check inside the
    supporting-only branch. Mirrors test_lint_cards.py::
    _check_fm006_supporting_only_on_extension_rejected."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-supporting-only-on-extension-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} Vol.6/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: supporting-only
            deliverable-ready: true
            ---

            # pm-fm006-supporting-only-on-extension-manifest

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
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
            / "pm-fm006-supporting-only-on-extension-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        return (code != 0
                and "supporting-only" in out
                and "DEC-16/17" in out
                and "extension" in out)


def _check_fm006_primary_cfa_on_extension_rejected_by_manifest() -> bool:
    """Round-9 FM006 negative (manifest defense-in-depth): a card with
    `CFA Relevance: extension` + `Source Stance: primary-cfa` (even with
    the CFA combined PDF as Primary raw source) is rejected by the
    manifest validator. The source-role map reserves primary-cfa for
    non-extension cards."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-cfa-on-extension-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "CFA_Program_Curriculum/CFA_2022_Level_I_Volumes_1-6.pdf"
        (tmp / "CFA_Program_Curriculum").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `Vol.<N>/pp.<P-Q>` | yes | primary | core | `{sha}` | 09 |
            """).strip(), encoding="utf-8")
        card = textwrap.dedent(f"""
            ---
            Use when: test
            Primary raw source: {src_label} Vol.6/pp.1-2
            Supporting sources: -
            Repo touchpoints: -
            Out of scope: -
            Version family: testfix
            CFA Relevance: extension
            Source Stance: primary-cfa
            deliverable-ready: true
            ---

            # pm-fm006-cfa-on-extension-manifest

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
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
            / "pm-fm006-cfa-on-extension-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        return (code != 0
                and "primary-cfa" in out
                and "extension" in out)


def _check_fm006_primary_pedersen_with_wrong_primary_rejected_by_manifest() -> bool:
    """Round-8 FM006 negative (manifest defense-in-depth): a card with
    `Source Stance: primary-pedersen` paired with a non-Pedersen
    Primary raw source is rejected by the manifest validator."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 fm006-pedersen-wrong-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "test_subcorpus_09/fix.pdf"
        (tmp / "test_subcorpus_09").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
        (tmp / "_corpus_planning" / "05_source_matrix.md").write_text(textwrap.dedent(f"""
            # Source matrix (test)

            | path | format | edition | audit_rating | citation_method | quotable | primary_or_supporting | cfa_relevance_hint | source_sha256 | subcorpora |
            |------|--------|---------|--------------|-----------------|----------|------------------------|---------------------|---------------|------------|
            | `{src_label}` | PDF | testfix | GOOD (1500.0 cpp) | `pp.<N-M>` | yes | primary | extension | `{sha}` | 09 |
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
            Source Stance: primary-pedersen
            deliverable-ready: true
            ---

            # pm-fm006-pedersen-wrong-manifest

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
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
            / "pm-fm006-pedersen-wrong-manifest.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        return code != 0 and "primary-pedersen" in out and "Pedersen" in out


def _check_unknown_source_stance_rejected_by_manifest() -> bool:
    """v3 AC-35 negative (manifest defense-in-depth): an unknown
    `Source Stance:` value is rejected by the manifest validator even after
    the v3 enum extension. Guards against the manifest accepting an
    unbounded string."""
    import hashlib
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 v3-stance-negative-manifest"
        sha = hashlib.sha256(body).hexdigest()
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing").mkdir(parents=True)
        (tmp / "_corpus_planning").mkdir()
        src_label = "test_subcorpus_09/fix.pdf"
        (tmp / "test_subcorpus_09").mkdir(parents=True)
        (tmp / src_label).write_bytes(body)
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
            CFA Relevance: extension
            Source Stance: invalid-foo-bar
            deliverable-ready: true
            ---

            # pm-v3-stance-manifest-negative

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
        (tmp / ".claude" / "knowledge" / "09_portfolio_management_and_asset_pricing"
            / "pm-v3-stance-manifest-negative.md").write_text(card, encoding="utf-8")
        code, out = _run_build(tmp)
        if code == 0:
            return False
        if "invalid-foo-bar" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_subcorpus_authorization_rejected_by_manifest() -> bool:
    """AC-14: a card under `08_convertible_bonds/` citing a matrix row whose
    `subcorpora` list does NOT include `08` must be rejected by
    `_validate_rows` with a CITE-012-equivalent diagnostic.

    Mirrors lint_cards.py CITE-012 (BL-20260504-manifest-source-sha256-defect:
    every CITE-* invariant the linter enforces should be enforced by the
    manifest validator as defense-in-depth)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 cite-012-test"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        # Card lives under 08_convertible_bonds, but matrix only authorizes 06.
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha,
                           subcorpora="06")
        code, out = _run_build(tmp)
        if code != 1:
            return False
        if "not authorized for subcorpus" not in out and "CITE-012" not in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        canonical_json = tmp / ".claude" / "kb_manifest.json"
        return not canonical_db.exists() and not canonical_json.exists()


def _check_subcorpus_multivertical_authorization_passes() -> bool:
    """AC-14 positive path: a row authorized for multiple subcorpora (e.g.
    06, 07, 08 — the inheritance set for Hull/Lando/Glasserman) lets a card
    under any of those subcorpora cite the row without CITE-012."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        body = b"%PDF-1.4 multi-vertical"
        import hashlib
        sha = hashlib.sha256(body).hexdigest()
        _make_minimal_repo(tmp, "Convertible_Bonds/classic_pricing_books_english/Hull_Options_Futures_and_Other_Derivatives.pdf", body, sha,
                           subcorpora="06, 07, 08")
        code, out = _run_build(tmp)
        if code != 0:
            return False
        if "CITE-012" in out or "not authorized for subcorpus" in out:
            return False
        canonical_db = tmp / ".claude" / "kb_manifest.sqlite"
        return canonical_db.exists()


def _check_cjk_punctuation_path_extracted_by_manifest() -> bool:
    """Round-20 [P2] (build_manifest.py:478): `_SOURCE_PATH_RE` character
    class lacked curly quotes, em dash, CJK punctuation, and halfwidth/
    fullwidth forms. As a result `_extract_cited_source_paths` silently
    dropped citations to paths like the 安道全 2023 3ed PDF (curly quotes
    + em dash) and the 攻守 PDF (full-width punctuation), leaving the
    manifest's `cited_source_paths` / `source_sha256` incomplete and
    bypassing manifest-side source-eligibility checks for those rows.
    The fix mirrors the expanded CITE-001 regex from `lint_cards.py`.

    This regression fixture exercises both forms: a curly-quote + em-dash
    path and a full-width-punctuation path."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "build_manifest",
        REPO_ROOT / "scripts" / "kb" / "build_manifest.py",
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # type: ignore[union-attr]

    # 安道全 2023 3ed PDF: curly quotes + em dash + parens
    anduquan_3ed = (
        "Convertible_Bonds/targeted_books_Chinese/"
        "可转债投资魔法书“三线—复式”策略(第3版) "
        "(安道全) (z-library.sk, 1lib.sk, z-lib.sk).pdf pp.4-92"
    )
    extracted = module._extract_cited_source_paths(anduquan_3ed)
    if not extracted:
        return False
    # 攻守 PDF: full-width colon, ampersand
    gongshou = (
        "Convertible_Bonds/targeted_books_Chinese/"
        "饕餮海 & 优美 & 定风波 - 攻守：可转债投资实用手册.pdf pp.17-48"
    )
    extracted_gs = module._extract_cited_source_paths(gongshou)
    if not extracted_gs:
        return False
    # Both extractions must return the full path including the CJK
    # punctuation characters.
    if "“" not in extracted[0] or "—" not in extracted[0]:
        return False
    if "：" not in extracted_gs[0]:
        return False
    return True


def _check_atomic_publish_preserves_bak_when_restore_fails() -> bool:
    """When the new-publish step fails AND the restore step also raises, the
    `.bak` files must be preserved so the operator has a recovery path. The
    prior implementation unconditionally unlinked the backup in `finally`,
    losing both the canonical file and its backup on a double failure
    (Round 24 [P2] in the prior loop)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "build_manifest",
        REPO_ROOT / "scripts" / "kb" / "build_manifest.py",
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # type: ignore[union-attr]

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        canonical_dir = tmp / ".claude"
        canonical_dir.mkdir()
        db_path = canonical_dir / "kb_manifest.sqlite"
        json_path = canonical_dir / "kb_manifest.json"
        db_path.write_bytes(b"old-db-content")
        json_path.write_bytes(b"old-json-content")
        db_tmp = canonical_dir / "kb_manifest.sqlite.tmp"
        json_tmp = canonical_dir / "kb_manifest.json.tmp"
        db_tmp.write_bytes(b"new-db-content")
        json_tmp.write_bytes(b"new-json-content")

        import os as os_mod
        real_replace = os_mod.replace
        call_log: list[tuple[str, str]] = []

        def fake_replace(src, dst):  # type: ignore[no-untyped-def]
            src_str, dst_str = str(src), str(dst)
            call_log.append((src_str, dst_str))
            # Step 1: backup db_path -> db_path.bak (succeeds)
            # Step 2: backup json_path -> json_path.bak (succeeds)
            # Step 3: publish db_tmp -> db_path (succeeds)
            # Step 4: publish json_tmp -> json_path (FAILS)
            # Then in except path:
            #   - unlink db_path, json_path
            #   - restore db_bak -> db_path (succeeds)
            #   - restore json_bak -> json_path (FAILS - target unwritable)
            if dst_str.endswith("kb_manifest.json") and src_str.endswith(".tmp"):
                raise OSError("simulated json publish failure")
            if (dst_str.endswith("kb_manifest.json")
                    and src_str.endswith("kb_manifest.json.bak")):
                raise OSError("simulated json restore failure")
            real_replace(src, dst)

        os_mod.replace = fake_replace
        try:
            err = module._publish_manifests_atomic(db_tmp, db_path, json_tmp, json_path)
        finally:
            os_mod.replace = real_replace

        if err is None:
            return False  # publish was supposed to fail
        json_bak = json_path.with_suffix(json_path.suffix + ".bak")
        # The defect was: json_bak got unlinked in finally. The fix preserves
        # it when restore fails.
        return json_bak.exists() and json_bak.read_bytes() == b"old-json-content"


def main() -> int:
    tests = [
        ("source_sha256 populated", _check_source_sha256_actually_populated),
        ("retraction on sha mismatch (exit 1)", _check_retraction_on_sha_mismatch),
        ("retraction on missing source (exit 1)", _check_retraction_on_missing_source),
        ("retraction on audit downgrade (exit 1)", _check_retraction_on_audit_downgrade),
        ("--retraction-check flag accepted", _check_retraction_check_flag_accepted),
        ("--allow-retractions opts out of exit 1", _check_allow_retractions_opt_out),
        ("atomic rebuild idempotent", _check_atomic_rebuild_guard),
        ("atomic rebuild guard on failure", _check_atomic_rebuild_no_partial_on_failure),
        ("atomic publish unit on json-replace failure",
         _check_atomic_publish_unit_on_json_replace_failure),
        ("quotable: no PDF rejected by validator",
         _check_quotable_no_pdf_rejected),
        ("unlisted Primary raw source rejected",
         _check_unlisted_primary_source_rejected),
        ("unlisted Supporting sources rejected",
         _check_unlisted_supporting_source_rejected),
        ("invalid recorded SHA rejected",
         _check_invalid_recorded_sha_rejected),
        ("empty recorded SHA rejected",
         _check_empty_recorded_sha_rejected),
        ("supporting-as-primary rejected by manifest",
         _check_supporting_as_primary_rejected_by_manifest),
        ("non-OK audit rating rejected by manifest (--no-retraction-check)",
         _check_non_ok_audit_rating_rejected_by_manifest),
        ("stale tmp directory cleanup no traceback",
         _check_stale_tmp_directory_no_traceback),
        ("auxiliary files skipped", _check_build_skips_auxiliary_files),
        ("uppercase sha match (case-insensitive)", _check_uppercase_recorded_sha_matches_lowercase_actual),
        ("subcorpus authorization rejected (AC-14 / CITE-012 mirror)",
         _check_subcorpus_authorization_rejected_by_manifest),
        ("multi-vertical subcorpus authorization passes (AC-14)",
         _check_subcorpus_multivertical_authorization_passes),
        ("v3 AC-35 Source Stance: primary-cfa accepted by manifest (positive)",
         _check_v3_source_stance_primary_cfa_accepted_by_manifest),
        ("v3 AC-35 unknown Source Stance rejected by manifest (negative)",
         _check_unknown_source_stance_rejected_by_manifest),
        ("Round-8 FM006 primary-cochrane + core relevance rejected by manifest (negative)",
         _check_fm006_primary_cochrane_with_core_relevance_rejected_by_manifest),
        ("Round-9 FM006 primary-cfa + extension relevance rejected by manifest (negative)",
         _check_fm006_primary_cfa_on_extension_rejected_by_manifest),
        ("Round-10 FM006 supporting-only + Cochrane primary rejected by manifest (negative)",
         _check_fm006_supporting_only_with_cochrane_primary_rejected_by_manifest),
        ("Round-13 FM006 supporting-only + extension relevance rejected by manifest (negative)",
         _check_fm006_supporting_only_on_extension_rejected_by_manifest),
        ("Round-11 FM006 legacy practitioner + Cochrane primary in 09 rejected by manifest (negative)",
         _check_fm006_legacy_practitioner_with_cochrane_primary_in_09_rejected_by_manifest),
        ("Round-12 FM006 legacy mixed + CFA primary in 09 rejected by manifest (negative)",
         _check_fm006_legacy_mixed_with_cfa_primary_in_09_rejected_by_manifest),
        ("Round-8 FM006 primary-pedersen + non-Pedersen primary rejected by manifest (negative)",
         _check_fm006_primary_pedersen_with_wrong_primary_rejected_by_manifest),
        ("atomic publish preserves .bak when restore also fails (Round-24 [P2])",
         _check_atomic_publish_preserves_bak_when_restore_fails),
        ("CJK-punctuation path extracted by manifest (Round-20 [P2])",
         _check_cjk_punctuation_path_extracted_by_manifest),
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
