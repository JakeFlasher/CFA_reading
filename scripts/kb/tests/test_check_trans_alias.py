"""Regression fixture for the `--check-trans` CLI alias in `scripts/kb/lint_cards.py`.

The alias dispatches `check_document` across every `volumes/*-volume-draft.md`
file found under the repo's `volumes/` directory. It is the named verification
path required by plan AC-15 / AC-19 (TRANS-001 / TRANS-002 verification).

Two fixtures:

- `test_check_trans_finds_drafts`: confirms the alias finds the live repo's
  volume drafts and exits 0 (the happy path the round contract requires).
- `test_check_trans_fails_when_volumes_empty`: confirms the fail-if-empty
  guard triggers when no drafts are present (the failure mode that prevents
  silent-empty-pass regressions where the glob no longer matches the
  draft-naming convention).

Run from repo root:

    python3 scripts/kb/tests/test_check_trans_alias.py
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
LINTER = REPO_ROOT / "scripts" / "kb" / "lint_cards.py"


def _run_check_trans(repo_root: Path) -> tuple[int, str, str]:
    """Invoke `python lint_cards.py --check-trans --root <repo_root>`."""
    args = [sys.executable, str(LINTER), "--check-trans", "--root", str(repo_root)]
    result = subprocess.run(args, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


def test_check_trans_finds_drafts() -> None:
    """Live repo has 10 closed-vertical volume drafts (cb / fi / deriv / pm /
    equity / fra / qm / ethics / economics / risk); --check-trans should
    find all of them and exit 0."""
    code, stdout, stderr = _run_check_trans(REPO_ROOT)
    drafts = sorted((REPO_ROOT / "volumes").glob("*-volume-draft.md"))
    assert len(drafts) >= 10, (
        f"live repo should have at least 10 volume drafts (one per closed "
        f"vertical 08/06/07/09/05/03/01/17/02/11); found {len(drafts)}"
    )
    assert code == 0, (
        f"--check-trans should exit 0 on the live repo's {len(drafts)} drafts; "
        f"got exit {code}\nstdout:\n{stdout}\nstderr:\n{stderr}"
    )


def test_check_trans_fails_when_volumes_empty() -> None:
    """Temp root with an empty volumes/ dir; --check-trans must exit non-zero
    with a stderr error pointing at the missing draft pattern. This guards
    against silent-empty-pass regressions if the draft-naming convention
    drifts in the future."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        # Mirror just enough of the repo layout: an empty volumes/ dir.
        (tmp_root / "volumes").mkdir()
        code, stdout, stderr = _run_check_trans(tmp_root)
        assert code != 0, (
            f"--check-trans on an empty volumes/ dir must exit non-zero "
            f"(fail-if-empty guard); got exit 0\nstdout:\n{stdout}\nstderr:\n{stderr}"
        )
        assert "--check-trans" in stderr and "volume drafts" in stderr, (
            f"--check-trans empty-dir error message must mention the alias "
            f"name and 'volume drafts'; got stderr:\n{stderr}"
        )


def main() -> int:
    test_check_trans_finds_drafts()
    test_check_trans_fails_when_volumes_empty()
    print("PASS: test_check_trans_alias")
    return 0


if __name__ == "__main__":
    sys.exit(main())
