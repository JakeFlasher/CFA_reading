#!/usr/bin/env python3
"""Audit PDF and EPUB text-density to gate citations from the corpus.

Scans every `*.pdf` (and optionally `*.epub`) under the supplied paths, samples
a window of the body, runs `pdftotext` for PDFs (or unzip+xml-extract for
EPUBs), counts non-whitespace characters, and emits a per-file rating.

Ratings (per `_corpus_planning/04_pdf_quality_audit.md`):

    SCAN  < 50      chars/page  → image-only / no usable text layer
    POOR  < 200     chars/page  → partial scan or broken glyphs
    OK    < 800     chars/page  → math-heavy textbook (passes)
    GOOD  >= 800    chars/page  → healthy text-based PDF
    ERR              pdfinfo failed (encrypted/corrupt/non-PDF)

EPUBs are surfaced separately with a FORMAT_NOT_AUDITABLE marker by default
(per AC-1.1) since they have no stable page anchor; pass `--epub-density` to
run a chars-per-html-file density check instead.

Exit codes:

    0  every scanned PDF rated OK or GOOD; no SCAN/POOR/ERR/threshold breaches
    1  at least one PDF rated SCAN/POOR/ERR or below `--threshold`
    2  usage error (missing dependencies / unreadable path / no PDFs found)
"""

from __future__ import annotations

import argparse
import fnmatch
import os
import shutil
import subprocess
import sys
import zipfile
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

DEFAULT_EXCLUDES = [
    ".venv", ".venv/*", "*/.venv", "*/.venv/*",
    ".git", ".git/*", "*/.git", "*/.git/*",
    "__pycache__", "__pycache__/*", "*/__pycache__", "*/__pycache__/*",
    "node_modules", "node_modules/*", "*/node_modules", "*/node_modules/*",
    "tests/fixtures", "tests/fixtures/*", "*/tests/fixtures", "*/tests/fixtures/*",
]

THRESHOLDS = {
    "SCAN": 50,
    "POOR": 200,
    "OK": 800,
}

DEFAULT_MAX_SAMPLE_PAGES = 30


@dataclass
class AuditResult:
    path: Path
    fmt: str
    pages: int
    chars: int
    chars_per_page: float
    rating: str
    producer: str = ""
    creator: str = ""
    error: str = ""

    @property
    def is_failure(self) -> bool:
        return self.rating in ("SCAN", "POOR", "ERR")


def _check_dependencies() -> None:
    for tool in ("pdfinfo", "pdftotext"):
        if shutil.which(tool) is None:
            print(
                f"error: missing dependency `{tool}` (install poppler-utils)",
                file=sys.stderr,
            )
            sys.exit(2)


def _matches_any(path: Path, patterns: Iterable[str]) -> bool:
    s = str(path)
    return any(fnmatch.fnmatch(s, p) for p in patterns)


def _walk_corpus(roots: list[Path], excludes: list[str], audit_epub: bool) -> list[Path]:
    found: set[Path] = set()
    suffixes = {".pdf"}
    if audit_epub:
        suffixes.add(".epub")
    for root in roots:
        if root.is_file():
            if root.suffix.lower() in suffixes and not _matches_any(root, excludes):
                found.add(root.resolve())
            continue
        if not root.exists():
            print(f"error: path does not exist: {root}", file=sys.stderr)
            sys.exit(2)
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [
                d for d in dirnames
                if not _matches_any(Path(dirpath) / d, excludes)
            ]
            for fname in filenames:
                p = Path(dirpath) / fname
                if p.suffix.lower() in suffixes and not _matches_any(p, excludes):
                    found.add(p.resolve())
    return sorted(found)


def _run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


def _parse_pdfinfo(stdout: str) -> dict[str, str]:
    info: dict[str, str] = {}
    for line in stdout.splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            info[key.strip()] = value.strip()
    return info


def _audit_pdf(path: Path, max_sample_pages: int) -> AuditResult:
    try:
        info_proc = _run(["pdfinfo", str(path)])
    except subprocess.TimeoutExpired:
        return AuditResult(
            path=path, fmt="pdf", pages=0, chars=0, chars_per_page=0.0,
            rating="ERR",
            error="pdfinfo timeout (>60s) — likely corrupt or very large PDF",
        )
    if info_proc.returncode != 0:
        return AuditResult(
            path=path, fmt="pdf", pages=0, chars=0, chars_per_page=0.0,
            rating="ERR",
            error=(info_proc.stderr or info_proc.stdout or "pdfinfo failed").strip(),
        )
    info = _parse_pdfinfo(info_proc.stdout)
    try:
        pages = int(info.get("Pages", "0"))
    except ValueError:
        pages = 0
    if pages <= 0:
        return AuditResult(
            path=path, fmt="pdf", pages=0, chars=0, chars_per_page=0.0,
            rating="ERR",
            error="pdfinfo returned non-positive page count",
            producer=info.get("Producer", ""),
            creator=info.get("Creator", ""),
        )
    if pages <= 2:
        first = 1
        last = pages
    else:
        margin = max(1, int(pages * 0.20))
        first = min(margin + 1, pages)
        last = max(first, min(pages - margin, pages))
    if last - first + 1 > max_sample_pages:
        midpoint = (first + last) // 2
        half = max_sample_pages // 2
        first = max(1, midpoint - half)
        last = min(pages, first + max_sample_pages - 1)
    try:
        text_proc = _run([
            "pdftotext", "-layout", "-nopgbrk",
            "-f", str(first), "-l", str(last),
            str(path), "-",
        ])
    except subprocess.TimeoutExpired:
        return AuditResult(
            path=path, fmt="pdf", pages=pages, chars=0, chars_per_page=0.0,
            rating="ERR",
            error="pdftotext timeout (>60s) — likely corrupt or very large PDF",
            producer=info.get("Producer", ""),
            creator=info.get("Creator", ""),
        )
    if text_proc.returncode != 0:
        return AuditResult(
            path=path, fmt="pdf", pages=pages, chars=0, chars_per_page=0.0,
            rating="ERR",
            error=(text_proc.stderr or "pdftotext failed").strip(),
            producer=info.get("Producer", ""),
            creator=info.get("Creator", ""),
        )
    span = max(1, last - first + 1)
    chars = sum(1 for c in text_proc.stdout if not c.isspace())
    cpp = chars / span
    rating = _bucket(cpp)
    return AuditResult(
        path=path, fmt="pdf", pages=pages, chars=chars, chars_per_page=cpp,
        rating=rating,
        producer=info.get("Producer", ""),
        creator=info.get("Creator", ""),
    )


class _TextOnlyHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        del attrs
        if tag in ("script", "style"):
            self._skip_depth += 1

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style") and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self.parts.append(data)

    def text(self) -> str:
        return "".join(self.parts)


def _audit_epub(path: Path, density_check: bool) -> AuditResult:
    if not density_check:
        return AuditResult(
            path=path, fmt="epub", pages=0, chars=0, chars_per_page=0.0,
            rating="FORMAT_NOT_AUDITABLE",
            error="EPUB; not citation-eligible per DEC-2 (pass --epub-density "
                  "for an advisory text-density read)",
        )
    try:
        with zipfile.ZipFile(path) as zf:
            html_names = [
                n for n in zf.namelist()
                if n.lower().endswith((".html", ".xhtml", ".htm"))
            ]
            if not html_names:
                return AuditResult(
                    path=path, fmt="epub", pages=0, chars=0, chars_per_page=0.0,
                    rating="ERR",
                    error="EPUB contains no HTML/XHTML files",
                )
            total_chars = 0
            for name in html_names:
                with zf.open(name) as fh:
                    raw = fh.read().decode("utf-8", errors="replace")
                parser = _TextOnlyHTMLParser()
                parser.feed(raw)
                total_chars += sum(1 for c in parser.text() if not c.isspace())
            n = len(html_names)
            cpp = total_chars / max(1, n)
            advisory = _bucket(cpp)
            return AuditResult(
                path=path, fmt="epub", pages=n, chars=total_chars,
                chars_per_page=cpp,
                rating=f"EPUB_{advisory}",
                error="EPUB; rating is advisory only — DEC-2 EPUB-blacklist makes "
                      "EPUBs non-citation-eligible regardless",
            )
    except zipfile.BadZipFile as e:
        return AuditResult(
            path=path, fmt="epub", pages=0, chars=0, chars_per_page=0.0,
            rating="ERR", error=f"BadZipFile: {e}",
        )


def _bucket(chars_per_page: float) -> str:
    if chars_per_page < THRESHOLDS["SCAN"]:
        return "SCAN"
    if chars_per_page < THRESHOLDS["POOR"]:
        return "POOR"
    if chars_per_page < THRESHOLDS["OK"]:
        return "OK"
    return "GOOD"


def _format_row(r: AuditResult, verbose: bool) -> str:
    base = f"{r.rating:6s} {r.chars_per_page:7.1f} cpp  {r.pages:5d}p  {r.path}"
    if verbose:
        extras: list[str] = []
        if r.producer:
            extras.append(f"Producer={r.producer}")
        if r.creator:
            extras.append(f"Creator={r.creator}")
        if r.error:
            extras.append(f"err={r.error}")
        if extras:
            base += "\n        " + "; ".join(extras)
    return base


def _print_report(
    results: list[AuditResult],
    threshold: int,
    verbose: bool,
) -> tuple[int, list[AuditResult]]:
    ok_count = good_count = poor_count = scan_count = err_count = epub_skip = 0
    epub_advisory = 0
    flagged: list[AuditResult] = []
    threshold_breaches: list[AuditResult] = []
    for r in results:
        print(_format_row(r, verbose))
        if r.rating == "GOOD":
            good_count += 1
        elif r.rating == "OK":
            ok_count += 1
        elif r.rating == "POOR":
            poor_count += 1
            flagged.append(r)
        elif r.rating == "SCAN":
            scan_count += 1
            flagged.append(r)
        elif r.rating == "ERR":
            err_count += 1
            flagged.append(r)
        elif r.rating == "FORMAT_NOT_AUDITABLE":
            epub_skip += 1
        elif r.rating.startswith("EPUB_"):
            epub_advisory += 1
        if r.fmt == "pdf" and r.rating not in ("ERR", "FORMAT_NOT_AUDITABLE"):
            if r.chars_per_page < threshold:
                threshold_breaches.append(r)
    print()
    print(
        f"Total: {len(results)}  GOOD={good_count}  OK={ok_count}  "
        f"POOR={poor_count}  SCAN={scan_count}  ERR={err_count}  "
        f"epub-not-audited={epub_skip}  epub-advisory={epub_advisory}"
    )
    if flagged:
        print("\nFlagged (must be replaced or downgraded before citing):")
        for r in flagged:
            print("  " + _format_row(r, verbose=True))
    extra_breaches = [r for r in threshold_breaches if r not in flagged]
    if extra_breaches:
        print(f"\nBelow --threshold={threshold} chars/page (advisory):")
        for r in extra_breaches:
            print("  " + _format_row(r, verbose=True))
    return len(flagged) + len(extra_breaches), flagged + extra_breaches


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "paths", nargs="*", default=["."],
        help="Files or directories to audit (default: current dir).",
    )
    parser.add_argument(
        "--threshold", type=int, default=THRESHOLDS["POOR"],
        help=f"chars/page below which a PDF is flagged advisory "
             f"(default: {THRESHOLDS['POOR']}).",
    )
    parser.add_argument(
        "--max-sample", type=int, default=DEFAULT_MAX_SAMPLE_PAGES,
        help=f"Cap the body-sample window at this many pages "
             f"(default: {DEFAULT_MAX_SAMPLE_PAGES}).",
    )
    parser.add_argument(
        "--exclude", action="append", default=[],
        help="Glob to exclude (in addition to defaults). Repeatable.",
    )
    parser.add_argument(
        "--no-default-excludes", action="store_true",
        help="Disable the built-in exclude list (.venv, .git, ...).",
    )
    parser.add_argument(
        "--audit-epub", action="store_true",
        help="Include `*.epub` files in the scan (otherwise PDFs only).",
    )
    parser.add_argument(
        "--epub-density", action="store_true",
        help="When auditing EPUBs, compute a per-HTML-file density rating "
             "instead of FORMAT_NOT_AUDITABLE.",
    )
    parser.add_argument(
        "--verbose", "-v", action="store_true",
        help="Print Producer/Creator metadata for every file.",
    )
    args = parser.parse_args()

    _check_dependencies()

    if args.threshold < 0:
        print("error: --threshold must be >= 0", file=sys.stderr)
        return 2
    if args.max_sample <= 0:
        print("error: --max-sample must be > 0", file=sys.stderr)
        return 2

    excludes = list(args.exclude)
    if not args.no_default_excludes:
        excludes = DEFAULT_EXCLUDES + excludes

    audit_epub = args.audit_epub or args.epub_density
    roots = [Path(p) for p in args.paths]
    files = _walk_corpus(roots, excludes, audit_epub)
    if not files:
        scope = "PDFs and EPUBs" if audit_epub else "PDFs"
        print(
            f"no {scope} scanned (paths empty or all excluded; this is a non-zero exit)",
            file=sys.stderr,
        )
        return 2

    results: list[AuditResult] = []
    for f in files:
        if f.suffix.lower() == ".pdf":
            results.append(_audit_pdf(f, args.max_sample))
        else:
            results.append(_audit_epub(f, args.epub_density))

    flagged_count, _ = _print_report(results, args.threshold, args.verbose)
    return 1 if flagged_count > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
