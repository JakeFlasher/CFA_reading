#!/usr/bin/env python3
"""Tests for `tools/audit_pdf_quality.py`.

Currently covers the controlled-error contract: when `pdfinfo` or `pdftotext`
exceeds the 60-second timeout, the audit must produce an `AuditResult` with
`rating='ERR'` rather than crash with a TimeoutExpired traceback.

Run from repo root:

    python3 tools/tests/test_audit_pdf_quality.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from unittest.mock import patch


REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tools"))


import audit_pdf_quality  # noqa: E402


def _check_pdfinfo_timeout_returns_err() -> bool:
    """When the pdfinfo subprocess exceeds the 60s timeout, `_audit_pdf` must
    return an AuditResult with rating='ERR' and a clear timeout error message,
    not raise TimeoutExpired."""
    fake_pdf = Path("/tmp/does-not-need-to-exist.pdf")
    with patch.object(
        audit_pdf_quality, "_run",
        side_effect=subprocess.TimeoutExpired(cmd=["pdfinfo"], timeout=60),
    ):
        result = audit_pdf_quality._audit_pdf(fake_pdf, max_sample_pages=30)
    return (
        result.rating == "ERR"
        and "pdfinfo timeout" in result.error
        and "60s" in result.error
    )


def _check_pdftotext_timeout_returns_err() -> bool:
    """When pdfinfo succeeds but pdftotext exceeds the 60s timeout, `_audit_pdf`
    must return an AuditResult with rating='ERR' and a pdftotext-specific timeout
    message. Other AuditResult fields (pages, producer, creator) must reflect
    the data that pdfinfo already returned."""
    fake_pdf = Path("/tmp/does-not-need-to-exist.pdf")
    info_stdout = "Pages:        100\nProducer:     test-producer\nCreator:      test-creator\n"
    info_proc = subprocess.CompletedProcess(
        args=["pdfinfo"], returncode=0, stdout=info_stdout, stderr="",
    )

    def _fake_run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess:
        if cmd[0] == "pdfinfo":
            return info_proc
        raise subprocess.TimeoutExpired(cmd=cmd, timeout=timeout)

    with patch.object(audit_pdf_quality, "_run", side_effect=_fake_run):
        result = audit_pdf_quality._audit_pdf(fake_pdf, max_sample_pages=30)
    return (
        result.rating == "ERR"
        and "pdftotext timeout" in result.error
        and result.pages == 100
        and result.producer == "test-producer"
        and result.creator == "test-creator"
    )


def main() -> int:
    tests = [
        ("pdfinfo timeout returns ERR", _check_pdfinfo_timeout_returns_err),
        ("pdftotext timeout returns ERR", _check_pdftotext_timeout_returns_err),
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
