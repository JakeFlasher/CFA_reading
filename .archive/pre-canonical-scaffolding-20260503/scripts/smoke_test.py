#!/usr/bin/env python3
"""Smoke tests for local KB tooling."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def run(args: list[str], *, stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        input=stdin,
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )


def assert_ok(name: str, proc: subprocess.CompletedProcess[str]) -> None:
    if proc.returncode != 0:
        raise AssertionError(f"{name} failed with {proc.returncode}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")


def assert_contains(name: str, haystack: str, needle: str) -> None:
    if needle not in haystack:
        raise AssertionError(f"{name} missing {needle!r}\nOUTPUT:\n{haystack}")


def assert_empty(name: str, value: str) -> None:
    if value.strip():
        raise AssertionError(f"{name} expected empty output\nOUTPUT:\n{value}")


def main() -> int:
    py = sys.executable

    proc = run([py, "scripts/kb/build_manifest.py", "--root", "."])
    assert_ok("build_manifest", proc)
    assert_contains("build_manifest", proc.stdout, "wrote")

    prompt = json.dumps({"prompt": "Where is local page evidence for residual income and terminal value?"})
    proc = run([py, "scripts/kb/route_query.py", "--root", ".", "--top", "3"], stdin=prompt)
    assert_ok("route evidence prompt", proc)
    assert_contains("route evidence prompt", proc.stdout, "references/local_citation_index.md")
    assert_contains("route evidence prompt", proc.stdout, ".claude/knowledge")

    nonfinance = json.dumps({"prompt": "This optional variable has various values."})
    proc = run([py, "scripts/kb/route_query.py", "--root", ".", "--top", "3"], stdin=nonfinance)
    assert_ok("route nonfinance prompt", proc)
    assert_empty("route nonfinance prompt", proc.stdout)

    proc = run(
        [
            py,
            "scripts/kb/search_sources.py",
            "--root",
            ".",
            "--source-id",
            "penman_fsa_security_valuation_5e",
            "--query",
            "[",
        ]
    )
    if proc.returncode != 2:
        raise AssertionError(f"invalid regex should return 2, got {proc.returncode}")
    assert_contains("invalid regex", proc.stderr, "invalid --query regex")

    proc = run(
        [
            py,
            "scripts/kb/search_sources.py",
            "--root",
            ".",
            "--source-id",
            "penman_fsa_security_valuation_5e",
            "--query",
            "residual income",
            "--page-min",
            "100",
            "--max-results",
            "1",
        ]
    )
    assert_ok("search_sources valid query", proc)
    assert_contains("search_sources valid query", proc.stdout, "penman_fsa_security_valuation_5e")

    print("smoke tests passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
