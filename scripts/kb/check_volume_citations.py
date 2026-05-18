#!/usr/bin/env python3
"""Verify a volume-draft document carries citation evidence on every paragraph.

`scripts/kb/check_volume_citations.py volumes/cb-volume-draft.md` walks the
document's non-heading, non-formula, non-`See Also`, non-`Escalate`-section
paragraphs and requires each to carry either:

- an inline `**Source:** ...` line, or
- an anchored relative-path link (e.g. `(./_card.md#section)`) resolving to
  a card with valid citations, or
- a footnote marker like `[^src1]`.

This is the volume-draft analog of `lint_cards.py`'s DENS-001 check, scoped
for a long-form document. Plus a numerical-example heuristic delegated to
`lint_cards.py --check-document`.

Exit codes:
    0  every paragraph carries a citation marker
    1  at least one paragraph lacks evidence
    2  usage error
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

SOURCE_LINE_RE = re.compile(r"\*\*Source(?:s)?\:\*\*", re.IGNORECASE)
FOOTNOTE_RE = re.compile(r"\[\^[A-Za-z0-9_\-]+\]")
FOOTNOTE_DEF_RE = re.compile(r"^\s*\[\^([A-Za-z0-9_\-]+)\]:", re.MULTILINE)
ANCHORED_LINK_RE = re.compile(
    r"\((?:\.{1,2}/)?[\w./_-]+\.md#[\w-]+\)"
)
HEADING_RE = re.compile(r"^#+\s+(.+?)\s*$", re.MULTILINE)
_FORMULA_ONLY_RE = re.compile(
    r"^\s*[A-Za-z_∑∫∂∆∇·\-+()\[\]{}|=<>≤≥≠≈→↦∈∀∃∞,;:.\s\d/√*∙"
    r"ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩαβγδεζηθικλμνξοπρστυφχψω"
    r"^_]+\s*$"
)
_HEADINGS_CACHE: dict[Path, set[str]] = {}
_SOURCED_SECTIONS_CACHE: dict[Path, set[str]] = {}


_PROSE_STOP_WORDS_RE = re.compile(
    r"\b(?:the|is|are|was|were|when|if|where|while|because|with|"
    r"from|that|this|these|those|has|have|had|does|do|did|can|"
    r"could|should|would|will|may|might|must|shall|of|to|for|in|"
    r"on|at|by|as|into|onto|between|among|through|during|before|"
    r"after|since|until|although|though|but|however|implies|"
    r"means|shows|denotes|represents|equals|contains|holds|"
    r"gives|yields|requires|ensures|guarantees|otherwise|"
    r"hence|therefore|thus|so|then|either|neither|both|all|"
    r"every|each|some|any|no|not|only|just|also|even)\b",
    re.IGNORECASE,
)


def _is_formula_only(text: str) -> bool:
    if "**" in text or not text.strip():
        return False
    if _PROSE_STOP_WORDS_RE.search(text):
        return False
    return bool(_FORMULA_ONLY_RE.match(text)) and any(
        ch in text for ch in "=∑∫∂≤≥≈→·<>"
    )


def _slugify_heading(title: str) -> str:
    s = title.strip().lower()
    s = re.sub(r"[^\w\s\-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s.strip("-")


def _collect_card_headings(target: Path) -> set[str]:
    if target in _HEADINGS_CACHE:
        return _HEADINGS_CACHE[target]
    slugs: set[str] = set()
    if target.exists() and target.is_file():
        try:
            text = target.read_text(encoding="utf-8")
        except OSError:
            text = ""
        for m in HEADING_RE.finditer(text):
            slugs.add(_slugify_heading(m.group(1)))
    _HEADINGS_CACHE[target] = slugs
    return slugs


def _collect_sourced_sections(target: Path) -> set[str]:
    """Return slugified heading anchors whose section body contains a `**Source:**`
    marker."""
    if target in _SOURCED_SECTIONS_CACHE:
        return _SOURCED_SECTIONS_CACHE[target]
    sourced: set[str] = set()
    if not (target.exists() and target.is_file()):
        _SOURCED_SECTIONS_CACHE[target] = sourced
        return sourced
    try:
        text = target.read_text(encoding="utf-8")
    except OSError:
        _SOURCED_SECTIONS_CACHE[target] = sourced
        return sourced
    cur_slug = None
    cur_lines: list[str] = []
    sections: list[tuple[str, str]] = []
    for line in text.splitlines():
        m = re.match(r"^#+\s+(.+?)\s*$", line)
        if m:
            if cur_slug is not None:
                sections.append((cur_slug, "\n".join(cur_lines)))
            cur_slug = _slugify_heading(m.group(1))
            cur_lines = []
        else:
            cur_lines.append(line)
    if cur_slug is not None:
        sections.append((cur_slug, "\n".join(cur_lines)))
    for slug, body in sections:
        if SOURCE_LINE_RE.search(body):
            sourced.add(slug)
    _SOURCED_SECTIONS_CACHE[target] = sourced
    return sourced


def _has_resolvable_footnote(snippet: str, defined: set[str]) -> bool:
    for m in FOOTNOTE_RE.finditer(snippet):
        label = m.group()[2:-1]
        if label in defined:
            return True
    return False


def _has_resolvable_anchored_link(snippet: str, doc_dir: Path) -> bool:
    for m in ANCHORED_LINK_RE.finditer(snippet):
        inner = m.group()[1:-1]
        path_part, _, anchor = inner.rpartition("#")
        if not path_part or not anchor:
            continue
        target = (doc_dir / path_part).resolve()
        if not target.is_file():
            continue
        if anchor not in _collect_card_headings(target):
            continue
        if anchor in _collect_sourced_sections(target):
            return True
    return False


def _ends_with_evidence(text: str, defined_footnotes: set[str], doc_dir: Path) -> bool:
    """Mirror of `lint_cards.py:_ends_with_evidence` for the volume-draft analog.
    The LAST marker's scope (Source: through last `pp.<N-M>`; footnote/link:
    just the marker) bounds where citation continuation ends; trailing prose
    of 3+ alphabetic words past that scope is rejected regardless of case or
    punctuation glue."""
    p = text.rstrip()
    last_pos = -1
    last_marker_end = -1
    last_marker_type = None
    for m in SOURCE_LINE_RE.finditer(p):
        if m.start() > last_pos:
            last_pos = m.start()
            last_marker_end = m.end()
            last_marker_type = "source"
    for m in FOOTNOTE_RE.finditer(p):
        if m.group()[2:-1] in defined_footnotes and m.start() > last_pos:
            last_pos = m.start()
            last_marker_end = m.end()
            last_marker_type = "footnote"
    for m in ANCHORED_LINK_RE.finditer(p):
        inner = m.group()[1:-1]
        path_part, _, anchor = inner.rpartition("#")
        if not path_part or not anchor:
            continue
        target = (doc_dir / path_part).resolve()
        if (target.is_file()
                and anchor in _collect_card_headings(target)
                and anchor in _collect_sourced_sections(target)
                and m.start() > last_pos):
            last_pos = m.start()
            last_marker_end = m.end()
            last_marker_type = "anchored"
    if last_pos < 0:
        return False
    if last_marker_type == "source":
        after_marker = p[last_marker_end:]
        cite_matches = list(re.finditer(r"pp\.\d+(?:-\d+)?", after_marker))
        if not cite_matches:
            return False
        last_cite_end = cite_matches[-1].end()
        while True:
            paren_match = re.match(r"\s*\([^)]*\)", after_marker[last_cite_end:])
            if not paren_match:
                break
            last_cite_end += paren_match.end()
        tail = after_marker[last_cite_end:]
    else:
        tail = p[last_marker_end:]
    tail = tail.strip(" .;,:\t\n")
    if not tail:
        return True
    if len(re.findall(r"\b[a-zA-Z]{2,}\b", tail)) >= 3:
        return False
    return True


VOLUME_SIZE_THRESHOLD_BYTES = 200 * 1024  # 200 KB (DEC-9 RESOLVED)
VOLUME_CHAPTER_THRESHOLD = 12  # 12 chapters (DEC-9 RESOLVED)
VOLUME_WARN_FRACTION = 0.8  # warn at 80% (DEC-9 RESOLVED)

_CHAPTER_HEADING_RE = re.compile(
    r"^##\s+Chapter\s+\d+", re.MULTILINE
)


def _count_chapters(text: str) -> int:
    """Count H2 chapter headings of the form `## Chapter <N> ...`."""
    return len(_CHAPTER_HEADING_RE.findall(text))


def _check_volume_thresholds(doc_path: Path) -> tuple[list[str], list[str]]:
    """Return (warnings, errors) for AC-19 volume thresholds (VOL-001/002)."""
    warnings: list[str] = []
    errors: list[str] = []
    size_bytes = doc_path.stat().st_size
    text = doc_path.read_text(encoding="utf-8")
    chapters = _count_chapters(text)

    warn_size = int(VOLUME_SIZE_THRESHOLD_BYTES * VOLUME_WARN_FRACTION)
    if size_bytes >= VOLUME_SIZE_THRESHOLD_BYTES:
        errors.append(
            f"{doc_path}: VOL-001 ERROR: volume size "
            f"{size_bytes} bytes meets or exceeds threshold "
            f"{VOLUME_SIZE_THRESHOLD_BYTES} bytes "
            f"({VOLUME_SIZE_THRESHOLD_BYTES // 1024} KB); split required"
        )
    elif size_bytes >= warn_size:
        pct = (size_bytes / VOLUME_SIZE_THRESHOLD_BYTES) * 100
        warnings.append(
            f"{doc_path}: VOL-001 WARNING: volume size "
            f"{size_bytes} bytes is at {pct:.0f}% of the "
            f"{VOLUME_SIZE_THRESHOLD_BYTES // 1024} KB threshold"
        )

    warn_chapters = VOLUME_CHAPTER_THRESHOLD * VOLUME_WARN_FRACTION
    if chapters >= VOLUME_CHAPTER_THRESHOLD:
        errors.append(
            f"{doc_path}: VOL-002 ERROR: chapter count {chapters} "
            f"meets or exceeds threshold {VOLUME_CHAPTER_THRESHOLD}; "
            f"split required"
        )
    elif chapters > warn_chapters:
        pct = (chapters / VOLUME_CHAPTER_THRESHOLD) * 100
        warnings.append(
            f"{doc_path}: VOL-002 WARNING: chapter count {chapters} "
            f"is at {pct:.0f}% of the {VOLUME_CHAPTER_THRESHOLD}-chapter "
            f"threshold"
        )
    return warnings, errors


def _check(doc_path: Path) -> list[str]:
    text = doc_path.read_text(encoding="utf-8")
    paragraphs = re.split(r"\n\s*\n", text)
    line_offsets: list[int] = []
    cur = 1
    for para in paragraphs:
        line_offsets.append(cur)
        cur += para.count("\n") + 2
    defined_footnotes = set(FOOTNOTE_DEF_RE.findall(text))
    doc_dir = doc_path.parent
    diags: list[str] = []
    in_skip_section = False
    fence_depth = 0
    for idx, para in enumerate(paragraphs):
        stripped = para.strip()
        fence_count = len(re.findall(r"^```", para, flags=re.MULTILINE))
        if fence_depth > 0 or stripped.startswith("```"):
            fence_depth = (fence_depth + fence_count) % 2
            continue
        fence_depth = (fence_depth + fence_count) % 2
        if stripped.startswith("## "):
            heading = stripped.split("\n", 1)[0].lower()
            in_skip_section = any(
                key in heading for key in ("see also", "escalate", "references", "appendix")
            )
            continue
        if in_skip_section:
            continue
        if not stripped:
            continue
        if stripped.startswith(("#", "|", "<!--")):
            continue
        if _is_formula_only(stripped):
            continue
        if re.match(r"^\[\^[A-Za-z0-9_-]+\]:", stripped):
            continue
        if not _ends_with_evidence(para, defined_footnotes, doc_dir):
            first = stripped.splitlines()[0][:80]
            diags.append(f"{doc_path}:{line_offsets[idx]}: paragraph lacks terminal citation evidence: `{first}`")
    return diags


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("doc_path", help="Path to the volume-draft markdown file.")
    parser.add_argument("--root", default=".", help="Repo root (default: cwd).")
    parser.add_argument(
        "--strict",
        action="store_true",
        help=(
            "Promote document-mode WARNINGs (e.g. CITE-013 placeholders) "
            "to blocking violations. Default mode prints WARNINGs to stdout "
            "but exits 0 unless an ERROR is present, so drafting iteration "
            "with `[UNCITED — verify]` placeholders is permitted; closure "
            "flows should pass --strict to escalate WARNINGs to ERRORs."
        ),
    )
    args = parser.parse_args()

    doc = Path(args.doc_path)
    if not doc.exists():
        print(f"error: document not found: {doc}", file=sys.stderr)
        return 2
    diags = _check(doc)
    vol_warnings, vol_errors = _check_volume_thresholds(doc)
    for w in vol_warnings:
        print(w)
    diags.extend(vol_errors)
    repo_root = Path(args.root).resolve()
    proc = subprocess.run(
        [sys.executable, "scripts/kb/lint_cards.py", "--root", str(repo_root),
         "--check-document", str(doc)],
        check=False, capture_output=True, text=True, encoding="utf-8",
        cwd=str(repo_root),
    )
    # Split lint_cards.py stdout into ERROR (blocking) and WARNING
    # (informational by default; promoted to blocking under --strict).
    # WARNINGs are always printed so they are visible in the wrapper output
    # (Codex Round-25 review concern: never silently drop). WARNINGs are
    # added to `diags` only when --strict is set, so default-mode drafting
    # iteration with `[UNCITED — verify]` placeholders is permitted (Codex
    # Round-26 review concern: do not block default workflow).
    sub_errors: list[str] = []
    sub_warnings: list[str] = []
    for line in proc.stdout.splitlines():
        # Match severity by line-leading token, not substring: a WARNING
        # body may legitimately contain the word "ERROR" (e.g. CITE-013
        # message says "under --strict, this WARNING is elevated to ERROR").
        if line.startswith("ERROR:"):
            sub_errors.append(line)
        elif line.startswith("WARNING:"):
            sub_warnings.append(line)
    for w in sub_warnings:
        print(w)
    diags.extend(sub_errors)
    if args.strict:
        diags.extend(sub_warnings)
    captured_any = bool(sub_errors or sub_warnings)
    if proc.returncode != 0:
        for line in proc.stderr.splitlines():
            stripped_line = line.strip()
            if stripped_line:
                diags.append(f"lint_cards.py stderr: {stripped_line}")
                captured_any = True
        if not captured_any:
            diags.append(
                f"lint_cards.py --check-document exited {proc.returncode} "
                f"with no captured diagnostics; treating as violation"
            )
    for d in diags:
        print(d)
    if diags:
        print(f"\n{len(diags)} citation/heuristic violation(s)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
