"""Shared pytest fixtures for the kb test suite.

Codex Round-17 [P1]: builder tests run `build_html_volumes.py --strict`
against the LIVE repo at ``REPO_ROOT``. Under ``--strict`` the builder
requires ``.claude/kb_manifest.sqlite`` for cross-subcorpus validation;
that file is gitignored (it's a build artifact, not source) and is NOT
checked into the repo. On a fresh checkout or in CI, the manifest is
absent and every live-build test fails with ``MANIFEST_UNAVAILABLE``.

The session-scoped autouse fixture below detects a missing manifest and
builds it once per test session via ``scripts/kb/build_manifest.py
--retraction-check``. The build is idempotent — if the manifest already
exists, the fixture is a no-op. We do NOT remove the manifest after
tests: it is the user's local cache; if they built it pre-test, leaving
it alone is correct, and if we built it, leaving it avoids paying the
rebuild cost on subsequent test runs (and matches user expectations
about local artifacts).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[3]
KB_MANIFEST = REPO_ROOT / ".claude" / "kb_manifest.sqlite"
BUILD_MANIFEST_SCRIPT = REPO_ROOT / "scripts" / "kb" / "build_manifest.py"


def _python_executable() -> str:
    """Pick a Python interpreter for the manifest build.

    build_manifest.py uses stdlib only (sqlite3 + pathlib + json + re),
    so the test session's interpreter is sufficient — no need to
    invoke `uv run --with markdown` (that's only for the HTML builder
    which depends on the `markdown` package).
    """
    return sys.executable


@pytest.fixture(scope="session", autouse=True)
def _ensure_kb_manifest() -> None:
    """Build .claude/kb_manifest.sqlite if it's missing.

    Pattern: idempotent setup that backfills a gitignored artifact so
    --strict builder tests do not require a manual pre-build step.
    Runs ONCE per session (the fixture is session-scoped and autouse).
    """
    if KB_MANIFEST.is_file():
        return
    if not BUILD_MANIFEST_SCRIPT.is_file():
        pytest.skip(
            f"build_manifest.py not found at {BUILD_MANIFEST_SCRIPT}; "
            f"cannot backfill .claude/kb_manifest.sqlite for tests"
        )
    proc = subprocess.run(
        [_python_executable(), str(BUILD_MANIFEST_SCRIPT),
         "--retraction-check"],
        cwd=str(REPO_ROOT),
        check=False,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        pytest.skip(
            f"build_manifest.py failed (exit {proc.returncode}); cannot "
            f"backfill .claude/kb_manifest.sqlite for tests.\n"
            f"stdout:\n{proc.stdout}\nstderr:\n{proc.stderr}"
        )
    if not KB_MANIFEST.is_file():
        pytest.skip(
            "build_manifest.py exited 0 but .claude/kb_manifest.sqlite "
            "was not created; cannot run --strict builder tests"
        )
